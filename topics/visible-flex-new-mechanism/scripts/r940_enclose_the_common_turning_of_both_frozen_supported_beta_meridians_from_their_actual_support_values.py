"""Enclose each arclength-addressed normal turn from only the two axial scalar supports. The conclusion varies every off-axis point and all radial metric coefficients."""
import hashlib,json,math,sys
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_right
import numpy as np
from flint import arb,ctx
from r940_register_the_actual_equal_length_convex_caps_by_one_monotone_oblique_support_projection_per_normal_meridian import Actual
ctx.prec=160
def A(x):
    if isinstance(x,F):return arb(x.numerator)/x.denominator
    return arb(float(x)) if isinstance(x,np.generic) else arb(x)
def gridball(e):return arb(0,float(e))
def dot(p,v):return sum(A(a)*b for a,b in zip(p,v))
def upper(x):return float(x.upper())+1e-12
def lower(x):return float(x.lower())-1e-12
def spline(x,t,c):
    d=5;k=min(len(c)-1,max(d,bisect_right(t,x)-1));a=c[k-d:k+1].copy()
    for j in range(1,d+1):
        for l in range(d,j-1,-1):
            v=(x-t[k-d+l])/(t[k+1+l-j]-t[k-d+l]);a[l]=(1-v)*a[l-1]+v*a[l]
    return A(a[-1])
