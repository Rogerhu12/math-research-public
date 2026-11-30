"""Actual six-chart 93a interval parent on uniform material v and co-rotating angle cells."""
import argparse,hashlib,importlib.util,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def module(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

G=module('3f95_short_waist_rolled_band_cover');U=G.U;S=U.S;E=U.E;I=U.I;T=G.T;rat=U.rat
ZERO=I(0)
EXPECTED='9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64'
FIELD='93a22f7f141d9c1fcb7696cab2dc2bae150d9bdcdaeccb07a290525c56974d45'
KINDS=('outer','flat','inner','inner','flat','outer')
BREAKS=(Q(1,6),Q(17,30),Q(7,120),Q(13,120),S.d,Q(21,100),Q(706,1000),Q(906,1000))
def pm(q):
    q=rat(Q(q));return I(-q.h,q.h)
def add(a,b):return [U.add(x,y) for x,y in zip(a,b)]
def reflect(z,lower):return [[a,b,-c if lower else c] for a,b,c in z]
def hull(values):
    if len(values)==1:return values[0]
    return [[I(np.minimum.reduce([p[i][j].l for p in values]),np.maximum.reduce([p[i][j].h for p in values])) for j in range(3)] for i in range(6)]
def chart_scale(row,s):
    return [U.scales((I(1),s,s.square())[d],q) for q,(d,_) in zip(row,U.ords)]

class RolledBase:
    """Six vectors in the instantaneous (e_r(u),e_theta(u),e_z) frame.

    v always grows from a rim to an equator; on plane charts r=1+.12v.
    Differentiate these six Cartesian vectors with respect to v and u.
    The returned derivatives already include the cylindrical frame derivatives.
    """
    def __init__(self,seed,field,n,arc=65536):
        if G.sha(seed)!=E.expected or G.sha(field)!=EXPECTED or n%12:raise ValueError('different physical inputs or grid')
        with np.load(field,allow_pickle=False) as z:
            ks=z['ks'];c=z['c'];nr=int(z['spans'])
            assert hashlib.sha256(c.tobytes()).hexdigest()==FIELD and str(z['physics'])==E.expected
        self.n=n;self.root=S.F.Bound()
        self.bands=[G.Band(t,nr,ks,G.NativeArc(outer,arc)) for t,outer in zip(c.reshape(2,nr+1,len(ks)*2+1,3),(True,False))]
        idx=np.arange(n)
        # Block uses centered cells [(j-1/2)/n,(j+1/2)/n] in co-rotating turns.
        def centered(k,cos):
            k=int(k);q=(idx*k+(n//4 if cos else 0))%n
            sign=np.where(q>n//2,-1,1)
            z=q%(n//2);z=np.minimum(z,n//2-z)
            return E.unit(E.wide(I(sign)*S.D.small_trig(2*E.PI*I(z)/n),k*E.PI/n))
        cs,sn=centered(1,True),centered(1,False)
        self.ct,self.st=centered(3,True),centered(3,False)
        c0=[centered(k,True) for k in ks];s0=[centered(k,False) for k in ks]
        one=I(np.ones(n));empty=I(np.zeros(n))
        self.phi=(cs,sn,[T.stack([one]+c0+s0),T.stack([empty]+[-k*z for k,z in zip(ks,s0)]+[k*z for k,z in zip(ks,c0)]),
                            T.stack([empty]+[-k*k*z for k,z in zip(ks,c0)]+[-k*k*z for k,z in zip(ks,s0)])])
        # Published edge tables are indexed by the S2 arclength preimage xi.
        # Rebin through the analytic delta=xi-theta, paying all neighboring cells.
        src=2*n;ix=np.arange(src)
        left,right,_,_=E.read_edges(seed,src)
        delta=E.analytic(src)[3]
        ang=I((2*E.PI*I(ix)/src).l,(2*E.PI*I(ix+1)/src).h)-delta
        img=[ang-2*E.PI,ang,ang+2*E.PI]
        lo=np.concatenate([w.l for w in img]);hi=np.concatenate([w.h for w in img])
        target=I((E.PI*I(2*idx-1)/n).l,(E.PI*I(2*idx+1)/n).h)
        l=np.searchsorted(np.maximum.accumulate(hi),target.l,'left')-src
        r=np.searchsorted(np.minimum.accumulate(lo[::-1])[::-1],target.h,'right')-1-src
        assert np.all(r>=l) and np.max(r-l)<src and min(l)>-src and max(r)<2*src
        def gather(x):
            m=int(max(r-l));jj=(l[:,None]+np.arange(m+1)[None,:])%src
            ok=np.arange(m+1)[None,:]<=r[:,None]-l[:,None]
            return I(np.min(np.where(ok,x.l[jj],np.inf),axis=1),np.max(np.where(ok,x.h[jj],-np.inf),axis=1))
        self.edges=[[[[gather(v) for v in z] for z in derivatives] for derivatives in tab] for tab in (left,right)]

    def shoulder(self,r,ids,j):
        # Published Euclidean vector norms, from the exact R419 shape proof.
        # With the polar covariant combinations this remains valid on every
        # angular subdomain, including the two ends of every finite spline.
        assert r.l.item()>1.019999 and r.h.item()<1.068001
        b=lambda z:I(np.zeros(len(ids)))+pm(z)
        P=[r+b('.04895'),b('.04895'),rat(S.c*S.fz)+b('.01020')]
        V=[1+b('.101522'),b('.101522'),b('.101522')]
        U1=[b('.028051'),r+b('.028051'),b('.028051')]
        A=[b('.614721') for _ in range(3)]
        B=[(z+b('.167300'))/r for z in U1]
        C=[-r*z+b('.102864') for z in V]
        return reflect(chart_scale([P,V,U1,A,B,C],rat(Q(3,25))),j>=3)

    def jets(self,j,a,b,ids=None,marks=True):
        a,b=Q(a),Q(b)
        if not (0<=a<b<=1) or any(a<t<b for t in BREAKS):raise ValueError(('subdivide at exact native breaks',a,b))
        if ids is None:ids=np.arange(self.n)
        ids=np.asarray(ids,dtype=int)
        if j not in range(6) or not np.all((ids>=0)&(ids<self.n)):raise ValueError('chart or angular cells')
        kind=KINDS[j];p,nat=U.radial_root([(a,b)],kind,self.root,b<=S.d)
        if kind=='flat' and a>=U.cut and b<=(U.rb-1)*Q(25,3):return self.shoulder(nat[0],ids,j)
        upper=j<3
        outer=kind=='outer' or (kind=='flat' and a>=(U.rb-1)*Q(25,3))
        band=self.bands[int(not outer)]
        phi=(self.phi[0][ids],self.phi[1][ids],[z[:,ids] for z in self.phi[2]])
        correction=T.jets(band.factors(kind,upper,(a,b),nat,outer),phi)
        native=U.B.physical(U.B.coeff(kind,p,nat,(b<=Q(21,100),kind=='outer' and a>=Q(706,1000) and b<=Q(906,1000))),self.ct[ids],self.st[ids])
        r,v,vv=nat[:3]
        bases=[]
        if r.l.item()<=rat(U.inside).h or r.h.item()>=rat(U.outside).l:bases.append(add(reflect(native,not upper),correction))
        for edge,end,table in zip((U.r0,U.rb),(U.inside,U.outside),self.edges):
            x=(r-rat(edge))*rat(1/(end-edge))
            if x.h.item()<0 or x.l.item()>1:continue
            h=U.hermite(I(max(0,x.l.item()),min(1,x.h.item())),end-edge)
            q=[[sum((h[i][m]*table[m][d][k][ids] for m in range(3)),ZERO) for k in range(3)] for i,d in U.ords]
            P,V,W,A,B,C=q
            extra=[P,U.scales(v,V),W,U.add(U.scales(v.square(),A),U.scales(vv,V)),U.scales(v,B),C]
            bases.append(add(reflect(add(native,extra),not upper),correction))
        assert bases
        result=hull(bases)
        if marks and kind=='flat' and b>=Q(7,120) and a<=Q(13,120):
            for row,margin in zip(result,U.footprint(p,a,b)):row[2]=row[2]+margin
        return result

    def with_block(self,block,j,sub,qs,q1,q2,ids=None,marks=True):
        """Return parent and corrected interval jets in Block's own interval class.

        qs,q1,q2 are the original complete meridian arclength and its two
        derivatives with respect to increasing v (including reverse-chart signs).
        They are constructed by the periodic field consumer, exactly as for 13b.
        """
        if len(sub)!=len(qs.l) or self.n!=len(block.cos.l):raise ValueError('different shape or angular partition')
        jj=np.arange(self.n) if ids is None else np.asarray(ids,dtype=int)
        rects=[self.jets(j,a,b,jj,marks) for a,b in sub]
        corr=block.correction(qs,q1,q2);cls=type(corr[0][0])
        base=[[cls(np.stack([np.broadcast_to(q[k][d].l,(1,len(jj)))[0] for q in rects]),
                   np.stack([np.broadcast_to(q[k][d].h,(1,len(jj)))[0] for q in rects]))
               for d in range(3)] for k in range(6)]
        child=[[q+change[:,jj] for q,change in zip(row,delta)] for row,delta in zip(base,corr)]
        return base,child


def read_correction(path,expected):
    """Verify the physical parent, time basis, exact rows, and coefficient digest."""
    if not isinstance(expected,str) or len(expected)!=64:
        raise ValueError('external coefficient SHA256 required')
    with np.load(path,allow_pickle=False) as z:
        c=z['c']
        for key,ref in [('metric','R395-original-angular-mean'),
                        ('parent_kind','complete-rolled-two-band-world-Cartesian'),
                        ('parent_archive',EXPECTED),('parent_coefficients',FIELD),('shoulder_archive',E.expected)]:
            if str(z[key])!=ref:raise ValueError((key,str(z[key]),ref))
        n,m,d=(int(z[k]) for k in ('spans','modes','time_degree'))
        if (not bool(z['periodic']) or float(z['phase_end'])!=np.pi/3 or n<6 or m<1 or d<0
            or c.shape!=(d+1,n,2*m+1,3) or c.dtype!=np.float64 or not np.isfinite(c).all()):
            raise ValueError('invalid complete periodic field')
    actual=hashlib.sha256(np.asarray(c,dtype='<f8').tobytes()).hexdigest()
    if actual!=expected:raise ValueError(('Cartesian coefficient digest',actual,expected))
    return c,n,m,d

def block_fixture(seed,field,path,expected):
    """Compare the summed enclosure to independent world Cartesian values."""
    A=module('3f95_strong_waist_complete_field_tube')
    N=module('3f95_root_complete_waist_positions')
    model=module('3f95_strong_waist_complete_two_band_parent').Outer(seed,field)
    c,spans,modes,degree=read_correction(path,expected)
    space=N.Space(spans,modes,degree)
    n=96;ids=np.array([0,1,7,19,36,63,95])
    stencil=RolledBase(seed,field,n,4096)
    edges=sorted({Q(i,256) for i in range(257)}|set(BREAKS))
    arc,kinds,pre=A.D.arc_edges(edges)
    time0=Q(7,24);time1=Q(8,24)
    block=A.Block(A.deriv_controls(c),time0,time1,n,4096)
    worst=-np.inf;cw=-np.inf;count=0;delta_count=0;max_change=0.
    for j in range(6):
        rev=j in (0,1,3);sg=-1 if rev else 1
        ap=arc[kinds[j]]
        for near in (Q(1,16),Q(1,4),Q(5,8),Q(7,8)):
            i=edges.index(near);a,b=edges[i:i+2];sub=[(a,b)]
            _,speed,acc=A.native(kinds[j],j,sub,stencil.root)
            qi=A.I(ap.l[[i]],ap.h[[i+1]])
            qs=(pre[j]+(ap[-1]-qi if rev else qi))/pre[-1]
            q1=sg*speed[:,0]/pre[-1];q2=sg*acc[:,0]/pre[-1]
            _,child=stencil.with_block(block,j,sub,qs,q1,q2,ids)
            delta=block.correction(qs,q1,q2)
            v=float((a+b)/2);t=np.array([1-v if rev else v])
            for dh,off in ((.23,-.43),(.81,.36)):
                h=(float(time0)+dh*float(time1-time0))*np.pi/3
                u=(ids+off)*2*np.pi/n+h
                F=model.six(j,t,u,h);r=space.factors(j,t)
                for k,(av,bu) in enumerate(U.ords):
                    z=np.einsum('k,tr,wa,krac->twc',space.time([h])[0],r[av],
                                N.angular(u,modes,bu),c,optimize=True)
                    max_change=max(max_change,float(abs(z).max()))
                    for qq,rr,cc in ((delta[k],z,False),(child[k],F[k]+z,True)):
                        x,y,zz=rr[0].T*sg**av
                        for q,value in zip(qq,[x*np.cos(u)+y*np.sin(u),-x*np.sin(u)+y*np.cos(u),zz]):
                            lo=(q.l[0] if cc else q.l[0,ids]);hi=(q.h[0] if cc else q.h[0,ids])
                            escape=float(np.max(np.maximum(value-hi,lo-value)))
                            if cc:worst=max(worst,escape);count+=len(ids)
                            else:cw=max(cw,escape);delta_count+=len(ids)
    if max(worst,cw)>3e-12 or not max_change>0:raise ArithmeticError((worst,cw,max_change))
    print(json.dumps(dict(archive=EXPECTED,field=FIELD,correction=expected,
          correction_archive=G.sha(path),space=[spans,modes,degree],real_child_components=count,
          real_correction_components=delta_count,child_max_violation=worst,
          correction_max_violation=cw,witnessed_max_correction_component=max_change)),flush=True)

def fixture(seed,field):
    model=module('3f95_strong_waist_complete_two_band_parent').Outer(seed,field)
    n=96;ids=np.array([0,1,7,19,36,63,95])
    stencil=RolledBase(seed,field,n,4096);count=0;worst=-1e300
    for j in range(6):
        rev=j in (0,1,3);sign=-1 if rev else 1
        for v in map(Q,['.031','.083','.17','.39','.59','.78','.95']):
            half=Q(1,100000);bb=stencil.jets(j,v-half,v+half,ids)
            for off,h in ((-.43,0.),(.21,.37),(.45,np.pi/3)):
                theta=2*np.pi*(ids+off)/n;u=theta+h
                actual=model.six(j,[float(1-v if rev else v)],u,h)
                for q,X,(k,_) in zip(bb,actual,U.ords):
                    x,y,z=X[0].T*sign**k
                    for box,value in zip(q,[x*np.cos(u)+y*np.sin(u),-x*np.sin(u)+y*np.cos(u),z]):
                        worst=max(worst,float(np.max(np.maximum(box.l-value,value-box.h))))
                        count+=len(value)
    if worst>3e-12:raise ArithmeticError(('numerical parent escapes',worst))
    print(json.dumps(dict(archive=EXPECTED,field=FIELD,real_component_checks=count,maximum_violation=worst)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('seed');p.add_argument('field');p.add_argument('--fixture',action='store_true',required=True)
    p.add_argument('--correction');p.add_argument('--expect')
    o=p.parse_args()
    if bool(o.correction)!=bool(o.expect):p.error('--correction and --expect must be supplied together')
    if o.correction:block_fixture(o.seed,o.field,o.correction,o.expect)
    else:fixture(o.seed,o.field)
