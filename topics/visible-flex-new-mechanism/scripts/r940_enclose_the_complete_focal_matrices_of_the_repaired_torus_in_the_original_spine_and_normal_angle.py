"""Direct two-dimensional focal matrix test on the actual full normal circles
and an arbitrary closed interval of motion. Symmetry is applied only to the
true base tube; all ten moving Gaussian centers are kept in the world frame."""
import json,os,pathlib
import numpy as np
from flint import arb
import r940_certify_the_repaired_torus_initial_diameter_at_stationary_support_points_and_both_actual_endpoint_displacements as rep
import r940_interval_vector_fields_for_the_rolling_test_on_a_gaussian_deformation_of_a_tube as ar
mark=rep.mark;proof=mark.proof;geom=rep.geom;pa=rep.pa
A=arb;I=ar.I;Q=10**7;R=ar.ai(A(237)/250);w2=ar.ai((A(21)/10)**2);w4=w2*w2
def matrix_seed():
    return [[I(int(i==j)) for j in range(3)] for i in range(3)]
class Enclosure:
    def __init__(self,lo,hi,den,n,v,blend,sc,model,boundary_type=mark.Boundary):
        self.x=mark.bx(lo,hi,den);self.h=self.x*7/10;self.nb=n
        h=self.h;self.b=boundary_type(h,n);self.scale=ar.ai(sum(x*y for x,y in zip(rep.Hphi(self.x),sc)))
        cc=geom.polynomial(model,v,self.x);factor=1-blend*(1-self.x)**2
        self.c=[ar.ai(factor*y) for y in cc[:39]]
        self.centers=[[ar.ai(t) for t in p] for p in self.b.centers]
        tr,_,__=proof.initial(n);tab=[];kp=[]
        for z in tr:
            sn,cn,s2,c2,s3,c3,s6,c6=z
            a=3*(1-h)/10;b=-99*h/200;g=4*(A(3)/10).sqrt()*(1-h)
            w=(-sn-3*a*s3,cn-3*a*c3,g*c2+b*c6)
            dw=(-cn-9*a*c3,-sn+9*a*s3,-2*g*s2-6*b*s6)
            t=mark.normalized(w);tangent=sum(s*v for s,v in zip(t,dw));Z=mark.normalized([v-s*tangent for s,v in zip(t,dw)])
            tab.append([proof.endpoints(s,Q) for s in Z]);speed,turn,_=proof.wave(z,A(0));kp.append(turn/(proof.S*speed))
        tab=np.array(tab,dtype=np.int64)
        rat=mark.bx(*self.b.oturn[-1],1)/mark.bx(*self.b.iturn[-1],1)
        klo=[];ku=[]
        for i in range(n):
            lo=int(self.b.iturn[i,0])*int(self.b.oturn[-1,0])//int(self.b.iturn[-1,1])
            hi=-(-int(self.b.iturn[i+1,1])*int(self.b.oturn[-1,1])//int(self.b.iturn[-1,0]))
            a,b=self.b.time_range(i,i+1) if hasattr(self.b,"time_range") else mark.section(self.b.oturn,lo,hi)
            k=[proof.endpoints(kp[i]*rat*mark.bx(l,u,Q),Q) for l,u in zip(tab[a:b,:,0].min(0),tab[a:b,:,1].max(0))]
            klo.append([s[0] for s in k]);ku.append([s[1] for s in k])
        self.src=[(self.b.xl,self.b.xu,proof.POS),(self.b.tl,self.b.tu,proof.Q),(np.array(klo),np.array(ku),Q)]
        self.cache={}
    def ranges(self,nx):
        if nx not in self.cache:
            stride=self.nb//nx
            assert nx*stride==self.nb
            self.cache[nx]=[(l.reshape(nx,stride,3).min(1),u.reshape(nx,stride,3).max(1),q) for l,u,q in self.src]
        return self.cache[nx]
    def test(self,octant,ids,nx,nu,cot,sit):
        s=ids[:,0];u=ids[:,1]
        x,t,k=([ar.quant(l[s,k],h[s,k],q) for k in range(3)] for l,h,q in self.ranges(nx))
        e=ar.normalized(ar.cross(t,[I(1),I(0),I(0)]));f=ar.cross(t,e)
        co=ar.quant(cot[u,0],cot[u,1],Q);si=ar.quant(sit[u,0],sit[u,1],Q)
        nr=ar.add(ar.mul(e,co),ar.mul(f,si));v=ar.sub(ar.mul(f,co),ar.mul(e,si))
        c=ar.dot(k,nr);native=[c/(1-c),I(-1)]
        # The meridian curvature vector and the radial generator transform as
        # physical vectors in the reflection; the choice of signs of the two
        # orthonormal tangent basis vectors is immaterial to semidefiniteness.
        def transform(p):return mark.transform(p,octant%2,octant//2,False)
        X=ar.add(transform(x),transform(nr));N=transform(nr);T=[transform(t),transform(v)]
        cf=self.c;C=[[cf[3*j+i]/4 for j in range(3)] for i in range(3)]
        terms=[]
        for i,(p,z) in enumerate(zip(self.centers,[cf[9+3*j:12+3*j] for j in range(10)])):
            d=ar.sub(X,p);g=ar.gauss(ar.ss(d)/(2*w2));b=ar.mul(d,-g/w2)
            C=[[C[j][k]+z[j]*b[k] for k in range(3)] for j in range(3)]
            terms.append((z,g,[ar.dot(d,v) for v in T]))
        cof=ar.cof(C);tr=sum(C[j][j] for j in range(3));J=matrix_seed()
        dcof=[[tr*J[i][j]-C[j][i]+cof[i][j] for j in range(3)] for i in range(3)]
        dn=ar.mv(dcof,N);W=ar.add(N,dn)
        sigma=(1+2*ar.dot(N,dn)+ar.ss(dn)).sqrt()
        det=1+tr+sum(cof[j][j] for j in range(3))+ar.dot(C[0],cof[0])
        # sigma-det = -W^T (M M^T-I) W/(sigma+det); M^TW=det(M)N
        dtw=ar.mv(ar.mt(C),W);sd=-(2*ar.dot(W,dtw)+ar.ss(dtw))/(sigma+det)
        dv=[ar.mv(C,t) for t in T];sc=self.scale
        rr=[]
        for i,j in ((0,0),(0,1),(1,1)):
            dG=ar.dot(T[i],dv[j])+ar.dot(T[j],dv[i])+ar.dot(dv[i],dv[j])
            hsum=sum(ar.dot(W,z)*g*(dv0[i]*dv0[j]/w4-I(int(i==j))/w2) for z,g,dv0 in terms)
            rr.append([dG,hsum])
        good=np.ones(len(ids),bool);lowest=[]
        for sign in (-1,1):
            diag=[]
            for row,ind in ((0,0),(2,1)):
                dg,h=rr[row];base=native[ind]
                diag.append((sc+sign*R*base)*sigma-sign*R*base*sd+sc*sigma*dg+sign*R*h)
            dg,h=rr[1];mix=sc*sigma*dg+sign*R*h
            minor=diag[0]*diag[1]-mix.sq()
            okay=(diag[0].l>0)&(diag[1].l>0)&(minor.l>0)
            good&=okay
            lowest.append(float(np.min(minor.l)))
        return good,lowest
def solve(lo,hi,den,n,v,blend,sc,model):
    src=Enclosure(lo,hi,den,n,v,blend,sc,model);nx=8;nu=16
    remain={j:np.indices((nx,nu)).reshape(2,-1).T for j in range(8)}
    logs=[];leaves=[]
    for level in range(8):
        intervals=[2*mark.pi*mark.bx(j,j+1,nu) for j in range(nu)]
        cot=np.array([proof.endpoints(a.cos(),Q) for a in intervals],dtype=np.int64)
        sit=np.array([proof.endpoints(a.sin(),Q) for a in intervals],dtype=np.int64)
        new={};passed=0;cnt=sum(map(len,remain.values()))
        for oc,rows in remain.items():
            rejected=[]
            for sub in np.array_split(rows,max(1,(len(rows)+8191)//8192)):
                try:ok,_=src.test(oc,sub,nx,nu,cot,sit)
                except ArithmeticError:ok=np.zeros(len(sub),bool)
                passed+=sum(ok);rejected.extend(sub[~ok])
            if rejected:
                zz=np.asarray(rejected)
                new[oc]=np.concatenate([zz*2+[i,j] for i in range(2) for j in range(2)])
        logs.append([nx,nu,cnt,int(passed),cnt-int(passed)])
        leaves.append([int(passed),nx,nu])
        print('FOCAL',lo,hi,den,n,logs[-1],flush=True)
        if not new:break
        if sum(map(len,new.values()))>560000 or level==7:break
        nx*=2;nu*=2;remain=new
    from fractions import Fraction
    part=sum(Fraction(k,8*a*b) for k,a,b in leaves)
    return dict(interval=[lo,hi,den],n=n,layouts=logs,proved_material_fraction=str(part),closed=part==1,
                last_examples={str(oc):r[:2].tolist() for oc,r in new.items()})
def main():
    src=np.load(next(pathlib.Path('.').rglob('geometry-only-repaired-whole-torus.npz')))
    v=src['parent'];blend=mark.r(src['blend']);sc=[mark.r(x) for x in src['scale']]
    P=pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    arg=int(os.environ.get('TIME_FACE','1'));out=solve(arg,arg,1,8192,v,blend,sc,model)
    with open('direct-full-repaired-torus-focal-face-%d.json'%arg,'w') as f:json.dump(out,f)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
