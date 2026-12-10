"""Move a smooth family of rolling-center heads on the actual flux-closed cap. Check every rim normal, then price the true spatial disk."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.linalg import eigh
from r940_locate_two_complete_marked_spatial_meshes_on_the_corrected_positive_chiral_cap_by_primal_and_dual_ray_witnesses import data,witnesses,certify,fem,ar
def check_gap(lanes,C):
    # All inputs are binary enclosed intervals, with absolute coordinates below 3.
    Y,N=lanes[:,0],lanes[:,1];result=1e10
    assert np.max(abs(lanes))<5 and np.max(abs(C))<3
    for c in C:
        d=Y-c[None,:,None];prod=d[:,:,:,None]*N[:,:,None,:]
        result=min(result,float(prod.min(axis=(2,3)).sum(axis=1).min())-1e-12)
    return result
def heads(a,b,h,angle):
    u=np.arange(8)*np.pi/4;axis=np.array([np.cos(angle),np.sin(angle)]);p=np.c_[a*np.cos(u),b*np.sin(u)]@np.array([axis,[-axis[1],axis[0]]]);return np.c_[p,np.full(8,h)]
def fib(n):
    i=np.arange(n)+.5;z=1-2*i/n;a=i*(np.sqrt(5)-1)*np.pi;c=np.sqrt(1-z*z)
    return np.c_[c*np.cos(a),c*np.sin(a),z]
def prepare(g,grid):
    m=data(g,grid);u=m['angle'];rho=m['rho'];na=grid[1];Q=rho[:,None]*np.c_[np.cos(u),np.sin(u)];w=m['w'];T=np.stack([q(k*u[:na])/np.sqrt(k*np.pi) for k in range(1,7) for q in (np.cos,np.sin)],axis=1);Z,_=fem(Q,m['faces'],T);return m,Q,T,Z
def price(X,m,Q,T,Z,gram):
    f=m['faces'];H,_=fem(X,f,T);ev=eigh(H,Z,eigvals_only=True)
    if not gram:return [float(ev[0]),float(ev[-1])]
    E=X[f[:,1:]]-X[f[:,:1]];n=len(T);G=[]
    for start in range(0,len(f),2*n):
        ff=f[start:start+2*n];D=Q[ff[:,1:]]-Q[ff[:,:1]];A=np.linalg.solve(D,E[start:start+2*n]);mid=Q[ff].mean(axis=1);mid/=np.linalg.norm(mid,axis=1)[:,None];W=np.stack((mid,np.c_[-mid[:,1],mid[:,0]]),axis=1);B=W@A;M=B@B.transpose(0,2,1);v,V=np.linalg.eigh(M.mean(axis=0));L=V@np.diag(v**-.5)@V.T;vv=np.linalg.eigvalsh(L@M@L);G.append([vv.min(),vv.max()])
    return dict(energy=[float(ev[0]),float(ev[-1])],principals=ev.tolist(),gram=[float(np.min(np.array(G)[:,0])),float(np.max(np.array(G)[:,1]))],P1_first=(np.pi*H[:2,:2]).tolist())
def main():
    ctx.prec=160;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    f=next(root.rglob('flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz'));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha'];z=np.load(f);g={k:z[k] for k in z.files};rec=json.loads(next(root.rglob('flux-closed-center-polygon.json')).read_text());O=g['O'];Y=g['Y'].mean(axis=2);g['minimum_colatitude']=np.arctan2(rec['horizontal_chord'],1.410+abs(float(O[2])))
    r=.30;epsilon=2**-16;temp=2**-20
    m,Q,T,Z=prepare(g,[15,48,3] if len(Y)%48==0 else [15,64,3]);w=m['w'];N=fib(cfg['normals']);N=np.concatenate((N,g['lanes'][::16,1].mean(axis=2)));N/=np.linalg.norm(N,axis=1)[:,None];h=(N@Y.T).max(axis=1)+r;den=w@N.T;den=np.where(den>1e-12,den,1e-30);rhs=N@O
    def coarse(C):
        support=np.maximum(h,(N@C.T).max(axis=1)+r) if len(C) else h
        rays=((support-rhs)[None,:]/den).min(axis=1);X=O+rays[:,None]*w;X[:len(T)]=g['X'][m['rimids']].mean(axis=2);return price(X,m,Q,T,Z,False)
    baseline=coarse([]);rows=[];best=None;rng=np.random.default_rng(137)
    for trial in range(cfg['trials']):
        a,b,height,theta=rng.uniform([.02,.005,.11,0],[.97,.55,1.08,np.pi]);C=heads(a,b,height,theta);outer=np.linalg.norm(C,axis=1).max()+r
        if outer>1.41:continue
        gap=check_gap(g['lanes'],C)
        if gap<=2*epsilon:continue
        score=coarse(C);rec0=dict(a=a,b=b,height=height,angle=theta,outer_ball=float(outer+1e-12),gap=gap,energy=score,score=float(max(-np.log(score[0]),np.log(score[1]))));rows.append(rec0)
        if best is None or rec0['score']<best['score']:best=rec0
    if not rows:raise ArithmeticError('no geometrically admissible new head')
    c=heads(best['a'],best['b'],best['height'],best['angle'])
    # Freeze exact dyadic coordinates with exactly opposite horizontal pairs for the certified P support estimate.
    c[4:,:2]=-c[:4,:2];c[:,2]=c[0,2]
    gap=check_gap(g['lanes'],c);assert gap>2*epsilon
    # Conservative global size, radius and P estimates. Original complete-cap directed bounds are in fb109df9.
    bound=np.nextafter(np.linalg.norm(c,axis=1).max()+r+2e-12,np.inf);assert bound<1.411
    rad0=arb('0.2999958552');rr=ar(r);tau=ar(temp);ee=ar(epsilon);loss=tau*arb(8).log()
    rad=min(rad0,(rr-loss).lower())-ee
    zlo=arb('-.56');d=rr-ar(.286)-loss
    # concavity in n_z, so test both endpoints on [-.56,1].
    pmin=min((d*(1-arb('.99')*v*v)+arb('.01')*ar(float(c[0,2]))*v).lower() for v in (zlo,arb(1)))
    assert rad>ar(.286) and pmin>ee and gap>epsilon
    restored=[]
    for name,C in [('initial',np.zeros((0,3))),('physical',c)]:
        gg=dict(g);gg['Y']=np.concatenate((g['Y'],np.stack((C,C),axis=2)));gg['rho_inner']=float(min(ar(g['rho_inner']),(rr-loss).lower()).lower())-epsilon-1e-13 if len(C) else float(g['rho_inner']);gg['rho_outer']=max(r,float(g['rho_outer']))+1e-13
        for mesh in cfg['meshes']:
            m0,Q0,T0,Z0=prepare(g,mesh);w0=m0['w'];n=len(T0);ii,aa,normal=witnesses(gg['Y'].mean(axis=2),O,w0,(gg['rho_inner']+gg['rho_outer'])/2);lo,hi,wn=certify(gg,w0,ii,aa,normal);X=O+((lo+hi)/2)[:,None]*wn;X[:n]=g['X'][m0['rimids']].mean(axis=2)
            row=price(X,m0,Q0,T0,Z0,True);row.update(name=name,mesh=mesh,radial_width=float((hi-lo).max()));restored.append(row)
            np.savez_compressed(out/f'{name}-physical-space-{mesh[1]}.npz',position=X,lo=lo,hi=hi,faces=m0['faces'],angle=m0['angle'],rho=m0['rho'],direction=wn)
    target=out/'actual-physical-convex-ridge-on-the-zero-period-positive-chiral-cap.npz';np.savez_compressed(target,centers=c,epsilon=epsilon,tau=temp,base=cfg['base'],parent_polygon=cfg['sha'])
    result=dict(geometric_head=best,certified_gap=gap,radius_lower=float(rad.lower())-1e-12,center_ball_upper=max(1.409475032,bound),whole_P_lower=min(.0000045199985,float((pmin-ee).lower())-1e-12),tried=cfg['trials'],admissible=len(rows),coarse_reference=baseline,all_meshes=restored,sha=hashlib.sha256(target.read_bytes()).hexdigest())
    print(json.dumps(result),flush=True);(out/'all-admissible-ridge-prices.json').write_text(json.dumps(rows));(out/'actual-accepted-ridge-and-meshes.json').write_text(json.dumps(result))
if __name__=='__main__':main()
