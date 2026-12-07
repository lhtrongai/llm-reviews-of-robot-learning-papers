#!/usr/bin/env python3
"""Make the paper text a reviewer model reads.

Usage: deidentify.py IN.pdf OUT.txt
Text comes from `pdftotext -layout`. Rules (same as the CoRL study):
- keep the title and all body text;
- replace every URL or bare web address with "[link removed]";
- drop arXiv margin stamp lines (arXiv:XXXX.XXXXXvN [cs.XX] date);
- drop lines with an e-mail address or "corresponding author";
- drop the Acknowledgments section (up to the next heading such as References or Appendix).
ICLR submissions are anonymous, so there is no author block to remove.
"""
import re
import subprocess
import sys

URL = re.compile(
    r"(https?://\S+|www\.\S+|\b[\w.-]+\.(?:com|org|io|net|edu|ai|science|dev|page|site|html)\b(?:/\S*)?)",
    re.I,
)
ARXIV_STAMP = re.compile(r"^\s*arXiv:\d{4}\.\d{4,5}v\d+\s*\[[\w.-]+\]", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
CORR = re.compile(r"corresponding author", re.I)
ACK = re.compile(r"^\s*(\d+(\.\d+)*\s+|[A-Z]\s+)?acknowledg(e)?ments?\b\.?\s*$", re.I)
NEXT_HEAD = re.compile(
    r"^\s*((\d+(\.\d+)*|[A-Z])\s+)?(references|bibliography|appendix|appendices|reproducibility statement|ethics statement|impact statement|broader impacts?|supplementary material)\b",
    re.I,
)


def clean(text: str) -> str:
    out, in_ack = [], False
    for line in text.splitlines():
        if in_ack:
            if NEXT_HEAD.match(line):
                in_ack = False
            else:
                continue
        if ACK.match(line):
            in_ack = True
            continue
        if ARXIV_STAMP.match(line) or EMAIL.search(line) or CORR.search(line):
            continue
        out.append(URL.sub("[link removed]", line))
    return "\n".join(out) + "\n"


def main():
    src, dst = sys.argv[1], sys.argv[2]
    raw = subprocess.run(["pdftotext", "-layout", src, "-"], check=True, capture_output=True).stdout.decode("utf-8", "replace")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(clean(raw))


if __name__ == "__main__":
    main()
