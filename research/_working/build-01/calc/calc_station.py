# -*- coding: utf-8 -*-
# क-1.29: क्या भास्कर के श्लोक 39 (सिद्धान्तशिरोमणि, स्पष्टाधिकार) की गति वहीं शून्य होती है
# जहाँ अपोलोनियस की शर्त (अलमाजेस्ट XII.1) ग्रह को रुका हुआ बताती है?
#
# नमूना: प्रेक्षक Z, बड़े वृत्त की त्रिज्या R = 1, छोटे वृत्त (शीघ्र) की त्रिज्या r.
# बड़े वृत्त पर केन्द्र की चाल w1, छोटे वृत्त पर ग्रह की चाल w2 (दोनों मनमानी)।
import math, random

random.seed(1)

def seedha_avakalaj(R, r, w1, w2, k):
    """दिशा का सीधा निकाला हुआ अवकलज (आज का गणित)"""
    x = R + r * math.cos(k)
    y = r * math.sin(k)
    return w1 + w2 * (r * r + R * r * math.cos(k)) / (x * x + y * y)

def bhaskar39(R, r, w1, w2, k):
    """उच्च की गति − कोटिज्या(फल) × केन्द्र की गति ÷ कर्ण"""
    x = R + r * math.cos(k)
    y = r * math.sin(k)
    karna = math.hypot(x, y)
    phala = math.atan2(y, x)
    return (w1 + w2) - math.cos(phala) * w2 * R / karna

jaanche = 0
sabse_bada = 0.0
bina_vakra = 0
while jaanche < 2000:
    R = 1.0
    r = random.uniform(0.2, 0.9)
    w1 = random.uniform(0.2, 1.0)
    w2 = random.uniform(0.2, 3.0)
    k = random.uniform(0, 2 * math.pi)
    assert abs(seedha_avakalaj(R, r, w1, w2, k) - bhaskar39(R, r, w1, w2, k)) < 1e-9
    if bhaskar39(R, r, w1, w2, math.pi) >= 0:
        bina_vakra += 1          # ऐसा ग्रह कभी रुकता ही नहीं
        continue
    a, b = 0.0, math.pi          # श्लोक 39 का शून्य ढूँढो
    for _ in range(200):
        m = (a + b) / 2
        if bhaskar39(R, r, w1, w2, m) > 0:
            a = m
        else:
            b = m
    k = (a + b) / 2
    ZP = math.hypot(R + r * math.cos(k), r * math.sin(k))
    ZD = (R * R - r * r) / ZP    # उसी रेखा का दूसरा काट-बिन्दु
    aadhi_jiva = abs(ZD - ZP) / 2
    bahar = min(ZD, ZP)
    sabse_bada = max(sabse_bada, abs(aadhi_jiva / bahar - w1 / w2))
    jaanche += 1

print("जाँचे गए उदाहरण जिनमें ग्रह रुकता है:", jaanche)
print("छोड़े गए उदाहरण जिनमें ग्रह कभी नहीं रुकता:", bina_vakra)
print("अपोलोनियस के अनुपात और चालों के अनुपात का सबसे बड़ा अंतर: %.2e" % sabse_bada)
