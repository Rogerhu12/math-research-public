"""Use the exact Enneper Cartesian infinitesimal bend and recompute each proposed finite disk."""
import json
import pathlib
import subprocess
import sys
import tempfile
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import leggauss
import develop
import costs

Q=.8352
CUT=.12
HEIGHT=2.0048
MODES=np.array([(.12,.15),(.22,.18),(.33,.18),(.44,.15),(.53,.15),(.60,.18),(.69,.13),(.76,.075)])
MC=len(MODES)*4
RAD=np.r_[0.,np.repeat(Q*np.array([.35,.67,1.]),24)]
U=np.r_[0.,np.tile(np.arange(24)*np.pi/12,3)]
U1=U+np.pi/4
PHASE=Rotation.from_rotvec([0,0,-np.pi/4]).as_matrix()
NAT=Rotation.from_rotvec([0,0,-np.pi/2]).as_matrix()
KR,KU=np.meshgrid(np.linspace(CUT,Q,36),np.arange(72)*2*np.pi/72,indexing='ij')
FLAT=KR.ravel();TU=KU.ravel()
K0=2/(1+FLAT**2)**2
KCAP=2.12
HLIM=(KCAP**2-K0*K0)/(2*KCAP)
BASE=np.zeros((len(MODES),4));BASE[5]=.30*np.array([1,-.65,-.85,.55])
BASE=BASE.ravel()
WALL=.35


def smooth(z):
    z=np.asarray(z)
    out=np.zeros(z.shape);out[z>=1]=1.;m=(z>0)&(z<1)
    x=z[m]
    v=1/(1-x)-1/x
    e=np.exp(-abs(v))
    out[m]=np.where(v>=0,1/(1+e),e/(1+e))
    return out


GRID=np.linspace(0.,1.06,32001)
AG=np.stack([smooth((GRID-a)/w) for a,w in MODES],axis=-1)
# f=a/(1+X^2)+integral 2X a/(1+X^2)^2, valid on both signed half-axes.
FG=AG/(1+GRID[:,None]**2)+cumulative_simpson(2*GRID[:,None]*AG/(1+GRID[:,None]**2)**2,x=GRID,axis=0,initial=0.)


def fields(x,y):
    sh=x.shape+(MC,)
    a=np.zeros(sh);b=np.zeros(sh);f=np.zeros(sh);g=np.zeros(sh)
    for j in range(len(MODES)):
        for t,axis,first,second in ((x,0,a,f),(y,2,b,g)):
            aa=np.interp(abs(t),GRID,AG[:,j]);ff=np.interp(abs(t),GRID,FG[:,j])
            for k,mask in ((0,t>=0),(1,t<0)):
                first[...,4*j+axis+k]=aa*mask;second[...,4*j+axis+k]=ff*mask
    ix=(1+x[...,None]**2)*f-a;iy=(1+y[...,None]**2)*g-b
    return a+y[...,None]**2*f+iy,b+x[...,None]**2*g+ix


def cart(x,y):
    return np.stack([x+x**3/3-x*y*y,y+y**3/3-y*x*x,2*x*y],axis=-1)


def response():
    z,w=leggauss(100)
    p=RAD[:,None]*(1+z)/2;weights=RAD[:,None]*w/2
    c=np.cos(U1+np.pi/4);s=np.sin(U1+np.pi/4)
    x=p*c[:,None];y=p*s[:,None];D=1+p*p
    A,B=fields(x,y)
    fx=np.stack([1+x*x-y*y,-2*x*y,2*y],axis=-1)
    fy=np.stack([-2*x*y,1-x*x+y*y,2*x],axis=-1)
    V=4*(B[...,None]*s[:,None,None,None]*fx[:,:,None,:]-A[...,None]*c[:,None,None,None]*fy[:,:,None,:])/D[:,:,None,None]**2
    end=cart(RAD*c,RAD*s)
    W=np.einsum('ij,ijkd->ikd',weights,V)
    pos=np.einsum('ij,ijkd->ikd',weights,np.cross(V,(end[:,None,:]-cart(x,y))[:,:,None,:]))
    rot_pos=pos@NAT.T;rot_W=W@NAT.T
    base,E=develop.analytical(RAD,U1,0.)
    n=E[:,:,2]@PHASE.T
    dn=np.cross(rot_W,n[:,None,:])
    a,b=fields(FLAT*np.cos(TU+np.pi/4),FLAT*np.sin(TU+np.pi/4))
    dH=2*(a+b)/(1+FLAT[:,None]**2)**2
    return (base@PHASE.T,n,np.zeros(len(FLAT))), (rot_pos.transpose(0,2,1),dn.transpose(0,2,1),dH)


