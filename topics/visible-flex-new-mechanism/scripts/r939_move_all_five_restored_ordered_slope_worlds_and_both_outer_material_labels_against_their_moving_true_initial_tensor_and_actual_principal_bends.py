"""Move the saved real outer parallels and register them to their moving initial induced metric."""
import hashlib,json,sys,time,traceback
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
import r939_read_the_actual_outer_rolling_surface_directly_at_degenerate_center_sections_and_register_every_regular_outer_bearing as direct
import r939_register_actual_outer_material_points_close_to_both_true_open_rims_by_a_graded_clamped_cubic_angular_field as graded

joint=direct.coupled;entry=joint.entry;compare=entry.compare;bearing=entry.bearing;flow=entry.flow
PER=2*np.pi

class CenterChart:
    def __init__(self,w):self.w=w;self.p=w.p;self.r=w.p.r
    def eval(self,x,u,second=False):
        p=self.p;w=self.w
        c=p.chart(x,u+p.t*np.pi/2);z,phi=c[:,0];J=c[:,1:].transpose(2,1,0)
        H=w.support(z,phi);F=direct.actual(H,z,phi,p.r)
        F.update(frame=J@F['T'],chart=J,H=H,Z=z,phi=phi)
        if second:
            col=[]
            for k,eps in ((0,2e-6),(1,2e-5)):
                plus=self.eval(x+(eps if k==0 else 0),u+(eps if k==1 else 0))
                minus=self.eval(x-(eps if k==0 else 0),u-(eps if k==1 else 0))
                col.append((plus['frame']-minus['frame'])/(2*eps))
            F['acc']=np.stack(col,axis=2)
        return F
    def center_material_tangents(self,f,x,u):
        q,alpha,Jm=f.read(x,u);F=self.eval(q,alpha,True)
        w=self.w;h,p,k,hp,b,rho=F['H'];a=np.hypot(1,p);r=self.r;z=F['Z'];phi=F['phi']
        A=np.zeros((6,len(x),w.delta.size));inside=(z>w.p.lo)&(z<w.p.hi)
        A[:,inside]=w.variation(z[inside],phi[inside]);dp=A[1]
        dt=A[2]/a[:,None]**3-(3*k*p/a**5)[:,None]*dp
        db=A[4]/a[:,None]**3-(3*b*p/a**5)[:,None]*dp
        n=np.c_[np.cos(phi),np.sin(phi),0*phi];e=np.c_[-n[:,1],n[:,0],n[:,2]]
        v=n*p[:,None];v[:,2]=1
        def mul(A,B):return A[:,:,None]*B[:,None,:]
        t=mul(n,F['outer_z_order'][:,None]*dp)-r*mul(v,dt)+mul(e,A[4])
        ucol=mul(e,A[5]-(r*p/a**3)[:,None]*dp)-r*mul(v,db)-r*mul(n,(b/a**3)[:,None]*dp)
        shape=np.einsum('nij,njkd->nikd',Jm@F['chart'],np.stack((t,ucol),axis=1))
        T=Jm@F['frame'];F.update(shape=shape,T=T,I=T@T.transpose(0,2,1),Jm=Jm)
        return F

def scalar_forms(H,r):
    p,k,b,rho=H[1],H[2],H[4],H[5];a=(1+p*p)**.5
    E=1-r*k/a**3;y=r*b/a**3;m=rho+r/a
    G=np.stack((E**2*a*a+b*b,-E*y*a*a+b*m,y*y*a*a+m*m))
    A=np.stack((-k*E/a,b*(1-E)/a,m/a+y*b/a))
    return G,A

