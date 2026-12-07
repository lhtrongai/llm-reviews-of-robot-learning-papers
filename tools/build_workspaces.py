#!/usr/bin/env python3
"""Build one workspace per Claude run: runs/<paper>/<arm>/ with paper.txt and skill/ (A, B) or paper.txt only (C).
Usage: build_workspaces.py SAMPLE.tsv PAPERTXT_DIR RUNS_DIR
SAMPLE.tsv: label<TAB>forum_id (main1..main20, pilot1, pilot2). Also writes <arm>.prompt.md beside each workspace."""
import os, shutil, sys, hashlib
sample, txtdir, runs = sys.argv[1:4]
root = "/home/user/setup"
skills = {"armA": f"{root}/skills/A", "armB": f"{root}/skills/B"}
prompt = {"skill": open(f"{root}/prompts/run_prompt_skill.md").read(), "noskill": open(f"{root}/prompts/run_prompt_noskill.md").read()}
for line in open(sample):
    label, fid = line.split()[:2]
    for arm in ("armA", "armB", "armC"):
        ws = os.path.join(runs, label, arm)
        os.makedirs(ws, exist_ok=True)
        shutil.copy(os.path.join(txtdir, f"{fid}.txt"), os.path.join(ws, "paper.txt"))
        if arm in skills:
            dst = os.path.join(ws, "skill")
            if os.path.exists(dst):
                shutil.rmtree(dst)
            shutil.copytree(skills[arm], dst)
            p = prompt["skill"]
        else:
            p = prompt["noskill"]
        open(os.path.join(runs, label, f"{arm}.prompt.md"), "w").write(p.replace("WORKSPACE", os.path.abspath(ws)))
print("ok")
