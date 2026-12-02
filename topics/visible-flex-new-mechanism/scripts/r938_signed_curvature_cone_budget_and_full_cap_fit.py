#!/usr/bin/env python3
"""Physical negative-curvature mantle with a full two-boundary material fit.

Run next to the published R938 scripts. --summary and --states-dir are from
run 46868420180; --common-summary is the complete result of 46873311665.
Only the identical material cone is transferred. The old fitted 170 numbers
are a warm start for the Cartesian unknown, never a proposed metric.
"""
import argparse
import hashlib
import json
from functools import lru_cache
from pathlib import Path
import time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares

import r938_joint_common_curvature_and_thickness_cap_boundary_fit as prior

he=prior.he
base=prior.base
BTHICK=prior.BTHICK
QZERO=np.zeros(0)
SOURCE_HASH='1b0df7f505af2c87fc4b68e1d283ddc46ffa372c95f86a521385bdef463375fa'
WARM_HASH='ed21045d3638f8d89400c167141add07281c5f789b474a4d832e34e93e4e3ba8'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


@lru_cache(None)
def rule(n):
    return leggauss(n)


class SignedMetric:
    def __init__(self,p):
        self.old=p; self.lo=p.outer; self.hi=p.far; self.length=self.hi-self.lo
        self.pc=float(p.p(self.lo)); self.a=float(p.p(self.lo,1))

    def constants(self,c):
        h=.12+.03*c[0]; g=.04+.015*c[1]; A=self.a+g; ps=self.pc+h*(self.a+g/2)
        T=2*(1-ps)/A
        return h,g,.5*c[2],A,ps,T

    def values(self,v,c):
        h,g,b,A,ps,T=self.constants(c); d=np.asarray(v)-self.lo
        x=np.clip(d/h,0,1); y=np.clip((d-h)/T,0,1); w=y*(1-y)
        p1=self.pc+h*(self.a*x+g*(x**3-.5*x**4))
        q1=self.a+g*x*x*(3-2*x); r1=6*g*x*(1-x)/h
        p2=ps+A*T*(y-y**3+.5*y**4+b*(-y**3/3+y**4-y**5+y**6/3))
        q2=A*((1-y)**2*(1+2*y)+b*w*w*(2*y-1))
        r2=2*A*w*(-3+b*(-1+5*w))/T
        choose=lambda first,second,last:np.where(d<=h,first,np.where(d<h+T,second,last))
        return np.stack((choose(p1,p2,1.),choose(q1,q2,0.),choose(r1,r2,0.)))

    def z(self,v,c,order=16):
        h,g,b,A,ps,T=self.constants(c); v=np.asarray(v)
        ab,wt=rule(order); cuts=np.array([self.lo,self.lo+h,self.lo+h+T,self.hi])
        z=np.full(v.shape,base.old.H+base.old.D_STRAIGHT+base.old.LENGTH)
        for left,right in zip(cuts[:-1],cuts[1:]):
            # Integrate only the part above v in this real physical subinterval.
            start=np.clip(v,left,right); delta=right-start
            nodes=start[...,None]+delta[...,None]*(ab+1)/2
            q=self.values(nodes,c)[1]
            z+=.5*delta*np.einsum('...j,j->...',np.sqrt(1-q*q),wt)
        return z

    def check(self,c):
        h,g,b,A,ps,T=self.constants(c)
        edges=[self.lo,self.lo+h,self.lo+h+T,self.hi]
        parts=[np.linspace(l,r,97) for l,r in zip(edges[:-1],edges[1:])]
        v=np.unique(np.concatenate(parts)); p,q,pp=self.values(v,c); sy=np.sqrt(1-q*q)
        zz=[self.z(v,c,i) for i in (12,16,24,48)]
        errors={}
        for label,l,r in zip(('saddle','closing','vertical'),edges[:-1],edges[1:]):
            dx=min(3e-5,(r-l)/10000); vv=np.linspace(l+3*dx,r-3*dx,85)
            offsets=np.arange(-2,3)*dx
            points=vv[:,None]+offsets
            physical=np.stack((self.values(points,c)[0],self.z(points,c,48)),axis=-1)
            ab,w=rule(48); local_nodes=vv[:,None,None]+offsets[None,:,None]*(ab+1)/2
            slopes=self.values(local_nodes,c)[1]
            local=.5*offsets[None,:,None]*np.einsum('ntjc,j->ntc',
                      np.stack((slopes,-np.sqrt(1-slopes**2)),axis=-1),w)
            _,s,r2=self.values(vv,c); sz=np.sqrt(1-s*s)
            reference=(np.column_stack((s,-sz)),np.column_stack((r2,s*r2/sz)))
            def errors_for(X):
                d1=(X[:,0]-8*X[:,1]+8*X[:,3]-X[:,4])/(12*dx)
                d2=(-X[:,0]+16*X[:,1]-30*X[:,2]+16*X[:,3]-X[:,4])/(12*dx**2)
                return [np.max(abs(ob-ex),axis=0).tolist() for ob,ex in zip((d1,d2),reference)]
            errors[label]=dict(h=dx,global_5point=errors_for(physical),centered_5point=errors_for(local))
        x,w=rule(48); moments=np.zeros(2)
        for l,r in zip(edges[:-1],edges[1:]):
            vj=l+(r-l)*(1+x)/2; force=-self.values(vj,c)[2]
            moments+=.5*(r-l)*np.array([force@w,((self.hi-vj)*force)@w])
        return dict(physical_controls=[h,g,b],positive_turn_length=T,vertical_length=self.length-h-T,
             negative_mass=g,negative_region_integral=(ps**2-self.pc**2)/2,
             K_range=[float(min(-pp/p)),float(max(-pp/p))],
             source_max_meridian_curvature=float(np.max(abs(pp)/sy)),
             source_max_parallel_curvature=float(np.max(sy/p)),
             orthogonal_profile_sample=np.column_stack((v[::8],p[::8],q[::8],(-pp/p)[::8])).tolist(),
             moments=moments.tolist(),moment_errors=(moments-[self.a,self.pc+self.a*self.length-1]).tolist(),
             z_max_difference_12_16_24_vs48=[float(np.max(abs(t-zz[-1]))) for t in zz[:-1]],
             independent_position_jets=errors)


