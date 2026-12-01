"""Displacement-controlled, two-clamp nonlinear held path in mm and N.

The material equatorial radial-projection second harmonic measures direction.
Enforce zero sine component at prescribed doubled angle while allowing its
cosine amplitude, shell displacement, and lobe scale to relax independently.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.linalg import null_space,eigvalsh
from q151_ritz import Grid,Ritz,HALF
from release_driver import LEVELS


class HeldPath:
    def __init__(self,s,phase_symmetry=False,fix_amplitude=False):
        self.s=s;self.fix_amplitude=fix_amplitude
        ie=np.argsort(abs(s.g.d-HALF))[:getattr(s.g,'eqRepresentative',2)]
        self.ie=ie
        u=s.g.u
        self.er=np.stack([np.cos(u),np.sin(u),np.zeros_like(u)],axis=-1)
        self.meridian=s.basis.B[0][ie].mean(0)
        self.ind,self.P,_=s.conditioner(True,phase_symmetry=phase_symmetry)

    def observable(self,a,trig):
        s=self.s;ie=self.ie
        weight=(2/len(s.g.u))*trig(2*(s.g.u-a))
        ph,amp,_=s.phase_fields(a)
        def proj(z):
            return np.einsum('nuc,uc,u->',z[0,ie],self.er,weight)/len(ie)
        constant=proj(s.g.y0+ph)
        angular=np.einsum('um,uc,u->mc',s.basis.H[0],self.er,weight)
        row=np.r_[0.,proj(amp),(self.meridian[:,:,None]*angular[:,None,:]).ravel()]
        return constant,row

    def step(self,prior,a,steps,hess):
        s=self.s;ind=self.ind;P=self.P
        c,row=self.observable(a,np.sin)
        projected=row[ind]@P
        norm2=projected@projected
        x=prior.copy();x[0]=a
        x[ind]+=P@(-projected*(c+row@x)/norm2)
        Q=null_space(projected[None,:])
        admissible=P@Q
        co,ro=self.observable(a,np.cos)
        cosProjected=ro[ind]@admissible
        cosNorm=np.linalg.norm(cosProjected)
        orient=np.column_stack((cosProjected/cosNorm,null_space(cosProjected[None,:])))
        admissible=admissible@orient
        initialCos=co+ro@x
        if self.fix_amplitude:
            target,_=self.observable(0.,np.cos)
            x[ind]+=admissible[:,0]*((target-initialCos)/cosNorm)
            initialCos=target
        if initialCos<0:
            x[ind]-=admissible[:,0]*(initialCos/cosNorm)
            initialCos=0.
        if self.fix_amplitude:
            admissible=admissible[:,1:]
            bounds=None
        else:
            bounds=[(-initialCos/cosNorm,None)]+[(None,None)]*(admissible.shape[1]-1)
        final,obs=s.relax(x,(ind,admissible,None),steps,bounds)
        f,g=s.value(final)
        cfinal=co+ro@final
        active=(not self.fix_amplitude) and cfinal<=1e-7
        projGrad=admissible.T@g[ind]
        if active:projGrad[0]=min(0.,projGrad[0])
        constraintRows=[row,ro] if active or self.fix_amplitude else [row]
        J=np.stack(constraintRows)[:,ind]@P
        lagrange=-np.linalg.solve(J@J.T,J@(P.T@g[ind]))
        h=1.e-5
        dc=[]
        for trig in ([np.sin,np.cos] if active or self.fix_amplitude else [np.sin]):
            cm,rm=self.observable(a-h,trig);cp,rp=self.observable(a+h,trig)
            dc.append(((cp+rp@final)-(cm+rm@final))/(2*h))
        nominal=float(g[0]);torque=nominal+lagrange@dc
        obs.update(controlRadialCosMm=float(cfinal),controlRadialSinMm=float(c+row@final),
                   zeroAmplitudeActive=bool(active),projectedGradientInf=float(abs(projGrad).max()),
                   amplitudeReactionN=float(-lagrange[-1]) if self.fix_amplitude else None,
                   observableMultiplierN=float(lagrange[0]),positiveAmplitudeMultiplierN=float(-lagrange[-1]) if active else 0.,
                   nominalAnglePartialNmm=nominal,torqueNmmPerRad=float(torque))
        if hess:
            H=s.hessian(final,ind)
            test=admissible[:,1:] if active else admissible
            v=eigvalsh(test.T@H@test)
            obs['constrainedHessian']=dict(min=float(v[0]),max=float(v[-1]),negative=int((v< -1.e-5).sum()))
        return final,obs


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True);p.add_argument('--out',required=True)
    p.add_argument('--level',choices=LEVELS,default='coarse')
    p.add_argument('--width',type=float,default=.05);p.add_argument('--angles',default='0,15,30,45,60,75,90')
    p.add_argument('--hessian-angles',default='45,90');p.add_argument('--reverse',action='store_true')
    p.add_argument('--resume-template',help='initial state filename template with {deg} from a lower-order forward branch');p.add_argument('--fix-amplitude',action='store_true');p.add_argument('--phase-symmetry',action='store_true');p.add_argument('--basis');p.add_argument('--grid');p.add_argument('--oversample',type=int,default=2)
    args=p.parse_args();nr,nt,K,M=LEVELS[args.level]
    if args.grid:nr,nt=map(int,args.grid.split(','))
    if args.basis:K,M=map(int,args.basis.split(','))
    degs=list(map(float,args.angles.split(',')))
    test=set(map(float,args.hessian_angles.split(','))) if args.hessian_angles else set()
    if args.phase_symmetry:
        from ritz_reduced import ReducedGrid
        grid=ReducedGrid.from_cache(args.cache,nr,nt,args.width,args.oversample)
    else:
        grid=Grid(args.cache,nr,nt,args.width,args.oversample)
    s=Ritz(grid,K,M,'both','q151',args.cache)
    solver=HeldPath(s,args.phase_symmetry,args.fix_amplitude);x=np.zeros(s.size)
    out=Path(args.out);out.mkdir(exist_ok=True,parents=True)
    tag=f'heldPathPositive-{args.level}-s{nr}-u{nt}-k{K}-m{M}-w{args.width}'
    if args.phase_symmetry:tag+='-centralEven'
    if args.fix_amplitude:tag+='-fullLobe'
    data=dict(fixAmplitude=args.fix_amplitude,centralEven=args.phase_symmetry,widthD=args.width,nr=nr,nt=nt,K=K,M=M,controlledDofs=len(solver.ind)-1-int(args.fix_amplitude),records=[])
    paths=[('forward',degs)]
    if args.reverse:paths.append(('return',degs[::-1]))
    for name,aa in paths:
        for deg in aa:
            a=np.deg2rad(deg)
            if args.resume_template and name=='forward':
                with np.load(args.resume_template.format(deg=f'{deg:g}')) as saved:
                    old=saved['coeff'];oldx=saved['x']
                x=np.zeros(s.size);x[:2]=oldx[:2]
                z=x[2:].reshape(s.basis.shape)
                nh,nk=np.minimum(z.shape[:2],old.shape[:2]);z[:nh,:nk]=old[:nh,:nk]
            x,obs=solver.step(x,a,900,name=='forward' and deg in test)
            data['records'].append(dict(branch=name,deg=deg,**obs))
            print(tag,name,deg,'U',obs['U'],'cos',obs['controlRadialCosMm'],'res',obs['projectedGradientInf'],
                  'torque',obs['torqueNmmPerRad'],'H',obs.get('constrainedHessian'),flush=True)
            (out/(tag+'.json')).write_text(json.dumps(data,indent=2)+'\n')
            np.savez_compressed(out/(tag+f'-{name}-{deg:g}.npz'),x=x,coeff=x[2:].reshape(s.basis.shape))

if __name__=='__main__':main()
