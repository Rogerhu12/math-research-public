"""Join an actual complete quartic Cauchy shoulder to the restored polar disk inside its former rim and evaluate the entire closed shape."""
from pathlib import Path
import ast,hashlib,json,math,sys
import numpy as np
from scipy.special import expit,hyp2f1
from actual_closed_waist import restored_gamma
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
from joined_material import member
from whole_ray_connector import Ring
from quartic_mass_shoulder import QuarticShoulder
from orthogonal_waist_sweep import Coefficients,sweep


def weight(t,a,b):
    if t<=a:return 0.,0.,0.
    if t>=b:return 1.,0.,0.
    x=(t-a)/(b-a)
    if x<.001:return 0.,0.,0.
    if x>.999:return 1.,0.,0.
    slope=.9
    g=slope*(1/(1-x)-1/x)
    d=slope*((1-x)**-2+x**-2)
    dd=2*slope*((1-x)**-3-x**-3)
    h=expit(g);k=h*(1-h)
    return h,k*d/(b-a),k*((1-2*h)*d*d+dd)/(b-a)**2


class OldWorld:
    def __init__(self,ring):
        self.ring=ring
        self.W=ring.W
        self.rlen=ring.L*(1-7*ring.c/15)
        self.cache={}
        self.raw_cache={}
        self.nodes,self.weights=leggauss(8)
    def coord(self,r):
        return self.ring.w+self.rlen*((1-r)+self.ring.c*(1-r)**2/2)
    def radius(self,t):
        y=(t-self.ring.w)/self.rlen
        g=np.sqrt(1+2*self.ring.c*y)
        return 1-2*y/(1+g),-1/(self.rlen*g),self.ring.c/(self.rlen**2*g**3)
    def position(self,r,u):
        # Each leaf is integrated from the fixed true rim in this original analytic material chart.
        # Closed-form position is used when provided by the restored world.
        if hasattr(self.W,'world_position'):return self.W.world_position(r,u)
        key=(len(u),u.tobytes())
        if key not in self.cache:
            knots=np.unique(np.r_[0.,self.W.breaks,1.])
            X=self.ring.chart(self.ring.w,u)[0]
            bank={1.:X}
            for a,b in zip(knots[-2::-1],knots[:0:-1]):
                F=sum(w*self.W.jets((a+b)/2+(b-a)*z/2,u)[0] for z,w in zip(self.nodes,self.weights))
                bank[float(a)]=bank[float(b)]-(b-a)*F/2
            self.cache[key]=(knots,bank)
        knots,values=self.cache[key]
        if r in values:return values[r]
        b=knots[np.searchsorted(knots,r)]
        F=sum(w*self.W.jets((b+r)/2+(b-r)*z/2,u)[0] for z,w in zip(self.nodes,self.weights))
        return values[float(b)]-(b-r)*F/2
    def raw(self,t,u):
        key=(float(t),len(u))
        if not np.allclose(u,2*np.pi*np.arange(len(u))/len(u),rtol=0,atol=2e-13):
            return self.evaluate_raw(t,u)
        if key not in self.raw_cache:
            self.raw_cache[key]=self.evaluate_raw(t,u)
        return self.raw_cache[key].copy()
    def evaluate_raw(self,t,u):
        if t<=self.ring.w:
            X,U,V,UU,UV,VV=self.ring.chart(t,u)
            return np.stack((X,U,-V,UU,-UV,VV))
        r,dr,dd=self.radius(t)
        E,H,EE,EH,HH=self.W.jets(r,u)
        return np.stack((self.position(r,u),r*H,dr*E,r*r*HH-r*E,dr*(r*EH+H),dr*dr*EE+dd*E))


class ModifiedCap:
    def __init__(self,sphere):
        self.sphere=sphere
        self.W=sphere.old.W
        cutoff=sphere.old.radius(sphere.end)[0]
        self.breaks=np.unique(np.r_[self.W.breaks,cutoff])
    def jets(self,r,u):
        t=self.sphere.old.coord(r)
        if t>=self.sphere.end:return self.W.jets(r,u)
        X,U,V,UU,UV,VV=self.sphere.raw(t,u)
        length=self.sphere.old.rlen
        tr=-length*(1+self.sphere.base.c*(1-r))
        trr=length*self.sphere.base.c
        E=V*tr;H=U/r
        return E,H,VV*tr**2+V*trr,(UV*tr-H)/r,(UU+r*E)/r**2


