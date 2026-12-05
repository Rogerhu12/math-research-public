"""Construct five actual outer spheres from their center support; compare full original material tensors and normal balls."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r939_fit_positive_minkowski_sections_of_the_inner_parallel_body_under_a_single_upper_turning_bound as cm
import r939_vary_the_constant_height_support_and_both_material_coordinates_of_five_analytically_joined_polar_spheres as old

def grid(w,nr,na,shift):
    # Include every location where one of the two true open collars starts to release,
    # independently of the regularly shifted interior lattice.
    t=np.unique(np.r_[0,1,(np.arange(nr)+shift)/nr,np.arange(1,25)/800,1-np.arange(1,25)/800])
    ph=np.unique(np.r_[np.pi*np.arange(4)/2,2*np.pi*(np.arange(na)+.53*shift)/na])
    z,p=np.meshgrid(w.p.lo+t*(w.p.hi-w.p.lo),ph,indexing='ij');z,p=z.ravel(),p.ravel();H,B=w.table(z,p)
    return dict(Z=z,phi=p,H=H,B=B,J=np.broadcast_to(np.eye(2),(len(z),2,2)))

def measure(g,a):
    l=np.linalg.inv(np.linalg.cholesky(g))
    ev=np.linalg.eigvalsh(l@a@l.transpose(0,2,1));log=np.log(np.maximum(ev,1e-15))
    return dict(range=[ev.min(),ev.max()],gram=abs(ev-1).max(),rms_log=np.sqrt(np.mean(log**2)),sup_log=abs(log).max())

def geom(w,data,c,hh=None):
    F=w.read(data,c);X=F['X'];center=F['center'];a=dict(k=np.max(abs(F['K'])),turn=F['upper_turn'].max(),min_turn=F['upper_turn'].min(),
            double_height=F['double_z_order'].min(),single_height=F['outer_z_order'].min(),min_rho=F['H'][5].min(),
            min_center_support=F['H'][0].min(),D=2*np.linalg.norm(X,axis=1).max(),outer_half_width=abs(X[:,1]).max(),
            center_radius=np.linalg.norm(center,axis=1).max(),center_width=abs(center[:,1]).max())
    i=np.argmax(F['upper_turn']);a['peak']=[float(data['Z'][i]),float(data['phi'][i]),*F['H'][:,i].tolist()]
    if hh is not None:a['cloud']=old.geometry_cloud(hh,F)
    return a

def risk(g,i):
    return (3*max(0.,g['turn']-1.355)+7*max(0.,g['D']-3.595)+15*(i==0)*max(0.,g['outer_half_width']-.558)
            +.01*max(0.,min(g['k'],100.)-2.75))

def hard_points(w,data):
    X=data['hardX'];N=data['hardN'];live=(X[:,2]<.53)&(X[:,2]-w.r*N[:,2]<=w.p.lo)
    cap=w.p.raw.right;top=cap.H-w.r;z,p=np.meshgrid(np.linspace(w.p.hi,top-.0002,22),
        np.arange(190)*2*np.pi/190,indexing='ij');z,p=z.ravel(),p.ravel()
    B=w.p.right.section(z,p);F=cm.center.outer(B,z,p,w.r)
    return SimpleNamespace(hardX=np.r_[X[live],F['X'],[[0.,0.,cap.H]]],hardN=np.r_[N[live],F['N'],[[0.,0.,1.]]])

def boundary(w):
    u=2*np.pi*(np.arange(353)+.437)/353+w.t*np.pi/2
    stats=[]
    for side in (0,1):
        x=np.full_like(u,side)
        W=w.p.raw.right.intrinsic(0*x,u) if side else w.p.raw.left.raw(0*x+w.p.lower_material,u)
        H,_,_=cm.center.hard.horizontal(W);chart=w.p.chart(x,u);Z,phi=chart[:,0]
        CB,S=w.table(Z,phi);CB+=S@w.c;back,_,e=cm.center.offset.offset_data(CB,w.r)
        F=cm.center.outer(CB,Z,phi,w.r);T=chart[:,1:].transpose(2,1,0)@F['T']
        stats.append(dict(position=abs(F['X']-W[0]).max(),radial=abs(T[:,0]-1.18*W[1]).max(),
                          angular=abs(T[:,1]-W[2]).max(),support_six=np.max(abs(back-H),axis=1),outer_order=e.min()))
    return stats

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['centers'];started=time.perf_counter_ns();book=dict(status='started',geometry=[],updates=[],held=[],skipped=[])
    def file(name,**data):
        p=out/name;np.savez_compressed(p,**data)
        with p.open('rb') as stream:return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(stream,'sha256').hexdigest())
    def emit(k,v):print('TRUE_INNER_CENTERS',k,json.dumps(v,default=old.convert,allow_nan=False),flush=True)
    def write():
        p=out/'partial.json';p.write_text(json.dumps(book,default=old.convert,allow_nan=False)+'\n');p.replace(out/'summary.json')
    worlds=[];clouds=[];xs,us=old.layout(*opt['material']);MT=[];gg=[]
    for i,meta in enumerate(cfg['hard_inputs']):
        with np.load(folder/meta['name']) as d:
            pair=cm.center.Pair(d,i/4);w=cm.World(pair,opt);hh=hard_points(w,d)
        work=grid(w,*opt['working']);guard=grid(w,*opt['guard']);g0=[geom(w,v,w.c) for v in (work,guard)]
        choices=[];best=(max(risk(g,i) for g in g0),w.c.copy(),'base')
        for j in range(opt['geometry_sweeps']):
            c,lp=cm.solve(w,work,best[1],opt)
            if c is None:choices.append(dict(status=lp));break
            base=best[1].copy()
            rows=[]
            for rate in opt['amplitudes']:
                trial=base+rate*(c-base);g=[geom(w,v,trial) for v in (work,guard)];cost=max(risk(v,i) for v in g)
                rows.append(dict(rate=rate,score=cost,gates=g))
                if cost<best[0]-1e-9:best=cost,trial.copy(),[j,rate]
            choices.append(dict(sweep=j,LP=lp,trials=rows))
        w.c=best[1];B=boundary(w)
        rec=dict(time=w.t,donor=pair.anchor,initial=g0,choice=[best[0],best[2]],trials=choices,hard=B,
                 actual=[geom(w,v,w.c,hh) for v in (work,guard)],state=file(f'rolling-center-geometry-{i}.npz',controls=w.c,knots=w.knots,
                 angular=w.na,order=w.order,center_cuts=[pair.lo,pair.hi],shoulder_parameter=pair.lower_material))
        book['geometry'].append(rec);emit('geometry',rec);write()
        worlds.append(w);clouds.append(hh);MT.append(w.points(xs,us));gg.append((work,guard))
    # The common material tensor is the first of these actual outer surfaces.
    ref=worlds[0].read(MT[0])['g']
    for sweep in range(opt['metric_sweeps']):
        for i in range(1,len(worlds)):
            w=worlds[i];data=MT[i];base=w.c.copy()
            bmetric=measure(ref,w.read(data)['g']);bgeo=[geom(w,v,base) for v in gg[i]]
            cand,rec=cm.solve(w,gg[i][0],base,opt,(data,ref))
            trials=[];best=None
            if cand is not None:
                for a in opt['amplitudes']:
                    c=base+a*(cand-base);m=measure(ref,w.read(data,c)['g']);g=[geom(w,v,c) for v in gg[i]]
                    oldcost=bmetric['sup_log']+.4*bmetric['rms_log'];cost=m['sup_log']+.4*m['rms_log']
                    ok=cost<oldcost-2e-6 and all(risk(v,i)<=max(.005,risk(y,i)+.002) for v,y in zip(g,bgeo))
                    trials.append(dict(rate=a,metric=m,geometry=g,eligible=bool(ok)))
                    if ok and (best is None or cost<best[0]):best=(cost,c.copy(),a)
            if best:w.c=best[1]
            row=dict(sweep=sweep,time=w.t,base=bmetric,LP=rec,trials=trials,selected=None if best is None else best[2],
                     state=file(f'rolling-center-material-{sweep}-{i}.npz',controls=w.c))
            book['updates'].append(row);emit('update',row);write()
    del MT,gg
    for j,con in enumerate(opt['held']):
        x,u=old.layout(*con);G=None
        for i,(w,hh) in enumerate(zip(worlds,clouds)):
            data=w.points(x,u);f=w.read(data)
            if G is None:G=f['g'].copy()
            g=geom(w,grid(w,*opt['held_geom'][j]),w.c,hh)
            row=dict(time=w.t,layout=j,metric=measure(G,f['g']),physical=g,material_jac=np.linalg.det(data['J']).min(),hard=boundary(w),
                 field=file(f'outer-positive-center-world-{j}-{i}.npz',x=x,u=u,Z=data['Z'],phi=data['phi'],X=f['X'],N=f['N'],
                 tangents=data['J']@f['T'],metric=f['g'],I0=G,center=f['center'],support=f['H'],principal=f['K'],
                 double_height_order=f['double_z_order']))
            book['held'].append(row);emit('held',row);write()
    book.update(status='completed',inner_ns=time.perf_counter_ns()-started);write();emit('complete',dict(inner_ns=book['inner_ns']))

if __name__=='__main__':main()
