"""Directed, resumable shoulder curvature decisions on an accepted genuine entropy graft."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time
import numpy as np
from flint import arb, ctx
from torsion_helix_true_continuous_support import restore
from torsion_helix_entropic_graft_shoulders import Soft

UNIT = arb('0 +/- 1')
DEN = 1 << 112
NAMES = ('local-return', 'graft-return', 'regular-state', 'shoulder-return', 'shoulder-seed',
         'cloud', 'finite-archive', 'core-return', 'hermite-spec', 'support-return', 'material-return')


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def aq(x):
    x = Q(x)
    return arb(x.numerator) / x.denominator


def dy(x):
    return Q.from_float(float(x))


def lo(x):
    return Q(int((x.lower() * DEN).lower().floor().fmpz()), DEN)


def hi(x):
    return Q(int((x.upper() * DEN).upper().ceil().fmpz()), DEN)


def iv(a, b):
    if a > b:
        raise ArithmeticError('Empty rational interval')
    return aq((a+b)/2) + UNIT*aq((b-a)/2)


def dot(a, b):
    return sum((x*y for x, y in zip(a,b)), arb(0))


def add(a, b):
    return [x+y for x,y in zip(a,b)]


def sub(a, b):
    return [x-y for x,y in zip(a,b)]


def mul(t, a):
    return [t*x for x in a]


def norm(a):
    lower=sum((x.abs_lower()**2 for x in a),arb(0)).sqrt()
    upper=sum((x.abs_upper()**2 for x in a),arb(0)).sqrt()
    return iv(max(Q(0),lo(lower)),hi(upper))


def mid(a):
    return np.asarray([float(v.mid()) for v in a])


def idmat(d, k):
    return [[k if i==j else 0*k for j in range(d)] for i in range(d)]


def bilinear(a, m, b):
    return dot(a, [dot(row,b) for row in m])


def rational_inv(a):
    n=len(a)
    b=[[Q(a[i][j]) for j in range(n)]+[Q(int(i==j)) for j in range(n)] for i in range(n)]
    for j in range(n):
        # Input is a positive definite identity plus a sum of rational PSD dyads.
        if b[j][j] <= 0:
            raise ArithmeticError('Covariance inversion lost positive definiteness')
        b[j]=[v/b[j][j] for v in b[j]]
        for i in range(n):
            if i!=j:
                c=b[i][j]
                b[i]=[v-c*w for v,w in zip(b[i],b[j])]
    return [row[n:] for row in b]


def hm(cov, tau):
    x=rational_inv([[int(i==j)+cov[i][j]/tau for j in range(3)] for i in range(3)])
    return [[aq(4*x[i][j]-2*int(i==j)) for j in range(3)] for i in range(3)]


def add_dyad(cov, p, v):
    for i in range(3):
        for j in range(3):
            cov[i][j]+=p*v[i]*v[j]


class Gibbs:
    def __init__(self, c, q, tau, head):
        self.c=[[dy(v) for v in row] for row in c]
        self.cv=[[aq(v) for v in row] for row in self.c]
        self.d=[sum(v*v for v in r)/2-dy(w) for r,w in zip(self.c,q)]
        self.dv=[aq(v) for v in self.d]
        self.cf=np.asarray(c); self.df=np.asarray([float(x) for x in self.d])
        self.tau=tau; self.t=aq(tau); self.head=head
        self.dc2=sum((max(r[j] for r in self.c)-min(r[j] for r in self.c))**2 for j in range(3))
        self.soft=Soft(np.asarray(c),np.asarray(q),float(tau))
        self.count=0; self.fallback=0; self.cached={}
    def seed(self, x, proposed):
        # Floating proposals affect efficiency only. Every proposed seed is recast as a dyadic.
        key=tuple(float(v) for v in x)
        if key in self.cached:
            return self.cached[key]
        try:
            a=self.soft.batch(x[None,:],proposed[None,:])[-1][0]
            if not np.all(np.isfinite(a)):
                a=proposed
        except (ArithmeticError, np.linalg.LinAlgError, FloatingPointError):
            a=proposed
        self.cached[key]=a.copy()
        return a
    def query(self, x, proposed, hessian):
        self.count+=1
        a=self.seed(mid(x),proposed)
        seed=[aq(dy(v)) for v in a]
        ref=int(np.argmax(self.cf@a-self.df))
        # Use exact centered dyadics. The same fixed-site ratio is used for every tail bound.
        difs=[[p-q for p,q in zip(row,self.c[ref])] for row in self.c]
        difarb=[[aq(v) for v in d] for d in difs]
        values=[(dot(seed,w)-aq(di-self.d[ref]))/self.t for w,di in zip(difarb,self.d)]
        def ex(v):
            if v < -144:
                return iv(Q(0),Q(1,1<<144))
            return v.exp()
        exps=[ex(v) for v in values]
        total=sum(exps,arb(0))
        if not total>0:
            raise ArithmeticError('All-site Gibbs normalization has no positive lower bound')
        mean=[self.cv[ref][i]+sum((w*d[i] for w,d in zip(exps,difarb)),arb(0))/total for i in range(3)]
        res=sub(add(seed,mean),mul(2,x)); ar=hi(norm(res))
        # Algebraically centered dual to avoid using any unbounded exponent on physical scores.
        xc=[aq(dy(v)) for v in mid(x)];dx=sub(x,xc)
        dv0=-dot(seed,seed)/2+2*dot(xc,seed)-dot(xc,xc)-(dot(seed,self.cv[ref])-self.dv[ref])-self.t*total.log()
        dual=dv0+2*dot(sub(seed,xc),dx)-sum((v**2 for v in dx),arb(0))
        val=iv(lo(dual),hi(dual)+ar*ar/2)
        grad=mul(2,sub([v+UNIT*aq(ar) for v in seed],x))
        if not hessian:
            return val,grad,None,None
        rad=aq(ar)/self.t
        score=[v+UNIT*rad*norm(d) for v,d in zip(values,difarb)]
        retained=[i for i,z in enumerate(score) if not z < -80]
        if len(retained)>self.head:
            self.fallback+=1
            return val,grad,idmat(3,arb(-2)),idmat(3,arb(2))
        keep=set(retained)
        tail=sum((ex(z.upper()).upper() for i,z in enumerate(score) if i not in keep),arb(0))
        # With the reference score zero, denominator is at least one at the true solution.
        eps=min(Q(1),hi(tail)); pminus=[]; pplus=[]
        for i in retained:
            lower=arb(1); upper=arb(1)
            for j in retained:
                if i==j: continue
                ds=difarb[j]; di=difarb[i]
                dif=sub(ds,di)
                r0=values[j]-values[i]
                p=r0+UNIT*rad*norm(dif)
                lower+=ex(p.lower()).lower();upper+=ex(p.upper()).upper()
            # tail is an upper for the omitted unnormalized sum relative to the fixed ref.
            upper+=tail*ex(-score[i].lower()).upper()
            if not lower>0:
                raise ArithmeticError('Enclosed head Gibbs sum is nonpositive')
            pminus.append(max(Q(0),lo(1/upper)))
            pplus.append(min(Q(1),hi(1/lower)))
        vlo=idmat(3,Q(0));vhi=idmat(3,eps*self.dc2)
        for m,i in enumerate(retained):
            for n,j in enumerate(retained[:m]):
                v=[a-b for a,b in zip(self.c[i],self.c[j])]
                add_dyad(vlo,pminus[m]*pminus[n],v);add_dyad(vhi,pplus[m]*pplus[n],v)
        return val,grad,hm(vhi,self.tau),hm(vlo,self.tau)

class Frame:
    def __init__(self, paths, core):
        self.data,self.ids,self.root=restore(paths['hermite-spec'],core)
        self.n=self.data.N; self.h=self.data.h
        self.pieces=[]
        K=K1=K2=Q(0)
        for rows in self.data.pieces:
            c=[aq(rows[0][i])+sum((r*aq(rows[j+1][i]) for j,r in zip(self.ids,self.root)),arb(0)) for i in range(4)]
            self.pieces.append(c)
            be=[c[0],c[0]+c[1]/3,c[0]+2*c[1]/3+c[2]/3,sum(c)]
            d=[c[1],c[1]+c[2],c[1]+2*c[2]+3*c[3]]
            dd=[2*c[2],2*c[2]+6*c[3]]
            K=max(K,*(hi(v.abs_upper()) for v in be))
            K1=max(K1,*(hi(v.abs_upper())*self.n/self.h for v in d))
            K2=max(K2,*(hi(v.abs_upper())*(self.n/self.h)**2 for v in dd))
        self.K=K; self.K1=K1; self.K2=K2
        d=hi(aq(1+K*K).sqrt())
        self.rem=[K1+K*d, K2+2*K1*d+K*(K1+1+K*K),
                  K2+3*K*K1+(1+K*K)*d, K1+1+K*K]
        with np.load(paths['cloud'],allow_pickle=False) as z:
            if (str(z['core_summary_sha256'])!=sha(paths['core-return']) or str(z['core_spec_sha256'])!=sha(paths['hermite-spec'])
                    or str(z['finite_input_sha256'])!=sha(paths['finite-archive']) or dy(z['quarter_length'])!=self.h):
                raise ArithmeticError('True frame archive ancestry mismatch')
            self.ns=int(z['ns']);nu=int(z['nu']);self.U=int(z['grid_denominator'])
            self.w=Q(*map(int,z['halfwidth_fraction']));self.r=dy(z['support_radius'])
            ed=int(z['error_denominator']);self.ec=Q(int(z['center_node_error_numerator']),ed);self.en=Q(int(z['normal_node_error_numerator']),ed)
            self.cn=z['centers_grid'].reshape(self.ns,nu,3)[:,[0,-1]].copy()
            self.nn=z['normals_grid'].reshape(self.ns,nu,3)[:,[0,-1]].copy()
        self.nodes={}
    def kappa(self, a, b):
        j=min(3,int((a+b)/2)); x0,x1=(a-j,b-j) if j%2==0 else (j+1-b,j+1-a)
        idx=min(self.n-1,int(self.n*(x0+x1)/2))
        zl=self.n*x0-idx;zr=self.n*x1-idx
        if zl<0 or zr>1:
            raise ArithmeticError('A label interval crosses a Hermite piece')
        z=iv(zl,zr);c=self.pieces[idx]
        k=c[0]+z*(c[1]+z*(c[2]+z*c[3]))
        kp=(c[1]+z*(2*c[2]+3*z*c[3]))*aq((1 if j%2==0 else -1)*self.n/self.h)
        return k,kp
    def atnode(self,j):
        j%=self.ns
        if j in self.nodes:
            return self.nodes[j]
        def v(row,e):
            return [aq(Q(int(k),self.U))+UNIT*aq(e) for k in row]
        ns=[v(row,self.en) for row in self.nn[j]]
        c=[v(row,self.ec) for row in self.cn[j]]
        ps=[add(x,mul(aq(self.r),n)) for x,n in zip(c,ns)]
        f=aq(1+self.w*self.w).sqrt()
        gamma=mul(aq(Q(1,2)),add(ps[1],ps[0]))
        B=mul(aq(1/(2*self.w)),sub(ps[1],ps[0]))
        N=mul(f/2,add(ns[1],ns[0]));T=mul(f/aq(2*self.w),sub(ns[1],ns[0]))
        t=Q(4*j,self.ns);k,kp=self.kappa(t,t)
        NP=add(mul(-k,T),B)
        fields=[gamma,T,N,B]
        first=[T,mul(k,N),NP,mul(-1,N)]
        second=[mul(k,N),add(mul(kp,N),mul(k,NP)),add(mul(-kp,T),mul(-(1+k*k),N)),mul(-1,NP)]
        self.nodes[j]=(fields,first,second)
        return self.nodes[j]
    def frame(self,s0,s1):
        # s here is measured in quarter-length units. Taylor anchors use physical arclength.
        j=round((s0+s1)*self.ns/8)
        tn=Q(4*j,self.ns); d0=self.h*(s0-tn);d1=self.h*(s1-tn)
        ds=iv(d0,d1);a,b,c=self.atnode(j)
        mag=max(abs(d0),abs(d1))
        arr=[]
        for f,df,ddf,lim in zip(a,b,c,self.rem):
            rem=UNIT*aq(lim*mag**3/6)
            arr.append([x+ds*y+(ds**2)*z/2+rem for x,y,z in zip(f,df,ddf)])
        return (*arr,*self.kappa(s0,s1))


def cutoff(u0,u1,inner,w,bias):
    if not (u0>=inner or u1<=-inner) or max(abs(u0),abs(u1))>w:
        raise ArithmeticError('Outside the declared shoulder')
    sign=1 if u0>=0 else -1
    s=iv(min(abs(u0),abs(u1)),max(abs(u0),abs(u1)))
    v=(s-aq(inner))/aq(w-inner);q=1-v;b=aq(bias)
    c=q**3*(1+3*v+6*v**2)+b*v**3*q**3
    # The proved monotone cutoff range is 0..1 for the supplied |bias| <= 5.
    c=iv(max(Q(0),lo(c)),min(Q(1),hi(c)))
    dc=(-30*v**2*q**2+b*3*v**2*q**2*(1-2*v))*aq(sign/(w-inner))
    ddc=(-60*v*q*(1-2*v)+b*(6*v*q*(1-2*v)**2-6*v**2*q**2))/aq((w-inner)**2)
    return c,dc,ddc


def min_lower(M):
    C=[[((lo(x)+hi(x))/2) for x in row] for row in M]
    radius=max(sum((hi(M[i][j])-lo(M[i][j]))/2 for j in range(2)) for i in range(2))
    l,h=C[0][0],C[1][1];a=C[0][1]
    return lo((aq(l+h)-aq((l-h)**2+4*a*a).sqrt())/2)-radius


def negative_ray(M):
    D=np.asarray([[float(x.mid()) for x in row] for row in M])
    _,ev=np.linalg.eigh(D);v=[aq(dy(x)) for x in ev[:,0]]
    up=hi(bilinear(v,M,v))
    return (up,[str(dy(x)) for x in ev[:,0]]) if up<0 else None


class Decision:
    def __init__(self,frame,soft,row,bias):
        self.f=frame;self.soft=soft;self.w=Q(row['shoulder_width']);self.inner=Q(row['protected_true_width'])
        self.E=Q(row['analytic_height_rhs']['exact']);self.m=Q(row['uniform_fiber_increase']['exact'])
        self.rho=Q(row['whole_grafted_torus_D_upper']['exact'])/10;self.bias=bias
        self.plateau=Q(row['vertical_cutoff_plateau']['exact'])
        if self.m<=0 or self.E/self.m>=self.plateau or abs(bias)>5:
            raise ArithmeticError('The accepted vertical plateau cannot be used on all roots')
        self.kcap=1/self.rho
    def eval(self,box):
        s0,s1,v0,v1=box;u=iv(v0,v1);p,T,N,B,k,kp=self.f.frame(s0,s1);c,dc,ddc=cutoff(v0,v1,self.inner,self.w,self.bias)
        P=add(p,mul(u,B));Ps=sub(T,mul(u,N));Pu=B
        Pss=add(mul(k,N),mul(u,sub(mul(k,T),B)));Psu=mul(-1,N)
        geom_seed=mid(add(P,mul(aq(self.f.r)/((1+u**2).sqrt()),add(N,mul(u,T)))))
        b0,g0,hpL,hpU=self.soft.query(P,geom_seed,True)
        b0=iv(max(-self.E,lo(b0)),min(self.E,hi(b0)))
        Bs=dot(g0,Ps);Bu=dot(g0,B);bs=c*Bs;bu=dc*b0+c*Bu
        zl=-self.E/self.m;zr=-zl
        for _ in range(3):
            midz=(zl+zr)/2; X=add(P,mul(aq(midz),N))
            SS,gg,_,_=self.soft.query(X,geom_seed,False)
            F=SS-c*b0
            # The local certificate supplies Fz >= m. A uniform upper comes from the
            # 2-Lipschitz physical entropy gradient transported from the true base P.
            top=hi(norm(g0))+2*max(abs(zl),abs(zr))
            if top<self.m:
                raise ArithmeticError('Inconsistent zero bracket gradient bounds')
            row=aq(midz)-F/iv(self.m,top)
            newlo=max(zl,lo(row));newhi=min(zr,hi(row))
            if newlo>newhi:
                raise ArithmeticError('Empty parameter interval-Newton enclosure')
            if newlo==zl and newhi==zr:break
            zl,zr=newlo,newhi
        z=iv(zl,zr);X=add(P,mul(z,N))
        _,g,hxL,hxU=self.soft.query(X,geom_seed,True)
        gz=dot(g,N);den=iv(max(self.m,lo(gz)),hi(gz))
        factor=1-k*z
        if not factor>0:
            return dict(kind='undecided',why='transverse coordinate interval')
        W=add(add(mul(factor,T),mul(-u,N)),mul(z,B))
        zs=(bs-dot(g,W))/den;zu=(bu-dot(g,B))/den
        alpha=(bs-z*bu)/factor;h=add(mul(alpha,T),mul(bu,B))
        nv=norm(sub(g,h));nlo=max(self.m,lo(nv));nhi=hi(nv)
        if nlo>nhi:
            raise ArithmeticError('Contradictory normal length bounds')
        As=add(add(mul(factor,T),mul(zs-u,N)),mul(z,B));Au=add(B,mul(zu,N))
        metric=[[factor**2+(zs-u)**2+z**2,(zs-u)*zu+z],[(zs-u)*zu+z,1+zu**2]]
        hs= -k*alpha+bu; hss=(u*k-z*kp)*alpha-u*bu
        # This matrix is the part of V^T(D2 b - h.D2 X)V excluding chi*P'^T H_P P'.
        RR=[[c*dot(g0,Pss)-hss-2*zs*hs,c*dot(g0,Psu)+dc*Bs-zu*hs],
            [c*dot(g0,Psu)+dc*Bs-zu*hs,ddc*b0+2*dc*Bu]]
        tan=[As,Au];ptan=[Ps,Pu]
        low=[[bilinear(tan[i],hxL,tan[j])-c*bilinear(ptan[i],hpU,ptan[j])-RR[i][j] for j in range(2)] for i in range(2)]
        high=[[bilinear(tan[i],hxU,tan[j])-c*bilinear(ptan[i],hpL,ptan[j])-RR[i][j] for j in range(2)] for i in range(2)]
        # Evaluate one offdiagonal and copy it verbatim, since the mathematical endpoints are symmetric.
        for v in (low,high,metric):v[1][0]=v[0][1]
        lowbounds=[];bad=[]
        for sign in (1,-1):
            lower=low if sign==1 else high;upper=high if sign==1 else low
            M=[[aq(self.kcap*nlo)*metric[i][j]+sign*lower[i][j] for j in range(2)] for i in range(2)]
            lowbounds.append(min_lower(M))
            if s0==s1 and v0==v1:
                M=[[aq(self.kcap*nhi)*metric[i][j]+sign*upper[i][j] for j in range(2)] for i in range(2)]
                w=negative_ray(M)
                if w:
                    vec=[aq(Q(t)) for t in w[1]]
                    denup=nhi*hi(bilinear(vec,metric,vec))
                    if denup<=0:raise ArithmeticError('Nonpositive upper for the physical directional metric')
                    normal_curvature_lower=self.kcap-w[0]/denup
                    bad.append(dict(sign=sign,quadratic_upper=str(w[0]),tangent_direction=w[1],
                         normal_curvature_abs_lower=str(normal_curvature_lower),
                         actual_reach_below_one_tenth_diameter=bool(normal_curvature_lower*self.Dlower>10)))
        return dict(kind='point_violation' if bad else ('pass' if min(lowbounds)>=0 else 'undecided'),
                    lower=[str(x) for x in lowbounds],upper_violations=bad,height=[str(zl),str(zr)])

def protected_diameter_lower(path,row):
    # Use the labels of a previously located physical pair. All witnesses below
    # are re-evaluated on the actually protected true ribbon, without extrapolation.
    ids=row['diameter_sources']['true_extreme_node_pair']
    with np.load(path,allow_pickle=False) as z:
        ns=int(z['ns']);nu=int(z['nu']);scale=int(z['grid_denominator'])
        c=z['centers_grid'].reshape(ns,nu,3); n=z['normals_grid'].reshape(ns,nu,3)
        w=Q(*map(int,z['halfwidth_fraction'])); inner=Q(row['protected_true_width'])
        r=dy(z['support_radius']); d=int(z['error_denominator'])
        err=(int(z['center_node_error_numerator'])+r*int(z['normal_node_error_numerator']))/d
        if min(ns,nu,scale,w,inner,r,d)<=0 or err<0 or len(ids)!=2 or any(not 0<=i<2*ns for i in ids):
            raise ArithmeticError('Invalid source addresses for a protected material chord')
        pts=[]
        for i in ids:
            j=int(i)%ns
            u=(1 if i<ns else -1)*min(inner,w)
            left=(1-u/w)/2;right=1-left
            pts.append([(left*(int(c[j,0,k])+r*int(n[j,0,k]))+
                         right*(int(c[j,-1,k])+r*int(n[j,-1,k])))/scale for k in range(3)])
    return max(Q(0),lo(aq(sum((x-y)**2 for x,y in zip(*pts))).sqrt())-2*err)


def geometry(paths, selected, precision, head):
    ctx.prec=precision
    read=lambda name:json.loads(Path(paths[name]).read_text())
    local=read('local-return');graft=read('graft-return');sh=read('shoulder-return');core=read('core-return')
    aliases={'cloud':'cloud','finite_archive':'finite-archive','core_return':'core-return','support_return':'support-return'}
    required={k:sha(paths[v]) for k,v in aliases.items()}
    if local['source']!=required or graft['input_addresses']!=dict(required,local=sha(paths['local-return']),material=sha(paths['material-return'])):
        raise ArithmeticError('Graft, local report and full cloud parents differ')
    reg=graft['new_weight_regular_geometry'];Old=graft['whole_entropic_analytic_skin']
    if reg['state_sha256']!=sha(paths['regular-state']) or sh['source_graft_sha256']!=sha(paths['graft-return']) or not Old['entropic_analytic_closed_torus_proved']:
        raise ArithmeticError('Missing accepted parent entropy surface')
    material=read('material-return')
    if material['cloud_sha256']!=required['cloud'] or material['support_return_sha256']!=required['support_return']:
        raise ArithmeticError('True label certificate differs')
    matches=[v for v in sh['rows'] if v['state_sha256']==sha(paths['shoulder-seed'])]
    if len(matches)!=1:
        raise ArithmeticError('The supplied shoulder seed is not an addressed actual row')
    ss=matches[0]
    match=[v for v in graft['exact_true_ribbon_replacement']
           if v['genuine_C2_closed_torus_exactly_contains_marked_ribbon']
           and float(Q(v['shoulder_width']))==ss['width'] and float(Q(v['protected_true_width']))==ss['protected_width']]
    if len(match)!=1:
        raise ArithmeticError('A unique accepted true-graft width is required')
    row=match[0];w=Q(row['shoulder_width'])
    if not any(Q(v['width'])==w and v['actual_local_tube_injective'] for v in local['rows']):
        raise ArithmeticError('Missing true local coordinate injectivity')
    with np.load(paths['finite-archive'],allow_pickle=False) as z:
        sites=z['centers'];old=z['squared_radii'].copy();n0=int(z['original_site_count'])
    with np.load(paths['regular-state'],allow_pickle=False) as z:
        q=z['squared_radii'].copy()
        if str(z['finite_parent_sha256'])!=required['finite_archive']:
            raise ArithmeticError('Regular sites address another parent')
    caps=sorted(read('support-return')['auxiliary_caps'],key=lambda x:x['site'])
    if len(old)!=n0+12 or len(caps)!=12:
        raise ArithmeticError('Unexpected corrected site count')
    for j in range(0,12,4):
        old[n0+j:n0+j+4]=min(list(old[n0+j:n0+j+4])+[float(Q(v['certified_q2_floor'])) for v in caps[j:j+4]])
    if not np.array_equal(q,old):
        raise ArithmeticError('Corrected weight bytes differ from the addressed cap rule')
    frame=Frame(paths,core);tau=Q(Old['tau']);S=Gibbs(sites,q,tau,head)
    D=Decision(frame,S,row,dy(ss['profile_bias']))
    with np.load(paths['shoulder-seed'],allow_pickle=False) as z:
        s=z['s'];u=z['u'];k=z['kmax']
    ids=np.argsort(-k,kind='stable')
    probes=[]
    for i in ids:
        t=(dy(s[i])/frame.h)%4
        # The NPZ endpoints may round outside the nominal rational limit. Clamping selects
        # the explicitly recorded true label and does not inherit the source's floating curvature.
        v=(1 if u[i]>=0 else -1)*min(w,max(D.inner,abs(dy(u[i]))))
        if abs(dy(u[i]))+Q(1,10**12)<D.inner:continue
        probes.append([str(t),str(v)])
        if len(probes)>=selected:break
    if selected==0:probes=[]
    return D,ss,Old,probes


def basebox(D,i):
    j=i//2;n=D.f.n
    a,b=(D.inner,D.w) if i%2 else (-D.w,-D.inner)
    return Q(j,n),Q(j+1,n),a,b


def halfbox(D, box, bit):
    s,t,u,v=box
    if D.f.h*(t-s)>=v-u:
        h=(t+s)/2
        return (s,h,u,v) if bit=='0' else (h,t,u,v)
    h=(u+v)/2
    return (s,t,u,h) if bit=='0' else (s,t,h,v)


def boxat(D,i,path):
    b=basebox(D,i)
    for c in path:b=halfbox(D,b,c)
    return b


def validate_cover(n, rows):
    groups={}
    for i,path in rows:
        if not isinstance(i,int) or not 0<=i<n or len(path)>100 or any(v not in '01' for v in path):
            raise ArithmeticError('Invalid binary frontier address')
        groups.setdefault(i,[]).append(path)
    if len(groups)!=n:raise ArithmeticError('Some full-domain boxes are missing')
    for p in groups.values():
        p.sort()
        if any(b.startswith(a) for a,b in zip(p,p[1:])) or sum((Q(1,1<<len(a)) for a in p),Q(0))!=1:
            raise ArithmeticError('Saved boxes do not form a disjoint complete cover')


def validate_state(D,probes,state):
    graft_read=json.loads(Path(paths['graft-return']).read_text())
    physical_row=next(q for q in graft_read['exact_true_ribbon_replacement']
                      if Q(q['shoulder_width'])==D.w and Q(q['protected_true_width'])==D.inner
                      and q['genuine_C2_closed_torus_exactly_contains_marked_ribbon'])
    D.Dlower=protected_diameter_lower(paths['cloud'],physical_row)
    n=8*D.f.n
    for rec in state['passed']:
        if not isinstance(rec,list) or len(rec)!=3 or not isinstance(rec[2],list) or len(rec[2])!=2 or min(map(Q,rec[2]))<0:
            raise ArithmeticError('Stored passed leaf lacks two nonnegative rational matrix bounds')
    validate_cover(n,state['pending']+[v[:2] for v in state['passed']])
    if state['visits']!=len(state['pending'])-n+2*len(state['passed']):
        raise ArithmeticError('Visit count is inconsistent with the covered binary forest')
    rows=state['point_rows']
    if len(rows)>len(probes):
        raise ArithmeticError('Too many recorded actual point decisions')
    violations=[]
    for idx,row in enumerate(rows):
        s,u=probes[idx]
        if row['quarter_units']!=s or row['u']!=u or Q(row['physical_s'])!=Q(s)*D.f.h:
            raise ArithmeticError('Recorded point differs from its fixed true label')
        val=row['decision'];kind=val['kind'];hits=val.get('upper_violations',[])
        if kind not in ('pass','undecided','point_violation') or bool(hits)!=(kind=='point_violation'):
            raise ArithmeticError('Incoherent point decision/violation flag')
        if kind=='pass' and (len(val['lower'])!=2 or min(map(Q,val['lower']))<0):
            raise ArithmeticError('A stored passed point has no two nonnegative bounds')
        if kind=='point_violation':
            for h in hits:
                vec=list(map(Q,h['tangent_direction']))
                if h['sign'] not in (-1,1) or Q(h['quadratic_upper'])>=0 or len(vec)!=2 or not any(vec):
                    raise ArithmeticError('Invalid pointwise negative quadratic witness')
            violations.append(row)
    if len(violations)>1 or (violations and violations[0]!=rows[-1]) or state['violation']!=(violations[0] if violations else None):
        raise ArithmeticError('Resumed global violation does not match its actual point record')


def atomic_write(path, text):
    tmp=path.with_suffix('.new')
    tmp.write_text(text)
    tmp.replace(path)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in NAMES+('addresses','output'):ap.add_argument('--'+key,required=True)
    ap.add_argument('--resume');ap.add_argument('--resume-sha');ap.add_argument('--budget',type=int,default=6)
    ap.add_argument('--points',type=int,default=2);ap.add_argument('--max-depth',type=int,default=14)
    ap.add_argument('--head-limit',type=int,default=12);ap.add_argument('--precision',type=int,default=176)
    o=ap.parse_args();start=time.perf_counter_ns()
    if not (0<=o.budget<=5000 and 0<=o.points<=100 and 0<=o.max_depth<=64 and 1<=o.head_limit<=48 and 144<=o.precision<=512):
        raise ValueError('Out-of-range finite budget, head limit, depth or precision')
    if bool(o.resume)!=bool(o.resume_sha):raise ValueError('A resumed proof frontier needs its actual expected SHA')
    paths={k:getattr(o,k.replace('-','_')) for k in NAMES}
    addrs={k:sha(v) for k,v in paths.items()};expected=json.loads(Path(o.addresses).read_text())
    if addrs!=expected:raise ArithmeticError('The exact per-input SHA manifest did not match')
    folder=Path(o.output);folder.mkdir(parents=True,exist_ok=True)
    D,ss,old,probes=geometry(paths,o.points,o.precision,o.head_limit)
    n=8*D.f.n
    import torsion_helix_true_continuous_support as support_mod
    import torsion_helix_certified_closed_frenet_ribbon as frame_mod
    engine=[sha(__file__),sha(support_mod.__file__),sha(frame_mod.__file__)]
    signature=dict(inputs=addrs,proof_implementation=engine,phase='positive and negative actual shoulder',rho=str(D.rho),
                   bias=str(D.bias),points=o.points,probe_labels=probes)
    central=(D.f.K+hi(aq(D.f.K**2+4).sqrt()))/2
    central_ok=central*D.rho<=1
    old_ok=Q(old['entire_analytic_entropy_skin_reach_lower']['exact'])>=D.rho
    far=bool(ss['normal_ray_bound']['strict_all_normal_rays_excluded_by_global_constants'])
    # Unlike the candidate location/curvature arrays, this flag comes from the addressed
    # rational whole_rays guard of the same shape, reported separately here.
    frontier_path=folder/'frontier.json'; result_path=folder/'return.json'
    if o.resume:
        if sha(o.resume)!=o.resume_sha:raise ArithmeticError('Unaddressed resumed frontier')
        state=json.loads(Path(o.resume).read_text())
        if state['signature']!=signature:raise ArithmeticError('Frontier belongs to another mathematical input or implementation')
    else:
        # Begin with complete roots. Use actual peak labels only to prioritize, not to remove, roots.
        order=[]
        for s,u in probes:
            j=min(4*D.f.n-1,int(Q(s)*D.f.n));i=2*j+int(Q(u)>0)
            if i not in order:order.append(i)
        first=set(order)
        order.extend(i for i in range(n) if i not in first)
        state=dict(signature=signature,pending=[[i,''] for i in order],passed=[],point_rows=[],visits=0,violation=None)
    validate_state(D,probes,state)
    def save():
        atomic_write(frontier_path,json.dumps(state,allow_nan=False,separators=(',',':'))+'\n')
        shoulders=not state['pending'] and state['violation'] is None
        result=dict(inputs=addrs,phase_signature=signature,frontier_sha256=sha(frontier_path),proof_precision_bits=o.precision,
                    status=('pointwise_requested_radius_curvature_violation' if state['violation'] else
                            'complete_shoulders' if shoulders else 'undecided_frontier'),
                    central_kappa_upper=str(central),central_band_curvature_passed=central_ok,
                    unchanged_entropy_curvature_passed_from_its_own_certified_reach=old_ok,
                    all_genuine_shoulder_curvatures_passed=shoulders,all_grafted_curvatures_passed=bool(central_ok and old_ok and shoulders),
                    inherited_independent_all_normal_ray_guard=far,
                    all_grafted_reach_sufficient_conditions_passed=bool(central_ok and old_ok and shoulders and far),
                    stored_passed_leaves=len(state['passed']),unresolved_leaves=len(state['pending']),total_box_visits=state['visits'],
                    point_checks=state['point_rows'],point_violation=state['violation'],gibbs_queries_this_run=D.soft.count,
                    actual_diameter_lower_from_protected_ribbon=str(D.Dlower),
                    actual_reach_below_one_tenth_diameter_proved=any(v['actual_reach_below_one_tenth_diameter']
                        for p in state['point_rows'] for v in p['decision'].get('upper_violations',[])),
                    full_hessian_fallbacks_this_run=D.soft.fallback,science_ns=time.perf_counter_ns()-start,
                    scope='The requested point test uses rho=D_upper/10. The separate actual-ratio exclusion also requires its directed normal-curvature lower times an independently evaluated genuine protected chord to exceed ten. A finite frontier does not certify all curvatures.')
        atomic_write(result_path,json.dumps(result,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n')
        return result
    save()
    for s,u in probes[len(state['point_rows']):]:
        if state['violation']:break
        val=D.eval((Q(s),Q(s),Q(u),Q(u)))
        rec=dict(physical_s=str(Q(s)*D.f.h),quarter_units=s,u=u,decision=val)
        state['point_rows'].append(rec)
        if val['kind']=='point_violation':state['violation']=rec
        save();print('TRUE_SHOULDER_DIRECTED_POINT '+json.dumps(rec),flush=True)
    for _ in range(o.budget):
        if state['violation'] or not state['pending']:break
        # Do not repeat a previous depth-limited inconclusive box at the same limit.
        idx=next((j for j,(_,p) in enumerate(state['pending']) if len(p)<o.max_depth),None)
        if idx is None:break
        idxroot,path=state['pending'][idx];box=boxat(D,idxroot,path);val=D.eval(box)
        state['pending'].pop(idx);state['visits']+=1
        if val['kind']=='pass':
            state['passed'].append([idxroot,path,val['lower']])
        else:
            state['pending'].extend([[idxroot,path+'0'],[idxroot,path+'1']])
        save();print('TRUE_SHOULDER_DIRECTED_BOX '+json.dumps(dict(root=idxroot,path=path,value=val)),flush=True)
    validate_state(D,probes,state)
    ret=save();print('TRUE_SHOULDER_DIRECTED_RETURN '+json.dumps(ret,sort_keys=True),flush=True)


if __name__=='__main__':
    begin=time.perf_counter_ns()
    try:main()
    finally:print('TRUE_SHOULDER_DIRECTED_SCIENCE_NS',time.perf_counter_ns()-begin,flush=True)
