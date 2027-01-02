#!/usr/bin/env python3
"""Validate a built static site offline: links, fragments, IDs, images and nav reach.
Usage: python3 tools/check_site.py <site-dir>   (exit 1 if anything is reported)
Reads only <site-dir>; never fetches. href/src/srcset paths may be root-relative or
relative, queries are ignored, external URLs (any scheme, //host) are skipped. /dir/
maps to dir/index.html and /page to page.html or page/index.html; with --strict-nav each page must be a
link target inside a <nav>. Fragments must name an id; #top is the implicit anchor.
"""
from __future__ import annotations
import argparse, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
PAGES, ATTRS = (".html", ".htm"), ("href", "src", "srcset")
IMGS = ("src", "alt", "width", "height")
class Doc(HTMLParser):
    """IDs, (attr, url, in_nav) refs and (src, alt, width, height) images; <template> ignored."""
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids, self.refs, self.images, self._template, self._nav = [], [], [], 0, 0
    def _open(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._template += tag == "template"
        if self._template:
            return
        a = {k.lower(): v for k, v in attrs}
        if a.get("id"): self.ids.append(a["id"] or "")
        self._nav += tag == "nav"
        self.refs += [(k, a[k] or "", self._nav > 0) for k in ATTRS if a.get(k)]
        if tag == "img":  # void element: record at its start tag, closed or not
            self.images.append(tuple(a.get(k) for k in IMGS))
    def handle_starttag(self, tag, attrs): self._open(tag, attrs)
    def handle_startendtag(self, tag, attrs):
        if tag != "template": self._open(tag, attrs)  # a self-closed <template/> wraps nothing
    def handle_endtag(self, tag):
        if tag == "template" and self._template: self._template -= 1
        elif tag == "nav" and self._nav: self._nav -= 1
def parse(path: Path) -> Doc:
    doc = Doc(); doc.feed(path.read_text(encoding="utf-8", errors="replace")); doc.close(); return doc
def resolve(site: Path, page: Path, url: str) -> tuple[Path | None, str]:
    """Resolve a reference: external URLs give (None, ""), missing targets (None, path)."""
    raw = url.strip()
    parts = urlsplit(raw)
    if parts.netloc or (parts.scheme and not raw.startswith("//")): return None, ""
    rel = unquote(parts.path)
    if not rel: return page, ""
    stack = [] if rel.startswith("/") else [p for p in page.parent.relative_to(site).parts if p != "."]
    for part in rel.split("/"):  # '..' past the root is clamped there, like a web server
        if part == "..": stack = stack[:-1]
        elif part not in ("", "."): stack.append(part)
    base, name = site.joinpath(*stack), "/" + "/".join(stack)
    if rel.endswith("/"):
        return (base / "index.html", "") if (base / "index.html").is_file() else (None, name + "/")
    if base.is_file(): return base, ""
    if base.suffix.lower() in PAGES: return None, name
    for candidate in (base / "index.html", Path(str(base) + ".html")):
        if candidate.is_file(): return candidate, ""
    return None, name
def validate(site: Path, strict_nav=False) -> list[str]:
    """Validate every HTML document under site; one message per problem."""
    site = site.resolve()
    pages = sorted(p for p in site.rglob("*") if p.is_file() and p.suffix.lower() in PAGES)
    docs = {page: parse(page) for page in pages}
    errors, nav_reached = [], set()
    for page, doc in docs.items():
        where = page.relative_to(site).as_posix()
        errors += [f"{where}: duplicate id '{i}'" for i in dict.fromkeys(doc.ids) if doc.ids.count(i) > 1]
        for attr, value, in_nav in doc.refs:
            urls = [p.split()[0] for p in value.split(",") if p.split()] if attr == "srcset" else [value]
            for url in urls:
                target, broken = resolve(site, page, url)
                if broken: errors.append(f"{where}: broken {attr} '{url}'")
                elif target is not None:
                    if in_nav and target.suffix.lower() in PAGES: nav_reached.add(target)
                    frag = urlsplit(url.strip()).fragment
                    if "#" in url and frag and target.suffix.lower() in PAGES and frag != "top":
                        ids = docs[target].ids if target in docs else []
                        if frag not in ids and unquote(frag) not in ids:
                            errors.append(f"{where}: missing fragment '#{frag}' in {attr} '{url}'")
        for src, alt, width, height in doc.images:
            src = src or ""
            if alt is None: errors.append(f"{where}: image missing alt: '{src}'")
            if src.lower().split("?", 1)[0].endswith(".webp") and not (width and height):
                errors.append(f"{where}: WebP image missing width/height: '{src}'")
    if strict_nav:
        errors += [f"{p.relative_to(site).as_posix()}: not linked from any <nav>" for p in pages if p not in nav_reached]
    return errors
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("site", type=Path, help="directory of built static HTML")
    parser.add_argument("--strict-nav", action="store_true")
    args = parser.parse_args(argv)
    site = args.site.resolve()
    if not site.is_dir(): parser.error(f"not a directory: {args.site}")
    errors = validate(site, args.strict_nav)
    print("\n".join(errors) if errors else f"OK: {site}")
    return bool(errors)
if __name__ == "__main__":
    sys.exit(main())
