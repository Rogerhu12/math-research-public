"""Change the true space-curve torsion using a full shifted-shape winding atlas of its parabolic mouth."""
from pathlib import Path
import json,sys,hashlib
import numpy as np
from scipy.integrate import solve_ivp
from r940_develop_nonplanar_beta_waists_with_exact_protected_circular_arcs_and_central_gluing import curve,fields,seven
from r940_seek_a_nonconstant_negative_profile_on_the_unchanged_swept_beta_waist_with_the_polar_height_constraint import diff

def cross(a,b):return a.real*b.imag-a.imag*b.real

def winding_atlas(z):
    # Period-one polygon, including both angular meshes of each shifted difference.
    n=len(z);e=np.roll(z,-1)-z
    wind=int(np.rint(np.angle(np.roll(e,-1)*np.conj(e)).sum()/(2*np.pi)))
    events=[];parallel=0
    for i,ei in enumerate(e):
        jj=np.arange(i+2,n-(i==0))
        if not len(jj):continue
        d=z[jj]-z[i];ej=e[jj]
        mask=(np.maximum(0,ei.real)>=np.minimum(d.real,d.real+ej.real))&(np.minimum(0,ei.real)<=np.maximum(d.real,d.real+ej.real))
        mask&=(np.maximum(0,ei.imag)>=np.minimum(d.imag,d.imag+ej.imag))&(np.minimum(0,ei.imag)<=np.maximum(d.imag,d.imag+ej.imag))
        jj=jj[mask];d=d[mask];ej=ej[mask];det=cross(ei,ej)
        ok=abs(det)>1e-13*abs(ei*ej);parallel+=int(np.sum(~ok))
        r=cross(d[ok],ej[ok])/det[ok];v=cross(d[ok],ei)/det[ok]
        for j,rr,vv,kk in zip(jj[ok],r,v,det[ok]):
            if 1e-11<rr<1-1e-11 and 1e-11<vv<1-1e-11:
                a=(int(j)+vv-i-rr)/n;sg=1 if kk>0 else -1
                events.append((a,sg) if a<.5 else (1-a,-sg))
    def sample(a):
        raw=np.arange(n);sa=a*n;j=int(np.floor(sa));w=sa-j
        za=z-(1-w)*np.roll(z,-j)-w*np.roll(z,-j-1)
        zb=w*np.roll(z,1)+(1-w)*z-np.roll(z,-j)
        poly=np.stack([zb,za],axis=1).ravel()
        d=np.roll(poly,-1)-poly
        f=np.clip(-np.real(poly*np.conj(d))/np.maximum(1e-90,abs(d)**2),0,1)
        return int(np.rint(np.angle(np.roll(poly,-1)*np.conj(poly)).sum()/(2*np.pi))),float(np.min(abs(poly+f*d)))
    intervals=[];start=0.;prior=wind
    for end,step in sorted(events)+[(.5,0)]:
        if end-start>2e-8:
            # Direct readings on the open intervals, and the jump formula as an independent check.
            w,gap=sample((start+end)/2);intervals.append([float(start),float(end),int(w),gap,int(prior)])
        prior+=step;start=end
    bad=[v for v in intervals if v[2]>-2]
    return dict(rotation=wind,events=len(events),parallel_boxes=parallel,bad_intervals=len(bad),
                bad_width=sum(v[1]-v[0] for v in bad),largest_bad_gap=max([v[3] for v in bad]+[0]),
                jump_disagreements=sum(v[2]!=v[4] for v in intervals),half=sample(.5),intervals=intervals)

def prepare(seed,n,orders):
    base=dict(seed,scale=1.,terms=[[j,seed['scale']*a,p] for j,a,p in seed['terms']])
    ini,obs=curve(base);z0,per=ini(n);modes=[]
    for j in orders:
        for ph in (0.,np.pi/2):
            _,u=curve(dict(seed,terms=[[j,1.,ph]],scale=None,torsion=.2))
            modes.append([j,u['scale'],ph])
    def trial(v):
        return dict(base,id=1000+base['id'],terms=base['terms']+[[j,float(a*v[i]),ph] for i,(j,a,ph) in enumerate(modes)])
    h=.002;cols=[]
    for i in range(len(modes)):
        v=np.eye(len(modes))[i]
        xp=curve(trial(h*v))[0](n)[0][:,:2];xm=curve(trial(-h*v))[0](n)[0][:,:2]
        cols.append((xp-xm)/(2*h))
    return z0[:,:2],np.stack(cols,axis=-1),trial,per

