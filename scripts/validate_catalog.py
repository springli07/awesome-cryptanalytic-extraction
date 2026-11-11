"""Offline consistency checks; optionally verify a local PDF corpus by hash."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse
from catalog_common import validate_identities

ROOT = Path(__file__).resolve().parents[1]


def validate_pdf_corpus(papers, reference):
    """Verify every artifact or fail; pending records are never silently skipped."""
    pending = [p["id"] for p in papers if p["pdf"].get("verification") == "pending"]
    assert not pending, "Local PDF corpus is incomplete; pending PDFs: " + ", ".join(pending)
    for paper in papers:
        path = reference / paper["pdf"]["filename"]
        content = path.read_bytes()
        assert content.startswith(b"%PDF-"), path
        assert len(content) == paper["pdf"]["bytes"], path
        assert hashlib.sha256(content).hexdigest() == paper["pdf"]["sha256"], path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ref", type=Path, help="Verify every local PDF; fail if any fingerprint is pending")
    args = parser.parse_args()
    subprocess.run([sys.executable, str(ROOT / "scripts/render_catalog.py"), "--check"], check=True)
    data = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    papers = data["papers"]
    pending = [p["id"] for p in papers if p["pdf"].get("verification") == "pending"]
    validate_identities(papers)
    identities = [u for p in papers for u in [p["url"], *p["aliases"]]]
    assert len(identities) == len(set(identities)), "Alias duplicates another work"
    documents = ["README.md", "README_zh-CN.md", "docs/readme_en.template.md", "docs/readme_zh.template.md"]
    documents += [str(path.relative_to(ROOT)) for pattern in ("progress-*.md", "search-audit-*.md", "update-*.md") for path in sorted((ROOT / "docs").glob(pattern))]
    for name in documents:
        file = ROOT / name
        text = file.read_text(encoding="utf-8")
        link_base = ROOT if name.endswith(".template.md") else file.parent
        assert "awesome-cryptanalytic-model-extraction" not in text
        assert "\ufffd" not in text
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if not urlparse(link).scheme and not link.startswith("#"):
                assert (link_base / unquote(link.split("#")[0])).exists(), (name, link)
        if name.startswith("README"):
            rows = [line for line in text.splitlines() if re.match(r"\| 20\d\d \|", line)]
            assert len(rows) == len(papers)
            for p in papers:
                assert sum(f"]({p['url']})" in row for row in rows) == 1, p["id"]
    bib = (ROOT / "bib/cryptanalytic_extraction.bib").read_text(encoding="utf-8")
    assert len(re.findall(r"^@misc\{", bib, re.M)) == len(papers)
    assert bib.count("{") == bib.count("}")
    if args.ref:
        validate_pdf_corpus(papers, args.ref)
    print(f"PASS: {len(papers)} unique papers, aliases, bilingual rows, local links, BibTeX" + (", and local PDF hashes." if args.ref else "."))
    if pending:
        print(f"PDF fingerprints pending ({len(pending)}; not byte-verified): " + ", ".join(pending))


if __name__ == "__main__":
    main()
