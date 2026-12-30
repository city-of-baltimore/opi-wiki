"""Validation helpers for internal links in a built MkDocs site."""

from __future__ import annotations

from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from posixpath import commonpath
from urllib.parse import unquote, urlsplit

# B405: only the locally generated MkDocs sitemap is parsed, with strict shape checks below.
from xml.etree import ElementTree  # nosec B405


@dataclass(frozen=True)
class BuiltReference:
    """A parsed built-site href or src attribute and its source line."""

    target: str
    line_number: int


class _ReferenceParser(HTMLParser):
    """Collect link and asset references using HTML parsing rules."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.references: list[BuiltReference] = []

    def handle_starttag(
        self,
        tag: str,
        attrs: list[tuple[str, str | None]],
    ) -> None:
        """Record every non-empty href and src on a start tag."""

        del tag
        for name, value in attrs:
            if name.lower() in {"href", "src"} and value is not None:
                self.references.append(BuiltReference(value, self.getpos()[0]))


def extract_built_references(text: str) -> list[BuiltReference]:
    """Return parsed href and src references from one built HTML document."""

    parser = _ReferenceParser()
    parser.feed(text)
    parser.close()
    return parser.references


def _is_external_or_document_local(target: str) -> bool:
    """Return whether a reference needs no built-file resolution."""

    stripped = target.strip()
    parsed = urlsplit(stripped)
    return bool(parsed.scheme or parsed.netloc or stripped.startswith(("//", "#")))


def discover_site_base_path(site_dir: Path) -> str:
    """Return the deployment base shared by URLs in the generated sitemap."""

    locations = load_sitemap_locations(site_dir)
    if not locations:
        return "/"

    paths = [
        urlsplit(location).path for location in locations if urlsplit(location).path.startswith("/")
    ]
    if not paths:
        return "/"

    shared_path = commonpath(paths)
    if shared_path == "/":
        return shared_path
    return "/" + shared_path.strip("/") + "/"


def load_sitemap_locations(site_dir: Path) -> list[str]:
    """Return every location from one structurally valid generated sitemap."""

    sitemap = site_dir / "sitemap.xml"
    if not sitemap.exists():
        return []
    try:
        sitemap_text = sitemap.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        raise RuntimeError(f"Unable to read built sitemap: {sitemap}") from error

    return parse_sitemap_locations(sitemap_text, source=str(sitemap))


def parse_sitemap_locations(sitemap_text: str, *, source: str) -> list[str]:
    """Return every location from strict sitemap XML and name its evidence source."""

    try:
        # S314/B314: this is a generated MkDocs artifact from either disk or the
        # selected preview; strict parsing is required, and ElementTree does not
        # retrieve external resources.
        root = ElementTree.fromstring(sitemap_text)  # noqa: S314  # nosec B314
    except ElementTree.ParseError as error:
        raise RuntimeError(f"Built sitemap XML is malformed: {source}: {error}") from error

    def local_name(tag: str) -> str:
        """Return an XML element name without its optional namespace."""

        return tag.rsplit("}", maxsplit=1)[-1]

    if local_name(root.tag) != "urlset":
        raise RuntimeError(f"Built sitemap root must be <urlset>: {source}")

    url_elements = list(root)
    if any(local_name(element.tag) != "url" for element in url_elements):
        raise RuntimeError(f"Built sitemap <urlset> may contain only <url> entries: {source}")

    locations: list[str] = []
    direct_locations: set[int] = set()
    for index, url_element in enumerate(url_elements, start=1):
        location_elements = [element for element in url_element if local_name(element.tag) == "loc"]
        if len(location_elements) != 1:
            raise RuntimeError(
                f"Built sitemap <url> entry {index} must contain exactly one <loc>: {source}"
            )
        location_element = location_elements[0]
        direct_locations.add(id(location_element))
        if list(location_element):
            raise RuntimeError(
                f"Built sitemap <loc> entry {index} must contain URL text only: {source}"
            )
        location = (location_element.text or "").strip()
        if not location:
            raise RuntimeError(f"Built sitemap <loc> entry {index} is empty: {source}")
        locations.append(location)

    nested_locations = {id(element) for element in root.iter() if local_name(element.tag) == "loc"}
    if nested_locations != direct_locations:
        raise RuntimeError(f"Built sitemap contains a <loc> outside a direct <url> entry: {source}")

    if not locations:
        raise RuntimeError(f"Built sitemap contains no URL locations: {source}")
    return locations


def _built_file(html_file: Path, site_dir: Path, target_path: str, base_path: str) -> Path | None:
    """Resolve a served file, returning None for absolute paths outside the deployment."""

    if target_path.startswith("/"):
        if not target_path.startswith(base_path):
            return None
        relative_path = target_path.removeprefix(base_path)
        target = site_dir.joinpath(*relative_path.split("/")).resolve()
    else:
        target = (html_file.parent / target_path).resolve()

    if target.is_relative_to(site_dir) and (target_path.endswith("/") or target.is_dir()):
        return (target / "index.html").resolve()
    return target


def find_broken_links(site_dir: Path, *, base_path: str | None = None) -> list[str]:
    """Return broken or root-escaping references across a built site."""

    resolved_site_dir = site_dir.resolve()
    base = (base_path or discover_site_base_path(site_dir)).strip("/")
    resolved_base_path = f"/{base}/" if base else "/"
    broken: set[str] = set()
    for html_file in sorted(site_dir.rglob("*.html")):
        try:
            text = html_file.read_text(encoding="utf-8", errors="replace")
        except OSError as error:
            raise RuntimeError(f"Unable to read built HTML file: {html_file}") from error

        for reference in extract_built_references(text):
            raw = reference.target.strip()
            if _is_external_or_document_local(raw):
                continue

            path = unquote(urlsplit(raw).path)
            if not path:
                continue

            target = _built_file(html_file, resolved_site_dir, path, resolved_base_path)
            finding = f"{html_file.relative_to(site_dir)}:{reference.line_number} -> {raw}"
            if target is None:
                broken.add(f"{finding} [outside deployment base {resolved_base_path}]")
            elif not target.is_relative_to(resolved_site_dir):
                broken.add(f"{finding} [target escapes built site]")
            elif not target.is_file():
                broken.add(finding)

    return sorted(broken)
