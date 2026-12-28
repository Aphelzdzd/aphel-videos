#!/usr/bin/env python3
"""Find words in a script or caption that touch TikTok's rules (see TIKTOK_RULES.md).
Usage: tiktok_check.py <file or text> ...   Exit 1 = something red was found. It reads words only, never the pictures."""
import os, re, sys
RED = {
    'alcohol / bars': r'alak|inuman|umiinom|inumin|beer|lasing|lasheng|drunk|tagay|tagayan|red horse|gin|vodka|whisk(?:e)?y|cocktails?|bars?|clubs?|clubbing|drink responsibly',
    'smoking / drugs': r'vapes?|vaping|yosi|sigarilyo|cigarettes?|shabu|marijuana|droga|drugs?',
    'gambling': r'casino|sugal|sabong|e-?sabong|lotto|pustahan|taya(?:an)?|betting|scatter',
    'fireworks / weapons': r'boga|paputok|firecrackers?|fireworks|baril|guns?|bomba|bombs?|nuclear',
    'body / sexual': r'sexy|sex|hubad|nude|bastos|malaswa',
    'violence / death': r'pinatay|patayan|pugot|dugo|bangkay|suicide|nagpakamatay|corpse',
    'insults': r'pangit|bobo|tanga|bakla|negro|taba(?:ng)?|baboy|skwater|squatter',
}
YELLOW = {
    'students or children (no drinks, dates or dares with them)': r'studyante|estudyante|students?|bata|mga bata|kids?|children|minor',
    'may sound like an ad': r'libreng|libre|free entrance|promo|discount|murang|mura|punta na|visit now|bili na',
    'elections / government': r'eleksyon|halalan|election|boto|iboto|corrupt|korap|gobyerno',
    'health / disaster claims': r'gamot|cure|lunas|lindol|earthquake|bakuna|vaccine',
    'dares': r'challenge|i-?try mo|subukan mo',
}
def scan(text):
    n = 0
    for level, table in (('RED', RED), ('YELLOW', YELLOW)):
        for why, words in table.items():
            hit = sorted({m.lower() for m in re.findall(rf'(?<![\w-])(?:{words})(?![\w-])', text, re.I)})
            if hit:
                print(f'  {level:6} {why}: {", ".join(hit)}'); n += level == 'RED'
    if not n: print('  no red words (still look at the pictures: TIKTOK_RULES.md)')
    return n
if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    bad = 0
    for a in sys.argv[1:]:
        f = os.path.isfile(a); print(a if f else a[:60] + ('...' if len(a) > 60 else ''))
        bad += scan(open(a, encoding='utf-8').read() if f else a)
    sys.exit(bool(bad))
