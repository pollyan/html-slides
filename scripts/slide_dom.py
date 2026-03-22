#!/usr/bin/env python3
from __future__ import annotations

from dataclasses import dataclass, field
from html.parser import HTMLParser
from typing import Iterator


VOID_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


@dataclass
class DomNode:
    tag: str
    attrs: dict[str, str] = field(default_factory=dict)
    children: list["DomNode | str"] = field(default_factory=list)

    @property
    def classes(self) -> set[str]:
        return {item for item in self.attrs.get("class", "").split() if item}

    def has_class(self, class_name: str) -> bool:
        return class_name in self.classes

    def has_classes(self, *class_names: str) -> bool:
        return all(name in self.classes for name in class_names)

    def attr(self, name: str) -> str:
        return self.attrs.get(name, "")

    def walk(self) -> Iterator["DomNode"]:
        yield self
        for child in self.children:
            if isinstance(child, DomNode):
                yield from child.walk()

    def iter_tag_nodes(
        self,
        tag: str,
        exclude_classes: set[str] | None = None,
        exclude_tags: set[str] | None = None,
    ) -> Iterator["DomNode"]:
        exclude_classes = exclude_classes or set()
        exclude_tags = exclude_tags or set()

        if self.tag in exclude_tags or self.classes.intersection(exclude_classes):
            return

        if self.tag == tag:
            yield self

        for child in self.children:
            if isinstance(child, DomNode):
                yield from child.iter_tag_nodes(tag, exclude_classes, exclude_tags)

    def text_content(
        self,
        exclude_classes: set[str] | None = None,
        exclude_tags: set[str] | None = None,
    ) -> str:
        exclude_classes = exclude_classes or set()
        exclude_tags = exclude_tags or set()

        if self.tag in exclude_tags or self.classes.intersection(exclude_classes):
            return ""

        chunks: list[str] = []
        for child in self.children:
            if isinstance(child, DomNode):
                child_text = child.text_content(exclude_classes, exclude_tags)
                if child_text:
                    chunks.append(child_text)
            else:
                if child.strip():
                    chunks.append(child)
        return " ".join(chunks)


class FragmentParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = DomNode("fragment")
        self.stack: list[DomNode] = [self.root]

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        node = DomNode(tag.lower(), {name: (value or "") for name, value in attrs})
        self.stack[-1].children.append(node)
        if tag.lower() not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        node = DomNode(tag.lower(), {name: (value or "") for name, value in attrs})
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data: str) -> None:
        if data:
            self.stack[-1].children.append(data)


def parse_fragment(html: str) -> DomNode:
    parser = FragmentParser()
    parser.feed(html)
    parser.close()
    return parser.root


@dataclass
class SlideFragment:
    slide_id: str
    html: str
    dom: DomNode

    def count_class(self, class_name: str) -> int:
        return sum(1 for node in self.dom.walk() if node.has_class(class_name))

    def count_attr(self, attr_name: str) -> int:
        return sum(1 for node in self.dom.walk() if node.attr(attr_name))

    def count_nodes_with_classes(self, *classes: str) -> int:
        return sum(1 for node in self.dom.walk() if node.has_classes(*classes))

    def tag_texts(self, tag: str, exclude_classes: set[str] | None = None) -> list[str]:
        texts: list[str] = []
        for node in self.dom.iter_tag_nodes(tag, exclude_classes=exclude_classes or set()):
            text = normalize_text(node.text_content())
            if text:
                texts.append(text)
        return texts

    def text_content(
        self,
        exclude_classes: set[str] | None = None,
        exclude_tags: set[str] | None = None,
    ) -> str:
        return normalize_text(self.dom.text_content(exclude_classes, exclude_tags))

    def has_tag(self, tag: str) -> bool:
        return any(True for _ in self.dom.iter_tag_nodes(tag))

    def mermaid_blocks(self) -> list[str]:
        blocks: list[str] = []
        for node in self.dom.iter_tag_nodes("pre"):
            if node.has_class("mermaid"):
                text = normalize_text(node.text_content())
                if text:
                    blocks.append(text)
        return blocks

    def text_lengths_by_visibility(self) -> tuple[int, int]:
        visible_text = self.text_content(exclude_tags={"pre"}, exclude_classes={"card-extra", "node-extra"})
        hidden_only = 0
        for class_name in ("card-extra", "node-extra"):
            for node in self.dom.walk():
                if node.has_class(class_name):
                    hidden_only += len(normalize_text(node.text_content(exclude_tags={"pre"})))
        return hidden_only, len(visible_text)


def normalize_text(text: str) -> str:
    return " ".join(text.split()).strip()
