"""Independent reference refinement on all five smooth pieces of the actual return.

The developed initial metric is fixed. The angular resolution, radial stations,
and retained metric derivative data differ from the original geometry run.
"""
import json,sys
from pathlib import Path
import numpy as np
import belt
from strong import controlled_clock

def main(count,level):
    count=int(count);level=int(level)
    belt.D=.18;belt.WIDTH=.46
    out=Path('retained');out.mkdir(exist_ok=True)
    a=np.array([.30,.34,.94,.98,1.22,1.34])
    cells=np.array([12,60,12,28,24])*level
    y=np.unique(np.concatenate([np.linspace(l,h,c+1) for (l,h),c in zip(zip(a,a[1:]),cells)]))
    clocks=np.array([controlled_clock(t,.30,.04,.06) for t in y])
    s,theta,state,ds=belt.prepare(0,count)
    up=np.array([0,1,0]);jet=np.empty((len(y),count,6,3));pos=0.
    order=np.argsort(clocks[:,0],kind='stable')
    errors=np.zeros(3)
    for i in order:
        j,u,w=clocks[i]
        # Solve in the increasing intrinsic radius, never backward on the return.
        sub=max(1,int(np.ceil((j-pos)/(.46/(300*level)))))
        h=(j-pos)/sub
        for step in range(sub):
            t=pos+h*step
            da=belt.rhs(t,state,ds);db=belt.rhs(t+h/2,state+h*da/2,ds)
            dc=belt.rhs(t+h/2,state+h*db/2,ds);dd=belt.rhs(t+h,state+h*dc,ds)
            state+=h*(da+2*db+2*dc+dd)/6
        pos=j
        raw,N,kap,err=belt.output(j,state,ds);errors=np.maximum(errors,err)
        X,V,S,VV,VS,SS=np.moveaxis(raw,1,0)
        jet[i]=np.stack((X+(y[i]-j)*up,up+u*(V-up),S,u*u*VV+w*(V-up),u*VS,SS),axis=1)
        if i==0:
            np.savez_compressed(out/'d180-phase0-negative-belt.npz',s=s,v=np.array([j]),phase=0.,
                                jets=raw[None],N=N[None],theta=theta)
    np.savez_compressed(out/'d180-phase0-whole-upper.npz',s=s,y=y,jets=jet,phase=0.)
    print('STRONG_NEW_REFERENCE_SAVED',count,len(y),errors.tolist(),flush=True)
    variables=[]
    for r in jet:
        X,Q,P,QQ,PQ,PP=np.moveaxis(r,1,0)
        A=np.stack([P,Q],axis=1);G=A@A.transpose(0,2,1)
        N=np.cross(P,Q);area=np.linalg.norm(N,axis=1)
        N/=area[:,None];B=np.stack([PP,PQ,QQ],axis=1)
        II=np.einsum('nki,ni->nk',B,N)
        Gamma=(B@A.transpose(0,2,1))@np.linalg.inv(G)
        dg=np.stack([np.stack([PP,PQ],axis=1)@A.transpose(0,2,1),
                     np.stack([PQ,QQ],axis=1)@A.transpose(0,2,1)])
        dg=dg+dg.transpose(0,1,3,2)
        GG=np.stack([G[:,0,0],G[:,0,1],G[:,1,1]],axis=1)
        K=(II[:,0]*II[:,2]-II[:,1]**2)/area**2
        variables.append(np.column_stack([GG,dg.transpose(1,0,2,3).reshape(count,8),
                       Gamma.reshape(count,6),II,K,ds(K[:,None])[:,0],area]))
    fields=np.array(variables)
    np.savez_compressed(out/'actual-intrinsic-reference.npz',s=s,y=y,fields=fields,clock=clocks)
    report=dict(angular=count,radial=len(y),cells=cells.tolist(),hard_defects=errors.tolist(),
        fields='Gss,Gsv,Gvv; d_s G full; d_v G full; Gamma_ss/sv/vv(each s,v); IIss,IIsv,IIvv; K,Ks,area',
        minima=fields.min(axis=(0,1)).tolist(),maxima=fields.max(axis=(0,1)).tolist())
    (out/'reference.json').write_text(json.dumps(report,indent=2))
    print('STRONG_INTRINSIC_GRID_COMPLETE',json.dumps(report),flush=True)
if __name__=='__main__':main(*sys.argv[1:])
