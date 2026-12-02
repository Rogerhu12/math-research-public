"""Fixed complete radial metric, nested Cartesian coefficients and true spectral contacts."""
import argparse
import hashlib
import numpy as np
from scipy.optimize import linprog
from torus_pilot import Model, L

def load(path):
    x=np.load(path)
    return x['keys'],x['coeff']

def model_with_reference(j,m,y,u,frozen):
    model=Model(j,m,y,u)
    keys,coef=frozen
    rj,rm=keys[:,:2].max(axis=0)
    ref=Model(rj+1,rm,y,np.arange(61)*np.pi/61)
    _,v,w=ref.fields(coef)
    model.target=(((v*v).sum(2)/L**2).mean(1,keepdims=True),((w*w).sum(2)/ref.r**2).mean(1,keepdims=True))
    return model

def evaluate(model,x,derivatives=False):
    d=model.residual(x).reshape(-1,3)
    s=np.empty((len(d),2,2))
    s[:,0,0]=d[:,0]
    s[:,0,1]=s[:,1,0]=d[:,1]/np.sqrt(2)
    s[:,1,1]=d[:,2]
    val,vec=np.linalg.eigh(s)
    strain=abs(val)
    excess=model.curvature(x).reshape(-1,2)
    if not derivatives: return strain.max(),2.85*(1+excess.max())
    raw=model.residual(x,True).reshape(len(d),3,-1)
    curv=model.curvature(x,True).reshape(len(d),2,-1)
    erow=[]
    for i in range(2):
        r,t=vec[:,0,i,None],vec[:,1,i,None]
        erow.append(np.sign(val[:,i,None])*(r*r*raw[:,0]+np.sqrt(2)*r*t*raw[:,1]+t*t*raw[:,2]))
    return strain,np.stack(erow,axis=1),2.85*(1+excess),2.85*curv

def pick(val,n):
    return np.argsort(val.ravel())[-n:]

def run(args):
    frozen=load(args.reference)
    keys,coef=load(args.parent)
    parent=dict(zip(map(tuple,keys),coef))
    specs=[(18,14,0,0),(23,18,0,0),(31,24,0,0),(37,27,.28,.46),(63,49,.37,.21)]
    if args.include_prior_audit: specs.append((71,53,.17,.61))
    models=[]
    for ny,nu,dy,du in specs:
        y=(np.arange(ny)+dy)/ny if dy else np.linspace(0,1,ny)
        u=(np.arange(nu)+du)*np.pi/nu
        models.append(model_with_reference(args.radial,args.angular,y,u,frozen))
    keys=np.array(models[0].keys)
    x=np.array([parent.get(tuple(key),0.) for key in keys])
    lim=np.array([(.07 if m==0 else .16)/(1+j/3) for j,m,c in keys])
    def score(x): return np.array([evaluate(model,x) for model in models])
    scores=score(x)
    print('initial',scores.tolist(),flush=True)
    for step in range(args.steps):
        A=[]; z=[]
        slopes=[]; limits=[]
        for model in models:
            dist,J,K,KJ=evaluate(model,x,True)
            i=pick(dist,args.active)
            A.extend(J.reshape(-1,len(x))[i])
            z.extend(dist.ravel()[i])
            i=pick(K,args.active//2)
            slopes.extend(KJ.reshape(-1,len(x))[i])
            limits.extend(K.ravel()[i])
        radii=args.trust/(1+keys[:,0]/3)
        mcap=max(2.890,scores[:,1].max()+.00002)
        A1=np.c_[A,-np.ones(len(A))]
        A2=np.c_[slopes,np.zeros(len(slopes))]
        b=np.r_[-np.array(z),mcap-np.array(limits)]
        out=linprog(np.r_[np.zeros(len(x)),1],A_ub=np.vstack([A1,A2]),b_ub=b,
                   bounds=list(zip(np.maximum(-radii,-lim-x),np.minimum(radii,lim-x)))+[(0,None)],method='highs')
        if not out.success: print('LP',out.message); break
        best=None
        for alpha in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625]:
            trial=x+alpha*out.x[:-1]
            obs=score(trial)
            if obs[:,1].max()<=mcap+1e-12 and obs[:,0].max()<scores[:,0].max():
                if best is None or obs[:,0].max()<best[2][:,0].max(): best=(alpha,trial,obs)
        if best is None: print('no_accepted_step',flush=True); break
        alpha,x,scores=best
        print('accepted',step+1,alpha,scores.tolist(),flush=True)
    np.savez(args.output,keys=keys,coeff=x)
    print('coeff_sha256',hashlib.sha256(x.astype('<f8').tobytes()).hexdigest(),flush=True)
    for ny,nu,dy,du in ([(83,59,.41,.29)] if args.include_prior_audit else [(71,53,.17,.61)]):
        obs=[]
        for y in np.array_split((np.arange(ny)+dy)/ny,4):
            model=model_with_reference(args.radial,args.angular,y,(np.arange(nu)+du)*np.pi/nu,frozen)
            obs.append(evaluate(model,x))
        print('independent',np.max(obs,axis=0).tolist(),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--reference',required=True)
    parser.add_argument('--parent',required=True)
    parser.add_argument('--output',required=True)
    parser.add_argument('--radial',type=int,default=9)
    parser.add_argument('--angular',type=int,default=5)
    parser.add_argument('--include-prior-audit',action='store_true')
    parser.add_argument('--trust',type=float,default=.003)
    parser.add_argument('--steps',type=int,default=5)
    parser.add_argument('--active',type=int,default=70)
    run(parser.parse_args())
