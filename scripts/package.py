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
         'references/learn.md', 'assets/workflow-card.md', 'assets/visual-studies.html',
         'assets/interaction-physics.js', 'assets/motion-study.html',
         'assets/pattern.png', 'assets/ledger.png', 'agents/openai.yaml', 'LICENSE']


def skill_bytes(path):
    # Never normalize image bytes, including the CR/LF in the PNG signature.
    data = path.read_bytes()
    return data if path.suffix == '.png' else data.replace(b'\r\n', b'\n')


def build():
    files = {n: skill_bytes(root / n) for n in names}
    if b'src="./interaction-physics.js"' not in files['assets/motion-study.html']:
        raise SystemExit('Motion study must use its packaged local spring module')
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
            if dest.endswith(('.png', '.html', '.js')):
                return m[1]
            return m[1] + '（见 ' + dest + '）'
        sections.append('【' + name + '】' + chr(10) +
                        re.sub(r'\[([^\]]+)\]\(([^)]+)\)', inline, text))
    intro = '易造工作台构建师 · 通用版。只用已授权的能力。先读开头四步，再按任务选读。没有附件也能用，网页静置动效的独立代码在末尾。'
    # Preserve the reviewed implementation for clients unable to read JS attachments.
    module = files['assets/interaction-physics.js'].decode('utf-8')
    first = module.index('  function idleCue(')
    last = module.index('  return Object.freeze({ spring, magnet, idleCue });', first)
    snippet = module[first:last].rstrip()
    sections.append('【可选 · 网页静置动效】\n只在新做网页或 WebView 时按需复制到本地脚本，保留文末许可。配合上方 .relief 示例，将调用中的 WorkbenchMotion.idleCue 换成 idleCue，保留其余参数。不要在对话环境里执行。\n\n```js\n' + snippet + '\n```')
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
    skill = files['SKILL.md'].decode('utf-8')
    lead = skill.split('## 先选做法', 1)[0]
    bullets = re.findall(r'^[1-4]\. .+$', lead, re.MULTILINE)
    if len(bullets) != 4 or len(quick) > 900:
        raise SystemExit('Keep four visual steps and a short standalone prompt.')
    core = chr(10).join(bullets)
    for label, text in [('SKILL.md', skill), ('quick-start', quick),
                        ('workbench.txt', outputs['portable/workbench.txt'].decode('utf-8'))]:
        if text.count(core) != 1 or core not in text[:1100]:
            raise SystemExit('Missing, duplicated or late visual steps: ' + label)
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
        expected = set(files) | set(outputs) | {
            'scripts/package.py', 'scripts/install.py', 'scripts/check_install.py',
            'scripts/check_motion.cjs', 'README.md', 'INSTALL.md', 'portable/quick-start.txt',
        }
        tracked = set(subprocess.check_output(['git', 'ls-files'], cwd=root, text=True).splitlines())
        if expected - tracked:
            raise SystemExit('Not tracked: ' + str(sorted(expected - tracked)))
    print('OK: checked local references and portable files')


if __name__ == '__main__':
    main()
