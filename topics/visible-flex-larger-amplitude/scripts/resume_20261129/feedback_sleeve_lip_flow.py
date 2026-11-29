"""Physical signed-offset flow of R857 on the actual four-piece shell and its first variation."""
import numpy as np
import ruled_closed_core as director
import wide_density_lip_contacts as contacts

RADIUS=.1422
OFFSETS=np.linspace(-RADIUS,RADIUS,9)
LAMBDA=1200.


def dot(a,b):
    return np.sum(a*b,axis=-1)


def latitude(t,alpha):
    angle=np.mod(t,2*np.pi)
    b=np.full_like(angle,director.BETA);der=np.zeros_like(b)
    for half in (0.,np.pi):
        for kind,(c,w) in enumerate(zip((.055,.18,1.10+1.20*alpha),(.025,.06,.80))):
            d=angle-(c+half);active=abs(d)<w
            if np.any(active):
                v,p,_=director.profile(d[active],kind)
                b[active]+=v;der[active]+=p
    return b,der


def direction(j,orientation):
    u=j[...,1,:];v=j[...,2,:];g=np.cross(u,v);a=np.linalg.norm(g,axis=-1)
    if np.min(a)<1.e-12:
        raise ArithmeticError("actual material frame singular in signed-flow measurement")
    return orientation*g/a[...,None],a


def sector(F,n,delta,alpha,height):
    Y=F+delta*n
    R=np.hypot(Y[...,0],Y[...,1])
    if np.min(R)<1.e-10:
        raise ArithmeticError("actual offset reaches the cylindrical axis")
    er=np.stack((Y[...,0]/R,Y[...,1]/R,np.zeros_like(R)),axis=-1)
    et=np.stack((-er[...,1],er[...,0],er[...,2]),axis=-1)
    b,bp=latitude(np.arctan2(Y[...,1],Y[...,0]),alpha)
    h=np.tan(b);hp=(1+h*h)*bp
    x=R-1.5*np.cos(b)
    y=Y[...,2]-height+.235-R*h
    A=x*(dot(n,er)+h*n[...,2]);B=y*n[...,2]
    return er,et,b,bp,h,hp,x,y,R,A,B


def direction_value(er,h,x,y,n,lam):
    X=x[...,None]*er
    X[...,2]+=h*x+lam*y
    size=np.linalg.norm(X,axis=-1)
    if np.min(size)<1.e-12:
        raise ArithmeticError("actual R857 offset flow vanishes")
    unit=X/size[...,None]
    return dot(n,unit),unit,size


class Local(contacts.Local):
    def __init__(self,j,b,settings,scale,guide,old,late,extra,orientation,alpha,height,weight):
        super().__init__(j,b,settings,scale,guide,old,late,extra)
        self.base_cols=self.r.shape[-1]
        n,area=direction(j,orientation)
        u=j[...,1,:];v=j[...,2,:]
        best=np.full(n.shape[:-1]+(2,),np.inf)
        self.grads=np.zeros(n.shape[:-1]+(2,3,3))
        for delta in OFFSETS:
            er,et,beta,bp,h,hp,x,y,R,A,B=sector(j[...,0,:],n,delta,alpha,height)
            for k,lam in enumerate((1.,16.)):
                value,X,size=direction_value(er,h,x,y,n,lam)
                gx=(n-value[...,None]*X)/size[...,None]
                dx=dot(gx,er)+h*gx[...,2];dy=lam*gx[...,2]
                tau=x*(dot(gx,et)+hp*gx[...,2])+dx*1.5*np.sin(beta)*bp-dy*R*hp
                gY=(dx-dy*h)[...,None]*er+(tau/R)[...,None]*et
                gY[...,2]+=dy
                gn=X+delta*gY;gn=orientation*(gn-dot(gn,n)[...,None]*n)/area[...,None]
                g=np.stack((gY,np.cross(v,gn),np.cross(gn,u)),axis=-2)
                take=value<best[...,k]
                self.grads[...,k,:,:]=np.where(take[...,None,None],g,self.grads[...,k,:,:])
                best[...,k]=np.minimum(best[...,k],value)
        self.flow_min=float(np.min(best[...,1]))
        self.flow_min_unit=float(np.min(best[...,0]))
        weights=weight*scale*np.array([.35,1.])
        self.grads*=(-weights*(best<.015))[...,None,None]
        self.r=np.concatenate((self.r,weights*np.maximum(.015-best,0.)),axis=-1)

    def jvp(self,j,b):
        grad=np.sum(self.grads*j[...,None,:3,:],axis=(-2,-1))
        return np.concatenate((super().jvp(j,b),grad),axis=-1)

    def vjp(self,y):
        j,b=super().vjp(y[...,:self.base_cols])
        j[...,:3,:]+=np.sum(self.grads*y[...,self.base_cols:,None,None],axis=-3)
        return j,b

def scan(j,alpha,height,xi,psi,piece):
    n,_=direction(j,1.)
    records={}
    lower=0.;upper=None;weak=0
    for delta in OFFSETS:
        er,et,b,bp,h,hp,x,y,R,A,B=sector(j[...,0,:],n,delta,alpha,height)
        positive=B>0;negative=B<0
        if np.any(positive):lower=max(lower,float(np.max(-A[positive]/B[positive])))
        if np.any(negative):
            v=float(np.min(-A[negative]/B[negative]));upper=v if upper is None else min(v,upper)
        weak+=int(np.count_nonzero((B==0)&(A<=0)))
        for lam in (1.,16.,LAMBDA):
            value,_,_=direction_value(er,h,x,y,n,lam);raw=A+lam*B
            k=str(int(lam))
            for label,arr in (("minimum_normalized",value),("minimum_raw",raw)):
                old=records.setdefault(k,{}).get(label)
                ij=np.unravel_index(np.argmin(arr),arr.shape);v=float(arr[ij])
                if old is None or v<old["value"]:
                    records[k][label]=dict(value=v,piece=piece,material_x=float(piece+xi[ij[0]]),
                       material_psi=float(psi[ij[1]]),phase=float(alpha),offset=float(delta))
    return dict(weights=records,strict_lower=lower,strict_upper=upper,zero_B_nonpositive_A=weak,
                evaluated_signed_points=int(n[...,0].size*len(OFFSETS)))


def combine(left,right):
    if left is None:return right
    for k,items in right["weights"].items():
        for label,item in items.items():
            if item["value"]<left["weights"][k][label]["value"]:left["weights"][k][label]=item
    left["strict_lower"]=max(left["strict_lower"],right["strict_lower"])
    U=[x for x in (left["strict_upper"],right["strict_upper"]) if x is not None]
    left["strict_upper"]=min(U) if U else None
    left["zero_B_nonpositive_A"]+=right["zero_B_nonpositive_A"]
    left["evaluated_signed_points"]+=right["evaluated_signed_points"]
    return left
