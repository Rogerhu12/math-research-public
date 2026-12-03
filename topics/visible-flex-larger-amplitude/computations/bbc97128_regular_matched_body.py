"""Solve a complete C2 world sphere against a new cap-compatible frozen rotational metric."""
import argparse
import json
from pathlib import Path
import numpy as np
from bbc97128_cap_order_three import LayerRaw,Profile,product
from bbc97128_cap_layer_audit import layer_audit
from bbc97128_regular_material_seed import whole_start
from bbc97128_matched_waist import Model as Base,MatchedRaw,audit as original_audit,REF,sha,six
from bbc97128_matched_waist_core import make_recipe
from bbc97128_fixed_clock import FixedBridge,frozen
from bbc97128_sparse_free import optimize
from bbc97128_weak_cylindrical import CurvedRaw,SLOTS

class GuardBridge(FixedBridge):
    def build(self,x,jac=False):
        base=super().build(x,jac);data,_=self.fields(x);S,V=data[1:3];e,r=self.target
        w=np.linalg.norm(V,axis=0);N=np.cross(S.T,V.T).T;area=np.linalg.norm(N,axis=0);N/=np.maximum(area,1e-14)
        def d(i,P):return np.column_stack([P[c,:,None]*self.b[c][i] for c in range(3)])
        guide=getattr(self,'angle_speed_guide',1.)
        gaps=[.55*guide-w/r,.52*guide-area/(np.sqrt(e)*r)]
        if not jac:return np.concatenate((base,8*np.maximum(gaps,0.).ravel()))
        blocks=[-d(2,V/np.maximum(w,1e-14))/r,
                -(d(1,np.cross(V.T,N.T).T)+d(2,np.cross(N.T,S.T).T))/(np.sqrt(e)*r)]
        for A,q in zip(blocks,gaps):A*=8*(q>0)[:,None]
        return np.vstack([base,*blocks])
