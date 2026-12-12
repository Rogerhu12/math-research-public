"""Apply regular-fold normal speeds to the physical sphere and reprice a C2 path of higher-degree reciprocal fields."""
from pathlib import Path
from types import SimpleNamespace
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import r940_jointly_move_the_normal_loop_sphere_using_its_positive_gauss_mass_the_frozen_full_tensor_and_both_true_marked_witnesses as previous
loop=previous.loop
base=loop.base
transpose=base.transpose

class HigherModes:
    def __init__(self,max_degree):
        self.degrees=np.concatenate([np.full(2*k+1,k) for k in range(2,max_degree+1)])
        self.basis=base.Support(range(2,max_degree+1))
    def jets(self,n):
        E=base.normal_frame(n);out=[]
        for pol,axes,C in self.basis.blocks:
            z=n@axes.T;g=pol.deriv()(z);h=pol.deriv(2)(z)
            p=E[:,:,0]@axes.T;q=E[:,:,1]@axes.T;t=pol(z)-z*g
            out.append(np.stack([v@C for v in (pol(z),g*p,g*q,t+h*p*p,h*p*q,t+h*q*q)]))
        return np.concatenate(out,axis=2)

def fold_guide(raw,quad_jets,weights,section,degrees,cfg):
    u,p,q,a,b,c=raw
    W2=u*u+p*p+q*q
    mid=u*(a+c-(a*p*p+2*b*p*q+c*q*q)/W2)/np.sqrt(W2)
    gauss=u**4*(a*c-b*b)/W2**2
    den=section.s**2+section.s*section.d*mid+section.d**2*gauss
    if min(den)<=0:raise ArithmeticError("parallel loses its outward orientation")
    K=gauss/den;T=(section.s*mid+2*section.d*gauss)/den
    source=-u*np.sqrt(W2)*K*T/section.s
    directions=[]
    for width in cfg['fold_widths']:
        physical=source*np.exp(-(K/width)**2)
        projection=quad_jets[0].T@(weights*physical)
        for decay in cfg['smoothings']:
            coeff=projection*np.exp(-decay*degrees*(degrees+1))
            scale=np.max(abs(quad_jets[0]@coeff))
            if scale>1e-14:directions.append(coeff/scale)
    U,S,_=np.linalg.svd(np.array(directions).T,full_matrices=False)
    return U[:,S>S[0]*cfg['rank_cut']]

def moment(raw,weights,reference,offset):
    u,p,q,a,b,c=raw;W2=u*u+p*p+q*q
    if min(u)<.05:raise ValueError("radial denominator")
    A=weights@(np.sqrt(W2)/u**3)
    M=.5*(weights@((a+c-(a*p*p+2*b*p*q+c*q*q)/W2)/u**2))
    ex=M*M-4*np.pi*A
    if ex<=0:raise ValueError("Steiner discriminant")
    scale=np.sqrt(reference[1]/ex);d=offset+(reference[0]-scale*M)/(4*np.pi)
    mass=weights@(u*np.maximum(0.,a*c-b*b)/W2**1.5)
    return SimpleNamespace(s=scale,d=d,c=np.array([1.])),mass

