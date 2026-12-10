"""Correct the half-shift response with signed physical supports or true initial torsion."""
from pathlib import Path
import hashlib,sys,json
import numpy as np
from scipy.special import betainc
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from scipy.optimize import linprog
from r940_change_the_spatial_beta_torsion_with_a_full_shifted_curvature_winding_atlas import tangent,prepare,winding_atlas
from r940_develop_nonplanar_beta_waists_with_exact_protected_circular_arcs_and_central_gluing import fields,exposure,seven
from r940_seek_a_nonconstant_negative_profile_on_the_unchanged_swept_beta_waist_with_the_polar_height_constraint import solve

def planecurve(seed):
    th=np.linspace(0,2*np.pi,32769);co,si=np.cos(th),np.sin(th);i=(len(th)-1)//4
    b=np.clip((np.arcsin(abs(co))-.205)/.04,0,1)
    ff=1+(betainc(55,5,si*si)-1)*b**4*(35+b*(-84+b*(70-20*b)))
    I=lambda f:cumulative_simpson(f,x=th,initial=0)
    amp=.8845/I(ff*(si-co))[i];rho=.315+amp*ff
    x0=I(-rho*si);x0-=x0[i];y0=I(rho*co)
    x=np.remainder(th+np.pi/2,np.pi)-np.pi/2
    span=1.34-.84;v=np.clip((1.34-abs(x))/span,0,1)
    chi=betainc(6,6,v);dchi=-np.sign(x)*2772*v**5*(1-v)**5/span
    ddchi=13860*v**4*(1-v)**4*(1-2*v)/span**2
    f=np.zeros_like(x);f1=f.copy();f2=f.copy()
    for j,a,ph in seed['terms']:
        sc=j*x+ph;f+=a*np.sin(sc);f1+=a*j*np.cos(sc);f2-=a*j*j*np.sin(sc)
    sg=np.sign(co);z=chi*f;dz=dchi*f+chi*f1;ddz=ddchi*f+2*dchi*f1+chi*f2
    scale=seed.get('scale')
    if scale is None:scale=.011/np.max(abs(z+ddz))
    z*=scale*sg;dz*=scale*sg;ddz*=scale*sg;rho+=z+ddz
    if rho.min()<.15:raise ValueError('curvature radius floor')
    X=x0+z*co-dz*si;Y=y0+z*si+dz*co;arc=I(rho);zero=np.zeros_like(X)
    data=np.stack([1/rho,zero,X,Y,zero,-si,co,zero,zero,zero,zero+1,co,si,zero],axis=1)
    data[-1]=data[0];f=CubicSpline(arc,data,axis=0,bc_type='periodic')
    pts=f(np.arange(4)*arc[-1]/4)[:,2:5];wit=.5*(np.linalg.norm(pts[0]-pts[2])-np.linalg.norm(pts[1]-pts[3]))
    return lambda n:(f(np.arange(n)*arc[-1]/n),arc[-1]),dict(scale=float(scale),waist_radius_min=float(rho.min()),material_witness=float(wit))

def prep_plane(seed,n,orders):
    base=dict(seed,terms=[],scale=1.);z0,P=planecurve(base)[0](n);modes=[]
    for j in orders:
        for ph in (0.,np.pi/2):
            _,meta=planecurve(dict(seed,terms=[[j,1.,ph]],scale=None))
            modes.append([j,meta['scale'],ph])
    def trial(v):
        return dict(base,kind='planar',terms=[[j,float(a*v[i]),ph] for i,(j,a,ph) in enumerate(modes)])
    cols=[]
    for i in range(len(modes)):
        e=np.eye(len(modes))[i]*.005
        xp=planecurve(trial(e))[0](n)[0][:,:2];xm=planecurve(trial(-e))[0](n)[0][:,:2]
        cols.append((xp-xm)/.01)
    return z0[:,:2],np.stack(cols,axis=-1),trial,P

