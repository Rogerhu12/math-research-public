"""Outward initial diameter and two-phase material triple for the six-chart periodic waist.

The finite field uses its literal real coefficients, true meridian arclength,
rational i/24 knots, and the original exact root. The parent angular graph is
added before any norm is taken. All marker heights are included.
"""
import argparse,hashlib,importlib.util,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def load(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
B=load('3f95_strong_waist_cooriented_full_bounds')
S=B.S;I=S.I;rat=S.rat
DIGEST='4c449691fb440d917fe0ce3ffebb79ad16cbca0ed086042dc1996de4c2520d1c'
def hull(a,axis):
    return I(np.min(a.l,axis=axis),np.max(a.h,axis=axis))
def stack(a,axis=0):return I(np.stack([z.l for z in a],axis=axis),np.stack([z.h for z in a],axis=axis))
def absmax(q):return np.maximum(abs(q.l),abs(q.h))
def trig(fr,n,cos=True):
    # fr is the phase divided by 2*pi, n is harmonic order.
    frac=(fr*n+(Q(1,4) if cos else Q(0)))%1
    if frac>Q(1,2):return -trig((frac-Q(1,2)),1,False)
    f=min(frac,Q(1,2)-frac)
    return S.D.small_trig(rat(2*f)*S.D.PI,False)
def ang_grid(N,M):
    ang=np.arange(N,dtype=np.int64)
    def t(k,c):
        # exact quarter turn stored as integers for N divisible by four
        a=(ang*k+c*(N//4))%N;neg=a>N//2;a=np.where(neg,a-N//2,a)
        f=np.minimum(a,N//2-a)
        v=S.D.small_trig(I(f)*(rat(Q(2,N))*S.D.PI),False)
        return I(np.where(neg,-v.h,v.l),np.where(neg,-v.l,v.h))
    return [I(np.ones(N))]+[t(k,1) for k in range(1,M+1)]+[t(k,0) for k in range(1,M+1)]
def time_ctrl(c,terminal):
    out=I(np.zeros_like(c[0]))
    for k in range(len(c)):out=out+(1 if terminal else (-1)**k)*I(c[k])
    return out
def angular_controls(c,a):
    v=I(np.zeros((c.l.shape[0],len(np.atleast_1d(a[0].l)),3)))
    for k,b in enumerate(a):
        v=v+c[:,k:k+1,:]*I(np.atleast_1d(b.l)[None,:,None],np.atleast_1d(b.h)[None,:,None])
    return v
def weights(q,n):
    if q==1:q=Q(0)
    span=int(q*n);ix=span+5;tab=[[Q(j==k) for k in range(6)] for j in range(6)]
    for r in range(1,6):
        for j in range(5,r-1,-1):
            a=(q*n-(span-5+j))/(6-r)
            tab[j]=[(1-a)*p+a*u for p,u in zip(tab[j-1],tab[j],strict=True)]
    return [(span+j)%n for j in range(6)],tab[-1]
def arc_edges(cuts):
    # An interval enclosure of each original speed suffices for indexing the
    # periodic angle-control table. No floating quadrature is used.
    allp={}
    for kind in ('outer','inner','flat'):
        low=[0.];hi=[0.]
        for j in range(len(cuts)-1):
            l,h=cuts[j:j+2]
            if kind=='flat':d=rat(Q(3,25)*(h-l))
            else:
                p=S.physical(S.box(l,h),I(0),I(0),kind=='outer',h<=S.d)
                d=(p[1].square()+p[4].square()).sqrt()*rat(h-l)
            low.append(float(S.D.down(low[-1]+d.l)));hi.append(float(S.D.up(hi[-1]+d.h)))
        allp[kind]=I(np.array(low),np.array(hi))
    kinds=['outer','flat','inner','inner','flat','outer']
    pre=[I(0)]
    for kind in kinds:pre.append(pre[-1]+allp[kind][-1])
    return allp,kinds,pre
def uq(rad,angular,coeff,expected=DIGEST):
    c=np.load(coeff,allow_pickle=False)['c'].reshape(4,24,19,3)
    key=hashlib.sha256(np.asarray(c,dtype='<f8').tobytes()).hexdigest()
    if key!=expected or not np.all(np.isfinite(c)):raise ValueError(('field identity',key,expected))
    if angular%4:raise ValueError('use angular count divisible by 4')
    root=S.F.Bound()
    cuts=sorted({Q(i,rad) for i in range(rad+1)}|{Q(1,6),S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000)})
    ap,kinds,pre=arc_edges(cuts);L=pre[-1]
    a=ang_grid(angular,9);cc=a[3];ss=a[12];er=a[1];et=a[10]
    controls=angular_controls(time_ctrl(c,False),a)
    # Exact positivity/partition of the periodic cardinal basis; its first
    # derivative is a convex combination of n times adjacent differences.
    dctl=24*(controls[np.arange(24)]-controls[np.arange(1,25)%24])
    lips=I(np.max(absmax(dctl),axis=0));bins=1024
    table=[]
    for i in range(bins+1):
        ids,ww=weights(Q(i,bins),24)
        acc=I(np.zeros_like(controls.l[0]))
        for j,w in zip(ids,ww,strict=True):acc=acc+controls[j]*rat(w)
        table.append(acc)
    mx=0.;charts=[];fac=I(1)-I(81)*(S.D.PI/rat(Q(angular))).square()/2
    for j,kind in enumerate(kinds):
        best=0.;arc=ap[kind]
        for ix,(l,h) in enumerate(zip(cuts,cuts[1:])):
            v=S.box(l,h);d=S.box(0,0)
            if kind=='flat':
                # v=(r-1)/.12 on the whole 1..1.12 annulus.
                r=I(1)+rat(Q(3,25))*v
                if h<=Q(1,6):rr,zz,aa,bb,zzc=r,rat(S.c*S.fz),I(0),I(0),I(0)
                else:
                    z=S.flat((rat(Q(3,25))*v-rat(Q(1,50)))/rat(Q(1,10)))
                    parts=B.coeff('flat',v,z,(False,False));rr,zz,aa,bb,zzc=[q[0] for q in parts]
                # Bound markers on the circle by height alone.
                mark=1e-7 if l<Q(1,6) else 0.
            else:
                if kind=='outer':p,bb0=[S.box(*q) for q in root.enclose(l,h)]
                else:p=bb0=I(0)
                phys=S.physical(v,p,bb0,kind=='outer',h<=S.d)
                parts=B.coeff(kind,v,phys,(h<=Q(21,100),kind=='outer' and l>=Q(706,1000) and h<=Q(906,1000)))
                rr,zz,aa,bb,zzc=[q[0] for q in parts]
                mark=0.
            if j>=3:zz,zzc=-zz,-zzc
            rev=(j in (0,1,3));seg=I(arc.l[ix],arc.h[ix+1]);q=(pre[j]+(arc[-1]-seg if rev else seg))/L
            mid=min(bins,max(0,round(float(q.l+q.h)*bins/2)))
            dq=q-rat(Q(mid,bins));radius=I(absmax(dq))*lips
            delta=table[mid]+I(-radius.h,radius.h)
            R=rr+aa*cc;T=bb*ss;Z=zz+zzc*cc
            X=R*er-T*et+delta[:,0];Y=R*et+T*er+delta[:,1];Z=Z+delta[:,2]
            upper=(X.square()+Y.square()+Z.square()).sqrt()/fac+rat(Q(1,10**7) if mark else Q(0))
            best=max(best,float(upper.h.max()))
        mx=max(mx,best);charts.append(best)
    def trio(c,terminal):
        u=[Q(0),Q(1,3),Q(2,3)];g=S.physical(I(1),*[S.box(*q) for q in root.enclose(Q(1),Q(1))],True,False)
        axis=g[0]+(-1 if not terminal else 1)*3*rat(S.eps)*g[6]
        # At q=0 only the chosen six periodic controls enter.
        ids,ws=weights(Q(0),24);tc=time_ctrl(c,terminal);xyz=[]
        for h in u:
            basis=[I(1)]+[trig(h,k) for k in range(1,10)]+[trig(h,k,False) for k in range(1,10)]
            ca=angular_controls(tc,basis);dv=sum((rat(w)*ca[i,0] for i,w in zip(ids,ws,strict=True)),I(np.zeros(3)))
            xyz.append(stack([axis*trig(h,1)+dv[0],axis*trig(h,1,False)+dv[1],dv[2]]))
        center=sum(xyz,I(np.zeros(3)))/3
        return (sum((sum((d.square() for d in (p-center)),I(0)) for p in xyz),I(0))/3).sqrt()
    t0,t1=trio(c,False),trio(c,True);material=t0-t1;D=I(2)*I(mx)
    return dict(field=key,radial=rad,angles=angular,charts=charts,D_upper=float(D.h),
                material_lower=float(material.l),material_ratio_lower=float((material/D).l),
                complete_initial=True,complete_normal_tube=False)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('field');p.add_argument('--radial',type=int,default=1024)
    p.add_argument('--angles',type=int,default=768)
    group=p.add_mutually_exclusive_group()
    group.add_argument('--expected');group.add_argument('--current-run-field',type=Path,metavar='PRODUCER_LOG')
    a=p.parse_args();expected=a.expected or DIGEST
    if a.current_run_field:
        import re
        with a.current_run_field.open() as stream:
            events=[json.loads(t) for t in stream if t.startswith('{')]
        if not events:raise ValueError('missing current producer events')
        last=events[-1];expected=last.get('field','')
        if last.get('stage')!='complete-six-chart-terminal' or not re.fullmatch('[a-f0-9]{64}',expected):
            raise ValueError('no genuine terminal record')
        with np.load(a.field,allow_pickle=False) as archive:
            if (str(archive['metric'])!='R395-original-angular-mean' or str(archive['parent'])!='13b7ec9a-cooriented'
                    or not bool(archive['periodic']) or tuple(int(archive[v]) for v in ('spans','modes','time_degree'))!=(24,9,3)):
                raise ValueError('current field has wrong metric or space')
    out=uq(a.radial,a.angles,a.field,expected)
    out['historical_4c_equal']=out['field']==DIGEST;print(json.dumps(out),flush=True)
    if not(out['D_upper']<3.70 and out['material_ratio_lower']>.05):raise SystemExit(1)

