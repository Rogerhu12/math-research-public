"""A directed support relaxation in the turning-angle coordinate for every monotone meridian pair at this mouth."""
from fractions import Fraction as Q
from math import factorial, sqrt
from pathlib import Path
import hashlib
import json
import sys
import time
import traceback
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack


def frozen(x):
    return Q.from_float(float(x))


SCALE=2**38
MULT=2**40


def floor(q):
    return (q.numerator*SCALE)//q.denominator


def ceil(q):
    return -floor(-q)


def trigonometry(x):
    """Boxes on [-2,2] at the common integer scale, for exact-rational x."""
    if not abs(x)<2:raise ValueError('Endpoint outside the stated sector')
    estimates=[]
    for start in (0,1):
        z=sum(((-1)**i*x**(2*i+start)/factorial(2*i+start) for i in range(14)),Q(0))
        rem=abs(x)**(28+start)/factorial(28+start)
        estimates.append((floor(z-rem),ceil(z+rem)))
    return estimates


def select_low(a,g):
    return a*(g[0] if a>=0 else g[1])


def directions(n):
    # Pythagorean rational unit vectors. The continuum constraints imply each selected support.
    out=set()
    for i in range(n+1):
        t=Q(i,n);a=(1-t*t)/(1+t*t);b=2*t/(1+t*t)
        for sa in (-1,1):
            for sb in (-1,1):
                out.add((sa*a,sb*b));out.add((sa*b,sb*a))
    return sorted(out)