class Material:
    def __init__(self,grid,metric,ix,iu):
        self.metric=metric; self.t=grid['t'][ix]; self.u=grid['u'][iu]; self.mask=self.t>base.old.LENGTH+1e-13
        self.v=metric.hi-(self.t[self.mask]-base.old.LENGTH)
        sel=lambda x:x[ix][:,iu]
        U,T=grid['U'],grid['T']
        self.old=np.stack([sel(a) for a in (grid['X'],U,T,base.along(U,1),base.along(T,1),grid['TT'])])
        self.orth=np.stack([sel(grid[n]) for n in ('p','cross','h')])
        self.er=np.column_stack((np.cos(self.u),np.sin(self.u),np.zeros(len(iu))))
        self.et=np.column_stack((-np.sin(self.u),np.cos(self.u),np.zeros(len(iu))))
        self.ez=np.zeros_like(self.er); self.ez[:,2]=1

    def source(self,c):
        p,q,pp=self.metric.values(self.v,c); z=self.metric.z(self.v,c); sy=np.sqrt(1-q*q)
        mult=lambda a,b:a[:,None,None]*b[None]
        er,et,ez=self.er,self.et,self.ez
        new=np.stack((mult(p,er)+mult(z,ez),mult(p,et),mult(-q,er)+mult(sy,ez),
                      mult(-p,er),mult(-q,et),mult(pp,er)+mult(q*pp/sy,ez)))
        X=self.old.copy(); X[:,self.mask]=new
        orth=self.orth.copy(); orth[0,self.mask]=p[:,None]; orth[1,self.mask]=0; orth[2,self.mask]=1
        return X,orth,(p,q,pp)


