#!/usr/bin/env python3
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def run(command: list[str]) -> tuple[int, str]:
    result = subprocess.run(command, capture_output=True, text=True)
    combined = (result.stdout or "") + (result.stderr or "")
    return result.returncode, combined.strip()


def main() -> int:
    skill_dir = Path(__file__).resolve().parents[1]
    samples_dir = skill_dir / "samples"
    manifest_path = samples_dir / "regression_manifest.json"
    build_script = skill_dir / "scripts" / "build.py"
    lint_script = skill_dir / "scripts" / "lint_slides.py"

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    cases = manifest.get("cases", [])
    if not isinstance(cases, list) or not cases:
        print("No regression cases configured.")
        return 1

    failures: list[str] = []

    with tempfile.TemporaryDirectory(prefix="html-slides-regression-") as tmpdir:
        tmpdir_path = Path(tmpdir)
        for case in cases:
            case_id = case["id"]
            content_path = samples_dir / case["content"]
            output_path = tmpdir_path / f"{case_id}.html"

            build_rc, build_out = run([
                sys.executable,
                str(build_script),
                "--content",
                str(content_path),
                "--title",
                case["title"],
                "--output",
                str(output_path),
            ])
            if build_rc != 0:
                failures.append(f"[{case_id}] build failed\n{build_out}")
                continue

            lint_rc, lint_out = run([
                sys.executable,
                str(lint_script),
                "--html",
                str(output_path),
            ])
            if lint_rc != 0:
                failures.append(f"[{case_id}] lint failed\n{lint_out}")
                continue

            print(f"PASS {case_id}")

    if failures:
        print("Regression smoke failed:")
        for item in failures:
            print(item)
        return 1

    print("Regression smoke passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
