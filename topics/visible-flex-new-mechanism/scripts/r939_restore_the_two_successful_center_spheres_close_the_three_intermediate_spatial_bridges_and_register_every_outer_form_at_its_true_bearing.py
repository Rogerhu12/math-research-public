"""Recover the two endpoint geometries, build the three intervening center supports and register the physical outer surfaces."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import RectBivariateSpline
import r939_build_five_physical_polar_spheres_from_their_two_true_inner_center_collars_and_measure_the_actual_outer_metric as parent
import r939_pull_the_actual_rolling_center_surface_to_physical_height_and_position_bearing_while_preserving_both_original_open_material_collars as outer
import r939_register_a_complete_spatial_metric_to_a_fixed_induced_metric_by_positive_sparse_two_dimensional_spline_flows as flow
turn=outer.turn
cm=turn.cm

class Mix:
    def __init__(self,a,b,w):
        self.a=a;self.b=b;self.w=w;self.p=a.p
    def support(self,z,u):
        if self.w==1:return self.b.support(z,u)
        return (1-self.w)*self.a.support(z,u)+self.w*self.b.support(z,u)

def grids(p,nr,na,shift):
    t=np.unique(np.r_[0.,1.,(np.arange(nr)+shift)/nr,np.arange(1,28)/1800,1-np.arange(1,28)/1800])
    a=np.unique(np.r_[np.arange(4)*np.pi/2,2*np.pi*(np.arange(na)+.61*shift)/na])
    z,u=np.meshgrid(p.lo+t*(p.hi-p.lo),a,indexing='ij');return z.ravel(),u.ravel()

def stats(H,z,u,r,hard=None):
    speed=H[1]/np.hypot(1.,H[1]);vz=H[2]/np.hypot(1.,H[1])**3
    out=dict(rho=float(H[5].min()),support=float(H[0].min()),turn=float(vz.max()),lower_turn=float(vz.min()),order=float((1-2*r*vz).min()))
    j=np.argmax(vz);i=np.argmin(H[5]);out['turn_location']=[z[j],u[j]];out['rho_location']=[z[i],u[i]]
    if min(out['rho'],out['support'])<=0:return out
    F=cm.center.outer(H,z,u,r)
    out.update(D=float(2*np.linalg.norm(F['X'],axis=1).max()),width=float(abs(F['X'][:,1]).max()),k=float(abs(F['K']).max()))
    if hard is not None:out['cloud']=parent.old.geometry_cloud(hard,F)
    return out

def loss(s,i,r):
    if min(s['rho'],s['support'])<=0:
        return 2e3+100*max(-s['rho'],-s['support'])
    return (20*max(0,s['turn']-1/(2*r)+.012)+5*max(0.,s['D']-3.596)+
            5*(i==0)*max(0,s['width']-.558)+.04*max(0,min(s['k'],500)-1/r)+.008*max(0,s['turn']))

class Interpolated:
    def __init__(self,w,grid):
        nx,na=grid;x=np.unique(np.r_[np.linspace(0,1,nx+1),np.arange(1,18)/850,1-np.arange(1,18)/850])
        u=np.arange(na)*2*np.pi/na;X,U=np.meshgrid(x,u,indexing='ij')
        a=w.field(X.ravel(),U.ravel())[:,12:16].reshape(len(x),na,2,2);L=np.linalg.cholesky(a)
        S=np.stack((np.log(L[:,:,0,0]),L[:,:,1,0],np.log(L[:,:,1,1])),axis=2)
        U=np.r_[u[-3:]-2*np.pi,u,u[:3]+2*np.pi];self.S=[RectBivariateSpline(x,U,np.c_[v[:,-3:],v,v[:,:3]],kx=3,ky=3) for v in S.transpose(2,0,1)]
    def __call__(self,x,u):
        a,b,c=[v.ev(x,u%(2*np.pi)) for v in self.S];a=np.exp(a);c=np.exp(c)
        return np.stack((a*a,a*b,a*b,b*b+c*c),axis=1).reshape(-1,2,2)

def physical_metric(w,layers,x,u):
    J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy()
    for f in reversed(layers):
        x,u,b=f.read(x,u);J=J@b
    d=w.field(x,u);I=d[:,12:16].reshape(-1,2,2);g=J@I@J.transpose(0,2,1)
    return g,d,J

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['cruise'];started=time.perf_counter_ns()
    book=dict(status='started',construction=[],registration=[],held=[],errors=[])
    def emit(k,d):print('TRUE_OUTER_BEARING',k,json.dumps(d,default=parent.old.convert,allow_nan=False),flush=True)
    def save():
        q=out/'now.json';q.write_text(json.dumps(book,default=parent.old.convert,allow_nan=False)+'\n');q.replace(out/'summary.json')
    def archive(name,**kw):
        p=out/name;np.savez_compressed(p,**kw)
        with p.open('rb') as f:return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    worlds=[];clouds=[];valid=[]
    for i,meta in enumerate(cfg['hard_inputs']):
        with np.load(folder/meta['name']) as d:
            p=cm.center.Pair(d,i/4);orig=turn.Original(p,cfg['centers'],np.load(folder/cfg['parent_states'][i])['controls'])
            hd=parent.hard_points(type('Source',(),dict(p=p,r=p.r))(),d)
        data=[grids(p,*g) for g in opt['geometry_grid']];old=[orig.support(z,u) for z,u in data];baseline=[stats(H,z,u,p.r) for H,(z,u) in zip(old,data)]
        trials=[];record=dict(index=i,time=i/4,old=baseline,proposals=trials)
        def cost(a):return max(loss(v,i,p.r) for v in a)
        best=(cost(baseline),orig,'archived',baseline)
        if i not in (0,4):
            for j,m in enumerate(opt['widths']):
                try:
                    candidate=turn.Cruise(p,opt,m);new=[candidate.support(z,u) for z,u in data]
                    tests=[]
                    for weight in opt['weights']:
                        v=[stats(a+weight*(b-a),z,u,p.r) for a,b,(z,u) in zip(old,new,data)]
                        score=cost(v);tests.append(dict(weight=weight,loss=score,geometry=v))
                        if score<best[0]:
                            best=(score,Mix(orig,candidate,weight),[j,weight],v)
                    trials.append(dict(widths=m,fields=candidate.data,tests=tests))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                    trials.append(dict(widths=m,error=str(e)))
        _,world,mode,est=best;wins=world.b if isinstance(world,Mix) else None
        if wins is not None:
            record['generated']=archive(f'true-normal-cruise-{i}.npz',breaks=wins.curve.x,bernstein=wins.curve.c,frequencies=wins.m,mode=mode,widths=wins.mode)
        record.update(selected=mode,actual=est)
        book['construction'].append(record);emit('construction',record);save()
        worlds.append(outer.Outer(world));clouds.append(hd);valid.append(all(v['order']>.001 and v['rho']>.0001 for v in est))
    XI,UI=parent.old.layout(*opt['registration_grid'])
    layers=[[] for _ in worlds];ref=None
    for i,w in enumerate(worlds):
        if not valid[i]:
            continue
        try:
            m=Interpolated(w,opt['seed_grid']);I,_,_=physical_metric(w,[],XI,UI)
            if i==0:ref=I
            if ref is None:raise ArithmeticError('First physical reference unavailable')
            ranked=np.max(abs(flow.spectral(ref,I)[2]),axis=1);hot=np.argsort(ranked)[-170:]
            hot=np.unique(np.r_[hot,np.arange(0,len(XI),max(1,len(XI)//220))]);xh=XI[hot];uh=UI[hot];g0=ref[hot]
            rec=dict(time=i/4,start=flow.measure(ref,I),field_interpolation=float(abs(flow.spectral(I,m(XI,UI))[2]).max()),steps=[])
            if i:
                for j in range(opt['registration_steps']):
                    f,_,direction=flow.direction(m,layers[i],ref,XI,UI,*opt['field_size'],opt['flow'])
                    orig=f.c.copy();actual=flow.measure(g0,physical_metric(w,layers[i],xh,uh)[0]);attempts=[];best=None
                    base=actual['sup_log']+actual['rms_log']
                    for a in opt['registration_rates']:
                        f.c=a*orig
                        z=flow.measure(g0,physical_metric(w,layers[i]+[f],xh,uh)[0]);q=z['sup_log']+z['rms_log']
                        attempts.append(dict(rate=a,measure=z))
                        if q<base-1e-5 and (best is None or q<best[0]):best=(q,a)
                    row=dict(direction=direction,before=actual,attempts=attempts,selected=None if best is None else best[1]);rec['steps'].append(row)
                    if best is None:break
                    f.c=best[1]*orig;layers[i].append(f)
                    row['saved']=archive(f'positive-outer-material-{i}-{j}.npz',coefficients=f.c,grid=opt['field_size'])
            book['registration'].append(rec);emit('registration',rec);save()
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            rec=dict(phase=i/4,stage='registration',error=str(e));book['errors'].append(rec);emit('error',rec);save()
    for layout,l in enumerate(opt['held']):
        x,u=parent.old.layout(*l);G=None
        for i,(w,hh) in enumerate(zip(worlds,clouds)):
            z,ph=grids(w.p,*opt['held_geometry'][layout]);B=w.w.support(z,ph);rec=dict(time=i/4,layout=layout,geometry=stats(B,z,ph,w.r,hh))
            if rec['geometry']['order']>0 and rec['geometry']['rho']>0 and valid[i]:
                try:
                    g,d,J=physical_metric(w,layers[i],x,u)
                    if i==0:G=g
                    if G is not None:rec['metric']=flow.measure(G,g)
                    rec['field']=archive(f'registered-physical-bearing-{layout}-{i}.npz',x=x,u=u,native=d,chart=J,g=g,I0=G if G is not None else np.zeros((0,2,2)))
                    near=(x==0)|(x==1);turnu=u[near]+i*np.pi/8;side=x[near];delta=0.;dp=0.
                    for s in (0,1):
                        on=side==s;uu=turnu[on]
                        W=w.p.raw.right.intrinsic(0*uu,uu) if s else w.p.raw.left.raw(0*uu+w.p.lower_material,uu)
                        V=d[near][on];delta=max(delta,np.max(abs(V[:,:3]-W[0])))
                        dp=max(dp,np.max(abs(V[:,6:9]-1.18*W[1])),np.max(abs(V[:,9:12]-W[2])))
                    rec['true_rim']=[delta,dp]
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:rec['registration_error']=str(e)
            rec['spatial']=archive(f'center-normal-geometry-{layout}-{i}.npz',Z=z,phi=ph,center_support=B)
            book['held'].append(rec);emit('held',rec);save()
    book.update(status='completed',inner_ns=time.perf_counter_ns()-started);save();emit('complete',dict(inner_ns=book['inner_ns']))

if __name__=='__main__':main()
