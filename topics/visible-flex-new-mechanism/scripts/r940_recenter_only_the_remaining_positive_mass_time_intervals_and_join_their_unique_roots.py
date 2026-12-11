"""Use a scalar center line on the 47 unresolved intervals, retaining all previously proved boxes."""
import sys,json
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as cert

def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    old=json.loads(next(root.rglob('positive-mass-root-time-certificates.json')).read_text())
    src=np.load(next(root.rglob('complete-three-integral-contact-corrected-spherical-motion.npz')))
    fine=np.load(next(root.rglob('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')))
    dat=np.load(next(root.rglob('analytic-reciprocal-sphere-6-0.npz')));coeff=src['coeff'];v=src['donor'];target=float(src['target'])
    assert len(old['proved'])==83 and len(old['open'])==47 and old['target']==target and len(coeff)==17
    assert len(fine['coeff'])==65 and np.array_equal(v,fine['donor'])
    # These stored binary scalar predictions choose the centers of intervals and are never equated with true roots.
    predict=[]
    for i,c in enumerate(fine['coeff']):
        j=min(15,i//4);mu=(i-4*j)/4;predict.append(float((c-((1-mu)*coeff[j]+mu*coeff[j+1]))@v/(v@v)))
    gridcoeff=cert.build_samples(dat['axes'],np.vstack((coeff,v)));n=q['angular'];h=np.pi/n
    interp=cert.WorldGrid.axes(None,2*n,False,False);V=cert.grid(gridcoeff[:,:,-1],interp);MV=cert.bounds(V,n)
    wl=[];wr=[]
    for i in range(n):
        a=arb.pi()*i/n;b=arb.pi()*(i+1)/n;mean=(b.sin()-a.sin())/(b-a);dl=arb.pi()/(2*n)
        for row,vv in ((wl,dl*(a.cos()-mean)),(wr,dl*(mean-b.cos()))):
            z=cert.sm(vv);assert abs(cert.dy(z)-vv)<arb('3e-16')*vv;row.append(z)
    wl,wr=np.array(wl),np.array(wr);B=q['halfwidth'];oldB=old['halfwidth']
    oldends={r[0]+x for r in old['proved'] for x in (r[1],r[2])};newends={r[0]+x for r in old['open'] for x in (r[1],r[2])}
    joins=oldends&newends;result=[];leftover=[];connections=[];done=set()
    def slopes(xx,T,M,MT,tw,lo,hi):
        count=max(1,int(np.ceil((hi-lo)/q['beta_width'])));edges=np.linspace(lo,hi,count+1)
        z=[cert.slope_bounds(xx,T,V,M,MT,MV,h,wl,wr,tw,(a+b)/2,(b-a)/2+1e-12) for a,b in zip(edges,edges[1:])]
        assert max(abs(a) for row in z for a in row)<2000
        return max(a[1] for a in z),max(max(abs(a[2]),abs(a[3])) for a in z)
    for j in sorted({int(x[0]) for x in old['open']}):
        X=cert.grid(gridcoeff[:,:,j],interp);T=cert.grid(gridcoeff[:,:,j+1],interp)-X
        original=[r for r in old['open'] if int(r[0])==j]
        # Original closed time intervals have dyadic endpoints. Split at the exact predictor knots when necessary.
        stack=[]
        for rec in original:
            a,b=rec[1:3];edges=sorted({a,b}|{k/4 for k in (1,2,3) if a<k/4<b})
            stack.extend([(x,y,0) for x,y in zip(edges,edges[1:])])
        while stack:
            a,b,depth=stack.pop();mu=(a+b)/2;tw=(b-a)/2;i=min(3,int(4*mu));t0=i/4
            z0=predict[4*j+i];dz=4*(predict[4*j+i+1]-z0);zmid=z0+dz*(mu-t0)
            xx=X+mu*T+zmid*V;dt=T+dz*V;M=cert.bounds(xx,n);MT=cert.bounds(dt,n)
            ll=xx-B*V;rr=xx+B*V
            low=cert.mass_center(ll,cert.bounds(ll,n),h,wl,wr)[0]
            high=cert.mass_center(rr,cert.bounds(rr,n),h,wl,wr)[1]
            slope,speed=slopes(xx,dt,M,MT,tw,-B,B)
            gap=min(low-target,target-high)-tw*speed-1e-6
            rec=[j,a,b,zmid,dz,slope,speed,low,high,gap]
            if slope<-1e-7 and gap>1e-7:result.append(rec)
            elif depth>=q['depth']:leftover.append(rec)
            else:stack.extend([(a,mu,depth+1),(mu,b,depth+1)])
            for x in (a,b):
                addr=j+x
                if addr not in joins or addr in done:continue
                bcen=z0+dz*(x-t0);xval=X+x*T
                lo=min(-oldB,bcen-B);hi=max(oldB,bcen+B)
                derivative,_=slopes(xval,dt,cert.bounds(xval,n),MT,0.,lo,hi)
                connections.append([addr,lo,hi,derivative]);done.add(addr)
        print('RECENTERED ACTUAL MASS SEGMENT',j,len(result),len(leftover),'last',(leftover or result)[-1],flush=True)
        (out/'joined-positive-mass-root-enclosures.json').write_text(json.dumps(dict(old_proved=83,predict=predict,target=target,new_halfwidth=B,proved=result,open=leftover,connections=connections)))
    assert done==joins
    pieces=sorted([(z[0]+z[1],z[0]+z[2]) for z in old['proved']+result+leftover]);assert pieces[0][0]==0 and pieces[-1][1]==16 and all(x[1]==y[0] for x,y in zip(pieces,pieces[1:]))
    print('FULL PARTITION WITH REUSED PROVED BOXES',83,len(result),len(leftover),'interfaces',connections,flush=True)
if __name__=='__main__':main()
