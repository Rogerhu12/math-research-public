"""Quantitative finite support corrections on opposite interior sheets of the actual terminal sphere."""
from pathlib import Path
from math import comb
import json,sys
import numpy as np
from flint import arb,ctx
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation
import r940_certify_actual_opposite_interior_gauss_inverses_and_a_nonzero_area_correction_on_the_terminal_sphere as prev
paired,dy,unit,vec,frame,dot,norm=prev.paired,prev.dy,prev.unit,prev.vec,prev.frame,prev.dot,prev.norm
exact,core,joint,free,clock=prev.exact,prev.core,prev.joint,prev.free,prev.clock

class Polynomial:
    """A polynomial in the two stereographic variables with real ball coefficients."""
    def __init__(self, terms):
        self.c=terms if isinstance(terms,dict) else {(0,0):arb(terms)}
    def __add__(self, other):
        if not isinstance(other,Polynomial):other=Polynomial(other)
        data=self.c.copy()
        for i,v in other.c.items():data[i]=data.get(i,0)+v
        return Polynomial(data)
    def __sub__(self,other):return self+other*(-1)
    def __mul__(self,other):
        if not isinstance(other,Polynomial):return Polynomial({i:v*other for i,v in self.c.items()})
        data={}
        for (i,j),v in self.c.items():
            for (k,h),z in other.c.items():
                ij=(i+k,j+h);data[ij]=data.get(ij,0)+v*z
        return Polynomial(data)
    def diff(self,k):
        out={}
        for (i,j),v in self.c.items():
            if k==0 and i:out[i-1,j]=v*i
            if k==1 and j:out[i,j-1]=v*j
        return Polynomial(out)
    def fast(self):
        if not self.c:return lambda b:arb(0)
        n=max(k[0] for k in self.c)
        rows=[]
        for i in range(n+1):
            row=[(j,v) for (k,j),v in self.c.items() if k==i]
            if row:
                end=max(j for j,v in row)
                rows.append([self.c.get((i,j),0) for j in range(end,-1,-1)])
            else:rows.append([])
        def evaluate(b):
            value=arb(0)
            for row in reversed(rows):
                h=arb(0)
                for c in row:h=h*b[1]+c
                value=value*b[0]+h
            return value
        return evaluate

def poly_sum(terms):
    out=Polynomial(0)
    for p in terms:out=out+p
    return out

class Stereo:
    def __init__(self,seed,axes,coef):
        self.base=unit(vec(seed));self.frame=frame(self.base)
        x=Polynomial({(1,0):arb(1)});y=Polynomial({(0,1):arb(1)});z=x*x+y*y;D=Polynomial(1)+z
        powers=[Polynomial(1)]
        for _ in range(6):powers.append(powers[-1]*D)
        num=[(Polynomial(1)-z)*self.base[k]+x*(2*self.frame[k,0])+y*(2*self.frame[k,1]) for k in range(3)]
        P=Polynomial(0)
        for i,axis in enumerate(axes):
            k=int(np.sqrt(i));s=poly_sum(num[j]*axis[j] for j in range(3))
            pol=[Polynomial(1),s]
            for m in range(1,k):
                pol.append((s*pol[-1]*(2*m+1)-powers[2]*pol[-2]*m)*(arb(1)/(m+1)))
            P=P+pol[k]*powers[6-k]*coef[i]
        self.eval_u=P.fast()
        B=[D*P.diff(j)-P*D.diff(j)*6 for j in (0,1)]
        self.eval_du=[f.fast() for f in B]
        self.eval_du2=[[((D*f.diff(k)-f*D.diff(k)*7)).fast() for k in (0,1)] for f in B]
        normal=[P*num[k]+poly_sum(B[j]*(D*num[k].diff(j)-num[k]*D.diff(j)) for j in (0,1))*arb('0.25') for k in range(3)]
        self.eval_n=[v.fast() for v in normal]
        self.eval_dn=[[v.diff(j).fast() for j in (0,1)] for v in normal]
    def field(self,b):
        return np.asarray([f(b) for f in self.eval_n],dtype=object)
    def jac(self,b):
        return np.asarray([[f(b) for f in row] for row in self.eval_dn],dtype=object)
    def chart(self,n):
        if n.ndim==1:n=n[None]
        center=np.asarray([float(v.mid()) for v in self.base]);T=np.asarray([[float(v.mid()) for v in row] for row in self.frame])
        return (n@T)/(1+n@center)[:,None]
    def geom(self,b,sc,off):
        x,y=b;D=1+x*x+y*y;lam=2/D
        u=self.eval_u(b)/D**6
        if not u>0:raise ArithmeticError('radial reciprocal')
        du=np.asarray([f(b)/D**7 for f in self.eval_du],dtype=object)
        hess=np.asarray([[f(b)/D**8 for f in row] for row in self.eval_du2],dtype=object)
        ell=-2*b/D
        I=np.asarray([[arb(1),arb(0)],[arb(0),arb(1)]],dtype=object)
        B=(hess-np.outer(ell,du)-np.outer(du,ell)+I*dot(ell,du))/(lam*lam)+I*u
        grad=du/lam
        det=B[0,0]*B[1,1]-B[0,1]*B[1,0]
        if det.contains(0):raise ArithmeticError('shape sign')
        s=u*u+dot(grad,grad);tau=u*(B.trace()-dot(grad,B@grad)/s)/s.sqrt()
        K=u**4*det/(s*s);disc=tau*tau-4*K
        if not disc>0:raise ArithmeticError('principal separation')
        vals=[(tau+disc.sqrt())/2,(tau-disc.sqrt())/2]
        if any(v.contains(0) for v in vals):raise ArithmeticError('principal zero')
        rad=[sc/v+off for v in vals]
        R=self.base*((1-x*x-y*y)/D)+(self.frame@b)*(2/D)
        N=unit(self.field(b));X=R*(sc/u)+N*off
        return X,dot(N,X),sum(rad),min(abs(q).lower() for q in rad),1 if rad[0]*rad[1]>0 else -1

