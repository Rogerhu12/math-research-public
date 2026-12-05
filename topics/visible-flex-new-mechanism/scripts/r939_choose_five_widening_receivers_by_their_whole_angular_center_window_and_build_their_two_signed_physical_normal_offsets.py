"""Choose one actual common receiving-height and yaw schedule using the full angular center-bow test at five times."""
import argparse,hashlib,json,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r939_enclose_the_whole_initial_center_spindle_by_its_exact_highest_radius_at_the_true_physical_cut as sphere
import r939_fit_a_parabolic_rolling_center_between_true_horizontal_sections_and_round_both_negative_slope_jumps_in_physical_height as par
import r939_recover_the_outer_parallel_and_its_exact_material_two_jet_by_two_bracketed_physical_inversions_with_local_convergence as rec
P=par.donor;old=P.baseline;w=P.world

def rot(X,a):
    c=np.cos(a);s=np.sin(a);return np.stack((c*X[...,0]-s*X[...,1],s*X[...,0]+c*X[...,1],X[...,2]),axis=-1)

class Raised:
    def __init__(self,D,dz=0.,yaw=0.):self.D=D;self.dz=dz;self.yaw=yaw;self.cache={}
    def section(self,z,u):
        z,u=np.broadcast_arrays(z,u);use=(len(z)>1 and np.ptp(z)<1e-13)
        key=(round(float(z[0]-self.dz),12),u.shape,u.tobytes()) if use else None
        if use and key in self.cache:return self.cache[key]
        ans=self.D.section(z-self.dz,u-self.yaw)
        if use and len(self.cache)<36:self.cache[key]=ans
        return ans
class Material:
    def __init__(self,body,yaw):self.body=body;self.yaw=yaw;self.wide=body.wide;self.sp=Raised(body.sp,0.,yaw)
    def chart(self,x,u):
        z,t=self.body.chart(x,u);s=np.clip((x-.03)/.94,0,1);inside=(x>.03)&(x<.97);a=self.yaw
        value=a*s**3*(10+s*(-15+6*s));first=np.where(inside,30*a*s*s*(1-s)**2/.94,0.)
        second=np.where(inside,60*a*s*(1-s)*(1-2*s)/.94**2,0.)
        return z,t+w.g.Jet(value,first,0.,second,0.,0.)

