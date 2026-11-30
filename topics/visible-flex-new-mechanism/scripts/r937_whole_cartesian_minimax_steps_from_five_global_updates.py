"""Full spatial minimax steps from the twelve accepted Cartesian deformations at the frozen R937 tensor."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline,PPoly
from scipy.optimize import linprog
from r937_transport_all_twelve_accepted_steps_on_the_actual_spatial_cells import read_levels
from r937_release_the_two_cartesian_sides_in_material_arclength import PositiveMeridian,EndCap,TerminalObserver,LEFT,HIGH
from r937_continue_actual_seven_steps_by_global_polar_projection import initial_shape,dense,improves_samples
from r937_global_compatible_projection_of_material_tangent_frames import (
    Surface,Geometry,collocation,operator,step,row,component_row)
from r937_continue_real_contact_and_fold_with_time_eliminated import measure,strict,checks
from r937_curvature_and_two_ordered_contact_derivatives import Cloud
from r937_exact_time_swept_active_and_stationary_partner_rows import Swept
from r937_repair_the_actual_bvp_contact_and_curvature import put,costs


def restart(a,cap):
    old,_=initial_shape(a.arclength,(a.original,a.accepted_contact,a.six),cap,json.loads(a.previous_params.read_bytes()))
    levels=read_levels(a.twelve)
    for data,rec in levels:
        clock=object.__new__(PositiveMeridian);clock.nodes=data['nodes']
        clock.left,clock.right=clock.nodes[[0,-1]]
        clock.speed=PPoly(data['speed_hermite'],clock.nodes,extrapolate=False)
        clock.primitive=clock.speed.antiderivative();clock.origin=clock.primitive(clock.left)
        clock.total=float(clock.primitive(clock.right)-clock.origin)
        ks=data['knots'];n=len(ks)-4
        clock.columns=BSpline(ks,np.eye(n)[:,3:-3],3,axis=0,extrapolate=False);clock.n=n-6
        if clock.left!=LEFT or clock.right!=HIGH or np.min(clock.speed(clock.nodes))<=0:raise ValueError('wrong positive clock')
        old=Surface(old,clock,int(data['angular_count']),data['q'])
    return old,[m for _,m in levels]


def eigen_rows(g,S):
    eig,V=np.linalg.eigh(g.V@g.V.swapaxes(1,2))
    first=row(1/g.m,S[1])-row(g.c/g.m,S[2]);second=row(1/g.D,S[2])
    cols=[];slope=[]
    for j in range(2):
        v=V[:,:,j];t=np.einsum('ni,nij->nj',v,g.V)
        B=row(v[:,0],first)+row(v[:,1],second)
        cols.append(component_row(B,2*t));slope.append(eig[:,j]-1.)
    return cols,slope


def curvature_rows(g,S,r):
    hh=[B-row(g.Gamma[:,i,0],S[1])-row(g.Gamma[:,i,1],S[2]) for i,B in enumerate(S[3:])]
    result=[]
    for i in range(2):
        v=g.v[:,:,i];t=np.einsum('ni,nij->nj',v,g.X);k=g.k[:,i]
        H=row(v[:,0]**2,hh[0])+row(2*v[:,0]*v[:,1],hh[1])+row(v[:,1]**2,hh[2])
        G=row(v[:,0],S[1])+row(v[:,1],S[2])
        J=row(r*np.sign(k),component_row(H,g.N)-row(2*k,component_row(G,t)))
        result.append((r*abs(k),J))
    return result


def directions(geom,bases,r,physical):
    dirs=[];metadata=[]
    def add(name,H,rhs):
        d,rep=step(H,rhs);d=d.ravel()
        amp=np.max(np.linalg.norm(d.reshape(-1,3),axis=1))
        if amp<1e-11:return
        d*=min(1.,.04/amp)
        if dirs:
            W=np.column_stack(dirs);debt=d-W@np.linalg.lstsq(W,d,rcond=1e-8)[0]
            if np.linalg.norm(debt)<1e-6*np.linalg.norm(d):return
        dirs.append(d);metadata.append(dict(name=name,fit=rep))
    # Every proposal is a linear combination of actual clamped Cartesian displacement fields.
    for joint,peak in [(False,0.),(True,16.),(True,64.)]:
        models=[operator(g,S,r,joint,peak) for g,S in zip(geom,bases,strict=True)]
        H=sparse.vstack([d[0] for d in models],format='csr');b=np.concatenate([d[1] for d in models])
        add('polar-'+str((joint,peak)),H,b)
    anchors=H
    eq=[eigen_rows(g,S) for g,S in zip(geom,bases,strict=True)]
    for grid,((J,z),g) in enumerate(zip(eq,geom,strict=True)):
        for kind in (0,1):
            for fraction in (.55,.88):
                h=z[kind];peak=max(abs(h).max(),1.e-7);w=np.maximum(0.,abs(h)/peak-fraction)
                if w.max()==0:continue
                w=w/(np.linalg.norm(w)+1e-12)
                A=sparse.vstack((row(w,J[kind]),.35*anchors),format='csr')
                rhs=np.r_[-w*h,np.zeros(anchors.shape[0])]
                add(f'grid-{grid}-eigen-{kind}-band-{fraction}',A,rhs)
    for grid,(g,S) in enumerate(zip(geom,bases,strict=True)):
        for sign,(h,J) in enumerate(curvature_rows(g,S,r)):
            take=np.flatnonzero(h>=max(.70,np.quantile(h,.97)))
            if not len(take):continue
            w=1/np.sqrt(len(take))
            add(f'curvature-{grid}-{sign}',sparse.vstack((w*J[take],.15*anchors),format='csr'),
                np.r_[-w*np.maximum(0.,h[take]-.72),np.zeros(anchors.shape[0])])
    for tag,margin,J in physical:
        if not len(margin):continue
        rows=np.flatnonzero(np.max(abs(J),axis=1)>1e-10)
        if not len(rows):continue
        top=rows[np.argsort(margin[rows])[-min(8,len(rows)):]];w=.35/np.sqrt(len(top))
        add('actual-shell-'+tag,sparse.vstack((w*sparse.csr_matrix(J[top]),.28*anchors),format='csr'),
            np.r_[-w*np.maximum(.004,margin[top]+.06),np.zeros(anchors.shape[0])])
    if not dirs:raise ArithmeticError('no represented complete spatial update')
    return np.column_stack(dirs),metadata


def modes(g,S,U):
    n=len(g.w);X=[]
    for j in (1,2):
        H=np.column_stack([(S[j]@U[i::3]) for i in range(3)]).reshape(n,3,U.shape[1])
        X.append(H)
    return np.stack(((X[0]-g.c[:,None,None]*X[1])/g.m[:,None,None],X[1]/g.D[:,None,None]),axis=1)


def cut_state(g,DD,a):
    delta=np.einsum('nijk,k->nij',DD,a);Y=g.V+delta
    L=g.V@Y.swapaxes(1,2)+delta@g.V.swapaxes(1,2)
    ans=[]
    for sign,C,X in ((1,Y@Y.swapaxes(1,2),Y),(-1,L,g.V)):
        spec,v=np.linalg.eigh(C);j=1 if sign==1 else 0
        val=sign*(spec[:,j]-1)/g.eta
        k=np.argsort(val)[-min(14,len(val)):]
        e=v[k,:,j];along=np.einsum('ni,nij->nj',e,X[k])
        d=2*sign*np.einsum('ni,nijk,nj->nk',e,DD[k],along)/g.eta
        ans.extend([(d[h],float(val[i]-d[h]@a)) for h,i in enumerate(k)])
    return ans


def minimax(U,gs,Bs,r,physical,trust):
    m=U.shape[1];dirs=[modes(g,S,U) for g,S in zip(gs,Bs,strict=True)]
    fix=[U,-U];bound=[np.full(len(U),trust),np.full(len(U),trust)]
    for group,margin,j in physical:
        keep=np.max(abs(j),axis=1)>1e-12
        if np.any(keep):
            fix.append(j[keep]@U)
            # The old complete physical inequalities stay feasible at coefficient zero.
            bound.append(np.maximum(0.,-margin[keep])*.55+1e-9)
    for g,S in zip(gs,Bs,strict=True):
        for h,j in curvature_rows(g,S,r):
            take=np.where(h>.78)[0]
            if len(take):
                fix.append(j[take]@U);bound.append(np.maximum(.004,np.maximum(1.,h[take])-h[take])*.58)
        # Each original material observation has its own squared-strain descent condition.
        C=g.V@g.V.swapaxes(1,2)-np.eye(2);D=modes(g,S,U)
        grad=np.einsum('n,nab,nbc,nack->k',g.w/g.w.sum(),C,g.V,D)
        fix.append(grad[None]);bound.append(np.zeros(1))
    A0=np.column_stack((np.vstack(fix),np.zeros(sum(len(v) for v in bound))));b0=np.concatenate(bound)
    a=np.zeros(m);cuts=[];hist=[]
    for it in range(18):
        new=[z for g,dd in zip(gs,dirs,strict=True) for z in cut_state(g,dd,a)]
        achieved=max(float(d@a+v) for d,v in new)
        hist.append(dict(actual_convex_envelope=achieved))
        if cuts and achieved<=reference+2e-5:break
        cuts.extend(new)
        A=np.vstack((A0,np.column_stack((np.stack([x for x,b in cuts]),-np.ones(len(cuts))))))
        b=np.r_[b0,[-v for x,v in cuts]]
        lp=linprog(np.r_[np.zeros(m),1.],A_ub=A,b_ub=b,bounds=[(-1.,1.)]*m+[(0.,None)],method='highs')
        if not lp.success:raise ArithmeticError('bounded minimax LP '+str(lp.message))
        a=lp.x[:-1];reference=float(lp.x[-1]);hist[-1].update(lp=reference)
    return U@a,dict(trust=trust,cuts=len(cuts),iterations=hist,weights=a.tolist())


def selected_physical(f,grids):
    combined={};seen=[]
    for grid in grids:
        for beta in (0.,np.pi/3,np.pi/2,np.pi):
            c=Cloud(grid,f,beta);sets=c.rows(12)
            if beta==0:sets=sets+Swept(c).rows(12)
            for name,margin,j in sets:
                if name=='gram':continue
                combined.setdefault(name,[]).append((margin,j))
            seen.append(c.witness())
    return [(k,np.concatenate([x for x,y in values]),np.vstack([y for x,y in values])) for k,values in combined.items()],seen


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    cap=EndCap(24);gs=[TerminalObserver(8,37,False,cap),TerminalObserver(10,47,True,cap)]
    phase=np.linspace(0.,np.pi,11)
    state=dict(tensor='original eight-angle R937',complete=False,levels=[],whole_metric_verified=False,
               whole_rolling_verified=False,all_signs_checked_at_the_recorded_samples_only=True)
    try:
        live,receipt=restart(a,cap);state['accepted_parent_levels']=receipt
        for nr,na,nit in ((18,26,5),(24,32,5)):
            clock=PositiveMeridian(LEFT,HIGH,nr,np.unique(np.r_[gs[0].t,gs[1].t]))
            f=Surface(live,clock,na)
            rows=[collocation(clock,g.t,na*2+7*i,.29 if i==0 else .63) for i,g in enumerate(gs)]
            base=[live.field(t,p) for t,p,_ in rows];S=[f.sparse_basis(t,p) for t,p,_ in rows]
            lev=dict(level=[nr,na,nit],steps=[]);state['levels'].append(lev)
            for it in range(nit):
                geom=dense(f,rows,base);old,s0=measure(f,gs,phase)
                r=max(np.sqrt(29097./4000000.),max(z['tau'] for z in s0))
                phys,witness=selected_physical(f,gs)
                rec=dict(before=costs(old),dense=[g.stats(r) for g in geom],witness=witness,chosen=None,line=[])
                lev['steps'].append(rec);put(a.out/'summary.json',state)
                C=Cloud(gs[1],f,np.pi/2);lines=C.rows(8)
                chk=[checks(gs[1],f,np.pi/2,C,lines,i) for i in (15871,9037)]
                if not all(z['passed'] for z in chk):raise ArithmeticError('signed derivative check failed')
                U,source=directions(geom,S,r,phys);rec.update(checked=chk,directions=source)
                best=None;win=None
                for trust in (.012,.045):
                    v,desc=minimax(U,geom,S,r,phys,trust);d=v.reshape(f.q.shape)
                    tests=[];rec['line'].append(dict(subspace=desc,tests=tests))
                    for amp in (1.,.5,.25,.125,.0625,.03125):
                        cand=f.with_q(f.q+amp*d)
                        try:nd=dense(cand,rows,base)
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                            tests.append(dict(scale=amp,error=str(ex)));continue
                        tr=dict(scale=amp,dense=[g.stats(r) for g in nd]);tests.append(tr)
                        if not improves_samples(nd,geom,r):continue
                        obs,ss=measure(cand,gs,phase);tr['full']=costs(obs)
                        tr['swept']=[{k:w[k] for k in ('k','D','ball')} for w in ss]
                        if not strict(obs,old,ss,s0):continue
                        merit=max(x['eta'] for x in obs)
                        if best is None or merit<best:
                            best=merit;win=cand;rec['chosen']=[trust,amp]
                    put(a.out/'summary.json',state)
                if win is None:break
                f=win
                np.savez(a.out/f'current-{nr}-{na}.npz',q=f.q,nodes=clock.nodes,speed_hermite=clock.speed.c,
                         knots=clock.columns.t,angular_count=na)
            live=f
            ob,sw=measure(live,gs,phase);lev['final']=costs(ob)
            lev['swept']=[{k:w[k] for k in ('k','D','ball')} for w in sw];put(a.out/'summary.json',state)
        state['complete']=True
    except Exception as e:
        state['error']=type(e).__name__+': '+str(e);raise
    finally:
        put(a.out/'summary.json',state)
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),levels=[
            dict(chosen=[r['chosen'] for r in l['steps']],final=l.get('final'),swept=l.get('swept')) for l in state['levels']
        ]),separators=(',',':')),flush=True)


if __name__=='__main__':main()