def enclosure(st,n0,T,corner,interval):
    """Each v uses the bilinear interpolation of the very same knot values on adjacent edges."""
    B=np.asarray([dy(float(np.min(corner[:,j]))).union(dy(float(np.max(corner[:,j])))) for j in (0,1)],dtype=object)
    cen=np.asarray([q.mid() for q in B],dtype=object);v=np.asarray(interval,dtype=object)
    L=T.T-np.outer(v,n0);L0=T.T-np.outer([q.mid() for q in v],n0)
    J=L0@st.jac(cen)
    Y0=np.linalg.inv(np.array([[float(q.mid()) for q in row] for row in J]))
    Y=np.asarray([[dy(q) for q in row] for row in Y0],dtype=object)
    err=-(Y@L@st.field(B));size=max(abs(q).upper() for q in err)
    I=np.asarray([[arb(1),arb(0)],[arb(0),arb(1)]],dtype=object)
    for fac in (1.3,1.6,2.2,3.5):
        radius=size*dy(fac)+arb('1e-18');ball=arb(0,radius);V=B+np.array([ball,ball],dtype=object)
        A=I-Y@L@st.jac(V);k=max(sum(abs(q) for q in row).upper() for row in A)
        if k<1 and size+k*radius<radius:return V,float(k)
    raise ArithmeticError('bilinear inverse chart')

