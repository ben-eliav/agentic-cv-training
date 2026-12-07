"""Publish the syllabus-backed chapter index and GitHub-readable reading mirrors."""

import argparse
import re
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

from check_course_links import heading_slug

ROOT = Path(__file__).resolve().parents[1]
READING = ROOT / 'docs' / 'reading'
SYLLABI = ROOT / 'docs' / 'syllabi'
CHAPTER_INDEX = 'chapter-index'
STAGES = (
    ('development', 'Development'),
    ('cv', 'Computer Vision'),
    ('ml', 'Machine Learning'),
    ('deep', 'Deep Learning'),
)
CHAPTER_LINK = re.compile(r'\[([^\]]+)\]\(\.\./reading/([a-z0-9-]+)\.md\)')
INDEX_CONTENT = re.compile(
    r'(?<=<!-- chapters:start -->\n).*?(?=\n<!-- chapters:end -->)', re.DOTALL
)


class Node:
    def __init__(self, tag='', attrs=None):
        self.tag = tag
        self.attrs = dict(attrs or [])
        self.children = []


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node()
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in {'img', 'br', 'meta', 'link', 'hr', 'input', 'wbr'}:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def walk(node):
    if isinstance(node, Node):
        yield node
        for child in node.children:
            yield from walk(child)


def local_link(url):
    parts = urlsplit(url)
    if (
        not parts.scheme
        and not parts.netloc
        and parts.path.endswith('.html')
        and not parts.path.startswith('../playgrounds/')
    ):
        return urlunsplit(parts._replace(path=parts.path[:-5] + '.md'))
    return url


def math(node):
    if isinstance(node, str):
        return node
    if node.tag == 'semantics':
        for child in node.children:
            if (
                isinstance(child, Node)
                and child.tag == 'annotation'
                and child.attrs.get('encoding') == 'application/x-tex'
            ):
                return ''.join(part for part in child.children if isinstance(part, str))
    children = [math(c) for c in node.children]
    if node.tag == 'mfrac':
        return r'\frac{' + children[0] + '}{' + children[1] + '}'
    if node.tag in {'msub', 'msup'}:
        return '{' + children[0] + '}' + ('_' if node.tag == 'msub' else '^') + '{' + children[1] + '}'
    if node.tag == 'msubsup':
        return '{' + children[0] + '}_{' + children[1] + '}^{' + children[2] + '}'
    if node.tag == 'msqrt':
        return r'\sqrt{' + ''.join(children) + '}'
    if node.tag == 'munderover':
        return children[0] + '_{' + children[1] + '}^{' + children[2] + '}'
    text = ''.join(children)
    for char, command in {'∑':r'\sum ', '∞':r'\infty ', '∈':r'\in ', '≥':r'\ge ', '≤':r'\le ', '−':'-', '×':r'\times ', 'α':r'\alpha ', 'β':r'\beta ', 'θ':r'\theta '}.items():
        text = text.replace(char, command)
    if node.tag in {'mi', 'mn', 'mo', 'mtext'}:
        text = text.replace('%', r'\%').replace('⋅', r'\cdot ').replace('·', r'\cdot ')
        text = text.replace('μ', r'\mu ')
        if text in {'exp', 'log'}:
            return '\\' + text
        if node.tag == 'mtext':
            return r'\text{' + text + '}'
    return text


