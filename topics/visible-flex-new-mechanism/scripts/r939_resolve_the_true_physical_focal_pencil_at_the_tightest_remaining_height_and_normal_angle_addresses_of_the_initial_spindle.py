"""Resolve narrow physical subcells at the actual locations of the smallest retained focal margins."""
import json,sys,time
from fractions import Fraction as Q
from pathlib import Path
from bisect import bisect_right
import numpy as np
from flint import arb,ctx
import r939_enclose_the_lower_initial_spindle_after_preserving_the_signed_mirror_and_native_station_differences_and_the_true_bounded_field_cofactor as phys
p=phys.p;I=p.I;T=phys.transform
one=I(1)


def trig_cell(left,right):
    mid=(left+right)/2;rad=(right-left)/2
    rows={}
    for k in (0,1,2,4,6,8,10,12):
        z=2*arb.pi()*p.aq(k*mid);w=p.arf(2*arb.pi()*p.aq(k*rad))
        vals=[]
        for v in (z.cos(),z.sin()):
            b=p.arf(v);vals.append(I(np.array([max(-1.,float((b-w).l))]),np.array([min(1.,float((b+w).h))])))
        rows[k]=tuple(vals)
    return rows


class FocusFrozen(p.Frozen):
    def __init__(self,data):
        self.tab=p.Table.hermite(data);self.P=self.tab.knots[-1];self.factor=p.arf(p.aq(self.P)/(2*arb.pi()))
        self.axes=[p.bound(self.tab.value(z)) for z in (Q(0),self.P/4)]
        self.controls=[]
        for v,l,u in zip(self.tab.polys,self.tab.knots,self.tab.knots[1:]):
            dv=p.coeff.cert.derivative(v,u-l);dd=p.coeff.cert.elevate(p.coeff.cert.derivative(dv,u-l),5)
            self.controls.append((v,dv,dd))
    def read(self,x,y):
        if len(x.l)!=1:raise ValueError('This directed reader uses one address at a time')
        mid=Q(float(np.arctan2(y.mid()[0],x.mid()[0])/(2*np.pi)));w=Q(1,1<<40)
        for _ in range(40):
            a,b=mid-w,mid+w
            if 2*w>=Q(1,2):raise ArithmeticError('The incoming angular ray covers a half turn')
            A,B=2*arb.pi()*p.aq(a),2*arb.pi()*p.aq(b)
            cl,sl,cr,sr=[p.arf(v) for v in (A.cos(),A.sin(),B.cos(),B.sin())]
            if (cl*y-sl*x).l[0]>=0 and (sr*x-cr*y).l[0]>=0:break
            w*=2
        else:raise ArithmeticError('A narrow angle could not be bracketed')
        outs=[[],[],[]];t=self.tab
        for turn in range(a//1,b//1+1):
            le=max(Q(0),a-turn)*self.P;ri=min(Q(1),b-turn)*self.P
            if ri<le:continue
            i=max(0,min(len(self.controls)-1,bisect_right(t.knots,le)-1))
            while i<len(self.controls) and t.knots[i]<=ri:
                l,u=t.knots[i:i+2];v,dv,dd=self.controls[i]
                aa=(max(l,le)-l)/(u-l);bb=(min(u,ri)-l)/(u-l)
                if aa<=bb:
                    val=p.clip(v,aa,bb);slope=p.clip(dv,aa,bb);second=p.clip(dd,aa,bb)
                    rho=[p.bound(f)+self.factor.sq()*p.bound(k) for f,k in zip(val,second)]
                    outs[0].append(p.bound(min(val),max(val)));outs[1].append(self.factor*p.bound(min(slope),max(slope)))
                    outs[2].append(I(min(v.l for v in rho),max(v.h for v in rho)))
                i+=1
        if any(not v for v in outs):raise ValueError('Empty directed polynomial arc')
        return [I(np.array([min(a.l for a in v)]),np.array([max(a.h for a in v)])) for v in outs]


def main(cfg,src,out):
    beg=time.perf_counter();ctx.prec=120;op=cfg['support_belt']
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    mer=[p.Table.hermite(m) for m in doc['meridians']];curves=[FocusFrozen(doc[f'angular_{j}'][0]) for j in (0,1)]
    with np.load(src/op['metadata'].replace('.json','.npz')) as ar:terms=p.profiles(ar,meta);w=p.controls(ar,lo,hi)
    with np.load(src/'bounded-reference-endpoint-0.npz') as ar:
        knots=ar['knots'];n=int(ar['angular']);control=np.zeros((len(knots)-6,n,3));control[3:-3]=ar['coeff'].reshape(-1,n,3)
        tensor=phys.Tensor(knots,control,op['focused_tensor_subdivision']);budget=I(float(ar['initial_radius']));width=I(float(ar['initial_cut_width']));minR=float(ar['radial'][1])
    prev=json.loads((src/'prior-focal-focus-summary.json').read_text());rows=json.loads((src/'radially-refined-natural-remaining-boxes.json').read_text())
    samples=json.loads((src/'pointwise-refinement-addresses.json').read_text())
    addresses={(Q(q['z'][0]),Q(q['z'][1]),q['sector']) for q in samples if q['pencil']==1}
    fail=[q for q in rows if q['failed']]
    for idx in np.unique(np.linspace(0,len(fail)-1,op['stratified_bands']).astype(int)):
        q=fail[idx];v=q['failed'];l,u=map(Q,q['z'])
        for pos in (0,len(v)//2,len(v)-1):addresses.add((l,u,v[pos]))
    sectors=prev['sectors'];r=I(356055)/I(1000000)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as ar:theta=ar['theta']
    def bounds(v):return [float(v.l[0]),float(v.h[0])]
    entries=[]
    for idx,(a,b,ang) in enumerate(sorted(addresses)):
        for div in op['focused_divisors']:
            z0=(a+b)/2;l=z0-(b-a)/(2*div);u=z0+(b-a)/(2*div);z=p.bound(l,u)
            ph=Q(2*ang+1,2*sectors);dp=Q(1,2*sectors*div);tr=trig_cell(ph-dp,ph+dp)
            M=[v.span(l,u) for v in mer];W=[v.span(l,u) for v in w];H=p.full(M,curves,terms,tr,W,p.angular_corrections(tr))
            if H[5].l[0]<=0 or H[0].l[0]<=0:raise ArithmeticError('A previously positive native support cell lost its enclosure')
            h,pz,hzz,hp,mixed,rho=H;aa=(one+pz.sq()).sqrt();G=[I(np.ones(1)),I(np.zeros(1)),I(np.ones(1))]
            initial=T.start_state(z,H,*tr[1]);S=initial
            pre=(one-r/(aa*rho))*(one+r*hzz/(aa*aa.sq()))-r*mixed.sq()/(aa*aa.sq()*rho)
            rr=h.sq()+hp.sq();R2=rr+z.sq();dots=[hp,(h*pz+z)/aa,(h-z*pz)/aa]
            gauge=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-z.sq())-rr
            if gauge.l[0]<=0:
                S=T.horizontal(S,I(op['budget']),I(op['width']));X,P,N,_=S
                R2=sum((X[:,k].sq() for k in range(3)),I(0));dots=[T.dot(v,X) for v in [*P,N]]
                G=[T.dot(P[i],P[j]) for i,j in ((0,0),(0,1),(1,1))]
            used=False
            if tensor.lo<u and l<tensor.hi:
                X=S[0]
                if not tensor.lo<=l<=u<=tensor.hi or (X[:,0].sq()+X[:,1].sq()).sqrt().l[0]<=minR:raise ArithmeticError('Unexpected bounded-field interface')
                coeff=tensor.read(X,l,u);S,G,R2,dots=phys.bounded_displacement(S,coeff,budget,width,G,R2,dots);used=True
            pre_rad=phys.final_margins(S,G,r,theta)[1];Rbefore=R2.sqrt()
            S,G=phys.radial_frame(S,I(op['radial_identity']),I(op['radial_width']),I(op['outer_slope']),gram=G,square=R2,dots=dots)
            margins=phys.final_margins(S,G,r,theta)
            entries.append(dict(parent=[str(a),str(b),ang],subcell=[str(l),str(u),str(ph-dp),str(ph+dp)],factor=div,
                  raw_positive_determinant=bounds(pre),horizontal_gate=bounds(gauge),active_cartesian=used,
                  before_final_radial=bounds(pre_rad),radius=bounds(Rbefore),forms=[bounds(v) for v in margins],support=[bounds(v) for v in H]))
        if idx%16==0:(out/'actual-focal-subcells.json').write_text(json.dumps(entries,allow_nan=False))
    (out/'actual-focal-subcells.json').write_text(json.dumps(entries,allow_nan=False))
    stats={}
    for div in op['focused_divisors']:
        sel=[v for v in entries if v['factor']==div]
        stats[div]=dict(count=len(sel),positive=sum(v['forms'][1][0]>0 for v in sel),strictly_wrong=sum(v['forms'][1][1]<0 for v in sel),
                         min_lower=min(v['forms'][1][0] for v in sel),min_upper=min(v['forms'][1][1] for v in sel),
                         max_width=max(v['forms'][1][1]-v['forms'][1][0] for v in sel))
    report=dict(seconds=time.perf_counter()-beg,addresses=len(addresses),layers=stats)
    (out/'summary.json').write_text(json.dumps(report));print('REGISTERED_INITIAL_TRUE_FOCAL_SUBCELLS',json.dumps(report),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