def design(seed,n,kind,orders):
    limits=[];b,B,trial=tangent(seed,n,orders,prepare if kind=='torsion' else prep_plane,limits)
    b=(b+np.roll(b,n//2))/2;B=(B-np.roll(B,n//2,axis=0))/2
    bp=np.fft.ifft(1j*(np.fft.fftfreq(n)*n)*np.fft.fft(b));theta=2*np.pi*np.arange(n)/n
    mag=abs(bp);floor=.0001*np.max(mag)
    Z=2*B*np.conj(bp[:,None])/np.maximum(mag**2,floor**2)[:,None]
    G=np.vstack([r[0] for r in limits]);h=np.concatenate([r[1] for r in limits])
    A1=np.c_[G,np.zeros(len(G))];P=Z.shape[1];rows=[]
    for phase0 in np.arange(0,n//2,n//24):
        w=np.sin(theta-theta[phase0]);ix=(abs(w)>.001)&(mag>floor)
        for relax in (0,.002):
            pts=np.c_[(np.sign(w[ix]))[:,None]*Z.imag[ix],abs(w[ix])]
            positive=np.r_[-Z[phase0].real,1][None,:];eq=np.r_[Z[phase0].imag,0][None,:]
            aa=np.vstack([A1,pts,positive]);bb=np.r_[h,np.zeros(np.sum(ix))+relax,0.]
            result=linprog(np.r_[np.zeros(P),-1],A_ub=aa,b_ub=bb,A_eq=eq,b_eq=[0.],
                    bounds=[(-.75,.75)]*P+[(0,1)],method='highs')
            if result.success and result.x[-1]>1e-10:
                v=result.x[:-1];rows.append((float(result.x[-1]),trial(v),v,int(phase0),relax,'crossing'))
        for j in (1,3):
            target=np.exp(-1j*j*(theta-theta[phase0]));weight=mag/(mag+.02*np.max(mag))
            A=np.vstack([Z.real*weight[:,None],Z.imag*weight[:,None],np.eye(P)*.08])
            rhs=np.r_[target.real*weight,target.imag*weight,np.zeros(P)]
            v=np.linalg.lstsq(A,rhs,rcond=1e-9)[0];fac=min(.85/np.max(abs(v)),np.min(h/np.maximum(1e-12,G@v)),1)
            if fac>0:
                v*=fac;d=Z@v;mx=np.percentile(abs(d),85)
                tests=[np.rint(np.angle(np.roll(d-u,-1)*np.conj(d-u)).sum()/(2*np.pi)) for u in np.linspace(-mx,mx,61)]
                rows.append((float(.001/(1+sum(a>0 for a in tests))),trial(v),v,int(phase0),0.,'ellipse'))
    chosen=[]
    for mode in ('crossing','ellipse'):
        for row in sorted((v for v in rows if v[-1]==mode),key=lambda e:-e[0]):
            if not any(np.linalg.norm(row[2]-a[2])<.08 for a in chosen):chosen.append(row)
            if sum(a[-1]==mode for a in chosen)>=4:break
    return chosen,dict(kind=kind,positive_sign_LP_count=sum(a[-1]=='crossing' for a in rows),retained=len(chosen),min_speed=float(mag.min()),max_speed=float(mag.max()))

def actual(seed,n,cfg):
    if seed['kind']=='torsion':r,z=fields(seed,n,cfg)
    else:
        f,meta=planecurve(seed);r,z=solve(n,seed['radial'],cfg,initializer=f);r.update(meta);r['seed']=seed
        if z is not None:r['exposure']=exposure(z,.296)
    if z is not None:r['atlas']=winding_atlas(z['k']+1j*z['m'])
    return r,z

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    old=json.loads(str(np.load(f)['fixed_seed']));seed=dict(old,scale=1.,terms=[]);history=[];meta=[]
    for kind in ('torsion','planar'):
        seed['kind']=kind
        candidates,summary=design(seed,cfg['n'],kind,cfg['orders']);meta.append(summary)
        for margin,prop,coef,phase,relax,mode in candidates:
            for step in (.25,.67,1.):
                tr=dict(prop,kind=kind,terms=[[j,float(step*a),p] for j,a,p in prop['terms']])
                r,z=actual(tr,cfg['middle'],cfg)
                if z is not None:history.append(dict(world=r,margin=margin,phase=phase,step=step,relax=relax,mode=mode))
    def score(v):
        r=v['world'];a=r['atlas']
        return 30*max(0,r['focal']-.995)+25*max(0,r['actual_rim_focal']-.995)+8*max(0,.005-r['exposure'])+2*max(0,.012+r['minimum_y'])+a['bad_width']+2*a['largest_bad_gap']+.03*(a['half'][0]>-3)
    best=[]
    for kind in ('torsion','planar'):
        by=[v for v in history if v['world']['seed']['kind']==kind]
        if not by:continue
        cand=min(by,key=score);new,z=actual(cand['world']['seed'],cfg['fine'],cfg)
        new['pole']=seven(z,new['radius']);file=out/('actual-'+kind+'-half-shift-designed-beta-mouth.npz')
        np.savez_compressed(file,**z,fixed_seed=json.dumps(new['seed']),material_witness=new['material_witness'])
        new['member']=hashlib.sha256(file.read_bytes()).hexdigest();best.append(new)
    (out/'actual-half-shift-quotient-designs-and-all-complements.json').write_text(json.dumps(dict(meta=meta,history=history,final=best)))
    def concise(r):
        a=r['atlas'];return {k:r[k] for k in ('member','observed_diameter','material_witness','focal','actual_rim_focal','minimum_y','weighted_support','exposure','compatibility')}|{'kind':r['seed']['kind'],'atlas':{k:v for k,v in a.items() if k!='intervals'},'poles':len(r['pole'])}
    print(json.dumps(dict(meta=meta,true_trials=len(history),best=[concise(r) for r in best])),flush=True)
if __name__=='__main__':main()
