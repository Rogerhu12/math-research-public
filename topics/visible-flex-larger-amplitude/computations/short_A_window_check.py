"""Lower bound for the literal short-A circular-sector travel before its quintic tail."""
from mpmath import iv
iv.dps = 30
I = iv.mpf
W, PC, L, R0 = map(I, ('1.3859281964837653', '.8010943018221144', '.02',
                       '.8590125446526646'))
beta = list(map(I, ('-4.783275276183692', '-2.343454979354222', '6.021432729541594',
                    '-.24828328884301643', '-.2699991271766052')))
C, omega = I('3.6'), I('.2')
ri = R0+omega*(1-iv.cos(C*L))/C
a = -omega*iv.sin(C*L)-PC
b = 2*a-W*omega*C*iv.cos(C*L)
intP = PC+a/3+b/12+beta[0]/30-sum(24*beta[j]/(j*iv.pi)**4 for j in (2,4))
v = W*(1-PC**2)/(ri-W*intP)
assert iv.cos(C*L)*omega*C > I('.71') and ri < I('.86')
def slice_(sl, sr):
    t=(I([sl.a,sr.b])-L)/W
    B=sum(bj*iv.cos(j*iv.pi*t) for j,bj in enumerate(beta))
    Bp=-sum(j*iv.pi*bj*iv.sin(j*iv.pi*t) for j,bj in enumerate(beta))
    f=a+b*t+t*t*B
    fp=b+2*t*B+t*t*Bp
    P=PC+(1-t)**2*f+v*t*t*(1-t)*(I('1.5')-I('2.5')*t)
    Pt=(1-t)**2*fp-2*(1-t)*f+v*(3*t-12*t*t+10*t**3)
    return P,-Pt/W
# The source-integral normalization is exact here, using
# integral t^2(1-t)^2*cos(j*pi*t) = -12(1+(-1)^j)/(j*pi)^4 for j>0.
for left,right,lo in (('.02','.08','.495'),('.08','.158','.369')):
    left,right=I(left),I(right)
    for i in range(256):
        P,acc=slice_(left+(right-left)*i/256,left+(right-left)*(i+1)/256)
        assert abs(P)<I('.09') and acc>I(lo), (P,acc)
Rmax=ri+I('.138')*I('.09')
assert Rmax<I('.873')
assert I('.71')>Rmax*I('.90')**2
assert I('.495')>Rmax*I('.75')**2
assert I('.369')>Rmax*I('.65')**2
lower=(I('.02')*I('.90')+I('.06')*I('.75')+I('.078')*I('.65'))/omega
assert lower>I('.56849') and lower>iv.pi/2-I('1.02')
print('A_omega(0,.158) >= .56849 > pi/2 - 1.02; |p| < .09; omega=.2')
