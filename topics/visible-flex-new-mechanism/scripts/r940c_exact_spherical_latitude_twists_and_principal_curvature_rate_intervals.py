"""Exact area-preserving twists of the actual spherical directions, their two physical derivatives, and both principal curvatures."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import power,dotjets,times
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def axis_cross(a,Y):return np.cross(a,Y)
def scalar(A,B):return np.sum(A*B,axis=-1)


class Rate:
    def __init__(self,axis,lower,extra=()):
        self.axis=np.asarray(axis,dtype=float);self.axis=self.axis/np.linalg.norm(self.axis)
        self.lower=float(lower);self.knots=np.unique(np.r_[np.linspace(lower,1.,12),extra]);self.knots=self.knots[(self.knots>=lower)&(self.knots<=1.)]
        k=np.r_[[lower]*3,self.knots,[1.]*3];n=len(k)-4
        self.b=BSpline(k,np.eye(n)[:,3:],3,extrapolate=False);self.count=n-3
    def matrix(self,s):
        x=np.clip(s,self.lower,1.);take=(s>self.lower)[:,None]
        return tuple(self.b(x,nu=j)*take for j in range(3))


def ingredients(Y,c,axis):
    Z=Y.copy();Z[:,0]-=c
    P=times(power(dotjets(Z,Z),-.5),Z);a=P@axis
    K=axis_cross(axis,Z)
    return Z,a,K


def prim(Y,c,axis):
    Z,s,K=ingredients(Y,c,axis);v=K[:,0];t=Z[:,1:3];ds=s[:,1:3]
    U=ds[:,:,None]*v[:,None,:]
    G=np.cross(U[:,0],t[:,1])+np.cross(t[:,0],U[:,1])
    W=np.cross(t[:,0],t[:,1]);d2=s[:,3:6]
    left=(0,0,1);right=(0,1,1);l=ds[:,left];r=ds[:,right]
    h1=l[:,:,None]*K[:,(1,2,2)]+r[:,:,None]*K[:,(1,1,2)]+d2[:,:,None]*v[:,None]
    ha=(l*r)[:,:,None]*v[:,None]
    h2=(l*r)[:,:,None]*axis_cross(axis,v)[:,None]
    return dict(Z=Z,s=s[:,0],T=t,Dt=U,H=Z[:,3:6],H1=h1,Ha=ha,H2=h2,W=W,DW=G)


def raw(data,w,wp):
    t=data['T']+w[:,None,None]*data['Dt'];H=data['H']+w[:,None,None]*data['H1']+wp[:,None,None]*data['Ha']+w[:,None,None]**2*data['H2']
    return t,H


def rotate(x,axis,f):
    cs=np.cos(f)[:,None,None];sn=np.sin(f)[:,None,None]
    return cs*x+sn*np.cross(axis,x)+(1-cs)*(x@axis)[:,:,None]*axis


def transform(Y,c,rate,co):
    z=Y[:,0]-c;sv=(z@rate.axis)/np.linalg.norm(z,axis=1);keep=sv>rate.lower
    if not np.any(keep) or not np.any(co):return Y
    d=prim(Y[keep],c,rate.axis);B,D,J=rate.matrix(d['s'])
    T,H=raw(d,D@co,J@co);V=d['Z'].copy();V[:,1:3]=T;V[:,3:6]=H
    ret=Y.copy();ret[keep]=rotate(V,rate.axis,B@co);ret[keep,0]+=c
    return ret


class Twist:
    def __init__(self,base,center,rates,controls):
        self.base=base;self.center=np.asarray(center);self.rates=rates;self.controls=controls
    def six(self,k,t,p):
        Y=self.base.six(k,t,p)
        for r,q in zip(self.rates,self.controls,strict=True):Y=transform(Y,self.center,r,q)
        return Y


def eig(A,G):
    L=np.linalg.inv(np.linalg.cholesky(G));e,V=np.linalg.eigh(L@A@L.swapaxes(1,2))
    return e,L.swapaxes(1,2)@V


def directions(observed,center):
    support=np.array([0.,0.,1.24])-center;d=np.linalg.norm(support)
    if d<=1.14:raise ValueError('center in enclosure of stationary cap')
    h=support/d;half=np.arcsin(1.14/d);axes=[]
    for P,U,T in observed:
        before=len(axes)
        for e0 in (U,T,np.cross(P,U)):
            e=e0-P*(P@e0);n=np.linalg.norm(e)
            if n<1e-9:continue
            e/=n
            for angle in (-.38,.38):
                if len(axes)>=before+3:break
                axis=P*np.cos(angle)+e*np.sin(angle);axis/=np.linalg.norm(axis)
                mx=np.cos(max(0.,np.arccos(np.clip(axis@h,-1,1))-half))
                lo=min(1.,mx+.0015);at=float(axis@P)
                if lo>=at-.009 or any(axis@q.axis>.976 for q in axes):continue
                axes.append(Rate(axis,lo,(max(lo+.002,at-.035),at,min(.996,at+.026))))
    return axes[:18]


@measured('exact_solid_angle_preserving_spherical_twist_limited_whole_material_curvature_model')
def samples(world,gs,rows,c):
    Y=[];Gs=[];info=[];obs=[];starts=[]
    for group,r in zip(gs,rows,strict=True):
        for kind in ('curvature_site','eta_site'):
            k,t,p=r[kind];z=world.six(k,np.array([t]),np.array([p]))[0]
            v=z[0]-c;v/=np.linalg.norm(v)
            starts.append((abs(r['max_principal']) if kind=='curvature_site' else r['eta'],kind,v,z[1],z[2]))
        for k,t,p,g in group:
            z=world.six(k,t,p);T=z[:,1:3];metric=T@T.swapaxes(1,2);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
            H=scalar(z[:,3:6],N[:,None])[:,[0,1,1,2]].reshape(-1,2,2);cur=eig(H,metric)[0]
            sg=np.sqrt(g);B=T/sg[:,:,None];e=np.linalg.eigvalsh(B@B.swapaxes(1,2))-1
            i=np.unique(np.r_[np.argsort(abs(e).max(axis=1))[-26:],np.argsort(abs(cur).max(axis=1))[-30:],
                              np.linspace(0,len(t)-1,min(22,len(t)),dtype=int)])
            Y.append(z[i]);Gs.append(g[i]);info.extend((k,float(t[h]),float(p[h])) for h in i)
    for kind in ('curvature_site','eta_site'):
        block=[a for a in starts if a[1]==kind]
        for _,_,p,u,t in sorted(block,key=lambda a:-a[0]):
            if any(p@v[0]>.989 for v in obs):continue
            obs.append((p,u,t))
            if len(obs)>=7:break
    return np.concatenate(Y),np.vstack(Gs),info,directions(obs,c)


def evaluate(d,M,rate,q,tau,with_J=True):
    B,S,C=rate.matrix(d['s']);speed=S@q;acc=C@q;T,H=raw(d,speed,acc)
    W=d['W']+speed[:,None]*d['DW'];area=np.linalg.norm(W,axis=1);N=W/area[:,None]
    I=T@T.swapaxes(1,2);jj=scalar(H,N[:,None])[:,[0,1,1,2]].reshape(-1,2,2)
    cur,U=eig(jj,I);met,V=eig(I,M)
    vals=np.column_stack((-cur[:,0]*tau,cur[:,1]*tau,1-met[:,0],met[:,1]-1))
    if not with_J:return vals,None
    Nw=(d['DW']-scalar(N,d['DW'])[:,None]*N)/area[:,None]
    j1=(scalar(H,Nw[:,None])+scalar(d['H1']+2*speed[:,None,None]*d['H2'],N[:,None]))[:,[0,1,1,2]].reshape(-1,2,2)
    ja=scalar(d['Ha'],N[:,None])[:,[0,1,1,2]].reshape(-1,2,2)
    h1=T@d['Dt'].swapaxes(1,2)+d['Dt']@T.swapaxes(1,2)
    uv=lambda v,B:np.einsum('ni,nij,nj->n',v,B,v)
    out=[]
    for j,sgn in ((0,-1.),(1,1.)):
        v=U[:,:,j];w=uv(v,j1)-cur[:,j]*uv(v,h1);a=uv(v,ja)
        out.append(sgn*tau*(w[:,None]*S+a[:,None]*C))
    for j,sgn in ((0,-1.),(1,1.)):
        out.append(sgn*uv(V[:,:,j],h1)[:,None]*S)
    return vals,out


@measured('spherical_axis_rate_and_rate_prime_full_three_Gram_and_both_principal_separation')
def solve_axis(Y,g,c,rate,tau,eta0,k0):
    n=rate.count;d=prim(Y,c,rate.axis);M=np.zeros((len(g),2,2));M[:,0,0]=g[:,0];M[:,1,1]=g[:,1]
    scale=np.array([1.,1.,1.3,1.3]);base=np.array([min(1.,k0),min(1.,k0),.88*eta0,.88*eta0])
    out=[];q=np.zeros(n);trace=[]
    for it in range(5):
        val,J=evaluate(d,M,rate,q,tau);A=[];rhs=[]
        for j in range(4):
            use=np.argsort(val[:,j])[-65:];rows=scale[j]*J[j][use]
            A.append(np.column_stack((rows,-np.ones(len(use)))));rhs.extend(scale[j]*(base[j]-val[use,j]))
        # Last scalar is measured in the same dimensionless material and curvature units.
        fit=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(A),b_ub=np.asarray(rhs),
                    bounds=[(-.14,.14)]*n+[(0,None)],method='highs',options={'time_limit':3.})
        if not fit.success:break
        dq=fit.x[:-1];best=None
        for gain in (1.,.55,.22,.09,.032,.01,.003,.001):
            new=q+gain*dq;vv,_=evaluate(d,M,rate,new,tau,False)
            score=float(np.max((vv-base)*scale));k=float(vv[:,:2].max());e=float(vv[:,2:].max())
            if best is None or score<best[0]:best=(score,new,k,e)
            if k<k0+1.e-5 and e<eta0+.0001:out.append((new.copy(),dict(model_curvature=k,model_eta=e,gain=gain)))
        before=float(np.max((val-base)*scale))
        trace.append(dict(previous=before,proposed=best[0],LP_slack=fit.x[-1]))
        if best[0]>=before-2e-7:break
        q=best[1]
    out.sort(key=lambda v:max(0.,v[1]['model_curvature']-.995)+v[1]['model_eta'])
    return out[:3],trace

def measure(Y,M,tau):
    T=Y[:,1:3];G=T@T.swapaxes(1,2);N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    B=scalar(Y[:,3:],N[:,None])[:,[0,1,1,2]].reshape(-1,2,2);k,_=eig(B,G);h,_=eig(G,M)
    return np.column_stack((-tau*k[:,0],tau*k[:,1],1-h[:,0],h[:,1]-1))


@measured('joint_area_preserving_twists_about_several_physical_sphere_axes_and_their_actual_composition')
def coupled(Y,g,c,rates,tau,eta,k0):
    M=np.zeros((len(g),2,2));M[:,0,0]=g[:,0];M[:,1,1]=g[:,1]
    JJ=[[] for _ in range(4)];widths=[]
    for r in rates:
        z=np.zeros(r.count);val,J=evaluate(prim(Y,c,r.axis),M,r,z,tau)
        for a,b in zip(JJ,J,strict=True):a.append(b)
        widths.append(r.count)
    if not widths:return [],[]
    nr=sum(widths);J=[np.hstack(a) for a in JJ];offsets=np.cumsum(widths)[:-1]
    A=[];rhs=[];scalar_weights=(1.,1.,1.,1.);observed=[];choices=[]
    for tt in ((.98,.94),(.94,.92),(1.,.8)):
        target=np.array([tt[0]*min(1.,k0)]*2+[tt[1]*eta]*2)
        A.clear();rhs.clear();cuts=[set() for j in range(4)]
        for j in range(4):cuts[j].update(np.argsort(val[:,j])[-70:].tolist())
        best=None
        for it in range(5):
            A.clear();rhs.clear()
            for j in range(4):
                ids=np.array(sorted(cuts[j]),dtype=int);w=scalar_weights[j]
                # The absolute coefficient penalty selects a small family of twists when several satisfy the same cuts.
                A.append(np.column_stack((w*J[j][ids],np.zeros((len(ids),nr)),-np.ones(len(ids)))))
                rhs.extend(w*(target[j]-val[ids,j]))
            I=np.eye(nr);zero=np.zeros(nr)
            A.extend((np.column_stack((I,-I,zero)),np.column_stack((-I,-I,zero))));rhs.extend(np.zeros(2*nr))
            fit=linprog(np.r_[np.zeros(nr),np.full(nr,.002),1.],A_ub=np.vstack(A),b_ub=np.asarray(rhs),
                        bounds=[(-.08,.08)]*nr+[(0,.08)]*nr+[(0,None)],method='highs',options={'time_limit':5.})
            if not fit.success:break
            v=fit.x[:nr];end=np.column_stack([val[:,j]+J[j]@v for j in range(4)])
            for j in range(4):cuts[j].update(np.argsort(end[:,j]-target[j])[-40:].tolist())
            if np.max(end-target)<=fit.x[-1]+1e-6 or it==4:best=v;break
        if best is None:continue
        vs=np.split(best,offsets);previous=None
        for gain in (1.,.54,.28,.125,.06,.025,.01,.004,.001):
            Z=Y
            for r,a in zip(rates,vs,strict=True):Z=transform(Z,c,r,gain*a)
            v=measure(Z,M,tau);E=float(v[:,2:].max());K=float(v[:,:2].max())
            score=max(0.,K-.993)+.97*E
            rec=dict(goal=target.tolist(),gain=gain,model_curvature=K,model_eta=E,nonzero=int(np.sum(abs(best)>1e-12)))
            if previous is None or score<previous[0]:previous=(score,[gain*x for x in vs],rec)
            observed.append(rec)
        if previous is not None:choices.append(previous)
    return sorted(choices,key=lambda z:z[0]),observed
