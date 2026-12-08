"""A genuine new pole, two-jet join, continuous polar bounds, and the remaining whole physical sphere."""
import json
import sys
from pathlib import Path
import numpy as np
from fractions import Fraction
from joined_material import member
from broad_profile import H,R
from strong_polar_source import C,DEPTH,A as A0,world,patch_six
from global_height_inclusion import FreeHeight
from tilted_height_world import ROT,Speed,pack,changed
from ray_graph_world import Functions,geodesic,ray_six,ray_tangents,spectrum
from complete_soft_height import missing_fields
from curved_green_stress import independent_adjoint
from spectral_graph_driver import rows_for,chunked
from polar_transition_bound import Spline,certify

def height(W,m,c):
    y,p,a=m.values(W[:,0,1],c);z=W.copy();z[:,0,1]=y;z[:,1:3,1]*=p[:,None]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        z[:,k,1]=p*W[:,k,1]+a*W[:,i,1]*W[:,j,1]
    return z

def root_core(x,z,pole,pe):
    w=world(x,pe*z,pole-R+DEPTH)
    # world() goes to its smooth exterior for larger radii. Only the central polynomial is sampled here.
    w[:,2]*=pe;w[:,4]*=pe;w[:,5]*=pe**2
    return w

def cutoff(x,z,lo,hi):
    r=np.hypot(x,z);t=np.clip((r-lo)/(hi-lo),0,1)
    val=1-t**3*(10+t*(-15+6*t));cx=np.zeros((len(x),2));ch=np.zeros((len(x),2,2))
    act=(r>lo)&(r<hi)
    if np.any(act):
        n=np.column_stack((x[act]/r[act],z[act]/r[act]));a=t[act]
        d=-30*a*a*(1-a)**2/(hi-lo);dd=-60*a*(1-a)*(1-2*a)/(hi-lo)**2
        cx[act]=d[:,None]*n
        tt=n[:,:,None]*n[:,None,:]
        ch[act]=dd[:,None,None]*tt+(d/r[act])[:,None,None]*(np.eye(2)-tt)
    return val,cx,ch

class Patch:
    def __init__(self,root,cfg):
        def f(art,n):return np.load(member(root/str(art),n))
        with f(cfg['actual_speed_archive'],'first-genuine-free-height-on-the-two-fixed-clipping-interfaces.npz') as a:
            self.yc=a['c'];self.y=FreeHeight(a['base'],float(a['hi']),len(self.yc)+3)
            vertical=Spline(a['knots'],a['columns'],self.yc,-sum(Fraction.from_float(float(k)) for k in a['base']))
        with f(cfg['actual_tilt_archive'],'accepted-complete-mirror-height-pair-and-two-real-Green-prices.npz') as a:
            self.tc=a['c'];self.t=Speed(float(a['lo']),float(a['hi']),len(self.tc)+3)
            tilted=Spline(a['knots'],a['columns'],self.tc)
        with f(cfg['actual_spectral_archive'],'accepted-physical-spectral-height-on-the-entire-mirrored-sphere.npz') as a:
            self.fc=a['coefficients'];self.fun=Functions(a['span'],int(a['degree']));self.d=float(a['d']);self.oldJ=a['J']
        with f(cfg['fourteen_archive'],'complete-fourteenth-carrier-frozen-fine-base-and-all-world-coefficients.npz') as a:
            self.L=float(a['L']);self.params=a['patch_params'];self.amp=float(a['patch_amplitude'])
        self.proof=certify(self.L,self.params,vertical,tilted,self.d)
        self.lo,self.hi=self.proof['polar_radius']
        self.pe=self.proof['exact_vertical_chart_scale_float_as_dyadic'];self.pole=self.proof['exact_pole_height_float_as_dyadic']
    def worlds(self,x,z):
        if max(np.hypot(x,z),default=0)>.04600000001:raise ValueError('protected transition scope')
        old=patch_six(world(x,z,H+self.L+.030),self.params,self.amp)
        old=changed(height(old,self.y,self.yc),self.t,self.tc)
        if np.max(np.hypot(old[:,0,0],old[:,0,2]),initial=0)>.05:raise ArithmeticError('previous ray graph could enter the restored patch')
        new=root_core(x,z,self.pole,self.pe)
        v,g,h=cutoff(x,z,self.lo,self.hi);delta=new-old;out=old+v[:,None,None]*delta
        out[:,1:3]+=g[:,:,None]*delta[:,None,0]
        for i,j,k in ((0,0,3),(0,1,4),(1,1,5)):
            out[:,k]+=g[:,i,None]*delta[:,j+1]+g[:,j,None]*delta[:,i+1]+h[:,i,j,None]*delta[:,0]
        return old,out

def prior_geometry(P,patch):
    w=changed(geodesic(P),patch.t,patch.tc)
    return pack(ray_six(w,patch.fun,patch.fc))