def cone_rates(pose,metric,choice):
    X,V,_=pose; pc=metric.pc; a=metric.a
    T=base.deriv(X); N=np.cross(V,T); N/=np.linalg.norm(N,axis=-1)[:,None]
    l=-base.dot(N,base.deriv(X,2))/pc**2; m=-base.dot(N,base.deriv(V))/pc
    ar=pc*np.mean(l); j=ar**2+a*a
    out=dict(gram=float(max(np.max(abs(base.dot(T,T)/pc**2-1)),np.max(abs(base.dot(T,V)/pc)),
              np.max(abs(base.dot(V,V)-1)))),A=float(ar),J=float(j),needed_net_drop_to_ring=float(j-1.0164**2),
              ell_range=[float(l.min()),float(l.max())],max_abs_m=float(np.max(abs(m))))
    if l.min()<=0: return out
    G=np.mean(l)*np.mean(1/l)-1; M=np.mean(l)*np.mean(m**2/l)
    G=max(0.,G); out.update(G=float(G),M=float(M),J_rate_at_zero_K=float(2*pc*a*M))
    if G>1e-10:
        out['K_below_for_instantaneous_spend']=float(-M/G)
    for B in (5.,BTHICK):
        if l.max()>=B: continue
        lower=float(np.max(-B*l-B*m*m/(B+l))); upper=float(np.min(B*l-B*m*m/(B-l)))
        out['B_'+format(B,'.6f')]=dict(K_interval=[lower,upper],
             infimum_rate_in_boundary_admissible_interval=float(2*pc*a*(lower*G+M)))
    # A marked comparison at the boundary state, without propagating its II.
    h=metric.constants(choice)[0]
    pts=np.linspace(metric.lo,metric.lo+h,257); rad,_,pp=metric.values(pts,choice)
    Kfloor=float(np.min(-pp/rad))
    out['frozen_cone_form_only']=dict(saddle_K_min=Kfloor,rate_if_same_form=float(2*pc*a*(Kfloor*G+M)))
    return out


def circle(jets,N,mesh,data):
    p,q,pp=data; msk=mesh.mask; U,T,UU,UT,TT=jets[1:]
    # These are material frame entries; they equal II in a target orthonormal
    # frame at an exact solution. Gram error is reported independently.
    l=-base.dot(N[msk],UU[msk])/p[:,None]**2
    m=base.dot(N[msk],UT[msk])/p[:,None]
    n=-base.dot(N[msk],TT[msk])
    A=p*np.mean(l,axis=1); ns=np.mean(n,axis=1)
    sy=np.sqrt(1-q*q); delta_A=A-sy
    V=q*(ns+pp/sy)
    weak=np.diff(delta_A)+.5*np.diff(mesh.t[msk])*(V[:-1]+V[1:])
    gauss=l*n-m*m+pp[:,None]/p[:,None]
    return A,A*A+q*q,weak,gauss


def field_extra(grid,s,ix,iu,identity=None):
    # C2 compact physical fields resolved on every grid and absent at each
    # boundary through second order. First interval resolves the saddle.
    t=grid['t'][ix]; end=grid['end']; blocks=[]
    for width,back in ((.29,0.),(.49,.06)):
        v=(t-(end-back-width))/width; inside=(v>0)&(v<1); x=np.clip(v,0,1); w=x*(1-x)
        # |b|<=1; coefficient units are physical length.
        b=64*w**3*inside; db=192*w**2*(1-2*x)*inside/width
        ddb=384*(w*(1-2*x)**2-w**2)*inside/width**2
        ids=[0,1,4,7,8,11,15,18]
        f=grid['fields'][ids]; df=grid['df'][ids]; ddf=np.stack([base.deriv(vv,2) for vv in f])
        broadcast=lambda z,k:np.einsum('r,huc->ruch',z,k[:,iu])
        blocks.append(.008*np.stack((broadcast(b,f),broadcast(b,df),broadcast(db,f),
                    broadcast(b,ddf),broadcast(db,df),broadcast(ddb,f))))
    full=np.concatenate(blocks,axis=-1)
    if identity is None:
        return np.concatenate((s*full,s*(1-s)*full),axis=-1)
    a,b=identity.reshape(2,-1)
    return full@(s*a+s*(1-s)*b)


