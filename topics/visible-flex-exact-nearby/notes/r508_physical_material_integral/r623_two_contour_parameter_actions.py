"""Separate the analytic R497 coefficients and the supported R607 changes."""
from fractions import Fraction as Q

def exp_lower(x):
    term=total=Q(1)
    for i in range(1,136):
        term*=x/i
        total+=term
    return total

def ceil_str(x,p=20):
    scale=10**p
    n=-(-x.numerator*scale//x.denominator)
    return str(n//scale)+'.'+str(n%scale).zfill(p)

ratio=(1+1/(2*exp_lower(Q('.060')*355)))/exp_lower(Q('.05658')*355)
assert ratio<Q('1.891492e-9')
# The entire original model on X=3theta of width .07158.
oldj=Q('4.33')
assert oldj**2*Q('.37684')**3>1
w=Q('1.726')
D,S,G,V=map(Q,(157,'12.3','36.3',130))
for b,v in zip([D,S,G,V],map(Q,('36.019','2.814','8.355','29.28'))):assert v*oldj<b
vv=Q('8.661')+Q('1.564')**2+Q('1.325')**2
assert Q('1.64')**2*Q('.37684')>1
assert 2*w**2*(D+G)+vv*V<2850
assert w*(Q('1.564')*D+Q('1.325')*S)<453
# The true field difference on the complete narrower X width .015.
W,j=map(Q,('.612','2.090'))
assert j*j*W**3>1 and Q('.7823')**2<W
dj=Q('3e-6')/(W*W*Q('.7823'))
dx,dm,dc,dv,dp,da=map(Q,('.0103','.000018','.000010','2e-7','3.5e-7','3e-7'))
X,C,M,N=map(Q,('8.206','12.251','1.475','.79'))
P,A=Q('1.529')*w,Q('.707')*w
v=(Q('7.278')+Q('1.529')**2+Q('.707')**2)/2
dD,dS=j*dc+C*dj,j*dm+M*dj
dG=j*dx+X*dj+N/(Q('1.58')**2*Q('.242'))
dV=2*(Q('14.64')*dj+Q('3.1e-7')*j)+3*N/W
d4=Q('1e-6')*j
d5=2*(dj*(w*w*(X+C)+2*Q('14.64')*v)+j*(Q('1e-10')*(X+C)+w*w*(dx+dc)
            +2*Q('3.1e-7')*v+2*Q('14.641')*dv))
d6=dj*(P*C+A*M)+j*(dp*(C+dc)+P*dc+da*(M+dm)+A*dm)
n0=N*(1+6*(v+dv)/W+2*(1+1/Q('.242')))
def n1(w_min):return N*(P+dp)/(Q(w_min)**2*Q('.242'))
g,gp=map(Q,('1.236','24.2'));t=Q(7,2048);s=t*t
B,T,Bw,Tw=map(Q,('2.44','.86','3.1','1.2'))
new=[[gp*(d4+ratio*Q('1.64'))/16,0,(g*(d5+n0+ratio*2850)+gp*(d6+n1('.898')+ratio*453))/16],
     [0,0,ratio*66],
     [t*(d4+B*dD)+s*T*dS+ratio*(t*(Q('1.64')+Bw*D)+s*Tw*S),
      t*B*dS+s*T*dG+ratio*(t*Bw*S+s*Tw*G),
      t*(d6+n1('1.58'))+s*(d5+n0+B*dV)+ratio*(t*453+s*(2850+Bw*V))]]
old=[['1.934144',1,'188.511489'],[1,1,66],['.216998','.025817','.275796']]
pads=list(map(Q,['188.511489',66,0]))
# These are outward component sums from material-parameter-actions.json.
# Their ordinary terms include the absolute signed center and summation errors.
rows=[{"wave":"north-to-south","height":".003275124492","ordinary":["6.1408885946076e-7","2.0413979214534e-11","4.2919542873771e-10"],"high":[["1.8318911189157e-3","1.0001800001800e-95","4.0954526321509e-4"],["1.0001800001800e-95","1.0001800001800e-95","1.4338641912799e-4"],["4.7404890274691e-6","3.0320718422753e-6","3.0322391209360e-8"]]},{"wave":"south-to-north","height":".008241588182","ordinary":["1.2257730234415e-6","3.5774649787972e-11","1.1249988810193e-9"],"high":[["3.1536554353920e-3","1.0001000001000e-95","5.6709138398251e-4"],["1.0001000001000e-95","1.0001000001000e-95","1.9854509420827e-4"],["1.9649833948406e-6","1.4986977662118e-6","1.3569305613871e-8"]]}]
for row in rows:
    out=[]
    for i in range(3):
        base=Q(row['ordinary'][i])+Q('1.31e-11')*pads[i]*Q(row['height'])
        out.append(base+sum(Q(m)*n/Q(o) for m,n,o in zip(row['high'][i],new[i],old[i])))
    print(row['wave'],[ceil_str(x) for x in out])
print('width ratio',ceil_str(ratio),'three high constants',[[ceil_str(Q(x),15) for x in a] for a in new])
