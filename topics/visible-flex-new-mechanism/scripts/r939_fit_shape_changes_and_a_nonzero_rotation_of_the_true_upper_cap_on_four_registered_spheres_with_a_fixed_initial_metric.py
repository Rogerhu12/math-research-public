"""Change the actual polar pose and the entire physical bridge on previously registered spheres."""
import json,hashlib,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r939_optimize_full_two_dimensional_material_tensors_on_five_unchanged_area_shaped_bridges_by_globally_positive_spline_compositions as parent
import r939_apply_a_genuine_height_dependent_rotation_and_linear_horizontal_deformation_to_the_registered_spindle_sphere_with_all_cartesian_derivatives as phys

def loadfield(p):
    with np.load(p) as m:return {k:m[k] for k in ('X','T','acc','N','x','u','reference_I')}

def subset(F,idx):
    return {k:v[idx] for k,v in F.items()}
def pick(r,x,u,count):
    order=np.argsort(-r);seen=set();ans=[]
    for i in order:
        key=(int(x[i]*100),int((u[i]%(2*np.pi))*12))
        if key in seen:continue
        seen.add(key);ans.append(i)
        if len(ans)==count:break
    return ans

def norm(G,Y):
    L=np.linalg.inv(np.linalg.cholesky(G));H=L@Y['I']@L.transpose(0,2,1);V=np.linalg.eigvalsh(H)
    delta=V-1.;return np.max(abs(delta),axis=1),delta

def reads(F,Y):
    err,d=norm(F['reference_I'],Y);bends=abs(Y['K']).max(axis=1);i=err.argmax();j=bends.argmax()
    return dict(gram=err[i],metric_site=[F['x'][i],F['u'][i]],eigenvalues=d[i]+1.,
                peak=bends[j],bend_site=[F['x'][j],F['u'][j]],D_cloud=2*np.linalg.norm(Y['X'],axis=1).max(),
                max_move=np.linalg.norm(Y['X']-F['X'],axis=1).max())

