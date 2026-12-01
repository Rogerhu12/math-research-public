"""Release and stability calculation for q151. Store computed arrays outside git."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
from q151_ritz import Grid,Ritz

LEVELS={'pilot':(8,32,3,2),'coarse':(12,48,4,4),'medium':(20,64,6,6),
        'fine':(28,96,8,10),'extra':(40,128,12,14)}


def run(args):
    out=Path(args.out);out.mkdir(exist_ok=True,parents=True)
    nr,nt,K,M=LEVELS[args.level]
    if args.grid:nr,nt=map(int,args.grid.split(','))
    if args.basis:K,M=map(int,args.basis.split(','))
    grid=Grid(args.cache,nr,nt,args.width,args.oversample)
    settings=dict(radialSpansPerShoulder=nr,angles=nt,meridianFunctionsPerOrder=K,maxAngularOrder=M,
                  phaseOversampling=args.oversample,blendD=args.width,retained=args.hold,
                  natural=args.natural,initiallyBoth=args.same_preload,reflectionSymmetricSubspace=args.symmetric,level=args.level)
    summary=dict(settings=settings,runs=[])
    base=f'{args.natural}-{args.hold}-{args.level}-s{nr}-u{nt}-k{K}-m{M}-w{args.width}-P{int(args.same_preload)}'
    if args.symmetric:base+='-sym'
    prefix=base+f'-seed{args.seed}-A{args.start_lobe}'
    s=None
    for deg in map(float,args.angles.split(',')):
        angle=np.deg2rad(deg)
        if s is None or args.same_preload:
            preload=angle if args.same_preload and args.hold!='both' else None
            s=Ritz(grid,K,M,args.hold,args.natural,args.cache,preload)
            lock=args.natural=='revolution' and args.hold=='free' and preload is None
            if args.symmetric and (abs(angle)>1e-14 or args.seed):
                raise ValueError('symmetric continuation requires angle 0 and seed 0')
            wh=s.conditioner(lock,args.symmetric);ind,P,lam=wh
        x=np.zeros(s.size);x[0]=angle
        if args.start_lobe is not None:x[1]=args.start_lobe-1
        if s.basis.extra:x[-len(s.basis.extra):]=1
        if args.resume:
            with np.load(args.resume) as prev:
                old=prev['coeff'];x[:2]=prev['x'][:2]
            Z=x[2:2+s.basis.size].reshape(s.basis.shape)
            n,k=np.minimum(old.shape[:2],Z.shape[:2]);Z[:n,:k]=old[:n,:k]
        if args.seed:
            z=x[2:2+s.basis.size].reshape(s.basis.shape)
            rng=np.random.default_rng(abs(args.seed));z[1:5]+=.05*np.sign(args.seed)*rng.normal(size=z[1:5].shape)
        initial=s.value(x,True);f,g=s.value(x)
        direction=np.random.default_rng(72631).normal(size=x.size);direction/=np.linalg.norm(direction)
        h=1e-5
        fd=(s.value(x+h*direction)[0]-s.value(x-h*direction)[0])/(2*h)
        ad=g@direction;start=time.monotonic()
        xf,obs=s.relax(x,wh,args.maxiter)
        np.savez_compressed(out/(prefix+f'-a{deg:g}.npz'),x=xf,coeff=xf[2:2+s.basis.size].reshape(s.basis.shape))
        record=dict(angle=deg,seed=args.seed,startLobe=args.start_lobe,initial=initial,final=obs,
            dofs=len(ind),initialProjectedGradInf=float(abs(P.T@g[ind]).max()),restStiffnessMin=float(lam.min()),restStiffnessMax=float(lam.max()),
            naturalAreaMm2=float(s.weights.sum()),fdRelative=float(abs(fd-ad)/max(1,abs(fd),abs(ad))),
            seconds=time.monotonic()-start)
        if args.hessian=='all' or (args.hessian=='positive' and obs['U']>1e-5):
            H=s.hessian(xf,ind);phys=eigvalsh(H);norm=eigvalsh(P.T@H@P)
            record['hessian']=dict(min=float(phys[0]),max=float(phys[-1]),
                                  whitenedMin=float(norm[0]),whitenedMax=float(norm[-1]),
                                  negative=int((norm< -1e-5).sum()),nearZero=int((abs(norm)<=1e-5).sum()))
            record['phaseDerivativeAtFixedCoefficients']=float(s.value(xf)[1][0])
        summary['runs'].append(record)
        print(prefix,deg,'iter',obs['iterations'],'U',obs['U'],'phase',obs['phaseDeg'],
              'R2',obs['equatorR2'],'gradient',obs['whitenedGradInf'],'H',record.get('hessian'),flush=True)
        (out/(prefix+f'-angles{args.angles}.json')).write_text(json.dumps(summary,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True);p.add_argument('--out',required=True)
    p.add_argument('--level',choices=LEVELS,default='coarse')
    p.add_argument('--hold',choices=['free','one','both'],default='free')
    p.add_argument('--natural',choices=['q151','revolution'],default='q151')
    p.add_argument('--angles',default='15,45,75,90,89.5,90.5')
    p.add_argument('--seed',type=int,default=0);p.add_argument('--start-lobe',type=float)
    p.add_argument('--width',type=float,default=.05);p.add_argument('--oversample',type=int,default=2)
    p.add_argument('--hessian',choices=['all','positive','none'],default='positive')
    p.add_argument('--grid');p.add_argument('--basis');p.add_argument('--maxiter',type=int,default=900)
    p.add_argument('--symmetric',action='store_true');p.add_argument('--resume');p.add_argument('--same-preload',action='store_true')
    run(p.parse_args())