def geometry(g,delta,sec):
    n,J,raw,direction=g
    class ActualJet:
        pass
    current=ActualJet()
    current.B=(raw+direction@delta)[:,:,None]
    X,N,D,dN,_=base.surface(current,n,sec)
    E=base.normal_frame(N);M=transpose(E)@D
    if np.min(np.linalg.det(M))<=0:raise ArithmeticError("loss of immersion")
    cur=loop.sym((transpose(E)@dN)@np.linalg.inv(M))
    G=transpose(D@J)@(D@J)
    return X,G,np.linalg.eigvalsh(cur),np.sum(X*N,axis=1)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda f:np.load(next(root.rglob(f)))
    physical=get('actual-global-sphere-after-joint-positive-mass-normal-loop-and-marked-constraints.npz')['physical']
    parent=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    model=loop.Sphere(root,cfg['order']);mode=HigherModes(cfg['degree'])
    n,w=loop.joint.quad(cfg['order']);V=mode.jets(n)
    assert np.max(abs(V[0].T@(w[:,None]*V[0])-np.eye(len(mode.degrees))))<1e-7
    sites=loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([.096,.121,-.052]).as_matrix()
    wmark=parent['weights'];use=wmark.max(axis=0)>0;wmark=wmark[:,use];marks=parent['marked'][use]
    target=previous.positive(model,physical[0])
    def section_data(t,points,co):
        b,ray,j=model.site(t,points);return ray,j,b.B@co,mode.jets(ray)
    Wi=np.linalg.inv(np.linalg.cholesky(model.full(model.site(0,sites),physical[0])[2]))
    X0=model.full(model.site(0.,marks),physical[0])[0]
    knots=np.linspace(0,1,cfg['knots']);corr=np.zeros((len(knots),len(mode.degrees)));record=[]
    for k,t in enumerate(knots[1:],1):
        co=loop.clock(t)@physical;raw=model.rawB@co;par=model.section(co)
        D=fold_guide(raw,V,w,par,mode.degrees,cfg)
        Vd=V@D
        site=section_data(t,sites,co);site=(*site[:3],site[3]@D)
        fk=section_data(t,marks,co) if t==1 else None
        if fk is not None:fk=(*fk[:3],fk[3]@D)
        R=cfg['radius']
        def vals(x):
            sec,mp=moment(raw+Vd@x,w,model.target,model.offset)
            X,G,K,H=geometry(site,x,sec)
            z=previous.specs(G,Wi).ravel();rows=[mp-target,*z,*(R*K.ravel()),*H];mark=[]
            if fk is not None:
                mark=previous.signed_values(X0,geometry(fk,x,sec)[0],wmark).tolist();rows+=mark
            return np.array(rows),np.array([abs(mp-target),max(abs(z)),R*np.max(abs(K)),min(H),*(mark or [1e6,1e6])])
        x=np.zeros(D.shape[1]);v,measure=vals(x);start=measure.copy();steps=[]
        for step in range(cfg['steps']):
            m=len(sites);ei=np.argsort(-abs(v[1:1+2*m]))[:cfg['keep']]+1
            ki=np.argsort(-abs(v[1+2*m:1+4*m]))[:cfg['keep']]+1+2*m
            hi=np.argsort(v[1+4*m:1+5*m])[:8]+1+4*m
            mi=np.arange(1+5*m,len(v));ids=np.r_[np.array([0]),ei,ki,hi,mi]
            deriv=[]
            for d in np.eye(len(x))*cfg['fd']:
                deriv.append((vals(x+d)[0][ids]-vals(x-d)[0][ids])/(2*cfg['fd']))
            jac=np.array(deriv).T;A=[];B=[];s1=1+len(ei);s2=s1+len(ki)
            for ii,(i,g) in enumerate(zip(ids,jac)):
                val=v[i]
                if ii<s1:
                    slack=[-1.,0.] if ii==0 else [0.,-1.]
                    A.extend([np.r_[g,slack],np.r_[-g,slack]]);B.extend([-val,val])
                elif ii<s2:
                    A.extend([np.r_[g,0.,0.],np.r_[-g,0.,0.]]);B.extend([cfg['focal']-val,cfg['focal']+val])
                else:A.append(np.r_[-g,0.,0.]);B.append(val-(R if i<1+5*m else cfg['mark']))
            opt=linprog(np.r_[np.zeros(len(x)),1.,cfg['gram_weight']],A_ub=A,b_ub=B,bounds=[(-cfg['trust'],cfg['trust'])]*len(x)+[(0,None)]*2,method='highs')
            if not opt.success:break
            for alpha in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125]:
                nx=x+alpha*opt.x[:-2]
                try:nv,nm=vals(nx)
                except (ValueError,ArithmeticError):continue
                if nm[0]>=measure[0]-1e-7 or nm[1]>start[1]+cfg['strain_slack'] or nm[2]>1 or nm[3]<R or min(nm[4:])<cfg['mark']:continue
                x=nx;v=nv;measure=nm;steps.append([alpha,*nm.tolist()]);break
            else:break
        corr[k]=D@x;record.append([float(t),D.shape[1],start.tolist(),measure.tolist(),steps])
        print('TRUE SECTION FOLD MOVEMENT',record[-1],flush=True)
    np.savez_compressed(out/'actual-all-fold-physical-reciprocal-sphere.npz',physical=physical,corrections=corr,times=knots,degrees=mode.degrees)
    # A C2 polynomial interpolant specifies the whole movie, including all previously untested between-knot phases.
    model=loop.Sphere(root,cfg['audit_order']);aq,aw=loop.joint.quad(cfg['audit_order']);V=mode.jets(aq)
    pts=loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([-.059,.087,.13]).as_matrix()
    W=np.linalg.inv(np.linalg.cholesky(model.full(model.site(0.,pts),physical[0])[2]));tab=[];m0=previous.positive(model,physical[0])
    for t in np.linspace(0,1,cfg['audit_times']):
        j=min(len(knots)-2,int(t*(len(knots)-1)));z=(t-knots[j])/(knots[j+1]-knots[j])
        h=z**3*(10+z*(-15+6*z));new=(1-h)*corr[j]+h*corr[j+1]
        c=loop.clock(t)@physical;raw=model.rawB@c;data=section_data(t,pts,c);one=[]
        for dx in (np.zeros_like(new),new):
            sec,m=moment(raw+V@dx,aw,model.target,model.offset);_,G,K,H=geometry(data,dx,sec)
            one.append([m,np.max(abs(previous.specs(G,W))),cfg['radius']*np.max(abs(K)),min(H)])
        tab.append([float(t),*one])
    summary=[]
    for col in (1,2):
        vv=np.array([x[col] for x in tab]);summary.append([max(abs(vv[:,0]-m0)),max(vv[:,1]),max(vv[:,2]),min(vv[:,3])])
    print('INDEPENDENT INTERSTITIAL ENTIRE PHYSICAL PATH',summary,flush=True)
    (out/'all-fold-physical-clock-path-and-independent-full-gram.json').write_text(json.dumps(dict(knots=record,independent=tab,summary=summary)))
if __name__=='__main__':main()
