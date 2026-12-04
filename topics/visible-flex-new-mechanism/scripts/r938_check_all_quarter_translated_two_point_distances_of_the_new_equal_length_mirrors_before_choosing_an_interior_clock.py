"""Read the registered displacement orbits of the newly fitted mirrors and enclose selected chords on their full defining splines."""
import hashlib,json,sys,time,traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,fmpq,ctx
import r938_fit_both_mirror_headings_and_the_full_polar_disk_scale_under_world_normal_ball_constraints as model

def A(f):
    f=F(f);return arb(fmpq(f.numerator,f.denominator))

def real(b):return [float(b.lower()),float(b.upper())]

class Data:
    def __init__(self,rec):
        self.data=rec
        b,q,h,H,L=rec['parameters'][:5];self.cap=np.array([b,q,h,H])
        self.flip=bool(rec['new_cap_swapped']);x=rec['x'];X=rec['X']
        self.n=len(x);self.m=29;self.beta=h*q*np.linspace(1,0,self.m+1)[1:]
        self.X=[];self.rho=[];self.tags=[]
        starts=np.r_[.30+L*x,.30+L+(b/h)*(h*q-self.beta)]
        for side in (1,-1):
            for j in range(4):
                axis=j%2;sgn=1 if j<2 else -1
                curve=X[axis];Y=np.zeros((self.n+self.m,3))
                Y[:self.n,axis]=sgn*curve[:,0];Y[:self.n,2]=side*curve[:,1]
                for k,beta in enumerate(self.beta):
                    one=model.right(np.array([b,beta/h,h,H]),self.flip)[axis]
                    Y[self.n+k,axis]=sgn*one[0];Y[self.n+k,2]=side*one[1]
                self.X.extend(Y);self.rho.extend(side*starts)
                self.tags.extend((side,j,k) for k in range(len(starts)))
        self.X=np.array(self.X);self.rho=np.array(self.rho);self.ns=self.n+self.m
    def shifted(self,i,d):
        part=i//self.ns;return (4*(part//4)+(part%4+d)%4)*self.ns+i%self.ns
    def search(self,r,k):
        pts=cKDTree(self.X);ij=pts.query_pairs(2*r+.001,output_type='ndarray')
        a,b=ij.T;c=np.linalg.norm(self.X[a]-self.X[b],axis=1)
        best=[]
        for mode in (0,1):
            u=self.shifted(a,mode);v=self.shifted(b,mode)
            long=np.maximum(np.linalg.norm(self.X[u]-self.X[v],axis=1)/k,abs(self.rho[u]-self.rho[v])*np.sqrt(1-1e-6))
            bound=2*r*np.sin(np.minimum(long/(2*r),np.pi/2));ex=bound-c
            # Omit coincident copies at the regular pole.
            ex=np.where(c>1e-5,ex,-1.)
            i=int(np.argmax(ex))
            best.append(dict(mode=mode,source=[self.tags[a[i]],self.tags[b[i]]],shift=[self.tags[u[i]],self.tags[v[i]]],
                    source_chord=float(c[i]),target_chord=float(np.linalg.norm(self.X[u[i]]-self.X[v[i]])),
                    radial_difference=float(abs(self.rho[u[i]]-self.rho[v[i]])),excess=float(ex[i])))
        return best

