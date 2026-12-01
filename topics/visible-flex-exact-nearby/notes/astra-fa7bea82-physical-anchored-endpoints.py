"""Both physical endpoints of the finite-depth leading-only exterior trial (R249)."""
from fractions import Fraction as Q
from hashlib import sha256
from math import nextafter, inf
from pathlib import Path
import argparse, json, sys

TOPIC=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(TOPIC/'scripts'))
from flint import acb,acb_series,arb,arb_series,ctx
from fourfold_codazzi_genuine_exterior_wave_fields import geom
from fourfold_codazzi_signed_density_transport_arithmetic import exact
from fourfold_codazzi_true_phase_global_validation import canonical
from fourfold_codazzi_true_ratio_cut_and_reference import cut_ratio,Phase
from fourfold_codazzi_true_ratio_first_raw import first_raw
from fourfold_codazzi_true_ratio_label_mesh import mesh
from fourfold_codazzi_true_ratio_label_quadrature import selected_model_inputs
from fourfold_codazzi_true_ratio_restore_inputs import PHASE

CUT=Q(1190984371497,5000000000000)
U0=Q(91612549,10**11)
N=388
INPUTS='3b1555c2f4693eb109dd1e1d4a881c567fbd15a99cfe7500bbb0ea9e6896a22f'

def upper(x):return nextafter(float(x.upper()),inf)
def lower(x):return nextafter(float(x.lower()),-inf)
def product(v):return [acb_series(s) for s in v]