def bend_rows(w,settings,derivative=True):
    z,u=compare.angular_grid(w,*settings['bend_grid'])
    seams=w.p.lo+w.width*np.r_[0,.18,.26,.38,.51,.69,.83,.95,1.]
    caps=w.p.hi-w.width*np.r_[0,.18,.26,.38,.51,.69,.83,.95,1.]
    extra,angle=np.meshgrid(np.r_[seams,caps],np.linspace(0,np.pi/2,59),indexing='ij')
    z=np.r_[z,extra.ravel()];u=np.r_[u,angle.ravel()]
    H=w.support(z,u);F=direct.actual(H,z,u,w.p.r);av=abs(F['K'])
    ix=np.argsort(-av.max(axis=1));kept=[];bins=set()
    for j in ix:
        key=(int((z[j]-w.p.lo)*170),int((u[j]%(np.pi/2+.000001))*32))
        if key not in bins:kept.append(j);bins.add(key)
        if len(kept)>=settings['hot_sites']:break
    ids=np.array(kept);K=av[ids].max(axis=1)
    C=F['center'];D=F['oriented_area'];U=F['upper_turn']
    summary=dict(peak=float(K[0]),site=[z[ids[0]],u[ids[0]]],E=float(F['outer_z_order'].min()),density=float(D.min()),
                 turn=float(U.max()),rho=float(H[5].min()),diameter=2*np.linalg.norm(F['X'],axis=1).max(),width=float(abs(F['X'][:,1]).max()))
    if not derivative:return summary
    active=[v for v in ids if w.p.lo<z[v]<w.p.hi and av[v].max()>settings['bending_target']]
    if not active:return np.zeros(0),np.zeros((0,w.delta.size)),summary
    ids=np.asarray(active);jet=H[:,ids];V=np.asarray(w.variation(z[ids],u[ids]));g,A=scalar_forms(jet,w.p.r)
    G=np.stack((g[0],g[1],g[1],g[2]),axis=-1).reshape(-1,2,2)
    B=np.stack((A[0],A[1],A[1],A[2]),axis=-1).reshape(-1,2,2)
    inv=np.linalg.inv(np.linalg.cholesky(G))
    vals,Q=np.linalg.eigh(inv@B@inv.transpose(0,2,1));iy=np.arange(len(ids));branch=abs(vals).argmax(axis=1)
    ray=(inv.transpose(0,2,1)@Q)[iy,:,branch];values=vals[iy,branch]
    delta=scalar_forms(jet[:,:,None]+1j*1e-28*V,w.p.r)
    dg,dA=(v.imag/1e-28 for v in delta);weights=np.stack((ray[:,0]**2,2*ray[:,0]*ray[:,1],ray[:,1]**2))
    jac=np.einsum('ij,ijk->jk',weights,dA-dg*values[None,:,None])*np.sign(values)[:,None]
    wt=settings['bend_weight']*np.sqrt(settings['work'][0]*settings['work'][1]/len(ids))
    return wt*(abs(values)-settings['bending_target']),wt*jac,summary

def choose_charts(ws,fs,x,u):
    charts=[];errors=[]
    for i,(w,f) in enumerate(zip(ws,fs)):
        try:
            s=direct.Outer(w);bearing.material(s,f,x,u);charts.append(s)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:errors.append([i,str(e)])
    if errors:return [CenterChart(w) for w in ws],errors
    return charts,errors

def metric(ss,fs,x,u):
    base=None;rows=[]
    for s,f in zip(ss,fs):
        I=bearing.material(s,f,x,u)['g'];base=I if base is None else base
        rows.append(flow.measure(base,I))
    return rows

