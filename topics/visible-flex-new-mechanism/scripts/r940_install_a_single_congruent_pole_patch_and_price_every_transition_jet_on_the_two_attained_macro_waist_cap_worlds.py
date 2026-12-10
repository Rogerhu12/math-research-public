"""Join the actual two cap worlds to one common pole patch with a finite smooth annular transition."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import TAU,weights,normalized,tensor,price
from r940_release_the_cartesian_pole_coframe_of_the_complete_disk_on_the_two_genuinely_changed_waist_cap_worlds import Disk,polar,powers

D_PREV=2.078544265256
def inner(a,b):return np.einsum('...i,...i->...',a,b)
def actual(d,y,u,M):
    W0=d.six(y,u,0.);Y,U,J=polar(y,u,M)
    F,X,Yt,A,B,C=np.moveaxis(d.six(Y,U,.15),1,0);scale=1.e-25
    _,_,sy=polar(y+1j*scale,u,M.astype(complex));_,_,su=polar(y,u+1j*scale,M.astype(complex))
    hy=sy.imag/scale;hu=su.imag/scale
    def first(a):return X*a[:,0,None]+Yt*a[:,1,None]
    def two(a,b,h):
        return A*(a[:,0]*b[:,0])[:,None]+B*(a[:,0]*b[:,1]+a[:,1]*b[:,0])[:,None]+C*(a[:,1]*b[:,1])[:,None]+first(h)
    a,b=J[:,0],J[:,1]
    t=np.stack((F,first(a),first(b),two(a,a,hy[:,0]),two(a,b,.5*(hy[:,1]+hu[:,0])),two(b,b,hu[:,1])),axis=1)
    w=weights(d.p,y);return np.stack((normalized(w,W0),normalized(w,t)))
class Bank:
    def __init__(self,d,ys,us,M):
        y,u=np.meshgrid(ys,us,indexing='ij');self.y=y.ravel();self.u=u.ravel();self.w=weights(d.p,self.y)
        self.z=np.concatenate([actual(d,self.y[k:k+240],self.u[k:k+240],M) for k in range(0,len(self.y),240)],axis=1)
def cut(bank,a,b,amp):
    y=bank.y;t=np.clip((y-a)/(b-a),0.,1.);h=amp*t**3*(10-15*t+6*t*t)
    p=amp*30*(t*(1-t))**2/(b-a);pp=amp*60*t*(1-t)*(1-2*t)/(b-a)**2
    v,r,ry,vp=bank.w;o=np.zeros_like(h)
    return np.stack((h,p/v,o,pp/v**2-p*vp/v**3,o,p*ry/(v*v*r)),axis=1)
def mul(c,z):
    out=c[:,0,None,None]*z;u=z[:,0]
    for j in (1,2):out[:,j]+=c[:,j,None]*u
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        out[:,k]+=c[:,i,None]*z[:,j]+c[:,j,None]*z[:,i]+c[:,k,None]*u
    return out
def saturated(z,eta):
    if eta==0:return np.zeros_like(z)
    v=inner(z[:,0],z[:,0])/eta**2;w=np.maximum(0.,v-1);den=1+w**3
    f=den**(-1/6);fp=-.5*w*w*den**(-7/6);fpp=-w*den**(-7/6)+1.75*w**4*den**(-13/6)
    c=np.empty((len(v),6));c[:,0]=f;dv=2*np.einsum('ni,nji->nj',z[:,0],z[:,1:3])/eta**2
    c[:,1:3]=fp[:,None]*dv
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        d2=2*(inner(z[:,0],z[:,k])+inner(z[:,i],z[:,j]))/eta**2
        c[:,k]=fp*d2+fpp*dv[:,i-1]*dv[:,j-1]
    return mul(c,z)
def fit(bank,a,b,refit):
    mask=(bank.y>a+.19*(b-a))&(bank.y<b-.19*(b-a));ids=np.flatnonzero(mask)[::max(1,mask.sum()//570)]
    A=bank.z[0,ids];B=bank.z[1,ids];x=A[:,0];y=B[:,0];U,_,V=np.linalg.svd((y-y.mean(0)).T@(x-x.mean(0)))
    O=U@np.diag([1.,1.,np.linalg.det(U@V)])@V;shift=x.mean(0)-y.mean(0)@O
    if refit:
        def residual(v):
            R=O@Rotation.from_rotvec(v[:3]).as_matrix();delta=y@R+shift+v[3:]-x;mid=.5*(A[:,1:3]+B[:,1:3]@R)
            return np.column_stack((np.einsum('nki,ni->nk',mid,delta),.20*delta)).ravel()
        v=least_squares(residual,np.zeros(6),max_nfev=16).x;O=O@Rotation.from_rotvec(v[:3]).as_matrix();shift=shift+v[3:]
    return O,shift
def changed(bank,record):
    a,b,amp,eta=record['a'],record['b'],record['amp'],record['eta'];O=np.array(record['O']);shift=np.array(record['shift'])
    A,B=bank.z;C=B@O;C[:,0]+=shift;delta=C-A;z=mul(cut(bank,a,b,amp),delta);dA=.5*saturated(z,eta);left=A+dA;right=C-z+dA
    if amp==1:right[bank.y>=b]=left[bank.y>=b]
    right[:,0]-=shift;return np.stack((left,right@O.T))
def d_upper(record):
    # 1.26 cubed exceeds 2, hence global bound on |shift of initial world| is .63 eta.
    return D_PREV+1.26*record['eta']
def measure(bank,record,balls):
    v=changed(bank,record);r=d_upper(record)/10;z,s,sh=price(v,r,balls)
    z.update(peak_site=[float(bank.y[s.argmax()]),float(bank.u[s.argmax()])],focal_sites=[[float(bank.y[x.argmax()]),float(bank.u[x.argmax()])] for x in sh])
    return z
def feasible(x):
    return max(x['focal'])<.996 and min(x['support'])>.26 and all(j[0]<1.0001 and j[1]>.99997 for j in x.get('held_ordinary_and_opposite',[]))
def run(root,out):
    d=Disk(root);out.mkdir(exist_ok=True);rep,=root.rglob('actual-pole-chart-receipt.json');receipt=json.loads(rep.read_text())['final']
    if receipt['steps']:
        f,=root.rglob('actual-cartesian-pole-disk-on-two-changed-worlds.npz');z=np.load(f);M=z['matrices']
        if tuple(z['powers'])!=powers:raise ValueError('different polar parents')
    else:M=np.zeros((len(powers),2,2))
    co=Bank(d,np.unique(np.r_[0.,(np.arange(57)+.49)/57,np.arange(211,512,7)/512,1-2.2e-7]),TAU*(np.arange(83)+.31)/83,M)
    zero=dict(a=.4,b=.9,amp=0.,eta=0.,O=np.eye(3).tolist(),shift=[0.,0.,0.])
    ref=measure(co,zero,True);options=[]
    for a,b in ((.10,.91),(.23,.92),(.34,.86),(.36,.97),(.49,.93),(.59,.91),(.63,.97),(.72,.955),(.78,.975),(.84,.985)):
        for flag in (False,True):
            O,h=fit(co,a,b,flag)
            for eta in (0.,.003,.010):
                for amp in (.25,.55,1.):
                    row=dict(a=a,b=b,amp=amp,eta=eta,O=O.tolist(),shift=h.tolist(),fit=flag);s=measure(co,row,False)
                    options.append((s['peak'],row,s))
    options.sort(key=lambda z:z[0]);eligible=[o for o in options if feasible(o[2])];print('TAPER COARSE',json.dumps(dict(parent=ref,all=len(options),feasible=len(eligible),best=options[0],best_feasible=eligible[0] if eligible else None)),flush=True)
    ids=np.unique(np.r_[np.arange(512)/512,(np.arange(173)+.63)/173,np.arange(21)/21,1-1.8e-7]);fine=Bank(d,ids,TAU*(np.arange(233)+.719)/233,M)
    ref=measure(fine,zero,True);print('RESTORED TRUE FINE TWO CAP PARENT',json.dumps(ref),flush=True)
    if abs(ref['peak']-receipt['independent'])>3e-7:raise ValueError('previous independently priced pair mismatch')
    best=None;checked=[]
    for _,opt,coarse in eligible[:14]:
        val=measure(fine,opt,False);rec=dict(record=opt,coarse=coarse,fine=val);checked.append(rec)
        if not feasible(val) or val['peak']>=ref['peak']-2e-7 or (best is not None and val['peak']>=best['fine']['peak']):continue
        val=measure(fine,opt,True);rec['fine']=val
        if feasible(val):best=rec
    full=[o for o in options if o[1]['amp']==1]
    report=dict(parent=ref,best=best,best_coarse_full_copy=full[0],checked=checked,initial_diameter_upper=d_upper(best['record']) if best else D_PREV)
    (out/'actual-finite-common-pole-patch-on-both-changed-caps.json').write_text(json.dumps(report,separators=(',',':')))
    print('TRUE CAP TRANSITION RESULT',json.dumps(dict(parent=ref,best=best,D=report['initial_diameter_upper'],checked=len(checked))),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