def tangent(seed,n,orders,prepare_curve=prepare,limits=None):
    v,D,trial,per=prepare_curve(seed,n,orders);d0,dm,d1,L=seed['radial'];width=1/131072
    def value(t):
        x=t/L;e=lambda y:y**3*(10+y*(-15+6*y))
        d=d0+(dm-d0)*e(2*x) if x<=.5 else dm+(d1-dm)*e(min(1,2*x-1))
        return d*d*(1-min(1,max(0,(t-L)/width))**2)
    sc=solve_ivp(lambda s,v:[v[1],value(s)*v[0]],(0,L+width),[1.,0.],method='DOP853',rtol=5e-13,atol=3e-14,max_step=.005,dense_output=True)
    def rhs(t,v,D):
        J,Jp=sc.sol(t);beta=Jp/J;k,m=v.T;q=(m*m-value(t))/k;dk,dd=D[:,0],D[:,1]
        dq=(2*m[:,None]*dd-q[:,None]*dk)/k[:,None]
        der=diff(np.stack([m,q],axis=1),per/n)/J
        dder=diff(np.stack([dd,dq],axis=1),per/n)/J
        return der+beta*np.stack([q-k,-2*m],axis=1),dder+beta*np.stack([dq-dk,-2*dd],axis=1)
    t=0.;next_sample=0.
    def append_limit(t,v,D):
        k,m=v.T;q=(m*m-value(t))/k
        dk,dm=D[:,0],D[:,1];dn=(2*m[:,None]*dm-q[:,None]*dk)/k[:,None]
        angle=.5*np.arctan2(2*m,k-q);cc,ss=np.cos(angle),np.sin(angle)
        ea=k*cc*cc+q*ss*ss+2*m*cc*ss;eb=k*ss*ss+q*cc*cc-2*m*cc*ss
        da=cc[:,None]**2*dk+ss[:,None]**2*dn+2*(cc*ss)[:,None]*dm
        db=ss[:,None]**2*dk+cc[:,None]**2*dn-2*(cc*ss)[:,None]*dm
        for vel,dvel in ((ea,da),(-eb,-db)):
            limits.append((.296*dvel[::4],.972-.296*vel[::4]))
    for end in (L,L+width):
        while t<end-1e-14:
            if limits is not None and t>=next_sample:
                append_limit(t,v,D);next_sample=t+L/14
            dt=min(end-t,.67*per/n*sc.sol(t)[0]/np.max((abs(v[:,1])+np.sqrt(value(t)))/v[:,0]),.007)
            f,a=rhs(t,v,D);g,b=rhs(t+dt/2,v+dt*f/2,D+dt*a/2)
            h,c=rhs(t+dt/2,v+dt*g/2,D+dt*b/2);j,d=rhs(t+dt,v+dt*h,D+dt*c)
            v=v+dt*(f+2*g+2*h+j)/6;D=D+dt*(a+2*b+2*c+d)/6;t+=dt
    if limits is not None:append_limit(t,v,D)
    return v[:,0]+1j*v[:,1],D[:,0]+1j*D[:,1],trial

def select(z,D,trial,cfg):
    # Never assume that a half-period test suffices. Compare a wide common bank, then enumerate polygon crossings.
    n=len(z);orders=np.unique(np.r_[np.linspace(1,n/2,58).astype(int),np.arange(int(.35*n),int(.48*n),2)])
    ix=np.arange(n)[None,:];jj=(ix+orders[:,None])%n
    rng=np.random.default_rng(383051);zero=np.zeros(D.shape[1]);samples=[(0.,zero)]
    def score(v):
        b=z+D@v;w=b[ix]-b[jj];m=abs(w).min(axis=1)
        angles=np.angle(np.roll(w,-1,axis=1)*np.conj(w));wind=np.rint(angles.sum(axis=1)/(2*np.pi))
        bad=wind>np.where(orders==n//2,-3,-2)
        return float(np.sum(bad*np.minimum(.06,m))+.003*np.sum(bad & (m>.0002))-.0005*min(.012,m[-1])+.001*np.dot(v,v))
    samples[0]=(score(zero),zero)
    for scale,num in zip(cfg['sizes'],cfg['samples']):
        parents=[v for _,v in samples[:10]];cloud=[]
        for i in range(num):
            v=np.clip(parents[i%len(parents)]+rng.normal(0,scale,D.shape[1]),-1.25,1.25)
            cloud.append((score(v),v))
        pool=sorted(samples+cloud,key=lambda v:v[0]);samples=[]
        for a in pool:
            if not any(np.linalg.norm(a[1]-b[1])<.14 for b in samples):
                samples.append(a)
                if len(samples)>=32:break
    qualified=[]
    for sc,v in samples:
        at=winding_atlas(z+D@v);qualified.append((at['bad_width']+2*at['largest_bad_gap']+.1*(at['half'][0]>-3)+sc*.12,trial(v),v,at))
    return sorted(qualified,key=lambda e:e[0])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    saved=np.load(f);seed=json.loads(str(saved['fixed_seed']));original=winding_atlas((saved['k']+1j*saved['m'])[::4])
    b,D,trial=tangent(seed,cfg['n'],cfg['orders']);checks=[]
    for v in select(b,D,trial,cfg)[:cfg['shortlist']]:
        _,seed2,d,a=v
        rec,z=fields(seed2,cfg['middle'],{})
        if z is None:continue
        at=winding_atlas(z['k']+1j*z['m']);checks.append((rec,z,at,a))
    def score(v):
        r,_,a,_=v
        return (a['bad_width']+3*a['largest_bad_gap']+.1*(a['half'][0]>-3)+3*max(0,r['focal']-.99)
                +3*max(0,r['actual_rim_focal']-.99)+3*max(0,.01-r['exposure'])+max(0,.015+r['minimum_y']))
    rec,_,_,_=min(checks,key=score)
    new,z=fields(rec['seed'],cfg['fine'],{});atlas=winding_atlas(z['k']+1j*z['m']);new['pole']=seven(z,new['radius'])
    file=out/'torsion_updated_true_space_waist_and_complete_beta_mouth.npz'
    np.savez_compressed(file,**z,fixed_seed=json.dumps(rec['seed']),material_witness=new['material_witness'])
    new['member']=hashlib.sha256(file.read_bytes()).hexdigest()
    (out/'all_new_torsion_steps_and_chord_indices.json').write_text(json.dumps(dict(original=original,middle=[dict(world=r,actual=a,linear=t) for r,_,a,t in checks],final=new,final_indices=atlas)))
    concise=lambda a:{k:v for k,v in a.items() if k!='intervals'}
    print(json.dumps(dict(original=concise(original),middle=[[r['focal'],a['bad_width'],a['largest_bad_gap'],a['half']] for r,z,a,t in checks],fine=new,atlas=concise(atlas))),flush=True)
if __name__=='__main__':main()
