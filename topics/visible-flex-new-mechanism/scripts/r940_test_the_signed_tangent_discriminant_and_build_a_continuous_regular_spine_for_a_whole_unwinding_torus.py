"""Certify failures at saved positive-amplitude phases and evaluate an explicitly
regular negative-amplitude continuous family, including the actual arclength change."""
import json,pathlib
from fractions import Fraction as F
import numpy as np
from scipy.interpolate import CubicSpline
import r940_keep_the_entire_spine_curvature_profile_while_unwinding_a_thick_closed_torus_and_measure_the_only_remaining_shear as sc
import r940_transport_an_actual_parallel_normal_frame_around_both_redistributed_spines_and_price_every_registered_meridian as bs
TAU=2*np.pi
def signs(rows):
    rootlo=F(5477225575051,10**13);rootup=F(5477225575052,10**13)
    assert rootlo**2<F(3,10)<rootup**2
    out=[]
    for j,row in enumerate(rows):
        a=F(3,10)*(1-F(j,24))
        if a<F(1,9):continue
        b=F.from_float(row['b']);pol=-81*a*a+45*a-5
        lo=40*rootlo*a*a+b*pol;up=40*rootup*a*a+b*pol
        out.append([j,int(lo>0)-int(up<0),float(lo),float(up)])
    return out
def axes(P,h,nq,m=6):
    t,grid,s,L,ell,C,kap,dk,s0p,ell0=P;b=-.495*h
    T,N,B,speed,kg,_=sc.tangent(t,h,b,m);turn=sc.integ(speed);ratio=turn[-1]/C
    o=CubicSpline(ell0,grid)(np.clip(turn[:-1]/ratio,0,C));f=sc.tangent(o,0,0,m)
    k0=f[3]/(bs.S*f[-1]);pos=sc.integ(T*(speed/(ratio*k0))[:,None])
    closure=np.linalg.norm(pos[-1]);pos-=np.linspace(0,1,len(pos))[:,None]*pos[-1];pos[-1]=pos[0]
    q=len(t)//4;pos-=pos[[0,q,2*q,3*q]].mean(axis=0);theta=CubicSpline(turn,grid)(ell*ratio)
    x=CubicSpline(grid,pos,bc_type='periodic')(theta);U0,hol=bs.normal_transport(T,len(t)//8)
    V0=CubicSpline(grid,np.vstack([U0,U0[:1]]),bc_type='periodic')(theta)
    T,N,B,r,gg,w=sc.tangent(theta,h,b,m);V0-=T*np.sum(T*V0,axis=1)[:,None];V0/=np.linalg.norm(V0,axis=1)[:,None]
    state=(x,T,N,B,V0,np.cross(T,V0),ratio*kap*gg,
        dict(closure=float(closure),normal_period=float(hol),angular_speed_min=float(speed.min()),ratio=float(ratio)))
    return tuple(list(P[:4])+[ell*ratio,C*ratio,kap*ratio,dk*ratio]+list(P[8:])),state
def main():
    old=json.load(open(next(pathlib.Path('.').rglob('complete-fixed-curvature-torus-transport-and-physical-geometry.json'))))
    tab=next(r for r in old if r['m']==6 and r['grid'][0]==1152)['phases']
    ds=signs(tab);flip=[[u,v] for u,v in zip(ds[:-1],ds[1:]) if u[1]*v[1]<0]
    result=[];save={};selected=None
    for ns,nq,steps in [(384,4096,41),(1080,12288,81)]:
        P=bs.prep(ns,nq);chords=[];Es=[];rows=[]
        for j,h in enumerate(np.linspace(0,1,steps)):
            Q,d=axes(P,h,nq);W=bs.six(Q,d,48);X=W[...,0,:];A=np.linalg.norm(W[...,1,:],axis=2);Es.append(A*A)
            mark=np.linalg.norm(X[ns//8]-X[5*ns//8],axis=-1);chords.append(mark)
            low=Q[3]/2-Q[5]/2;far,idx=bs.far(Q,d);diam=sc.diameter(d[0])+2
            intr=min([r['lower'] for r in rows]+[low]);farall=min([r['far'] for r in rows]+[far]);focall=min([r['axis_focal'] for r in rows]+[1/Q[6].max()])
            ok=(np.max(chords,axis=0)<intr-.01)&(np.min(chords,axis=0)>1.915)
            mat=abs(mark-chords[0])/2;ix=int(np.argmax(np.where(ok,mat,-1)))
            high=np.max(Es,axis=0);lo=np.min(Es,axis=0)
            rows.append(dict(j=j,h=float(h),macro=float(mat[ix]) if ok[ix] else -1.,ui=ix,mark0=float(chords[0][ix]),
              mark=float(mark[ix]),far=far,far_min=float(farall),remote_active=idx,axis_focal=float(1/Q[6].max()),
              focal_min=float(focall),lower=float(low),lower_min=float(intr),D=diam,image=float((diam-66/7)/2),
              center_peak=float(np.max((high-lo)/(high+lo))),**d[-1]))
        eligible=[a for a in rows if a['macro']>.3*9.5+.11 and a['image']>.1 and min(a['far_min'],a['focal_min'])>1.95+.003]
        best=min(eligible,key=lambda a:(a['center_peak'],a['j'])) if eligible else None
        result.append(dict(layout=[ns,nq,steps],end=rows[-1],best=best,rows=rows))
        if steps==81 and best:
            selected=best;P=bs.prep(192,12288);last=best['j'];inds=np.unique(np.rint(np.linspace(0,last,17)).astype(int))
            for i in inds:
                Q,d=axes(P,i/80,12288);save['six_'+str(i)]=bs.six(Q,d,48)
            save['retained_indices']=inds;save['last']=last;save['u_index']=best['ui']
    with open('continuous-regular-tangent-clock-and-whole-material-audit.json','w') as f:json.dump(dict(old_signs=ds,root_independent_sign_changes=flip,actual=result),f)
    if save:np.savez_compressed('complete-negative-amplitude-torus-fields-in-the-new-regular-clock.npz',**save)
    print('RESULT '+json.dumps(dict(flips=flip,checked_nodes=ds,rows=[dict(layout=r['layout'],end=r['end'],best=r['best'],
             max_ratio=max(q['ratio'] for q in r['rows']),min_ratio=min(q['ratio'] for q in r['rows'])) for r in result]),separators=(',',':')))
if __name__=='__main__':main()
