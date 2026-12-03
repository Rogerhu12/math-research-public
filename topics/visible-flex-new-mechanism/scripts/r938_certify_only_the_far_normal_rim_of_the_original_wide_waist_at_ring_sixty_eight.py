"""Verify only the outer boundary of the material strip ending at source circle 68.

The previous directed proof supplies B,D throughout and C on both rims.
This program propagates the six body vectors only to one endpoint, taking no
interior normal tests. Angular bins refine only where this endpoint is unresolved.
"""
import argparse
import hashlib
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb, ctx
import r938_enclose_the_actual_wide_waist_normal_strip_in_six_material_body_fields as old

mod=old.mod
I=old.I
E2=old.E2
pi2=lambda: arb.pi()/2

class Waist:
    """One encloser of the physical angle and its two position primitives."""
    def __init__(self,n,panels):
        self.n=n; self.du=pi2()/n; self.density=mod.ExactDensity(panels,8,(4,))
        self.k=[self.density.kappa(self.du*i) for i in range(n+1)]
        self.angle=[arb(0)];self.cx=[arb(0)];self.cy=[arb(0)]
        for i in range(n):
            a=self.angle[-1];b=a+self.du*self.k[i].union(self.k[i+1]);z=a.union(b)
            self.angle.append(b);self.cx.append(self.cx[-1]+self.du*z.sin());self.cy.append(self.cy[-1]+self.du*z.cos())

    def at(self,j,n):
        i,rem=divmod(j*self.n,n)
        if not rem:return self.angle[i],self.cx[i],self.cy[i],self.k[i]
        x=pi2()*j/n;h=pi2()*rem/(n*self.n);k=self.density.kappa(x)
        a=self.angle[i]+h*self.k[i].union(k);z=self.angle[i].union(a)
        return a,self.cx[i]+h*z.sin(),self.cy[i]+h*z.cos(),k

    def initial(self,ids,n):
        D=self.density;v=[]
        def eta(a):
            if a>=1:return arb(0)
            if not a<1:return arb(0).union(arb(1))
            return (-1/(1-a*a)).exp()
        for j in ids:
            j=int(j);a,xa,ya,ka=self.at(j,n);b,xb,yb,kb=self.at(j+1,n)
            ang=a.union(b);sn=ang.sin();cs=ang.cos()
            gx=(self.cx[-1]-xa).union(self.cx[-1]-xb);gy=ya.union(yb);cur=ka.union(kb)
            z=abs(((pi2()*j/n-D.switch)/D.eps).union((pi2()*(j+1)/n-D.switch)/D.eps))
            dcur=-(D.K-D.b)*eta(arb(0).max(z.lower())).union(eta(z.upper()))/(2*D.mass*D.eps)
            v.append([[-sn*gx+cs*gy,arb(1)/100,-cs*gx-sn*gy],[0,1,0],[0,-cur,0],[0,-dcur,0],[1,0,0],[0,0,cur]])
        lo=np.array([[[float(arb(c).lower()) for c in row] for row in point] for point in v])
        hi=np.array([[[float(arb(c).upper()) for c in row] for row in point] for point in v])
        return I(old.DOWN(lo.transpose(1,0,2)),old.UP(hi.transpose(1,0,2)))

def shifted_cells(d,order,parts,index):
    cells=[c for c in mod.profile_boxes(d,parts,order) if c['j']<index]
    cache={};result=[]
    for c in cells:
        j=c['j']
        if j not in cache:cache[j]=mod.time_coefficients(d,j)
        a=cache[j];z=c['z0'];step=c['dz']
        rows=[[sum((math.comb(i,k)*z**(i-k)*step**k*a[i][l] for i in range(k,len(a))),arb(0))
               for l in range(len(d['mode']))] for k in range(len(a))]
        result.append((c,rows))
    if cells[-1]['t1']!=mod.base.asq(d['t'][index]):raise ValueError('Wrong exact endpoint')
    return result