class CompleteWorld:
    def __init__(self,old,shoulder,begin,end,height_shift):
        self.old=old;self.base=old.ring;self.shoulder=shoulder
        self.begin=begin;self.end=end
        self.delta=np.array([0.,height_shift,0.])
        self.gfun=self.base.gfun;self.h=self.base.h;self.w=self.base.w;self.R=self.base.R
        self.W=ModifiedCap(self)
        self.cache={}
    def true_shoulder(self,t,u):
        tab=self.shoulder.array(t)
        n=len(self.shoulder.u)
        idx=np.mod(u,2*np.pi)*n/(2*np.pi)
        near=np.rint(idx).astype(int)%n
        if abs(idx-np.rint(idx)).max()<2e-9:return tab[:,near]
        return CubicSpline(np.r_[self.shoulder.u,2*np.pi],
              np.concatenate((tab,tab[:,:1]),axis=1),axis=1,bc_type='periodic')(np.mod(u,2*np.pi))
    def raw(self,t,u):
        if t<=self.begin:return self.true_shoulder(t,u)
        old=self.old.raw(t,u)
        old[0]+=self.delta
        if t>=self.end:return old
        new=self.true_shoulder(t,u)
        h,d,dd=weight(t,self.begin,self.end)
        gap=old-new
        F=new+h*gap
        F[2]+=d*gap[0]
        F[4]+=d*gap[1]
        F[5]+=2*d*gap[2]+dd*gap[0]
        return F
    def chart(self,v,u):
        W=self.raw(v,u).copy()
        W[2]*=-1;W[4]*=-1
        return W


def metrics(X,U,V,UU,UV,VV,sign,A,r):
    Q=np.cross(U,V);d=np.linalg.norm(Q,axis=1);N=sign*Q/d[:,None]
    g=np.stack(((U*U).sum(1),(U*V).sum(1),(V*V).sum(1)),axis=1)
    e,f,h=[(N*t).sum(1) for t in (UU,UV,VV)]
    K=(e*h-f*f)/d**2;tr=(e*g[:,2]-2*f*g[:,1]+h*g[:,0])/d**2
    k=(abs(tr)+np.sqrt(np.maximum(tr*tr-4*K,0)))/2
    S=(N*(X-r*N))@A
    return np.array([k.max(),2*np.linalg.norm(X,axis=1).max(),S.min(),d.min(),K.min(),K.max()]),d


