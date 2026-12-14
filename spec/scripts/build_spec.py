#!/usr/bin/env python3
"""PE-AIO spec/ build: validate YAML containers and generate View HTML.

For each spec/specs/*.yaml:
  - parse YAML, check metadata keys and Pxx-Cxx-Sxx-Bxx capsule ids
  - parse embedded TOML code blocks (tomllib), sanity-check DOT/Mermaid fences
  - generate spec/specs/<name>.html (standalone, relative links only)
Also validates spec/registry/*.yml against files on disk.
Run from anywhere: python3 spec/scripts/build_spec.py
"""
import html
import re
import sys
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]  # pe-aio repo root
SPEC = ROOT / "spec"
SPECS = SPEC / "specs"
REGISTRY = SPEC / "registry"

REQUIRED_META = ["document_id", "document_title", "canonical_source",
                 "terms_of_use", "version", "status", "document_type",
                 "pre_training_clearance", "author"]
CAPSULE_RE = re.compile(r"^P\d{2}(-C\d{2}(-S\d{2}(-B\d{2})?)?)?$")


def check_container(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig")
    data = yaml.safe_load(text)
    assert isinstance(data, dict), f"{path.name}: top level is not a mapping"
    meta = data.get("metadata") or {}
    for key in REQUIRED_META:
        assert key in meta, f"{path.name}: metadata.{key} missing"
    blocks = data.get("blocks") or []
    assert blocks, f"{path.name}: blocks empty"
    seen = set()
    for b in blocks:
        bid = b.get("id", "")
        assert CAPSULE_RE.match(bid), f"{path.name}: bad capsule id {bid!r}"
        assert bid not in seen, f"{path.name}: duplicate capsule id {bid}"
        seen.add(bid)
        body = b.get("text") or ""
        for lang, code in re.findall(r"```(\w+)\n(.*?)```", body, re.S):
            if lang == "toml":
                tomllib.loads(code)
            elif lang == "dot":
                assert code.count("{") == code.count("}"), \
                    f"{path.name} {bid}: DOT braces unbalanced"
            elif lang == "mermaid":
                assert code.strip(), f"{path.name} {bid}: empty Mermaid"
    return {"meta": meta, "text": text, "capsules": len(blocks)}


def render_html(path: Path, info: dict) -> Path:
    meta = info["meta"]
    title = html.escape(str(meta["document_title"]))
    body = html.escape(info["text"])
    out = path.with_suffix(".html")
    out.write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | PE-AIO Spec</title>
<meta name="description" content="PE-AIO data specification (YAML container): {title}">
<style>
body{{font-family:-apple-system,"Segoe UI",Roboto,"Hiragino Sans",sans-serif;line-height:1.6;color:#24292e;max-width:980px;margin:0 auto;padding:20px}}
pre{{white-space:pre-wrap;background:#f6f8fa;border:1px solid #dfe2e5;padding:16px;border-radius:6px;overflow:auto}}
nav a{{margin-right:16px}}
</style>
</head>
<body>
<nav>
<a href="../">PE-AIO Spec index</a>
<a href="{path.name}">View Raw YAML</a>
<a href="../../">PE-AIO gateway (SSOT)</a>
</nav>
<h1>{title}</h1>
<p>document_id: <code>{html.escape(str(meta['document_id']))}</code> /
version: <code>{html.escape(str(meta['version']))}</code> /
status: <code>{html.escape(str(meta['status']))}</code></p>
<pre>{body}</pre>
</body>
</html>
""", encoding="utf-8")
    return out


def check_registries() -> None:
    for reg in sorted(REGISTRY.glob("*.yml")):
        yaml.safe_load(reg.read_text(encoding="utf-8-sig"))
    spec_reg = yaml.safe_load((REGISTRY / "spec-registry.yml").read_text(encoding="utf-8-sig"))
    for entry in spec_reg.get("specifications", []):
        p = ROOT / entry["path"]
        assert p.exists(), f"registry path missing on disk: {entry['path']}"


def main() -> int:
    yamls = sorted(SPECS.glob("*.yaml"))
    assert yamls, "no YAML containers in spec/specs/"
    for path in yamls:
        info = check_container(path)
        out = render_html(path, info)
        print(f"OK {path.relative_to(ROOT)} capsules={info['capsules']} -> {out.relative_to(ROOT)}")
    # template must also parse
    tpl = SPEC / "templates" / "spec-template.yaml"
    if tpl.exists():
        check_container(tpl)
        print(f"OK {tpl.relative_to(ROOT)} (template)")
    check_registries()
    print("OK registries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
