"""Use actual S-branch material rows, proper ring scale, an angular inverse and genuine nonplanar spatial updates."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
import r940b_tilted_blind_cap_and_curved_tube_physical_two_jets as base
import r940b_s_bend_complete_shoulders_and_same_material_spatial_solver as parent
from r940b_full_latitude_length_centers_and_physical_second_derivatives import Reader,jet_shift
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured,SCIENCE,listify,pack,system,propose
from math import comb

SIZE,ARC=0,1
SHIFT=slice(2,18)
FIELD=slice(18,42)


def radial(t,k):
    x=t/base.L
    if k.startswith('lower'):x=np.ones_like(x)
    if k.startswith('upper'):x=np.zeros_like(x)
    def b(n,j):return comb(n,j)*x**j*(1-x)**(n-j)
    f=np.stack((x**3*(10+x*(-15+6*x)),b(8,3),b(8,4),b(8,5)),axis=1)
    d=np.stack((30*x**2*(1-x)**2,*(8*(b(7,j-1)-b(7,j)) for j in (3,4,5))),axis=1)/base.L
    dd=np.stack((60*x*(1-x)*(1-2*x),*(56*(b(6,j-2)-2*b(6,j-1)+b(6,j)) for j in (3,4,5))),axis=1)/base.L**2
    if k!='tube':d.fill(0.);dd.fill(0.)
    return f,d,dd


class Surface:
    def __init__(self,q,coeff,order):
        self.reader=Reader(q,order,coeff[FIELD])
        self.c=np.copy(coeff)

    def six(self,k,t,p):
        t,p=np.asarray(t),np.asarray(p)
        basis=radial(t,k);V,W,H=(b@self.c[SHIFT].reshape(4,4) for b in basis)
        X=self.reader.read(k,t,p+V[:,3],self.c[SIZE],self.c[ARC])
        return jet_shift(X,V,W,H,V[:,3])


def metrics(surf,blocks,with_gauss=False):
    out=[];labels=[];gauss=[]
    for k,t,p,g in blocks:
        Y=surf.six(k,t,p)
        if with_gauss:
            N=np.cross(Y[:,1],Y[:,2]);area2=np.sum(N*N,axis=1)
            if np.any(area2<=0):raise ArithmeticError('singular physical curvature sample')
            b2=np.einsum('ni,nji->nj',N,Y[:,3:])
            gauss.append((b2[:,0]*b2[:,2]-b2[:,1]**2)/area2**2)
        X=Y[:,1:3]/np.sqrt(g)[:,:,None]
        out.append(X@X.swapaxes(1,2));labels.extend(zip([k]*len(t),t,p,strict=True))
    if with_gauss:return np.concatenate(out),labels,np.concatenate(gauss)
    return np.concatenate(out),labels


@measured('all_actual_spatial_material_peaks_and_RMS')
def assess(q,c,grids,order):
    surface=Surface(q,c,order);rows=[]
    for grid in grids:
        H,labels,kg=metrics(surface,grid.blocks,True);ev=np.linalg.eigvalsh(H)
        eta=np.max(abs(ev-1),axis=1);idx=int(np.argmax(eta))
        rows.append(dict(eta=float(eta[idx]),rms=float(np.sqrt(np.mean(np.sum(pack(H-np.eye(2))**2,axis=1)))),
            site=labels[idx],spectrum=ev[idx],sites=len(ev),minimum_moving_gaussian_curvature=float(kg.min()),
            minimum_curvature_site=labels[int(np.argmin(kg))],samples_below_minus_point_zero_four=int(np.sum(kg<-.04))))
    return rows


@measured('four_velocity_linear_families_and_remaining_scalar')
def velocity(q,c,blocks,order):
    surf=Surface(q,c,order);A=[];b=[];remaining=[]
    for k,t,p,g in blocks:
        if k!='tube':continue
        for v in np.unique(t):
            ix=np.flatnonzero(t==v);X=surf.six(k,t[ix],p[ix]);Y,P=X[:,1],X[:,2]
            speed=np.linalg.norm(P,axis=1);U=P/speed[:,None]
            m=np.sqrt(g[ix,0]);D=np.sqrt(g[ix,1]);basis,db,_=radial(t[ix],k)
            # General first derivative about the actual partial normalization (G need not yet be exact).
            # A common phase also shifts the angle at which the old E,F,G are read.
            hh=np.stack((np.sum(Y*Y,axis=1),np.sum(Y*P,axis=1),speed**2),axis=1)
            hp=np.stack((2*np.sum(Y*X[:,4],axis=1),np.sum(X[:,4]*P+Y*X[:,5],axis=1),
                         2*np.sum(P*X[:,5],axis=1)),axis=1)
            best=np.max(abs(np.linalg.eigvalsh(X[:,1:3]@X[:,1:3].swapaxes(1,2)/np.sqrt(g[ix,:,None]*g[ix,None,:]))-1),axis=1)
            weights=np.sqrt(.15+best**2)
            pieces=np.zeros((len(ix),3,4,4))
            pieces[:,0,:,:3]=2*db[:,:,None]*Y[:,None,:]
            pieces[:,1,:,:3]=db[:,:,None]*P[:,None,:]
            pieces[:,:, :,3]=hp[:,:,None]*basis[:,None,:]
            pieces[:,0,:,3]+=2*hh[:,1,None]*db
            pieces[:,1,:,3]+=hh[:,2,None]*db
            scale=np.stack((m*m,m*D/np.sqrt(2),D*D),axis=1)
            A.extend((pieces*(weights[:,None]/scale)[:,:,None,None]).reshape(-1,16))
            b.extend(((hh-np.stack((m*m,np.zeros_like(m),D*D),axis=1))*weights[:,None]/scale).ravel())
            remaining.append([float(v),float(np.ptp(np.sum(Y*Y,axis=1))),float(np.mean(np.sum(Y*Y,axis=1)-m*m)),
                              float(np.ptp(np.sum(Y*U,axis=1)))])
    A=np.array(A);b=np.array(b)
    normal=A.T@A+.02*np.eye(16)
    return np.linalg.solve(normal,-A.T@b),remaining


@measured('twenty_four_nonplanar_spatial_columns_signed_and_typed')
def moment_step(q,c,order):
    tt,pp=np.meshgrid(np.linspace(.035*base.L,.965*base.L,9),2*np.pi*(np.arange(17)+.37)/17,indexing='ij')
    t=tt.ravel();p=pp.ravel();blocks=[('tube',t,p,base.target(t))]
    def both(co):
        H,_,K=metrics(Surface(q,co,order),blocks,True)
        return H,K
    root,curvature=both(c);J=[];JK=[]
    for j in range(FIELD.start,FIELD.stop):
        e=np.zeros(42);e[j]=3e-5;hp,kp=both(c+e);hn,kn=both(c-e)
        J.append((hp-hn)/(2*e[j]));JK.append((kp-kn)/(2*e[j]))
    J=np.stack(J,axis=-1);direction=np.sin(np.arange(24)+.76);direction/=np.linalg.norm(direction)
    e=np.zeros(42);e[FIELD]=direction;errs=[]
    for h in (9e-5,4.5e-5):
        a=J@direction;hp,kp=both(c+h*e);hn,kn=both(c-h*e);fd=(hp-hn)/(2*h)
        errs.append(float(np.max(abs(fd-a))/max(1.,np.max(abs(a)))))
        ck=np.stack(JK,axis=1)@direction
        errs.append(float(np.max(abs((kp-kn)/(2*h)-ck))/max(1.,np.max(abs(ck)))))
    if not np.all(np.isfinite(errs)) or max(errs)>4e-4:return [],errs
    d,U=np.linalg.eigh(root);ev=np.einsum('nav,nabk,nbv->nvk',U,J,U)
    w=np.sqrt(.1+np.max(abs(d-1),axis=1)**2)
    JJ=(pack(J)*w[:,None,None]).reshape(-1,24);z=(pack(root-np.eye(2))*w[:,None]).ravel()
    M,g,h,_=system([JJ],[z]);ridge=propose(M,g,h,.05)
    offers=[('fixed-material-noncircular-rings',ridge)]
    pocket=curvature<-.04
    if np.any(pocket):
        active=np.stack(JK,axis=1)[pocket]
        PM,pg,ph,_=system([JJ,4*active],[z,4*(curvature[pocket]+.04)])
        offers.append(('coherent-negative-curvature-and-true-Gram',propose(PM,pg,ph,.05)))
    A=ev.reshape(-1,24);b=(d-1).ravel()
    lp=linprog(np.r_[np.zeros(24),1.],A_ub=np.c_[np.vstack((A,-A)),-np.ones(2*len(b))],
               b_ub=np.r_[-b,b],bounds=[(-.4,.4)]*24+[(0,None)],method='highs')
    if lp.success:offers.insert(0,('nonplanar-full-spectrum',lp.x[:-1]))
    return offers,errs

def cloud(surf,n=43):
    angle=2*np.pi*np.arange(n)/n
    data=[];outward_sign=[]
    for k,stops in (('tube',np.unique(np.r_[np.linspace(0,base.L,53),.1+4.65*base.DELTA,.1+4.65*(1-base.DELTA)])),
                    ('upper',np.linspace(0,1,21)[1:]),('lower',np.linspace(0,1,24)[1:]),
                    ('upper-flat',np.linspace(1.13,1.16,5)[1:-1]),
                    ('lower-flat',np.linspace(0,.32,13)[1:-1])):
        v,p=np.meshgrid(stops,angle,indexing='ij');data.append(surf.six(k,v.ravel(),p.ravel()));outward_sign.extend([(-1 if k in ('upper','lower-flat') else 1)]*v.size)
    y=np.concatenate(data);V=y[:,1:3];N0=np.cross(V[:,0],V[:,1])
    area=np.linalg.norm(N0,axis=1)
    if not np.all(area>0) or not np.all(np.isfinite(y)):raise ArithmeticError('physical chart singular')
    nm=(N0/area[:,None])*np.asarray(outward_sign)[:,None];h=V@V.swapaxes(1,2);wh=np.linalg.inv(np.linalg.cholesky(h))
    ii=np.einsum('ni,nji->nj',nm,y[:,[3,4,4,5]]).reshape(-1,2,2)
    curve=float(np.max(abs(np.linalg.eigvalsh(wh@ii@wh.swapaxes(1,2)))))
    # The lower polar center has a regular Cartesian tangent plane and is on the tiny unfolded patch.
    origin=surf.six('lower-flat',np.zeros(2),np.array([0.,np.pi/2]))
    n0=np.cross(origin[0,1],origin[1,1]);n0/=np.linalg.norm(n0)
    X=np.vstack((y[:,0],origin[0,0]));normal=np.vstack((nm,-n0))
    rs=np.r_[np.linspace(0,1.13,28)[1:],.035,.15,.265]
    rr,pp=np.meshgrid(rs,angle,indexing='ij')
    x=rr.ravel()*np.cos(pp.ravel());z=rr.ravel()*np.sin(pp.ravel())
    # Refine in the small stationary relief as well as on the three marks.
    extra=[]
    for cx,cy,rad in ((.15,0,.115),(0,0,.002),(.012,0,.002),(0,.012,.002)):
        for fac in (0.,.38,.76,.99):
            ar=angle if fac else np.array([0.])
            extra.extend(zip(cx+rad*fac*np.cos(ar),cy+rad*fac*np.sin(ar),strict=True))
    extra=np.unique(np.array(extra),axis=0)
    xx=np.r_[x,extra[:,0]];zz=np.r_[z,extra[:,1]]
    labels=np.unique(np.stack((xx,zz),axis=1),axis=0)
    cap,cn=base.upper_static(labels[:,0],labels[:,1]);return X,normal,cap,cn,curve


@measured('all_sampled_sweeps_actual_curvature_both_ordered_balls_grip_and_displacement')
def geometry(surf):
    X,nm,cap,cn,curve=cloud(surf);loc=np.vstack((X,cap))
    hull=loc[ConvexHull(loc).vertices]
    D=float(np.max(pdist(hull)));tau=.1*D;rows=[]
    pi=None
    for b in np.linspace(0.,2*np.pi,13):
        c,s=np.cos(b),np.sin(b);rot=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        loc=np.vstack((X@rot,cap));n=np.vstack((nm@rot,cn));tree=cKDTree(loc)
        worst=-np.inf
        for sign in (-1,1):
            dist,ix=tree.query(loc+sign*tau*n,k=2)
            other=np.where(ix[:,0]==np.arange(len(loc)),1,0)
            worst=max(worst,float(np.max(tau*tau-dist[np.arange(len(loc)),other]**2)))
        rows.append(worst)
        if abs(b-np.pi)<1.e-8:pi,pin=loc,n
    e=np.array([12.,0.,-5.])/13
    orig=np.vstack((X,cap));witness=orig[int(np.argmax(orig@e))]
    held=float(witness@e-max(pi@e))
    # The continuous analogue follows from a verified exterior supporting plane.
    # This uses only these actual point clouds and their oriented inward center partners.
    in_clearance=np.linalg.norm(witness-(pi-tau*pin),axis=1)-.4*D
    worst_in=int(np.argmin(in_clearance))
    far=float(np.max(np.linalg.norm(witness-pi,axis=1)))
    Dpi=float(np.max(pdist(pi[ConvexHull(pi).vertices])))
    passed=bool(np.all(np.isfinite([D,curve,held,*rows])) and tau*max(curve,.82)<1
        and max(rows)<=3e-8 and in_clearance[worst_in]>=-3e-8 and held>.3*D and 2.26>=.2*D)
    return dict(sampled_D=D,actual_sampled_tau=tau,curvature_ratio=curve*tau,
        positive_ordered_ball_defects=rows,support_gap=held,support_witness=witness,
        opposite_phase_sampled_D=Dpi,witness_plus_H_minus_Dpi=far+.3*D-Dpi,
        interior_partner_min_gap=float(in_clearance[worst_in]),interior_partner_index=worst_in,fixed_grip=2.26,
        passed_sampled=passed,continuous_seed_geometry=False,continuous_metric=False)



def main(src,out):
    out.mkdir(parents=True,exist_ok=True)
    parent_file=next(src.rglob('actual-r940b-sbend-world-and-registration.npz'))
    previous=json.loads(parent_file.with_name('summary.json').read_text())
    if not previous['complete'] or previous['material']!=base.MATERIAL:raise ValueError('wrong S-bend parent')
    with np.load(parent_file,allow_pickle=False) as original:
        q=original['q'].copy()
        if q.shape!=(parent.COUNT,) or str(original['material'])!=base.MATERIAL:raise ValueError('saved physical coefficients')
    c=np.zeros(42);state=dict(material=base.MATERIAL,parent_run=PARENT_RUN,parent_artifact=PARENT_ARCHIVE,
                              parent_actual_updates=len(previous['accepted']),accepted=[],rounds=[],complete=False)
    def save():
        state['scientific_costs']=SCIENCE;state['exclusive_scientific_ns']=sum(a['exclusive_ns'] for a in SCIENCE.values())
        temp=out/'result.tmp';temp.write_text(json.dumps(state,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        temp.replace(out/'summary.json')
        np.savez_compressed(out/'r940b-normalized-latitude-current.npz',q=q,projection_center_and_shape=c,material=base.MATERIAL)
    try:
        grids=[parent.Rule(a,b,d) for a,b,d in ((21,32,.28),(27,48,.15),(32,73,.56),(35,89,.31))]
        before=assess(q,c,grids,65)
        if any(abs(a['eta']-b['eta'])>2e-9 for a,b in zip(before[:3],previous['final'],strict=True)):
            raise ArithmeticError('true S-bend endpoint on original material rows')
        state['initial']=before;state['initial_geometry']=geometry(Surface(q,c,65));save()
        def compete(offers,record):
            nonlocal c,before
            ranked=[]
            for name,v in offers:
                if not np.all(np.isfinite(v)):continue
                row=dict(name=name,coeff=v);record['trials'].append(row)
                try:work=assess(q,v,grids[:1],65)
                except (ArithmeticError,ValueError) as exc:
                    row['rejected']=str(exc);continue
                row['work']=work
                if not parent.improves(work,before[:1]):continue
                try:
                    full=assess(q,v,grids,65)
                except (ArithmeticError,ValueError) as exc:
                    row['rejected']=str(exc);continue
                row['four']=full
                if parent.improves(full,before):ranked.append((parent.merit(full),name,v,full))
            for _,name,v,full in sorted(ranked,key=lambda item:item[0]):
                refined=assess(q,v,grids,97)
                record.setdefault('higher_order_checks',[]).append(dict(name=name,rows=refined))
                if not parent.improves(refined,before):continue
                geo=geometry(Surface(q,v,97))
                record.setdefault('actual_physical_reads',[]).append(dict(name=name,geometry=geo))
                if not geo['passed_sampled']:continue
                moved=bool(c[SIZE]!=v[SIZE] or np.any(c[FIELD]!=v[FIELD]) or
                           np.any(c[SHIFT].reshape(4,4)[:,:3]!=v[SHIFT].reshape(4,4)[:,:3]))
                angle=bool(c[ARC]!=v[ARC] or np.any(c[SHIFT].reshape(4,4)[:,3]!=v[SHIFT].reshape(4,4)[:,3]))
                c=v.copy();before=refined
                state['accepted'].append(dict(name=name,spatial=moved,material=angle,rows=refined,geometry=geo))
                save();return
        for kind in ('actual-ring-scale-and-clock','center-and-twist','nonplanar-ring-shape','center-and-twist'):
            row=dict(kind=kind,trials=[]);state['rounds'].append(row);offers=[]
            if kind=='actual-ring-scale-and-clock':
                for size,arc in ((1.,1.),(.75,.75),(.5,.5),(.25,.25),(0.,1.),(1.,0.),(.5,1.),(1.,.5),(.125,.25)):
                    v=c.copy();v[:2]=(size,arc);offers.append((f'size{size}-arc{arc}',v))
            elif kind=='center-and-twist':
                blocks=[block for grid in grids[:2] for block in grid.blocks if block[0]=='tube']
                step,diag=velocity(q,c,blocks,65);row['radial_variance_and_tangent_diagnostics']=diag
                step/=max(1.,np.max(abs(step))/.75)
                for factor in (1.,.5,.25,.125,.0625):
                    v=c.copy();v[SHIFT]+=factor*step;offers.append((f'center-velocity-{factor}',v))
            else:
                dirs,tests=moment_step(q,c,49);row['signed_physical_direction_errors']=tests
                for name,step in dirs:
                    step/=max(1.,np.max(abs(step))/.55)
                    for factor in (1.,.5,.25,.125,.0625):
                        v=c.copy();v[FIELD]+=factor*step;offers.append((name+str(factor),v))
            compete(offers,row);save()
        state.update(complete=True,final=before,final_geometry=geometry(Surface(q,c,97)),
                     continuous_metric_verified=False,continuous_shape_geometry_verified=False)
    except Exception as exc:
        state['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),initial=state.get('initial'),
            final=state.get('final'),accepted=[(a['name'],a['spatial'],a['material']) for a in state['accepted']],
            final_geometry=state.get('final_geometry'),exclusive_scientific_ns=state['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('parent',type=Path);parser.add_argument('out',type=Path)
    parser.add_argument('--run',dest='run',type=int,required=True);parser.add_argument('--artifact',dest='artifact',type=int,required=True)
    args=parser.parse_args();PARENT_RUN=args.run;PARENT_ARCHIVE=args.artifact;main(args.parent,args.out)
