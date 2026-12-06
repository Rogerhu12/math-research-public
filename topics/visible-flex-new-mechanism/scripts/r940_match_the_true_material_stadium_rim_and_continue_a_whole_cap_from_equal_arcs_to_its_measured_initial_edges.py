"""Price one retained whole-cap branch against true geodesic arcs and matched receiver rays.

The source metric is then continued from the auxiliary polygon metric to the
piecewise metric of the original measured initial positions on the same
material overlay. Every stage corrects every subedge and audits all faces.
The path goes between two explicitly different discrete approximations.
"""
from pathlib import Path
import json
import argparse
import numpy as np
from scipy.optimize import brentq, least_squares, minimize
from scipy.spatial.transform import Rotation
from r940_restore_every_upper_material_rim_subedge_and_fit_one_rigid_placement_to_the_full_hard_receiver import restore,evaluated,interp,kabsch
from r940_continue_four_complete_registered_cap_meshes_in_their_edge_length_kernel_and_restore_every_material_subface import Cap,width

R=.94634
def lens(x): return np.linalg.norm(x,axis=-1)
def unit(x): return x/np.maximum(lens(x)[...,None],1e-28)
def dot(x,y): return np.sum(x*y,axis=-1)
def angles(x,y):return np.arctan2(lens(np.cross(x,y)),dot(x,y))

def src_geometry(stem,cap):
    src=np.load(str(stem)+'-source.npz')
    order=np.loadtxt(str(stem)+'.initial-order',int,ndmin=2)
    poly=np.empty_like(order[:,1:]);poly[order[:,0]]=order[:,1:]
    lines=Path(str(stem)+'.overlay').read_text().splitlines();nv=int(lines[0].split()[0])
    v=np.loadtxt(lines[1:nv+1]);v=v[np.argsort(v[:,0])];sp=poly[v[:,4].astype(int)];sw=v[:,5:8]
    before=np.full((cap.nv,3),np.nan);after=before.copy()
    for ids,face in zip(cap.faces,cap.tags):
        raw=cap.raw[ids];p=poly[face]
        w=(sw[raw,:,None]*(sp[raw,:,None]==p[None,None,:])).sum(axis=1)
        if np.max(np.abs(w.sum(axis=1)-1))>2.e-6:raise ValueError('unregistered source subface')
        w/=w.sum(axis=1)[:,None]
        for ref,out in [(src['upper_xyz'],before),(src['reference_xyz'],after)]:
            add=w@ref[p];old=out[ids];known=np.isfinite(old[:,0])
            if known.any() and np.max(lens(old[known]-add[known]))>2.e-8:raise ValueError('reference overlay disconnect')
            out[ids]=add
    if not np.isfinite(after).all():raise ValueError('uncovered upper material')
    return before,after

def exact_reference(cap,y):
    f=cap.faces;e=y[f[:,1:]]-y[f[:,:1]]
    ev,u=np.linalg.eigh(e@e.transpose(0,2,1));cap.wh=(u/np.sqrt(ev[:,None,:]))@u.transpose(0,2,1)
    cap.ll=lens(y[cap.edges[:,0]]-y[cap.edges[:,1]])