def circle(inp,direction,cell,r,gauge,geo):
    raw=first_raw(inp,direction,cell,r,r)
    beta=raw['beta'];K=raw['K'];q=(-K).sqrt();c=raw['b'];g=raw['beta_mean_S']
    d=raw['d']; dp=mesh(d.d(),4,cells=32)
    _,_,parts=inp.nominal((r,r,*cell[2:]),0,True)
    u,v=parts[:2];u=u+inp.du;v=v+inp.dv
    loc=(1-u*u-3*K*v*v)*beta
    def h1(a):return a.a()+a.a(1)
    bop=(h1(loc)+abs(2*beta*K)*h1(v.d())*h1(v)/4).upper()
    def h2(a):return a.a()+2*a.a(1)+a.a(2)
    bop2=(h2(loc)+abs(2*beta*K)*h2(v.d())*h2(v)/4).upper()
    bop53=(bop**exact(Q(1,3))*bop2**exact(Q(2,3))).upper()
    jbase=arb(17).sqrt()/(4*raw['eta'].lower());lm=2*abs(beta)*(u.a()*v.a()+u.a(1)*v.a()+u.a()*v.a(1)+(v.a(1)+v.a(2))*(u.a()+u.a(1))/4)
    jgain=(jbase+jbase*jbase*lm*(1+exact(Q(7,5))*exact(Q(1855913,500000)))).upper()
    boxes=[];higher=[];squares=[];slopes=[]
    for (x,t,om,pp,pm),dphi in zip(geo,dp):
        s=(om*exact(Q(3,2))).log();s=(s/3).exp();T=-s*s;y=-t/s
        G=gauge*(s/q).sqrt();a=G*(x*x+t*t);w=2*G*x*t/s
        Dlogs=-c*x/(2*s*s*s);DlogG=-2*g+(Dlogs-raw['K_r']/(2*K))/2
        dx=x*arb_series(dphi,prec=5)-c*t.derivative();dt=t*arb_series(dphi,prec=5)-c*x.derivative()
        da=a*DlogG+2*G*(x*dx+t*dt)
        dw=w*(DlogG-Dlogs)+2*G*(dx*t+x*dt)/s
        dxphase=-c*t;dtphase=c*x/s
        bp=1/(2*s*s*s);bpp=3/(4*s*s*s*s*s)
        ii=acb(0,1);w=ii*acb_series(w);dw=ii*acb_series(dw)
        a,da,dxphase,dtphase,T,y,bp,bpp,x=product((a,da,dxphase,dtphase,T,y,bp,bpp,x))
        zero=a*0;delta=acb_series(pp*pm)
        h=[a,w,zero,-w*bp]
        dh=[da,dw,zero,-dw*bp]
        leading=[ii*dxphase*a+dtphase*T*w,ii*dxphase*w+dtphase*a,
                 -dtphase*T*w*bp,-ii*dxphase*w*bp]
        def B(p):
            out=[]
            for i,j in ((0,1),(2,3)):
                out.extend(((-ii*x*p[i]+T*y*p[j])/delta,(y*p[i]-ii*x*p[j])/delta))
            return out
        def Kr(p):
            out=[q.derivative() for q in p];out[3]+=y*bpp*p[1]
            return out
        def bounds(p):return [abs(z[0]).upper() for z in p]
        def row(p):
            v=B(p);kv=Kr(v);vv=B(v);bkv=B(kv);kvv=Kr(vv)
            return [bounds(z) for z in (p,v,kv,vv,[a+b for a,b in zip(bkv,kvv)],Kr(bkv))]
        boxes.append([row(p) for p in (h,dh,leading)])
        if r:
            def expansions(p,q):
                if q==0:return [p]
                u=B(p);v=Kr(u);one=expansions(u,q-1);two=expansions(v,q-1)
                return [two[0],*[[x+y for x,y in zip(one[k-1],two[k])] for k in range(1,q)],one[-1]]
            higher.append([[bounds(p) for p in expansions(w,4)] for w in (h,dh,leading)])
        squares.append(-T[0].real);slopes.extend([pp[0],pm[0]])
    ulo=min(x.lower() for x in squares);uhi=max(x.upper() for x in squares);assert ulo>0
    a=min(x.lower() for x in slopes);pmax=max(x.upper() for x in slopes);assert a>0
    ua=min(ulo,exact(U0).lower());ub=max(uhi,exact(U0).upper())
    # Unsigned common majorant for both parts of the moving level set, beta=1/s.
    R=(1/arb(3).sqrt())*(ua**exact(Q(-3,2))-ub**exact(Q(-3,2)))
    theta=(arb(N)**exact(Q(-2,3))+uhi).sqrt()
    A=2/a.sqrt()*exact(Q(6,5))*(1+exact(Q(5,8))*(uhi/ulo).log())*min(exact(Q(18,25)),(2/(1+arb(N)**exact(Q(2,3))*ulo))**exact(Q(1,4)))
    all_m=[];w1=[];w53=[];D2s=[]
    for i in range(3):
        Ms=[]
        for k in range(6):
            m=[max(b[i][k][j] for b in boxes) for j in range(4)]
            Ms.append(R*(m[0]+theta*m[1])+m[2]+theta*m[3])
        m0,b,kb,b2,kb2,kk=Ms;d2=b2+4*kb2/17+kk/17
        all_m.append(list(map(upper,Ms)));D2s.append(d2)
        w1.append(A*(b+kb/arb(17).sqrt()))
        w53.append(A*(m0**exact(Q(1,6)))*(d2**exact(Q(5,6))))
    inpweight=(1+arb(1)/N**2)**exact(Q(2,3));lam=exact(Q(2333,500))
    height=lam*inpweight*w1[0]/arb(N).sqrt()
    # The weight of the material derivative's principal term is n^(3/2).
    material=lam*inpweight*(w53[1]/arb(N)**exact(Q(7,6))+w53[2]/arb(N)**exact(Q(1,6)))
    prej=material+lam*inpweight*bop53*w53[0]/arb(N)**exact(Q(7,6))
    pre2=lam*inpweight*A*(D2s[2]+(D2s[1]+bop2*D2s[0])/N)/arb(N).sqrt()
    natural=(exact(Q(571,1000))*(exact(Q(4394308,1000000))*prej+exact(Q(783,100))*height) if r else exact(Q(3828,1000))*jgain*pre2)
    refined=(cut_cost(boxes,higher,ulo,uhi,a,bop53) if r else None)
    # Alternative H^-1 estimate for material (only the lower radial order).
    # Each receiver uses one and only one of these physical rows.
    return dict(r=str(r),u=[lower(ulo),upper(uhi)],p=[lower(a),upper(pmax)],R=upper(R),
                A=upper(A),theta=upper(theta),gauge=[lower(gauge),upper(gauge)],bop=upper(bop),bop2=upper(bop2),jgain=upper(jgain),
                M=all_m,Hminus1=list(map(upper,w1)),Hminus53=list(map(upper,w53)),
                height_Hminus1=upper(height),material_Hminus53=upper(material),preJ_Hminus53=upper(prej),preJ_Hminus2=upper(pre2),waist_component=upper(natural),refined=refined)