def trig(n,ids,m):
    idx=(2*ids[:,None]+1)*m[None,:]; cache=[old.arbI((arb.pi()*j/(4*n)).cos()) for j in range(2*n+1)]
    lo=np.array([q.l for q in cache]);hi=np.array([q.h for q in cache]);out=[]
    for j in range(4):
        k=(idx+2*n*j)%(8*n);k=np.minimum(k,8*n-k)
        pos=k<=2*n;k=np.minimum(k,4*n-k)
        out.append(I(np.where(pos,lo[k],-hi[k]),np.where(pos,hi[k],-lo[k])))
    return out

def omega(cell,rows,n,ids,m,T,order):
    raw=old.angular_series(rows,m,n,T)
    h=old.arbI(cell['h']);qt=[[x*(i+1)/h for x in row] for i,row in enumerate(raw[1:])]
    def multiply(vals,poly,err):
        zero=I(np.zeros(len(ids)));a=[zero for _ in range(len(vals)+poly.degree())]
        for i,x in enumerate(vals):
            for j in range(poly.degree()+1):a[i+j]=a[i+j]+x*old.arbI(poly[j])
        rem=zero
        for x in a[order+1:]:rem=rem+x.absup()
        vb=zero
        for x in vals:vb=vb+x.absup()
        return (a+[zero]*(order+1))[:order+1],(rem+vb*old.arbI(err)).h
    terms=[];tails=[]
    for k in range(3):
        q,qe=multiply([r[k] for r in qt],cell['scalar'][2],cell['errors'][2])
        f,fe=multiply([r[k+1] for r in raw],cell['scalar'][0],cell['errors'][0])
        z=np.zeros(len(ids))
        terms.append([old.vector(a,-b,z) for a,b in zip(q,f,strict=True)])
        tails.append(old.vector(old.signed(qe),old.signed(fe),z))
    return terms,tails

def meet(a,b):
    lo=np.maximum(a.l,b.l);hi=np.minimum(a.h,b.h)
    if np.any(lo>hi):raise ArithmeticError('Independent endpoint identities have disjoint enclosures')
    return I(lo,hi)

def endpoint(start,E,r,parts):
    x,z,s,b,v,w=old.inflate(I(start),E[...,None])
    def plane(a,b):return -old.dot(z,old.cross(a,b))
    def hor(a,b):return old.dot(a,b)-old.dot(z,a)*old.dot(z,b)
    c=old.cross(s,E2);vxe=old.cross(v,E2);sq=old.length(vxe)
    den=I(np.maximum(sq.l,old.DOWN(.999999)),sq.h)
    if np.any(den.l>den.h):raise ArithmeticError('Independent area mismatch')
    N=-vxe/den[...,None];h=old.cross(w,E2)+old.cross(v,c)
    direct=-(h-old.scale(N,old.dot(N,h)))/den[...,None]
    F=old.dot(v,E2); mixed=old.dot(N,c); circ=old.dot(N,w)
    wein=-old.scale(E2,mixed)-old.scale(v-old.scale(E2,F),(circ-F*mixed)/den.sq())
    Nu=meet(direct,wein); radius2=hor(N,N)
    # In orthogonal vertical coordinates sum of squares=1.
    radius2=meet(radius2,I(1.)-old.dot(z,N).sq())
    floor=np.full(len(start[0]),np.inf)
    def area(P,U):
        a=plane(P,U)
        # N dot U = 0 on every offset circle. Cross terms may use unequal d.
        if np.all(radius2.l>0):
            a=meet(a,(hor(N,P)*plane(N,U)+plane(N,P)*old.dot(z,N)*old.dot(z,U))/radius2)
        return a
    prior=None
    for i in range(parts+1):
        d=old.arbI(mod.base.aq(r*(Q(2*i,parts)-1)))
        P=x+N*d;U=v+Nu*d
        floor=np.minimum(floor,area(P,U).l)
        if prior is not None:
            P0,U0=prior
            floor=np.minimum(floor,((area(P0,U)+area(P,U0))*.5).l)
        prior=P,U
    if not np.isfinite(floor).all():raise ArithmeticError('Nonfinite isolated boundary reading')
    return floor

