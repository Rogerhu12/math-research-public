"""Exchange every previous bad time into one continuous, time-coupled physical program for all quadratic shapes."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack,eye
from scipy.optimize import linprog
import geometry as E
from quadratic_physical import Station,signed_witness

def interp(t,ts):
    a=np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2)
    x=(t-ts[a])/(ts[a+1]-ts[a]);return a,1.-x,x
def apply(t,ts,c):
    i,a,b=interp(t,ts);return a*c[i]+b*c[i+1]
def span(x,i,a,b,n):
    m=x.shape[0];return hstack((csr_matrix((m,23*i)),csr_matrix(a*x),csr_matrix(b*x),csr_matrix((m,(n-i-2)*23))),format='csr')

def state(st,times,knot,c,H0,A0,gradient=False):
    data=[];rows=[];prices=[]
    for j,(s,t) in enumerate(zip(st,times)):
        i,a,b=interp(t,knot);v=a*c[i]+b*c[i+1]
        if gradient:
            q,p,g,err,er=s.state(v,A0);ids=np.r_[np.argsort(p[:55])[-16:],55+np.argsort(p[55:])[-32:]]
            # The epigraph couples actual curvature, balls, and both signed period residuals in physical units.
            # Freezing the two endpoints keeps their material witnesses unchanged.
            HJ=q['J'][:2];res=q['H']-H0
            val=np.r_[p[ids]-.996,125*res,-125*res]
            rr=np.vstack((g[ids],125*HJ,-125*HJ))
            if t==0 or t==1:rr=rr[:0];val=val[:0]
            if len(val):rows.append(span(rr,i,a,b,len(knot)));prices.extend(val.tolist())
        else:q=s.state(v,A0,False)
        data.append([t,*q['H'],q['focal'],q['ball'],q['metric'],q['scale']])
    arr=np.array(data);res=np.abs(arr[:,1:3]-H0)
    merit=max(float((arr[:,3:5]-.996).max()),float(125*res.max()))
    return arr,merit,(vstack(rows,format='csr') if gradient else None),np.asarray(prices)

def program(A,price,old,trust):
    n=old.size;I=eye(n,format='csr');z=csr_matrix((n,1))
    AA=vstack((hstack([A,csr_matrix(-np.ones((len(price),1))),csr_matrix((len(price),n))]),
               hstack([I,z,-I]),hstack([-I,z,-I])),format='csr')
    bounds=[(max(-trust,-.070-x),min(trust,.070-x)) for x in old.ravel()]
    bounds[:23]=[(0.,0.)]*23;bounds[-23:]=[(0.,0.)]*23
    ans=linprog(np.r_[np.zeros(n),1.,np.full(n,.0018)],A_ub=AA,b_ub=np.r_[-price,np.zeros(2*n)],
            bounds=bounds+[(-.035,.50)]+[(0,None)]*n,method='highs')
    return (ans.x[:n].reshape(old.shape),float(ans.x[n])) if ans.success else (None,str(ans.message))

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls'];w=E.World(p)
    K=np.fromfile(p/'complete-forward-area-shear-material-charts.bin','<f8').reshape(69,81,73,3)
    g=np.fromfile(p/'static-positive-tensor-in-the-forward-area-shear-chart.bin','<f8').reshape(81,73,3)
    old=np.load(p/'ambient-quadratic-physical-torus-and-periods.npz');raw=np.load(p/'complete-shape-first-offset-affinities.npz')
    oldaudit=json.loads((p/'complete-quadratic-torus-held-audit.json').read_text());prior=np.array(oldaudit['all_samples'])
    obstruction=.996<prior[:,3:5].max(1)
    # Cluster intervals with the strongest actual failures instead of repeating the sixteen independent solves.
    weight=np.maximum(prior[:,3:5].max(1)-.996,125*np.max(abs(prior[:,1:3]-prior[0,1:3]),axis=1))
    picks=[]
    for j in np.argsort(weight)[::-1]:
        t=prior[j,0]
        if all(abs(t-z)>1/64 for z in picks):picks.append(t)
        if len(picks)>=13:break
    knots=np.unique(np.r_[old['times'],np.arange(25)/24,picks])
    cs=np.stack([apply(t,old['times'],old['coeff']) for t in knots])
    # Add half phases and the endpoints of the actual piecewise world time, which enter the physical interpolation directly.
    ts=np.unique(np.r_[knots,(knots[:-1]+knots[1:])/2,np.arange(33)/32])
    grids=(E.grid(77,85,.249),E.grid(95,105,.297),E.grid(39,47,.263))
    def stations(times,gs):
        result=[]
        for t in times:
            b=apply(t,raw['times'],raw['coeff'])
            result.append(Station(w,C,t,b,K,g,*gs))
            # Station stores its own small jets, not the preparatory raw six-jet arrays.
            w.raw.clear()
        return result
    st=stations(ts,grids);H0,A0=st[0].periods(cs[0],False)
    hist=[];evaluations=[];trust=.0055
    def report(a):return dict(period_ranges=np.ptp(a[:,1:3],axis=0).tolist(),geometry_metric=a[:,3:6].max(0).tolist(),
                largest_period_residual=float(np.max(abs(a[:,1:3]-H0))))
    initial=None
    for it in range(6):
        a,m,A,v=state(st,ts,knots,cs,H0,A0,True)
        if initial is None:initial=report(a)
        d,prediction=program(A,v,cs,trust);trials=[];accepted=False
        if d is not None:
            for alpha in (1.,.5,.25,.125,.0625):
                c=cs+alpha*d;b,mer,_,_=state(st,ts,knots,c,H0,A0)
                good=mer<m-1e-6 and b[:,5].max()<=max(.279,a[:,5].max()+.001)
                trials.append([alpha,mer,report(b),bool(good)])
                if good:
                    cs=c;accepted=True;hist.append([it,alpha,mer,report(b)])
                    print('accepted time-coupled physical root and focal restoration',hist[-1],flush=True);break
        if not accepted:trust*=.65
        evaluations.append([prediction,trials]);np.savez_compressed(o/'time-coupled-ambient-quadratic-torus.npz',times=knots,coeff=cs)
        (o/'time-coupled-complete-physical-steps.json').write_text(json.dumps([initial,hist,evaluations],default=lambda v:v.item()))
    del st
    held=np.unique(np.r_[prior[:,0],knots,(knots[:-1]+knots[1:])/2]);gs=(E.grid(117,131,.293),E.grid(145,155,.239),E.grid(49,57,.283))
    data=[]
    for t in held:
        s=stations([t],gs)[0];c=apply(t,knots,cs)
        if t==0:H1,A1=s.periods(c,False)
        y=s.state(c,A1,False);data.append([t,*y['H'],y['focal'],y['ball'],y['metric'],y['scale']])
        if t==0:first=y['marks']
        if t==1:motion=[signed_witness(first,y['marks'],k)['lower']/2.66478 for k in (1,-1)]
    a=np.array(data)
    view=dict(times=len(held),control_times=len(knots),initial=initial,accepted=len(hist),independent_H=np.ptp(a[:,1:3],axis=0).tolist(),independent_geometry_metric=a[:,3:6].max(0).tolist(),
         worst_geometry_times=a[np.argmax(a[:,3:5],axis=0),0].tolist(),motion=motion)
    print('full independent coupled quadratic tori',view,flush=True)
    (o/'time-coupled-held-physical-tori.json').write_text(json.dumps([view,data],default=lambda v:v.item()))
if __name__=='__main__':main()
