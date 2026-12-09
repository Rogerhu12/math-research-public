"""Jointly move a 429-control physical family and positive registered material map against the fixed affine metric of section 144 and its marked periods."""
from pathlib import Path
import hashlib,json,zipfile
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
from flint import ctx,arb
from selected_embedded_reference import load_world,material,frame,costs,bank
from embedded_affine_candidate import target
from registered_torus_changed_physical_proof import accepted
from continued_registered_periodic_world import unique_rows,exchange
from large_periodic_world_loads import Values,Projector,ND
from full_spline_active_program import temporal_support
from joint_world_and_material_rows import spectrum_rows,extended,motions,spaces,material_ticks,combined,bank_after,audit_at,det_margin
from full_periodic_world_driver import ticks
from spatial_quadratic_world import class_directions
from real_quadratic_world_trial import sample_H,period_record
from off_knot_physical_rows import preserved
from after_positive_chart_physics import hot_sites
from next_anisotropic_torus import price
from affine_conformal_rows import mix,SH,DEN,Basis,points,Periods,time_row,rational_jets
from constant_area_parallel_repair import report

class FixedReference:
    def __init__(self,seed,ts,g,data):
        self.j=int(data['section']);self.t=float(data['time'])
        if self.j!=144 or self.t!=ts[self.j]:raise ArithmeticError('incorrect declared reference section')
        self.P=data['physical_tensor'].astype(float)/int(data['denominator'])
        self.seed=seed;self.ts=ts;self.g=g
        self.A=Basis(points((109,119),.561),*SH,1)
        i,a=time_row(g['maps']['knots'],self.t);self.b=a@(g['maps']['centers'][i:i+2]/int(g['maps']['denominator']))
    def at(self,q):
        T,Z=frame(self.seed,self.ts,self.t,self.g,q,self.A)
        return target(T,Z,self.P)[0]
    def period(self,shape):
        # Ambient conformal transformation precedes the physical affine map.
        # The material registration is isotopic to the identity, so the marked
        # periods can be measured on the unregistered raw parameter torus.
        U=Basis(points(shape),*SH,1).jets(self.seed[self.j]/DEN)
        Z=rational_jets(U,self.b)[:,1:3]@np.linalg.cholesky(self.P)
        return Periods(Z.reshape(*shape,2,3)).H

def distances(H,reference):
    L=np.linalg.inv(np.linalg.cholesky(reference))
    return np.abs(np.log(np.linalg.eigvalsh(L@H@L.T))).max(axis=1)

