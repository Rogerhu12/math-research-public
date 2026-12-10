"""Correct the physical parabolic and tensor residual by proper global world shears."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from genuine_quadratic_shear_wells import wells,gaps,physical,on_source,focal_rows,audit,support_bounds,interval_support,slope_adjust
from whole_B11_additive_six_jets import Added
from released_initial_and_moving_affine_torus import actual_parent
from signed_affine_torus_endpoints import marked_boxes
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,sample_disks,report,period_record,distances
from finite_cylindrical_world_cones import shape,spectrum
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,curve
from coupled_affine_and_local_physical_cones import period_loads,period_ray_rows
from affine_conformal_rows import Periods
from true_scale_gram_windows import intervals,window_peak


def support_intervals(B,data,p):
    labels=sorted({int(i) for r in B.proof['signed'] for i in r['labels']})
    try:
        boxes=marked_boxes(B,data,p,labels,-1)
        bounds=[np.array([[np.nextafter(float(x.lower()),-np.inf),np.nextafter(float(x.upper()),np.inf)] for x in boxes[:,v]]) for v in range(3)]
        certified=True;reason=None
    except ArithmeticError as err:
        q=np.array([(i//29/25,i%29/29) for i in labels])
        xyz=B.jets(1.,q)[:,0]
        bounds=[np.column_stack((xyz[:,v]-1e-5,xyz[:,v]+1e-5)) for v in range(3)]
        certified=False;reason=str(err)
    y=B.jets(1.,points((39,49)))[:,0]
    out=[];valid=[]
    for v,ranges in enumerate(bounds):
        a=float(y[:,v].min()-.12);b=float(y[:,v].max()+.12)
        try:out.append(gaps(ranges,a,b));valid.append(certified)
        except ArithmeticError:out.append(gaps([],a,b));valid.append(False)
    return out,valid,reason


def metric_rows(Y,H,e,v,b,c,num):
    Z=physical(Y,e,v,b,c);T=Z[:,1:3];errors,L,_,V=spectrum(T,H)
    i,k=np.unravel_index(np.argsort(errors.ravel())[-num:],errors.shape)
    u=np.einsum('pi,pij->pj',V[i,:,k],L[i])
    ue=np.einsum('pi,pi->p',u,T[i,:,e]);uv=np.einsum('pi,pi->p',u,T[i,:,v])
    J=(2*(2*k-1)*ue*uv)[:,None]*b[1][i]
    return errors[i,k],J


def periods(Y,e,v,b,c,grid,H0):
    Z=physical(Y,e,v,b,c);m=b[0].shape[1]
    jets_=np.zeros((len(Y),6,m));jets_[:,1:3]=Y[:,1:3,v,None]*b[1][:,None,:]
    axes=np.zeros((m,3));axes[:,e]=1.
    H,area,rows=period_loads(Z,jets_,axes,grid)
    return period_ray_rows(H,H0,rows)


def solve(t,Y,H,yg,r,yh,hgrid,H0,goal_sign,e,v,edges,steps):
    b,bg,bh=[wells(x[:,0,v],edges) for x in (Y,yg,yh)]
    m=b[0].shape[1];c=np.zeros(m);states=[]
    if t==0:return c,states
    _,_,_,_,k0,coef=on_source(Y,r,e,v)
    sig=np.sign(goal_sign);use=abs(goal_sign)>.008
    for it in range(steps):
        err,J=metric_rows(Y,H,e,v,b,c,128)
        fc,F=focal_rows(yg,e,v,bg,c,r,52)
        hr,R=periods(yh,e,v,bh,c,hgrid,H0)
        defect=-sig*(k0+coef*(b[2]@c))
        loc=np.argsort(np.where(use,defect,-1e9))[-96:];loc=loc[use[loc]]
        D=(-sig[loc]*coef[loc])[:,None]*b[2][loc]
        rows=np.vstack((np.column_stack((J,-np.ones(len(J)),np.zeros((len(J),2)))),
                        np.column_stack((R,np.zeros(len(R)),-np.ones(len(R)),np.zeros(len(R)))),
                        np.column_stack((D,np.zeros((len(D),2)),-np.ones(len(D)))),
                        np.column_stack((F,np.zeros((len(F),3))))))
        rhs=np.r_[-err,-hr,-defect[loc],np.maximum(.9998,fc+.00002)-fc]
        bound=[(max(-.18,-.75-x),min(.18,.75-x)) for x in c]+[(0.,None)]*3
        lp=linprog(np.r_[np.zeros(m),1.,.10,.012],A_ub=rows,b_ub=rhs,bounds=bound,method='highs')
        if not lp.success:break
        d=lp.x[:m];old=float(err.max());best=(old,c.copy(),0.)
        for h in (1.,.5,.25,.125,.0625,.03125):
            x=np.rint(DEN*(c+h*d))/DEN
            X=physical(Y,e,v,b,x);z=float(spectrum(X[:,1:3],H)[0].max())
            if z>=best[0]-1e-9:continue
            f=focal_rows(yg,e,v,bg,x,r,1)[0][0]
            if f>max(.99995,float(fc.max())+5e-8):continue
            best=(z,x,h)
        states.append([old,best[0],best[2],float(hr.max()),float(defect[loc].max()) if len(loc) else 0.])
        if not best[2]:break
        c=best[1]
    return c,states


def scan(B,A,times,q,clock,bank,gains,e,v,edges,robust):
    Y0=B.jets(0.,q);T0=Y0[:,1:3];H=T0@T0.swapaxes(-1,-2)
    if robust:
        fixed=A.at(0.,q);I0=intervals(T0-fixed[:,1:3],fixed[:,1:3],B.true_scales.ratio(0.))
    peak=np.zeros((len(gains),2));window=np.zeros_like(peak);at=np.zeros((len(gains),2,3))
    for t in times:
        if t==0:continue
        Y=B.jets(t,q);b=wells(Y[:,0,v],edges);u=curve(bank,t,clock)
        if robust:
            add=A.at(t,q);raw=Y-add;rng=B.true_scales.ratio(t)
            factor=max(float(abs(arb(x)-1).upper()) for x in rng)
        for j,h in enumerate(gains):
            c=h*u;Z=physical(Y,e,v,b,c);err=spectrum(Z[:,1:3],H)[0]
            ix=err.argmax(axis=0);val=err[ix,np.arange(2)]
            for a in range(2):
                if val[a]>peak[j,a]:peak[j,a]=val[a];at[j,a]=[t,*q[ix[a]]]
            if robust:
                slope=b[1]@c
                ig=intervals(slope_adjust(raw[:,1:3],e,v,slope),slope_adjust(add[:,1:3],e,v,slope),rng)
                z,_=window_peak(I0,ig);uncertainty=support_bounds(edges,c)[1]*factor*abs(raw[:,0,v])
                z[:,0]=1-np.maximum(0.,1-uncertainty)**2*np.maximum(0.,1-z[:,0])
                z[:,1]=(1+uncertainty)**2*(1+z[:,1])-1
                window[j]=np.maximum(window[j],z.max(axis=0))
    return peak,window,at


def main():
    ctx.prec=176;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,data,old,_,_=actual_parent(p,48527364493);A=Added(B,p)
    edges,valid,reason=support_intervals(B,data,p)
    hot=np.asarray(old['worst']).reshape(-1,3)
    q=unique_rows(np.vstack((points((39,47),.371),data['material_sites'][::8],hot[:,1:])))
    gq=unique_rows(np.vstack((points((39,43),.735),B.g['q'][::7],sample_disks(B.patches,15))))
    hg=(33,37);hq=points(hg);Y0=B.jets(0.,q);H=Y0[:,1:3]@Y0[:,1:3].swapaxes(-1,-2)
    H0=Periods(B.jets(0.,hq)[:,1:3].reshape(*hg,2,3)).H
    goal=on_source(Y0,float(B.cap)/10,0,1)[4];r=float(B.cap)/10
    y,gy,hy=[B.jets(1.,x) for x in (q,gq,hq)]
    diag=[];warm={}
    for e in range(3):
        for v in range(3):
            if e==v:continue
            c,record=solve(1.,y,H,gy,r,hy,hg,H0,goal,e,v,edges[v],4)
            err=float(spectrum(physical(y,e,v,wells(y[:,0,v],edges[v]),c)[:,1:3],H)[0].max())
            warm[e,v]=c
            diag.append([err,e,v,record])
    _,e,v,_=min(diag,key=lambda x:x[0]);edge=edges[v];certified=valid[v]
    fd=audit(y[::11],np.roll(y[::11],17,axis=0),e,v,edge,r)
    clock=np.unique(np.r_[B.ts[::11],B.ts[[0,1,2,3,23,117,139,140,164,191,194,227,229,328,-1]],hot[:,0]])
    ticks=[];history=[]
    for t in clock:
        if t==1.:c=warm[e,v];record=[]
        else:c,record=solve(t,B.jets(t,q),H,B.jets(t,gq),r,B.jets(t,hq),hg,H0,goal,e,v,edge,4)
        ticks.append(np.rint(DEN*c).astype(np.int64));history.append(record)
    ticks=np.array(ticks)
    if ticks[0].any():raise ArithmeticError('world shear changed the true first metric')
    np.savez_compressed(o/'actual_global_mark_clear_projected_torus_shears.npz',clock=clock,ticks=ticks,denominator=DEN,edges=edge,axes=[e,v])
    gains=[0.,1.,.5,.25,.125,.0625,.03125];loss0=interval_support(edge,ticks[-1],DEN)
    motion=[[str((arb(x).lower()-(arb(0) if certified else h*loss0)/B.cap).lower()) for x in B.endpoint['signed']] for h in gains]
    image=[str((arb(B.endpoint['image']).lower()-h*loss0).lower()) for h in gains]
    wt=np.unique(np.r_[clock,B.ts[::4],(np.arange(53)+.453)/53]);work,_,contact=scan(B,A,wt,q,clock,ticks,gains,e,v,edge,False)
    ids=[0]+[i for i in range(1,len(gains)) if work[i].max()<work[0].max()-1e-9 and min(map(arb,motion[i]))>arb(3)/10 and arb(image[i])>0]
    hh=(43,49);xy=points(hh);ht=np.unique(np.r_[B.ts[::2],data['period_times'],clock,(np.arange(43)+.61)/43])
    arr=[]
    for t in ht:
        Y=B.jets(t,xy);b=wells(Y[:,0,v],edge);u=curve(ticks,t,clock)
        arr.append([Periods(physical(Y,e,v,b,gains[i]*u)[:,1:3].reshape(*hh,2,3)).H for i in ids])
    arr=np.asarray(arr);period={}
    for j,i in enumerate(ids):
        hh_=arr[:,j];period[i]=[float(distances(hh_,hh_[0]).max()),*period_record(hh_,ht,B.ts)]
    ids=[i for i in ids if i==0 or period[i][0]<=period[0][0]+2e-7]
    qq=unique_rows(np.vstack((q,data['material_sites'],points((53,61),.316),contact.reshape(-1,3)[:,1:])))
    tt=np.unique(np.r_[clock,data['reference_times'],(np.arange(79)+.713)/79])
    peak,window,at=scan(B,A,tt,qq,clock,ticks,[gains[i] for i in ids],e,v,edge,True)
    good=[];geo={};gx=unique_rows(np.vstack((gq,B.g['q'],sample_disks(B.patches,35),points((61,67),.795))))
    gt=np.unique(np.r_[B.ts,ht,(np.arange(83)+.619)/83])
    candidates=[(j,i) for j,i in enumerate(ids) if i and peak[j].max()<peak[0].max()-1e-8]
    for j,i in candidates:
        costs=np.zeros(4)
        for t in gt:
            Y=B.jets(t,gx);b=wells(Y[:,0,v],edge);c=gains[i]*curve(ticks,t,clock)
            value=shape(physical(Y,e,v,b,c),B.g['fun'],r)[0].max(0)
            if not np.all(np.isfinite(value)):raise ArithmeticError('nonfinite true physical shear price')
            costs=np.maximum(costs,value)
            if costs.max()>=1:break
        geo[i]=[costs.tolist(),float(t)]
        if costs.max()<1:good.append(j)
    pick=ids[min(good,key=lambda j:(window[j].max(),peak[j].max()))] if good else 0
    rec=dict(origin=B.bound,old_physical_gain=old['chosen'],axes=[e,v],exact_mark_exclusion=certified,exclusion_diagnostic=reason,
             fixed_first_diameter=str(B.cap),signed=motion,image=image,terminal_support=str(loss0),positive_global_inverse=True,
             differential_checks=fd,additive_six_tangent_error=A.error,axis_selection=diag,working=work.tolist(),working_grid=[len(wt),len(q)],
             gains=gains,held_ids=ids,held=peak.tolist(),held_grid=[len(tt),len(qq)],true_area_window=window.tolist(),
             periods=period,geometry=geo,geometry_grid=[len(gt),len(gx)],contacts=at.tolist(),chosen=pick)
    report(o,'true_projected_world_shear_metric_and_parabolic_curvature_response_on_the_mixed_B11_torus.json',rec)
    print('actual marked projected world shear verdict',pick,e,v,certified,peak.tolist(),window.tolist(),period,geo,flush=True)


if __name__=='__main__':main()