def run(defn,out,doc,save,opt):
    ctx.prec=opt['precision'];m=np.asarray(defn['mode'],int)
    if len(defn['t'])!=75 or not np.array_equal(m,2*np.arange(len(m))):raise ValueError('Different ring system')
    ns=opt['quadrants'];r=Q(opt['radius']);order=opt['order']
    if ns[0]<16 or any(k!=2*n for n,k in zip(ns,ns[1:])) or r!=Q(3,10):raise ValueError('Unexpected partition')
    cells=shifted_cells(defn,order,opt['time_parts'],68)
    waist=Waist(opt['waist_nodes'],opt['density_panels'])
    ids=np.arange(ns[0],dtype=int);proved=[];doc['levels']=[]
    for lev,n in enumerate(ns):
        initial=waist.initial(ids,n);start=initial.mid();E=old.normup(initial-I(start))
        T=trig(n,ids,m)
        for cell,rows in cells:
            om,tail=omega(cell,rows,n,ids,m,T,order)
            _,_,start,E=old.construct(start,om,tail,old.arbI(cell['h']),E,order)
            if not np.isfinite(E).all():raise ArithmeticError('Nonfinite body propagation')
        floor=endpoint(start,E,r,opt['normal_parts'])
        accepted=ids[floor>0];unresolved=ids[floor<=0]
        file=out/f'rim68-level-{lev}.npz'
        np.savez_compressed(file,quadrant=n,ids=ids,start=start,error=E,floor=floor,endpoint=defn['t'][68])
        proved.extend((n,int(j),float(g)) for j,g in zip(ids,floor,strict=True) if g>0)
        doc['levels'].append(dict(quadrant=n,processed=len(ids),proved=len(accepted),unresolved=len(unresolved),
             min_A=float(floor.min()),worst_material_bin=int(ids[np.argmin(floor)]),max_errors=E.max(axis=1).tolist(),
             stored=old.meta(file)))
        doc['open_bins']=[[n,int(j)] for j in unresolved];save()
        if not len(unresolved):break
        ids=np.column_stack((2*unresolved,2*unresolved+1)).ravel()
    if sum((Q(1,n) for n,_,_ in proved),Q(0))+sum((Q(1,n) for n,_ in doc['open_bins']),Q(0))!=1:
        raise ArithmeticError('Incomplete angular partition')
    doc['all_boundary_A']=not bool(doc['open_bins'])
    doc['min_certified_A']=min((z[2] for z in proved),default=None)
    doc['whole_normal_strip_through_68']=doc['all_boundary_A']

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','moment','body','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();out=a.out;out.mkdir(parents=True,exist_ok=True);tic=time.monotonic_ns()
    cfg=json.loads(a.config.read_bytes());doc=dict(status='entered',source_index=68,old_PDE=0,old_four_gate_scans=0,earlier_time_gate_evaluations=0)
    def save():
        doc['contained_ns']=time.monotonic_ns()-tic
        p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        for par,root in [('moment_parent',a.moment),('body_parent',a.body)]:
            if old.meta(root/'summary.json')['sha256']!=cfg[par]['summary_sha256']:raise ValueError('Different previous official '+par)
        first=json.loads((a.body/'summary.json').read_bytes())['reading']['cut68']
        if first['index']!=68 or min(first['prefix_four_lower'][1:])<=0:raise ValueError('Missing previous positive interior and C tests')
        s=json.loads((a.moment/'summary.json').read_bytes());d=s['levels'][1]['candidates']['physical_shape_moment']['definition']
        if d['sha256']!=cfg['moment_parent']['definition_sha256'] or old.meta(a.moment/d['name'])!=d:raise ValueError('Different fixed F')
        with np.load(a.moment/d['name'],allow_pickle=False) as f:defn={k:f[k].copy() for k in f.files}
        if not np.array_equal(defn['waist_parameters'],[.31,.21,.15,.01]):raise ValueError('Different physical curve')
        run(defn,out,doc,save,cfg['settings']);doc['status']='completed isolated far rim';save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