def curve_perimeter(Y):
    n=len(Y);pts=Y[:,2:5];t=2*np.pi*np.arange(n//2+1)/n
    sy=(2416+2382*np.cos(t)+240*np.cos(2*t)+2*np.cos(3*t))/5040
    fl=np.fft.irfft(np.fft.rfft(pts,axis=0)/sy[:,None],n=n,axis=0)
    # Symmetrization of points and controls in ordinary real arithmetic.
    def sym(vals):
        return [[sum(F(float(vals[idx%n,a]))*sg[a] for idx,sg in [(i,(1,1,1)),(-i,(1,-1,1)),(n//2-i,(-1,1,1)),(n//2+i,(-1,-1,1))])/4 for a in range(3)] for i in range(n)]
    P=sym(pts);C=sym(fl);res=F(0);L=arb(0)
    for i in range(n):
        for a in range(3):
            z=2416*C[i][a]+sum(w*(C[(i+j)%n][a]+C[(i-j)%n][a]) for j,w in [(1,1191),(2,120),(3,1)])
            res=max(res,abs(z/5040-P[i][a]))
        L+=sum(A(C[i][a]-C[(i-1)%n][a])**2 for a in range(3)).sqrt()
    err=A(res)*A(n).sqrt()*5040/272
    return (L+2*n*A(3).sqrt()*err)/(2*arb.pi())
def S(x):return x**3*(10-15*x+6*x*x)
def clip(x):
    if x<=0:return arb(0)
    if x>=1:return arb(1)
    return x
def axial(w,coef,side,n):
    d=w.S.donors[:,[side,2]].copy();D=A(max(1.,float(np.max(abs(d)))))
    u,e=w.S.rim(np.array([side*np.pi/2]));edge=e['X'][0,[side,2]];Y=e['Y'][0,[side,2]];b=A(e['b'][0,0]);theta=arb.pi()/2-b;step=theta/n
    temp,r,bias,delta,eta,width=map(A,[w.S.temp,w.S.r,w.S.bias,w.S.delta,w.S.eta,w.S.width]);kap=A(e['kap'][0,0])
    t=[F(float(a)) for a in w.C.B.t];cf=[F(0) for _ in range(w.C.nr)];nv=len(w.C.interior)
    for j in range(w.C.nh+1):
        for l,idx in enumerate(w.C.interior):cf[idx]+=F(float(coef[j*nv+l]))*(-1 if side and j%2 else 1)
    assert 0<theta and theta<arb.pi() and temp>0 and r>0 and width>0 and delta>0 and eta>0
    # Uniform bounds for both supports, the smooth max, lift, boundary layer and convex B-spline.
    Yb=sum(abs(A(y)) for y in Y);Eb=sum(abs(A(y)) for y in edge)
    B=r+2*D+Yb+abs(bias)+2*eta+abs(kap)*delta*(theta+delta)+A(max(map(abs,cf)))+1
    intL=Eb+B*theta+1
    print(json.dumps(dict(axis=side,Theta=upper(theta),B=upper(B),Lbound=upper(intL),temp=float(temp.mid()),maxcontrol=float(max(map(abs,cf))))),flush=True)
    tc=[step*j for j in range(n+1)];theta_values=[(v.sin(),v.cos()) for v in tc];H=[];max_keep=0;roundoff=(1+D)*A(2)**-44
    for j,((sn,cs),x) in enumerate(zip(theta_values,tc)):
        v=np.array([float(sn.mid()),float(cs.mid())]);assert abs(A(v[0])-sn)<A(2)**-49 and abs(A(v[1])-cs)<A(2)**-49
        # Two binary products and one sum, |coordinates|<=2, hence dot error below 2^-42.
        z=d[:,0]*v[0]+d[:,1]*v[1];k=int(np.argmax(z));sel=np.where(z>=z[k]-float(temp.mid())*42)[0];max_keep=max(max_keep,len(sel))
        vmax=dot(d[k],(sn,cs));sm=sum(((dot(d[i],(sn,cs))-vmax)/temp).exp() for i in sel)
        tail=len(d)*(-A(42)+2*roundoff/temp+A('1e-7')).exp();err=gridball(upper(tail));assert err.rad()>tail
        assert sm.is_finite() and sm>0 and sm+err>0,(j,sm,err)
        thermal=r+vmax+temp*((sm+err)/len(d)).log();y=(n-j)*step
        lift=bias*(2*S(clip(y/width))-1);bulk=thermal+lift
        if y<=width:
            loc=r+dot(Y,(sn,cs));diff=bulk-loc
            if diff<=-eta:h=loc
            elif diff>=eta:h=bulk
            else:
                q=clip((diff+eta)/(2*eta));h=loc+2*eta*q**4*(A(5)/2-3*q+q*q)
        else:h=bulk
        if y<=A(.45):
            q=clip(y/delta);f=delta**2*(q*q/2-q**5/2+q**6/2-q**7/7)
            if y>=delta:f+=(y-delta)*delta/2
            v=clip((y-A(.15))/(A(.45)-A(.15)));h+=kap*f*(1-S(v))
        corr=spline(F(n-j,n),t,cf);h+=corr
        if not h.is_finite():
            print(json.dumps(dict(bad_index=j,side=side,normalized=j/n,vals=[str(v) for v in [x,y,vmax,sm,err,thermal,bulk,corr,h]],edge_terms={k:str(z) for k,z in locals().items() if k in ('lift','loc','diff','q','v','f','kap')})),flush=True)
            raise ArithmeticError('nonfinite scalar support')
        H.append(h+gridball(2**-23))
    # Peano kernel: each partial trapezoid error <=step²/8 integral |h''|,
    # and convexity gives integral |h''|<=L+B theta. L<=|Xrim|+B theta.
    er=step**2/8*(intL+B*theta);bnd=gridball(upper(er));assert bnd.rad()>er
    I=[arb(0)]
    for j in range(n):I.append(I[-1]+step*(H[j]+H[j+1])/2)
    sn,cs=theta_values[-1];L=dot(edge,(cs,-sn))+I[-1]+bnd+gridball(2**-23)
    st=[(arb(0),arb(0))]
    for j in range(1,n):
        left=[];right=[]
        for off in [1,2,4,8,16,32,64,128]:
            cs=theta_values[off][1];sn=theta_values[off][0]
            if off<=j:left.append((H[j]*cs-H[j-off])/sn)
            if j+off<=n:right.append((H[j+off]-H[j]*cs)/sn)
        lo=max(v.lower() for v in left);hi=min(v.upper() for v in right)
        st.append(((I[j]+bnd+lo).lower(),(I[j]+bnd+hi).upper()))
    assert L.is_finite() and L>0,(L,edge,I[-1],bnd)
    st.append((L.lower(),L.upper()))
    packed=dict(donors=d,edge=edge,center=Y,binary_beta=float(b.mid()),kap=float(kap.mid()),controls=np.array([float(q) for q in cf]),raw_coefficients=coef,knots=w.C.B.t,parameters=[float(z.mid()) for z in (r,temp,bias,width,delta,eta)])
    return L,theta,st,max_keep,packed
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);fs={hashlib.sha256(f.read_bytes()).hexdigest():f for f in inp.rglob('*.npz')};m=cfg['parent'];raw=np.load(fs[m]);c=np.load(next(f for f in fs.values() if f.name==f'boundary-only-elliptic-rolling-cap-with-actual-equal-meridians-{m[:8]}-0.15.npz'));W=Actual(raw,c);changed=np.load(next(f for f in fs.values() if f.name=='physically-changed-real-harmonic-cap-support-and-registered-mesh.npz'))['coefficients'];Jb=curve_perimeter(raw['world']);rows=[];n=cfg['nodes']
    for tag,co in [('original',W.coef),('sixth',changed)]:
        arcs=[axial(W,co,i,n) for i in range(2)];Ls=[a[0] for a in arcs];Llo=min(L.lower() for L in Ls);Lhi=max(L.upper() for L in Ls);rad=(A(arcs[0][4]['edge'][0])-A(2)**-23)/5
        fn=out/f'frozen-actual-{tag}-beta-mirror-support-inputs.npz';np.savez_compressed(fn,**{str(i)+'_'+k:v for i,a in enumerate(arcs) for k,v in a[4].items()})
        results=[]
        for cells in cfg['cells']:
            bins=[];budget=arb(0)
            for j in range(cells):
                turns=[]
                for L,theta,st,_,_ in arcs:
                    left=max([i for i,(lo,hi) in enumerate(st) if hi < Llo*j/cells],default=0)
                    right=min([i for i,(lo,hi) in enumerate(st) if lo > Lhi*(j+1)/cells],default=n)
                    turns.append(theta*(right-left)/n)
                turn=min(z.upper() for z in turns)
                # integer-rational maximizer of xi(1-xi) on each normalized interval.
                z=max(F(j,cells),min(F(j+1,cells),F(1,2)))
                budget+=Lhi**2*A(z*(1-z))*turn;bins.append(float(turn))
            rmax=budget/(Llo-Jb.upper());results.append([cells,sum(bins),upper(rmax),lower(rad-rmax)])
        row=dict(state=tag,length=[lower(Llo),upper(Lhi)],Jrim_upper=upper(Jb),diametrical_required_reach=lower(rad),bounds=results,member=hashlib.sha256(fn.read_bytes()).hexdigest(),max_retained=[a[3] for a in arcs]);rows.append(row);print(json.dumps(row),flush=True);(out/'directed-common-turning-necessary-radii.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
