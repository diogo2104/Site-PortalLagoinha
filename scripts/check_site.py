"""Check local HTML resource references and duplicate external scripts."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ('href', 'src') and value:
                self.references.append((tag, name, value, self.getpos()[0]))


def check(root):
    root = root.resolve()
    problems = []
    for page in sorted(root.rglob('*.html')):
        parser = Page()
        parser.feed(page.read_text(encoding='utf-8-sig'))
        scripts = set()
        for tag, name, value, line in parser.references:
            url = urlsplit(value.strip())
            if url.scheme or url.netloc or not url.path:
                continue
            path = unquote(url.path)
            target = ((root / path.lstrip('/')) if path.startswith('/') else (page.parent / path)).resolve()
            where = f'{page.relative_to(root)}:{line}'
            if not target.is_relative_to(root):
                problems.append(f'{where}: path escapes public directory: {value}')
                continue
            if target.is_dir():
                target = target / 'index.html'
            if not target.is_file():
                problems.append(f'{where}: missing resource: {value}')
            if tag == 'script' and name == 'src':
                if target in scripts:
                    problems.append(f'{where}: duplicate script: {value}')
                scripts.add(target)
    return problems


if __name__ == '__main__':
    root = Path(sys.argv[1] if len(sys.argv) > 1 else 'public')
    if not root.is_dir() or not any(root.rglob('*.html')):
        sys.exit('No HTML pages found')
    findings = check(root)
    for finding in findings:
        print(finding)
    print(f'HTML resource check: {len(findings)} finding(s). External URLs not checked.')
    sys.exit(bool(findings))
