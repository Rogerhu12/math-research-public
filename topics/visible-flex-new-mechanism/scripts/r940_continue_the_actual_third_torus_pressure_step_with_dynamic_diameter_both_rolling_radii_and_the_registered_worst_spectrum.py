"""Continue the saved physical pressure coefficients with the actual relative
log-radius and moment rows. The diameter epigraph varies simultaneously with
every rolling threshold. No noninitial diameter upper bound is imposed."""
import json
import pathlib
import numpy as np
import scipy.sparse as sp
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist, squareform
import clarabel
import r940_take_complete_world_steps_on_the_five_step_torus_using_its_periods_and_full_pushforward_area_pressure as pr
world,reg,adj=pr.world,pr.reg,pr.adj
MARGIN=.0015

def source(name):
    return np.load(next(pathlib.Path('.').rglob(name)))

def expand(bank,j,a,units):
    # a rows are derivatives against the current (basis,XYZ) coefficients.
    return np.einsum('t,rbc,b->rtbc',bank.clock[j],a,units).reshape(len(a),-1)

def extrema_rows(bank,v,units):
    nvar=v.size; tangents=[]; grams=[]
    for j in range(len(bank.hs)):
        c=np.tensordot(bank.clock[j],v,axes=1)
        M=np.eye(3)+np.einsum('pbi,bk->pki',bank.gg[j],c)
        T=bank.W[j][:,1:3]@M.swapaxes(-1,-2)
        tangents.append(T);g=T@T.swapaxes(-1,-2)
        grams.append(g[:,(0,0,1),(0,1,1)])
    peak,directions=reg.pa.pair_extrema(np.array(grams))
    ids=np.arange(len(peak)).reshape(bank.n,bank.m)
    bypatch=[ii.flat[np.argmax(peak[ii])] for r in np.array_split(ids,10,axis=0) for ii in np.array_split(r,6,axis=1)]
    pick=np.unique(np.r_[bypatch,np.argsort(peak)[-49:]])
    mats=[];rhs=[]
    for twist in (0.,.18,-.18):
        angle=np.arctan2(directions[pick,1],directions[pick,0])+twist
        vec=np.stack((np.cos(angle),np.sin(angle)),1)
        data=[];derivs=[]
        for j,T in enumerate(tangents):
            dv=np.einsum('pi,pik->pk',vec,T[pick])
            dv0=np.einsum('pi,pik->pk',vec,bank.W[j][pick,1:3])
            den=np.sum(dv*dv,1)
            dp=np.einsum('pbi,pi->pb',bank.gg[j][pick],dv0)
            data.append(np.log(den));derivs.append(expand(bank,j,2*dp[:,:,None]*dv[:,None]/den[:,None,None],units))
        data=np.asarray(data);derivs=np.asarray(derivs)
        order=np.argsort(data,axis=0);k=np.arange(len(pick))
        for a,b in ((-1,0),(-2,0),(-1,1)):
            hi,lo=order[a],order[b]
            # columns are increment, change of initial diameter, spectral epigraph
            mats.append(np.column_stack((derivs[hi,k]-derivs[lo,k],np.zeros(len(k)),-np.ones(len(k)))))
            rhs.append(-(data[hi,k]-data[lo,k]))
    return mats,rhs,float(peak.max())

