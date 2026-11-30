"""Check the moving physical frame, its metric derivative, and its banded normal equations."""
import importlib.util
from pathlib import Path
import numpy as np


def module(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v);return v


B=module('3f95_short_waist_moving_frame_positions')
L,N=B.L,B.N


def value(S,c,z,modes,j,t,u):
    s=S.m
    r,z0,A,D,C,rt,zt,At,Dt,Ct=[a[0] for a in s.base(j,np.array([t]))]
    er=np.array([np.cos(u),np.sin(u),0.]);et=np.array([-np.sin(u),np.cos(u),0.]);ez=np.array([0.,0.,1.])
    cn,sn=np.cos(3*u),np.sin(3*u)
    V=rt*er+zt*ez+s.eps*(At*cn*er+Dt*sn*et+Ct*cn*ez)
    U=r*et+s.eps*(8*D*sn*er-3*C*sn*ez)
    rs=S.factors(j,np.array([t]))
    af=[N.A.J.fs(np.array([u]),S.ks,d)[0] for d in (0,1)]
    for a,b,y in ((1,0,V),(0,1,U)):
        shape=rs[a].toarray()[0,:,None]*af[b][None,:]
        y+=shape.ravel()@c
    t1=V/np.linalg.norm(V)
    n=np.cross(V,U);n/=np.linalg.norm(n)
    axes=np.stack([t1,np.cross(n,t1),n])
    amp=rs[0].toarray()[0]@z
    k=0;Y=np.zeros(3)
    for axis,frame in enumerate(axes):
        for freq in range(axis==1,modes+1):
            f=np.sin(3*freq*u) if axis==1 else np.cos(3*freq*u)
            Y+=amp[k]*f*frame;k+=1
    return Y


def main():
    m=N.A.O.Outer();S=N.Eq.space(N.A,m,12,np.arange(1,16),3)
    rng=np.random.default_rng(71203);p=N.Physical(S)
    c=p.pack(rng.normal(size=(S.nr,p.n))*.00003)
    g=L.J2.replace(N.A.Grid(S,23,72,.317))
    N.D.install(g,c);ob=g.evaluate(c,True)
    mesh=B.Local(g,c,4);x=rng.normal(size=mesh.shape)*.002
    X,Xs,Xu=mesh.displacement(x);H,b=mesh.equations(ob,12.)
    nsec=6;row=nsec*mesh.nu+5;j,t,u=g.labels[row]
    h=2e-6
    get=lambda a,b:value(S,c,x,4,j,a,b)
    errors=[np.max(abs(X[nsec,5]-get(t,u))),np.max(abs(Xs[nsec,5]-(get(t+h,u)-get(t-h,u))/(2*h))),
            np.max(abs(Xu[nsec,5]-(get(t,u+h)-get(t,u-h))/(2*h)))]
    _,r,v,u,pks=ob
    vs=Xs.reshape(-1,3)*g.l[:,None];us=Xu.reshape(-1,3)*g.m[:,None]
    strain=np.column_stack([B.dot(v,vs),(B.dot(v,us)+B.dot(u,vs))/np.sqrt(2),B.dot(u,us)])
    w=1+12*(pks/pks.max())**4;z=x.ravel()
    h2=H[0]@(z*z)+2*sum(H[i,:-i]@(z[i:]*z[:-i]) for i in range(1,len(H)))
    errors+=[abs(h2-np.sum(w[:,None]*strain**2)),abs(b@z-np.sum(w[:,None]*r*strain))]
    if max(errors)>2e-8:raise ArithmeticError(('physical frame first jets and normal equations',errors))
    print('true moving-frame P/V/U and banded derivatives',errors)


if __name__=='__main__':main()
