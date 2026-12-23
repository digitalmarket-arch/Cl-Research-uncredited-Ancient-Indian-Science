"""क-1.19: तन्त्रसंग्रह 2.3-6 का नियम चलाकर 24 ज्याएँ, आधुनिक मान से तुलना।
नियम: J1 दी हुई; D(k+1) = D(k) - J(k)/भाजक; J(k+1) = J(k) + D(k+1)।  त्रिज्या R = 21600/(2 pi) कला।"""
import math
R=21600/(2*math.pi)
def table(first,div):
    J=[0.0,first]; d=first
    for k in range(1,24):
        d-=J[k]/div; J.append(J[-1]+d)
    return J
def s60(a,b=0,c=0): return a+b/60+c/3600
rows=[('आर्यभट/सूर्यसिद्धान्त का मोटा रूप, भिन्न बचाकर',225,225),
      ('तन्त्रसंग्रह 2.3-6 (1500): 224;50 और 233 1/2',s60(224,50),233.5),
      ('लघुविवृति का सुधार: 224;50,22 और 233;32',s60(224,50,22),s60(233,32))]
true=[R*math.sin(math.radians(3.75*k)) for k in range(25)]
for name,f,q in rows:
    J=table(f,q); e=[abs(a-b) for a,b in zip(J,true)]
    print(f'{name}: J24={J[24]:.2f}, सबसे बड़ी भूल={max(e):.3f} कला (क्रम {e.index(max(e))}), 2 कला से कम सब: {max(e)<2}')
q=1/(2*(1-math.cos(math.radians(3.75)))); print(f'ठीक भाजक={q:.4f} = 233 कला {(q-233)*60:.2f} विकला')
d=(225-true[1])*60; print(f'225 और पहली ज्या का अंतर={d:.3f} विकला = {int(d)} विकला {(d-int(d))*60:.1f} तत्परा')
