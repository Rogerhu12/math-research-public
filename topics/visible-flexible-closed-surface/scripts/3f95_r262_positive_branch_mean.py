"""All-positive-branch squared-debt derivative in the actual moving Cartesian space."""
import hashlib
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix


def raw_fields(C,grid,c,ih):
    with grid.slice(ih):
        frame=grid.base[0]
        return [frame[...,k,:]+grid.apply(c,k)[0] for k in range(1,6)]


def point_cov(V,U,A,M,D,sign,mask,denominator):
    dot=lambda a,b:np.einsum('...i,...i->...',a,b)
    normal=-np.cross(V,U);area=np.linalg.norm(normal,axis=-1)
    normal/=area[...,None]
    E,F,G=dot(V,V),dot(V,U),dot(U,U)
    p=1/np.sqrt(E);q=-F*p/area;r=1/(area*p)
    L,mm,N=(dot(normal,z) for z in (A,M,D))
    aa,bb,dd=p*p*L,p*(q*L+r*mm),q*q*L+2*q*r*mm+r*r*N
    gap=np.hypot(aa-dd,2*bb)
    smallest=(sign*(aa+dd)-gap)/2
    debt=np.where(mask,np.maximum(-smallest,0.),0.)
    # Average the two projectors only at an exact repeated eigenvalue.
    ratio=np.divide(sign,gap,out=np.zeros_like(gap),where=gap>0)
    xx=(1-(aa-dd)*ratio)/2;xy=-bb*ratio;yy=1-xx
    hpp=p*p*xx+2*p*q*xy+q*q*yy;hpq=r*(p*xy+q*yy);hqq=r*r*yy
    h=hpp[...,None]*A+(2*hpq)[...,None]*M+hqq[...,None]*D
    av,au=dot(V,h),dot(U,h)
    alpha,beta=(G*av-F*au)/area**2,(E*au-F*av)/area**2
    lam=sign*smallest
    f=(-2*sign*debt/denominator)[...,None]
    dv=-alpha[...,None]*normal-2*lam[...,None]*(hpp[...,None]*V+hpq[...,None]*U)
    du=-beta[...,None]*normal-2*lam[...,None]*(hpq[...,None]*V+hqq[...,None]*U)
    return debt,[f*dv,f*du,(f*hpp[...,None])*normal,(2*f*hpq[...,None])*normal,
                 (f*hqq[...,None])*normal],int(np.count_nonzero((gap==0)&(debt>0)))


def overall(C,grids,c,old):
    total=sum(g.npoints for g in grids)
    gradient=np.zeros_like(c);hot=[];summed=0.;largest=0.;ties=0;positive=0
    for ig,g in enumerate(grids):
        ref=g.cone_reference(c)
        for ih in range(len(g.h)):
            fields=raw_fields(C,g,c,ih)
            debt,covs,count=point_cov(*fields,ref['sign'],ref['mask'],total)
            summed+=np.vdot(debt,debt);largest=max(largest,float(np.max(debt)))
            positive+=np.count_nonzero(debt);ties+=count
            if old[0]>0:
                for ix,iu in zip(*np.where(debt>=old[0]*.995)):
                    hot.append((ig,(ih,int(ix),int(iu)),float(ref['sign'][ix,iu])))
            with g.slice(ih,need_base=False):
                for k,cov in enumerate(covs,1):
                    gradient+=g.adjoint(cov[None],k)
    mean=float(summed/total)
    if not np.allclose([largest,mean],old,atol=1e-14,rtol=1e-12):
        raise ArithmeticError(('full branch derivative and true observer disagree',largest,mean,old))
    return dict(gradient=csr_matrix(gradient.reshape(1,-1)),hot=hot,mean=mean,maximum=largest,
                positive=int(positive),points=total,ties=ties)


