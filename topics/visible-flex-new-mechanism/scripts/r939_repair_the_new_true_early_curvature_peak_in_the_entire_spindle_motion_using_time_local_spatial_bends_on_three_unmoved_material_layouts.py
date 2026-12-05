import json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r939_inspect_the_complete_early_physical_spindle_motion_and_find_curvature_extrema_between_its_initial_and_first_positive_times as audit
import r939_reduce_the_actual_initial_spindle_focal_peaks_and_recompute_all_eight_later_metric_errors_for_its_new_size_bounded_reference as initial
geo=audit.physical.change


def window(t,l,c,r):
    if t==c:return 1.
    if t<=l or t>=r:return 0.
    z=(t-l)/(c-l) if t<c else (r-t)/(r-c)
    return z**3*(10+z*(-15+6*z))


class Movie:
    def __init__(self,cfg,folder):
        self.parent=audit.physical.Movie(cfg,folder);self.initial=self.parent.initial
        self.op=cfg['early_polar_protection'];self.layers=[]
        for name in cfg['early_local_focal_definitions']:
            with np.load(Path(folder)/name) as z:
                fs,c=geo.retained(z)
                if any(a and (f.C[2]-f.r<=.058 or f.C[2]+f.r>=.94) for a,f in zip(c,fs)):
                    raise ArithmeticError("Actual focal support outside its lower and upper hard clearance")
                self.layers.append((z['time_window'].copy(),fs,c.copy()))
    def hard(self,t):return self.parent.hard(t)
    def eval(self,t,x,u,second=True):
        F=self.parent.eval(t,x,u,True)
        for w,fs,c in self.layers:
            a=window(t,*w)
            if not a:continue
            h=self.hard(t)[0][192*29:]
            d=self.op['S']*self.op['cut']/58+self.op['S']*np.sin(self.op['cut'])*np.pi/192
            gate=audit.physical.product((h[:,2]-d-.944)/.01)
            F.update(geo.step(geo.base(geo.jets(F),F['N']),fs,c,a*gate))
            F['frame']=F['T'];F['I']=F['G']
        if not second:F.pop('acc',None)
        return F


def retained(path):
    with np.load(path) as z:return {k:z[k] for k in z.files}


def ordinary(M,t,x,u):return audit.collect(M,t,x,u)