def score(metric_rows,geom,settings):
    cost=max(v['sup_log'] for v in metric_rows)+2*np.mean([v['rms_log'] for v in metric_rows])
    peaks=[max(0.,np.log(max(1.,v['peak']/settings['bending_target']))) for v in geom]
    return float(cost+settings['geometry_weight']*(max(peaks)+np.mean(peaks))
                 +20*max(0.,-.001-min(v['density'] for v in geom)))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    oldopt=cfg['bounded_slopes'];op=cfg['updated'];book={'rows':[]};started=time.perf_counter()
    def emit(key,row):
        book['rows'].append(dict(kind=key,**row));s=json.dumps(book,default=compare.old.convert,allow_nan=False)
        (out/'summary.tmp').write_text(s);(out/'summary.tmp').replace(out/'summary.json')
        print('OUTER_CAPACITY_AND_GEOMETRY',key,json.dumps(row,default=compare.old.convert,allow_nan=False),flush=True)
    ws=[];fs=[];cloud=[]
    for i,(inp,profile) in enumerate(zip(cfg['hard_inputs'],op['saved'])):
        with np.load(folder/inp['name']) as m:
            p=entry.broad.Pair(entry.broad.hard.NativeShoulder(m),i/4,dict(oldopt,cap=oldopt['cap_schedules'][5]))
            X,N,Y,M,_=entry.broad.hard_checks(p,m['hardX'],m['hardN']);cloud.append(SimpleNamespace(hardX=np.r_[X,Y],hardN=np.r_[N,M]))
        w=entry.spatial.Corrected(p,oldopt);f0=flow.Field(*oldopt['flow_size'])
        with np.load(folder/profile) as m:
            w.coeff=m['coeff'];w.angular_knots=m['angular_knots'];w.raw_breaks=m['radial_breaks']
            w.normal_controls=m['normal_controls'];w.mix=m['mix'];w.delta=m['repair'];w.extra=m['extra'];f0.c=m['material']
            if not np.array_equal(w.rk,m['repair_knots']) or not np.array_equal(w.ac,m['repair_modes']):raise ValueError('Frozen control layout changed')
        w.ready();ws.append(w);fs.append(graded.GradedField(f0,op['knots'],op['angular']))
    def save():
        for i,(w,f) in enumerate(zip(ws,fs)):
            entry.save(out,i,w,f.previous)
            np.savez_compressed(out/f'fine-material-{i}.npz',c=f.c,knots=op['knots'],angular=op['angular'])
    save()
    x,u=compare.old.layout(*op['work'])
    ss,errors=choose_charts(ws,fs,x[::12],u[::12])
    emit('restored',dict(files=op['saved'],charts=type(ss[0]).__name__,outer_failures=errors,
          parent_file_sha256=[hashlib.sha256((folder/v).read_bytes()).hexdigest() for v in op['saved']],seconds=time.perf_counter()-started))
    def take():
        return [bend_rows(w,op,False) for w in ws]
    for it in range(op['iterations']):
        try:
            ms=metric(ss,fs,x,u);g=take();before=score(ms,g,op)
            ds,dl,report=joint.step(ss,fs,x,u,dict(op,bends=lambda w:bend_rows(w,op)[:2]))
            orig=[w.delta.copy() for w in ws];labs=[f.c.copy() for f in fs]
            norm=max(np.max(abs(v)) for v in ds);scale=min(1.,op['max_coefficient']/max(norm,1e-12))
            def assign(a):
                for w,f,d,l,c,v in zip(ws,fs,ds,dl,orig,labs):
                    w.delta=c+a*scale*d;f.c=v+a*scale*l
            choice=(before,0.);trials=[]
            for rate in op['rates']:
                assign(rate);bound=max(f.norm_bound() for f in fs);row=dict(rate=rate,material_bound=bound)
                try:
                    if bound>=op['jacobian_limit']:raise ArithmeticError('Global material Jacobian enclosure')
                    gg=take()
                    if min(v['density'] for v in gg)<=0 and min(v['density'] for v in gg)<min(v['density'] for v in g)-2e-6:
                        raise ArithmeticError('Actual outer orientation worsened')
                    mm=metric(ss,fs,x,u);val=score(mm,gg,op);row.update(merit=val,metrics=mm,geometry=gg)
                    if val<choice[0]-1e-7:choice=val,rate
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['error']=str(e)
                trials.append(row)
            assign(choice[1]);save()
            emit('joint_step',dict(iteration=it,reference_and_others=ms,geometry=g,score=before,
                 proposal=report,scale=scale,trials=trials,rate=choice[1]))
            if not choice[1]:break
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            emit('joint_domain',dict(iteration=it,error=str(e),trace=traceback.format_exc(limit=2)));break
    for l,layout in enumerate(op['held']):
        x,u=compare.old.layout(*layout);G=None;Gc=None
        for i,(w,s,f) in enumerate(zip(ws,ss,fs)):
            row=dict(time=i/4,layout=l)
            z,phi=compare.angular_grid(w,*op['held_geometry'][l]);Y=direct.actual(w.support(z,phi),z,phi,w.p.r)
            row['physical']=bend_rows(w,dict(op,bend_grid=op['held_geometry'][l]),False)
            row['hard_and_rolling_balls']=compare.old.geometry_cloud(cloud[i],Y)
            row['area']=compare.footprint(w,*op['area_held'][l]);row['axes']=compare.mirrors(w,7+2*l)
            for tag,obj in [('center',CenterChart(w)),('active',s)]:
                try:
                    F=bearing.material(obj,f,x,u);I=F['g']
                    if i==0:
                        if tag=='center':Gc=I
                        else:G=I
                    ref=Gc if tag=='center' else G
                    if ref is not None:row[tag]=flow.measure(ref,I)
                    np.savez_compressed(out/f'{tag}-material-{l}-{i}.npz',x=x,u=u,X=F['X'],N=F['N'],I=I,T=F['T'],K=F['K'],Z=F['Z'],phi=F['phi'])
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row[tag+'_error']=str(e)
            emit('held',row)
        if all((out/f'active-material-{l}-{i}.npz').exists() for i in (0,4)):
            paths=[compare.paths.load_graph(out/f'active-material-{l}-{i}.npz',op['r'],op['neighbors']) for i in (0,4)]
            for i in (0,1):emit('hard_paths',dict(layout=l,source=i,witnesses=compare.paths.compare(paths[i],paths[1-i],op['r'])))
    emit('complete',dict(seconds=time.perf_counter()-started,files=[dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))

if __name__=='__main__':main()