def fd(C,grids,c,data):
    rng=np.random.default_rng(1201259)
    dc=rng.normal(size=c.shape)*2e-5
    delta=1e-4
    original=[g.cone_reference(c) for g in grids]
    exact=float((data['gradient']@dc.ravel())[0]); frozen=[];live=[];flips=[]
    for direction in (-1,1):
        y=c+direction*delta*dc;av=0.;check=0.;modified=0
        for g,ref in zip(grids,original):
            rr=g.cone_reference(y)
            modified+=np.count_nonzero((rr['mask']!=ref['mask']) | (rr['mask']&(rr['sign']!=ref['sign'])))
            for ih in range(len(g.h)):
                f=raw_fields(C,g,y,ih)
                d,_,_=point_cov(*f,ref['sign'],ref['mask'],data['points'])
                d2,_,_=point_cov(*f,rr['sign'],rr['mask'],data['points'])
                av+=np.vdot(d,d);check+=np.vdot(d2,d2)
        frozen.append(float(av/data['points']));live.append(float(check/data['points']));flips.append(int(modified))
    numerical=(frozen[1]-frozen[0])/(2*delta);true_fd=(live[1]-live[0])/(2*delta)
    if abs(exact-numerical)>max(1e-8,3e-6*abs(exact)):
        raise ArithmeticError(('actual positive hinge derivative',exact,numerical))
    return dict(frozen_mask_derivative=numerical,actual_gradient=exact,absolute_error=abs(exact-numerical),
                live_mask_derivative=true_fd,live_initial_mask_changes=flips,positive_points=data['positive'],
                total_points=data['points'],tie_subgradients=data['ties'],all_near_max_points=len(data['hot']))


def constraints(C,contacts,data):
    mean,peak=data['mean'],data['maximum']
    if mean<=0 or peak<=0:raise ValueError('no positive actual branch debt')
    result=[]
    # Zero is feasible. A predicted relative decrease of the squared-debt
    # mean requires one percent as much relative inward slope at the maximum.
    inward=.01*peak/mean*data['gradient']
    for ig,at,sign in data['hot']:
        g=contacts.gs[ig];six=C.actual_six(g,contacts.c,at)
        vals,dirs=C.principal(six);signed=sign*vals
        for i in np.flatnonzero(signed<=np.min(signed)+1e-10):
            cov,bias,_=C.curvature_covectors(six,dirs[:,i],-sign)
            result.append((C.coefficient_row(g,at,cov)-inward,bias-peak,'all-near-max-inward',False))
    result.append((data['gradient'],mean,'all-positive-squared-mean',True))
    return result


def retained_from_zero(C,grids,initial):
    """Replay the previous actual initial-principal rows without rebuilding metric or pose rows."""
    from collections import defaultdict
    restored={}
    for ig,g in enumerate(grids):
        _,debt,ref=g.cone_debts(initial,True)
        phases=defaultdict(set)
        for ih,ix,iu in C.sites(g,debt,-.003,per_chart=3):
            if ih:phases[(ix,iu,float(ref['sign'][ix,iu]))].add(ih)
        for (ix,iu,sign),times in phases.items():
            at=(0,ix,iu);x=C.actual_six(g,initial,at)
            vals,dirs=C.principal(x);chosen=sign*vals;weak=int(np.argmin(chosen))
            if min(chosen)<=0:continue
            local=max((max(0.,-float(np.min(sign*C.principal(C.actual_six(g,initial,(ih,ix,iu)))[0])))
                       for ih in times),default=0.)
            if local<=.003 or chosen[weak]>=.6*local:continue
            _,_,pq=C.curvature_covectors(x,dirs[:,1-weak],-sign)
            unit=pq/np.linalg.norm(pq)
            if unit[np.argmax(abs(unit))]<0:unit=-unit
            floor=.1*float(max(chosen))
            key=(ig,*at,sign,*unit,floor)
            restored[key]=(ig,at,sign,unit,floor)
    return restored