def optimize(F,tab,region,c,phase,opt):
    Y=phys.move(F,tab,c,phase);base=reads(F,Y);err,ds=norm(F['reference_I'],Y);mag=abs(Y['K']).max(axis=1)
    keep=np.unique(np.r_[pick(err,F['x'],F['u'],230),pick(mag,F['x'],F['u'],150),np.arange(0,len(err),max(1,len(err)//330))])
    f=subset(F,keep);tabs=(tab[0][:,keep],tab[1][:,keep]);y=subset(Y,keep)
    T=y['T'];G=y['I'];A=y['acc'];N=y['N'];II=-np.einsum('nijk,nk->nij',A,N)
    def eig(G,S):
        L=np.linalg.inv(np.linalg.cholesky(G));v,U=np.linalg.eigh(L@S@L.transpose(0,2,1))
        return v,L.transpose(0,2,1)@U
    mu,V=eig(f['reference_I'],G);k,Q=eig(G,II)
    dg=[];db=[];dr=[];e=2e-6
    for col in range(c.size):
        cp=c.copy();cp.flat[col]+=e;cm=c.copy();cm.flat[col]-=e
        a=phys.move(f,tabs,cp,phase);b=phys.move(f,tabs,cm,phase)
        dI=(a['I']-b['I'])/(2*e);dII=-(np.einsum('nijk,nk->nij',a['acc'],a['N'])-np.einsum('nijk,nk->nij',b['acc'],b['N']))/(2*e)
        dg.append(np.einsum('nir,nij,njr->nr',V,dI,V))
        db.append(np.einsum('nir,nij,njr->nr',Q,dII,Q)-k*np.einsum('nir,nij,njr->nr',Q,dI,Q))
        dr.append(np.einsum('ni,ni->n',y['X'],a['X']-b['X'])/(2*e*np.linalg.norm(y['X'],axis=1)))
    D=np.stack(dg,axis=-1);K=np.stack(db,axis=-1);R=np.stack(dr,axis=-1);rows=[];rhs=[]
    def add(X,b,weight):
        X=X.reshape(-1,c.size);rows.append(np.c_[X,np.full(len(X),weight)]);rhs.append(np.ravel(b))
    for sign in (1.,-1.):
        add(sign*D,-sign*(mu-1),-1.)
        cap=np.maximum(abs(k),opt['bend_target'])+opt['bend_margin']
        add(sign*K,cap-sign*k,0.)
    rr=np.linalg.norm(y['X'],axis=1);add(R,np.maximum(opt['spatial_radius'],rr)+.00025-rr,0.)
    bounds=np.broadcast_to(np.asarray(opt['control_bound']),c.shape).ravel()
    trust=np.broadcast_to(np.asarray(opt['trust'])*region,c.shape).ravel();flat=c.ravel()
    limits=np.c_[np.maximum(-bounds-flat,-trust),np.minimum(bounds-flat,trust)].tolist()
    lp=linprog(np.r_[np.zeros(c.size),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),bounds=limits+[(0,None)],method='highs')
    if not lp.success:return c,dict(input=base,message=lp.message,rate=0.,candidates=[])
    d=lp.x[:-1].reshape(c.shape);attempts=[];best=(float(base['gram']),0.,c)
    for rate in opt['rates']:
        trial=c+rate*d;mon,hor=HEIGHT.certificate(trial)
        if min(mon,hor)<=.12:attempts.append(dict(rate=rate,invertible=False));continue
        v=reads(F,phys.move(F,tab,trial,phase))
        good=(v['peak']<=max(base['peak'],opt['bend_target'])+.0009 and
              v['D_cloud']<=max(base['D_cloud'],2*opt['spatial_radius'])+.0008)
        attempts.append(dict(rate=rate,invertible=True,pass_geometry=bool(good),**v))
        if good and v['gram']<best[0]:best=(float(v['gram']),rate,trial)
    return best[2],dict(input=base,epigraph=lp.fun,rate=best[1],sites=len(keep),candidates=attempts)

def main():
    global HEIGHT
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    o=cfg['physical_yaw'];start=time.perf_counter();book={'rows':[]}
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));s=json.dumps(book,default=parent.scalar,allow_nan=False)
        (out/'summary.tmp').write_text(s);(out/'summary.tmp').replace(out/'summary.json')
        print('POLAR_YAW',k,json.dumps(row,default=parent.scalar,allow_nan=False),flush=True)
    bodies,definitions=parent.restore(cfg,src,emit);HEIGHT=phys.Height(o['lo'],o['hi'],o['knots'])
    with np.load(src/'five-frame-material-family.npz') as m:
        coeff=m['coeff'];reference=str(m['reference']);kn=m['knots'];na=int(m['angular']);bound=float(m['entry_bound'])
    controls=[];held_reference={};work_ref=None
    for i,body in enumerate(bodies):
        t=i/4;layers=[]
        if i:
            for co in coeff[i]:
                lay=parent.Layer(kn,na,bound);lay.c[:]=co;layers.append(lay)
        old=[loadfield(src/f'independent-{l}-{i}.npz') for l in (0,1)]
        F={k:np.concatenate([w[k] for w in old]) for k in old[0]};tab=HEIGHT.table(F['X'][:,2])
        c=np.zeros((HEIGHT.n,5));phase=o['cap_yaw']*np.sin(t*np.pi/2)
        baseline=reads(F,phys.move(F,tab,c,0.))
        unfit=reads(F,phys.move(F,tab,c,phase));emit('posed',dict(time=t,phase=phase,fixed_reference=reference,prior=baseline,actual=unfit))
        if i:
            for it in range(o['iterations']):
                c,row=optimize(F,tab,1. if it<4 else .65,c,phase,o)
                emit('physical_step',dict(time=t,iteration=it,**row))
                if row['rate']==0.:break
        controls.append(c);Y=phys.move(F,tab,c,phase)
        emit('selected',dict(time=t,controls=np.max(abs(c),axis=0),global_jacobian_bounds=HEIGHT.certificate(c),metrics=reads(F,Y)))
        np.savez_compressed(out/f'physical-yaw-{i}.npz',time=t,phase=phase,coeff=c,spline_knots=HEIGHT.knots,
                   fixed_reference=reference,parent_material=coeff[i],interval=[HEIGHT.lo,HEIGHT.hi])
        with np.load(src/cfg['hard_inputs'][i]['name']) as m:
            w=body.s.w
            h=parent.model.parent.hard_cloud(w.p,(m['hardX'],m['hardN']))
        hard=phys.hard_transform(h.hardX,h.hardN,HEIGHT,c,phase)
        for l,layout in enumerate(o['held']):
            x,u=parent.old.compare.old.layout(*layout);pieces=[]
            for j in range(0,len(x),1700):
                r=slice(j,j+1700);pieces.append(parent.compose(body,layers,x[r],u[r],True))
            f={k:np.concatenate([p[k] for p in pieces]) for k in ('X','T','acc','N')}
            if not i:held_reference[l]=f['T']@f['T'].transpose(0,2,1)
            f.update(x=x,u=u,reference_I=held_reference[l]);v=phys.move(f,HEIGHT.table(f['X'][:,2]),c,phase)
            report=reads(f,v);cloud=phys.cloud(v['X'],v['N'],hard,o['r']);oldcloud=phys.cloud(f['X'],f['N'],(h.hardX,h.hardN),o['r'])
            a=np.linalg.norm(np.cross(v['T'][:,0],v['T'][:,1]),axis=1);a0=np.linalg.norm(np.cross(f['T'][:,0],f['T'][:,1]),axis=1)
            # Both layouts use shifted uniform material cells and periodic angles. Record actual sample changes.
            eps=1e-7;z=f['X'][:,2];lo=HEIGHT.lo;hi=HEIGHT.hi
            heldhard={'low_count':int((z<=lo).sum()),'high_count':int((z>=hi).sum())}
            for name,mask,ang in [('low',z<=lo,0.),('high',z>=hi,phase)]:
                rr=phys.rot(np.full(mask.sum(),ang))
                if mask.any():
                    for key,key0 in [('X','X'),('T','T'),('acc','acc')]:
                        srcfield=f[key0][mask].copy();srcfield[...,:2]=phys.apply(rr,srcfield[...,:2])
                        heldhard[name+'_'+key]=np.max(abs(srcfield-v[key][mask]))
            emit('independent',dict(time=t,index=l,layout=layout,prior=reads(f,phys.move(f,HEIGHT.table(z),np.zeros_like(c),0.)),
                 selected=report,cloud=cloud,prior_cloud=oldcloud,mean_area_density_change=float(np.mean(a-a0)),hard_collar=heldhard))
            np.savez_compressed(out/f'posed-whole-layout-{i}-{l}.npz',x=x,u=u,reference_I=held_reference[l],base_X=f['X'],**v)
    np.savez_compressed(out/'five-rotated-polar-worlds.npz',controls=controls,knots=HEIGHT.knots,
                        phase_schedule=o['cap_yaw'],heights=[HEIGHT.lo,HEIGHT.hi],material=coeff,reference=reference)
    emit('complete',dict(seconds=time.perf_counter()-start,files=[dict(name=p.name,bytes=p.stat().st_size,
          sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