class Surface(rec.Bridge):
    def __init__(self,bow,eps,width,L,R,material,r):
        self.round=par.Rounded(bow,eps,width,10)
        self.B=SimpleNamespace(z0=bow.z0-width,z1=bow.z1+width,span=bow.z1-bow.z0+2*width)
        self.body=material;self.left=L;self.right=R;self.r=r
    def center(self,z,t):return self.round.section(z,t)

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());q=cfg['parabolic_centers']
    a.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='testing the simultaneous five physical poses',worlds=[])
    def write():doc.update(elapsed_ns=time.perf_counter_ns()-start);(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**kw):
        f=a.out/name;np.savez_compressed(f,**kw);d=f.read_bytes()
        return dict(name=name,bytes=len(d),sha256=hashlib.sha256(d).hexdigest())
    try:
        ref=cfg['native']['samples'];f=a.input/'native'/ref['name'];raw=f.read_bytes()
        assert len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256']
        with np.load(f,allow_pickle=False) as z:data=dict(z)
        r=.2997;L=1.68;eps,width=q['rounding']
        wide=P.ExtendedWide(data,cfg['shifted']['ring']);left=Raised(P.ports.Donor(wide,False,r))
        lo=q['native_center_top']+width+.002;times=cfg['velocity_motion']['times'];spec=[]
        doc['directed_initial_cap']=sphere.bound('1.10','.69','1.30','.2997','.83',str(width));write()
        for t in times:
            b=w.Body(wide,t,L);right=P.SpindleCenter(b.sp,r)
            hi=b.H-b.S*b.h+(b.S*b.h-r)*np.cos(b.q/b.h)-width-.002
            spec.append((t,b,right,hi))
        catalog=[];cache={};winners=[]
        for rise in q['heights']:
            for swing in q['angles']:
                key=[];values=[]
                for i,(t,b,right,hi) in enumerate(spec):
                    m=w.previous.parent.smooth(t);dz=rise*m;yaw=swing*np.sin(np.pi*t)**2
                    kk=(i,round(dz,12),round(yaw,12));key.append(kk)
                    if kk not in cache:
                        D=Raised(right,dz,yaw);base,info=par.fit(left,D,lo,hi+dz,r,q['controls'],q['work_angles'],q['held_angles'],half_turn=True)
                        cache[kk]=(base,info,D)
                    _,a0,_=cache[kk];values.append(min(a0.get('independent_slacks',[a0['pointwise_window']])))
                row=dict(rise=rise,swing=swing,slacks=values,minimum=min(values))
                catalog.append(row);winners.append((min(values),sum(v>0 for v in values),sum(values),key,row))
        _,_,_,keys,chosen=max(winners,key=lambda v:v[:3]);doc.update(catalog=catalog,selected=chosen);write()
        G0={}
        for i,((t,b,rawright,hi0),kk) in enumerate(zip(spec,keys)):
            bow,stats,D=cache[kk];dz,yaw=kk[1:];hi=hi0+dz
            item=dict(time=t,real_pole=b.H+dz,yaw=yaw,centers=[lo,hi],angular_screen=stats,layouts=[]);doc['worlds'].append(item);write()
            if bow is None or min(stats['independent_slacks'])<=0:
                item['status']='This physical angular window fails';write();continue
            try:
                b.H+=dz;d=w.previous.donor;b.cap.cp=d.source.Cap([b.S,b.H,b.q,b.h,0,1],[0.,0.,0.],[0.,0.,0.,0.],d.Identity(),0.,0.,0.)
                b.sp=w.Spindle(b.S,b.h,b.H,b.q);m=Material(b,yaw);sur=Surface(bow,eps,width,left,D,m,r)
                u=np.linspace(.0003,np.pi-.0002,113)
                z=np.unique(np.r_[np.linspace(lo-width,hi+width,53),lo+eps*np.linspace(-1.3,1.3,27),hi+eps*np.linspace(-1.3,1.3,27),
                                  lo+width*np.linspace(-.99,.99,17),hi+width*np.linspace(-.99,.99,17)])
                zz,tt=np.meshgrid(z,u,indexing='ij');Z=zz.ravel();T=tt.ravel();A=sur.center(Z,T);v=A[2]/np.hypot(1.,A[1])**3
                X,N,_,k,_,_,_=old.geom(A,Z,T,r,np.broadcast_to(np.eye(2),(len(Z),2,2)))
                item.update(controls=save(f'parabolic-angular-bow-{i}.npz',c=bow.c,cuts=[lo,hi],yaw=yaw,rise=dz),
                            center_grid=dict(max_qz=float(v.max()),min_radius=float(A[5].min()),true_outer_peak=float(abs(k).max()),min_out_height=float(1-r*v.max())))
                write()
                if min(1-r*v.max(),A[5].min())<=0:
                    item['status']='Rounded center loses the outer height or horizontal convexity';write();continue
                hx,hn=old.earlier.cloud(wide,b,data);up=hx[:,2]>.4;hx[up]=rot(hx[up],yaw);hn[up]=rot(hn[up],yaw)
                cz=hx[:,2]-r*hn[:,2];bel=(cz<=lo-width)|(cz>=hi+width);hard=hx[bel],hn[bel]
                for j,(nx,nu) in enumerate(q['layouts']):
                    xx,uu=np.meshgrid(np.unique(np.r_[np.linspace(0,1,nx),.009,.024,.968,.988]),2*np.pi*(np.arange(nu)+.17+.13*j)/nu,indexing='ij')
                    W,astro=sur.field(xx,uu);G=old.earlier.gram(W)
                    if i==0:G0[j]=G
                    Z0=wide.raw(np.full(nu,wide.ta),uu[0]+b.beta);Z1=rot(b.cap.upper(np.full(nu,L),uu[0],L),yaw)
                    sc=np.array([1,L,1,L*L,L,1])[:,None,None];err=[abs(W[:,i0]-V*sc).max(axis=(1,2)).tolist() for i0,V in ((0,Z0),(-1,Z1))]
                    obs=old.earlier.old.earlier.energy.metrics(W,hard,r)
                    item['layouts'].append(dict(dims=xx.shape,metrics=obs,relative=old.earlier.relative(G0[j],W) if j in G0 else None,
                                 hard_six=err,coordinate_check=astro,field=save(f'rolled-parabolic-world-{i}-{j}.npz',W=W,x=xx,u=uu,G=G)));write()
                item['status']='Measured actual outer material grids'
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:item['issue']=repr(e)
            write()
        doc.update(status='complete',scope='One material-waist and moving-spindle schedule, with an actual full-azimuth rolling-center bow when its measured three strict margins permit. The screens are finite numerical, the geometric criterion itself is continuous.');write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise
if __name__=='__main__':main()