class Verifier:
    def __init__(self,data,resolution):
        self.d=data;T=data.data
        self.p=[A(float(v)) for v in T['parameters'][:5]]
        self.knots=[F(float(v)) for v in T['knots']]
        self.controls=[[A(float(v)) for v in row] for row in T['controls']]
        self.l=[[A(float(v)) for v in row] for row in T['hard_left']]
        self.resolution=resolution;self.cache={}
    def position(self,t):
        tag=tuple(t)
        if tag not in self.cache:self.cache[tag]=self.compute(*tag)
        return self.cache[tag]
    def heading(self,x,span,axis):
        a=span;d=self.controls[axis][a-3:a+1].copy();T=self.knots
        for k in range(1,4):
            for j in range(3,k-1,-1):
                n=a-3+j;f=(x-A(T[n]))/A(T[n+4-k]-T[n])
                d[j]=(1-f)*d[j-1]+f*d[j]
        return d[3]
    def compute(self,side,j,k):
        axis=j%2;sign=1 if j<2 else -1
        b,q,h,H,L=self.p
        if k<self.d.n:
            x=F(float(self.d.data['x'][k]));radius,z=self.l[axis][:2]
            # At an interval midpoint bound the true tangent average by the B-spline curvature hull.
            # Integrating the second-order midpoint error keeps this enclosure useful even at small chords.
            for a in range(3,len(self.knots)-4):
                lo=self.knots[a];hi=min(x,self.knots[a+1])
                if hi<=lo:continue
                dy=self.knots[a+1]-lo;pieces=max(1,int(np.ceil(float(hi-lo)*self.resolution)))
                width=(hi-lo)/pieces
                s1=[];s2=[];T=self.knots;c=self.controls[axis]
                for i in range(len(c)-1):s1.append(3*(c[i+1]-c[i])/A(T[i+4]-T[i+1]))
                for i in range(len(s1)-1):s2.append(2*(s1[i+1]-s1[i])/A(T[i+4]-T[i+2]))
                M=max(float(abs(v).upper()) for v in s1)**2+max(float(abs(v).upper()) for v in s2)
                # Integer majorant of |(sin θ)''| and |(cos θ)''| with spare room.
                M=int(np.ceil(M))+2
                assert all(A(M)>abs(i)**2+abs(j) for i in s1 for j in s2)
                err=A(F(M)*width**2/24)
                for p in range(pieces):
                    theta=self.heading(A(lo+width*(p+F(1,2))),a,axis)
                    radius+=L*A(width)*(theta.sin()+arb(0,err))
                    z+=L*A(width)*(theta.cos()+arb(0,err))
            s=A(F(3,10))+L*A(x)
        else:
            beta=h*q*A(F(self.d.m-(k-self.d.n+1),self.d.m))
            if bool(axis)^self.d.flip:
                radius=b*(beta/h).sin();z=H-b+b*(beta/h).cos()
            else:
                E=arb(0);n=480
                for i in range(n):
                    v=beta*(A(F(2*i+1,2*n))+arb(0,A(F(1,2*n))))
                    E+=(1-(h*v.sin())**2).sqrt()*beta/n
                radius=b*E/h;z=H-b+b*beta.cos()
            s=A(F(3,10))+L+b/h*(h*q-beta)
        pt=[arb(0),arb(0),side*z];pt[axis]=sign*radius
        return pt,side*s
    def verify(self,row):
        def dist(a,b):return sum((i-j)**2 for i,j in zip(a,b)).sqrt()
        V=[self.position(v) for v in row['source']+row['shift']]
        c=dist(V[0][0],V[1][0]);C=dist(V[2][0],V[3][0]);D=abs(V[2][1]-V[3][1])
        e=A(F(1,10**6));r=A(F(328,1000))
        a=max((C*((1-e)/(1+e)).sqrt()).lower(),(D*(1-e).sqrt()).lower())
        t=min(a/(2*r),arb.pi()/2)
        # Take the lower endpoint before sine and cap the argument below π/2.
        lo=min(t.lower(),(arb.pi()/2).lower());ex=2*r*lo.sin()-c
        return dict(source_chord=real(c),shifted_chord=real(C),radial=real(D),directed_excess=real(ex),
                    strictly_excluded=bool(ex>0),position_perturbation_each_less_than=float(ex.lower())/4 if ex>0 else 0.)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);dest=Path(sys.argv[3]);o=cfg['operator']
    ctx.prec=120;start=time.perf_counter_ns();doc=dict(status='entered',cases=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        tmp=dest/'pending.json';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(dest/'summary.json')
    try:
        save()
        for k in o['objects']:
            f=src/k['name'];assert hashlib.sha256(f.read_bytes()).hexdigest()==k['sha256']
            with np.load(f) as file:obj=Data({u:file[u] for u in file.files})
            v=Verifier(obj,o['arithmetic_subdivisions']);tests=obj.search(.328,np.sqrt((1+1e-6)/(1-1e-6)))
            for t in tests:t['outward']=v.verify(t)
            row=dict(object=k,checks=tests,material_labels=len(obj.X),unique_radii=obj.ns)
            doc['cases'].append(row);save();print('NEW_POLAR_RECIPROCAL_CHORDS',json.dumps(row),flush=True)
        doc['status']='complete';save()
    except BaseException as exc:doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