def geometry_rows(bank,v,units):
    W0=bank.W[0];X0=W0[:,0]+bank.phi[0]@np.tensordot(bank.clock[0],v,axes=1)
    hull=ConvexHull(X0).vertices;dist=squareform(pdist(X0[hull]));D=float(dist.max())
    a,b=np.where(np.triu(dist>D-.055,1));a,b=hull[a],hull[b];delta=X0[a]-X0[b];ls=np.linalg.norm(delta,axis=1)
    dr=(bank.phi[0][a]-bank.phi[0][b])[:,:,None]*delta[:,None]/ls[:,None,None]
    mats=[np.column_stack((expand(bank,0,dr,units),-np.ones(len(a)),np.zeros(len(a))))]
    rhs=[D-ls];R=.1*D+MARGIN;checks=[]
    for j in range(len(bank.hs)):
        W=bank.W[j];c=np.tensordot(bank.clock[j],v,axes=1)
        Y,g,n,k,axes,inv,phi,grad,d,ga=world.eval_world(W,c,bank.center[j],bank.width,True)
        for ki,sg in ((0,-1.),(1,1.)):
            mag=sg*k[:,ki];ii=np.argsort(mag)[-30:]
            ii=ii[mag[ii]>.85]
            if not len(ii):continue
            T=axes[ii,ki];wi=reg.pa.apply(inv[ii],T);dp=np.einsum('pbi,pi->pb',grad[ii],wi)
            H=world.hess(d[ii],ga[ii],bank.width,wi,wi)
            dw=reg.pa.apply(inv[ii],k[ii,ki,None]*n[ii]-H@c)
            dK=(H+np.einsum('pbi,pi->pb',grad[ii],dw))[:,:,None]*n[ii,None]-2*(k[ii,ki,None]*dp)[:,:,None]*T[:,None]
            mats.append(np.column_stack((R*expand(bank,j,sg*dK,units),.1*mag[ii],np.zeros(len(ii)))))
            rhs.append(1-R*mag[ii]-.00004)
        _,contacts=world.collect_balls(Y,n,True)
        for la,lb,ind,ind2,chord in contacts:
            if not len(ind):continue
            dx=Y[ind]-Y[ind2];normdiff=n[ind]-n[ind2];nn=la*n[ind]-lb*n[ind2]
            den=chord**2;cross=np.sum(dx*nn,1);dd=np.sum(normdiff*normdiff,1) if la*lb==-1 else np.zeros(len(ind))
            val=(den+2*R*cross-R*R*dd)/den
            ids=np.argsort(val)[:20];i,ii=ind[ids],ind2[ids];den=den[ids]
            dd=dd[ids];cross=cross[ids];gap=val[ids];q=dx[ids]+R*nn[ids]
            def end(k,s):
                tang=q-n[k]*np.sum(q*n[k],1)[:,None];dn=-np.einsum('pbi,pi->pb',grad[k],reg.pa.apply(inv[k],tang))
                return phi[k,:,None]*q[:,None]+s*R*dn[:,:,None]*n[k,None]
            deriv=2*(end(i,la)-end(ii,lb))/den[:,None,None]
            dr=2*(cross-R*dd)/den
            mats.append(np.column_stack((-expand(bank,j,deriv,units),-.1*dr,np.zeros(len(i)))))
            rhs.append(gap-.00004)
    return mats,rhs,D

def direction(metric,geometry,v,g,J,units):
    rows,rhs,worst=extrema_rows(metric,v,units);geom,br,D=geometry_rows(geometry,v,units)
    n=v.size
    normal=(g*units[None,:,None]).reshape(-1)/J
    # The pressure derivative enters explicitly. Its allowed small growth is
    # only for the linear model; the full accepted physical field is tested.
    A=sp.csc_matrix(np.vstack(rows+geom+[np.r_[normal,0.,0.][None]]))
    eye=sp.hstack((sp.eye(n,format='csc'),sp.csc_matrix((n,2))),format='csc')
    bounds=np.array([np.r_[np.zeros(n),1.,0.],np.r_[np.zeros(n),-1.,0.]])
    A=sp.vstack((A,eye,-eye,sp.csc_matrix(bounds)),format='csc')
    b=np.r_[np.concatenate(rhs+br),.002,np.ones(2*n),.12,.12]
    setting=clarabel.DefaultSettings();setting.verbose=False;setting.max_threads=1;setting.max_iter=140
    Q=sp.diags(np.r_[np.full(n,.00035),.02,1e-8],format='csc')
    sol=clarabel.DefaultSolver(Q,np.r_[.12*normal,.0001,1.],A,b,[clarabel.NonnegativeConeT(len(b))],setting).solve()
    status=str(sol.status);row=dict(status=status,rows=len(b),D0=D,current_log=worst)
    if status not in ('Solved','AlmostSolved'):return None,row
    raw=np.asarray(sol.x);violation=np.max(A@raw-b)
    row.update(predicted_log=float(raw[-1]),diameter_change=float(raw[-2]),max_violation=float(violation),
               fractional_pressure_derivative=float(normal@raw[:n]))
    if violation>1e-6:return None,row
    return raw[:n].reshape(v.shape)*units[None,:,None],row

