#!/usr/bin/env python3
"""Добавляет хэш содержимого к локальным CSS, JS и изображениям в релизе."""
import hashlib
import re
import sys
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlencode, urlsplit, urlunsplit

HTML_ASSET = re.compile(r'(?P<prefix>\b(?:src|href)=["\'])(?P<url>/assets/[^"\']+)(?P<suffix>["\'])')
CSS_ASSET = re.compile(r'url\(\s*(?P<quote>["\']?)(?P<url>[^)"\']+)(?P=quote)\s*\)')


def version(url, file):
    digest = hashlib.sha256(file.read_bytes()).hexdigest()[:12]
    parts = urlsplit(url)
    query = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if k != 'v']
    query.append(('v', digest))
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))


def main(root):
    changed = 0
    for css in root.rglob('*.css'):
        def replace_css(match):
            nonlocal changed
            url = match.group('url').strip()
            if not url or url.startswith(('data:', 'http:', 'https:', '//', '#')):
                return match.group(0)
            path = unquote(urlsplit(url).path)
            file = (root / path.lstrip('/')) if path.startswith('/') else (css.parent / path)
            if not file.is_file():
                return match.group(0)
            changed += 1
            return 'url(%s%s%s)' % (match.group('quote'), version(url, file), match.group('quote'))

        css.write_text(CSS_ASSET.sub(replace_css, css.read_text(encoding='utf-8')), encoding='utf-8')

    for html in root.rglob('*.html'):
        def replace_html(match):
            nonlocal changed
            url = match.group('url')
            path = unquote(urlsplit(url).path)
            file = root / path.lstrip('/')
            if not file.is_file():
                return match.group(0)
            changed += 1
            return match.group('prefix') + version(url, file) + match.group('suffix')

        html.write_text(HTML_ASSET.sub(replace_html, html.read_text(encoding='utf-8')), encoding='utf-8')

    print('Версии обновлены: %d ссылок на ресурсы' % changed)


if __name__ == '__main__':
    main(Path(sys.argv[1] if len(sys.argv) > 1 else '.release'))
