"""Four-box exact checks for the rotational exterior and explicit tail blends."""
from fractions import Fraction as F

RPK = ("1.1602048017001125", "-.5272256742211793", ".19013924404163388")
WEIGHTS = ("1.336719679932487", "1.5955390821368434", "2.0852540485768185",
           "1.8035940837917204", ".8649277458647509", ".34749915383046737",
           ".2299757553036723")

def expbox(x, n=20):
    assert 0 <= x < 2
    term = acc = F(1)
    for k in range(1, n+1):
        term *= x/k
        acc += term
    return acc, acc + term*x/(n+1)/(1-x/(n+2))

def split(a):
    left, right = [], []
    while a:
        left.append(a[0])
        right.append(a[-1])
        a = [(v+w)/2 for v,w in zip(a,a[1:])]
    return left, right[::-1]

def boxes(a):
    left, right = split(a)
    return (*split(left), *split(right))

def fmt(lo, hi):
    # Integer thousandth bounds with conservative inclusive rounding.
    return (int(lo*1000//1), int(-((-hi*1000)//1)))

def run(q):
    R, p_end, K_end = map(q,RPK)
    raw = list(map(q,WEIGHTS))
    end = K_end*R*R/2
    beta = [v*(8*(1-p_end)-end)/sum(raw) for v in raw] + [end]
    z = [sum(beta[:k]) / k for k in range(1,9)]
    I = [F(0)]
    for v in z:
        I.append(I[-1]+v/8)
    b0,b1 = expbox(I[-1]/2)
    assert F("3.254") < R*b0 and R*b1 < F("3.255")
    assert F("1.955") < beta[0] < F("1.957")
    assert min(beta) > F(".127") and max(beta)<F("3.051")
    assert min(z)>F("1.52") and max(z)<F("2.50")
    assert F("1.82") < F(".93")*F("1.955")+F(".07")*F(".127")
    assert F(".93")*F("1.957")+F(".07")*F("3.051") < F("2.04")
    assert F("3.254")/expbox(F(".0125"))[1] > F("3.20")
    assert 2*F("1.82") / F("3.26")**2 > F(".34")
    assert 2*F("2.04") / F("3.20")**2 < F(".4")
    cs=list(map(F,("1.19","1.89","2.44","1.41")))
    cq=list(map(F,(".86","1.16","1.49","1.70")))
    for k,(bs,zs,ii) in enumerate(zip(boxes(beta),boxes(z),boxes(I))):
        l,u=F(k,4),F(k+1,4)
        pl,pu=1-u*zs[-1],1-l*zs[0]
        lam0=R*expbox((I[-1]-ii[-1])/2)[0]
        lam1=R*expbox((I[-1]-ii[0])/2)[1]
        assert lam0>0 and 1+pl>0 and min(zs)>0
        assert 4*max(bs)**2 < cs[k]**2*lam0**2*min(zs)*(1+pl)
        assert 2*max(zs) < cq[k]**2*lam0**2
        print(k,*(fmt(lo,hi) for lo,hi in ((min(bs),max(bs)),(min(zs),max(zs)),
                                            (pl,pu),(lam0,lam1))))
print("decimal literals; interval endpoints scaled by 1000")
run(F)
print("nearest IEEE binary64 input words; same scaling")
run(lambda s:F(float(s)))

