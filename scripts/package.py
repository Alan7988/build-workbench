"""Build or verify portable exports with Python 3.9+ standard library."""
import argparse
import io
import re
import subprocess
import zipfile
from pathlib import Path
from posixpath import normpath

root = Path(__file__).resolve().parents[1]
names = ['SKILL.md', 'references/engineering.md', 'references/interface.md',
         'references/software.md', 'references/delivery.md', 'references/examples.md',
         'references/learn.md', 'assets/workflow-card.md', 'agents/openai.yaml', 'LICENSE']


def build():
    files = {n: (root / n).read_text(encoding='utf-8').replace(chr(13), '').encode('utf-8')
             for n in names}
    sections = []
    for name, body in files.items():
        if not name.endswith('.md'):
            continue
        text = body.decode('utf-8')
        def inline(m):
            loc, _, anchor = m[2].partition('#')
            dest = normpath(str(Path(name).parent.as_posix()) + '/' + loc)
            if dest not in files:
                raise SystemExit('Missing linked file: ' + dest)
            if anchor and not any(line.lstrip('# ') == anchor for line in
                                  files[dest].decode().splitlines() if line.startswith('#')):
                raise SystemExit('Missing heading: ' + m[2])
            return m[1] + '（见 ' + dest + '）'
        sections.append('【' + name + '】' + chr(10) +
                        re.sub(r'\[([^\]]+)\]\(([^)]+)\)', inline, text))
    intro = '易造工作台构建师 · 通用版。各章节已内嵌，按本次请求选择使用。无需安装插件。仅使用当前客户端实际具备且已授权的能力。'
    full = (chr(10) * 2).join([intro] + sections + [files['LICENSE'].decode()])
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        for name, body in files.items():
            z.writestr(zipfile.ZipInfo('build-workbench/' + name), body)
    return {'portable/workbench.txt': full.encode('utf-8'),
            'portable/build-workbench.zip': buf.getvalue()}, files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--tracked', action='store_true')
    args = parser.parse_args()
    outputs, files = build()
    quick = (root / 'portable/quick-start.txt').read_text(encoding='utf-8')
    for mode in ('快速修改', '功能迭代', '产品开发', '发布验收'):
        if mode not in quick or mode.encode('utf-8') not in files['SKILL.md']:
            raise SystemExit('Missing mode: ' + mode)
    with zipfile.ZipFile(io.BytesIO(outputs['portable/build-workbench.zip'])) as z:
        if z.testzip() or len(z.namelist()) != len(files):
            raise SystemExit('Bad archive')
        for name, body in files.items():
            if z.read('build-workbench/' + name) != body:
                raise SystemExit('Bad archive member: ' + name)
    for name, body in outputs.items():
        p = root / name
        if args.check or args.tracked:
            if not p.exists() or p.read_bytes() != body:
                raise SystemExit('Missing or stale: ' + name)
        else:
            p.parent.mkdir(exist_ok=True)
            p.write_bytes(body)
    if args.tracked:
        expected = set(files) | set(outputs) | {'scripts/package.py', 'README.md', 'portable/quick-start.txt'}
        tracked = set(subprocess.check_output(['git', 'ls-files'], cwd=root, text=True).splitlines())
        if expected - tracked:
            raise SystemExit('Not tracked: ' + str(sorted(expected - tracked)))
    print('OK: checked local references and portable files')


if __name__ == '__main__':
    main()
