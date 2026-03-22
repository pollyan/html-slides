(function (runtime) {
    class SlideEditor {
        constructor() {
            this.isActive = false;
            this.storageKey = `slide-editor-content:${runtime.DECK_KEY}`;
            this.fileHandleKey = `fileHandle:${runtime.DECK_KEY}`;
            this.load();
            this.setupUI();
            this.renderToggle('编辑', 'pencil-line');
        }

        renderToggle(label, icon = 'pencil-line') {
            const toggleBtn = document.getElementById('editToggle');
            if (!toggleBtn) return;
            toggleBtn.innerHTML = `<i data-lucide="${icon}"></i>[ ${label} ]`;
            runtime.refreshLucideIcons();
        }

        setEditable(enabled) {
            document.querySelectorAll('.editable').forEach((el) => {
                el.contentEditable = enabled ? 'true' : 'false';
            });
        }

        load() {
            const saved = localStorage.getItem(this.storageKey);
            if (!saved) return;
            try {
                const contents = JSON.parse(saved);
                const editables = document.querySelectorAll('.editable');
                editables.forEach((el, index) => {
                    if (contents[index] !== undefined) el.innerHTML = contents[index];
                });
            } catch (error) {
                console.warn('Ignore invalid editor cache:', error);
            }
        }

        save() {
            const contents = Array.from(document.querySelectorAll('.editable')).map((el) => el.innerHTML);
            localStorage.setItem(this.storageKey, JSON.stringify(contents));
        }

        async toggleEditMode() {
            this.isActive = !this.isActive;
            const toggleBtn = document.getElementById('editToggle');
            if (!toggleBtn) return;

            if (this.isActive) {
                this.setEditable(true);
                toggleBtn.classList.add('active');
                this.renderToggle('保存', 'save');
                return;
            }

            this.setEditable(false);
            toggleBtn.classList.remove('active');
            this.renderToggle('保存中…', 'loader-circle');
            this.save();
            await this.saveToFile();
        }

        async _openDB() {
            return new Promise((resolve, reject) => {
                const req = indexedDB.open('slideEditorDB', 1);
                req.onupgradeneeded = (event) => event.target.result.createObjectStore('handles');
                req.onsuccess = (event) => resolve(event.target.result);
                req.onerror = (event) => reject(event.target.error);
            });
        }

        async _getHandle(db) {
            return new Promise((resolve, reject) => {
                const tx = db.transaction('handles', 'readonly');
                const req = tx.objectStore('handles').get(this.fileHandleKey);
                req.onsuccess = (event) => resolve(event.target.result || null);
                req.onerror = (event) => reject(event.target.error);
            });
        }

        async _setHandle(db, handle) {
            return new Promise((resolve, reject) => {
                const tx = db.transaction('handles', 'readwrite');
                const req = tx.objectStore('handles').put(handle, this.fileHandleKey);
                req.onsuccess = () => resolve();
                req.onerror = (event) => reject(event.target.error);
            });
        }

        async _buildHTML() {
            const docClone = document.documentElement.cloneNode(true);
            docClone.querySelectorAll('[contenteditable]').forEach((el) => el.removeAttribute('contenteditable'));
            docClone.querySelectorAll('.reveal.active').forEach((el) => el.classList.remove('active'));
            const navDots = docClone.querySelector('#navDots');
            if (navDots) navDots.innerHTML = '';
            return '<!DOCTYPE html>\n<html lang="zh-CN">\n' + docClone.innerHTML + '\n</html>';
        }

        async saveToFile() {
            if (!window.showSaveFilePicker) {
                const blob = new Blob([await this._buildHTML()], { type: 'text/html' });
                const url = URL.createObjectURL(blob);
                const anchor = document.createElement('a');
                anchor.href = url;
                anchor.download = decodeURIComponent(location.pathname.split('/').pop() || 'slides.html');
                document.body.appendChild(anchor);
                anchor.click();
                document.body.removeChild(anchor);
                URL.revokeObjectURL(url);
                this.renderToggle('已保存', 'check');
                setTimeout(() => this.renderToggle('编辑', 'pencil-line'), 1800);
                return;
            }

            try {
                const db = await this._openDB();
                let fileHandle = await this._getHandle(db);

                if (fileHandle) {
                    const perm = await fileHandle.queryPermission({ mode: 'readwrite' });
                    if (perm !== 'granted') {
                        const res = await fileHandle.requestPermission({ mode: 'readwrite' });
                        if (res !== 'granted') fileHandle = null;
                    }
                }

                if (!fileHandle) {
                    const name = decodeURIComponent(location.pathname.split('/').pop() || 'slides.html');
                    fileHandle = await window.showSaveFilePicker({
                        suggestedName: name,
                        types: [{ description: 'HTML File', accept: { 'text/html': ['.html'] } }]
                    });
                    await this._setHandle(db, fileHandle);
                }

                const writable = await fileHandle.createWritable();
                await writable.write(await this._buildHTML());
                await writable.close();

                this.renderToggle('已保存', 'check');
                setTimeout(() => this.renderToggle('编辑', 'pencil-line'), 1800);
            } catch (error) {
                if (error.name === 'AbortError') {
                    this.renderToggle('编辑', 'pencil-line');
                    return;
                }
                console.error('Save failed:', error);
                this.renderToggle('保存失败', 'triangle-alert');
                setTimeout(() => this.renderToggle('编辑', 'pencil-line'), 2200);
            }
        }

        setupUI() {
            const editToggle = document.getElementById('editToggle');
            if (!editToggle) return;

            editToggle.addEventListener('click', () => this.toggleEditMode());

            document.addEventListener('input', (event) => {
                const target = event.target;
                if (!(target instanceof HTMLElement) || !target.classList.contains('editable')) return;
                runtime.scheduleTitleFit();
            });

            document.addEventListener('keydown', (event) => {
                const active = runtime.getActiveElementSafe();
                if ((event.key === 'e' || event.key === 'E') &&
                    active.tagName !== 'INPUT' &&
                    !active.isContentEditable) {
                    event.preventDefault();
                    this.toggleEditMode();
                }
            });
        }
    }

    runtime.SlideEditor = SlideEditor;
})(window.HtmlSlidesRuntime = window.HtmlSlidesRuntime || {});
