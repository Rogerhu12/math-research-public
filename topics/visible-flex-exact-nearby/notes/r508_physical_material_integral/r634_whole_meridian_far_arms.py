"""Two complete endpoint arms on the original physical 0..354 trace subspaces."""
from fractions import Fraction as F
from math import factorial,isqrt

def q(s): return F(str(s))
def rt(x):
    den=1<<60
    z=isqrt((x.numerator*den**2)//x.denominator)
    return F(z+1,den)
def exp_bounds(x):
    # Reduction by integral powers of two: Taylor applied only on [0,1].
    if x<0: raise ValueError('negative argument')
    n=0
    while x>1:
        n+=1
        x/=2
    s=sum(x**j/factorial(j) for j in range(33))
    t=s+x**33/factorial(33)/(1-x/34)
    # Fixed-point enclosures, including for the reduced product.
    den=1<<150
    lo=lambda x:F((x*den).__floor__(),den)
    hi=lambda x:F((x*den).__ceil__(),den)
    a,b=lo(s),hi(t)
    for _ in range(n): a,b=lo(a*a),hi(b*b)
    return a,b
def expu(x): return exp_bounds(x)[1]

def pars(e,radial):
    m=(q('.8103879867'),q('.9015611125'))[e]
    M=(q('1.529222600'),q('1.139416560'))[e]
    B=(q('8.248127'),q('1.057009'))[e]
    rb=q('.0032'); ro=q('.000865'); z=q('1.031')
    b0=(q('5.75'),q('7.81'))[e]
    assert exp_bounds(b0)[0] > q('1.671')/(B*(q('.00384893')-rb))
    ls={q('.00075'):q('2.02'),q('.0007'):q('1.66'),
        q('.000312'):q('.449'),q('.000273'):q('.381')}[radial]
    assert exp_bounds(ls)[0] > ro/(ro-radial)
    dp=z*z*radial*B*expu(z*radial/rb*b0)+M*(expu(q('.0305')*ls)-1)
    return m-dp,M+dp

def measure(side,J):
    opp=1-side; mu=(398,1034); kt=(25,60); K=354
    sz=q('.00075'); hi=q('.00070'); eps=sz-hi
    Ain=(q('.000495'),q('.000585'))[side]
    bout=(q('.000311'),q('.000273'))[side]
    alpha=(q('.000285'),q('.000250'))[side]
    assert pars(side,hi)[0]*hi>Ain and pars(side,sz)[1]<q('1.66')
    read=(q('.000312'),q('.000273'))[side]
    assert pars(opp,read)[1]*bout<(Ain-q('.00002'))*q('.7654')
    assert q('1.008')*q('1.66')*q('1.977')<q('3.4')
    assert q('.919')*q('.81038')/q('5.227')>q('.14')
    assert rt(q('1.593')*q('7.278'))/pars(side,hi)[0]<5
    assert rt(q('1.529223'))<q('1.237')
    assert q('.9109')/q('5.227')>q('.174') and q('.31')**2<q('.174')*q('1.0019')*q('.612')
    assert q('1.017')*q('1.977')<q('2.011')
    e0=q('2.71828')
    assert exp_bounds(F(1))[0]>e0
    lens=q('.005999'); lp=q('.00055')
    c=rt(F(2)/q('.14'))*expu(sz*q('3.4')*K)
    i_lift=c*rt(1/lens+lens/3+kt[side]*lens*lens*(3*q('3.4')*K)**2/12)
    o_lift=rt(1/lp+lp/3+kt[side]*lp**2*(3/(e0*eps))**2/12)
    pz=rt(F(2))*mu[side]*i_lift*o_lift
    inc=max(5*q('1.237')*pz, q('1.3')*expu(q('.0054')*K)/q('.31'),
            q('.024495')*3*K*q('2.011')*expu(q('.0054')*K)*4)
    mid=13000000*inc
    # y and p_Z at the outgoing true root in normalized optical coordinates.
    assert rt(q('1.593')*q('7.278'))/(q('1.3')*q('.899'))<q('4.3')
    assert pars(opp,read)[1]/q('.781')/q('.899')<q('2.5')
    assert q('.899')**2<q('.81038') and q('.781')**2<q('1.0019')*q('.612')
    y=q('4.3')*mid; p=q('2.5')*mid; lf=q('.00034')
    ly=rt(F(2))*y*rt(1/lf+lf/3+kt[opp]*lf**2*(3*rt(F(2))/(e0*(bout-alpha)))**2/12)
    # Fixed positive high-test length: no need for the optimal cube root.
    l={45000:q('.00017'),524288:q('.000035')}[J]
    assert l<lens and alpha*J>F(7,6)
    Lh=3*rt(1/l+l/3+kt[opp]*(3*J)**2*l*l/12)+30000*l*rt(F(kt[opp],12))
    jpow={45000:6,524288:10}[J];assert jpow**6>=1+J
    fac=rt(F(2))*jpow/q('.44')/exp_bounds(alpha*J)[0]
    return fac*(mu[opp]*ly*Lh+3*rt(F(2))*p),pz
def main():
    T=[measure(s,45000)[0] for s in range(2)]
    R=[measure(s,524288)[0] for s in range(2)]
    print('full arms',*[float(x) for x in T], 'far arms',*[float(x) for x in R])
    err=50*(R[0]*T[1]+T[0]*R[1])
    print('mixed and far feedback',float(err))
    assert R[0]<q('7.59e-41') and R[1]<q('9.21e-33')
    assert T[0]<q('4.39e18') and T[1]<q('2.77e19')
    assert err<q('2.021e-12')
if __name__=='__main__': main()
