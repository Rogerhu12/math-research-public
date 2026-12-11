"""Change the full nonconvex world under marked, diameter, focal and intrinsic constraints."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_move_the_complete_opened_rolling_sphere_using_its_closed_laplace_spectrum_and_two_physical_moments import (
    finite,raw_hull,radial,sphere,read_extra,bump,unit,Price,Boundary,ClosedCarrier,load_single,bank_material,normal_bank)
from r940_put_one_finite_common_negative_curvature_site_and_genuine_radial_physical_steps_in_the_opened_sphere import (
    tensors,tangent,taper,quadratic)


def width_feet(B,s,R,t):
    if t!=1:return np.empty((0,3))
    zz=B.base(np.array([-2.,2.05]))[0]
    X=s*np.column_stack((zz[:,0],[4.465+.218,-4.54-.218],zz[:,1]))
    X[:,1]+=R*np.array([1.,-1.])
    return unit(X-s*B.C3)


def eval_caps(p,E,c,r):
    bank=[taper(p,E,z,h) for z,h in zip(c,r)]
    return [np.stack([b[j] for b in bank],axis=1) for j in range(3)]


def applied(z,b,d):
    return tuple(a+np.tensordot(v,d,axes=(1,0)) for a,v in zip(z,b))


def geometry(raw,old,j,sc):
    p=np.vstack((raw['p'],raw['guard_p']));E=np.stack([tangent(v) for v in p])
    z=tuple(np.concatenate((raw[k],raw[h]),axis=0) for k,h in [('rho','guard_rho'),('spherical_gradient','guard_g'),('spherical_hessian','guard_H')])
    oldh=quadratic(p,E,old['center'],float(old['rad']),old['quadratic'])
    z=applied(tuple(a+b for a,b in zip(z,oldh)),eval_caps(p,E,old['other_centers'],old['other_radii']),old['coeff'])
    if sc is None:return p,E,z
    cap=eval_caps(p,E,sc['centers'],sc['radii'])
    # The parent spectral update was tested for the entire discrete spectrum;
    # the actual focal check at this parent is additional.
    for a in (1.,.5,.25,.125,.0625,0.):
        trial=applied(z,cap,a*sc['coeff']);_,_,k,h=tensors(*trial)
        if np.max(abs(k))*.969861<.997 and np.min(h)>.98:return p,E,trial,a
    raise ValueError('the physical parent itself has failed a stored guard')


def local_prices(z,bank,each=.969861):
    r,g,H=z;f,b,V=bank;G,II,k,support=tensors(r,g,H);w=np.sqrt(r*r+(g*g).sum(axis=1))
    dw=(r[:,None]*f+np.einsum('ni,nci->nc',g,b))/w[:,None]
    dg=2*r[:,None,None,None]*f[:,:,None,None]*np.eye(2)+g[:,None,:,None]*b[:,:,None,:]+b[:,:,:,None]*g[:,None,None,:]
    dII=(2*dg-2*r[:,None,None,None]*f[:,:,None,None]*np.eye(2)-H[:,None,:,:]*f[:,:,None,None]-r[:,None,None,None]*V-II[:,None,:,:]*dw[:,:,None,None])/w[:,None,None,None]
    gs=2*r[:,None]*f/w[:,None]-support[:,None]*dw/w[:,None]
    L=np.linalg.inv(np.linalg.cholesky(G));_,e=np.linalg.eigh(L@II@L.transpose(0,2,1))
    v=L.transpose(0,2,1)@e
    rows=[];bounds=[]
    for angle in (0.,np.pi/2,np.pi/4,3*np.pi/4):
        vv=v@np.array([np.cos(angle),np.sin(angle)]);kc=np.einsum('ni,nij,nj->n',vv,II,vv)
        dk=np.einsum('ni,ncij,nj->nc',vv,dII-kc[:,None,None,None]*dg,vv)
        rows.extend((each*dk,-each*dk));bounds.extend((.996-each*kc,.996+each*kc))
    rows.append(-gs);bounds.append(support-.979)
    return np.vstack(rows),np.concatenate(bounds),float(np.max(abs(k))*each),float(support.min())


def root_data(B,cfg,source,phase,directions,faces,nd):
    t=phase/2;ns=unit(normal_bank(nd).astype(float));P=Price(B,cfg['poly'],ns,.86*(1-t),3.77);h,y=cfg['axes'][phase]
    s=float(source['scale']);R=float(source['parallel']);raw=raw_hull(B,P,h,y)
    rr,err=radial(directions,B.C3,s,R,*raw)
    return rr,s,R


def norm_state(X,u,f):
    E,J,A,M,JA,JM=finite(X,u,f)
    state=np.r_[E,np.log(A),np.log(M)]
    jac=np.vstack((J,JA/A,JM/M))
    return state,jac


def main():
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text());ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4]);out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    hist=Path(sys.argv[6]);spec=Path(sys.argv[7]);prev=sorted(hist.rglob('phase-*-complete-material-rays.npz'));pp=sorted(hist.rglob('physical-nonconvex-*.npz'));sp=sorted(spec.rglob('physical-spectral-step-*.npz'))
    assert len(prev)==len(pp)==3 and len(sp)==2
    curve=q['curve'];ori=np.array(Boundary(ws[pg['waist']],pg).waist['k']);pg['zero_based_curvature_changes']={str(i):float(v*curve[0]) for i,v in enumerate(ori)}
    pg.update(r=.955,rolling_background=dict(left=[curve[1]]*2,right=[curve[2]]*2,corner=[.00008,.00008]))
    B=ClosedCarrier(ws[pg['waist']],pg,0.);q['poly']=bank_material(geo)[0]
    nd,lev=q['working'];u,fc=sphere(lev);uv,fv=sphere(q['validation'][1]);cc=sphere(q['donor_level'])[0];rows=[]
    for j in (0,1,2):
        base=np.load(prev[j]);pa=np.load(pp[j]);sc=np.load(sp[j-1]) if j else None;t=j/2
        if j:
            p,E,z,a=geometry(base,pa,j,sc)
        else:
            p,E,z=geometry(base,pa,j,sc);a=0.
        r,s,R=root_data(B,q,base,j,u,fc,nd);rv,_,_=root_data(B,q,base,j,uv,fv,q['validation'][0])
        def start(rr,qv):
            h=read_extra(pp,j,qv)
            if j:
                for c,rad,w in zip(sc['centers'],sc['radii'],sc['coeff']):h+=a*w*bump(qv,c,rad)
            return s*B.C3+(rr+h)[:,None]*qv
        X=start(r,u);XV=start(rv,uv)
        if j==0:
            target,_=norm_state(X,u,fc);tv,_=norm_state(XV,uv,fv);continue
        width=width_feet(B,s,R,t);frozen=np.vstack((base['p'][-10:],pa['center'],width))
        C=[];D=[]
        for c in cc:
            gap=np.arccos(np.clip(frozen@c,-1,1)).min();rad=min(.90,.80*gap)
            if rad<.25:continue
            C.append(c);D.append(rad)
        C=np.array(C);D=np.array(D);tab=np.array([bump(u,c,d) for c,d in zip(C,D)]).T
        tabv=np.array([bump(uv,c,d) for c,d in zip(C,D)]).T
        jets=eval_caps(p,E,C,D);coef=np.zeros(len(C));weight=np.r_[np.ones(6),7.,20.]
        first,_=norm_state(XV,uv,fv);log=[];last=None
        for it in range(q['steps']):
            radius=tab@coef;Xnow=X+radius[:,None]*u
            e,J=norm_state(Xnow,u,fc);res=(e-target)*weight;J=(J@tab)*weight[:,None]
            znow=applied(z,jets,coef);cg,mg,k0,h0=local_prices(znow,jets)
            # Independent component trust region and two real moment rows; the
            # whole donor support is free except the two width rays and mark disks.
            n=len(C);rows0=np.vstack((J,-J));lp=np.c_[rows0,-rows0,-np.ones(len(rows0))]
            move=np.c_[cg,-cg,np.zeros(len(cg))];L1=np.r_[np.ones(2*n),0.]
            L=[lp,move,L1[None,:]];b=[np.r_[-res,res],mg,np.array([q['trust']])]
            A=np.vstack(L);rhs=np.concatenate(b)
            fit=linprog(np.r_[np.ones(2*n)*.00004,1.],A_ub=A,b_ub=rhs,bounds=[(0,.09)]*(2*n)+[(0,None)],method='highs')
            if not fit.success:print('NO PHYSICAL DIRECTION',j,it,fit.message,flush=True);break
            d=fit.x[:n]-fit.x[n:2*n];ok=False;measure=max(abs(res))
            for tau in (1.,.5,.25,.125,.0625,.03125):
                c=coef+tau*d
                if max(abs(tab@c))>q['radius_budget']:continue
                state=applied(z,jets,c);_,_,kk,sh=tensors(*state)
                if max(abs(kk).ravel())*.969861>=.998 or min(sh)<=.978:continue
                ec,_=norm_state(X+(tab@c)[:,None]*u,u,fc);v=max(abs((ec-target)*weight))
                if v>=measure-1e-7:continue
                coef=c;log.append([it,tau,float(v),float(max(abs(kk).ravel())*.969861),float(min(sh))]);ok=True
                break
            if not ok:break
        ev,_=norm_state(XV+(tabv@coef)[:,None]*uv,uv,fv);full=ev-tv;work,_=norm_state(X+(tab@coef)[:,None]*u,u,fc)
        wdelta=0. if len(width)==0 else max(abs(np.array([bump(width,c,d) for c,d in zip(C,D)]).T@coef))
        rec=dict(t=t,init_spectral_fraction=a,donors=len(C),accepted=log,before_validation=(first-tv).tolist(),after_validation=full.tolist(),after_work=(work-target).tolist(),peak_radius=float(np.max(abs(tabv@coef))),width_change=float(wdelta))
        print('NEW PROJECTED PHYSICAL WORLD',json.dumps(rec),flush=True);rows.append(rec)
        np.savez_compressed(out/f'new-spatial-spectrum-and-curvature-phase-{j}.npz',centers=C,radii=D,coeff=coef,former_fraction=a,width_dirs=width,validation_after=full)
    (out/'two-new-actual-closed-worlds-with-free-radius.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