def export_world(folder,name,C,parameters):
    z=C.saved_z
    l=z*hyp2f1(.25,.5,1.25,-C.lam**2*z**4/6)
    np.savez_compressed(folder/name,z=z,physical_l=l,material_angle=C.u,material_s=C.s,
                        period=C.wavelength,R=C.R,lambda_area=C.lam,waist_parameters=parameters,
                        six_u_z=C.rows,initial_gamma=C.initial[0],initial_unit_tangent=C.initial[1],
                        initial_physical_second=C.initial[2])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(inp/str(cfg['parent_archive']),cfg['parent_member'])) as f:data={k:f[k] for k in f}
    base=Ring(data,inp,4096);base.initialize_chart(inp)
    old=OldWorld(base)
    old.W.delta=data['new_ray_world_coefficients'].copy()
    sets=[]
    for ng,nw,nstep in ((2048,256,780),(4096,512,1560)):
        C=QuarticShoulder(base.gfun,base.R,base.h,ng,nw,nstep,.78)
        print('NEW_QUARTIC_AREA_LAW_ON_THE_GENUINE_COMPLETE_NONCONSTANT_WAIST',json.dumps(C.audit()),flush=True)
        sets.append(C)
    coarse,C=sets
    export_world(out,'nominal-waist-quartic-area-development-from-z-zero-through-078.npz',C,[0.,0.])
    for item in cfg.get('additional_waists',[]):
        file=member(inp/str(item['artifact']),item['primitive_member'])
        if hashlib.sha256(Path(file).read_bytes()).hexdigest()!=item['primitive_sha256']:raise ArithmeticError('primitive member SHA mismatch')
        source=Path(__file__).with_name('actual_local_world.py').read_text()
        node=next(z for z in ast.parse(source).body if isinstance(z,ast.ClassDef) and z.name=='ExactPrimitiveGamma')
        env=dict(np=np,math=math)
        exec(compile(ast.Module(body=[node],type_ignores=[]),'pinned_exact_primitive_class','exec'),env)
        gamma=env['ExactPrimitiveGamma'](file)
        actual=QuarticShoulder(gamma,gamma.period/(2*np.pi),item['height'],item['normal_grid'],item['world_grid'],item['steps'],item['zmax'],item['lambda'])
        export_world(out,item['member'],actual,item['parameters'])
        print('INDEPENDENT_SPECIFIED_ACTUAL_WAIST_WITHOUT_TRANSFERRING_THE_POLAR_CAP',json.dumps(dict(input=item,diagnostics=actual.audit())),flush=True)
    err=np.max(abs(coarse.rows-C.rows[:, :, ::2]),axis=(0,2,3)) if len(coarse.rows)==len(C.rows) else np.max(
        [np.max(abs(coarse.array(v)-C.array(v)[:,::2]),axis=(1,2)) for v in coarse.saved_z],axis=0)
    print('INDEPENDENT_GAUSS_MASS_GRIDS_WORLD_SIX_SLOT_MAXIMA',json.dumps(err.tolist()),flush=True)
    rad=.955;A=np.array(cfg['actual_support_diagonal'])
    candidates=[]
    u=2*np.pi*np.arange(128)/128
    rt=np.unique(np.r_[np.linspace(.0001,1.,120),old.W.breaks])
    rt=rt[(rt>0)&(rt<1)]
    # All candidates share the untouched interior. Use its correct translated geometry at each candidate.
    full={}
    for offset in (-.04,0.,.04):
        data0=[]
        for r in rt:
            t=old.coord(r)
            if t<.78:continue
            W0=old.raw(t,u);W0[0]+=np.array([0.,offset,0.])
            data0.append(metrics(*W0,-base.ori,A,rad)[0])
        full[offset]=data0
    for a,b in ((.43,.60),(.43,.68),(.43,.76),(.45,.78)):
        for offset in (-.04,0.,.04):
            S=CompleteWorld(old,C,a,b,offset)
            bank=list(full[offset]);values=[]
            grid=np.unique(np.r_[np.linspace(0,.78,101),a,b,.45,np.linspace(a,b,43)])
            for t in grid:
                W=S.raw(t,u)
                v,d=metrics(*W,-base.ori,A,rad);bank.append(v)
                # Fixed permitted material chart. Test invariance of the unit determinant shape independently of the area scale.
                U,V=W[1:3];Z=(U*U).sum(1);B=(U*V).sum(1)
                values.append(max(np.log(Z.max()/Z.min())/2,(B.max()-B.min())/max(.001,Z.mean())))
            G,T,K=base.G
            for y in (0.,base.h):
                W=(G+y*base.T,T,base.T,K,0*T,0*T)
                bank.append(metrics(*W,-base.ori,A,rad)[0])
            rr=np.array(bank)
            report=dict(core=a,end=b,height=offset,curvature=float(rr[:,0].max()),diameter_upper_samples=float(rr[:,1].max()),
                        spd_support=float(rr[:,2].min()),min_rank_area=float(rr[:,3].min()),
                        gaussian=[float(rr[:,4].min()),float(rr[:,5].max())],native_longitude_variation=max(values))
            candidates.append(report)
    candidates.sort(key=lambda q:(q['min_rank_area']<=0 or q['spd_support']<=0 or q['diameter_upper_samples']>9.62,q['curvature'],q['native_longitude_variation']))
    print('COMPLETE_NEW_SHOULDER_AND_POLAR_ANNULI_NOT_THE_FIXED_FOURIER_END_BLEND',json.dumps(candidates),flush=True)
    best=candidates[0];S=CompleteWorld(old,C,best['core'],best['end'],best['height'])
    np.savez_compressed(out/'actual-complete-quartic-neck-and-outer-free-polar-world.npz',quarter_shoulder_z=C.saved_z,
           six_on_developed_shoulder=C.rows,physical_angle=C.u,core_length=best['core'],blend_end=best['end'],
           polar_world_y_shift=best['height'],new_ray_world_coefficients=old.W.delta)
    logs=[]
    for n,sub,nz,cfl in ((128,7,1025,.22),(256,10,2049,.17)):
        cc=Coefficients(S,n,sub,nz);rep,rows,fields=sweep(cc,n,cfl)
        logs.append(rep)
        print('WHOLE_ORTHOGONAL_ORBITS_ON_THE_CHANGED_PHYSICAL_SPHERE',json.dumps(rep),flush=True)
        np.savez_compressed(out/f'changed-quartic-shoulder-actual-orthogonal-orbits-{n}.npz',**fields)
    (out/'new-complete-quartic-shoulder-and-polar-comparison.json').write_text(json.dumps(dict(
        grids=[a.audit() for a in sets],two_grid_errors=err.tolist(),candidates=candidates,orbits=logs)))


if __name__=='__main__':main()
