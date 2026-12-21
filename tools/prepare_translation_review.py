"""Offline native-reader packets. Author, Creator, Last Modified By: Neil Mitchell."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import subprocess
import translate_docs as translation

ROOT = Path(__file__).resolve().parents[1]
PRIMARY = ("README.md", "START-HERE.txt", "wine/README.txt")
META = {"Author": "Neil Mitchell", "Creator": "Neil Mitchell", "LastModifiedBy": "Neil Mitchell"}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(root, output):
    root, output = Path(root).resolve(), Path(output).resolve()
    if output == root or output == root / "docs" or output.is_relative_to(root / "docs/i18n"):
        raise ValueError("Choose a separate review-output folder, not source translations.")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    changed = bool(subprocess.check_output(["git", "status", "--porcelain", "--", *PRIMARY, "docs/i18n"], cwd=root, text=True).strip())
    files = translation.sources(root)
    report = dict(META, SourceRevision=revision, InputWorkingTreeChanged=changed, HumanReview="unreviewed", Languages=[])
    output.mkdir(parents=True, exist_ok=True)
    for locale in translation.locales(root).values():
        tag = locale["tag"]
        if tag == "en":
            continue
        state_file = root / "docs/i18n" / tag / ".translation-state.json"
        state = json.loads(translation.read(state_file)) if state_file.exists() else {}
        documents, sections = [], []
        for source in PRIMARY:
            english = root / source
            target = root / translation.destination(source, tag)
            translated = translation.read(target) if target.exists() else "TRANSLATION MISSING"
            cached = state.get(source, {})
            current = (target.exists() and cached.get("source") == translation.fingerprint(source, locale, files, translation.PROVIDER, root)
                       and cached.get("output") == translation.digest(translated) and translation.META in translated)
            documents.append(dict(Source=source, Translation=str(target.relative_to(root)).replace("\\", "/"), SourceSha256=sha(english), TranslationSha256=sha(target) if target.exists() else None, AutomaticIntegrityCurrent=current))
            status = "Automatic integrity current; human review still required" if current else "STALE, MODIFIED OR MISSING: reconcile with current English before approval"
            sections.append(f'<section><h2>{html.escape(source)}</h2><p class="status">{status}</p><div class="pair"><article><h3>Current English</h3><pre>{html.escape(translation.read(english))}</pre></article><article><h3>{html.escape(locale["name"])}</h3><pre>{html.escape(translated)}</pre></article></div></section>')
        report["Languages"].append(dict(Language=tag, HumanReview="unreviewed", Documents=documents))
        page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="author" content="Neil Mitchell"><meta name="creator" content="Neil Mitchell"><meta name="last-modified-by" content="Neil Mitchell"><title>Lau Setup review: {html.escape(tag)}</title><style>body{{font:16px system-ui;margin:2rem;color:#172c36;background:#fafafa}}.pair{{display:grid;grid-template-columns:1fr 1fr;gap:1rem}}article{{min-width:0;background:white;padding:1rem;border:1px solid #bbb}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.5 monospace}}.status{{font-weight:bold}}@media(max-width:800px){{.pair{{grid-template-columns:1fr}}}}</style></head><body><h1>Native-reader review: {html.escape(tag)}</h1><p>Author / Creator / Last Modified By: Neil Mitchell</p><p>Source revision: <code>{revision}</code>. Input working tree changed: {changed}. Exact input hashes are in manifest.json.</p><p><strong>UNREVIEWED.</strong> This is a comparison packet, not approval or a fresh translation.</p><p>Check install/restore steps, unsigned-installer wording, platform exclusions, prerequisites and limits. Preserve commands, names, links and credits. Return document + section, English sentence, current translation, replacement, reason, reviewer name and review date. Record unreviewed sections explicitly.</p>{''.join(sections)}</body></html>"""
        (output / f"{tag}.html").write_text(page, encoding="utf-8")
    (output / "manifest.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    links = "".join(f'<li><a href="{row["Language"]}.html">{row["Language"]}</a> — unreviewed</li>' for row in report["Languages"])
    (output / "index.html").write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="author" content="Neil Mitchell"><meta name="creator" content="Neil Mitchell"><meta name="last-modified-by" content="Neil Mitchell"><title>Lau Setup native review</title><h1>Native-language review packets</h1><p>Source revision: {revision}. All human reviews remain pending.</p><ul>{links}</ul></html>', encoding="utf-8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "reports/native-review")
    args = parser.parse_args()
    report = build(ROOT, args.output)
    print(f"Prepared {len(report['Languages'])} language packets at {args.output}; no network requests or review approvals.")
