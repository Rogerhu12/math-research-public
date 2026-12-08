"""Apply the signed reference meridian to an explicit P6 trial before any congruence."""
import numpy as np


def action(bank, element, left, right, raw, parameter, body):
    """Return the ordinary endpoint covectors and the five derivative-dual squares."""
    LD=np.longdouble
    h=LD(right)-LD(left)
    y=np.stack(raw).astype(LD)
    q=y.copy()
    q[0]=(y[0]+y[1])/2
    q[1]=(y[1]-y[0])/2
    a=np.array(parameter,dtype=LD)
    rows=np.zeros_like(q)
    for node,w,der,val in zip(element.nodes,element.weights,element.der,element.val):
        v=val.astype(LD);d=der.astype(LD)
        v[0]=1;v[1]=LD(2)*LD(node)-1
        d[0]=0;d[1]=2
        z=np.sum(v[:,None,None]*q,axis=0)
        p=np.sum(d[:,None,None]*q,axis=0)/h
        D,S,X,flux,value=(x.astype(LD) for x in element.forms(bank,left+(right-left)*node))
        P=flux@a-D@p-S@z
        Q=value@a-S.T@p-X@z
        rows+=LD(w)*(d[:,None,None]*P+h*v[:,None,None]*Q)
    first=rows[0].copy()
    rows[0]=(first-rows[1])/2
    rows[1]=(first+rows[1])/2
    rows-=np.asarray(body,dtype=LD)
    mass=np.ones(y.shape[1],dtype=LD)/2;mass[0]=1
    inv=h*np.arange(3,12,2,dtype=LD)[:,None]/(4*mass[None,:])
    sq=np.sum(rows[2:]**2*inv[:,:,None],axis=(0,1))
    return np.array(rows[:2],float),np.array(sq,float)*(1+1e-10)+1e-145
