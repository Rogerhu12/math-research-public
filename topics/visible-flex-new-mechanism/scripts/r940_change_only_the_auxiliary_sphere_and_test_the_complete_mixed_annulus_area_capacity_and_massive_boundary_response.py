"""Change the auxiliary sphere while fixing both full material trajectories of the two opposite-curvature disks."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.sparse.linalg import splu
from scipy.optimize import minimize
from scipy.linalg import eigvalsh
from types import ModuleType
import dn
def adjustable_chart():
    text=Path('chart.py').read_text()
    swaps=[('def curve(t,u):','CORE_RADIUS=1.85\nCORE_SHIFT=0.\ndef core_height(t):return -1.12+.60*t+CORE_SHIFT\ndef curve(t,u):',1),
        ('R=.465;b=1.85;cz=-1.12+.60*t','R=.465;b=CORE_RADIUS;cz=core_height(t)',1),
        ('(-1.12+.6*t)','core_height(t)',3),('1.85**2','CORE_RADIUS**2',2),
        ('scale(cp,1/1.85)','scale(cp,1/CORE_RADIUS)',1),('cz=-1.12+.6*t','cz=core_height(t)',1),
        ('scale(nn,2.315)','scale(nn,CORE_RADIUS+.465)',1),('np.full_like(a,3.0)','np.full_like(a,4.0)',1)]
    for a,b,n in swaps:
        if text.count(a)!=n:raise ValueError((a,n,text.count(a)))
        text=text.replace(a,b)
    out=ModuleType('variable_auxiliary_sphere')
    exec(compile(text,'variable_auxiliary_sphere','exec'),out.__dict__)
    return out
chart=adjustable_chart()
out=Path('fitted');out.mkdir(exist_ok=True)
def mesh(t,b,shift,n,m):
    chart.CORE_RADIUS=b;chart.CORE_SHIFT=shift
    W,N,G,II,k,Y,face,st=chart.look(t,n,m)
    # The two edges in the saved charts are exactly original material labels.
    Y=Y.reshape(-1,3)
    ids=np.arange(len(Y));bd=np.r_[ids[:m],ids[-m:]]
    v=np.arange(m)*(2*np.pi/m);harm=np.stack([np.ones(m)]+[f(k*v) for k in range(1,5) for f in (np.cos,np.sin)],axis=-1)
    bc=np.zeros((2*m,18));bc[:m,:9]=harm;bc[m:,9:]=harm
    cz=chart.core_height(t);cen=np.array([0.,0.,cz])
    st['minimum_outward_support']=float(np.einsum('...d,...d->...',W[...,0,:]-cen,N).min())
    st['max_core_sphere_disagreement']=float(max(np.abs(np.linalg.norm(W[2:5,...,0,:]-cen,axis=-1)-b-.465).max(),0.))
    return {'face':face,'bc':bc,'boundary':bd,'xyz':Y,'basis':None,'di':None},st,W,N,G,II
def features(t,b,sh,n,m,full=False):
    a,stats,*rest=mesh(t,b,sh,n,m);X=a['xyz'];tri=a['face'];bd=a['boundary']
    if full:
        Y,grad,ar,vals=dn.energies(a)
        return [s[1] for s in vals],stats,a,rest
    K,grad,ar=dn.assemble(X,tri)
    mask=np.ones(len(X),dtype=bool);mask[bd]=False
    U=np.zeros(len(X));U[bd[:m]]=1
    U[mask]=splu(K[mask,:][:,mask].tocsc()).solve(-K[mask]@U)
    return np.array([float(U@(K@U)),stats['area']]),stats
def diag(L,S):
    ans=[]
    for A,B in zip(L,S):
        w=dn.white(A);ev=np.linalg.eigvalsh(w.T@B@w)
        ans.append([float(ev[0]),float(ev[-1])])
    return ans
def main():
    t=float(sys.argv[1]);nr,na=5,48
    base,control=features(0.,1.85,0.,nr,na); hist=[];seen={}
    def test(x):
        b,sh=map(float,x);key=tuple(np.round(x,8))
        if key in seen:return seen[key]
        if b<1.58 or b>2.75 or abs(sh)>.85:return 8+abs(b-1.85)+abs(sh)
        try:
            w,st=features(t,b,sh,nr,na)
            if not(np.all(np.isfinite(w)) and st['min_developable_length']>.003 and st['minimum_outward_support']>.465):raise ValueError('local support/length')
            diff=np.log(w/base);val=float(np.linalg.norm(diff))
            hist.append((val,b,sh,w.tolist(),st['minimum_outward_support'],st['true_latitude_gap']))
        except (ValueError,FloatingPointError,np.linalg.LinAlgError):val=5+abs(b-1.85)+abs(sh)
        seen[key]=val;return val
    for b in np.linspace(1.78,2.48,8):
        for sh in np.linspace(-.52,.45,9):test([b,sh])
    test([1.85,0.])
    roots=[]
    for row in sorted(hist):
        x=np.array(row[1:3])
        if all(np.linalg.norm(x-z)>.16 for z in roots):roots.append(x)
        if len(roots)>=4:break
    for x in roots:
        minimize(test,x,method='Nelder-Mead',options={'maxiter':90,'xatol':2e-6,'fatol':1e-6,'initial_simplex':np.array([x,x+[.012,0],x+[0,.012]])})
    if not hist:raise ValueError('no true chart passed')
    _,b,sh,*_=min(hist)
    report={'phase':t,'selected_core_radius':b,'selected_core_center_shift':sh,'trials':len(seen),'valid':len(hist),'work_best':min(hist),'real_refinements':{}}
    for n,m in [(10,64),(20,128),(40,256)]:
        A,st0,_,_=features(0,1.85,0,n,m,True);B,st,me,rest=features(t,b,sh,n,m,True)
        lo,sh0,_,_=features(t,1.85,0,n,m,True)
        report['real_refinements'][m]=dict(ref=[A[0][0,0],st0['area']],original=[lo[0][0,0],sh0['area']],
            selected=[B[0][0,0],st['area']],original_spectrum=diag(A,lo),selected_spectrum=diag(A,B),selected_geometry=st)
        if m==256:
            W,N,G,II=rest;np.savez_compressed(out/'full-selected-five-piece-material-annulus.npz',W=W,N=N,G=G,II=II,world=me['xyz'],faces=me['face'],L=B,L0=A,original_L=lo,radius=b,core_shift=sh,phase=t)
    (out/'all-real-trials-and-refinements.json').write_text(json.dumps({'summary':report,'trials':hist}))
    print(json.dumps(report,indent=2))
if __name__=='__main__':main()
