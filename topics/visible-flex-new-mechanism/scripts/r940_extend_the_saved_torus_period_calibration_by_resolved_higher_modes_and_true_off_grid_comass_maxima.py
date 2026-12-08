"""Refine the actual short-period calibration beyond the first seven harmonics and exchange continuous extrema."""
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy import sparse
from scipy.ndimage import maximum_filter
import clarabel
import r940_construct_a_usable_closed_period_calibration_for_the_short_direction_of_the_prescribed_area_torus_using_all_material_extrema as old
first=old.first;PERIOD=old.LSTAR

def jac_norm(metric,P,modes,par):
    F,J=metric.fields(P,True);k=first.TAU*modes;ph=P@k.T;cs,sn=np.cos(ph),np.sin(ph)
    n=len(k);a,b=par[:n],par[n:2*n];g=(-sn*a+cs*b)@k+par[-2:];h=-np.einsum('pm,mi,mj->pij',cs*a+sn*b,k,k,optimize=True)
    ea=np.exp(-F[:,0]);ec=np.exp(-F[:,2]);u=g[:,0]*ea;v=(g[:,1]-u*F[:,1])*ec
    scale=np.exp(-2*F[:,3])/metric.c;vv=scale*(u*u+v*v)
    grad=[]
    for i in range(2):
        f=J[i];du=ea*h[:,0,i]-u*f[:,0];dv=ec*(h[:,1,i]-du*F[:,1]-u*f[:,1])-v*f[:,2]
        grad.append(2*scale*(u*du+v*dv)-2*vv*f[:,3])
    return vv,np.stack(grad,axis=1)

def rows(metric,points,modes):return np.linalg.solve(metric.lower(points),first.basis(points,modes,1))

def fit(metric,k,oldm,c0):
    modes=first.cal_modes(k);n,m=151,87;q=old.grid(n,m,.17,.61);ids=np.arange(n*m).reshape(n,m)
    W=rows(metric,q,modes);asel=q[ids[::3,::3].ravel()];active=rows(metric,asel,modes)
    nv=W.shape[-1];cf=np.zeros(nv);cf[-2:]=c0[-2:]
    index={tuple(v):i for i,v in enumerate(modes)}
    for i,v in enumerate(oldm):
        j=index[tuple(v)];cf[j]=c0[i];cf[len(modes)+j]=c0[len(oldm)+i]
    logs=[]
    for it in range(14):
        # Solve for the change from the saved true closed 1-form.
        nc=len(active);mat=np.zeros((nc,3,nv));mat[:,0,-1]=-1;mat[:,1:,:-1]=-active[:,:,:-1]
        rhs=np.zeros((nc,3));rhs[:,1:]=active@cf
        f=np.linalg.norm(modes,axis=1);reg=np.r_[1e-4*(1+f*f)**2,1e-4*(1+f*f)**2,1e-4,1e-7]
        P=sparse.diags(reg,format='csc');a=np.zeros(nv);a[-1]=1.;opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=85
        rr=clarabel.DefaultSolver(P,a,sparse.csc_matrix(mat.reshape(-1,nv)),rhs.ravel(),[clarabel.SecondOrderConeT(3) for _ in range(nc)],opt).solve()
        if str(rr.status) not in ('Solved','AlmostSolved'):break
        x=np.asarray(rr.x);cf[:-1]+=x[:-1];v=np.linalg.norm(W@cf,axis=1).reshape(n,m)
        ix=np.argwhere((v>=maximum_filter(v,size=(5,5),mode='wrap'))&(v>max(.95,x[-1]-.015)))
        z=[];values=[]
        for a,b in ix:
            def fun(y):
                g,d=jac_norm(metric,y[None],modes,cf);return -g[0],-d[0]
            rr=minimize(fun,q[a*m+b],jac=True,method='L-BFGS-B',options=dict(maxiter=16,gtol=2e-7,ftol=2e-12))
            z.append(rr.x%1);values.append(np.sqrt(-rr.fun))
        if not z:raise ArithmeticError('no periodic comass maxima')
        vmax=float(max(values));logs.append([it,nc,float(x[-1]),float(v.max()),vmax,PERIOD/vmax])
        print('TRUE FORM EXTREMA',k,logs[-1],flush=True)
        if PERIOD/vmax>5.980 or vmax<x[-1]+3e-5:break
        z=np.asarray(z);add=np.asarray(values)>x[-1]-2e-5;active=np.concatenate([active,rows(metric,z[add],modes)])
    return modes,cf,logs

def main():
    tic=time.monotonic();metric=first.Metric();oldp=np.load(next(Path('old-period').rglob('actual-coercive-closed-period-form-and-three-gram-metric.npz')))
    m,c=oldp['modes'],oldp['short_form'];out=[]
    for k in (9,12):
        m,c,log=fit(metric,k,m,c);out.append([k,log])
        if log[-1][-1]>5.970:break
    p=old.grid(251,149,.057,.819);sq,grad=jac_norm(metric,p,m,c);rough=PERIOD/max(float(np.sqrt(sq.max())),max(z[-1][-1][-2] for z in out[-1:]))
    result=dict(realized_short_calibration=rough,new_modes=len(m),trials=out,seconds=time.monotonic()-tic)
    np.savez_compressed('actual-coercive-closed-period-form-and-three-gram-metric.npz',modes=m,short_form=c,polygon_clock=oldp['polygon_clock'],w=oldp['w'])
    Path('real-material-period-calibration-enrichment.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
