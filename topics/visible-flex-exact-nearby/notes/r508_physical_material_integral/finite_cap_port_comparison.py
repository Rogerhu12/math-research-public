"""Change the actual wave-height basis and compare turn momenta in full material L2."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix
from verified_material_wave_panels import basis,ScalarAngular
from r508_material_field import scalar_fields
from verified_finite_cap_trial import metric

def polar(field_file,cap,side):
    z=np.load(field_file)
    trial=np.load(cap/'cols.npz')
    orders=list(map(int,z['orders']))
    if orders!=list(map(int,trial['orders'])):raise ValueError('different incoming orders')
    clock=[json.loads(line) for line in (cap/'clock.ndjson').read_text().splitlines()]
    t0=[4.671418214845624,6.230920331077978][side]
    low=float(np.nextafter(t0-3e-15,-np.inf));high=float(np.nextafter(t0+3e-15,np.inf))
    cells=[v for v in clock if v['l']<=low and v['r']>=high]
    if len(cells)!=1:raise ValueError('split the root metric measurement')
    u,k,w=metric(cells[0],low,high);w=w.rng();J=w*w
    N=2048;cs=root_table(N);Z=Scalar(cap/'meta.json',cap/'jets.bin')
    A=ScalarAngular(Z,N,cs)
    i=np.searchsorted(Z.times,low,'right')-1
    if Z.times[i+1]<high:raise ValueError('split the root scalar measurement')
    (v,a,_,_),(p,_,_,_)=scalar_fields(A,i,low,high,'before' if side==0 else 'after')
    v,a,p=v.rng(),a.rng(),p.rng();W=2*v-(p*p+a*a)/J
    if np.any(W.c-W.r<=.63156):raise ArithmeticError('unresolved endpoint')
    wt=(J*W*W.sqrt()).recip();orient=2*side-1
    trace=Ball.endpoints(low,high);dt=Ball(z['times'][1])-Ball(z['times'][0])
    x=(trace-Ball(z['times'][0]))/dt
    B=basis(268,N,cs,1)[0]
    def eval_co(c):
        return dot_matrix(Ball(c.c[None,:],np.broadcast_to(c.r,c.c.shape)[None,:]),B).at(0)
    def mean(num,weight):
        # Numerator has degree at most 536. Use the root strip, |Im y|<=.044.
        # Both full material weights have modulus <100 there; N=2048.
        n2=(num*num).sum()/N
        alias=1e-21*np.sqrt(n2.mag())
        value=(num*weight).sum()/N
        return Ball(value.c,value.r+alias+1e-20)
    heights=[];pp=[];lp=[];rows=[]
    heads=[{10:'45647ef2211379ad80524c3b679e333de30a8dfa533cc7ff7c4b4fc52298088b',
            13:'4d12ea498bbbcbde9a09d3e1ec44497af6a8e3799caddc1d0679f162293ea7e7'},
           {10:'113379166ff22f5d278c4779dcfd71506d8e7b8b62bb31127136e584e63fae2b',
            13:'494ddaa199c632d85ce3707711364179dde54d29170d0e042904fdf0da92d443'}]
    for j,digest in heads[side].items():
        raw=z['raw'][orders.index(j)]
        pair=b''.join(np.asarray(z['times'][k],dtype='<f8').tobytes()+raw[2*k:2*k+2].astype('<f8').tobytes() for k in range(2))
        if hashlib.sha256(pair).hexdigest()!=digest:
            raise ValueError(f'R543 two-row identity differs for order {j}, cap {side}; supply its original dyadic coefficients')
    for n,j in enumerate(orders):
        h0,d0,h1,d1=[Ball(v) for v in z['raw'][n]]
        d=h1-h0;s=dt*d0;q=dt*d1
        tr=h0+x*(s+x*(3*d-2*s-q+x*(-2*d+s+q)))
        h,p=tr.at(0),tr.at(1)
        lower=np.pad(trial['boundary'][:,n],(0,204))
        delta=h-Ball(lower)
        def norm(c):return (c*c).sum()/2+c.at(0)*c.at(0)/2
        g2=2.51*norm(delta);dg2=22.59*norm(delta*np.arange(269))
        energy=min(((Ball(30.1)/L+10.1*L+1.72)*g2+7.19*L*dg2).mag() for L in (.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125))
        lo=Ball(lower)
        P=eval_co(p);H=eval_co(h);L=eval_co(Ball(np.pad(trial['flux'][0,0,:,n],(0,124))))
        mom=P-orient*L
        moments=mean(mom*mom,A.weight*wt*wt)
        rows.append(dict(order=j,lowHeightL2=float(np.nextafter(np.sqrt((2.51*norm(lo)).mag()),np.inf)),
                         wholeHeightChange=float(np.nextafter(np.sqrt(energy),np.inf)),
                         L2HeightChange=float(np.nextafter(np.sqrt(g2.mag()),np.inf)),
                         centerMomentumL2=float(np.nextafter(np.sqrt(moments.mag()),np.inf))))
        heights.append(H);pp.append(P);lp.append(L)
    pair=[orders.index(10),orders.index(13)]
    def box(x):return [float(np.nextafter(x.c-x.r,-np.inf)),float(np.nextafter(x.c+x.r,np.inf))]
    def matrix(P,orientation):
        return [[box(mean(heights[i]*P[j],A.weight*wt*orientation)) for j in pair] for i in pair]
    return dict(side=side,integratedInputs=rows,oldOutwardMatrix=matrix(pp,-orient),
                trialOutwardMatrix=matrix(lp,-1),
                sourceSHA256=hashlib.sha256((cap/'cols.npz').read_bytes()).hexdigest())
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('fields',type=Path);p.add_argument('cap',type=Path)
    p.add_argument('out',type=Path);p.add_argument('--side',required=True,type=int)
    a=p.parse_args();v=polar(a.fields,a.cap,a.side);a.out.write_text(json.dumps(v,indent=2)+'\n')
    print(json.dumps(v),flush=True)
