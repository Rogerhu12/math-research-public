"""Pay the endpoint displacement, axial width and marked motions of the stored physical saddle by directed arithmetic."""
import sys,json
from pathlib import Path
from fractions import Fraction
from itertools import product
import numpy as np
from flint import arb,ctx
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import ar,enc,front,transverse,Q,Directed,Boundary,load_single,norm,dot,material_sites
from r940_enclose_both_signed_hard_motions_and_their_complete_ellipsoidal_phase_addresses import geom_end,signed_enclosure,prepare,gate


def dy(x):
    return enc(Fraction.from_float(float(x)))


def vec(x):
    return [dy(v) for v in x]


def unit(v):
    L=norm(v)
    return [x/L for x in v]


def max_abs(x):
    return max(abs(z).upper() for z in x)


def eig_bound(A,c):
    # Project onto the exact plane orthogonal to c. The two eigenvalues there are explicit.
    v=unit(c);Ac=[dot(row,v) for row in A];d=dot(v,Ac);I=range(3)
    P=[[A[i][j]-v[i]*Ac[j]-Ac[i]*v[j]+d*v[i]*v[j] for j in I] for i in I]
    t=sum(P[i][i] for i in I);t2=sum(x*x for row in P for x in row)
    gap=(2*t2-t*t).sqrt()
    return max(abs((t-gap)/2).upper(),abs((t+gap)/2).upper()),norm(Ac)


def check_patch(m,marked):
    c=vec(m['center']);r=dy(m['rad']);A=[vec(row) for row in m['quadratic']]
    A=[[(A[i][j]+A[j][i])/2 for j in range(3)] for i in range(3)]
    e,leak=eig_bound(A,c);co=r.cos();dev=abs(norm(c)-1);eta=dev/(1-co)
    # The saved field uses literal dyadic centers. In q=(1-p.c_hat)/(1-cos(r)),
    # T<=max(0,1+eta-q)^4, so max q*T=256(1+eta)^5/3125.
    a=e*(1-co)*256*(1+eta)**5/3125+2*leak*(1+eta)**4
    cells=[(c,co)]+[(vec(z),dy(rr).cos()) for z,rr in zip(m['other_centers'],m['other_radii'])]
    slack=min((cosine-dot(u,z)).lower() for u in marked for z,cosine in cells)
    if not slack>0:
        raise ArithmeticError(('physical protected direction intersects a donor',str(slack)))
    b=sum(abs(dy(w))*((norm(z)-co)/(1-co))**4 for w,(z,co) in zip(m['coeff'],cells[1:]))
    return a.upper(),b.upper(),slack



def pp(x):
    assert x.is_finite(), ("nonfinite taper",x)
    return max(arb(0),x.lower()).union(max(arb(0),x.upper()))


def capval(p,c,r):
    co=dy(r).cos()
    x=pp((dot(p,c)-co)/(1-co));a=max(arb(0),x.lower());b=x.upper()
    return (a*a*a*a).union(b*b*b*b)


def positive_radius(c,r,b,safe):
    # Every direction belongs to a normalized face of the cube.
    todo=[(i,j,Fraction(-1),Fraction(1),Fraction(-1),Fraction(1),0) for i in range(3) for j in (-1,1)]
    leaves=0;minimum=arb(100);deep=0
    while todo:
        i,sg,a,d,b0,e,depth=todo.pop();u=[arb(sg),enc(a).union(enc(d)),enc(b0).union(enc(e))]
        # Squaring an interval crossing zero must use a nonnegative lower endpoint.
        def square_box(l,h):return (Fraction(0) if l<=0<=h else min(l*l,h*h),max(l*l,h*h))
        s1,s2=square_box(a,d);t1,t2=square_box(b0,e)
        length=enc(1+s1+t1).sqrt().union(enc(1+s2+t2).sqrt())
        assert length.is_finite() and length>0
        pt=[None]*3
        for k in range(3):pt[(i+k)%3]=u[k]/length
        lo=arb(0)
        for ctr,rad,w in zip(c,r,b):
            if w<0:lo+=w*capval(pt,ctr,rad).upper()
        assert lo.is_finite()
        if lo> -safe:
            leaves+=1;minimum=min(minimum,lo.lower());deep=max(deep,depth);continue
        if depth>=10:raise ArithmeticError(('positivity unresolved',i,depth,lo,safe))
        m=(a+d)/2;n=(b0+e)/2
        todo.extend((i,sg,x,y,u,v,depth+1) for (x,y),(u,v) in product(((a,m),(m,d)),((b0,n),(n,e))))
    return minimum,leaves,deep



