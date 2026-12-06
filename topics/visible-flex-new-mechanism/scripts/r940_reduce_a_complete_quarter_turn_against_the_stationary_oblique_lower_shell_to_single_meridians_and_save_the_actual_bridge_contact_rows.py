"""All-phase distances from a rotating source to the actual southern signed shell.

At fixed Gauss angle the two continuous variables are eliminated exactly.
The Gauss-angle table and reported arithmetic are finite numerical reads.
"""
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
from r940_collapse_every_phase_and_azimuth_of_the_broad_static_oblique_bowl_to_one_true_normal_angle import gauss_meridian


def lower_circles(beta, signed=0., padding=0.):
    beta=np.asarray(beta)
    a,b=gauss_meridian(beta,signed)
    zlo=-.8*a-.6*b
    zhi=np.minimum(padding,-.8*a+.6*b)
    ok=zlo<=zhi
    k=np.clip(np.divide(padding+.8*a,.6*b,out=np.ones_like(b),where=b>0),-1,1)
    return tuple(x[ok] for x in (beta,a,b,np.hypot(a,b),zlo,zhi,k))


def quarter_rows(points, table, stop=np.pi/2, far=False, chunk=40):
    """Physical witness and gradient precede the applied rotation by -tau."""
    points=np.asarray(points,dtype=float).reshape(-1,3)
    beta,a,b,length,zlo,zhi,k=table
    result={name:np.empty((len(points),width)) for name,width in
            [('distance',1),('beta',1),('phase',1),('shell',3),('gradient',3)]}
    direction=-1 if far else 1
    for start in range(0,len(points),chunk):
        y=points[start:start+chunk]
        xx,yy,zz=y[:,0,None],y[:,1,None],y[:,2,None]
        rho=np.hypot(xx,yy)
        norm=np.hypot(rho,zz)
        az=np.arctan2(yy,xx)
        row=np.arange(len(y))
        best=np.full(len(y),np.inf)
        cs=np.empty((len(y),3))
        cb=np.empty(len(y))
        ct=np.empty(len(y))

        def offer(sx,sy,sz,tau,eligible=True):
            sx,sy,sz,tau=np.broadcast_arrays(sx,sy,sz,tau,np.empty((len(y),len(beta))))[:4]
            c=np.cos(tau)
            s=np.sin(tau)
            d2=(xx*c+yy*s-sx)**2+(-xx*s+yy*c-sy)**2+(zz-sz)**2
            val=np.where(eligible,direction*d2,np.inf)
            win=np.argmin(val,axis=1)
            score=val[row,win]
            use=score<best
            if np.any(use):
                i=row[use]
                j=win[use]
                best[use]=score[use]
                cs[use]=np.stack((sx[i,j],sy[i,j],sz[i,j]),axis=1)
                cb[use]=beta[j]
                ct[use]=tau[i,j]

        for tau in sorted({0.,float(stop)}):
            # Maximize projection on a lower-shell circle in the tilted-axis frame.
            c,s=np.cos(tau),np.sin(tau)
            xrot,yrot=xx*c+yy*s,-xx*s+yy*c
            u=direction*(.8*xrot+.6*zz)
            v=direction*yrot
            D=np.hypot(u,v)
            cp=np.divide(u,D,out=-np.ones_like(D),where=D>0)
            cp=np.minimum(cp,k)
            sn=np.where(v<0,-1.,1.)*np.sqrt(np.maximum(0.,1-cp*cp))
            offer(.6*a+.8*b*cp,b*sn,-.8*a+.6*b*cp,tau)
        if stop>0:
            # Interior phase requires parallel horizontal rays for min, antiparallel for max.
            zopt=direction*length*np.divide(zz,norm,out=np.zeros_like(zz),where=norm>0)
            for z in (zlo,zhi,np.clip(zopt,zlo,zhi)):
                cp=np.clip(np.divide(z+.8*a,.6*b,out=np.zeros_like(z+b),where=b>0),-1,1)
                sx=.6*a+.8*b*cp
                for sigma in (-1,1):
                    sy=sigma*b*np.sqrt(np.maximum(0.,1-cp*cp))
                    tgt=np.arctan2(sy,sx)
                    tau=(az-tgt+(np.pi if far else 0.))%(2*np.pi)
                    tau=np.where((rho<1e-15)|(np.hypot(sx,sy)<1e-15),0.,tau)
                    offer(sx,sy,z,tau,tau<=stop)
        c,s=np.cos(ct),np.sin(ct)
        pulled=np.stack((c*cs[:,0]-s*cs[:,1],s*cs[:,0]+c*cs[:,1],cs[:,2]),axis=1)
        delta=y-pulled
        dist=np.linalg.norm(delta,axis=1)
        if not np.allclose(direction*best,dist*dist,rtol=3e-13,atol=1e-13):
            raise ValueError('phase witness disagrees with its squared distance')
        idx=slice(start,start+len(y))
        result['distance'][idx,0]=dist
        result['beta'][idx,0]=cb
        result['phase'][idx,0]=ct
        result['shell'][idx]=cs
        result['gradient'][idx]=np.divide(delta,dist[:,None],out=np.zeros_like(delta),where=dist[:,None]>0)
    return {name:(v[:,0] if v.shape[1]==1 else v) for name,v in result.items()}


