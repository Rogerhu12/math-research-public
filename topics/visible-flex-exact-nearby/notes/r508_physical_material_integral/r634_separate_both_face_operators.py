"""Real-part reserves with both face operators kept on their own side of I+R."""
from fractions import Fraction as F
from r634_common_signed_directional import Q, thin
import json

gamma = F('4.790431')
assert (F('15.547262') + F('8.161577'))/6 + F('.555510643386')/3 + 2*F('.326893756314') < gamma
d0 = F('.528')
d = F('.53568')
K = 8192
assert F('.5714555')-F('.035771462202')-2*F('2.2')**3/(3*K*K) > d
rows = [thin(j) for j in range(36, K)]
assert all(p > d0*Q for p, _ in rows)
def up(a):
    return -((-a.numerator*10**9)//a.denominator)
def cost(L, lam):
    lam=F(lam)
    u = 2*F('.348909128983')/3 + gamma*lam/2
    h = gamma/(2*lam)
    tail = max((u+h*((d+F('4.4'))/K)**2)/d,(u+4*h)/(2*K-F('4.4')))
    finite,mode = max(((u*Q + h*F(z*z,Q))/p, j) for j,(p,z) in enumerate(rows,36) if j>=L)
    radius=max(finite,tail)
    assert radius < 1
    return [L,str(lam),mode,up(finite),up(tail),up(radius),up(1/(d0*(1-radius)))]

prices = [cost(L,s) for L,s in [(36,'.1235'),(39,'.1144'),(64,'.0884'),(128,'.0516'),
          (256,'.0321'),(355,'.024'),(512,'.0181'),(1024,'.0098'),(2048,'.0051')]]
assert prices[0][-2] < 987000000 and prices[5][-2] < 542000000
print(json.dumps(prices))
