"""Move the actual gated exterior in space with a directed clearance and all-time tube budget."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import load_single,Directed,Boundary,ClosedCarrier,ar
from r940_evaluate_the_global_positive_material_clock_on_the_gated_rolling_sphere import frames,sp
from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import step

def exact(a):
    n,d=float(a).as_integer_ratio()
    return arb(n)/d

def hard_boxes(d):
    # Every rotating planar material point of the polygon, extended Bour donor and saddle
    # is of radius <4.34; their true Cartesian surgeries move it by less than .03.
    # The original spatial directrix has speed one, including its two straight continuations.
    boxes=[]
    for j in range(448):
        s=(arb(2*j+1)/2-224)*arb(5)/256
        x,_=d.at(s)
        half=ar('.010')
        eps=ar('.031')+half
        low=max(arb(0),abs(s)-half)
        y=(max(arb(0),ar('4.34')**2-low**2)).sqrt()+ar('.031')
        coords=[(x[0]-eps,x[0]+eps),(-y,y),(x[1]-eps,x[1]+eps)]
        boxes.append([[np.nextafter(float(a.lower()),-np.inf),np.nextafter(float(b.upper()),np.inf)] for a,b in coords])
    return np.array(boxes)

def sites_clear(c,boxes):
    excess=np.maximum(0.,np.maximum(boxes[:,:,0]-c,c-boxes[:,:,1]))
    return np.sqrt(np.min(np.sum(excess*excess,axis=1)))

def field(y,entry):
    c,h,A,k=entry;d=y-c;q=np.maximum(0.,1-np.sum(d*d,axis=1)/h**2)
    v=d@A.T+k;grad=(-8*q**3/h**2)[:,None]*d
    return q[:,None]**4*v,q[:,None,None]**4*A+v[:,:,None]*grad[:,None,:]

def gate_move(X,D,t):
    b=-2.45-X[:,0];f=(X[:,2]-.91)**2-X[:,1]**2
    delta=(1+t)*2.**-21
    g=delta*np.stack([-sp(b)*f,-2*step(b)*X[:,1],2*step(b)*(X[:,2]-.91)],axis=1)
    Y=X.copy();J=D.copy();Y[:,0]+=delta*step(b)*f;J[:,0]+=(g[:,None,:]@D)[:,0]
    return Y,J

def grade_gate(w,pg):
    # On each uncut normal generator at the minimum x support the old cylinder
    # is a convex graph x=x_*+xi(z), xi'=0 and xi''>=0.  Its full open y extent
    # acquires determinant -2delta(xi''+2delta), even if xi'' happened to vanish.
    from scipy.optimize import brentq
    rows=[]
    for t in (0.,.5,1.):
        c=ClosedCarrier(w,pg,t);s=np.asarray(c.nodes);Y,T,k=c.contour(s)
        candidates=np.where((T[:-1,0]*T[1:,0]<=0)&(T[:-1,1]<0)&(T[1:,1]<0))[0]
        vals=[]
        for i in candidates:
            a,b=s[i:i+2];z=brentq(lambda x: c.contour(np.array([x]))[1][0,0],a,b)
            C,tan,kk=c.contour(np.array([z]));xi=float(kk[0]/(1+c.r*kk[0]))
            if tan[0,1]>-.9999:continue
            x=float(C[0,0]-c.r);delta=(1+t)*2**-21
            vals.append((x,float(C[0,1]),xi,-2*delta*(xi+2*delta)))
        rows.append(dict(phase=t,minimum=min(vals) if vals else None))
    delta=arb(1)/2**20
    reach=(1-47*delta)**2/((1+47*delta)/ar('.885')+158*delta)
    diameter=ar('8.84')+2*ar('20.25')/2**21
    assert reach>ar('.88476') and diameter<ar('8.840020')
    return dict(support_sample=rows,closed_reach=str(reach.lower()),initial_diameter_upper=str(diameter.upper()),unrolled_determinant_upper=str((-4*(arb(1)/2**21)**2).upper()))

def budget(entries):
    a=arb(0);b=arb(0)
    for c,h,A,k in entries:
        h=exact(h);M=sum(exact(x)**2 for x in A.flat).sqrt();d=sum(exact(x)**2 for x in k).sqrt()
        a+=(1+arb(191)/100)*M+arb(191)/100*d/h
        b+=(8+arb(382)/100)*M/h+8*d/h**2
    return (1-a)**2/((1+a)/ar('.88476')+b) if a<1 else arb(0)

def update(y,jac,t,entries):
    X=y.copy();der=np.broadcast_to(np.eye(3),(len(y),3,3)).copy();amp=t*t*(3-2*t)
    for entry in entries:
        v,D=field(y,entry);X+=amp*v;der+=amp*D
    return X,der@jac

def prices(y,jac,t,entries,white,e):
    _,D=update(y,jac,t,entries)
    U,s,V=np.linalg.svd(D@e@white,full_matrices=False)
    return abs(s*s-1).max(axis=1),U,s

def main():
    ctx.prec=160;data=json.loads(Path(sys.argv[1]).read_text())['waists'];pg=load_single(sys.argv[2]);w=data[pg['waist']]
    d=Directed(Boundary(w,pg).waist);boxes=hard_boxes(d)
    assert boxes[:,:,0][:,0].min()>-2.45
    gate=grade_gate(w,pg);print(json.dumps(gate),flush=True)
    raw=np.load(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(exist_ok=True,parents=True)
    ok=raw['ok'].all(axis=0);y=raw['world'][:,ok];jac=raw['derivative'][:,ok]
    v=raw['v'][ok];E=frames(v);ts=raw['ts']
    for j,t in enumerate(ts):y[j],jac[j]=gate_move(y[j],jac[j],t)
    _,R=np.linalg.qr(jac[0]@E);white=np.linalg.inv(R)
    clear=np.stack([[sites_clear(x,boxes) for x in Y] for Y in y]);entries=[];accepted=[]
    def audit(seq):
        return np.array([prices(Y,A,t,seq,white,E)[0] for Y,A,t in zip(y,jac,ts)])
    current=audit([]);base=current.copy()
    for step in range(4):
        best=None
        for ti,t in enumerate(ts):
            if t<.001:continue
            err,U,s=prices(y[ti],jac[ti],t,entries,white,E)
            for i in np.argsort(-err):
                Y=y[ti,i];h=min(.9,max(0.,np.floor(1024*(clear[ti,i]-.06))/1024))
                if h<.08 or any(np.linalg.norm(Y-c)<h+r for c,r,_,_ in entries):continue
                E0=(jac[ti,i]@E[i]);n=np.cross(E0[:,0],E0[:,1]);n/=np.linalg.norm(n)
                A=(U[i]*np.clip(1/np.maximum(s[i],1e-15)-1,-1,1))@U[i].T
                # A true normal displacement at the centre accompanies its tangential metric correction.
                k=.03*h*n
                rad=exact(h)
                lower=[]
                for box in boxes:
                    dz=[max(arb(0),exact(a)-exact(x),exact(x)-exact(b)) for x,(a,b) in zip(Y,box)]
                    lower.append(sum(z*z for z in dz))
                assert min(lower)>rad**2
                for scale in [2.**k for k in range(-8,-34,-1)]:
                    proposed=entries+[(Y,h,scale*A,scale*k)]
                    if budget(proposed)<=ar('.88402'):continue
                    trial=audit(proposed)
                    # These are finite actual comparisons. The independent bound on the
                    # entire changed physical tube does not use a numerical spatial grid.
                    if trial.max()>current.max() or trial[ti,i]>=err[i]-1e-11*max(1.,err[i]):continue
                    score=np.log1p(current).sum()-np.log1p(trial).sum()
                    if score<=0:continue
                    if best is None or score>best[0]:
                        best=(score,proposed,trial,dict(t=float(t),address=v[i].tolist(),before=float(err[i]),after=float(trial[ti,i]),height=float(scale*np.linalg.norm(k)),radius=h))
                    break
                if best is not None:break
        if best is None:break
        _,entries,current,row=best;accepted.append(row);print(json.dumps(row),flush=True)
    physical=[dict(center=c.tolist(),radius=h,matrix=A.tolist(),shift=k.tolist()) for c,h,A,k in entries]
    result=dict(gate=gate,entries=physical,steps=accepted,total=int(ok.sum()),reach=str(budget(entries).lower()),before=base.max(axis=1).tolist(),after=current.max(axis=1).tolist(),reference_diameter_upper=8.840020,integral_log_before=float(np.log1p(base).sum()),integral_log_after=float(np.log1p(current).sum()))
    (out/'entire-physical-correction.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)

if __name__=='__main__':main()