def verification(table):
    pts=np.array([[.31,-.27,1.1],[-.47,.60,.17],[.83,.51,-.13],[-.77,-.23,.85]])
    errs=[]
    for far in (False,True):
        rr=quarter_rows(pts,table,far=far)
        beta,a,b,length,zlo,zhi,k=table
        phi=np.linspace(0,2*np.pi,257)
        # Direct finite samples only verify the direction of the continuous-extremum bound.
        cp=np.cos(phi)
        sx=.6*a[:,None]+.8*b[:,None]*cp
        sy=b[:,None]*np.sin(phi)
        sz=-.8*a[:,None]+.6*b[:,None]*cp
        valid=cp<=k[:,None]
        shell=np.stack((sx[valid],sy[valid],sz[valid]),axis=-1)
        for y,d in zip(pts,rr['distance']):
            scores=[]
            for t in np.linspace(0,np.pi/2,33):
                c,s=np.cos(t),np.sin(t)
                yp=np.array([y[0]*c+y[1]*s,-y[0]*s+y[1]*c,y[2]])
                ds=np.linalg.norm(shell-yp,axis=1)
                scores.append(ds.max() if far else ds.min())
            err=max(scores)-d if far else d-min(scores)
            if err>2e-12:raise ValueError(('direct comparison',far,err))
            errs.append(float(err))
        v=np.array([.19,-.31,.17])
        h=1e-6
        fp=quarter_rows(pts+h*v,table,far=far)['distance']
        fm=quarter_rows(pts-h*v,table,far=far)['distance']
        fd=(fp-fm)/(2*h)
        err=float(np.max(abs(fd-rr['gradient']@v)))
        if err>2e-6:raise ValueError(('gradient',far,err))
        errs.append(err)
    return errs


def run(cfg,out):
    radius=cfg['radius']
    beta=np.linspace(0.,np.pi,cfg['meridians']+1)
    tables={j:lower_circles(beta,j*radius) for j in (-1,0,1)}
    summary={'verification':verification(lower_circles(np.linspace(0,np.pi,41))),
             'source_evaluations':0,'physical_fits':0,'fields':{}}
    for kind,item in cfg['fields'].items():
        path=out/'paid'/item[0]
        if hashlib.sha256(path.read_bytes()).hexdigest()!=item[1]:
            raise ValueError('wrong retained source field')
        with np.load(path) as f:
            world=f['world'].reshape(-1,3)
            normal=f['normal'].reshape(-1,3)
            radial=np.asarray(f['radial']).ravel()
            angles=np.asarray(f['angle']).ravel()
        if len(radial)*len(angles)!=len(world):raise ValueError('unexpected field order')
        allrows={}
        records={}
        for i,j,threshold,far in [(0,-1,radius,False),(0,1,radius,False),
                (-1,0,radius,False),(1,0,radius,False),(-1,1,2*radius,False),
                (1,-1,2*radius,False),(0,0,4.5,True),(-1,0,4.5-radius,True),
                (0,-1,4.5-radius,True),(-1,-1,4.5-2*radius,True)]:
            source=world+i*radius*normal
            rows=quarter_rows(source,tables[j],0. if far else np.pi/2,far)
            key=f'{i}_{j}_'+('initial_size' if far else 'quarter_tube')
            margins=threshold-rows['distance'] if far else rows['distance']-threshold
            ix=int(np.argmin(margins))
            pick=np.argsort(margins)[:min(24,len(margins))]
            records[key]=dict(margin=float(margins[ix]),count_negative=int(np.sum(margins<-1e-10)),
                 worst=int(ix),radial=float(radial[ix//len(angles)]),angle=float(angles[ix%len(angles)]),
                 phase=float(rows['phase'][ix]),beta=float(rows['beta'][ix]),
                 source=source[ix].tolist(),shell=rows['shell'][ix].tolist(),
                 gradient=rows['gradient'][ix].tolist())
            for k,v in rows.items():allrows[key+'_'+k]=v
            allrows[key+'_hotspots']=pick
            print('READ',kind,key,json.dumps(records[key],separators=(',',':')),flush=True)
        allrows.update(radial=radial,angle=angles)
        np.savez_compressed(out/(kind+'-all-quarter-gradients.npz'),**allrows)
        summary['fields'][kind]=records
        (out/'continuation.json').write_text(json.dumps(summary,indent=2))
    print('source_evaluations=0 physical_fits=0',flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
