# Builds the GPT and Carbon packages of the ICLR 2027 study (GPT/Carbon run session) on the author's computer.
# Run from the device shell:  python3 -I build_packages.py <Downloads dir> <papers dir>
# <papers dir> holds main1.txt..main20.txt, pilot1.txt, pilot2.txt (deidentified paper text from setup session)
# and hashes.tsv (id <tab> sha256) from setup session. Skill files are copied from the CoRL GPT package
# (same commits; hashes checked below). Never overwrites a workspace that already has review.md.
import hashlib, os, shutil, sys

DL = sys.argv[1]
PAPERS = sys.argv[2]
WIN_DL = r'<WORKDIR>'
GPT = os.path.join(DL, 'gpt_runs')
CARBON = os.path.join(DL, 'carbon_runs')
PROMPTS = os.path.join(GPT, '_prompts')
IDS = [f'main{i}' for i in range(1, 21)] + ['pilot1', 'pilot2']
CARBON_IDS = [f'main{i}' for i in range(1, 6)]

SKILL_SRC = {'A': os.path.join(DL, 'corl_gpt_runs', 'main1', 'armA', 'skill'),
             'B': os.path.join(DL, 'corl_gpt_runs', 'main1', 'armB', 'skill')}
SKILL_HASH = {  # first 16 hex of sha256, from the CoRL task page and the repo commits
    'A': {'SKILL.md': '2ea8800ef61b100b', 'CALIBRATION.md': '48f6c7decd09f53f'},
    'B': {'SKILL.md': '07c1609475c5356b', 'CALIBRATION.md': '35f879e1d99387bd',
          'references/catalog-views.md': 'c696ee7a774dd387',
          'references/complaint-catalog.md': '681f1822c9411464',
          'references/venue-review-criteria.md': '602f3b8426db55b7'}}
MERGED_HASH = {'A': '7b01c7fa4e979ac2', 'B': '6aef50dca9df73a7'}
TEMPLATE_HASH = {'gpt_skill_template.md': 'f64e75ec00f3edb7', 'gpt_noskill_template.md': '493fbe3a69af212c',
                 'carbon_template.md': '39cd7a1a163153d9'}


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def die(msg):
    print('STOP:', msg)
    sys.exit(1)


def write_ascii(path, text):
    text.encode('ascii')  # prompts must be pure ASCII, no BOM
    with open(path, 'w', encoding='ascii', newline='') as f:
        f.write(text)


# checks
for arm, files in SKILL_HASH.items():
    for rel, h in files.items():
        p = os.path.join(SKILL_SRC[arm], rel)
        if sha(p)[:16] != h:
            die(f'skill {arm} {rel} hash mismatch')
    have = sorted(os.path.relpath(os.path.join(r, f), SKILL_SRC[arm]).replace(os.sep, '/')
                  for r, _, fs in os.walk(SKILL_SRC[arm]) for f in fs)
    if have != sorted(files):
        die(f'skill {arm} file list {have}')
for arm, h in MERGED_HASH.items():
    if sha(os.path.join(CARBON, f'skill_arm{arm}_merged.md'))[:16] != h:
        die(f'merged skill {arm} hash mismatch')
tpl = {}
for name, h in TEMPLATE_HASH.items():
    p = os.path.join(PROMPTS, name)
    if sha(p)[:16] != h:
        die(f'template {name} hash mismatch')
    tpl[name] = open(p, encoding='ascii').read()

expected = {}
with open(os.path.join(PAPERS, 'hashes.tsv'), encoding='utf-8') as f:
    for line in f:
        parts = line.strip().split('\t')
        if len(parts) >= 2 and parts[0] in IDS:
            expected[parts[0]] = parts[1].lower()
for pid in IDS:
    p = os.path.join(PAPERS, f'{pid}.txt')
    if not os.path.exists(p):
        die(f'missing {p}')
    if pid not in expected or len(expected[pid]) < 16 or not sha(p).startswith(expected[pid]):
        die(f'{pid} paper hash does not match hashes.tsv')

manifest = []
# GPT package
for pid in IDS:
    for arm in 'ABC':
        ws = os.path.join(GPT, pid, f'arm{arm}')
        if os.path.exists(os.path.join(ws, 'review.md')):
            die(f'{ws} already has review.md')
        if os.path.exists(ws):
            shutil.rmtree(ws)
        os.makedirs(ws)
        shutil.copyfile(os.path.join(PAPERS, f'{pid}.txt'), os.path.join(ws, 'paper.txt'))
        if arm != 'C':
            shutil.copytree(SKILL_SRC[arm], os.path.join(ws, 'skill'))
        win_ws = WIN_DL + '\\gpt_runs\\' + pid + '\\arm' + arm
        t = tpl['gpt_noskill_template.md' if arm == 'C' else 'gpt_skill_template.md']
        write_ascii(os.path.join(GPT, pid, f'arm{arm}.prompt.md'), t.replace('WORKSPACE', win_ws))
# Carbon package
for pid in CARBON_IDS:
    d = os.path.join(CARBON, pid)
    os.makedirs(d, exist_ok=True)
    for arm in 'AB':
        if os.path.exists(os.path.join(d, f'arm{arm}', 'response.md')):
            die(f'{pid} arm{arm} already has response.md')
    shutil.copyfile(os.path.join(PAPERS, f'{pid}.txt'), os.path.join(d, 'paper.txt'))
    for arm in 'AB':
        t = tpl['carbon_template.md']
        t = t.replace('SKILLFILE', WIN_DL + f'\\carbon_runs\\skill_arm{arm}_merged.md')
        t = t.replace('PAPERFILE', WIN_DL + f'\\carbon_runs\\{pid}\\paper.txt')
        write_ascii(os.path.join(d, f'arm{arm}.prompt.md'), t)

for top in (GPT, CARBON):
    for r, ds, fs in os.walk(top):
        ds[:] = [x for x in ds if x not in ('_runs', 'codex_home', 'harness')]
        for f in sorted(fs):
            if f == 'MANIFEST.tsv':
                continue
            p = os.path.join(r, f)
            manifest.append(f'{os.path.relpath(p, DL)}\t{sha(p)}\t{os.path.getsize(p)}')
    with open(os.path.join(top, 'MANIFEST.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(m for m in manifest if m.startswith(os.path.basename(top))) + '\n')
print('built', len(IDS), 'papers x A,B,C (GPT) and', len(CARBON_IDS), 'papers x A,B (Carbon)')
for top in (GPT, CARBON):
    print(os.path.basename(top), 'MANIFEST', sha(os.path.join(top, 'MANIFEST.tsv'))[:16])