class Tetrahedra:
    def __init__(self,rays,xyz,ar,coef,sc,off):
        self.rays,self.eq=rays,ConvexHull(xyz)
        self.xyz=xyz;self.ar,self.coef,self.sc,self.off=ar,coef,sc,off
        self.cache={};self.vertices={}
    def vertex(self,k):
        if k not in self.vertices:self.vertices[k]=prev.position(unit(vec(self.rays[k])),self.ar,self.coef,self.sc,self.off)
        return self.vertices[k]
    def get(self,X):
        ctr=np.array([float(z.mid()) for z in X]);rays=self.rays
        for key in (-1,0,50,130,320,600,900):
            guess=self.xyz[key]*.45 if key>=0 else np.zeros(3)
            O=(self.vertex(key)*dy(.45) if key>=0 else vec([0,0,0]))
            eq=self.eq.equations
            D=eq[:,:3]@(ctr-guess);E=eq[:,3]+eq[:,:3]@guess
            good=np.flatnonzero(D>0);idx=good[np.argmin(-E[good]/D[good])]
            face=tuple(map(int,self.eq.simplices[idx]));id0=(key,face)
            if id0 not in self.cache:
                vv=[self.vertex(i)-O for i in face];M=np.stack(vv,axis=1)
                rows=[prev.cross(vv[(i+1)%3],vv[(i+2)%3]) for i in range(3)]
                den=dot(vv[0],rows[0])
                if den.contains(0):continue
                ich=np.asarray(rows,dtype=object)/den
                deriv=list(ich)+[-sum(ich)]
                self.cache[id0]=(ich,[norm(w).upper() for w in deriv])
            inv,slopes=self.cache[id0];bc=list(inv@(X-O));bc.append(1-sum(bc))
            if all(z>0 for z in bc):return min(z.lower()/q for z,q in zip(bc,slopes)).lower()
        raise ArithmeticError('tetrahedron clearance')
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda n:np.load(next(root.rglob(n)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    axes=seed['axes'];P=seed['physical'].copy();rawfield=seed['field'];mat=seed['material']
    L=int(np.sqrt(rawfield.shape[1]))-1
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(cfg['quad']);tab=model.tab(pts);raw=free.first.last.RawGeometry(axes,pts)
    ref=raw.B@old['coeff'][0];don=old['donor']
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,ws,0.,0.,True)
    off=float(bal['offset'])+float(saved['offset'])
    def section(c,numeric_offset=off):return free.prev.Section(model,c,numeric_offset,tab,ws,don,[M0,M0*M0-4*np.pi*A0])
    ctx.prec=192
    rec=get('actual-opposite-unexposed-gauss-sheets-and-the-linear-area-rows.npz')['domains']
    ref_table=exact.mass.build_samples(axes,np.vstack((old['coeff'][[0]],P[[1]])))
    (Aref,Mref),_,_=exact.initial.price.true_moments(ref_table[:,:,0]);(Am,Mm),_,_=exact.initial.price.true_moments(ref_table[:,:,1])
    scale=((Mref*Mref-4*arb.pi()*Aref)/(Mm*Mm-4*arb.pi()*Am)).sqrt()
    off=dy(float(bal['offset']))+dy(float(saved['offset']))+(Mref-scale*Mm)/(4*arb.pi())
    sc=section(P[1]);ar=np.asarray([vec(v) for v in axes]);coef=vec(P[1])
    hullray=joint.sphere(4)[0]@Rotation.from_rotvec([-.018,.035,-.043]).as_matrix()
    anchors=paired.jets(sc,axes,hullray)[0];tet=Tetrahedra(hullray,anchors,ar,coef,scale,off)
    records=[]
    for krec,record in enumerate(rec[rec[:,0]==1]):
        n0=unit(vec(record[2:5]));T=frame(n0)
        ctr=np.array([float(q.mid()) for q in n0]);ET=np.asarray([[float(q.mid()) for q in row] for row in T])
        seeds=[]
        for offidx in (5,8):
            real,_,_,_=paired.invert(sc,axes,ctr,record[offidx:offidx+3],ctr[None]);seeds.append(real[0])
        sheets=[Stereo(x,ar,coef) for x in seeds]
        for delta in cfg['normal_halfwidths']:
            for n in cfg['subdivisions']:
                dim=np.linspace(-delta,delta,n+1);edges=np.array([(i,j) for i in dim for j in dim])
                nn=core.normalize(ctr+edges@ET.T)
                try:
                    coords=[]
                    for sheet,seed0 in zip(sheets,seeds):
                        g,_,_,_=paired.invert(sc,axes,ctr,seed0,nn);coords.append(sheet.chart(g).reshape(n+1,n+1,2))
                    lower=None;upper=None;rr=ss=dd=arb(1000);kt=0
                    for i in range(n):
                        for j in range(n):
                            v=[dy(float(dim[k])).union(dy(float(dim[k+1]))) for k in (i,j)]
                            grid=[]
                            for sign,sheet,branch in zip((-1,1),sheets,coords):
                                corners=branch[i:i+2,j:j+2].reshape(4,2);box,con=enclosure(sheet,n0,T,corners,v)
                                if not dot(n0,sheet.field(box))>0:raise ArithmeticError('positive normal chart')
                                X,support,tr,radius,orientation=sheet.geom(box,scale,off)
                                if orientation!=sign:raise ArithmeticError('opposite orientations')
                                rr=min(rr,radius);ss=min(ss,support.lower());dd=min(dd,tet.get(X));kt=max(kt,con)
                                grid.append(tr)
                            w=grid[1]-grid[0]
                            lower=w.lower() if lower is None else min(lower,w.lower())
                            upper=w.upper() if upper is None else max(upper,w.upper())
                    r=dy(cfg['requested_radius']);span=lower.union(upper)
                    if span.contains(0) or not min(rr,ss)>r:raise ArithmeticError('signed area capacity')
                    d=dy(delta)
                    # f=(1-|v|^2/d^2)^6 flattened by zero. Euclidean Hessian eigenvalues are between -12/d^2 and 12/d^2.
                    B2=12*(1+d*d)**2/(d*d)+24*(1+d*d)+1
                    B1=1+12*(1+d*d)/d
                    amp=min((rr-r)/B2,ss-r,dd/B1).lower()/2
                    load=abs(span).lower()*arb.pi()*(d/2)**2*(arb(3)/4)**6/(1+d*d)**arb('1.5')
                    assert amp>0 and load>0
                    result=dict(pair=krec,halfwidth=delta,partition=n,contraction=kt,principal_radius_lower=str(rr),support_lower=str(ss),
                                hull_clearance_lower=str(dd),weight_bounds=[str(lower),str(upper)],amplitude=str(amp),
                                absolute_load_lower=str(load),two_sided_area_capacity=str(amp*load))
                    records.append(result);print('FINITE INTERIOR SUPPORT CAPACITY',json.dumps(result),flush=True)
                    break
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                    print('RETAIN STEREOGRAPHIC SQUARE',krec,delta,n,str(err),flush=True)
            (out/'finite-area-capacity-of-the-actual-positive-negative-patches.json').write_text(json.dumps(records))
if __name__=='__main__':main()
