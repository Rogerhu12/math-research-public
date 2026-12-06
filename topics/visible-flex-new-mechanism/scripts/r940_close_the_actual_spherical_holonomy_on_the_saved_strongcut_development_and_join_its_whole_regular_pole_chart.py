"""Close the measured pole holonomy of the saved squared-distance development.

Use one true polar frame, spread its correction through an upper open collar,
and supply one regular Cartesian position and all six derivatives at the pole.
No scalar curvature solve or previous long meridian development is repeated.
"""
from pathlib import Path
from types import SimpleNamespace
import json
import numpy as np
from scipy.spatial.transform import Rotation
import squared as p
from squared import cap,Chunk,dot

def chart_path(start,goal,R,m):
    direction=goal-start;ts=np.linspace(0,1,9)
    xy=start[None]+ts[:,None,None]*direction[None]
    F,N=cap.pole_graph(xy[:,:,0],xy[:,:,1]);sh=xy.shape[:2]
    tab=p.encode(F.reshape(-1,6,3),N.reshape(-1,3),None,None,False,None);vs=[];ws=[]
    for ix in np.array_split(np.arange(len(tab)),max(1,(len(tab)+1999)//2000)):
        ch=Chunk(tab[ix],m.centers,m.scales);_,z=ch.solve(m.coef)
        tangent=F[:,:,1]*direction[None,:,0,None]+F[:,:,2]*direction[None,:,1,None]
        uv=dot(ch.E,tangent.reshape(-1,1,3)[ix]);b=z['h']-ch.b
        p0=uv[:,0]*b[:,0]+uv[:,1]*b[:,1];q0=uv[:,0]*b[:,1]+uv[:,1]*b[:,2]
        ws.append(np.cross(ch.E[:,0]*p0[:,None]+ch.E[:,1]*q0[:,None],ch.N));vs.append(z['V'])
    om=np.concatenate(ws).reshape(*sh,3)
    for i in range(0,8,2):
        dt=ts[i+2]-ts[i];w=dt*(om[i]+4*om[i+1]+om[i+2])/6+dt**2*np.cross(om[i],om[i+2])/12
        R=R@Rotation.from_rotvec(w).as_matrix()
    v=np.concatenate(vs).reshape(*sh,3)[-1]
    return (R@v[:,:,None])[:,:,0],R
def cartesian_jet(xz,anchor,m):
    def world(points):
        R=np.broadcast_to(anchor,(len(points),3,3)).copy()
        return chart_path(0*points,points,R,m)[0]
    h=2.e-5;u=np.array([h,0]);v=np.array([0,h]);C=world(xz)
    ax=world(xz+u);bx=world(xz-u);az=world(xz+v);bz=world(xz-v)
    return np.stack((C,(ax-bx)/(2*h),(az-bz)/(2*h),(ax-2*C+bx)/h**2,
        (world(xz+u+v)-world(xz+u-v)-world(xz-u+v)+world(xz-u-v))/(4*h*h),(az-2*C+bz)/h**2),axis=1)
def step(x,start,end):
    z=np.clip((x-start)/(end-start),0,1);d=end-start
    return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2/d,60*z*(1-z)*(1-2*z)/d**2
def strip(ref,old,w,start,end):
    n=ref.shape[1];freq=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n);freq[n//2]=0
    def ds(v,k):return np.fft.ifft(np.fft.fft(v,axis=1)*freq[None,:,None]**k,axis=1).real
    c,cp,cpp=step(ref[:,:,0,1],start,end);c1=cp*ref[:,:,1,1];c2=cpp*ref[:,:,1,1]**2+cp*ref[:,:,3,1]
    vec=c[:,:,None]*w[None];G=Rotation.from_rotvec(vec.reshape(-1,3)).as_matrix().reshape(*c.shape,3,3)
    moved=np.einsum('...ij,...kj->...ki',G,old,optimize=True)
    X=moved[:,:,0];P=moved[:,:,1];O=np.cross(w[None],X)
    Q=P+c1[...,None]*O
    QQ=moved[:,:,3]+2*c1[...,None]*np.cross(w[None],P)+c2[...,None]*O+c1[...,None]**2*np.cross(w[None],O)
    S=ref[:,:,2]+ds(X-ref[:,:,0],1);SS=ref[:,:,5]+ds(X-ref[:,:,0],2);QS=ref[:,:,4]+ds(Q-ref[:,:,1],1)
    return np.stack((X,Q,S,QQ,QS,SS),axis=2)
def resolve_pole(ref,F,anchor,m):
    xy=ref[:,:,[0,1,2,3,4,5]][:,:,:,[0,2]];r=np.linalg.norm(xy[:,:,0],axis=2);keep=(r<.033)&(ref[:,:,0,1]>4.60)
    v=xy[keep];G=cartesian_jet(v[:,0],anchor,m);Gv=G[:,1:3]
    d1=np.einsum('nij,njk->nik',v[:,1:3],G[:,1:3])
    second=np.einsum('nij,njk->nik',v[:,3:],Gv)
    for j,(a,b) in enumerate(((1,1),(1,2),(2,2))):
        second[:,j]+=G[:,3]*(v[:,a,0]*v[:,b,0])[:,None]+G[:,5]*(v[:,a,1]*v[:,b,1])[:,None]
        second[:,j]+=G[:,4]*(v[:,a,0]*v[:,b,1]+v[:,a,1]*v[:,b,0])[:,None]
    B=np.concatenate((G[:,:1],d1,second),axis=1);A=F[keep].copy();D=A-B
    r=r[keep];e=v[:,0]/r[:,None];ry=dot(e,v[:,1]);rs=dot(e,v[:,2])
    rr=[]
    for i,(a,b) in enumerate(((1,1),(1,2),(2,2))):
        g=dot(e,v[:,i+3])+(dot(v[:,a],v[:,b])-dot(e,v[:,a])*dot(e,v[:,b]))/r
        rr.append(g)
    z,zp,zpp=step(r,.013,.031)
    dw=[zp*ry,zp*rs];ddw=[zp*x+zpp*y for x,y in zip(rr,(ry*ry,rs*ry,rs*rs))]
    Y=B+z[:,None,None]*D
    Y[:,1]+=dw[0][:,None]*D[:,0];Y[:,2]+=dw[1][:,None]*D[:,0]
    for i,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        Y[:,3+i]+=ddw[i][:,None]*D[:,0]+dw[a][:,None]*D[:,1+b]+dw[b][:,None]*D[:,1+a]
    F[keep]=Y
    return F,dict(overlap_count=len(r),maximum_overlap=float(np.max(np.linalg.norm(A[:,0]-B[:,0],axis=1))))
def measure(ref,J):
    A=J[:,:,1:3];g=A@A.swapaxes(-1,-2);X0=ref[:,:,1:3];g0=X0@X0.swapaxes(-1,-2)
    inv=np.linalg.inv(np.linalg.cholesky(g0));d=inv@(g-g0)@inv.swapaxes(-1,-2);e=np.linalg.eigvalsh(d)
    N=np.cross(A[:,:,0],A[:,:,1]);N/=np.linalg.norm(N,axis=2)[...,None]
    N0=p.unpack(ref.reshape(-1,6,3)).reshape(*N.shape);N*=np.sign(dot(np.cross(X0[:,:,0],X0[:,:,1]),N0))[...,None]
    II=(J[:,:,[3,4,4,5]]@N[...,None]).reshape(*g.shape);L=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(L@II@L.swapaxes(-1,-2))
    j=np.unravel_index(np.argmax(abs(e)),e.shape);i=np.unravel_index(np.argmax(abs(k)),k.shape)
    return N,dict(gram=float(np.max(abs(e))),gram_at=ref[j[0],j[1],0].tolist(),peak=float(np.max(abs(k))),
        peak_at=ref[i[0],i[1],0].tolist(),minimum_support=float(np.min(dot(J[:,:,0],N))),area=float(np.min(np.linalg.det(g))))
def run(order,ref,ca,hard):
    old=np.load('stored/full-developed-sphere-'+str(order)+'.npz');s=old['s'];n=len(s)
    mr=ref[:,::len(ref[0])//n]
    if ca.shape[1]%n:raise ValueError('angular labels')
    mc=ca[:,::ca.shape[1]//n];endxy=mc[-1,:,0][:,[0,2]];mod=SimpleNamespace(coef=old['coeff'],centers=old['centers'],scales=old['scales'])
    pp,orient=chart_path(endxy,0*endxy,old['rotation_end'],mod);anchor=orient[0]
    diff=anchor@orient.swapaxes(1,2);v=Rotation.from_matrix(diff).as_rotvec()
    if np.max(np.linalg.norm(v,axis=1))>.9*np.pi:raise ValueError('single logarithm chart is not valid for this input')
    grid=np.linspace(-.026,.026,13);xx,zz=np.meshgrid(grid,grid,indexing='ij')
    pc=cartesian_jet(np.column_stack((xx.ravel(),zz.ravel())),anchor,mod);pN=np.cross(pc[:,2],pc[:,1]);pN/=np.linalg.norm(pN,axis=1)[:,None]
    HH=hard[::max(1,len(hard)//12),::max(1,len(hard[0])//192)]
    hn=p.unpack(HH.reshape(-1,6,3))
    result=[]
    for index,(low,high) in enumerate(((.35,4.2),(.4,3.18))):
        A=strip(mr,old['return_six'],v,low,high);B=strip(mc,old['cap_six'],v,low,high)
        B,extra=resolve_pole(mc,B,anchor,mod);na,ra=measure(mr,A);nb,rb=measure(mc,B)
        X=np.vstack((A[::3,::3,0].reshape(-1,3),B[::2,::3,0].reshape(-1,3),pc[:,0],HH[:,:,0].reshape(-1,3)))
        N=np.vstack((na[::3,::3].reshape(-1,3),nb[::2,::3].reshape(-1,3),pN,hn))
        stats=dict(order=order,low=low,high=high,raw_pole_spread=float(np.max(np.linalg.norm(pp-pp[0],axis=1))),
            angle=float(np.max(np.linalg.norm(v,axis=1))),returning=ra,cap=rb,pole=extra,
            ball=p.pair_gates(X,N,.946346),chart_seam=float(np.max(np.linalg.norm(B[0,:,0]-A[-1,:,0],axis=1))))
        result.append(stats)
        np.savez_compressed('out/global-corrected-cap-'+str(order)+'-'+str(index)+'.npz',s=s,return_six=A,
            cap_six=B,pole=pc,return_N=na,cap_N=nb,pole_N=pN,rotation_control=v,common_pole_frame=anchor)
        print('UNIFIED_POLE_WORLD',json.dumps(stats),flush=True)
    return result
def main():
    Path('out').mkdir(exist_ok=True)
    y,s,ref=p.as_radial_rings(.025);ca=np.load('cap/cut-cap-0-rectangular.npz')['jets']
    hard=np.load('actual-hard.npz')['jets'];n=hard.shape[1];om=2j*np.pi*np.fft.fftfreq(n,d=cap.PERIOD/n)
    hard=np.fft.ifft(np.fft.fft(hard,axis=1)*np.exp(om*.32*.025/.95)[None,:,None,None],axis=1).real
    result=[]
    for o in (1,2):
        result.extend(run(o,ref,ca,hard));Path('out/pole-closure.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