class Model(Base):
    def __init__(self,ref,recipe,K,J,peak=.007):
        super().__init__(ref,recipe,K,J,peak)
        self.reference=Profile(ref,512);self.nu=8*K;self.u=2*np.pi*np.arange(self.nu)/self.nu
        self.active=np.arange(self.nu//4+1);self.w=np.full(len(self.active),2.);self.w[[0,-1]]=np.sqrt(2)
        self.grid=np.unique(np.r_[self.grid,np.arange(1,10*J//5+1)/(10*J),
                                  1-self.reference.h*np.geomspace(.003,1,21)/ref.l])
        self.settings.update(cw=1.,kr=3.84)
        self.pidx=next(ids[-1] for c,k,A,p,ids in self.rows if c==k==0)
    def ring(self,t,opts):
        b,ids=super().ring(t,opts);h=self.reference.h;d=self.l*(1-t)
        if 0<d<min(self.reference.local,self.l/self.j):
            b.base,g=self.reference.local_base(t,self.u,0.)
            rad=-self.B(1.,3)/self.l**3;mats=[[],[],[]];groups=[[],[],[]]
            for c,k,A,p,idx in self.rows:
                H=np.zeros((6,self.nu));fn=np.sin if c==1 else np.cos
                for slot,n in [(0,0),(2,1),(5,2)]:H[slot]=k**n*fn(k*self.u+n*np.pi/2)
                unit=product(g,H);b.base[:,c]+=unit*(rad@p)
                v=rad@A;act=np.flatnonzero((v!=0)|(idx==self.pidx))
                col=unit[:,:,None]*v[act];pole=np.flatnonzero(idx[act]==self.pidx)
                if len(pole):col[0,:,pole[0]]+=1.
                mats[c].append(col);groups[c].extend(idx[act])
            b.b=[np.concatenate(group,axis=2) for group in mats]
            ids=np.concatenate([np.asarray(group,dtype=np.intp) for group in groups]);b.nc=list(map(len,groups))
            b.OM=[np.zeros(n) for n in b.nc];b.proj=[a[0] for a in b.b];b.basedisp=b.base[0]
        elif 0<d<h:
            g=self.reference.weight(t,self.u);Y=self.reference.world(t,self.u,0.)
            b.base=Y+product(g[:,None,:],b.base-Y)
            groups=list(np.split(ids,np.cumsum(b.nc)[:-1]));found=np.flatnonzero(groups[0]==self.pidx)
            if len(found):j=found[0]
            else:
                j=len(groups[0]);groups[0]=np.r_[groups[0],self.pidx]
                b.b[0]=np.concatenate((b.b[0],np.zeros((6,self.nu,1))),axis=2)
            b.b=[product(g[:,:,None],a) for a in b.b]
            # The physical axial position of the pole is the same free coefficient as in the true cap.
            b.b[0][:,:,j]-=g;b.b[0][0,:,j]+=1.
            ids=np.concatenate(groups);b.nc=[len(x) for x in groups];b.OM=[np.zeros(n) for n in b.nc]
            b.proj=[x[0] for x in b.b];b.basedisp=b.base[0]
        f=GuardBridge();f.__dict__.update(vars(b));return f,ids
    def write(self,z,path):
        super().write(z,path);p=Path(path);d=json.loads(p.read_text())
        d['cubic_cap_metric']=dict(reference=REF,width='original-cap-radius',profile='6x2-8x3+3x4',
                                     world_layer='rim-curvature-and-radial-square',clock='normalized-latitude-arclength')
        p.write_text(json.dumps(d,separators=(',',':'))+'\n')

def new_raw(path,ref):
    raw=MatchedRaw(path,ref)
    if raw.d.get('cubic_cap_metric',{}).get('reference')!=REF:raise ValueError('wrong whole-world recipe')
    return LayerRaw(raw,Profile(ref,1024))
def metric(raw,ref,per,nu,profile_type=Profile):
    t=np.unique(np.r_[np.linspace(0,1,per*raw.j+1),np.linspace(0,.2,12*raw.j//5+1),
                      1-np.linspace(0,raw.endcap.width,49)/raw.l,1-ref.rho*np.geomspace(.002,1,19)/raw.l])
    u=np.arange(nu)*2*np.pi/nu;S=raw.at(t,u,1,0)/raw.l;V=raw.at(t,u,0,1);SV=raw.at(t,u,1,1)/raw.l
    P=profile_type(ref,2*nu);lo=profile_type(ref,nu);worst=-1.;comp=np.zeros(3);changes=np.zeros(2);area=speed=1e20
    for i,q in enumerate(t):
        z=np.array(P.at(q));changes=np.maximum(changes,abs(np.array(lo.at(q))/z-1));e,r=z
        a,b,c=frozen(S[:,i],V[:,i],SV[:,i],z);comp=np.maximum(comp,np.max(abs(np.stack((a,b,c))),axis=1))
        val=abs((a+c)/2)+np.hypot((a-c)/2,b);j=val.argmax()
        if val[j]>worst:worst=val[j];station=[q,u[j],a[j],b[j],c[j]]
        speed=min(speed,np.min(np.linalg.norm(V[:,i],axis=0))/r)
        area=min(area,np.min(np.linalg.norm(np.cross(S[:,i].T,V[:,i].T),axis=1))/(r*np.sqrt(e)))
    return dict(cubic_fixed_spectral=float(worst),cubic_fixed_ABC=comp.tolist(),peak=list(map(float,station)),reference_grid_change=changes.tolist(),
                minimum_speed_over_target=float(speed),minimum_area_over_target=float(area))
def full_audit(raw,ref,per,nu,profile_type=Profile):
    new=metric(raw,ref,per,nu,profile_type);g=original_audit(raw,ref,per,nu,False)
    for k in ['fixed_spectral','fixed_ABC','fixed_peak_at','reference_grid_change','target_angles']:g.pop(k)
    return dict(**new,world_geometry=g)
def model_check(model,z,raw):
    x=model.xp+model.T@z;v=np.zeros(6)
    for d in [raw.l*(1-np.nextafter(1.,0.)),1e-11,1e-8,.0001,.004,.017,.055,model.reference.h*1.003]:
        t=1-d/raw.l;b,ids=model.ring(t,model.settings);F,_=b.fields(x[ids])
        for j,(a,e) in enumerate(SLOTS):v[j]=max(v[j],np.max(abs(F[j]-raw.at([t],model.u,a,e)[:,0]/raw.l**a)))
    if max(v)>2e-6:raise ArithmeticError('independent six jet implementations disagree '+str(v))
    return v.tolist()
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['seed','solve','audit']);p.add_argument('reference')
    p.add_argument('source_or_out');p.add_argument('out',nargs='?');p.add_argument('--k',type=int,default=26);p.add_argument('--j',type=int,default=30)
    p.add_argument('--waist-source');p.add_argument('--steps',type=int,default=65);p.add_argument('--per',type=int,default=7);p.add_argument('--nu',type=int,default=208);d=p.parse_args()
    if sha(d.reference)!=REF:raise ValueError('incorrect original wide metric')
    ref=CurvedRaw(d.reference)
    if d.mode=='audit':
        src=new_raw(d.source_or_out,ref);print(json.dumps(dict(**full_audit(src,ref,d.per,d.nu),directed_cap=layer_audit(src,ref))),flush=True);return
    if d.mode=='seed':
        if d.waist_source:
            if sha(d.waist_source)!='430caa66c8e2ac87374761e6a92057226b2a013f832a8460c17f147775d07aea':raise ValueError('incorrect actual matched waist seed')
            recipe=MatchedRaw(d.waist_source,ref).recipe
        else:recipe=make_recipe(ref,REF)
        model=Model(ref,recipe,d.k,d.j);z,ck=whole_start(model,ref);model.write(z,d.source_or_out)
        current=new_raw(d.source_or_out,ref)
        print(json.dumps(dict(belt=ck,actual_model_world_six=model_check(model,z,current),directed_cap=layer_audit(current,ref),result=full_audit(current,ref,d.per,d.nu))),flush=True)
        return
    if not d.out:raise ValueError('output required')
    src=new_raw(d.source_or_out,ref);model=Model(ref,src.recipe,d.k,d.j);z=model.start(src.raw)
    model.write(z,d.out);original=new_raw(d.out,ref);check=six(original,src)
    if max(check['whole'])>1e-7:raise ArithmeticError('non-nested starting fields')
    print(json.dumps(dict(restart_six=check['whole'],actual_model_world_six=model_check(model,z,original))),flush=True)
    out=Path(d.out);bestpath=out.with_name(out.stem+'-best.json');bestpath.write_bytes(out.read_bytes());best=np.inf;old=model.write
    def save(x,path):
        nonlocal best
        old(x,path);r=new_raw(path,ref);g=full_audit(r,ref,5,176);a=g['world_geometry']
        # The recorded selection penalizes defect, folds, and actual curvature on independent stations.
        score=g['cubic_fixed_spectral']+.012*max(0,a['kappa_times_sample_D']-10)+max(0,.35-g['minimum_area_over_target'])
        if score<best:best=score;bestpath.write_bytes(Path(path).read_bytes())
        print(json.dumps(dict(score=float(score),fixed=g['cubic_fixed_spectral'],kappaD=a['kappa_times_sample_D'],
                              material_over_D=a['waist_ratio_sample'],min_area=g['minimum_area_over_target'])),flush=True)
    save(z,d.out);model.write=save;optimize(model,z,d.steps,d.out)
    for f in [out,bestpath]:print(json.dumps(dict(checkpoint=f.name,result=full_audit(new_raw(f,ref),ref,d.per,d.nu))),flush=True)
if __name__=='__main__':main()