def allowed(g):
    return (min(g['focal'],*g['radii'])>.1*g['initial_D']+MARGIN and
            g['marked']>.3*g['initial_D']+.015 and g['final_D']-g['initial_D']>.05)

def main():
    base=source('repaired-whole-torus-after-strict-localized-world-fields.npz')
    prior=source('five-step-torus-after-true-harmonic-density-world-pressure.npz')
    if not np.array_equal(base['final'],prior['original_world']):raise ValueError('wrong physical parent')
    labels,width=prior['site'],prior['width'];v=prior['controls'].copy()
    scene=reg.Scene(base,reg.pa.bsh.prep(384,12288))
    # Use the original pose on both angular periods, including the time-zero layer.
    def bank(nt,n,m):return pr.Bank(scene,np.linspace(0,.7,nt),n,m,labels,width)
    fit=bank(9,49,23);held=bank(15,71,33);metric=bank(31,98,36);geom=bank(17,80,32);physical=bank(33,148,49)
    probe=adj.Periods(fit.T[0].reshape(fit.n,fit.m,2,3))
    ref=probe.density.mean();whiten=np.linalg.inv(np.linalg.cholesky(probe.H))
    units=np.r_[np.full(3,.026),np.full(len(labels),.045)]
    current=physical.geometry(v);score=held.objective(v,ref,whiten);start=dict(geometry=current,J=score['J'])
    hist=[v.copy()];steps=[]
    for it in range(6):
        state,g,_=fit.objective(v,ref,whiten,True)
        dv,row=direction(metric,geom,v,g,state['J'],units);row['trials']=[];row['accepted']=None;steps.append(row)
        if dv is None:break
        for a in (1.,.65,.4,.25,.16,.09,.045,.022,.01,.004,.0015):
            tr=v+a*dv;slope=pr.lip(tr,width)
            if slope>.64:continue
            cand=held.objective(tr,ref,whiten)
            if cand['J']>=score['J']-1e-11:
                row['trials'].append([a,'pressure',cand['J']]);continue
            geo=physical.geometry(tr)
            row['trials'].append([a,'geometry',cand['J'],geo])
            if allowed(geo) and geo['two_time_log']<current['two_time_log']-3e-7:
                v=tr;score=cand;current=geo;hist.append(v.copy());row['accepted']=a;break
        print('STRONG',it,row['status'],row['accepted'],score['J'],current,flush=True)
        if row['accepted'] is None:break
    del fit,held,metric,geom,physical
    check=bank(65,184,52);terminal=check.geometry(v);initial=check.geometry(hist[0]);del check
    hold=bank(23,91,39);slow=[hold.objective(z,ref,whiten) for z in (hist[0],v)];del hold
    hs=np.linspace(0,.7,57);x=pr.layout(96,32);six=[]
    for h in hs:
        C=scene.six(h,labels[:,0]*scene.L,labels[:,1]*pr.TWO)[:,0];W=scene.six(h,x[:,0]*scene.L,x[:,1]*pr.TWO)
        six.append(world.composed_six(W,np.tensordot(pr.clock(h),v,axes=1),C,width).reshape(96,32,6,3))
    np.savez_compressed('whole-torus-coupled-period-pressure-and-rolling-update.npz',phase=hs,six=np.asarray(six),
        material_coordinates=x,site=labels,width=width,controls=v,history=np.asarray(hist),original_world=base['final'],
        original_pressure_controls=hist[0])
    stats=dict(start=start,final=dict(geometry=current,J=score['J']),independent_geometry=[initial,terminal],
               independent_intrinsic=slow,world_slope_bound=float(pr.lip(v,width)),steps=steps)
    with open('world-torus-dynamic-contact-and-pressure-receipt.json','w') as f:json.dump(stats,f)
    print('RESULT '+json.dumps(dict(start=start,final=stats['final'],independent_geometry=[initial,terminal],
        intrinsic_J=[s['J'] for s in slow],steps=[r['accepted'] for r in steps],slope=stats['world_slope_bound']),separators=(',',':')))
if __name__=='__main__':main()
