"""Fit a simultaneous composition of noncommuting, globally volume-preserving shears to an actual registered torus."""
import json
from pathlib import Path
import numpy as np
from flint import arb
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import actual_transverse_world_shear as single
import true_two_component_transverse_shear as sh
import full_shear_jet_adjoint as chain
import signed_terminal_dilation_windows as dilation
from signed_directed_quaternion_support import quadratic as signed_quadratic
from selected_actual_single_shear_for_a_composed_world import SOURCE_RUN, SOURCE_ZIP

OUT = "noncommuting_transverse_world_fields_on_the_returned_torus.json"
PAR = "selected_noncommuting_world_fields_of_the_registered_torus.npz"
DEN = 2**25
FRAMES = (0,1,2,3)


def solve(data):
    d=data; st=d.read(single.OUT); bound=d.read('bound_complete_physical_parent.json')
    if (bound['run'],bound['sha256'])!=(SOURCE_RUN,SOURCE_ZIP) or not st['finished']:
        raise ArithmeticError('different or incomplete single-shear movie')
    parent_frame=None
    if st['selected'] is not None:
        with np.load(d.previous/single.PAR) as z:
            parent_frame=int(z['frame']); parent_field=z['coefficients'].copy()
            if (str(z['target'])!=d.view['reference_sha'] or int(z['denominator'])!=DEN or
                not np.array_equal(z['knots'],d.knots) or st['trials'][st['selected']]['frame']!=parent_frame):
                raise ArithmeticError('incompatible material coefficients')
    def interp(t,C):
        return sum(w*C[j] for j,w in d.parent.interpolate(float(t),d.knots))
    def parent_values(t,X,T):
        if parent_frame is None:return X,T
        ax=sh.FRAMES[parent_frame][0][0]/sh.FRAMES[parent_frame][1]
        C=interp(t,parent_field)/DEN
        return X+sh.values(parent_frame,X,C,0),T+((T@ax)[...,None])*sh.values(parent_frame,X,C,1)[...,None,:]
    def parent_jets(t,F):
        return F if parent_frame is None else sh.jets(parent_frame,F,interp(t,parent_field)/DEN)
    for j,t in enumerate(d.times):
        if parent_frame is not None:
            x,u=parent_values(t,d.pos[j],d.tang[j]);d.pos[j]=x;d.tang[j]=u
    def extra_diameter(C):
        return sum(((arb(int(a))**2+arb(int(b))**2).sqrt() for fields in C for a,b in fields.T),arb(0))/(6*DEN)
    raw_cap=d.Draw
    if parent_frame is not None:
        for k in (0,-1):
            d.marks[k]=np.array([sh.directed_xyz(x,parent_field[k],DEN,parent_frame) for x in d.marks[k]],object)
        d.ends=np.array([sh.directed_xyz(x,parent_field[-1],DEN,parent_frame) for x in d.ends],object)
        raw_cap+=extra_diameter([parent_field[0]])
    def move(x,C):
        for frame,c in zip(FRAMES,C):x=sh.directed_xyz(x,c,DEN,frame)
        return x
    def endpoints(C,scale,extra=None):
        lam=[1+arb(int(x))/DEN for x in scale]
        if extra is not None:
            lam[0]*=arb(int(extra[0]))/2**34;lam[-1]*=arb(int(extra[-1]))/2**34
        if not min(lam)>0:raise ArithmeticError('nonpositive physical dilation')
        marks=[np.array([move(x,C[k]) for x in d.marks[k]],object)*lam[k] for k in (0,-1)]
        D=lam[0]*(raw_cap+extra_diameter(C[0]));signed=[];terms=[]
        for row,sg in zip(d.ep['signed'],(1,-1)):
            ids=[d.labels.index(i) for i in row['labels']]
            A,B,T=signed_quadratic(marks[0][ids].tolist(),marks[1][ids].tolist(),
                                         dict(labels=list(range(len(ids))),weights=row['weights'],sign=sg))
            terms.append([str(v/D**2) for v in (A,B,T)])
            x=T/B
            v=A+B*d.sl**2-2*T*d.sl if x<d.sl else (A+B*d.su**2-2*T*d.su if x>d.su else A-T*T/B)
            signed.append((v.sqrt()/D).lower() if v>0 else arb(0))
        y=(move(d.ends[1],C[-1])-move(d.ends[0],C[-1]))*lam[-1]
        image=(arb(d.ep['physical_s0'][0])*(d.sl*(y@y).sqrt()-D)/2).lower()
        return dict(valid=bool(min(signed)>arb(3)/10 and image>0),signed=list(map(str,signed)),
                    image=str(image),diameter_upper=str((D*d.s0).upper()),terms=terms,
                    minimum_image_ratio=str((D/(d.sl*(y@y).sqrt())).upper()))
    count=len(FRAMES);block=2*sh.N*count; nt=len(d.knots); dim=nt*block
    zfield=np.zeros((nt,count,2,sh.N),dtype=np.int64);alltimes=np.arange(len(d.times));allpoints=np.arange(len(d.q))
    zscale=np.zeros(nt,dtype=np.int64);extrema=np.zeros((len(d.times),2))
    def spectrum(C,scale,jj,ii,record=None):
        peak=np.zeros(2);locations=[None,None];cuts={}
        for j in jj:
            t=d.times[j];fields=interp(t,C)/DEN;X=np.array(d.pos[j][ii]);U=np.array(d.tang[j][ii])
            for frame,field in zip(FRAMES,fields):
                if not np.any(field):continue
                ax=sh.FRAMES[frame][0][0]/sh.FRAMES[frame][1];delta=sh.values(frame,X,field,0)
                U+=(U@ax)[...,None]*sh.values(frame,X,field,1)[:,None,:];X+=delta
            lam=1+interp(t,scale)/DEN
            vals,vec=np.linalg.eigh((lam*lam)*(U@U.swapaxes(-1,-2)))
            if record is not None:record[j]=[vals[:,0].min(),vals[:,1].max()]
            seg=d.parent.interpolate(t,d.knots)[0][0]
            for k,sg in [(0,-1),(1,1)]:
                err=sg*(vals[:,k]-1);p=int(np.argmax(err));value=float(err[p]);i=int(ii[p])
                if value>peak[k]:peak[k]=value;locations[k]=[float(t),*d.q[i]]
                if (seg,k) not in cuts or value>cuts[seg,k][0]:
                    cuts[seg,k]=(value,j,i,k,vec[p,:,k].copy())
        return peak,locations,list(cuts.values())
    base,feet,active=spectrum(zfield,zscale,alltimes,allpoints,record=extrema);marks=endpoints(zfield,zscale)
    if not marks['valid']:raise ArithmeticError('actual parent fails its endpoint witness')
    def optimize_dilation(C,mu,limits,marked):
        terms=[[float(arb(v).mid()) for v in row] for row in marked['terms']]
        rel=(float(d.sl.lower()),float(d.su.upper()))
        wins=dilation.signed_windows(terms,rel,.3000002,1.0000005*float(arb(marked['minimum_image_ratio']).upper()))
        fit=dilation.fit(d.times,limits,1.,wins)
        if fit is None:return None,None
        ticks=fit.pop('ticks'); fit['marks']=endpoints(C,mu,ticks)
        if not fit['marks']['valid'] or min(ticks)<ticks[0]:return None,None
        fit['windows']=[[float(a),float(b) if np.isfinite(b) else None] for a,b in wins]
        return fit,ticks
    baseline_clock,base_ticks=optimize_dilation(zfield,zscale,extrema,marks)
    if base_ticks is not None:np.savez_compressed(d.output/'whole_dilation_clock_on_the_existing_shear_parent.npz',clock=d.times,ticks=base_ticks,denominator=2**34)
    sample=parent_jets(d.ht[-1],d.ge[-1][0]);verified=chain.check_at_actual_surface(FRAMES,sample)
    hdata=[];h0=[];hh=[]
    for t,(T,X,H) in zip(d.ht,d.hdata):
        X,T=parent_values(t,X,T); H=d.parent.aff.Periods(T);hdata.append((X,T))
        h0.append(d.parent.parent.coordinates(H.H));all_load=[]
        for frame in FRAMES:
            num,dd=sh.FRAMES[frame];a,b,c=num/dd;av=T@a;bv=T@np.stack((b,c)).T
            dg=np.einsum('...i,...jb->b...ij',av,bv)+np.einsum('...ib,...j->b...ij',bv,av)
            tr=np.einsum('...ij,b...ji->b...',H.inverse,dg);dc=.5*tr[...,None,None]*H.C-H.density[...,None,None]*(H.inverse@dg@H.inverse)
            dh=H.D.swapaxes(-1,-2)@dc@H.D;half=.5*np.trace(np.linalg.inv(H.H)@dh,axis1=-2,axis2=-1)
            effect=np.stack((dh[...,0,0]/H.H[0,0]-half,(dh[...,0,1]-H.H[0,1]*half)/np.sqrt(np.linalg.det(H.H))))
            all_load.append(np.einsum('cbij,ijn->cbn',effect,sh.basis(X@a,1))/np.prod(d.hg))
        hh.append(np.stack(all_load,axis=1).reshape(2,block))
    h0=np.asarray(h0);hh=np.asarray(hh);best=max(base)
    out=dict(parent_run=SOURCE_RUN,parent_selection=st['selected'],target=d.view['reference_sha'],frames=list(FRAMES),
             complete_two_jet_adjoint=verified,best_parent_dilation=baseline_clock,baseline=base.tolist(),sites=feet,marks=marks,
             baseline_period_ranges=np.ptp(h0,axis=0).tolist(),
             pure_dilation_grid_lower=float(np.max((extrema[:,1]-extrema[:,0])/extrema.sum(axis=1))),time_count=len(d.times),material_count=len(d.q),
             trials=[],selected=None,finished=False)
    def save():d.fit.report(d.output,OUT,out)
    save()
    angle_times=np.unique(np.r_[alltimes[::5],[x[1] for x in active]])
    angle_points=np.unique(np.r_[allpoints[::7],[x[2] for x in active]])
    proposed=[];proposed_scales=[]
    for allow in [0.,.0015]:
        for trust in [.055,.115]:
            rows=[];cols=[];vals=[];rhs=[]
            def row(groups,b):
                num=len(rhs);rhs.append(float(b))
                for start,vec in groups:
                    vec=np.atleast_1d(vec).ravel();ids=np.flatnonzero(vec)
                    rows.extend([num]*len(ids));cols.extend((start+ids).tolist());vals.extend(vec[ids].tolist())
            def parts(t,gradient):
                return [(j*block,w*gradient) for j,w in d.parent.interpolate(float(t),d.knots)]
            # Only the first material-time block enters the diameter variation budget.
            for i in range(block):
                for sg in (-1,1):row([(i,[sg]),(dim+i,[-1])],0.)
            row([(dim,np.ones(block)/6)],allow*float(raw_cap.lower()))
            ss=dim+block;last=ss+nt
            def scale_parts(t,k):return [(ss+j,[w*k]) for j,w in d.parent.interpolate(float(t),d.knots)]
            for k in (0,1):
                lo,hi=np.argmin(h0[:,k]),np.argmax(h0[:,k])
                for j,t in enumerate(d.ht):
                    row(parts(t,hh[j,k])+parts(d.ht[lo],-hh[lo,k])+[(last+1+k,[-1])],h0[lo,k]-h0[j,k])
                    row(parts(d.ht[hi],hh[hi,k])+parts(t,-hh[j,k])+[(last+1+k,[-1])],h0[j,k]-h0[hi,k])
            r=float(arb(marks['diameter_upper']).upper())*(1+allow)/10
            for t,(F,s) in zip(d.ht,d.ge):
                F=parent_jets(t,F)
                # Same original principal site, curvature sign or ordered chord in every generator.
                gen=[sh.geometry(frame,F,r/s,per=3) for frame in FRAMES]
                root_grid=list(sh.root_lines())
                for seq,pieces in enumerate(zip(*gen,strict=True)):
                    bound0=pieces[0][1]
                    if any(abs(b-bound0)>1.e-10 for _,b in pieces):raise ArithmeticError('different physical feet')
                    u,v=root_grid[(seq//2)%len(root_grid)]
                    signed_radius=u+v-1-bound0
                    row(parts(t,np.stack([v for v,b in pieces]).ravel())+[(ss,[signed_radius])]+scale_parts(t,-signed_radius),bound0)
            for stage in range(4):
                for _,j,i,k,e in active:
                    t=d.times[j];u=e@d.tang[j,i];x=d.pos[j,i];m=[]
                    for frame in FRAMES:
                        num,dd=sh.FRAMES[frame];a=num[0]/dd;Q=num[1:]/dd
                        m.append((2*(u@a)*(Q@u))[:,None]*sh.basis(x@a,1)[None,:])
                    sg=2*k-1;row(parts(t,sg*np.stack(m).ravel())+scale_parts(t,2*sg*(u@u))+[(last,[-1])],sg*(1-u@u))
                A=coo_matrix((vals,(rows,cols)),shape=(len(rhs),last+3)).tocsr()
                obj=np.r_[np.zeros(last),1.,.075,.075]
                z=linprog(obj,A_ub=A,b_ub=rhs,bounds=[(-trust,trust)]*dim+[(0,trust)]*block+[(-.022,.022)]*nt+[(0,1.)]*3,method='highs')
                if not z.success:
                    out['trials'].append(dict(allow=allow,trust=trust,stage=stage,solver=z.message));save();break
                direction=z.x[:dim].reshape(zfield.shape)
                if allow==0 and abs(direction[0]).max()>1.e-10:raise ArithmeticError('unreleased initial field')
                seed=np.rint(DEN*direction).astype(np.int64);proposed.append(seed)
                stretch=np.rint(DEN*z.x[ss:last]).astype(np.int64);proposed_scales.append(stretch)
                np.savez_compressed(d.output/'tested_noncommuting_shear_directions.npz',fields=np.stack(proposed),scales=np.stack(proposed_scales),frames=FRAMES,denominator=DEN,knots=d.knots)
                bestcuts=None;best_rough=np.inf
                for gain in [1.,.5,.25,.125,.0625,.03125]:
                    C=np.rint(gain*seed).astype(np.int64);mu=np.rint(gain*stretch).astype(np.int64)
                    lams=np.array([1+interp(t,mu)/DEN for t in d.times]);sq=lams*lams
                    scale_sides=[float(np.max(1-sq*extrema[:,0])),float(np.max(sq*extrema[:,1]-1))]
                    rough,_,cuts=spectrum(C,mu,angle_times,angle_points)
                    trial=dict(allow=allow,trust=trust,stage=stage,direction=len(proposed)-1,gain=gain,rough=rough.tolist(),nonzero_shear=bool(C.any()),nonzero_scale=bool(mu.any()),scale_only_full_sides=scale_sides)
                    out['trials'].append(trial)
                    if max(rough)<best_rough:best_rough=max(rough);bestcuts=cuts
                    if max(rough)>=best-1.e-7:continue
                    proof=endpoints(C,mu);trial['marks']=proof;save()
                    if not proof['valid']:continue
                    limits=np.empty_like(extrema);peak,where,fullcuts=spectrum(C,mu,alltimes,allpoints,record=limits)
                    trial.update(held=peak.tolist(),sites=where);save()
                    if max(peak)>=best-1.e-7:
                        bestcuts+=fullcuts;continue
                    r=float(arb(proof['diameter_upper']).upper())/10;prices=np.zeros(3);visited=0
                    for t in d.geoT:
                        F,s=d.field(t,d.gb)
                        Y=chain.compose(FRAMES,interp(t,C)/DEN,parent_jets(t,F))
                        prices=np.maximum(prices,d.area.contact_price(s*(1+interp(t,mu)/DEN)*Y,r));visited+=1
                        if max(prices)>=1:break
                    trial.update(geometry=prices.tolist(),geometry_times=visited);save()
                    if max(prices)>=1 or visited!=len(d.geoT):continue
                    hs=[]
                    for t,(X,T) in zip(d.ht,hdata):
                        X=X.copy();T=T.copy()
                        for frame,c in zip(FRAMES,interp(t,C)/DEN):
                            ax=sh.FRAMES[frame][0][0]/sh.FRAMES[frame][1]
                            T+=(T@ax)[...,None]*sh.values(frame,X,c,1)[...,None,:]
                            X+=sh.values(frame,X,c,0)
                        hs.append(d.parent.parent.coordinates(d.parent.aff.Periods(T).H))
                    trial['period_ranges']=np.ptp(hs,axis=0).tolist()
                    trial['complete_post_dilation'],extra=optimize_dilation(C,mu,limits,proof)
                    if extra is not None:np.savez_compressed(d.output/'whole_dilation_clock_on_the_selected_noncommuting_shears.npz',clock=d.times,ticks=extra,denominator=2**34)
                    trial['shears_only_full_sides']=spectrum(C,zscale,alltimes,allpoints)[0].tolist();best=max(peak)
                    out['selected']=len(out['trials'])-1
                    np.savez_compressed(d.output/PAR,coefficients=C,scale_ticks=mu,knots=d.knots,frames=FRAMES,denominator=DEN,
                                        parent_selection=st['selected'] if st['selected'] is not None else -1,target=d.view['reference_sha'])
                    save()
                if bestcuts is not None:active=bestcuts
                save()
            if out['selected'] is not None:break
        if out['selected'] is not None:break
    out['finished']=True;save();print('composed independent transverse spatial fields',
        {k:out[k] for k in ('baseline','selected','complete_two_jet_adjoint')},
        None if out['selected'] is None else out['trials'][out['selected']],flush=True)


if __name__=='__main__':
    single.ID,single.ZIP=SOURCE_RUN,SOURCE_ZIP
    single.main(joint=solve)
