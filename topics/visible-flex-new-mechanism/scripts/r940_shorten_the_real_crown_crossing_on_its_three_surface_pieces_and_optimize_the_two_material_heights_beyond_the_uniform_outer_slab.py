"""Select genuine new material stations by optimizing a real initial path on the same physical crown."""
import json,math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import basecloud as old
g=old.g;L=g.PERIOD
RR=.9979996;RT=.99779999999
XI=np.sqrt(.999999/1.000001);S=3.991;CZ=3.1212
def norm(x):return np.linalg.norm(x,axis=-1)
def wrap(x):return (x+L/2)%L-L/2
def radius(y):
    # The whole original vertical segment can be projected onto the smooth
    # surface. This applies to individual meridians beyond the uniform slab.
    ell=np.maximum(y-.30,.005);a=.25;b=ell/XI+2e-12;c=(a+ell)*XI-2e-12;lo=ell*XI-2e-12
    d=2*np.arcsin(np.minimum(1.,np.sqrt(np.maximum(0,(np.cosh((a+b)/RT)-np.cosh(c/RT))/(2*np.sinh(a/RT)*np.sinh(lo/RT))))))
    v=np.minimum(np.pi/2,d+b/RT)
    return RT*(np.cos(d)-np.cos(v))+np.maximum(0,b-(np.pi/2-d)*RT)
class Chain:
    def __init__(self,Z,base,lam,split):
        self.body=g.Body(old.LAM);self.term=g.Body(lam);self.lam=lam
        tags=Z[base+'_labels'].copy();tags[tags=='mark']='wall'
        p=Z[base+'_meridian_or_roof_x'];q=Z[base+'_height_angle_or_roof_z'];data=np.c_[p,q].copy()
        longitudinal=tags!='roof'
        l=data[longitudinal,0];C,Q,b,P,n0,ph,v=old.geometry(self.body,l)
        data[longitudinal,1]/=np.where(tags[longitudinal]=='fan',ph,b)
        if split:
            allp=[];alltags=[]
            for i in range(len(tags)-1):
                allp.append(data[i]);alltags.append(tags[i])
                if tags[i]==tags[i+1]:
                    pair=data[i+1]-data[i]
                    if tags[i]!='roof':pair[0]=wrap(pair[0])
                    allp.append(data[i]+pair/2);alltags.append(tags[i])
            data=np.array(allp+[data[-1]]);tags=np.array(alltags+[tags[-1]])
        self.tags=tags;self.a=data;self.long=tags!='roof';self.fan=tags=='fan';self.wall=tags=='wall';self.roof=tags=='roof'
        self.n=len(data);lower=data.copy();upper=data.copy()
        lower[self.long,0]-=.68;upper[self.long,0]+=.68;lower[self.long,1]=0;upper[self.long,1]=1
        if self.roof.any():
            ref=np.linspace(0,L,2048,endpoint=False);Q=old.geometry(self.body,ref)[1][:,[0,2]]
            d=cKDTree(Q).query(data[self.roof])[0]-L/2048-.004
            step=np.maximum(.001,np.minimum(.46,.60*d));lower[self.roof]-=step[:,None];upper[self.roof]+=step[:,None]
        self.lo=lower;self.hi=upper
    def field(self,B):
        B=B.reshape(self.n,2);X=np.empty((self.n,3))
        field=old.geometry(self.body,B[self.long,0]%L);C,Q,b,P,n0,ph,v=field;lf=self.fan[self.long]
        W=C.copy();h=B[self.long,1]*b;W[:,1]+=h
        if np.any(lf):
            t=ph[lf]*B[self.fan,1];W[lf]=P[lf]+old.R*(n0[lf]*np.cos(t)[:,None]+v[lf]*np.sin(t)[:,None])
        X[self.long]=W
        if self.roof.any():
            p=B[self.roof];b=np.sqrt(S*S-p[:,0]**2-(p[:,1]-CZ)**2)
            X[self.roof]=np.array([0.,0.,CZ])+(1+old.R/S)*np.c_[p[:,0],b,p[:,1]-CZ]
        return X,h[[0,-1]]
    def geometry(self,B):
        X,h=self.field(B);term=self.term.eval(B[[0,-1],0],np.zeros(2))
        Y=term[0];d=Y[1]-Y[0];ch=norm(d);delta=np.diff(X,axis=0);length=norm(delta)
        actual=np.sum(2*RR*np.arcsin(np.minimum(.999999,length/(2*RR))))
        excess=ch-np.sum(radius(h))-actual/XI
        return X,h,term,d,ch,delta,length,actual,excess
    def target(self,raw,w):
        B=raw.reshape(self.n,2);X,h,T,vec,ch,delta,l,actual,gap=self.geometry(B)
        q=np.maximum(l,1e-9);short=np.sqrt(np.maximum(.02,1-(q/(2*RR))**2))
        work=1/(XI*short)+w*2*(q-np.mean(q))+50*np.maximum(q-1.65,0)
        cost=-gap+w*np.sum((q-q.mean())**2)+25*np.sum(np.maximum(q-1.65,0)**2)
        grad=np.zeros_like(X);e=delta*(work/q)[:,None];grad[:-1]-=e;grad[1:]+=e
        # Both moving ends have their actual height-dependent horizontal error.
        dh=2e-6;dy=(radius(h+dh)-radius(h-dh))/(2*dh)
        # Keep varied endpoint heights inside the stated finite hinge domain.
        cost+=30*np.sum(np.maximum(.53-h,0)**2+np.maximum(h-1.85,0)**2)
        dy+=60*(np.maximum(h-1.85,0)-np.maximum(.53-h,0))
        out=np.zeros_like(B)
        for j in (0,1):
            e=np.zeros_like(B);e[:,j]=dh
            xp,hp=self.field(B+e);xm,hm=self.field(B-e)
            out[:,j]=np.sum(grad*(xp-xm),axis=1)/(2*dh)
            out[[0,-1],j]+=dy*(hp-hm)/(2*dh)
        sg=np.array([1.,-1.]);out[[0,-1],0]+=sg*np.einsum('ij,j->i',T[1],vec/ch)
        return cost,out.ravel()
    def read(self,B):
        X,h,T,vec,ch,delta,l,actual,gap=self.geometry(B)
        val=B.copy();co=old.geometry(self.body,B[self.long,0]%L)
        val[self.long,1]*=np.where(self.tags[self.long]=='fan',co[5],co[2])
        val[self.long,0]%=L
        return dict(heights=h.tolist(),meridians=val[[0,-1],0].tolist(),curve_ray_max=max(l),chord=float(ch),
                    certified_form_screen=float(gap),path=float(actual),radii=radius(h).tolist(),
                    n=len(B)),dict(xyz=X,labels=self.tags,meridian_or_roof_x=val[:,0],height_angle_or_roof_z=val[:,1])
