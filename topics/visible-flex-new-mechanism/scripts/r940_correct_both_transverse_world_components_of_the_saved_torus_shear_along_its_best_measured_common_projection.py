"""Choose a world projection on the restored physical torus and move both transverse coordinates."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from marked_planar_shear_geometry import choose,physical,profile,metric_rows,focal_rows,periods,curvature_rows,source
from marked_planar_shear_geometry import terminal_loss,slope_loss,slope_adjust,parts,audit
from genuine_quadratic_shear_wells import gaps
from whole_B11_additive_six_jets import Added
from released_initial_and_moving_affine_torus import actual_parent
from signed_affine_torus_endpoints import marked_boxes
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,sample_disks,report,period_record,distances
from finite_cylindrical_world_cones import shape,spectrum
from protect_tensor_peaks_and_move_actual_marked_periods import DEN,curve
from affine_conformal_rows import Periods
from true_scale_gram_windows import intervals,window_peak


def intervals_for_marks(B,stored,p,A,den):
    labels=sorted({int(i) for row in B.proof['signed'] for i in row['labels']})
    v=A[:,2]/den
    try:
        b=marked_boxes(B,stored,p,labels,-1)
        axis=[arb(int(x))/den for x in A[:,2]]
        ranges=[]
        for row in b:
            y=sum((z*x for z,x in zip(row,axis)),arb(0))
            ranges.append([float(np.nextafter(float(y.lower()),-np.inf)),float(np.nextafter(float(y.upper()),np.inf))])
        certified=True;reason=None
    except ArithmeticError as exc:
        pts=np.array([(i//29/25,i%29/29) for i in labels])
        z=B.jets(1.,pts)[:,0]@v;ranges=np.column_stack((z-1e-5,z+1e-5))
        certified=False;reason=str(exc)
    pos=B.jets(1.,points((41,47)))[:,0]@v
    left,right=float(pos.min()-.14),float(pos.max()+.14)
    try:edge=gaps(ranges,left,right)
    except ArithmeticError as exc:edge=gaps([],left,right);certified=False;reason=str(exc)
    return edge,certified,reason


def fit(Y,H,yg,yh,hg,H0,K0,edges,R,r,iters):
    b,bg,bh=[profile(x,edges,R) for x in (Y,yg,yh)]
    c=np.zeros(2*b[0].shape[1]);m=len(c);history=[]
    K,D=curvature_rows(Y,b,R,r);keep=abs(K0)>.008;sg=np.sign(K0)
    for iteration in range(iters):
        g,J=metric_rows(Y,H,b,c,R,144)
        f,F,_,_,_=focal_rows(yg,bg,c,R,r,64)
        h,Rh=periods(yh,bh,c,R,hg,H0)
        soft=-sg*(K+D@c);a=np.argsort(np.where(keep,soft,-np.inf))[-96:];a=a[keep[a]]
        rows=np.block([[J,-np.ones((len(J),1)),np.zeros((len(J),2))],
                       [Rh,np.zeros((len(h),1)),-np.ones((len(h),1)),np.zeros((len(h),1))],
                       [-sg[a,None]*D[a],np.zeros((len(a),2)),-np.ones((len(a),1))],
                       [F,np.zeros((len(f),3))]])
        rhs=np.r_[-g,-h,-soft[a],np.maximum(.99970,f+1e-5)-f]
        bounds=[(max(-.20,-.75-v),min(.20,.75-v)) for v in c]+[(0.,None)]*3
        lp=linprog(np.r_[np.zeros(m),1.,.10,.012],A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
        if not lp.success:break
        best=(float(g.max()),0.,c)
        for gain in (1.,.5,.25,.125,.0625,.03125):
            d=np.rint(DEN*(c+gain*lp.x[:m]))/DEN
            error=float(spectrum(physical(Y,b,d,R)[:,1:3],H)[0].max())
            if error>=best[0]-1e-9:continue
            z=focal_rows(yg,bg,d,R,r,1)[0][0]
            if z<=max(.99995,float(f.max())+1e-8):best=(error,gain,d)
        history.append([float(g.max()),best[0],best[1],float(h.max()),float(f.max())])
        c=best[2]
        if not best[1]:break
    return np.rint(DEN*c).astype(np.int64),history


def scan(B,added,times,q,clock,ticks,gains,edge,R,with_window):
    T0=B.jets(0.,q)[:,1:3];H=T0@T0.swapaxes(-1,-2);v=R[:,2]
    if with_window:
        add0=added.at(0.,q)[:,1:3];I0=intervals(T0-add0,add0,B.true_scales.ratio(0.))
    peak=np.zeros((len(gains),2));window=peak.copy();where=np.zeros((len(gains),2,3))
    for t in times:
        if t==0:continue
        Y=B.jets(t,q);b=profile(Y,edge,R);c=curve(ticks,t,clock)
        if with_window:
            add=added.at(t,q);raw=Y-add;rng=B.true_scales.ratio(t)
            delta=max(float(abs(arb(x)-1).upper()) for x in rng)
        for j,g in enumerate(gains):
            d=parts(b,g*c,R)[1];T=slope_adjust(Y[:,1:3],v,d)
            z=spectrum(T,H)[0];idx=z.argmax(axis=0)
            for k in (0,1):
                if z[idx[k],k]>peak[j,k]:
                    peak[j,k]=z[idx[k],k];where[j,k]=[t,*q[idx[k]]]
            if with_window:
                projected=intervals(slope_adjust(raw[:,1:3],v,d),slope_adjust(add[:,1:3],v,d),rng)
                wide,_=window_peak(I0,projected)
                ell=delta*abs(raw[:,0]@v)*slope_loss(edge,g*c)
                wide[:,0]=1-np.maximum(0,1-ell)**2*np.maximum(0,1-wide[:,0])
                wide[:,1]=(1+ell)**2*(1+wide[:,1])-1
                window[j]=np.maximum(window[j],wide.max(axis=0))
    return peak,window,where


def main():
    ctx.prec=176;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,data,prior,_,_=actual_parent(p,48527364493);added=Added(B,p)
    hot=np.asarray(prior['worst']).reshape(-1,3)
    q=unique_rows(np.vstack((points((39,47),.387),data['material_sites'][::8],hot[:,1:])))
    sample_t=np.unique(np.r_[B.ts[::17],B.ts[[140,164,328,-1]],hot[:,0]])
    A,den,choice=choose(B,q,sample_t);R=A/den;edge,marked,note=intervals_for_marks(B,data,p,A,den)
    r=float(np.nextafter(float((B.cap/10).upper()),np.inf))
    gq=unique_rows(np.vstack((points((39,43),.755),B.g['q'][::7],sample_disks(B.patches,15))))
    hg=(33,37);hq=points(hg);Y0=B.jets(0.,q);H=Y0[:,1:3]@Y0[:,1:3].swapaxes(-1,-2)
    H0=Periods(B.jets(0.,hq)[:,1:3].reshape(*hg,2,3)).H
    K0=curvature_rows(Y0,profile(Y0,edge,R),R,r)[0]
    Y1=B.jets(1.,q);fd=audit(Y1[::9],np.roll(Y1[::9],19,axis=0),edge,R,r)
    clock=np.unique(np.r_[B.ts[::11],B.ts[[0,1,2,3,23,117,139,140,164,191,194,227,229,328,-1]],hot[:,0]])
    rows=[];trace=[]
    for t in clock:
        if t==0:row=np.zeros(4*len(edge),np.int64);hist=[]
        else:
            Y=B.jets(t,q);yg=B.jets(t,gq);yh=B.jets(t,hq)
            row,hist=fit(Y,H,yg,yh,hg,H0,K0,edge,R,r,5)
        rows.append(row);trace.append(hist)
    ticks=np.asarray(rows);gains=[0.,1.,.5,.25,.125,.0625,.03125,.015625]
    np.savez_compressed(o/'real_two_output_projective_shear_worlds_on_the_actual_mixed_b11_torus.npz',
        clock=clock,ticks=ticks,denominator=DEN,edges=edge,frame_numerator=A,frame_denominator=den)
    loss=terminal_loss(edge,ticks[-1],DEN)
    motion=[[str((arb(v).lower()-(arb(0) if marked else g*loss)/B.cap).lower()) for v in B.endpoint['signed']] for g in gains]
    image=[str((arb(B.endpoint['image']).lower()-g*loss).lower()) for g in gains]
    wt=np.unique(np.r_[clock,B.ts[::4],(np.arange(53)+.459)/53])
    work,_,contact=scan(B,added,wt,q,clock,ticks,gains,edge,R,False)
    ids=[0]+[i for i in range(1,len(gains)) if max(work[i])<max(work[0])-1e-9 and min(map(arb,motion[i]))>arb(3)/10 and arb(image[i])>0]
    hh=(43,49);xy=points(hh);ht=np.unique(np.r_[B.ts[::2],data['period_times'],clock,(np.arange(43)+.617)/43])
    arr=[]
    for t in ht:
        Y=B.jets(t,xy);b=profile(Y,edge,R);u=curve(ticks,t,clock)
        arr.append([Periods(physical(Y,b,gains[i]*u,R)[:,1:3].reshape(*hh,2,3)).H for i in ids])
    arr=np.asarray(arr);period={}
    for j,i in enumerate(ids):
        hs=arr[:,j];period[i]=[float(distances(hs,hs[0]).max()),*period_record(hs,ht,B.ts)]
    ids=[i for i in ids if i==0 or period[i][0]<=period[0][0]+2e-7]
    qq=unique_rows(np.vstack((q,data['material_sites'],points((53,61),.326),contact.reshape(-1,3)[:,1:])))
    tt=np.unique(np.r_[clock,data['reference_times'],(np.arange(79)+.719)/79])
    peak,window,loc=scan(B,added,tt,qq,clock,ticks,[gains[i] for i in ids],edge,R,True)
    good=[];geo={};gx=unique_rows(np.vstack((gq,B.g['q'],sample_disks(B.patches,35),points((61,67),.785))))
    gt=np.unique(np.r_[B.ts,ht,(np.arange(83)+.621)/83])
    eligible=[(j,i) for j,i in enumerate(ids) if i and peak[j].max()<peak[0].max()-1e-8]
    maxima={i:np.zeros(4) for _,i in eligible};failed={}
    for t in gt:
        if len(failed)==len(eligible):break
        Y=B.jets(t,gx);b=profile(Y,edge,R);c=curve(ticks,t,clock)
        for _,i in eligible:
            if i in failed:continue
            v=shape(physical(Y,b,gains[i]*c,R),B.g['fun'],r)[0].max(0)
            if not np.all(np.isfinite(v)):raise ArithmeticError('nonfinite four-cost geometry')
            maxima[i]=np.maximum(maxima[i],v)
            if v.max()>=1:failed[i]=float(t)
    for j,i in eligible:
        geo[i]=[maxima[i].tolist(),failed.get(i)]
        if i not in failed:good.append(j)
    pick=ids[min(good,key=lambda j:(window[j].max(),peak[j].max()))] if good else 0
    res=dict(parent=B.bound,prior_selected=prior['chosen'],frame_choice=choice,exact_frame=[A.tolist(),den],
        mark_projection_certified=marked,mark_note=note,signed=motion,image=image,fixed_D0=str(B.cap),terminal_loss=str(loss),
        differential_checks=fd,additive_tangent_error=added.error,gains=gains,trace=trace,working=work.tolist(),
        working_grid=[len(wt),len(q)],held_ids=ids,held=peak.tolist(),held_grid=[len(tt),len(qq)],
        actual_scale_windows=window.tolist(),locations=loc.tolist(),periods=period,geometry=geo,geometry_grid=[len(gt),len(gx)],selected=pick)
    report(o,'two_transverse_physical_components_against_the_fixed_initial_torus_metric_and_both_marked_periods.json',res)
    print('two-component actual projected torus verdict',pick,choice['selected_quaternion'],choice['finite_shared_axis_floor'],peak.tolist(),window.tolist(),geo,flush=True)


if __name__=='__main__':main()