def render(node):
    if isinstance(node, str):
        return node
    tag = node.tag
    if tag == 'math':
        formula = math(node).strip()
        if node.attrs.get('display') == 'block':
            return '\n\n$$\n' + formula + '\n$$\n\n'
        return '$' + formula + '$'
    content = ''.join(render(c) for c in node.children)
    if tag in {'script', 'style', 'nav'}:
        return ''
    if tag in {'h1', 'h2', 'h3', 'h4'}:
        anchor = node.attrs.get('id')
        alias = ''
        if anchor and anchor != heading_slug(content):
            alias = f'<a name="{escape(anchor, quote=True)}"></a>\n\n'
        return '\n\n' + alias + '#' * int(tag[1]) + ' ' + content.strip() + '\n\n'
    if tag == 'details':
        summary = next((c for c in node.children if isinstance(c, Node) and c.tag == 'summary'), None)
        label = ''.join(render(c) for c in summary.children) if summary else 'More'
        body = ''.join(render(c) for c in node.children if c is not summary).strip()
        return '\n\n<details>\n<summary>' + label + '</summary>\n\n' + body + '\n\n</details>\n\n'
    if tag in {'p', 'div', 'section', 'figure', 'figcaption', 'ul', 'ol'}:
        return '\n\n' + content.strip() + '\n\n'
    if tag == 'summary':
        return '\n\n### ' + content.strip() + '\n\n'
    if tag == 'li':
        return '\n- ' + content.strip() + '\n'
    if tag == 'br':
        return '<br>'
    if tag == 'strong' or tag == 'b':
        return '**' + content + '**'
    if tag in {'em', 'i'}:
        return '*' + content + '*'
    if tag == 'pre':
        code = next((c for c in node.children if isinstance(c, Node) and c.tag == 'code'), None)
        language = 'python' if code and 'language-python' in code.attrs.get('class', '') else 'text'
        raw = ''.join(render(c) for c in code.children) if code else content
        return '\n\n```' + language + '\n' + raw.strip('`\n') + '\n```\n\n'
    if tag == 'code':
        return '`' + content + '`'
    if tag == 'a':
        return '[' + content.strip() + '](' + local_link(node.attrs.get('href', '')) + ')' if content.strip() else ''
    if tag == 'img':
        return '![' + node.attrs.get('alt', 'Figure') + '](' + node.attrs.get('src', '') + ')'
    if tag == 'table':
        rows = []
        for row in walk(node):
            if row.tag == 'tr':
                cells = [re.sub(r'\s+', ' ', render(c)).strip().replace('|', r'\|') for c in row.children if isinstance(c, Node) and c.tag in {'th', 'td'}]
                if cells:
                    rows.append(cells)
        if not rows:
            return ''
        width = max(map(len, rows))
        rows = [row + [''] * (width - len(row)) for row in rows]
        lines = ['| ' + ' | '.join(row) + ' |' for row in rows]
        lines.insert(1, '| ' + ' | '.join(['---'] * width) + ' |')
        return '\n\n' + '\n'.join(lines) + '\n\n'
    return content


def chapter_index(source):
    sections = []
    for slug, title in STAGES:
        syllabus = SYLLABI / f'{slug}.md'
        reading = syllabus.read_text().partition('## Topics and local reading\n')[2]
        table = reading.partition('\n## ')[0]
        rows = []
        for row in table.splitlines():
            if not row.startswith('|'):
                continue
            _, topic, reading_cell, *_ = row.split('|')
            topic = topic.strip()
            if topic == 'Topic' or reading_cell.strip().startswith('---'):
                continue
            links = CHAPTER_LINK.findall(reading_cell)
            if not links:
                raise ValueError(f'{syllabus.name}: no local chapter linked for {topic}')
            chapters = ' · '.join(
                f'<a href="{chapter}.html">{escape(label)}</a>' for label, chapter in links
            )
            rows.append(f'<tr><td>{escape(topic)}</td><td>{chapters}</td></tr>')
        if not rows:
            raise ValueError(f'{syllabus.name}: no topics and local reading table')
        sections.extend([
            f'<h2>{title}</h2>',
            f'<p><a href="../syllabi/{slug}.md">{title} syllabus</a></p>',
            '<table>',
            '<thead><tr><th scope="col">Topic</th><th scope="col">Chapters</th></tr></thead>',
            '<tbody>',
            *rows,
            '</tbody>',
            '</table>',
        ])
    updated, count = INDEX_CONTENT.subn(lambda _: '\n'.join(sections), source)
    if count != 1:
        raise ValueError(f'{CHAPTER_INDEX}.html must contain one chapter index block')
    return updated


def convert(path, source):
    document = Document()
    document.feed(source)
    nodes = list(walk(document.root))
    title = next(n for n in nodes if n.tag == 'h1')
    main = next(n for n in nodes if n.tag == 'main')
    links = []
    if path.stem != CHAPTER_INDEX:
        links.append(f'[Chapter index]({CHAPTER_INDEX}.md)')
    if path.stem != 'sources':
        links.append('[Source coverage](sources.md)')
    body = render(title) + '\n' + ' · '.join(links) + '\n\n' + render(main)
    return re.sub(r'\n{3,}', '\n\n', body).strip() + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    stale = []
    for path in sorted(READING.glob('*.html')):
        if path.name == 'index.html':
            # The old URLs have their own short forwarding pages.
            continue
        source = path.read_text()
        if path.stem == CHAPTER_INDEX:
            updated = chapter_index(source)
            if updated != source:
                if args.check:
                    stale.append(str(path.relative_to(ROOT)))
                else:
                    path.write_text(updated)
            source = updated
        target = path.with_suffix('.md')
        content = convert(path, source)
        if args.check:
            if not target.exists() or target.read_text() != content:
                stale.append(str(target.relative_to(ROOT)))
        else:
            target.write_text(content)
    if stale:
        raise SystemExit(
            'Regenerate the chapter index and reading mirrors: '
            'python tools/render_reading_markdown.py\n' + '\n'.join(stale)
        )
    action = 'verified' if args.check else 'generated'
    print(f'Chapter index and reading mirrors {action}.')


if __name__ == '__main__':
    main()
