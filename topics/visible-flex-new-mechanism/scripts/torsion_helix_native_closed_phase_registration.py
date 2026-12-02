"""Measure the actual marked slide on a passed Cartesian PL torus with one exact positive square chart."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
import math
from pathlib import Path
import time
import numpy as np
from scipy.optimize import minimize
from torsion_helix_certified_rephase_material import exact_registration

def digest(p):return sha256(Path(p).read_bytes()).hexdigest()
def dy(x):return Q.from_float(float(x))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def lifted(values):
    v=[[float(x).as_integer_ratio() for x in row] for row in values]
    h=max(d.bit_length()-1 for row in v for _,d in row)
    return [[a<<(h-(d.bit_length()-1)) for a,d in row] for row in v],1<<h

class Physical:
    def __init__(self,data,bins):
        uv,f,world=data['uv'],data['faces'],data['xyz']
        self.uv,self.N=lifted(uv);self.p,self.S=lifted(world)
        self.f=f;self.k=bins;self.buckets={};self.gram=[];self.by_y=[[] for _ in range(bins)]
        expected=0;orientation=None
        for i,face in enumerate(f):
            a,b,c=map(int,face);pa,pb,pc=[self.uv[j] for j in (a,b,c)]
            u=sub(pb,pa);v=sub(pc,pa);den=cross(u,v)
            if not den or (orientation is not None and (den>0)!=orientation):raise ValueError('Missing positive whole disk chart')
            orientation=den>0;expected+=den
            ex=sub(self.p[b],self.p[a]);ey=sub(self.p[c],self.p[a])
            dx=[m*v[1]-n*u[1] for m,n in zip(ex,ey)];dy0=[n*u[0]-m*v[0] for m,n in zip(ex,ey)]
            e,g,k=dot(dx,dx),dot(dy0,dy0),dot(dx,dy0);tr=e+g;det=e*g-k*k
            if det<=0:raise ValueError('Collapsed actual world triangle')
            self.gram.append((e,k,g,den*den))
            lowx=max(0,min(pa[0],pb[0],pc[0])*bins//self.N)
            highx=min(bins-1,max(pa[0],pb[0],pc[0])*bins//self.N)
            lowy=max(0,min(pa[1],pb[1],pc[1])*bins//self.N)
            highy=min(bins-1,max(pa[1],pb[1],pc[1])*bins//self.N)
            for y in range(lowy,highy+1):
                self.by_y[y].append(i)
                for x in range(lowx,highx+1):self.buckets.setdefault((x,y),[]).append(i)
        if abs(expected)!=2*self.N**2:raise ValueError('The signed full disk is not exactly unit area')
        self.edge_check(uv,f,world)
    @staticmethod
    def edge_check(uv,f,world):
        edges=np.sort(np.stack((f,np.roll(f,-1,axis=1)),axis=2).reshape(-1,2),axis=1)
        edge,count=np.unique(edges,axis=0,return_counts=True);edge=edge[count==1]
        for d in (0,1):
            b=[]
            for v in (0.,1.):
                z=edge[(uv[edge,d]==v).all(axis=1)]
                dct={}
                for a,c in z:
                    if uv[a,1-d]>uv[c,1-d]:a,c=c,a
                    idx=(float(uv[a,1-d]),float(uv[c,1-d]))
                    if idx in dct or not idx[0]<idx[1]:raise ValueError('Nonmonotone marked boundary')
                    dct[idx]=(tuple(world[a]),tuple(world[c]))
                if not dct:raise ValueError('A paired physical edge chain is missing')
                pts=sorted(dct)
                if pts[0][0]!=0. or pts[-1][1]!=1. or any(p[1]!=q[0] for p,q in zip(pts,pts[1:])):raise ValueError('Boundary chain does not cover the unit side')
                b.append(dct)
            if b[0]!=b[1]:raise ValueError('Opposite square boundaries have unmatched exact physical labels')
    def locate(self,x,y):
        x=x%1
        if not 0<=y<=1:raise ValueError('Actual query leaves the material square')
        j=min(self.k-1,int(x*self.k));k=min(self.k-1,int(y*self.k))
        cand=self.buckets.get((j,k),[]);du=x.denominator*y.denominator
        z=[x.numerator*y.denominator*self.N,y.numerator*x.denominator*self.N]
        for i in cand:
            ids=self.f[i];a,b,c=[self.uv[h] for h in ids]
            u=sub(b,a);v=sub(c,a);d=[z[0]-du*a[0],z[1]-du*a[1]];n=cross(u,v)*du
            w1=cross(d,v);w2=cross(u,d);w0=n-w1-w2
            if n<0:w0,w1,w2,n=-w0,-w1,-w2,-n
            if min(w0,w1,w2)>=0:
                w=(w0,w1,w2);P=[Q(sum(vv*self.p[h][g] for h,vv in zip(ids,w)),n*self.S) for g in range(3)]
                return i,P,min(w)>0
        raise ArithmeticError('An exact marked point lacks a containing triangle')
    def exact_diameter(self):
        pts=self.p
        class Node:
            def __init__(self,ids):
                self.lo=[min(pts[i][k] for i in ids) for k in range(3)]
                self.hi=[max(pts[i][k] for i in ids) for k in range(3)]
                sizes=[self.hi[k]-self.lo[k] for k in range(3)]
                self.width=max(sizes);self.child=[];self.ids=ids
                if len(ids)>24:
                    k=sizes.index(self.width);ids.sort(key=lambda i:pts[i][k]);n=len(ids)//2
                    self.child=[Node(ids[:n]),Node(ids[n:])];self.ids=[]
        def distance(i,j):return sum((a-b)**2 for a,b in zip(pts[i],pts[j]))
        i=0;best=0;pair=[0,0]
        for _ in range(4):
            j=max(range(len(pts)),key=lambda k:distance(i,k));v=distance(i,j)
            if v>best:best=v;pair=[i,j]
            i=j
        root=Node(list(range(len(pts))));todo=[(root,root)];visits=tests=0
        while todo:
            a,b=todo.pop();visits+=1
            up=sum(max(abs(a.lo[k]-b.hi[k]),abs(a.hi[k]-b.lo[k]))**2 for k in range(3))
            if up<=best:continue
            if a is b and a.child:
                u,v=a.child;todo.extend(((u,u),(v,v),(u,v)))
            elif a.child and (not b.child or a.width>=b.width):
                todo.extend((t,b) for t in a.child)
            elif b.child:
                todo.extend((a,t) for t in b.child)
            else:
                for i in a.ids:
                    for j in b.ids:
                        if a is b and j<=i:continue
                        tests+=1;v=distance(i,j)
                        if v>best:best=v;pair=[i,j]
        d=math.isqrt(best);up=Q(d+int(d*d!=best),self.S)
        return up,dict(vertices=pair,exact_squared=str(Q(best,self.S**2)),upper=str(up),node_pairs=visits,leaf_pairs=tests)
    def bound(self):
        # The worldwide factor (N/S)^2 cancels between all metrics.
        rows=[]
        for group in self.by_y:
            lo=hi=None
            for i in group:
                e,b,g,d=self.gram[i];tr=e+g
                l=(e*g-b*b,tr*d);h=(tr,d)
                if lo is None or l[0]*lo[1]<lo[0]*l[1]:lo=l
                if hi is None or h[0]*hi[1]>hi[0]*h[1]:hi=h
            if lo:rows.append(Q(hi[0]*lo[1],hi[1]*lo[0]))
        return max(rows)
    def ratio(self,i,j,v):
        def ev(face):
            a,b,c,d=self.gram[face];return a*v[0]**2+2*b*v[0]*v[1]+c*v[1]**2,d
        x,y=ev(i);z,w=ev(j);return Q(z*y,w*x)
    def maximizing_directions(self,i,j):
        def matrix(f):
            a,b,c,d=self.gram[f];return np.array([[float(Q(a,d)),float(Q(b,d))],[float(Q(b,d)),float(Q(c,d))]])
        gi=matrix(i);gj=matrix(j)
        out=[(1,0),(0,1),(1,1),(1,-1)]
        try:
            _,v=np.linalg.eig(np.linalg.solve(gi,gj))
            for col in v.T:
                if abs(np.imag(col)).max()>1.e-7:continue
                w=np.real(col);w/=max(abs(w))
                out.append(tuple(int(round(x*65536)) for x in w))
        except np.linalg.LinAlgError:pass
        return out

def procrustes(X,Y,w,sign):
    Z=X.copy();Z[:,0]*=sign
    a=Z-w@Z;b=Y-w@Y
    u,_,v=np.linalg.svd(a.T@(w[:,None]*b));u[:,-1]*=np.linalg.det(u@v)
    residual=b-a@(u@v);e=np.einsum('ij,ij->i',residual,residual)
    return float(w@e),e

def optimized(X,Y,sign,iterations):
    rng=np.random.default_rng(73521);sel=list(map(int,rng.choice(len(X),8,replace=False)))
    w=np.full(len(sel),1/len(sel));history=[]
    for t in range(iterations):
        A=X[sel];B=Y[sel]
        def objective(v):
            score,der=procrustes(A,B,v,sign);return -score,-der
        opt=minimize(objective,w,jac=True,method='SLSQP',bounds=[(0.,1.)]*len(sel),
            constraints={'type':'eq','fun':lambda z:z.sum()-1.,'jac':lambda z:np.ones(len(z))},
            options={'maxiter':90,'ftol':2.e-12})
        w=np.maximum(opt.x,0);w/=w.sum()
        mass=np.zeros(len(X));mass[sel]=w;f,err=procrustes(X,Y,mass,sign)
        best=int(np.argmax(err));history.append([len(sel),f,float(err[best])])
        if best in sel or err[best]<=f+1.e-8 or t+1==iterations:break
        retain=np.where(w>1.e-6)[0];sel=[sel[k] for k in retain]+[best]
        w=np.r_[w[retain],.02];w/=w.sum()
    ids=sorted(range(len(sel)),key=lambda i:w[i],reverse=True)[:12]
    return [sel[i] for i in ids],[max(1,int(round(w[i]*(1<<29)))) for i in ids],history

def whole(P,H,n,iterations):
    records=[];worst=Q(0);record=None
    for ix in range(n):
        for iy in range(n):
            x=Q(2*ix+1,2*n);y=Q(2*iy+1,2*n)
            i,a,fi=P.locate(x,y);j,b,fj=P.locate(x+H,y)
            records.append((x,y,a,b))
            if fi and fj:
                for v in P.maximizing_directions(i,j):
                    q=P.ratio(i,j,v);defect=abs(q-1)
                    if defect>worst:
                        worst=defect;record=dict(first_face=i,second_face=j,source=[str(x),str(y)],direction=v,ratio=str(q))
    A=np.array([[float(q) for q in r[2]] for r in records]);B=np.array([[float(q) for q in r[3]] for r in records])
    signs=[];den=1<<42
    def rounded(a):return [Q(round(t*den),den) for t in a]
    for sign in (-1,1):
        ids,w,hist=optimized(A,B,sign,iterations);X=[rounded(records[i][2]) for i in ids];Y=[rounded(records[i][3]) for i in ids]
        # Each 3D displacement rounding has Euclidean norm <=sqrt(3)/(2den)<1/den.
        low=exact_registration(X,Y,list(map(Q,w)),sign)-Q(2,den)
        signs.append(dict(sign=sign,lower=str(max(low,Q(0))),labels=[[str(records[i][0]),str(records[i][1])] for i in ids],
            weights=w,last_floating_search=hist[-1],weight_updates=len(hist)))
    alpha=min(Q(z['lower']) for z in signs)
    return dict(fraction=str(H),sample_pairs=len(records),two_O3_certificates=signs,whole_PL_material_lower=str(alpha),
        endpoint_positive_area_Gram_lower=str(worst),numeric_material_lower=float(alpha),numeric_Gram_lower=float(worst),Gram_witness=record)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('native-return','disk','material-return','cloud','output'):ap.add_argument('--'+k,required=True)
    ap.add_argument('--samples',type=int,default=27);ap.add_argument('--bins',type=int,default=54)
    ap.add_argument('--weight-updates',type=int,default=32);ap.add_argument('--other-phases',nargs='*',default=['1/8','1/4'])
    o=ap.parse_args();folder=Path(o.output);folder.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    result=dict(phases=[])
    try:
        raw=json.loads(Path(o.native_return).read_text())
        if raw.get('status')!='complete_positive_PL_chart' or raw['native_cartesian_torus']['physical_intersections']['disjoint_index_triangle_contact_candidates'] or digest(o.disk)!=raw['whole_physical_material_chart']['archive_sha256']:
            raise ArithmeticError('A positive actual native skin chart of the addressed complete torus is required')
        if digest(o.material_return)!=raw['source_hashes']['material'] or digest(o.cloud)!=raw['source_hashes']['cloud']:raise ArithmeticError('Source material or genuine length mismatch')
        mr=json.loads(Path(o.material_return).read_text())
        with np.load(o.cloud,allow_pickle=False) as d:L=4*dy(d['quarter_length'])
        H=Q(mr['best']['negative']['phase'])/L
        with np.load(o.disk,allow_pickle=False) as d:P=Physical(d,o.bins)
        ceiling=P.bound()-1;Dcap,Dstat=P.exact_diameter()
        result.update(native_return_sha256=digest(o.native_return),disk_sha256=digest(o.disk),actual_closed_edge_pairing=True,exact_whole_PL_diameter=Dstat,
            allphase_a_e_tensor_upper=str(ceiling),numeric_allphase_upper=float(ceiling),longitudinal_period=str(L))
        def save():
            result['science_ns']=time.perf_counter_ns()-start
            (folder/'return.json').write_text(json.dumps(result,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n')
        save()
        print('NATIVE_PL_PHASE_BASELINE '+json.dumps(result,allow_nan=False),flush=True)
        for h in dict.fromkeys([H]+[Q(q) for q in o.other_phases]):
            row=whole(P,h,o.samples,o.weight_updates);ratio=Q(row['whole_PL_material_lower'])/Dcap
            row.update(whole_PL_material_ratio_lower=str(ratio),numeric_material_ratio_lower=float(ratio),actual_PL_witness_over_three_tenths=ratio>Q(3,10))
            result['phases'].append(row);save()
            print('NATIVE_PL_PHASE_CHECKPOINT '+json.dumps(row,allow_nan=False),flush=True)
        result['scope']='Exact dyadic PL material labels and a.e. endpoint metric lower witnesses of this actual native square action. The image is unchanged, the input is polyhedral, and only open faces have an affine metric. Separate true-ribbon, smoothness and shape requirements remain.'
        save();print('NATIVE_PL_PHASE_RETURN '+json.dumps(result,sort_keys=True,allow_nan=False),flush=True)
    finally:print('NATIVE_PL_PHASE_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)

if __name__=='__main__':main()
