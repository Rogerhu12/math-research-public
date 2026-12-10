"""A flat Euclidean disk with rotating material rulings, a flat-to-all-orders exit, and its bounded ambient extension."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.integrate import quad,solve_ivp
from scipy.optimize import minimize_scalar
import r940_install_an_exact_developable_polygonal_isolator_and_price_the_strictly_thick_complete_chiral_disk as previous
from r940_install_a_c2_flat_circular_polar_seat_on_the_taller_zero_period_chiral_cap import verify_arrays
from r940_raise_actual_convex_ridges_on_the_whole_flux_closed_chiral_cap_by_marked_disk_energy_and_directed_spatial_support import prepare,price
from r940_optimize_the_eight_free_physical_ridge_centers_and_positive_disk_clock_on_the_attained_flux_closed_cap import posmap,mapped_gram
from r940_enclose_the_global_jacobian_of_a_local_cubic_harmonic_disk_clock_on_the_attained_physical_ridge import mat
from r940_locate_two_complete_marked_spatial_meshes_on_the_corrected_positive_chiral_cap_by_primal_and_dual_ray_witnesses import ar,witnesses,certify
def density(t):
    if t<=0 or t>=1:return 0.
    return np.exp(-1/t-1/(1-t))
class Bow:
    def __init__(self,angle,e,A,B):
        self.angle=angle;self.e=e;self.A=A;self.c=B/2;self.d=B/2
        self.norm=quad(density,0,1,epsabs=1e-15)[0]
        def rhs(t,Y):
            R=Y[:9].reshape(3,3);v=self.direction(t)
            w=self.omega(t);vx,vy=v
            W=w*np.array([[0.,0.,vx],[0.,0.,vy],[-vx,-vy,0.]])
            Rp=R@W;bp=-Rp@np.r_[(self.c+self.d*t)*v,0.]
            return np.r_[Rp.ravel(),bp]
        Y0=np.r_[np.eye(3).ravel(),np.zeros(3)]
        s1=solve_ivp(rhs,[0,1],Y0,method='DOP853',rtol=1e-13,atol=1e-17,max_step=.025,dense_output=True)
        s2=solve_ivp(rhs,[1,2],s1.y[:,-1],method='DOP853',rtol=1e-13,atol=1e-17,max_step=.025,dense_output=True)
        if not s1.success or not s2.success:raise ArithmeticError('bow transport failed')
        self.sol=(s1.sol,s2.sol)
    def omega(self,t):
        return self.A*(density(t) if t<=1 else -density(2-t))/self.norm
    def direction(self,t):
        v=self.angle+self.e*t
        return np.stack((np.cos(v),np.sin(v)),axis=-1)
    def evaluate(self,x):
        lo=np.zeros(len(x));hi=lo+2
        for _ in range(52):
            t=(lo+hi)/2;pos=(self.direction(t)*x).sum(axis=1)>self.c+self.d*t
            lo=np.where(pos,t,lo);hi=np.where(pos,hi,t)
        t=(lo+hi)/2;Y=np.zeros((len(t),12))
        for i,mask in enumerate([t<=1,t>1]):
            if np.any(mask):Y[mask]=self.sol[i](t[mask]).T
        R=Y[:,:9].reshape(-1,3,3);b=Y[:,9:];xyz=np.c_[x,np.zeros(len(x))]
        return np.einsum('pij,pj->pi',R,xyz)+b-xyz,t,R
def S(t):
    t=np.clip(t,0.,1.);return t**3*(10+t*(-15+6*t))
def warp(X,bows):
    a=S((X[:,2]-1.48)/.1)
    return X+a[:,None]*sum(q.evaluate(X[:,:2])[0] for q in bows)
def boundary_jets(u,r,h,bows):
    v=np.stack([np.cos(u),np.sin(u)],axis=1);w=np.stack([-np.sin(u),np.cos(u)],axis=1)
    x=r*v;A=np.c_[x,np.full(len(u),h)];E=np.c_[v,np.zeros(len(u))];D=np.c_[w,np.zeros(len(u))]
    j=np.stack((A,E,r*D,np.zeros_like(E),D,-r*E))
    for q in bows:
        shift,t,R=q.evaluate(x);n=q.direction(t);W=np.stack((-n[:,1],n[:,0],np.zeros(len(t))),axis=1)
        k=np.array([q.omega(s) for s in t]);nt=q.e*W[:,:2]
        inv=1/(q.d-(nt*x).sum(axis=1));ntv=(n*v).sum(axis=1);ntw=(n*w).sum(axis=1)
        Rm=R-np.eye(3);push=lambda M,Z:np.einsum('pij,pj->pi',M,Z)
        j[0]+=shift;j[1]+=push(Rm,E);j[2]+=push(Rm,r*D)
        nr=R[:,:,2]
        j[3]-=(k*inv*ntv**2)[:,None]*nr
        j[4]+=push(Rm,D)-(r*k*inv*ntv*ntw)[:,None]*nr
        j[5]+=push(Rm,-r*E)-(r*r*k*inv*ntw**2)[:,None]*nr
    return j
def phase_envelopes(g,B,disp):
    X=g['X'].mean(axis=2);ss=g['arclength'].mean(axis=1);P=float(g['period'].mean());N=len(ss)
    times=np.arange(257)/512;gap=np.diff(np.r_[ss,P]).max();errs=np.ptp(g['period'])
    e=errs+np.ptp(g['arclength'],axis=1).max()+np.linalg.norm(np.ptp(g['X'],axis=2),axis=1).max()+1e-10
    out=[]
    for phase in times:
        z=(ss+phase*P)%P;hi=np.searchsorted(ss,z)%N;lo=(hi-1)%N
        dist=lambda q:abs((ss[q]-z+P/2)%P-P/2)
        J=np.where(dist(lo)<dist(hi),lo,hi);target=X[J]
        def cost(a):
            c=np.cos(a);s=np.sin(a);Y=X.copy();Y[:,0]=c*X[:,0]-s*X[:,1];Y[:,1]=s*X[:,0]+c*X[:,1]
            return max(float(np.linalg.norm(Y-target,axis=1).max()+np.max(dist(J))+gap+e),
                       float(2*B*abs(np.sin((2*np.pi*phase-a)/2))+2*disp+e))
        center=2*np.pi*phase
        cand=minimize_scalar(cost,bounds=(center-.5,center+.5),method='bounded',options=dict(xatol=1e-10))
        chosen=min((float(cand.x),float(center)),key=cost)
        si,co=ar(chosen).sin_cos()
        assert abs(float(si.mid())-np.sin(chosen))<1e-13 and abs(float(co.mid())-np.cos(chosen))<1e-13
        out.append([phase,chosen,cost(chosen)])
    return np.array(out),float(P/1024+e)
def main():
    ctx.prec=192
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    load=lambda name,key:verify_arrays(next(inp.rglob(name)),cfg[key])
    d0=load('flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz','polygon');g={k:d0[k] for k in d0.files}
    old=load('actual-optimized-eight-center-ridge-and-composed-positive-clock.npz','parent');clk=load('actual-positive-local-cubic-correction-of-the-ridge-disk-harmonic-chart.npz','clock')
    base=load('actual-flat-polar-disk-on-the-tall-zero-period-upper-cap.npz','seed')
    tall=load('actual-taller-physical-ridge-with-an-independent-low-opposite-disk-diameter-budget.npz','tall')
    B=float(base['flat_radius']);d=B/2;b=float(base['ell3_axial']);q=float(base['ell3_radial']);zc=float(base['center_height']);delta=2.**-11
    assert B==.125 and zc>.99
    e=np.array([1,2,3])*2.**-12;As=np.array([1,2,3])*2.**-18
    bows=[Bow(2*j*np.pi/3,ee,A,B) for j,(ee,A) in enumerate(zip(e,As))]
    # The new flat-ended meridian lies between the previous donor and its horizontal enlargement by delta/2.
    assert ar(.12241302)-ar(delta/2)>0 and ar(.24535430)-ar(delta/2)>0 and ar(2.63692967)+ar(delta)<ar(2.859981551)
    C=arb('1.42');Ce=C+ar(3*d);E=ar(max(e));A=sum(ar(v) for v in As)
    disp=4*A*(ar(d)+(Ce+C+ar(3*d))*E)
    first=2*A+arb('1.875')/arb('.1')*disp
    second=5*A/(ar(d)-C*E)+4*arb('1.875')/arb('.1')*A+6/arb('.1')**2*disp
    rho=(1-first)**2/((1+first)/arb('.29995')+second);D=arb('2.859981551')+2*disp
    # A tangent direction tilted by DF-I moves the new normal by <=1.01 eta/(1-eta) since eta<.01.
    mix=(arb('1.48')-arb('1.41'))/(arb('1.604')-arb('1.41'))
    P=arb('.0023945')*mix-disp-(arb('2.14')+arb('.572'))*arb('1.01')*first/(1-first)
    assert rho>arb('.286') and D<arb('2.86') and P>0
    O=g['O'];info=json.loads(next(inp.rglob('flux-closed-center-polygon.json')).read_text());g['minimum_colatitude']=np.arctan2(info['horizontal_chord'],1.410+abs(float(O[2])))
    bounds=previous.interval;phi=[(2*arb.pi()*k/128).sin_cos() for k in range(128)];pts=[]
    for i in range(-16,17):
        t=arb(i)/16;v=16**3-abs(i)**3
        radial=ar(q)*arb(v).root(3)/16 if v else arb(0)
        if v:assert radial>ar(delta)
        rr=ar(B)+(radial+ar(delta/2) if v else arb(0));zz=ar(zc)+ar(b)*t
        pts.extend([[bounds(rr*co),bounds(rr*si),bounds(zz)] for si,co in phi])
    dd=np.vstack((tall['centers'],tall['old_centers']));g['Y']=np.concatenate((g['Y'],np.stack((dd,dd),axis=2),np.array(pts)))
    err=ar(b)/16+(ar(B)+ar(q)+ar(delta/2))*(1-(arb.pi()/128).cos())
    g['rho_inner']=min(float(g['rho_inner']),.3-3*2.**-16-2.**-20*np.log(8))-1e-11;g['rho_outer']=max(float(g['rho_outer']),.3+float(err.upper())+1e-11)
    h=zc+b+.30-2.**-17;j=boundary_jets(np.arange(3072)*2*np.pi/3072,B,h,bows)
    GT=np.array([(j[1]*j[1]).sum(axis=1)-1.,(j[1]*j[2]).sum(axis=1),(j[2]*j[2]).sum(axis=1)-B*B])
    Fd=boundary_jets(np.arange(3072)*2*np.pi/3072+1e-5,B,h,bows)[0]-boundary_jets(np.arange(3072)*2*np.pi/3072-1e-5,B,h,bows)[0]
    corners,phase_err=phase_envelopes(g,B,float(disp.upper())+1e-12);meshes=[]
    for grid in cfg['meshes']:
        m,Q,T,Z=prepare(g,grid);n=len(T);qm=Q.copy()
        for c in old['layers']:qm+=posmap(qm,c)@c.reshape(-1,2)
        qm+=mat(qm,int(clk['cell_count']))@clk['controls'].reshape(-1,2)
        ii,aa,norm=witnesses(g['Y'].mean(axis=2),O,m['w'],(g['rho_inner']+g['rho_outer'])/2);lo,hi,wn=certify(g,m['w'],ii,aa,norm)
        X=O+(.5*(lo+hi))[:,None]*wn;X[:n]=g['X'][m['rimids']].mean(axis=2);NX=warp(X,bows)
        meshes.append(dict(grid=grid,vertices=len(X),energy=price(NX,m,Q,T,Z,False),gram=mapped_gram(NX,m['faces'],qm),max_ray_width=float((hi-lo).max())))
        np.savez_compressed(out/f'actual-repriced-turning-bow-world-{n}.npz',X=NX,Q=qm,faces=m['faces'],lo=lo,hi=hi)
    dst=out/'whole-chiral-disk-with-three-turning-rulings-and-flat-intrinsic-exit.npz'
    np.savez_compressed(dst,seed=cfg['seed'],tall=cfg['tall'],angles=As,slopes=e,flat_radius=B/2,developed_radius=B,rounding_width=delta,edge_six=j,phase_upper=corners)
    res=dict(member=hashlib.sha256(dst.read_bytes()).hexdigest(),D=float(D.upper())+1e-11,rho=float(rho.lower())-1e-11,
        P_high=float(P.lower())-1e-12,disp=float(disp.upper())+1e-12,first=float(first.upper())+1e-12,second=float(second.upper())+1e-12,
        edge_gram_abs=float(abs(GT).max()),edge_first_fd=float(abs(Fd/2e-5-j[2]).max()),phase_quarter_upper=corners[128,2],half_period_upper=float(corners[:,2].max()+phase_err),meshes=meshes)
    print(json.dumps(res),flush=True);(out/'turning-developable-geometry-and-marks.json').write_text(json.dumps(res))
if __name__=='__main__':main()