def geometry(x,n,cap,ids,b):
    dr=np.roll(x[ids],-1,axis=0)-x[ids]
    na=n[ids];nb=np.roll(na,-1,axis=0)
    turns=angles(unit(dr),np.roll(unit(dr),1,axis=0))
    # Allow for discrete chords already shorter than the original true arc.
    # |new chord| >= measured chord minus 2*delta for either incident edge.
    def price(i,delta):
        l=min(lens(dr[i]),lens(dr[i-1]))
        a=max(0,turns[i]/2-np.arcsin(min(1,2*delta/l)))
        return R*(a-np.sin(a))-(b-l+2*delta)
    xi=np.sqrt((1.-1.e-6)/(1.+1.e-6))
    hinge=2*np.arcsin(np.sqrt((np.cosh(2*b/(R*xi))-np.cosh(2*xi*b/R))/(2*np.sinh(xi*b/R)**2)))
    cmin=np.minimum(lens(dr),np.roll(lens(dr),1))
    cone_move=.5*cmin*np.sin(np.maximum(0,turns-b/R)/2)
    ppm_cone=.5*cmin*np.sin(np.maximum(0,turns-b/(R*xi)-hinge)/2)
    def approx_price(i,delta):
        a=max(0,(turns[i]-hinge)/2-np.arcsin(min(1,2*delta/cmin[i])))
        return R*(a-np.sin(a))-(b/xi-cmin[i]+2*delta)
    ppm_arc=np.array([brentq(lambda d:approx_price(i,d),0,.3) if approx_price(i,0)>1e-12 else 0. for i in range(len(ids))])
    move=np.array([brentq(lambda d:price(i,d),0,.3) if price(i,0)>1.e-12 else 0. for i in range(len(ids))])
    support=np.c_[dot(dr,na),-dot(dr,nb)]
    flux=[]
    for step in range(1,len(ids)//2+1):
        ell=step*b
        if ell>np.pi*R: break
        dy=np.roll(x[ids],-step,axis=0)-x[ids];ny=np.roll(na,-step,axis=0)
        flux.append(R*np.cos(ell/(2*R))*angles(na,ny)**2-dot(dy,ny-na))
    i,j=np.triu_indices(len(x),1);z=x[j]-x[i];u=n[i];v=n[j]
    both=(R**2*lens(u-v)**2+2*R*np.abs(dot(z,u+v))-lens(z)**2)/(4*R)
    return dict(maximum_pair_ball_excess=float(both.max()),worst_material_rim_conditions=support.max(axis=0).tolist(),
        ppm_hinge=float(hinge),ppm_position_lower_bound=np.maximum(ppm_arc,ppm_cone).tolist(),ds=float(b),chords=lens(dr).tolist(),turns=turns.tolist(),rim_normals=na.tolist(),
        required_movement=move.tolist(),cone_movement=cone_move.tolist(),movement_max=float(np.maximum(move,cone_move).max()),movement_index=int(np.maximum(move,cone_move).argmax()),
        curved_local_excess_matrix=support.tolist(),monotone_normal_turn_excess=np.asarray(flux).tolist(),material=cap.report(x))

def receiver(x,n,ids,s,L,feet):
    p=interp(feet['terminal_hard_position'],s,L);t=unit(interp(feet['terminal_hard_forward'],s,L))
    h=unit(interp(feet['terminal_hard_normal'],s,L));u=interp(feet['U'],s,L);al=interp(feet['hard_hinge_angle'],s,L)
    xi=np.sqrt((1-1.e-6)/(1+1.e-6));b=u/xi;rr=.94634
    low=rr*(np.sin(al+xi*u/rr)-np.sin(al));side=rr*(np.cos(al)-np.cos(al+b/rr))
    rad=4*rr*(1-np.cos(b/(2*rr)))+2*b*np.sin(al/2)+b-u
    out=[]
    for reflection in (1,-1):
        f=np.array([reflection,1.,1.]);a=x[ids]*f;ns=n[ids]*f
        def residual(k):
            rot=Rotation.from_rotvec(k[:3]).as_matrix();v=a@rot.T+k[3:]-p;m=ns@rot.T
            para=dot(v,t)
            return np.stack((lens(v)-b,rr*angles(m,h)-b,low-para,lens(v-para[:,None]*t)-side,lens(v-u[:,None]*t)-rad))
        guesses=[kabsch(a,p+u[:,None]*t),kabsch(a,p)]
        best=None
        for op in guesses:
            ans=least_squares(lambda q:np.maximum(residual(q),0).ravel(),op,max_nfev=120)
            q=ans.x;w=float(residual(q).max())
            sol=minimize(lambda z:z[-1],np.r_[q,w],method='SLSQP',constraints=[dict(type='ineq',
                         fun=lambda z:z[-1]-residual(z[:-1]).ravel())],options=dict(ftol=1.e-10,maxiter=180))
            for trial in (q,sol.x[:-1]):
                score=float(residual(trial).max())
                if best is None or score<best[0]:best=(score,trial.copy())
        out.append(dict(reflection=reflection,max=best[0],pose=best[1].tolist(),per_gate=residual(best[1]).max(axis=1).tolist(),
                        matrix=residual(best[1]).tolist()))
    return out

def main(root,out):
    out.mkdir(exist_ok=True,parents=True)
    stem=next(root.rglob('bent-auxiliary-n16-case35-source.npz'))
    stem=stem.with_name(stem.name[:-len('-source.npz')])
    raw=next(root.rglob('bent-auxiliary-n16-case35-post-w3-world-material-and-directors.npz'));field=np.load(raw)
    feet=np.load(next(root.rglob('*entire-initial-cap-normal-foot-map-and-terminal-rays.npz')))
    cap=Cap(stem);d=restore(stem);L=d['period'];s=np.arange(16)*L/16
    pts=evaluated(d,s)[0];ids=np.argmin(lens(cap.x0[:,None]-pts[None,:]),axis=0)
    if len(set(ids))!=16 or max(lens(cap.x0[ids]-pts))>1e-8:raise ValueError('lost physical rim label')
    if not np.array_equal(cap.raw,field['rawids']):raise ValueError('mismatched material IDs')
    ref0,ref1=src_geometry(stem,cap);x=field['x'].copy();n=field['n'].copy();seq=[]
    move=float(np.max(lens(ref1-ref0)))
    for stage in range(17):
        t=stage/16;ref=(1-t)*ref0+t*ref1
        exact_reference(cap,ref)
        if stage:x=cap.correct(x)
        rec=geometry(x,n,cap,ids,L/16)
        rec.update(stage=stage,reference_fraction=t,max_reference_change=move)
        if stage in (0,8,16):rec['one_pose_per_orientation']=receiver(x,n,ids,s,L,feet)
        seq.append(rec);(out/'complete-rim-and-reference-prices.json').write_text(json.dumps(seq,indent=2))
        print('REAL_RIM',stage,rec['material']['max_gram'],rec['movement_max'],rec['worst_material_rim_conditions'],
              rec['maximum_pair_ball_excess'],[z['max'] for z in rec.get('one_pose_per_orientation',[])],flush=True)
        np.savez_compressed(out/('measured-material-stage-%02d.npz'%stage),x=x,n=n,ref=ref,ref0=ref0,ref1=ref1,
            faces=cap.faces,subedges=cap.edges,s=s,rim_indices=ids,rawids=cap.raw,marks=cap.letters,lengths=cap.ll,gram_whitener=cap.wh)
        if rec['material']['max_gram']>1.e-5:break

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();main(a.input,a.out)
