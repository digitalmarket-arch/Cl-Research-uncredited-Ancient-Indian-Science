p='/tmp/claude-0/s/785700075280/scratchpad/briefs/05-dhatu-rasayan.md'
t=open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    n=t.count(a)
    assert n==1,(n,a[:70])
    t=t.replace(a,b)
rep("**1. What India did (level प्रयोग, supported by text, archaeology and an eyewitness):**",
    "**1. What India did (level प्रयोग, supported by text, by archaeology, and by a report of 1850 taken down from the last man who knew the work):**")
rep("- *Eyewitness, almost never quoted*: **Captain J. C. Brooke, \"Notes on the Zinc Mines of Jawar\", JASB 19 (1850), 212-215**",
    "- *Report from hearsay, by a man who was on the spot* (corrected: not an eyewitness of the smelting): **Captain J. C. Brooke, \"Notes on the Zinc Mines of Jawar\", JASB 19 (1850), 212-215**")
rep("One old man of the place was left who knew the work. Crucibles 8 or 9 inches high",
    "One old man of the place was left who knew the work. **Seen by Brooke himself**: the ruins, the hills of ash, the ore broken with a hammer, old crucibles. **Told him by the old man**: how the smelting went. The note was used later by Ball 1886 (p. 323) and cited by Hoover 1912, so do not call it forgotten. Crucibles 8 or 9 inches high")
rep("Compare the size with रसरत्नसमुच्चय 10.23-24 (work out the अङ्गुल yourself, and say which reading you follow).",
    "Compare the size with रसरत्नसमुच्चय 10.23-24: a neck of 6 inches is 15.24 cm, that is 8 अङ्गुल at 1.905 cm or 12 at 1.27 cm; this is only a hint for the reading, not a proof (say which reading you follow).")
rep("2. **Bristol (William Champion; patent 1738, works about 1743)**, seen by Richard Watson about 1766:",
    "2. **Bristol (William Champion; patent 1738, works about 1743)**. The sources disagree on the patents: modern authors name William Champion's of 1738; Percy 1861, p. 520 (`metallurgyartofe00percrich`), searched and found *John* Champion's of 13 September 1739 (no. 569, not on zinc) and of 28 July 1758 (no. 726, zinc from blende), and none of 1743. Say that the patent text was not opened. The works were seen by Richard Watson about 1766:")
rep("he went *there*, came home with the art \"quemadmodum venditavit\" (as he boasted) and hid it |",
    "he went *there*, came home with the art \"quemadmodum venditavit\" (as he boasted) and hid it. The passage stands at p. 312 in the print of 1780; Beckmann's note says p. 321 (a slip of figures or another print) |")
open(p,'w',encoding='utf-8').write(t)
print('ok',len(t.encode()))