def cut_cost(boxes,higher,ulo,uhi,pmin,bop53):
    T0=exact(U0);ulo=min(ulo,T0.lower());uhi=max(uhi,T0.upper());left=(T0-ulo).upper();right=(uhi-T0).upper();delta=max(left,right);both=left+right
    area=(left*left+right*right)/2
    bp2=3/(4*ulo**exact(Q(5,2)));bp3=15/(8*ulo**exact(Q(7,2)));at0=3/(4*T0**exact(Q(5,2)))
    Ct=exact(Q(6,5))/pmin.sqrt();H=2**26;cores=[(N,H),(H,None)]
    def air(t,j,m):
        z=-arb(m)**exact(Q(2,3))*t
        return (z.airy_ai(derivative=j)**2+z.airy_bi(derivative=j)**2).sqrt()/arb(m)**exact(Q(j,3))
    def power(x,p):return arb(x)**exact(p)
    fees=[];rows=[]
    for floor,top in cores:
        m=arb(floor);th=(power(m,Q(-2,3))+uhi).sqrt()
        if top:
            v0=air(ulo,0,m);v1=air(uhi,1,m);v00=air(T0,0,m);v10=air(T0,1,m)
            assert 1-top*top*delta*delta*uhi>0
            W1=delta*bp2*v1/(1-top*top*delta*delta*uhi);W0=top*delta*W1
            r0=area*(top*top*uhi*W0+top*bp2*v1)
            r1=delta*at0*v10+area*(top*W0+top*top*uhi*W1+bp3*v1+bp2*top*uhi*v0)
            C=[Ct*z for z in (r0,r1,v00+both*top*v1,v10+both*top*uhi*v0)]
        else:
            R=(ulo**exact(Q(-3,2))-uhi**exact(Q(-3,2)))/arb(3).sqrt()
            A=2*Ct*(1+exact(Q(5,8))*(uhi/ulo).log())*min(exact(Q(18,25)),(2/(1+power(m,Q(2,3))*ulo))**exact(Q(1,4)))
            C=[A*z for z in (R,R*th,1,th)]
        def M(table,i,k):return sum(C[j]*max(z[i][k][j] for z in table) for j in range(4))
        def scalar(i,order,exp):
            out=64;low=arb(0);s=exact(order);ax=exact(exp)
            for d in range(5):
                f=(power(out,d-order) if d>=order else power(4,d-order))
                low+=f*M(higher,i,d)
            low*=m**(ax-4)
            if order==1:
                high=(M(boxes,i,1)+M(boxes,i,2)/out)*m**(ax-1)
            else:
                d2=M(boxes,i,3)+M(boxes,i,4)/out+M(boxes,i,5)/(out*out)
                high=power(M(boxes,i,0),Q(1,6))*power(d2,Q(5,6))*m**(ax-s)
            return (low*low+high*high).sqrt()
        h=scalar(0,Q(1),Q(1,2));g=scalar(1,Q(5,3),Q(1,2))+scalar(2,Q(5,3),Q(3,2))+bop53*scalar(0,Q(5,3),Q(1,2))
        weight=exact(Q(2333,500))*power(1+1/(m*m),Q(2,3));h*=weight;g*=weight
        natural=exact(Q(571,1000))*(exact(Q(4394308,10**6))*g+exact(Q(783,100))*h)
        fees.append(natural);rows.append(dict(floor=floor,top=top,C=list(map(upper,C)),h=upper(h),g=upper(g),nat=upper(natural)))
    return dict(bands=rows,total=upper(sum(v*v for v in fees).sqrt()))