def probe(C,near):
    from argparse import ArgumentParser
    from pathlib import Path
    parser=ArgumentParser(add_help=False,allow_abbrev=False)
    for k in ('parent','shoulder','warm','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    for k in ('spans','modes','time-degree','radial','angles','phases'):
        parser.add_argument('--'+k,type=int,required=True)
    a,_=parser.parse_known_args()
    s=C.R.Space(a.shoulder,a.parent,a.spans,a.modes,a.time_degree)
    s.diameter_search=3.694;s.curvature_search=2.704
    c=C.R.load_field(a.warm,s,observe=True)
    grids=[C.R.B.Grid(s,a.radial+j,a.angles+k,a.phases+l,offset,'probe-'+str(i))
           for i,(j,k,l,offset) in enumerate(((0,0,0,.5),(5,13,2,.231),(11,25,4,.137)))]
    rows=[g.cone_debts(c) for g in grids];old=near.objective(rows)
    data=overall(C,grids,c,old)
    C.R.emit('isolated-complete-positive-mean-differential',field=C.R.sha(c),mean=data['mean'],
             maximum=data['maximum'],**fd(C,grids,c,data))


def grid_signature(grids):
    digest=hashlib.sha256()
    for grid in grids:
        for array in (grid.h,grid.u):
            data=np.asarray(array,dtype='<f8')
            digest.update(np.array([len(data)],dtype='<i8').tobytes())
            digest.update(data.tobytes())
        for chart,points in grid.blocks:
            digest.update(np.array([chart,len(points)],dtype='<i8').tobytes())
            digest.update(np.asarray(points,dtype='<f8').tobytes())
    return digest.hexdigest()


def load_step(C,grids,c,description):
    base_path,direction_path,step=description
    space=grids[0].s
    # The normal reader verifies all family, reference, frame and domain IDs.
    # Keep the old shape to reproduce the accepted update before transferring it.
    C.R.load_field(Path(base_path),space)
    with np.load(base_path,allow_pickle=False) as archive:
        base=archive['c'].copy()
    if base.ndim!=4 or base.shape[-1]!=3:
        raise ValueError('invalid coefficient tensor in the retained parent')

    alpha=float(step)
    if not np.isfinite(alpha) or alpha<=0:
        raise ValueError('invalid retained step fraction')
    signature=grid_signature(grids)
    with np.load(direction_path,allow_pickle=False) as saved:
        direction=saved['direction'].reshape(base.shape)
        if str(saved['base'])!=C.R.sha(base) or str(saved['direction_sha'])!=C.R.sha(direction):
            raise ValueError('parent or direction identity mismatch')
        accepted=base+alpha*direction
        original_sha=C.R.sha(accepted)
        transfer=None
        if accepted.shape!=c.shape:
            accepted,transfer=C.R.P.prolong(accepted,space.spans,space.modes,space.time_degree)
        if not np.array_equal(accepted,c):
            raise ValueError('retained rows must come from the accepted parent plus its actual step')
        if 'grid_sha' in saved:
            if str(saved['grid_sha'])!=signature:
                raise ValueError('stored row indices require the original three material grids')
        else:
            # The first two-step producer predates the grid digest. Accept that
            # one recorded archive only, on its original literal grids.
            if hashlib.sha256(Path(direction_path).read_bytes()).hexdigest()!='599c0de5b1bd8edadcd12071449404a42401cc302ecf76be4a0c90e3de0b6ac5':
                raise ValueError('unrecognized legacy direction')
            if signature!='62148e771c57097d0258fc8c65af16b24a8cc1452c200215bbb66fa4d587194c':
                raise ValueError('legacy rows require their recorded three material grids')
        restored={}
        for ig,ih,ix,iu,sign,p,q,floor in saved['retained']:
            ii=[int(z) for z in (ig,ih,ix,iu)]
            if list((ig,ih,ix,iu))!=ii or min(ii)<0 or ii[0]>=len(grids) or ih!=0:
                raise ValueError('invalid retained row address')
            g=grids[ii[0]]
            if ix>=len(g.labels) or iu>=len(g.u) or sign not in (-1,1) or floor<=0 or not np.isfinite(floor):
                raise ValueError('invalid retained material direction')
            if abs(np.hypot(p,q)-1)>5e-15:
                raise ValueError('invalid retained unit direction')
            key=(*ii,sign,p,q,floor)
            restored[key]=(ii[0],tuple(ii[1:]),sign,np.array((p,q)),floor)
        if len(restored)!=len(saved['retained']):
            raise ValueError('duplicate retained directions')
    C.R.emit('replayed-retained-accepted-step',parent=C.R.sha(base),field=C.R.sha(c),
             direction=C.R.sha(direction),alpha=alpha,original_accepted=original_sha,
             grid_sha=signature,count=len(restored),transfer=transfer)
    return restored


def stage_direction(C,contacts,c,d,retained,old,radius,exchange):
    """Save a small private direction before any expensive nonlinear observation."""
    from pathlib import Path
    import os, sys
    out=Path(sys.argv[sys.argv.index('--out')+1]);folder=out/'trial-directions';folder.mkdir(exist_ok=True)
    digest=C.R.sha(d);filename=folder/(C.R.sha(c)[:16]+'-'+digest[:16]+'.npz')
    tmp=filename.with_suffix('.partial')
    identifiers=np.array([[ig,*at,sign,*pq,floor] for ig,at,sign,pq,floor in retained.values()],dtype=float).reshape(-1,8)
    with tmp.open('wb') as f:
        np.savez(f,base=C.R.sha(c),direction=d.ravel(),direction_sha=digest,retained=identifiers,
                 grid_sha=grid_signature(contacts.gs),
                 old=np.array(old),radius=radius,exchange=exchange)
        f.flush();os.fsync(f.fileno())
    tmp.replace(filename)
    C.R.emit('persisted-actual-positive-mean-direction',parent=C.R.sha(c),direction=digest,
        size=filename.stat().st_size,retained_principals=len(identifiers),exchange=exchange,radius=radius)

