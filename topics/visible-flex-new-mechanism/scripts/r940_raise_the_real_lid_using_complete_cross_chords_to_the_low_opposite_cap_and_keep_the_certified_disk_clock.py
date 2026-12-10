"""Choose a taller physical cap using a genuine diameter window with the low reflected cap; retain the actual clock and true edge."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_raise_actual_convex_ridges_on_the_whole_flux_closed_chiral_cap_by_marked_disk_energy_and_directed_spatial_support import check_gap,prepare,price,heads,fib
from r940_optimize_the_eight_free_physical_ridge_centers_and_positive_disk_clock_on_the_attained_flux_closed_cap import posmap,mapped_gram
from r940_enclose_the_global_jacobian_of_a_local_cubic_harmonic_disk_clock_on_the_attained_physical_ridge import mat
from r940_locate_two_complete_marked_spatial_meshes_on_the_corrected_positive_chiral_cap_by_primal_and_dual_ray_witnesses import witnesses,certify,ar
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    def loadf(n,sha):
        f=next(root.rglob(n));assert hashlib.sha256(f.read_bytes()).hexdigest()==sha;return np.load(f)
    d=loadf('flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz',cfg['polygon']);g={k:d[k] for k in d.files};O=g['O'];Y=g['Y'].mean(axis=2);r=.30
    old=loadf('actual-optimized-eight-center-ridge-and-composed-positive-clock.npz',cfg['parent']);C0=old['centers'];eps=float(old['epsilon']);tau=float(old['tau'])
    clk=loadf('actual-positive-local-cubic-correction-of-the-ridge-disk-harmonic-chart.npz',cfg['clock']);cc=clk['controls'];mcount=int(clk['cell_count'])
    info=json.loads(next(root.rglob('flux-closed-center-polygon.json')).read_text());g['minimum_colatitude']=np.arctan2(info['horizontal_chord'],1.410+abs(float(O[2])))
    def clock(q):
        q=q.copy()
        for c in old['layers']:q+=posmap(q,c)@c.reshape(-1,2)
        return q+mat(q,mcount)@cc.reshape(-1,2)
    # Original full body and its plane-reflected copy lie within the complete center polygon plus the directed outer radius.
    Lo=np.minimum(g['Y'][:,:,0],g['Y'][:,:,1]*[1,1,-1]);Hi=np.maximum(g['Y'][:,:,1],g['Y'][:,:,0]*[1,1,-1])
    def diam(C):
        val=2*1.40951
        for c in C:
            dist=np.maximum(abs(Lo-c),abs(Hi-c));val=max(val,float(np.sqrt(np.sum(dist**2,axis=1)).max()+g['rho_outer']+r+1e-11))
        pair=np.linalg.norm(C[:,None,:]-np.vstack((C,C0))[None,:,:],axis=2).max()
        return max(val,float(pair+2*r+1e-11))
    m,Q,T,Z=prepare(g,[15,64,11]);w=m['w'];N=np.concatenate((fib(2700),g['lanes'][::16,1].mean(axis=2)));N/=np.linalg.norm(N,axis=1)[:,None]
    h=np.maximum((N@Y.T).max(axis=1),(N@C0.T).max(axis=1))+r;rhs=N@O;den=w@N.T;den=np.where(den>1e-12,den,1e-30);Qp=clock(Q)
    def coarse(C):
        support=np.maximum(h,(N@C.T).max(axis=1)+r) if len(C) else h
        rays=((support-rhs)[None,:]/den).min(axis=1);X=O+rays[:,None]*w;X[:len(T)]=g['X'][m['rimids']].mean(axis=2)
        energy=price(X,m,Q,T,Z,False);mapped=mapped_gram(X,m['faces'],Qp);return dict(energy=energy,gram=mapped,score=float(max(-np.log(energy[0]),np.log(energy[1]))))
    ref=coarse([]);best=None;rows=[];rng=np.random.default_rng(4832491)
    for it in range(cfg['trials']):
        a,b,hh,theta=rng.uniform([.01,.01,.96,0],[1.10,.82,1.68,np.pi]);C=heads(a,b,hh,theta);C[4:,:2]=-C[:4,:2]
        D=diam(C)
        if D>2.85999:continue
        gap=check_gap(g['lanes'],C)
        if gap<=2*eps:continue
        v=coarse(C);row=dict(a=a,b=b,h=hh,theta=theta,D=D,gap=gap,**v);rows.append(row)
        if best is None or row['score']<best['score']:best=row
    if best is None:raise ArithmeticError('no admitted new upper ridge')
    C=heads(best['a'],best['b'],best['h'],best['theta']);C[4:,:2]=-C[:4,:2];new=np.vstack((C0,C))
    gap=check_gap(g['lanes'],C);D=diam(C);assert gap>2*eps and D<2.86
    rho=ar(r)-ar(tau)*arb(8).log();H=ar(best['h']);P=min(((rho-ar(.286))*(1-arb('.99')*v*v)+arb('.01')*H*v).lower() for v in [arb('-.56'),arb(1)])
    assert P>ar(eps);res=[]
    for mesh in cfg['meshes']:
        m,Q,T,Z=prepare(g,mesh);w=m['w'];n=len(T);qq=clock(Q)
        for key,centers in [('parent',C0),('taller',new)]:
            gg=dict(g);gg['Y']=np.concatenate((g['Y'],np.stack((centers,centers),axis=2)));gg['rho_inner']=min(float(g['rho_inner']),r-tau*np.log(8))-2*eps-1e-12;gg['rho_outer']=max(r,float(g['rho_outer']))+1e-12
            ii,aa,norm=witnesses(gg['Y'].mean(axis=2),O,w,(gg['rho_inner']+gg['rho_outer'])/2);lo,hi,wn=certify(gg,w,ii,aa,norm)
            X=O+(.5*(lo+hi))[:,None]*wn;X[:n]=g['X'][m['rimids']].mean(axis=2);v=price(X,m,Q,T,Z,False);gm=mapped_gram(X,m['faces'],qq)
            res.append(dict(mesh=mesh,key=key,energy=v,gram=gm,radial_width=float((hi-lo).max())))
            if key=='taller':np.savez_compressed(out/f'complete-taller-cap-and-material-{n}.npz',X=X,Q=qq,F=m['faces'],mark=m['angle'],lo=lo,hi=hi)
    dst=out/'actual-taller-physical-ridge-with-an-independent-low-opposite-disk-diameter-budget.npz';np.savez_compressed(dst,centers=C,old_centers=C0,tau=tau,epsilon=eps,parent=cfg['parent'],clock=cfg['clock'])
    ans=dict(admitted=len(rows),trials=cfg['trials'],coarse_parent=ref,selected=best,closure_box_D_upper=D,gap=gap,donor_P_lower=float((P-ar(eps)).lower())-1e-12,rolling_lower=.29998059-eps-1e-12,full_meshes=res,member=hashlib.sha256(dst.read_bytes()).hexdigest())
    print(json.dumps(ans),flush=True);(out/'all-upper-head-prices.json').write_text(json.dumps(rows));(out/'actual-physical-taller-cap.json').write_text(json.dumps(ans))
if __name__=='__main__':main()