def root_geometry(repo,inp,z):
    from math import factorial
    from types import SimpleNamespace
    from fourfold_codazzi_collar_genuine_nonlocal_owner import original_inputs,ROOT
    from fourfold_codazzi_true_characteristic_root_input import radial_laurent,cauchy_tail
    c,arr,major,_,_,_=original_inputs(SimpleNamespace(repo=repo));rc=inp.plan[0][1]
    rho=exact(Q(ROOT[0])-rc).union(exact(Q(ROOT[1])-rc))
    def field(key):
        P=radial_laurent(arr[key],rho,0);row=[]
        for j in range(8):
            mean=P.c[-P.lo].real if P.lo<=0<P.lo+len(P.c) else arb(0)
            rest=sum((abs(a).upper() for k,a in enumerate(P.c,P.lo) if k),arb(0))
            rest+=cauchy_tail(major[key],rho,len(arr[key]),0,j)
            row.append((mean+arb(0,rest.upper()))/factorial(j));P=P.theta()
        return arb_series(row,prec=8)
    chi=field('chi');T=field('T');s=(-T).sqrt();om=-2*T*s/3
    xp=1+chi.derivative();tp=om.derivative();plus=xp+tp;minus=xp-tp
    q=(-first_raw(inp,z,inp.plan[0],rc,rc)['K']).sqrt()
    A0=field('a0')[0];E=A0*(q/s[0]).sqrt()/(xp[0]*xp[0]+tp[0]*tp[0]);assert E.is_finite(),(A0,q,s[0],xp[0],tp[0])
    P=plus[0].union(minus[0]);A=[arb(0),P.upper()]+[max(abs(plus[j-1]).upper(),abs(minus[j-1]).upper())/j for j in range(2,8)]
    return P.lower(),A,om[0],[arb(0)]+[abs(om[j]).upper() for j in range(1,7)],E

def integrate(state,h,D,b,ib,rate):
    lo,A,o,U,E=state;f=(D[1]*h).exp();lo=(lo/f).lower();A[1]=(A[1]*f).upper()
    for j in range(2,8):
        v=sum((j-m+1)*D[m]*A[j-m+1] for m in range(2,j+1))
        A[j]=((A[j]+h*v)*f**j).upper()
    o+=ib*lo.union(A[1]);bu=b.upper()
    for j in range(1,7):
        v=(j+1)*bu*A[j+1]+sum((j-m+1)*D[m]*U[j-m+1] for m in range(2,j+1))
        U[j]=((U[j]+h*v)*f**j).upper()
    return lo,A,o,U,E*(rate*h).exp()

def omega_rows(state):
    lo,A,o,U,E=state
    sr=arb_series([lo.union(A[1]),*[arb(0,j*A[j]) for j in range(2,8)]],prec=6)
    om=arb_series([o,*[arb(0,z) for z in U[1:]]],prec=7)
    return [(sr,om.derivative(),om,sr,sr)]*32

def main():
    from math import factorial
    from fourfold_codazzi_genuine_outer_seam_operator import at
    ctx.prec=320;ctx.cap=12;repo=TOPIC.parents[1]
    inp,z,_,ids=selected_model_inputs(repo);assert sha256(canonical(ids)).hexdigest()==INPUTS
    state=root_geometry(repo,inp,z);out=[];cnt=0
    for cell in inp.plan:
        l,r=cell[:2];assert l<r
        targets=([CUT,l] if l<CUT<r else [l])
        for end in targets:
            raw=first_raw(inp,z,cell,end,r);d=raw['d'];D=[None]+[d.a(k)/factorial(k) for k in range(1,8)]
            h=exact(r-end);b=raw['b'];assert b>0
            if end>=CUT:
                sub=8;ib=arb(0);step=(r-end)/sub
                for j in range(sub):
                    a=end+j*step;bb=a+step;m=(a+bb)/2
                    pair=first_raw(inp,z,cell,a,bb);_,_,_,K,_,eta=at(inp,cell,m,m)
                    integral=eta*(-K).sqrt()*exact(step);er=pair['b_rho'].rad()*exact(step)**2/4
                    ib+=integral+arb(0,er.upper())
            else:ib=h*b
            state=integrate(state,h,D,b,ib,2*raw['beta_mean_S']);r=end;cnt+=1
            if r in (CUT,0):
                result=circle(inp,z,cell,r,state[-1],omega_rows(state));out.append(result)
                if not all(__import__('math').isfinite(float(v)) for vs in result['M'] for v in vs):
                    print('nonfinite endpoint',str(r),repr(state),repr(result),file=sys.stderr,flush=True)
                    raise ValueError('all true endpoint Taylor boxes must be finite')
                print(json.dumps(dict(endpoint=result,pieces=cnt),sort_keys=True,separators=(',',':'),allow_nan=False),flush=True)
    assert len(out)==2 and cnt==3027
    print(json.dumps(dict(complete=True,full_original_cells=len(inp.plan),pieces=cnt),sort_keys=True))

if __name__=='__main__':main()