def physical_step(rows,motion,n,vref,trust):
    S=spaces(rows,motion,n,rank=36);r=S.shape[-1];nd=n*r;m=len(vref)
    em=nd;per=em+1;spread=per+1;slack=spread+1;dd=slack+1;lo=dd+1;hi=lo+m;local=hi+m;nv=local+len(rows)
    ri=[];ci=[];vv=[];rhs=[]
    def add(terms,sc,b):
        j=len(rhs);rhs.append(float(b))
        for k,v in terms:
            nz=np.flatnonzero(v);ri.extend([j]*len(nz));ci.extend(k*r+nz);vv.extend(v[nz])
        for i,v in sc:
            if v:ri.append(j);ci.append(i);vv.append(v)
    gm=max(z[1][1].max() for z in rows);dg=rows[0][1][2].max();lim=min(.9992,max(.9978,gm-.00050))
    for t,(sup,(e,g,d,h),loads) in enumerate(rows):
        p={k:[a*(M@S[k]) for M in loads] for k,a in sup.items()}
        def terms(b,i,s=1):return [(k,s*l[b][i]) for k,l in p.items()]
        for i,v in enumerate(e):
            add(terms(0,i),[(em,-1)],-v);add(terms(0,i),[(local+t,-1)],-v)
        for i,v in enumerate(g):add(terms(1,i),[(dd,v),(slack,-1)],lim-v)
        if t==0:
            for i,v in enumerate(d):add(terms(2,i,1/dg),[(dd,-1)],1-v/dg)
        for i,v in enumerate(h):
            add(terms(3,i),[(per,-1)],vref[i]-v);add(terms(3,i,-1),[(per,-1)],v-vref[i])
            add(terms(3,i),[(hi+i,-1)],-v);add(terms(3,i,-1),[(lo+i,1)],v)
    for i in range(m):add([],[(hi+i,1),(lo+i,-1),(spread,-1)],0.)
    for v,a,b,limit in motion:add([(0,-a@S[0]),(n-1,-b@S[-1])],[(dd,limit)],v-limit)
    for k,table in enumerate(S):
        for v in table:add([(k,v)],[],trust);add([(k,-v)],[],trust)
    c=np.zeros(nv);c[em]=1.;c[per]=1.35;c[spread]=.38;c[slack]=100.;c[local:]=.15/len(rows)
    limits=[(-trust,trust)]*nd+[(0,None)]*3+[(0,max(0.,gm-lim)+1e-5),(-.012,.012)]+[(None,None)]*(2*m)+[(0,None)]*len(rows)
    M=coo_matrix((vv,(ri,ci)),shape=(len(rhs),nv)).tocsr()
    sol=linprog(c,A_ub=M,b_ub=rhs,bounds=limits,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    X=np.einsum('nrk,nk->nr',S,sol.x[:nd].reshape(n,r))
    if abs(X).max()>trust+3e-8:raise ArithmeticError('invalid world-control radius')
    return X,dict(rank=r,columns=nv,rows=len(rhs),nonzero=M.nnz,linear=sol.fun,linear_spectrum=sol.x[em],
                  reference_harmonic=sol.x[per],temporal_spread=sol.x[spread],geometry_slack=sol.x[slack])

def main():
    ctx.prec=188;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    seed,ts,g,oldtimes=load_world();K,ts,maps,proof,tag=accepted()
    if tag!='integrable_periodic_spatial_controls':raise ArithmeticError('wrong moving parent')
    with zipfile.ZipFile(Path('..')/'saved.zip') as ar:
        n={Path(z).name:z for z in ar.namelist()};rec=json.loads(ar.read(n['directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json']))
    if any(hashlib.sha256(K[int(j)].astype('<i8').tobytes()).hexdigest()!=v for j,v in rec['physical_hashes'].items()):raise ArithmeticError('moving world identity')
    data=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
    if int(g['chart_den'])!=2**30:raise ArithmeticError('registered shear denominator')
    ref=FixedReference(seed,ts,g,data);g['proof']=proof;g['material_map']=lambda q,t:material(q,t,g)
    g['D']=float(arb(proof['initial_physical_diameter']).upper())
    qfull=unique_rows(np.vstack((g['q'],points((49,57),.713),points((41,47),.267))))
    area=Basis(points((103,113),.433),*SH,1);g['BA']=area
    H=ref.at(qfull);wide=dict(g,q=qfull,Hinv=np.linalg.inv(np.linalg.cholesky(H)))
    tr=np.unique(np.r_[ts[::4],ts[[0,1,2,139,140,144,168,292,-1]],(np.arange(49)+.31)/49])
    q,peaks=exchange(K,ts,g,qfull,H,area,tr)
    g['q']=q;g['Hinv']=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    spots=hot_sites(K,ts,g);cur=unique_rows(np.vstack((g['BG'].x,points((49,55),.547),spots[:,1:])))
    g['BG']=Basis(cur,*SH,2);wide['BG']=Basis(unique_rows(np.vstack((cur,points((67,71),.113)))),*SH,2)
    nodes=np.unique(np.r_[ts[::9],ts[[0,1,2,3,139,140,144,168,292,-1]],ts[[np.argmin(abs(ts-t)) for t in peaks]]])
    active=np.unique(np.r_[nodes,peaks,(np.arange(23)+.46)/23,spots[::max(1,len(spots)//36),0]])
    stage=np.unique(np.r_[active,ts[::3]]);held=np.unique(np.r_[ts,oldtimes,(np.arange(91)+.381)/91])
    geo_times=np.unique(np.r_[stage,spots[:,0],(np.arange(43)+.569)/43])
    ref_work=ref.period(g['hgrid']);prj=Projector()
    HW=sample_H(K,ts,active,g['BH'],g['hgrid']);vs=class_directions(HW,ref_work)
    vref=np.log(np.einsum('ij,jk,ik->i',vs,ref_work,vs));rows=[];ends=[]
    audits=[audit_at(K,ts,float(x),g,prj) for x in (active[len(active)//3],active[-2])]
    print('joint physical and positive material rows independently checked',audits,flush=True)
    for t in active:
        v=Values(mix(ts,t,K),t,g,prj);e,de=spectrum_rows(K,ts,g,t,v);s,ds,_,_=v.geometric();h,dh=v.periods(vs)
        if t==0:d,dd,_=v.diam()
        else:d=np.zeros(1);dd=np.zeros((1,ND))
        rows.append((temporal_support(ts,t,nodes),(e,s,d,h),(de,extended(ds),extended(dd),extended(dh))))
        if t==0 or t==1:ends.append(v)
    dx,settings=physical_step(rows,motions(ends,prj),len(nodes),vref,.004)
    print('fixed affine comparison physical response',settings,flush=True)
    hg=(39,45);B=Basis(points(hg),*SH,1);Href=ref.period(hg)
    def hscore(Z):
        h=sample_H(Z,ts,stage,B,hg)
        return [float(distances(h,Href).max()),*period_record(h,stage,ts)]
    def work(Z,mat=None):
        context=g if mat is None else dict(g,material_map=lambda q,t:combined(q,t,g,ts,mat))
        W=price(Z,ts,active,context,())[0]
        return [float(W[:,:2].max()),float(W[:,2:4].max()),float(W[0,4])]
    base=work(K);hc=hscore(K)
    mom=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    out=dict(material=qfull,times=held,nodes=nodes,direction=dx,period_reference=Href,geometry_times=geo_times)
    trials=[];order=[]
    for h in (1.,.5,.25,.125,.0625,.03125):
        c=ticks(ts,nodes,dx[:,:ND],h);mat=material_ticks(ts,nodes,dx[:,ND:],h);margins=det_margin(mat,g['locks'].radius)
        Y=prj.world(K,c);v=work(Y,mat);hp=hscore(Y)
        v[1]*=v[2]/base[2];trials.append(dict(gain=h,work=v,harmonic=hp,shear_diagonals=margins))
        if hp[0]<hc[0] and hp[1]<hc[1]+.0001 and v[0]<base[0] and v[1]<1.004:
            order.append((v[0]+1.35*hp[0]+.38*hp[1]+100*max(0.,v[1]-.9994),len(trials)-1))
    baseline=costs(bank(K,ts,g,qfull,area,held),H);out['baseline']=baseline
    G0=price(K,ts,geo_times,wide,())[0];out['baseline_geometry']=G0
    selected=None;endpoint=None
    for _,i in sorted(order):
        v=trials[i];c=ticks(ts,nodes,dx[:,:ND],v['gain']);mat=material_ticks(ts,nodes,dx[:,ND:],v['gain']);Y=prj.world(K,c)
        e=costs(bank_after(Y,ts,g,qfull,area,held,mat),H);v['wide_spectrum']=float(e.max())
        if v['wide_spectrum']>=baseline.max()-1e-6:continue
        ep=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],mom,proof)
        d=float(arb(ep['initial_physical_diameter']).upper());ss=[float(arb(r['lower']).lower()) for r in ep['signed']]
        gg=price(Y,ts,geo_times,wide,())[0];geom=gg[:,2:4].max()*d/g['D']
        v.update(geometry=float(geom),diameter=d,marks=ss,image=ep['image_motion'])
        if geom<1 and min(ss)>.3 and arb(ep['image_motion'])>0:
            selected=i;endpoint=ep;out.update(selected_ticks=c,material_ticks=mat,spectrum=e,selected_geometry=gg);break
    np.savez_compressed(o/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz',**out)
    result=dict(target='one fixed equal-area affine section 144 of the earlier quadratic family',moving_parent=tag,
                rank=settings,joint_directional_audit=audits,base=base,baseline_independent=float(baseline.max()),base_geometry=float(G0[:,2:4].max()),
                base_harmonic=hc,trials=trials,selected=selected,physical_endpoint_proof=endpoint,material_count=len(qfull),time_count=len(held))
    report(o,'independent_physical_torus_step_with_one_frozen_affine_surface_metric_and_both_of_its_marked_harmonic_coordinates.json',result)
    print('actual affine-target registered physical step',result['baseline_independent'],hc,trials,selected,flush=True)
if __name__=='__main__':main()