def cap_values(chart,r,u):
    ss,su,uu=develop.matrix(chart,r,u)[2:5]
    return (ss+uu)/2


def actual(root,x,level,nr,name,out,save=False):
    coef=x.reshape(-1,4)
    with tempfile.TemporaryDirectory() as tmp:
        d=pathlib.Path(tmp); pref=d/'disk';mfile=d/'control'
        np.savetxt(mfile,np.c_[MODES,coef],header=str(len(MODES)),comments='',fmt='%.17g')
        for i in [-1,1]:
            for j in [-1,1]:
                subprocess.run(['./axis_model',str(pref)+f'-{i}-{j}',str(CUT),str(Q-CUT),'0',str(level),
                                str(i),str(j),'0','1.09',str(mfile)],check=True,capture_output=True)
        develop.prior.Q=CUT;develop.prior.WIDTH=Q-CUT
        chart=develop.PhysicalChart(pref,level)
        u=U1[1:25]
        radii=np.unique(np.r_[np.linspace(CUT,Q,nr+1),np.unique(RAD[1:])])
        frame=np.tile(np.eye(3),(24,1,1));dx=np.zeros((24,3))
        pos=[np.zeros((1,3))];nor=[np.array([[0.,0.,1.]])]
        for i,radius in enumerate(radii):
            vals,old=develop.analytical(radius,u,0.)
            if radius in RAD[1:]:
                pos.append((vals+dx)@PHASE.T);nor.append((frame@old)[:,:,2]@PHASE.T)
            if i+1==len(radii):break
            h=radii[i+1]-radius; mid=radius+h/2;D=1+mid*mid
            oldmid=develop.analytical(mid,u,0.)[1]
            da,db=develop.matrix(chart,mid,u)[:2]
            axis=(oldmid@np.stack([db,-da,np.zeros(24)],axis=-1)[:,:,None])[:,:,0]*(D*h)
            middle=frame@Rotation.from_rotvec(axis/2).as_matrix()
            dx+=h*D*((middle-np.eye(3))@oldmid[:,:,0,None])[:,:,0]
            frame=frame@Rotation.from_rotvec(axis).as_matrix()
        xyz=np.concatenate(pos);normal=np.concatenate(nor)
        mean=cap_values(chart,FLAT,TU)
        if save:
            y=develop.world(chart,dict(square=CUT,outer=Q,height=HEIGHT),192,512)
            np.savez_compressed(out/(name+'-disk.npz'),**y)
            np.savetxt(out/(name+'-axis.txt'),np.c_[MODES,coef],header=str(len(MODES)),comments='',fmt='%.17g')
        assert xyz.shape==(73,3) and normal.shape==(73,3)
        return xyz,normal,mean


def pack(v):
    return np.concatenate([t.ravel() for t in v])


def reshape(d):
    return d[:219].reshape(73,3,-1),d[219:438].reshape(73,3,-1),d[438:]


def state(m,Y,A,b):
    m.X,m.N=Y[:2]
    g=m.values(A,b)
    H=Y[2]; hair=np.max(abs(H)-HLIM)
    return max(float(g.max()),WALL*float(hair)),g,hair


