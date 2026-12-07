# Rewrites only the prompt files of the GPT and Carbon packages from the current templates (GPT/Carbon run session).
# Workspaces are not touched. Usage: python3 -I regen_prompts.py <Downloads dir>
import hashlib, os, sys
DL = sys.argv[1]; WIN = r'<WORKDIR>'
P = os.path.join(DL, 'gpt_runs', '_prompts')
H = {'gpt_skill_template.md': 'f64e75ec00f3edb7', 'gpt_noskill_template.md': '493fbe3a69af212c', 'carbon_template.md': '39cd7a1a163153d9'}
t = {}
for n, h in H.items():
    b = open(os.path.join(P, n), 'rb').read()
    assert hashlib.sha256(b).hexdigest().startswith(h), n
    t[n] = b.decode('ascii')
def w(path, text):
    text.encode('ascii')
    open(path, 'w', encoding='ascii', newline='').write(text)
n = 0
for pid in [f'main{i}' for i in range(1, 21)] + ['pilot1', 'pilot2']:
    for arm in 'ABC':
        ws = WIN + '\\gpt_runs\\' + pid + '\\arm' + arm
        w(os.path.join(DL, 'gpt_runs', pid, f'arm{arm}.prompt.md'),
          t['gpt_noskill_template.md' if arm == 'C' else 'gpt_skill_template.md'].replace('WORKSPACE', ws)); n += 1
for pid in [f'main{i}' for i in range(1, 6)]:
    for arm in 'AB':
        s = t['carbon_template.md'].replace('SKILLFILE', WIN + f'\\carbon_runs\\skill_arm{arm}_merged.md').replace('PAPERFILE', WIN + f'\\carbon_runs\\{pid}\\paper.txt')
        w(os.path.join(DL, 'carbon_runs', pid, f'arm{arm}.prompt.md'), s); n += 1
print('rewrote', n, 'prompt files')