class Outer:
    def __init__(self,c,box,stations,azimuth):
        self.n=stations;self.columns=2+2*stations
        self.A=[];self.b=[];self.labels=[]
        self.targets=c
        self.poserr=Q(box['position']);self.phierr=Q(box['angle'])
        self.ratio=Q(box['length_ratio'])
        self.angles=[frozen(v) for v in c['angles']]
        self.world=[tuple(map(frozen,v)) for v in c['world']]
        self.var_upper=np.array([10,5]+[20]*(2*stations),dtype=np.int64)
        # Only the long axis must exceed one. Its radius and the radius-5 ball give 1/r < 5.
        if self.world[0][0]-self.poserr<=1:raise ValueError('Missing fixed antipodal size bound')
        for a in self.angles:
            if a-self.phierr<=0 or a+self.phierr>=2:
                raise ValueError('An angle is outside (0,2)')
        self.mids=[];self.ends=[]
        for i,a in enumerate(self.angles):
            m=[trigonometry(Q(2*j+1,2*stations)*a) for j in range(stations)]
            ends=[trigonometry(Q(j,stations)*a) for j in range(stations+1)]
            self.mids.append(m);self.ends.append(ends)
        dirs=directions(azimuth)
        # Every cone admits one common rotational length to the allowed tensor accuracy.
        for i,a in enumerate(self.angles):
            j=1-i;b=self.angles[j]
            vals=np.zeros(self.columns,dtype=np.int64)
            vals[2+i*stations:2+(i+1)*stations]=SCALE
            vals[2+j*stations:2+(j+1)*stations]=floor(-self.ratio)
            self.add(vals,ceil(self.ratio*(b+self.phierr)-(a-self.phierr)),['length',i])
        for i in range(2):
            # Mass has an independent bound because every tangent projects >1/2
            # on the bisector and an actual chord in the radius-five ball has length <=10.
            vals=np.zeros(self.columns,dtype=np.int64)
            vals[2+i*stations:2+(i+1)*stations]=SCALE
            self.add(vals,ceil(20-self.angles[i]+self.phierr),['mass',i])
            for wx,wz in dirs:
                self.ray(i,wx,wz,stations,True)
                self.ray(i,wx,wz,None,False)
        self.A=csr_matrix(np.stack(self.A));self.b=np.array(self.b,dtype=np.int64)

    def add(self,vals,b,label):
        self.A.append(vals);self.b.append(b);self.labels.append(label)

    def ray(self,i,wx,wz,endpoint,hard):
        a=self.angles[i];M=self.n
        # Each cell projects onto w=(wx,wz) with absolute angular derivative <=1.
        pad=a/(2*M)+self.phierr
        def lc(j):
            c,s=self.mids[i][j]
            f=(select_low(wx,c)+select_low(-wz,s))/SCALE
            dl=(select_low(-wx,s)+select_low(-wz,c))/SCALE
            du=-(select_low(wx,s)+select_low(wz,c))/SCALE
            slope=max(abs(dl),abs(du))
            return floor(max(f-pad,f-slope*pad-pad*pad/2))
        entry=np.array([lc(j) for j in range(M)],dtype=np.int64)
        begin=2+i*M
        for j in ([endpoint] if hard else range(0,M+1)):
            cs,sn=self.ends[i][j]
            const=(select_low(wx,sn)+select_low(wz,cs))/SCALE-6*wz-self.phierr
            coef=np.zeros(self.columns,dtype=np.int64)
            coef[0]=floor(wz);coef[begin:begin+j]=entry[:j]
            if hard:
                hr,z=self.world[i]
                coef[1]=floor(-wx*hr-wz*z-(abs(wx)+abs(wz))*self.poserr)
                rhs=-const
            else:rhs=5-const
            self.add(coef,ceil(rhs),['endpoint' if hard else 'ball',i,j,str(wx),str(wz)])

    def solve(self,height_cap,diameter_cap):
        add=[];b=[];labels=list(self.labels)
        if height_cap is not None:
            # h = 5+H/r, zeta = 1/r. h-5 <= height_cap*zeta.
            row=np.zeros(self.columns,dtype=np.int64);row[0]=SCALE;row[1]=floor(-Q(height_cap))
            add.append(row);b.append(5*SCALE);labels.append(['height_upper',height_cap])
        if diameter_cap is not None:
            # For r=D/10 this is zeta >= 10/diameter_cap.
            row=np.zeros(self.columns,dtype=np.int64);row[1]=-SCALE
            add.append(row);b.append(ceil(-Q(10)/Q(diameter_cap)));labels.append(['diameter_upper',diameter_cap])
        a=vstack([self.A,csr_matrix(np.array(add))],format='csr') if add else self.A
        rhs=np.r_[self.b,np.asarray(b,dtype=np.int64)]
        A=a.astype(float)/SCALE;B=rhs.astype(float)/SCALE
        limits=[(0,int(t)) for t in self.var_upper]
        c=np.zeros(self.columns);c[1]=-1.
        out=linprog(c,A_ub=A,b_ub=B,bounds=limits,method='highs')
        feasible=bool(out.success)
        if not feasible:
            # Minimize common relaxation. This always has a finite feasible solution.
            Aa=hstack((A,csr_matrix(-np.ones((len(rhs),1)))),format='csr')
            out=linprog(np.r_[np.zeros(self.columns),1.],A_ub=Aa,b_ub=B,bounds=limits+[(0,None)],method='highs')
            if not out.success:raise RuntimeError(out.message)
        base=np.asarray(-out.ineqlin.marginals)
        lam=[max(0,int(float(v)*MULT)) for v in base]
        coef=[0]*self.columns;yB=0;weight=0;support=[]
        for j,m in enumerate(lam):
            if not m:continue
            st,en=a.indptr[j:j+2];yB+=m*int(rhs[j]);weight+=m
            for k,v in zip(a.indices[st:en],a.data[st:en]):coef[k]+=m*int(v)
            support.append(dict(row=labels[j],numerator=m))
        if weight<=0:raise ValueError('Missing active dual measure')
        denominator=MULT*SCALE
        # yAx<=yb. With y nonnegative and the independent variable boxes, this
        # either bounds zeta from above or gives a rational positive contradiction.
        if feasible:
            rem=[(denominator if k==1 else 0)-v for k,v in enumerate(coef)]
            bound=Q(yB+sum(max(0,q)*int(u) for q,u in zip(rem,self.var_upper)),denominator)
            if bound<=0:raise ValueError('A positive inverse radius requires a positive upper bound')
            return dict(primal=out.x.tolist(),feasible_outer=True,strict_exclusion=False,inverse_radius_upper=str(bound),inverse_radius_display=float(bound),
                whole_diameter_lower=str(10/bound),whole_diameter_display=float(10/bound),relaxed_normalized_height=float(out.x[0]-5),
                relaxed_world_height=float((out.x[0]-5)/out.x[1]) if out.x[1]>0 else None,
                unknowns=self.columns,rows=len(rhs),dual_terms=support,dual_denominator=MULT)
        gap=Q(sum(min(0,q)*int(u) for q,u in zip(coef,self.var_upper))-yB,denominator)
        return dict(primal=out.x.tolist(),feasible_outer=False,strict_exclusion=bool(gap>0),gap=str(gap),gap_display=float(gap),
            unnormalized_dual_mass=str(Q(weight,MULT)),working_relaxation=float(out.fun),unknowns=self.columns,rows=len(rhs),
            dual_terms=support,dual_denominator=MULT)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',cases=[],meridian_fits=0,clock_fits=0,repeated_spatial_trials=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        pin=cfg['input_objects']['mouth'];p=tmp/pin['name']
        with p.open('rb') as f:assert p.stat().st_size==pin['bytes'] and hashlib.file_digest(f,'sha256').hexdigest()==pin['sha256']
        with np.load(p) as f:
            H=frozen(f['H'])
            # Exact binary world center is recorded separately below. Enlarge each
            # input position by one absolute 2^-49 to cover the displayed float conversion.
            world=[[float(frozen(d[0])),float(H-frozen(d[1]))] for d in f['D']]
            c=dict(angles=f['angles'].tolist(),world=world)
        doc['input']=c;op=cfg['operator'];box=dict(op['hard_boxes'])
        box['position']=str(Q(box['position'])+Q(1,2**49))
        for panels,nray in op['meshes']:
            base=Outer(c,box,panels,nray)
            for case in op['cases']:
                result=base.solve(*case);src=result.pop('dual_terms')
                def part(x):return str(x).replace('/','over')
                name='exact-meridian-measure-dual-%d-%s-%s.json'%(panels,part(case[0]),part(case[1]))
                primal=result.pop('primal')
                data=(json.dumps(dict(denominator=MULT,rows=src,relaxed_primal=primal))+'\n').encode();(out/name).write_bytes(data)
                result.update(panels=panels,direction_parameter=nray,height_cap=case[0],diameter_cap=case[1],dual_count=len(src),
                              dual_file=dict(name=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
                doc['cases'].append(result);print('MONOTONE_MERIDIAN_OUTER_CERTIFICATE',json.dumps(result,allow_nan=False),flush=True);save()
            if doc['cases'][-len(op['cases'])]['strict_exclusion']:break
        doc['status']='complete';save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('MONOTONE_MERIDIAN_OUTER_FINAL',json.dumps(dict(status=doc['status'],inner_ns=doc['inner_ns'])),flush=True)
if __name__=='__main__':main()