def balls(F,hard,r):
    X=np.concatenate([F['X'][::7],hard[0][::4]])
    N=np.concatenate([F['N'][::7],hard[1][::4]])
    mirror=np.array([1.,1.,-1.])
    X=np.vstack([X,X*mirror]);N=np.vstack([N,N*mirror])
    tree=cKDTree(X)
    ans=[]
    for sign in (-1,1):
        ds,idx=tree.query(X+sign*r*N,k=32)
        ds[np.linalg.norm(X[:,None]-X[idx],axis=2)<.055]=np.inf
        ans.append(float(r-np.min(ds)))
    return np.array(ans)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4])
    op=cfg['early_local_focal']; M=audit.physical.Movie(cfg,folder)
    baseline=retained(folder/'early-motion-new-complete-material-field-0.npz')
    base_x,base_u=baseline['x'],baseline['u']
    ax,au=np.meshgrid(np.linspace(.0043,.9984,87),2*np.pi*(np.arange(167)+.716)/167,indexing='ij')
    bx,bu=ax.ravel(),au.ravel()
    blind_ref=ordinary(M,0,bx,bu)
    book=[];start=time.perf_counter()
    def emit(k,**kw):
        row=dict(kind=k,seconds=time.perf_counter()-start,**kw)
        book.append(row);(out/'summary.json').write_text(json.dumps(book,allow_nan=False))
        print('REGISTERED_EARLY_REPAIR',k,json.dumps(row,allow_nan=False),flush=True)
    for j,(l,t,r) in enumerate(op['windows']):
        hard=M.hard(t)
        cover=cfg['early_polar_protection'];d=cover['S']*cover['cut']/58+cover['S']*np.sin(cover['cut'])*np.pi/192
        if min(hard[0][192*29:,2])-d<=.954:raise ArithmeticError("Full unit upper-height cutoff required at each anchor")
        if j==0:
            raw=retained(folder/'early-motion-new-complete-material-field-3.npz')
            near=retained(folder/'early-motion-new-local-curvature-fields-3.npz')
        else:
            raw=ordinary(M,t,base_x,base_u)
            ids=audit.select_sites(raw,24)
            a,b=np.meshgrid(np.linspace(-.0053,.0053,7),np.linspace(-.0201,.0201,9),indexing='ij')
            xx=base_x[ids,None]+a.ravel();uu=base_u[ids,None]+b.ravel()
            keep=(xx>=0)&(xx<=1)&((a.ravel()!=0)|(b.ravel()!=0))
            near=ordinary(M,t,xx[keep],(uu[keep])%(2*np.pi))
        blind=ordinary(M,t,bx,bu);near_ref=ordinary(M,0,near['x'],near['u'])
        grids=[raw,near,blind]
        refs=[baseline['G'],near_ref['G'],blind_ref['G']]
        G=np.concatenate(refs);Li=np.linalg.inv(np.linalg.cholesky(G))
        F=initial.concatenate([geo.base(g['W'],g['N']) for g in grids])
        limits=np.cumsum([0]+[len(g['x']) for g in grids])
        def measure(F):
            cond=np.max(abs(np.linalg.eigvalsh(Li@F['G']@Li.transpose(0,2,1))-1),axis=1)
            k=np.max(abs(F['K']),axis=1)
            return np.array([[max(k[a:b]),max(cond[a:b])] for a,b in zip(limits,limits[1:])])
        old=measure(F); chord=balls(F,hard,op['radius']);accepted=0
        emit('anchor',j=j,t=t,curvature_metric=old.tolist(),balls=chord.tolist())
        for it in range(op['steps']):
            if old[:,0].max()<1/op['radius']-op['headroom']:break
            fs=initial.directions(F,op);co,pred,nrow=initial.design(F,fs,op)
            geoargs=dict(centers=np.array([f.C for f in fs]),normals=np.array([f.e for f in fs]),
                         tangents=np.array([f.v for f in fs]),radii=np.array([f.r for f in fs]),time_window=[l,t,r])
            np.savez_compressed(out/f'new-early-physical-proposal-{j}-{it}.npz',coeff=co,**geoargs)
            taken=False
            for rate in op['rates']:
                nxt=geo.step(F,fs,co,rate)
                m=measure(nxt)
                if m[:,0].max()>old[:,0].max()-op['decrease'] or np.any(m[:,0]>old[:,0]+op['per_layout_curvature_room']) or np.any(m[:,1]>old[:,1]+op['metric_room']):
                    continue
                b=balls(nxt,hard,op['radius'])
                if np.any(b>np.maximum(chord,0)+op['ball_room']):continue
                F=nxt;old=m;chord=b;taken=True;accepted+=1
                np.savez_compressed(out/f'accepted-early-physical-focal-field-{j}-{it}.npz',coeff=rate*co,**geoargs)
                emit('step',j=j,it=it,amplitude=rate,curvature_metric=m.tolist(),balls=b.tolist(),directions=len(fs),rows=nrow,pred=pred)
                break
            if not taken:break
        x=np.concatenate([g['x'] for g in grids]);u=np.concatenate([g['u'] for g in grids])
        np.savez_compressed(out/f'early-repaired-true-two-jets-{j}.npz',x=x,u=u,layout_cut=limits,W=geo.jets(F),
                            N=F['N'],II=F['II'],G=F['G'],K=F['K'],reference_G=G)
        emit('return',j=j,t=t,actual_accepted=accepted,curvature_metric=old.tolist(),balls=chord.tolist())
    emit('complete',new_g=False,continuous_focal_bound_certified=False)

if __name__=='__main__':main()
