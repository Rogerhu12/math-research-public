"""Test the genuine transverse material two-jet at and across a raw knot.

Inside an installed segment's inner support the full smoothed world field has
an explicit flow. Its terminal hit is located on the real original surface by
three independent equations. The two derivatives of the stopped flow use the
true Hessian of signed distance; no derivative of the raw shape operator is
taken. The complete parallel image is unchanged.
"""
from fractions import Fraction as F
from pathlib import Path
import json,time
import numpy as np
from flint import ctx
import r940_compute_three_true_material_derivatives_of_the_composed_parallel_torus_and_check_its_three_scalar_residuals as jet
import r940_measure_the_full_harmonic_material_metric_and_all_terminal_two_mark_translations_of_the_area_normalized_parallel_torus as chart
par=jet.par
d=float(jet.fixed.OFFSET)
def tensor(W,sign):
    T=W[:,1:3];G=T@T.swapaxes(1,2)
    cross=np.cross(T[:,0],T[:,1]);n=sign*cross/np.linalg.norm(cross,axis=1)[:,None]
    B=np.einsum('pi,pji->pj',n,W[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    dual=np.linalg.solve(G,T);S=dual.swapaxes(1,2)@B@dual
    return T,n,B,S
def local_hit(m,t,uv,center,sign):
    """Complete two jets in the common transverse frame, at arbitrary near labels."""
    I=np.eye(3);P= center[:,0][0];T,N,B,S=tensor(center,sign);N=N[0];S=S[0];tan=I-np.outer(N,N)
    W=m.six(t,uv%1);T0=W[:,1:3];H0=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    y=W[:,0]-P;s0=y@N;aa=y@tan
    inv=np.linalg.inv(I-s0[:,None,None]*S)
    u=np.einsum('pij,pj->pi',inv,aa)
    p=uv.copy();s=d+s0.copy();v=N-u@S;er=0.
    for it in range(10):
        mat=I-s[:,None,None]*S;Y=P+s[:,None]*N+np.einsum('pij,pj->pi',mat,u)
        end=m.six(t,p%1);te,ne,BB,SE=tensor(end,sign);off=end[:,0]+d*ne
        D=te@(I-d*SE);err=off-Y;er=float(abs(err).max())
        if er<4e-13:break
        delta=np.linalg.solve(np.concatenate((D,-v[:,None,:]),axis=1).swapaxes(1,2),err[:,:,None])[:,:,0]
        p-=delta[:,:2];s-=delta[:,2]
    else:raise ArithmeticError(('implicit foot did not converge',er))
    so=T0@N;su=H0@N
    ui=(T0@tan+so[:,:,None]*(u@S)[:,None,:])@inv
    h=H0@tan+su[:,:,:,None]*(u@S)[:,None,None,:]+so[:,:,None,None]*(ui@S)[:,None,:,:]+so[:,None,:,None]*(ui@S)[:,:,None,:]
    uij=np.einsum('pabi,pij->pabj',h,inv)
    J0=ui@mat;vn=np.einsum('pi,pi->p',ne,v)
    si=-(J0@ne[:,:,None])[:,:,0]/vn[:,None]
    J=J0+si[:,:,None]*v[:,None,:]
    q0=np.einsum('pabi,pij->pabj',uij,mat)-(ui@S)[:,:,None,:]*si[:,None,:,None]-(ui@S)[:,None,:,:]*si[:,:,None,None]
    sd=SE@np.linalg.inv(I-d*SE)
    sij=(J@sd@J.swapaxes(1,2)-np.einsum('pabi,pi->pab',q0,ne))/vn[:,None,None]
    H=q0+sij[:,:,:,None]*v[:,None,None,:]
    out=np.concatenate((Y[:,None,:],J,H[:,[0,0,1],[0,1,1]]),axis=1)
    maxrad=float(max(np.linalg.norm(aa,axis=1).max(),np.linalg.norm(np.einsum('pij,pj->pi',mat,u),axis=1).max()))
    band=float(max(0.,-s0.min(),(s-d).max(),(s0-d).max(),-s.min()))
    if maxrad>=.0005/3 or band>=.0005/3:raise ArithmeticError(('station outside exact transverse core',maxrad,band))
    return out,dict(inverse_residual=er,axial_extra=band,radial_width=maxrad,min_transversality=float(vn.min()))
def main():
    tic=time.monotonic();ctx.prec=120;whole=chart.Scene();m=whole.m;m.outward=whole.gauge
    arr=np.load(next(Path('positive-charts').rglob('positive-marked-material-lifts-and-the-complete-unfiltered-area-on-the-parallel-torus.npz')))
    ss=[];saved={}
    for j,t in enumerate((F(0),F(7,8),F(1))):
        # All comparison values use a bona fide original knot in the first
        # material coordinate. Select one for which the raw third-derivative
        # effect is large and both protected macroscopic normal lines are far.
        uv=chart.grid(96,9,(0.,.479));xx=m.six(t,uv)[:,0]
        k=int(24*t);cc=arr['coefficients'][k]/int(arr['Q']);bb=arr['origins'][int(t*48)]
        rawmark,_,_=chart.invert(cc,chart.grid(64,40)[[969,2249]]+bb)
        mark=m.six(t,rawmark)[:,0]
        safe=(np.linalg.norm(xx[:,None,:]-mark,axis=2).min(axis=1)>.4)
        v=np.array([2.**-27,0.]);aa=jet.all_jets(m,t,np.vstack((uv-v,uv+v)),d)[0]
        a,b=np.split(aa,2);jump=np.linalg.norm(b[:,3]-a[:,3],axis=1);ix=int(np.argmax(np.where(safe,jump,-1.)))
        source=uv[ix];center=m.six(t,source[None]);T,N,B,S=tensor(center,whole.gauge)
        H=center[:,[3,4,4,5]].reshape(-1,2,2,3)
        tang=H-np.einsum('pab,pi->pabi',B,N)
        form=B-d*B@np.linalg.solve(T@T.swapaxes(1,2),B)
        foc=np.einsum('pabi,pij->pabj',tang,np.eye(3)-d*S)+np.einsum('pab,pi->pabi',form,N)
        pred=np.concatenate(((center[:,0]+d*N)[:,None],T@(np.eye(3)-d*S),foc[:,[0,0,1],[0,1,1]]),axis=1)
        disps=np.array([0.]+[sg*2.**-a for a in (20,23,26,29) for sg in (-1,1)])
        test=source+np.column_stack((disps,np.zeros_like(disps)))
        y,stats=local_hit(m,t,test,center,whole.gauge)
        raw=jet.all_jets(m,t,test,d)[0];dy=[];dr=[]
        for q in range(4):
            dy.append(float(np.linalg.norm(y[2*q+1,3]-y[2*q+2,3])))
            dr.append(float(np.linalg.norm(raw[2*q+1,3]-raw[2*q+2,3])))
        label=source+chart.basis(source[None])[2]@cc-bb
        row=dict(phase=str(t),knot=source.tolist(),label=(label%1).tolist(),center_six_check=float(abs(y[:1]-pred).max()),
                 raw_center_position_tangent_difference=float(abs(y[0,:3]-raw[0,:3]).max()),offsets=[20,23,26,29],
                 true_transverse_second_separation=dy,raw_second_separation=dr,foot=stats,
                 singleton_additional_mark=True,other_two_lines_minimum=float(np.linalg.norm(xx[ix]-mark,axis=1).min()-2*d))
        ss.append(row);saved['station_'+str(j)]=test;saved['C2_chart_'+str(j)]=y;saved['raw_'+str(j)]=raw
        print('TRUE TRANSVERSE SEAM',row,flush=True)
    out=dict(phases=ss,seconds=time.monotonic()-tic)
    np.savez_compressed('true-transverse-flow-material-jets-at-three-physical-knot-seams.npz',**saved)
    Path('complete-stopped-flow-knot-two-jet-check.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