def write_json(path,record):
    dest=Path(path); tmp=dest.with_suffix('.tmp')
    tmp.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n'); tmp.replace(dest)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--summary',required=True); parser.add_argument('--states-dir',required=True)
    parser.add_argument('--common-summary',required=True)
    parser.add_argument('--fit-evals',type=int,default=12)
    parser.add_argument('--cone-only',action='store_true')
    parser.add_argument('--output',default='r938_signed_curvature_bvp.json')
    parser.add_argument('--state-dir',default='r938_signed_curvature_states')
    args=parser.parse_args(); tic=time.perf_counter_ns()
    if digest(args.summary)!=SOURCE_HASH or digest(args.common_summary)!=WARM_HASH:
        raise ValueError('expected the two complete original frozen input receipts')
    original=json.loads(Path(args.summary).read_text()); common=json.loads(Path(args.common_summary).read_text())
    seed=np.array(common['levels'][0]['physical_coefficients'])
    if seed.shape!=(170,) or original['geometry']!='short-wide': raise ValueError('wrong physical input')
    he.geometry('short-wide'); dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    start_choice=np.array([.5,.5,0.])
    out=dict(source_sha256=digest(__file__),cone_parent_sha256=SOURCE_HASH,warm_sha256=WARM_HASH,
             training_times=he.TRAIN,initial_metric='signed finite saddle with positive tail and flat end',
             bounds=dict(h=[.12,.15],gain=[.04,.055],shape=[-.5,.5]),levels=[],boundary_before_fit=[])
    levels=[]
    for row in original['levels']:
        path=Path(args.states_dir)/row['state_file']['name']
        if digest(path)!=row['state_file']['sha256']: raise ValueError('cone state content mismatch')
        profile=he.IntegratedProfile(max(384,2*row['bend_steps'])); metric=SignedMetric(profile)
        with np.load(path) as stored:
            u=stored['u']; cone={s:stored['s'+str(round(1000*s))+'_cone_XVA'] for s in he.TIMES}
        lim=[dict(s=s,**cone_rates(pose,metric,start_choice)) for s,pose in cone.items()]
        for rec in lim:
            rec['entire_box_frozen_form_bound']=None
            if 'G' in rec:
                # Every admissible h,g,c satisfies K >= -1.5*.055/(.12*.593).
                rec['entire_box_frozen_form_bound']=float(2*metric.pc*metric.a*(
                         rec['M']-1.5*.055/(.12*.593)*rec['G']))
        out['boundary_before_fit'].append(dict(n=len(u),input_hash=digest(path),times=lim))
        levels.append((row,profile,metric,u,cone))
        print(json.dumps(dict(cone_n=len(u),endpoint=lim[-1])),flush=True)
    write_json(args.output,out)
    if args.cone_only: return

    choice=actual=local=None
    for row,profile,metric,u,cone in levels:
        st=time.perf_counter_ns(); n=len(u)
        _,grid=he.chart_pair(profile,u,row['radial_nodes']); t=grid['t']
        X0,V0,N0,_,_,_,db,*_=profile.source(profile.outer,u)
        source_cone=np.stack((X0,V0,-db*N0))
        lines={s:prior.base_jets(grid,source_cone,pose,s) for s,pose in cone.items()}
        rowinfo=dict(n=n,times=[])
        if choice is None:
            dirs=prior.weight_directions(seed); k=dirs.shape[1]
            ix=np.unique(np.r_[[int(np.argmin(abs(t-tt))) for tt in np.linspace(0,t[-1],28)],
                       int(np.argmin(abs(t-base.old.LENGTH))),len(t)-1])
            iu=np.arange(0,n,max(1,n//32)); mesh=Material(grid,metric,ix,iu)
            batch={}
            for s in he.TRAIN[1:]:
                f=prior.field_jets(grid,s,np.column_stack((seed,dirs)),ix,iu)
                b=lines[s][:,ix][:,:,iu]+f[:,:,:,:,0]
                extra=field_extra(grid,s,ix,iu)
                batch[s]=(b,np.concatenate((f[:,:,:,:,1:],extra),axis=-1))
            extras=extra.shape[-1]; par=np.r_[start_choice,np.zeros(k+extras)]
            lower=np.r_[0,0,-1,-2*np.ones(k),-4*np.ones(extras)]
            upper=np.r_[1,1,1,2*np.ones(k),4*np.ones(extras)]
            history=[]; updates=0
            def retain(v,stage,score,kind):
                nonlocal updates
                field=seed+dirs@v[3:3+k]
                temp=dest/'retained_saddle.tmp.npz'; final=dest/'retained_saddle.npz'
                np.savez_compressed(temp,normalized_geometry=v[:3],physical_geometry=metric.constants(v[:3])[:3],
                                    weights=field,local_weights=v[3+k:],objective=score,stage=stage)
                temp.replace(final); updates+=1
                rec=dict(stage=stage,objective=float(score),kind=kind,updates=updates,file=final.name,
                         sha256=digest(final),normalized_geometry=v[:3].tolist(),elapsed_ns=time.perf_counter_ns()-tic)
                out['retained_fit']=rec; write_json(args.output,out)
            for stage in range(2):
                best=[float('inf')]; surf,orth,data=mesh.source(par[:3]); active={}
                for s,b in batch.items():
                    j,*_,nn=prior.trial(surf,orth,b,par[3:])
                    active[s]=prior.ordered_pairs(j[0],nn)[1]
                def objective(v):
                    surf,orth,data=mesh.source(v[:3]); rows=[]; p,q,pp=data
                    for s,b in batch.items():
                        j,e,k1,k2,area,nn=prior.trial(surf,orth,b,v[3:])
                        B=BTHICK
                        cur=np.stack((np.maximum(abs(k1)/B-1,0),np.maximum(abs(k2)/B-1,0)))
                        _,_,weak,gauss=circle(j,nn,mesh,data)
                        ed=e.copy(); ed[1]*=np.sqrt(2)
                        chord=prior.ordered_pairs(j[0],nn,active[s])[0]
                        budgets=prior.curvature_budget(j,nn,mesh.mask,-pp/p)
                        rank=np.maximum(0,.5-area/(orth[0]*orth[2]))
                        rows.append(np.r_[ed.ravel(),1.6*cur.ravel(),1.2*budgets.ravel(),
                                          rank.ravel(),2.3*np.maximum(0,chord/B-1),
                                          1.5*np.sqrt(len(iu))*weak,.45*gauss.ravel()/B**2])
                    r=np.concatenate(rows); score=float(r@r/len(r))
                    if np.isfinite(score) and score<best[0]*(1-1e-4):
                        best[0]=score; retain(v,stage,score,'evaluated real state')
                    return r
                before=objective(par)
                fit=least_squares(objective,par,bounds=(lower,upper),max_nfev=args.fit_evals,
                              tr_solver='lsmr',ftol=2e-7,gtol=2e-7,xtol=2e-7,diff_step=2e-5)
                par=fit.x.copy(); retain(par,stage,np.mean(fit.fun**2),'accepted state')
                history.append(dict(nfev=fit.nfev,message=fit.message,start_rms=float(np.linalg.norm(before)/np.sqrt(len(before))),
                                    end_rms=float(np.linalg.norm(fit.fun)/np.sqrt(len(fit.fun)))))
            choice=par[:3].copy(); actual=seed+dirs@par[3:3+k]; local=par[3+k:].copy()
            rowinfo['fit']=history
        ix=np.arange(len(t)); iu=np.arange(n); mesh=Material(grid,metric,ix,iu)
        surf,orth,data=mesh.source(choice); p,q,pp=data
        rowinfo['normalized_controls']=choice.tolist(); rowinfo['source']=metric.check(choice)
        rowinfo['physical_coefficients']=actual.tolist(); rowinfo['new_local_coefficients']=local.tolist()
        selected=np.unique(np.linspace(0,len(t)-1,8).round().astype(int))
        state=dict(u=u,t=t,rows=selected,normalized_geometry=choice,weights=actual,local_weights=local)
        for s,bline in lines.items():
            ff=prior.field_jets(grid,s,actual[:,None],ix,iu)[:,:,:,:,0]+field_extra(grid,s,ix,iu,local)
            b=(bline+ff,None); diag=prior.diagnostics(surf,orth,b,QZERO,u,t)
            jets,e,k1,k2,area,nn=prior.trial(surf,orth,b,QZERO)
            A,J,weak,gauss=circle(jets,nn,mesh,data)
            diag.update(s=s,K_budget_violation=float(np.max(prior.curvature_budget(jets,nn,mesh.mask,-pp/p))),
                  intended_gauss_residual=float(np.max(abs(gauss))),circle_weak_residual=float(np.max(abs(weak))),
                  sampled_material_circle=dict(v=mesh.v.tolist(),A=A.tolist(),J=J.tolist(),
                                    orientation='from far seam inward',source_metric_entries=True),
                  frozen_cone=cone_rates(cone[s],metric,choice))
            state['s'+str(round(1000*s))+'_rows_XN']=np.stack((jets[0,selected],nn[selected]))
            rowinfo['times'].append(diag)
        filename=dest/f'signed_physical_n{n}.npz'; np.savez_compressed(filename,**state)
        rowinfo['state_file']=dict(name=filename.name,sha256=digest(filename)); rowinfo['elapsed_ns']=time.perf_counter_ns()-st
        out['levels'].append(rowinfo); out['elapsed_ns']=time.perf_counter_ns()-tic; write_json(args.output,out)
        print(json.dumps(dict(n=n,geometry=rowinfo['source']['physical_controls'],s0_gram=rowinfo['times'][0]['gram'],
               end={k:rowinfo['times'][-1][k] for k in ('gram','curvature','sampled_normal_chord_radius',
                   'circle_weak_residual','intended_gauss_residual','K_budget_violation')})),flush=True)


if __name__=='__main__':
    main()
