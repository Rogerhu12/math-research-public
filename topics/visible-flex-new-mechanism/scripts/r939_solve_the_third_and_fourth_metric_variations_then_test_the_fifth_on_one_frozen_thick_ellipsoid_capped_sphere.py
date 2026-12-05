"""Higher metric variations of one fixed, reflected, ellipsoid-capped reference."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import lstsq

import r939_shoot_the_forced_second_variation_from_both_real_poles_and_change_the_ellipsoidal_caps_to_cancel_the_fixed_metric_cubic as shooting
import r939_solve_the_second_variation_and_project_the_third_onto_the_true_closed_mode_of_a_thick_two_cap_sphere as base


def material_partition(o, cells):
    # Resolve the splice in z and the positive cap in its polar conformal radius.
    zw=np.linspace(0.,o.left,cells[0]+1)
    zs=np.linspace(o.left,o.right,cells[1]+1)
    t=np.linspace(o.tb,0.,cells[2]+1)
    zc=o.center+o.H*(1-t*t)/(1+t*t)
    z=np.r_[zw,zs[1:],zc[1:]]
    y=(z/o.top)**2
    y[0]=0.;y[-1]=1.
    return y,np.array([0.,(o.left/o.top)**2,(o.right/o.top)**2,1.])


class FixedFields:
    def __init__(self,o):
        self.o=o
        self.second,self.shot=shooting.forced_shot(o,64)
        self.heights={}
        v=0.
        for key,lo,hi in [('waist',0.,o.left),('splice',o.left,o.right),('cap',o.tb,0.)]:
            def derivative(x,h):
                if key=='cap' and x==0.:
                    return np.array([0.])
                b=o.basic(key,np.array([x]))
                return (b[11]+b[1]*b[10])*(o.dzdt(x) if key=='cap' else 1.)
            sol=solve_ivp(derivative,(lo,hi),[v],rtol=3e-12,atol=4e-14,
                          method='DOP853',dense_output=True,max_step=abs(hi-lo)/16)
            if not sol.success:
                raise ValueError(sol.message)
            self.heights[key]=sol.sol
            v=sol.y[0,-1]

    def data(self,q):
        o=self.o
        z,zq,R,p,d,rq,speed=base.grid(o,q)
        f=base.field(o,q)
        zero=np.empty((len(q),6));four=np.empty_like(zero)
        for key,mask in [('waist',z<=o.left),('splice',(z>o.left)&(z<o.right)),('cap',z>=o.right)]:
            if not np.any(mask):
                continue
            zz=z[mask];x=zz
            if key=='cap':
                x=R[mask]/(o.S*(1+(zz-o.center)/o.H))
            rad,p1,_,_,_,_,_,_,_,D,Dz,A0,A4,_,fu,_=o.basic(key,x)
            U,H=self.second(key,x);uz=(-15*p1*U-16*H)/rad+fu
            qz=zq[mask]
            zero[mask]=np.column_stack((-D,0*x,self.heights[key](x)[0],
                                       -Dz*qz,0*x,(A0+p1*Dz)*qz))
            four[mask]=np.column_stack((U+D,-U/4,H-p1*D,(uz+Dz)*qz,
                                       -uz*qz/4,(A4-p1*(uz+Dz))*qz))
        return [{2:f},{0:zero,4:four}]


def tangent_sum(modes,az):
    return tuple(sum(components) for components in zip(*(base.angular(F,n,az) for n,F in modes.items())))


def rhs(tangent,j,n,az):
    values=[]
    for a in range(1,j//2+1):
        b=j-a
        values.append(base.forcing(tangent[a-1],tangent[b-1],az,n,a!=b))
    return sum(values)


def solve_mode(B,q,W,geom,n,target,fix_waist):
    P=B.basis(q,n);op=base.operator(P,n,geom)
    L=op.reshape(-1,op.shape[-1])
    b=base.scaled(target,geom).reshape(-1)
    idx=np.arange(L.shape[1])
    if fix_waist:
        # Kill the single even n=2 infinitesimal flex in the third coefficient.
        v=B.basis(np.array([0.]),n)[0,0]
        i=int(np.argmax(abs(v)));idx=np.delete(idx,i)
        L=L[:,idx]-L[:,i,None]*(v[idx]/v[i])
    weights=np.repeat(np.sqrt(W),3)
    M=weights[:,None]*L
    scale=np.maximum(np.linalg.norm(M,axis=0),1e-40)
    x,_,rank,singular=lstsq(M/scale,weights*b,lapack_driver='gelsd',cond=2e-13)
    x=x/scale
    if fix_waist:
        c=np.zeros(op.shape[-1]);c[idx]=x;c[i]=-np.dot(v[idx],x)/v[i]
    else:
        c=x
    return c,dict(rank=int(rank),columns=len(x),smallest=float(singular[-1]),
                  residual=float(np.max(abs(op@c-base.scaled(target,geom)))))


def evaluate_fields(B,q,fixed,coeff):
    stages=fixed.data(q)
    for stage in coeff:
        stages.append({n:B.basis(q,n)@c for n,c in stage.items()})
    return stages


def finite_movie(stages,az,geom,amplitudes):
    z,zq,R,p,d,rq,speed=geom
    Dq=np.stack(np.broadcast_arrays(rq[:,None],0*az[None,:],zq[:,None]),axis=-1)
    Da=np.stack(np.broadcast_arrays(0*az[None,:],R[:,None],0*az[None,:]),axis=-1)
    X=np.stack(np.broadcast_arrays(R[:,None],0*az[None,:],z[:,None]),axis=-1)
    def positions(modes):
        return sum(np.stack((F[:,0,None]*np.cos(n*az),F[:,1,None]*np.sin(n*az),
                             F[:,2,None]*np.cos(n*az)),axis=-1) for n,F in modes.items())
    T=[tangent_sum(m,az) for m in stages]
    locations=[positions(m) for m in stages]
    result=[]
    for a in amplitudes:
        u=Dq.copy();v=Da.copy();Y=X.copy()
        for j in range(len(stages)):
            b=a**(j+1)
            u+=b*T[j][0];v+=b*T[j][1];Y+=b*locations[j]
        u=u/speed[:,None,None];v=v/R[:,None,None]
        dot=lambda x,y:np.einsum('...i,...i->...',x,y)
        e=dot(u,u)-1.;g=dot(v,v)-1.;f=dot(u,v)
        big=.5*(abs(e+g)+np.hypot(e-g,2*f))
        k=np.unravel_index(np.argmax(big),big.shape)
        result.append(dict(amplitude=a,relative_gram=float(big[k]),at=[float(z[k[0]]),float(az[k[1]])],
                           max_material_shift_without_rigid_registration=float(np.max(np.linalg.norm(Y-X,axis=2))),
                           minimum_det_gram=float(np.min((1+e)*(1+g)-f*f))))
    return result


def run(cfg,out):
    out.mkdir(parents=True,exist_ok=True)
    o=shooting.Closed(cfg['seam'],cfg['width'],cfg['tau'],cfg['aspect'])
    o.anchor()
    fixed=FixedFields(o)
    rec=dict(reference={k:cfg[k] for k in ('seam','width','tau','aspect')},
             mismatch={n:o.mismatch(n) for n in (2,4,6,8)},second=fixed.shot,levels=[])
    def save():
        (out/'continuation.json').write_text(json.dumps(rec,indent=2)+'\n')
    save()
    az=np.arange(48)*2*np.pi/48
    for cells in cfg['cells']:
        cuts,borders=material_partition(o,cells)
        B=base.Basis(cuts,borders,5)
        q,w=base.samples(cuts,6);geom=base.grid(o,q)
        stages=fixed.data(q);tangent=[tangent_sum(m,az) for m in stages]
        coeff=[];fit={}
        for j,ns in [(3,[2,6]),(4,[0,4,8])]:
            row={}
            for n in ns:
                c,st=solve_mode(B,q,w,geom,n,rhs(tangent,j,n,az),j==3 and n==2)
                row[n]=c;fit[f'{j}_{n}']=st
            coeff.append(row)
            modes={n:B.basis(q,n)@c for n,c in row.items()}
            tangent.append(tangent_sum(modes,az))
        q,w=base.samples(cuts,11);geom=base.grid(o,q)
        stages=evaluate_fields(B,q,fixed,coeff)
        tangent=[tangent_sum(m,az) for m in stages]
        held={}
        for j,row in enumerate(coeff,3):
            for n,c in row.items():
                res=base.operator(B.basis(q,n),n,geom)@c-base.scaled(rhs(tangent,j,n,az),geom)
                held[f'{j}_{n}']=np.max(abs(res),axis=0).tolist()
        force5=rhs(tangent,5,2,az)
        force3=rhs(tangent,3,2,az)
        def projection(force):
            z,zq,r,p,d,rq,sp=geom
            u,h=stages[0][2][:,0],stages[0][2][:,2]
            A,C,D=force.T
            return np.column_stack((u*A/(r*zq),u*d*C*zq/r**2,2*(u*p+h)*D/r**2))
        proj5=projection(force5);proj3=projection(force3)
        val=np.sum(w[:,None]*proj5,axis=0)
        entry=dict(cells=cells,fit=fit,held=held,cubic_held=float(np.sum(w[:,None]*proj3)),
                   fifth_parts=val.tolist(),fifth=float(sum(val)),finite_worlds=finite_movie(stages,az,geom,cfg['amplitudes']))
        serial={f'order{j}_mode{n}':c for j,row in enumerate(coeff,3) for n,c in row.items()}
        serial.update({f'field{j}_mode{n}':v for j,row in enumerate(stages,1) for n,v in row.items()})
        name='one-frozen-reference-layer-'+str(len(rec['levels']))+'.npz'
        np.savez_compressed(out/name,q=q,w=w,az=az,knots=B.knots,quadrature_radial_breaks=cuts,
                            force3=force3,force5=force5,projection5=proj5,**serial)
        entry['archive']=name;rec['levels'].append(entry);save()
        print('ONE_FIXED_SPHERE_FIFTH_AND_FINITE_ACTUAL_GRAM',json.dumps(entry),flush=True)
if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
