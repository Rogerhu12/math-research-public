"""An entire-space radial diffeomorphism and local focal repairs shared by the initial time of one physical movie."""
import json
from pathlib import Path
import numpy as np
from r939_move_true_spindle_sections_and_the_entire_upper_disk_with_spatial_fields_selected_from_the_unmarked_closed_spectral_loads import Field

def base(W,N):
    T=W[[1,2]].transpose(1,0,2)
    H=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(-1,2,2,3)
    G=T@T.transpose(0,2,1);II=-np.einsum('ni,nabi->nab',N,H)
    Li=np.linalg.inv(np.linalg.cholesky(G));K=np.linalg.eigvalsh(Li@II@Li.transpose(0,2,1))
    return dict(X=W[0],T=T,acc=H,G=G,II=II,K=K,N=N)

def jets(F):
    return np.stack((F['X'],F['T'][:,0],F['T'][:,1],F['acc'][:,0,0],F['acc'][:,0,1],F['acc'][:,1,1]))

def radial(F,strength,op):
    X=F['X'];d=np.linalg.norm(X,axis=1)
    ids=np.flatnonzero((d>op['start_radius']) & (strength>0))
    if not len(ids):return F,0
    x=X[ids];p=F['T'][ids];h=F['acc'][ids];normal=F['N'][ids];r=d[ids]
    width=op['radial_width'];a=op['start_radius'];s=(r-a)/width;u=np.clip(s,0.,1.)
    eta=u**3*(10+u*(-15+6*u))
    eta1=30*u*u*(1-u)**2
    primitive=np.where(s>=1,s-.5,u**4*(2.5+u*(-3+u)))
    q=strength*(1-op['outer_slope'])
    f=r-q*width*primitive;v=1-q*eta;v1=-q*eta1/width
    scale=f/r;sp=(v-scale)/r;spp=(v1-2*sp)/r
    er=x/r[:,None]
    dr=p@er[...,None];dr=dr[...,0]
    dd=(p@p.transpose(0,2,1)-dr[:,:,None]*dr[:,None,:])/r[:,None,None]+np.einsum('nabd,nd->nab',h,er)
    g=sp[:,None]*dr
    d2=spp[:,None,None]*dr[:,:,None]*dr[:,None,:]+sp[:,None,None]*dd
    y=scale[:,None]*x
    t=scale[:,None,None]*p+g[:,:,None]*x[:,None,:]
    H=scale[:,None,None,None]*h+d2[:,:,:,None]*x[:,None,None,:]+g[:,:,None,None]*p[:,None,:,:]+p[:,:,None,:]*g[:,None,:,None]
    n=normal/scale[:,None]+((1/v-1/scale)*np.sum(normal*er,axis=1))[:,None]*er
    n/=np.linalg.norm(n,axis=1)[:,None]
    output={k:np.array(F[k],copy=True) for k in ('X','T','acc','G','II','K','N')}
    g2=t@t.transpose(0,2,1);II=-np.einsum('ni,nabi->nab',n,H);L=np.linalg.inv(np.linalg.cholesky(g2))
    for key,val in dict(X=y,T=t,acc=H,G=g2,II=II,K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1)),N=n).items():
        output[key][ids]=val
    return output,len(ids)

def step(F,fields,coeff,weight=1.):
    result={k:np.array(F[k],copy=True) for k in ('X','T','acc','G','II','K','N')}
    for f,w in zip(fields,coeff):
        a=w*weight
        if not a:continue
        ids=np.flatnonzero(np.sum((result['X']-f.C)**2,axis=1)<f.r**2)
        if not len(ids):continue
        local=f.apply({k:v[ids] for k,v in result.items()},a)
        for k in result:result[k][ids]=local[k]
    return result

def retained(z):
    return [Field(2,p,n,v,r,(0,1)) for p,n,v,r in zip(z['centers'],z['normals'],z['tangents'],z['radii'])],z['coeff']

def beta(t,t1):
    u=np.clip(t/t1,0.,1.)
    return 1-u**3*(10+u*(-15+6*u))

class Movie:
    def __init__(self,source,op,records):
        self.parent=source;self.op=op;self.layers=records

    def eval(self,t,x,u,second=True):
        original=self.parent.eval(t,x,u,True)
        w=beta(t,self.op['first_positive_time'])
        if w==0:return original if second else {k:v for k,v in original.items() if k!='acc'}
        F=base(jets(original),original['N'])
        F,_=radial(F,w,self.op)
        for fields,co in self.layers:F=step(F,fields,co,w)
        result=dict(original,**F);result['frame']=F['T'];result['I']=F['G']
        if not second:result.pop('acc',None)
        return result

    def hard(self,t):
        return self.parent.hard(t)