def main():
    ctx.prec=224
    cfg=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True);parent=Path(sys.argv[6])
    spect=[];new=[]
    if len(sys.argv)>=9:
        spect=sorted(Path(sys.argv[7]).rglob('physical-spectral-step-*.npz'));new=sorted(Path(sys.argv[8]).rglob('new-spatial-spectrum-and-curvature-phase-*.npz'));assert len(spect)==len(new)==2
    pts=sorted(parent.rglob('phase-*-complete-material-rays.npz'));patch=sorted(parent.rglob('physical-nonconvex-*.npz'));assert len(pts)==len(patch)==3
    d=Directed(Boundary(ws[pg['waist']],pg).waist);d.k=[k*ar(str(cfg['factor'])) for k in d.k];d.r=ar('.955')
    sites=material_sites(geo);O=[ar('.67'),arb(0),ar('.91')];r0=ar('1.05');base=[np.load(pts[j]) for j in [0,2]]
    controls=[(dy(k['scale']),dy(k['parallel'])) for k in base]
    # Initial radius in the physical program is the binary value 1.05; retain that tiny shift too.
    rho0=controls[0][1];assert abs(rho0-r0)<ar('1e-15');assert controls[0][0]==1
    c=cfg['clock'];marks=[v for row in cfg['supports'] for v in row['mat']]
    endpoints=[];cost=[];slacks=[]
    for j,(s,R) in enumerate(controls):
        t=Fraction(j)
        # Set virtual M=0 and m0=4pi(R-R0). The presence of t in geom_end would
        # override the true floating R at t=0. Give the physical parallel as its exact finite decimal.
        from decimal import Decimal,getcontext
        getcontext().prec=100
        qs=dict(cfg);qs['parallel']=str(Decimal.from_float(float(base[0]['parallel']))-Decimal('0.955'))
        # Exact rounding of Decimal arithmetic is checked with the enclosure below.
        assert abs(ar(qs['parallel'])+ar('.955')-rho0)<ar('1e-60')
        virtual=4*arb.pi()*(R-ar('.955')-ar(qs['parallel']));interval=(t,t)
        P=geom_end(d,qs,marks,j,c,s,arb(0),virtual)
        if j==0:
            for row in P:
                for i in range(3):row[i]+=arb(0,ar('1e-24'))
        endpoints.append(P);C=vec(base[0 if j==0 else 1]['center']);um=[unit([x-y for x,y in zip(v,C)]) for v in P]
        saved=base[0 if j==0 else 1]['p'][-len(P):]
        angle_error=max(sum(abs(x-y).upper()**2 for x,y in zip(v,vec(w))).sqrt().upper() for v,w in zip(um,saved));print('MARK DIRECTION ENVELOPE',j,angle_error,C,flush=True)
        a,b,sl=check_patch(np.load(patch[2*j]),um);cost.append(a+b);slacks.append(sl)
        f,length=prepare(d,sites,interval,cfg['knots'])
        rawC=[x/s for x in C];inner=transverse(d,900,cfg['lo'],cfg['hi'])[0]
        cm0=min((enc(bd)-sum(int(v)*w for v,w in zip(eq,rawC))).lower() for eq,bd in inner)
        cm1=min((arb(int(k[3]))/Q-sum(int(v)*w for v,w in zip(k[:3],rawC))).lower() for k in f)
        cm2=ar('3.77')+ar('5.4')*ar('.86')*j-norm([x-y for x,y in zip(rawC,O)])
        assert min(cm0,cm1,cm2)>0
        if j==1 and new:
            first=np.load(spect[1]);cur=np.load(new[1]);cen=[];rads=[];bs=[]
            for src,weight in [(first,dy(cur['former_fraction'])),(cur,arb(1))]:
                for ctr,rad,w in zip(src['centers'],src['radii'],src['coeff']):
                    if float(w)==0:continue
                    cen.append(vec(ctr));rads.append(float(rad));bs.append(weight*dy(w))
            mark_slack=min((dy(rr).cos()-dot(v,ctr)).lower() for v in um for ctr,rr in zip(cen,rads))
            assert mark_slack>0
            old=np.load(patch[2]);ADD=[]
            for v,ax,sg in [('-2','4.465',1),('2.05','-4.54',-1)]:
                x,z=front(d,ar(v));P=[s*x,s*(ar(ax)+sg*ar('.218'))+sg*R,s*z]
                w=unit([x-y for x,y in zip(P,C)])
                # The terminal ball point lies inside at the indicated raw front site.
                assert sg*w[1]>0
                cold=vec(old['center']);A=[vec(ai) for ai in old['quadratic']]
                shift=dot(w,[dot(v,w) for v in A])*capval(w,cold,float(old['rad']))/2
                shift+=sum(dy(b)*capval(w,vec(c),r) for b,c,r in zip(old['coeff'],old['other_centers'],old['other_radii']))
                shift+=sum(b*capval(w,c,r) for b,c,r in zip(bs,cen,rads))
                ADD.append(shift*w[1])
            plus=ADD[0]-ADD[1]
            print('GLOBAL NEGATIVE COEFFICIENT BUDGET',sum(abs(w) for w in bs if w<0),'for',len(bs),'directions',flush=True)
            low,ncell,dep=positive_radius(cen,rads,bs,R-cost[1]-ar('.1'))
            print('DIRECTED FULL SPHERE RADIAL POSITIVITY',mark_slack,low,ncell,dep,'axial contribution',plus,flush=True)
        fp=lambda x:float(x.mid())
        def wider(x):return [float(np.nextafter(fp(x),-np.inf)),float(np.nextafter(fp(x),np.inf))]
        row=dict(scale=wider(s),R=wider(R),M=[0,0]);ok,detail=gate(d,marks,c,interval,row,virtual,f,length,12,(cfg['lo'],cfg['hi'],qs['parallel']))
        assert ok,(j,detail)
        print('PROTECTED ENDPOINT',j, 'scale and radius',s,R,'cap norm',a,'donor norm',b,'dot clearance',sl,'exposure',detail,flush=True)
    D0=2*(ar('3.77')+rho0+cost[0])
    # Preserve both known solid axial witnesses, moved at most cost[1] per endpoint.
    s,R=controls[1];qdiam=ar('9.441')*s+2*R+(plus if new else -2*cost[1])
    gap=(qdiam-D0)/2;assert gap>ar('.01' if new else '.02') and D0<ar('9.7')
    signs=[];start=0
    for g in cfg['supports']:
        n=len(g['mat']);bd=signed_enclosure(endpoints[0][start:start+n],endpoints[1][start:start+n],g['weights'],g['sign'])
        signs.append(bd);assert bd>ar('.3')*D0;start+=n
    rec=dict(D0=str(D0),D1_lower=str(qdiam),image=str(gap),signed=list(map(str,signs)),amax=list(map(str,cost)),clearance=list(map(str,slacks)))
    print('CERTIFIED NONCONVEX ENDPOINTS',json.dumps(rec),flush=True)
    (out/'complete-opened-saddle-endpoint-certificate.json').write_text(json.dumps(rec,indent=2))

if __name__=='__main__':main()