def main():
    out=Path('out');out.mkdir(exist_ok=True);Z=np.load('high.npz');rows=[];archive={}
    for i,(phase,height,split) in enumerate(((.82,1.08,False),(.825,1.23,False),(.82,1.2,True),(.84,1.23,True))):
        c=Chain(Z,'0.8150',phase,split);B=c.a.copy()
        h=c.field(B)[1];B[[0,-1],1]*=height/h;best=(-1e8,B.copy())
        for w,nit in ((.07,240),(.006,320),(.0003,350)):
            opt=minimize(lambda x:c.target(x,w),B.ravel(),method='L-BFGS-B',jac=True,bounds=list(zip(c.lo.ravel(),c.hi.ravel())),
                         options=dict(maxiter=nit,ftol=2e-13,gtol=2e-6,maxcor=22,maxls=24))
            B=opt.x.reshape(c.n,2);rec,fields=c.read(B)
            if rec['certified_form_screen']>best[0]:best=(rec['certified_form_screen'],B.copy())
        rec,fields=c.read(best[1]);rec.update(index=i,phase=phase)
        for k,v in fields.items():archive[f'fit{i}_'+k]=v
        rows.append(rec);np.savez_compressed(out/'new-independent-shoulders-and-actual-shortened-crown-curves.npz',**archive)
        (out/'individually-optimized-wall-heights.json').write_text(json.dumps(rows,indent=2))
        print('ACTUAL_CROWN_SHOULDER_HEIGHT_AND_TRUE_PATH_VARIATION',json.dumps(rec),flush=True)
if __name__=='__main__':main()
