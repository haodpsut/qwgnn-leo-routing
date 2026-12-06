"""Tach caption bang thanh caption NGAN + dong ghi chu duoi bang.

Bo sinh viet caption dang "\\caption{Phan ngan.\\TABNOTE Phan giai thich.}". Ham nay giu
phan ngan trong \\caption va dat phan giai thich ngay sau \\end{tabular}, co chu nho.
"""
import re

NOTE = "\n\\par\\smallskip{\\footnotesize\\raggedright %s\\par}"


def tach(tex):
    m = re.search(r"\\caption\{", tex)
    if not m or "\\TABNOTE" not in tex:
        return tex
    i = m.end(); d = 1; j = i
    while d:
        d += {"{": 1, "}": -1}.get(tex[j], 0); j += 1
    cap = tex[i:j - 1]
    if "\\TABNOTE" not in cap:
        return tex
    ngan, ghi = cap.split("\\TABNOTE", 1)
    tex = tex[:i] + ngan.rstrip() + tex[j - 1:]
    k = tex.index("\\end{tabular}", i) + len("\\end{tabular}")
    return tex[:k] + NOTE % ghi.strip() + tex[k:]
