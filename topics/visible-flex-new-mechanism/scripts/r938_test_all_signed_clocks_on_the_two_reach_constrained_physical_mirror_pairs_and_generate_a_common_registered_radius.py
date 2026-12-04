"""Test the entire signed-curvature cone and construct joint meridian radii on two archived physical meridian pairs."""
import hashlib,json,sys,time,traceback,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from flint import arb,fmpq,ctx
import r938_construct_and_test_one_signed_meridian_radius_for_both_new_larger_waist_mirrors_and_their_quarter_frames as core

def A(x):
    x=F(x);return arb(fmpq(x.numerator,x.denominator))

def profiles(data,n,r):
    b=BSpline(data['knots'],data['controls'].T,3);u=(np.arange(n)+.5)/n;L=float(data['parameters'][4])
    d=-b(u,1).T/L
    m=np.max(abs(b(np.unique(data['knots']),2)),axis=0)/(2*n*L)
    low=d-m[:,None];hi=d+m[:,None];cap=np.min(np.maximum(abs(low),abs(hi)),axis=0)/r
    opposite=((low[0]>0)&(hi[1]<0))|((low[1]>0)&(hi[0]<0))
    return cap,np.where(opposite,0.,cap)
def screen(data,clock,o):
    n=o['dual_cells'];r=o['universal_radius'];cm,cp=profiles(data,n,r)
    step=clock.L/n;angles=2*np.pi*np.arange(o['dual_angles'])/o['dual_angles'];aa=np.cos(angles);bb=np.sin(angles)
    h=bb.copy();g=-aa.copy()
    for am,ap in zip(cm[::-1],cp[::-1]):
        l=h-step*g;C=np.maximum(am*np.maximum(np.maximum(h,l),0.)/(1-am*step**2/2),ap*np.maximum(-np.minimum(h,l),0.))
        h=l+step**2*C/2;g=g-step*C
    gap=aa*clock.p1+bb*clock.v1-clock.v0*h+clock.p0*g
    j=int(gap.argmax());return dict(a=float(aa[j]),b=float(bb[j]),predicted_gap=float(gap[j]),directions=len(aa),cells=n)
def exact(data,witness,o):
    n=o['dual_cells'];r=F(328,1000);T=[F(float(v)) for v in data['knots']]
    c=[[F(float(v)) for v in row] for row in data['controls']];L=F(float(data['parameters'][4]));dt=L/n
    d=[[3*(v[i+1]-v[i])/(T[i+4]-T[i+1]) for i in range(len(v)-1)] for v in c]
    d2=[[2*(v[i+1]-v[i])/(T[i+4]-T[i+2]) for i in range(len(v)-1)] for v in d]
    M=[max(abs(q) for q in row)/(2*n*L) for row in d2];T=T[1:-1]
    def value(u,j):
        k=min(len(d[j])-1,sum(q<=u for q in T)-1)
        a=d[j][k-2:k+1].copy()
        for v in (1,2):
            for h in range(2,v-1,-1):
                i=k-2+h;t=(u-T[i])/(T[i+3-v]-T[i]);a[h]=(1-t)*a[h-1]+t*a[h]
        return -a[-1]/L
    a,b=F(float(witness['a'])),F(float(witness['b']));h=b;g=-a;scale=2**48;hi=lambda z:F(math.ceil(z*scale),scale)
    for i in reversed(range(n)):
        vals=[value(F(2*i+1,2*n),j) for j in (0,1)];am=hi(min(abs(vals[j])+M[j] for j in (0,1))/r)
        opp=abs(vals[0])>M[0] and abs(vals[1])>M[1] and vals[0]*vals[1]<0
        ap=0 if opp else am;l=h-dt*g
        assert 1-am*dt**2/2>0
        C=hi(max(am*max(h,l,0)/(1-am*dt**2/2),ap*max(-min(h,l),0)))
        h=l+dt**2*C/2;g-=dt*C
    B,Q,H,_=[A(float(v)) for v in data['parameters'][:4]]
    endpoint=B/H*(H*Q).sin();v1=-(H*Q).cos();p0,v0,_=map(lambda v:A(float(v)),o['left'])
    demand=A(a)*endpoint+A(b)*v1;allowed=v0*A(h)-p0*A(g);ex=demand-allowed
    return dict(gap=[float(ex.lower()),float(ex.upper())],excluded_every_signed_clock=bool(ex>0),test=[str(a),str(b)],
            initial_supersolution=[str(h),str(g)],source='dyadic heading splines and registered finite meridian endpoint constants')
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);o=cfg['operator']
    ctx.prec=120;start=time.perf_counter_ns();doc=dict(status='entered',rows=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;q=out/'pending.json';q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    try:
        save()
        for j,k in enumerate(o['objects']):
            f=src/k['name'];assert hashlib.sha256(f.read_bytes()).hexdigest()==k['sha256']
            with np.load(f) as input:data={v:input[v] for v in input.files}
            C=core.Target(data,o,o['work']);row=dict(input=k,case=j)
            dual=screen(data,C,o);dual['directed']=exact(data,dual,o);row['dual']=dual
            doc['rows'].append(row);save()
            if not dual['directed']['excluded_every_signed_clock']:
                row['fit'],w=C.fit(o)
                if w is not None:
                    H=core.Target(data,o,o['held']);row['independent']=H.report(w);P,v,K,ell=H.data(w)
                    file=out/f'joint-radius-and-quarter-frames-{j}.npz'
                    np.savez_compressed(file,heading_parameters=data['parameters'],heading_knots=data['knots'],heading_controls=data['controls'],
                        radius_knots=C.knots,weights=w,x=H.x,P=P,velocity=v,K=K,ell=ell,n=H.turn,gates=H.gates(P,v,K),
                        X=H.world,T=H.tan,N=H.norm)
                    row['object']=dict(name=file.name,bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
            save();print('NEW_TRUE_POLAR_COMMON_RADIUS',json.dumps({v:t for v,t in row.items() if v!='fit'}|{'fit_status':row.get('fit',{}).get('status')}),flush=True)
        doc['status']='complete';save()
    except BaseException as exc:doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