def main(phys,previous,original,folder):
    out=pathlib.Path(folder);out.mkdir(exist_ok=True,parents=True)
    data=np.load(phys);record=np.load(previous)
    m=costs.Model.__new__(costs.Model)
    m.Y=data['lower'];m.M=data['lower_normals'];m.prices=data['prices'];m.lower_loss=costs.normal_loss(m.M[:,2])
    A=record['A'];b=record['pole']
    zero,der=response();D0=np.concatenate([d.reshape(-1,MC) for d in der])
    direction=np.sin(np.arange(MC)+.31);direction/=np.linalg.norm(direction)
    eps=.0006
    plus=actual(None,eps*direction,250,112,'fd-plus',out)
    minus=actual(None,-eps*direction,250,112,'fd-minus',out)
    diffs=[]
    for i in range(3):
        direct=der[i]@direction
        diff=(plus[i]-minus[i])/(2*eps)
        diffs.append([float(np.max(abs(diff-direct))),float(np.max(abs(direct)))])
    print('EXACT_ZERO_BENDING_RESPONSE_CHECK',json.dumps(diffs),flush=True)
    if max(a/max(b,1e-10) for a,b in diffs)>.015:
        raise ArithmeticError('independent Fréchet direction disagrees')
    develop.prior.Q=.60;develop.prior.WIDTH=Q-.60
    orig=develop.PhysicalChart(pathlib.Path(original),640)
    mask=FLAT>.60
    h0=np.zeros(len(FLAT));h0[mask]=cap_values(orig,FLAT[mask],TU[mask])
    x=BASE.copy();Y=(data['X'],data['N'],h0)
    D=D0.copy();D+=np.outer(pack(Y)-pack(zero)-D@x,x)/(x@x)
    res,g,hm=state(m,Y,A,b)
    print('INITIAL_ACTUAL_SOURCE',res,float(g.max()),float(hm),'mixed_source_slope',np.linalg.norm(pack(Y)-pack(zero)-D0@x),flush=True)
    hist=[];accepted=0;trust=.24;trustpose=.070
    for k in range(18):
        pm,nm,hmatrix=reshape(D)
        rows=costs.active(g,135);rr=tuple(rows.T)
        j,gx,gn=m.gradients(A,b,rows)
        worldp=np.einsum('nd,ndk->nk',gx@A,pm[rows[:,1]])
        worldn=np.einsum('nd,ndk->nk',gn@A,nm[rows[:,1]])
        deriv=np.c_[worldp+worldn,j]
        qlin=np.c_[hmatrix,np.zeros((len(hmatrix),6))]*WALL
        cuts=np.vstack([deriv,qlin,-qlin]);base=np.r_[g[rr],WALL*(Y[2]-HLIM),WALL*(-Y[2]-HLIM)]
        lp=linprog(np.r_[np.zeros(MC+6),1.],A_ub=np.c_[cuts,-np.ones(len(cuts))],b_ub=-base,
                   bounds=[(max(-trust,-1.05-v),min(trust,1.05-v)) for v in x]+[(-trustpose,trustpose)]*6+[(None,None)],method='highs')
        if not lp.success:raise ValueError(lp.message)
        direction=lp.x[:-1];take=False
        # Stage every changed physical field at the fixed geometry before scoring acceptance.
        for amplitude in [1.,.5,.25,.125,.0625]:
            v=direction[:MC]*amplitude
            newA=Rotation.from_rotvec(direction[MC:MC+3]*amplitude).as_matrix()@A;newb=b+direction[-3:]*amplitude
            try:Y1=actual(None,x+v,140,72,'trial',out)
            except (ValueError,ArithmeticError,RuntimeError,subprocess.CalledProcessError,IndexError) as ex:
                hist.append([k,amplitude,str(ex)[:180]]);continue
            score,gg,he=state(m,Y1,newA,newb)
            hist.append([k,amplitude,score,float(gg.max()),float(he)])
            if score < res-2e-6:
                diff=pack(Y1)-pack(Y)
                if v@v>1e-15:D+=np.outer(diff-D@v,v)/(v@v)
                x=x+v;Y=Y1;A=newA;b=newb;res=score;g=gg;take=True;accepted+=1
                np.savez_compressed(out/f'accepted-{accepted}.npz',x=x,A=A,pole=b,X=Y[0],N=Y[1],mean=Y[2],all_gate=g)
                trust=min(.30,trust*(1.18 if amplitude>=.5 else .81))
                trustpose=min(.11,trustpose*(1.18 if amplitude>=.5 else .81))
                print('ACTUAL_ACCEPT',k,accepted,amplitude,res,float(g.max()),float(he),flush=True)
                break
        if not take:
            m.X,m.N=Y[:2];trust*=.40;trustpose*=.50
        if trust<.0015 or res<-.0005:break
    np.savez_compressed(out/'exact-zero-profile-response.npz',rad=RAD,u=U,mean_r=FLAT,mean_u=TU,DX=der[0],DN=der[1],DH=der[2])
    results=[]
    if accepted:
        for lev,nr in [(280,144),(560,288)]:
            yf=actual(None,x,lev,nr,'chosen-'+str(lev),out,save=(lev==560))
            val,gg,he=state(m,yf,A,b)
            rec=dict(level=lev,merit=val,pose_point_gate=float(gg.max()),mean_over=float(he),
                     max_curvature=float(np.max(abs(yf[2])+np.hypot(K0,yf[2]))),
                     absolute_displacement=float(np.linalg.norm(yf[0]-zero[0],axis=1).max()),
                     normal_change=float(np.linalg.norm(yf[1]-zero[1],axis=1).max()),
                     worst=[int(i) for i in np.unravel_index(np.argmax(gg),gg.shape)])
            np.savez_compressed(out/f'held-{lev}.npz',x=x,A=A,pole=b,X=yf[0],N=yf[1],mean=yf[2],all_gate=gg)
            results.append(rec);print('HELD_CONTROLLED_DISK',json.dumps(rec),flush=True)
    log=dict(accepted=accepted,trace_nodes=MODES.tolist(),held=results,history=hist)
    (out/'result.json').write_text(json.dumps(log,allow_nan=False))
    print('DONE_ACTUAL_INVERSE',accepted,res,flush=True)

if __name__=='__main__':main(*sys.argv[1:])