def revised(P,M,patch):
    base=chunked(P,lambda b:prior_geometry(b,patch))
    ids=np.flatnonzero((M[:,1]==7)&(.07*np.exp(-np.maximum(M[:,3],-4))<=patch.hi))
    radius=.07*np.exp(-M[ids,3]);x=radius*np.cos(M[ids,2]);z=radius*np.sin(M[ids,2])
    old,new=patch.worlds(x,z)
    orig=pack(old);sk=base[ids]
    # The stored bank uses the same raw quadratic polar coordinate charts.
    err=float(np.max(abs(orig-sk)/(1+abs(sk))))
    if err>2e-8:raise ArithmeticError(('wrong saved pole geometry',err))
    base[ids]=pack(new)
    return base,ids,err

def replace_tangents(lv,patch):
    D=ray_tangents(lv['X'],lv['D'],patch.fun,patch.fc)
    X=np.exp(patch.fun.jets(lv['X'],patch.fc,1)[0][:,None]*np.array([.25,.029,1.]))*lv['X']
    M=lv['registered'];ids=np.flatnonzero((M[:,1]==7)&(.07*np.exp(-np.maximum(M[:,3],-4))<=patch.hi))
    r=.07*np.exp(-M[ids,3]);x=r*np.cos(M[ids,2]);z=r*np.sin(M[ids,2])
    old,new=patch.worlds(x,z)
    def chart(w):
        return np.stack((-z[:,None]*w[:,1]+x[:,None]*w[:,2],-x[:,None]*w[:,1]-z[:,None]*w[:,2]),axis=1)
    err=float(max(np.max(abs(chart(old)-D[ids])/(1+abs(D[ids]))),np.max(abs(old[:,0]-X[ids]))))
    if err>3e-8:raise ArithmeticError(('incorrect material pole positions or tangents',err))
    D[ids]=chart(new);X[ids]=new[:,0]
    a=np.linalg.norm(np.cross(D[:,0],D[:,1]),axis=1);G=D@D.transpose(0,2,1)
    return X,D,a,a[:,None,None]*np.linalg.inv(G),err,len(ids)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    patch=Patch(root,cfg);proof=patch.proof
    (out/'directed-true-polar-transition-and-radial-core.json').write_text(json.dumps(proof))
    print('WHOLE_TRUE_POLAR_CORE_AND_TRANSITION_RATIONAL_CURVATURE_AND_SUPPORT',json.dumps({k:v for k,v in proof.items() if 'rational_upper' not in k}),flush=True)
    with np.load(member(root/str(cfg['actual_tilt_archive']),'complete-mirror-pair-geometry-and-actual-new-neighbour-coordinates.npz')) as f:
        P,M,ids=np.copy(f['data']),np.copy(f['materials']),None
    z,ids,err=revised(P,M,patch);sl=spectrum(z,patch.d);rank=sl.min(0)
    np.savez_compressed(out/'registered-whole-sphere-with-the-restored-exact-Enneper-polar-chart.npz',P=z,M=M,d=patch.d,minimum=rank,pole=patch.pole,pe=patch.pe,core=patch.lo,outer=patch.hi)
    print('REPLACED_REAL_REGISTERED_POLAR_STATIONS_AND_ALL_WORLD_GEOMETRY',len(ids),len(z),err,rank.tolist(),flush=True)
    if min(rank)<=0:raise ArithmeticError(('new finite geometric defect',rank.tolist()))
    prices=[]
    for j in range(2):
        arc=root/str(cfg['actual_spectral_archive'])
        with np.load(member(arc,f'accepted-mirror-sphere-whole-Green-field-and-scalar-flow-stress-{j}.npz')) as f:lv={k:f[k] for k in f.files}
        with np.load(member(arc,f'new-real-exponential-sphere-harmonic-stress-fields-{j}.npz')) as f:
            u0,p0,J0=f['green'],f['test'],float(f['J'])
        X,D,area,A,er,k=replace_tangents(lv,patch)
        rows,n,waist,tail=rows_for(lv,area,A)
        u,p=missing_fields(rows,n,waist,tail,u0,p0);adj,J=independent_adjoint(rows,n,waist,u,p)
        data={key:lv[key] for key in ['angles','registered',*cfg['chart_blocks']]}
        np.savez_compressed(out/f'true-polar-core-whole-Green-and-current-Cartesian-tangents-{j}.npz',**data,X=X,D=D,area=area,A=A,green=u,test=p,adjoint=adj,J=J)
        prices.append(float(J));print('FULL_GREEN_PRICE_OF_THE_EXACT_POLAR_REPLACEMENT',j,n,k,er,J0,float(J),float(J-J0),flush=True)
    print('RESTORED_INTRINSIC_RADIAL_POLAR_DISK_OF_POSITIVE_WIDTH_AND_REMAINING_CLOSED_METRIC_PROBLEM',prices,proof['strict_pass'],flush=True)

if __name__=='__main__':main()
