"""Solve the fixed R940B material with free blind-cap pose, both noncircular rims and the full sleeve."""
import argparse,json
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import (
    measured,SCIENCE,listify,pack,system,propose)
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import (
    N,L,A,B,R,CAP,MATERIAL,THETA,POSE,EDGE,COUNT,SLICES,ROWS,HARMONICS,DELTA,
    upper_static,target,maps,frozen)
from r940b_returned_vertical_spine_and_registered_equal_length_meridians import (
    spatial_jets,COUNT,START,FOLD,seed_clock,number,total_length,angle_data,density)

FAMILY='R940B same metric, S bend with returned vertical end, complete shoulders and two developable face bends'


def registered_rows(v,p,q,kind,g):
    if kind=='tube':
        s,a,j=maps(v,p,q)
        if np.any(s<-.00000001) or np.any(s>L+.00000001):raise ValueError('radial map range')
    else:s,a=v,p;j=np.broadcast_to(np.eye(2),(len(v),2,2))
    X=spatial_jets(s,a,q,kind)
    T=(j.swapaxes(1,2)@X[:,1:3])/np.sqrt(g)[:,:,None]
    return T@T.swapaxes(1,2)


class Rule:
    def __init__(self,n,m,off):
        self.blocks=[]
        for kind,vv in (('tube',np.unique(np.r_[np.linspace(0,L,n),.1,.1+4.65*DELTA,
                         .1+4.65*(1-DELTA),4.75,L*DELTA,L*(1-DELTA)])),
                        ('upper',np.linspace(0,1,11)),('lower',np.linspace(0,1,12)),
                        ('upper-flat',np.linspace(1.13,1.16,4)),('lower-flat',np.linspace(.018,.32,9))):
            v,p=np.meshgrid(vv,2*np.pi*(np.arange(m)+off)/m,indexing='ij')
            v=v.ravel();p=p.ravel()
            self.blocks.append((kind,v,p,frozen(v,p,kind)))
    @measured('complete_true_three_Gram_and_caps')
    def read(self,q):
        h=[];tabs=[]
        for k,v,p,g in self.blocks:
            H=registered_rows(v,p,q,k,g);h.append(H)
            tabs.extend((k,x,y) for x,y in zip(v,p,strict=True))
        h=np.concatenate(h);d=np.linalg.eigvalsh(h);p=np.max(abs(d-1),axis=1)
        i=int(np.argmax(p));res=pack(h-np.eye(2))
        return dict(eta=float(p[i]),rms=float(np.sqrt(np.mean(np.sum(res**2,axis=1)))),site=tabs[i],
            eigen=d[i],sites=len(h)),h

    def subset(self,peaks):
        out=[];start=0
        for k,v,p,g in self.blocks:
            arr=peaks[start:start+len(v)];start+=len(v)
            take=list(np.linspace(0,len(v)-1,43 if k=='tube' else 14,dtype=int))
            bands=np.minimum(7,(8*(v-v.min())/(v.max()-v.min())).astype(int))
            for i in range(8):
                ix=np.flatnonzero(bands==i);take.extend(ix[np.argsort(-arr[ix])[:3]])
            ii=np.unique(take);out.append((k,v[ii],p[ii],g[ii]))
        return out


@measured('full_true_support_pose_and_registration_J')
def model(blocks,q,cols):
    def residual(x):return np.concatenate([registered_rows(v,p,x,k,g) for k,v,p,g in blocks])
    h=residual(q);step=3e-5;columns=[]
    for j in cols:
        v=np.zeros_like(q);v[j]=step;pieces=[]
        for k,x,p,g in blocks:
            start=EDGE+(3*len(HARMONICS) if k.startswith('lower') else 0)
            low=k.startswith('lower')
            shoulder=START+15*int(low)
            face=FOLD+2*int(low)
            active=(k=='tube' and j<START) or (k in ('upper','lower') and
                (start<=j<start+3*len(HARMONICS) or shoulder<=j<shoulder+15 or face<=j<face+2))
            # A complete cap pose is rigid, while the corresponding rim deformation changes its Gram.
            if active:
                pieces.append((registered_rows(x,p,q+v,k,g)-registered_rows(x,p,q-v,k,g))/(2*step))
            else:pieces.append(np.zeros((len(x),2,2)))
        columns.append(np.concatenate(pieces))
    J=np.stack(columns,axis=-1)
    direction=np.cos(.31+np.arange(len(cols)));direction/=np.linalg.norm(direction)
    a=J@direction;line=np.zeros_like(q);line[cols]=direction
    tests=[]
    for eps in (1.e-4,5.e-5):
        fd=(residual(q+eps*line)-residual(q-eps*line))/(2*eps)
        tests.append(float(np.max(abs(fd-a))/max(1.,np.max(abs(a)))))
    eig,U=np.linalg.eigh(h)
    spec=np.einsum('nav,nabk,nbv->nvk',U,J,U)
    z=pack(h-np.eye(2));j=pack(J)
    wt=np.sqrt(.13+np.max(abs(eig-1),axis=1)**3)
    return (wt[:,None,None]*j).reshape(-1,len(cols)),(wt[:,None]*z).ravel(),spec,eig-1,tests


def admissible(q):
    if not np.all(np.isfinite(q)) or not(-.32<=q[0]<=.25 and 0<=q[1]<=1):return False
    from math import comb
    # |B_i|<=1 and |B'_i|<=8/L for the nonnegative radial partition.
    rad=sum(abs(x)*8/L for x in q[SLICES[2]])
    ang=sum(abs(x)*k for x,(_,k,_) in zip(q[SLICES[3]],ROWS,strict=True))
    return bool(rad<.97 and ang<.97)


@measured('actual_both_rims_two_hard_ports_and_radius_paths')
def ports(q):
    p=np.arange(96)*2*np.pi/96;s=np.linspace(0,L,81)
    ss,pp=np.meshgrid(s,p,indexing='ij');x=spatial_jets(ss.ravel(),pp.ravel(),q,'tube')[:,0].reshape(81,96,3)
    # Polyline lengths are diagnostics, without certified upper/lower path quadrature.
    physical=np.linalg.norm(np.diff(x,axis=0),axis=-1).sum(axis=0)
    dist=np.linalg.norm(x[0,:,None]-x[-1,None,:],axis=-1)
    return dict(min_raw_polygonal_lane=float(physical.min()),max_raw_polygonal_lane=float(physical.max()),
        maximum_distance_to_other_sampled_rim=float(max(np.max(dist.min(axis=1)),np.max(dist.min(axis=0)))),
        lower_pose=q[POSE:EDGE],maximum_rim_coefficient=float(np.max(abs(q[EDGE:START]))),shoulder_max=float(np.max(abs(q[START:FOLD]))),
        face_angles=q[FOLD:])


def cloud(q,n=43):
    angle=2*np.pi*np.arange(n)/n
    data=[]
    for k,stops in (('tube',np.unique(np.r_[np.linspace(0,L,53),.1+4.65*DELTA,.1+4.65*(1-DELTA)])),
                    ('upper',np.linspace(0,1,21)[1:]),('lower',np.linspace(0,1,24)[1:]),
                    ('upper-flat',np.linspace(1.13,1.16,5)[1:-1]),
                    ('lower-flat',np.linspace(0,.32,13)[1:-1])):
        v,p=np.meshgrid(stops,angle,indexing='ij');data.append(spatial_jets(v.ravel(),p.ravel(),q,k))
    y=np.concatenate(data);V=y[:,1:3];N0=np.cross(V[:,0],V[:,1])
    area=np.linalg.norm(N0,axis=1)
    if not np.all(area>0) or not np.all(np.isfinite(y)):raise ArithmeticError('physical chart singular')
    nm=N0/area[:,None];h=V@V.swapaxes(1,2);wh=np.linalg.inv(np.linalg.cholesky(h))
    ii=np.einsum('ni,nji->nj',nm,y[:,[3,4,4,5]]).reshape(-1,2,2)
    curve=float(np.max(abs(np.linalg.eigvalsh(wh@ii@wh.swapaxes(1,2)))))
    # The lower polar center has a regular Cartesian tangent plane and is on the tiny unfolded patch.
    origin=spatial_jets(np.zeros(2),np.array([0.,np.pi/2]),q,'lower-flat')
    n0=np.cross(origin[0,1],origin[1,1]);n0/=np.linalg.norm(n0)
    X=np.vstack((y[:,0],origin[0,0]));normal=np.vstack((nm,n0))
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
    cap,cn=upper_static(labels[:,0],labels[:,1]);return X,normal,cap,cn,curve


@measured('all_sampled_sweeps_actual_curvature_both_ordered_balls_grip_and_displacement')
def geometry(q):
    X,nm,cap,cn,curve=cloud(q);loc=np.vstack((X,cap))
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
        if abs(b-np.pi)<1.e-8:pi=loc
    e=np.array([12.,0.,-5.])/13;held=float(max(np.vstack((X,cap))@e)-max(pi@e))
    passed=bool(np.all(np.isfinite([D,curve,held,*rows])) and tau*max(curve,.82)<1
        and max(rows)<=3e-8 and held>.3*D and 2.26>=.2*D)
    physical=q.copy();physical[SLICES[2]]=0;physical[SLICES[3]]=0
    seed=not np.any(physical)
    return dict(sampled_D=D,actual_sampled_tau=tau,curvature_ratio=curve*tau,
        positive_ordered_ball_defects=rows,support_gap=held,fixed_grip=2.26,
        passed_sampled=passed,continuous_seed_geometry=seed,continuous_metric=False)


def improves(rows,old):
    return (all(np.all(np.isfinite([z['eta'],z['rms']])) and z['eta']<=y['eta']+5e-7
                for z,y in zip(rows,old,strict=True)) and merit(rows)<merit(old)-1e-8)


def merit(rows):return max(r['eta'] for r in rows)+.16*np.mean([r['rms'] for r in rows])


@measured('equal_meridian_registration_and_fixed_material_entry_check')
def seed_diagnostics():
    s,p=np.meshgrid(np.linspace(0,L,43),np.arange(59)*2*np.pi/59,indexing='ij')
    s=s.flatten();p=p.flatten();z=np.zeros(COUNT)
    sig,*_=seed_clock(number(s),number(p),0.,0.);theta=angle_data(sig,0.,0.)[0]
    m=density(s);d=m*a_sin(theta,p)
    H=spatial_jets(s,p,z,'tube')[:,1:3];H=H@H.swapaxes(1,2)
    expected=np.stack((m*m,-d,-d,A*A+a_sin(theta,p)**2),axis=1).reshape(-1,2,2)
    err=float(np.max(abs(H-expected)))
    if not np.isfinite(err) or err>2.e-10:raise ArithmeticError('S-bend full Gram identity')
    return dict(true_material_length=total_length(),actual_quadrature_gram_error=err,observed_sites=len(s),
                initial_achieved_radial_entry=True,complete_three_entries_match=False)


def a_sin(theta,p):return A*theta*np.sin(p)


def main(out):
    out.mkdir(parents=True,exist_ok=True);q=np.zeros(COUNT)
    st=dict(material=MATERIAL,spatial_family=FAMILY,accepted=[],rounds=[],complete=False,
            continuum_metric_verified=False,closed_exact_solution=False)
    def save():
        st['costs']=SCIENCE;st['exclusive_scientific_ns']=sum(x['exclusive_ns'] for x in SCIENCE.values())
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n')
        tmp.replace(out/'summary.json');np.savez_compressed(out/'actual-r940b-sbend-world-and-registration.npz',q=q,material=MATERIAL)
    try:
        grids=[Rule(n,m,o) for n,m,o in ((21,32,.28),(27,48,.15),(32,73,.56))]
        def read(q):
            a=[g.read(q) for g in grids];return [x[0] for x in a],[x[1] for x in a]
        st['initial_clock_identity']=seed_diagnostics()
        before,H=read(q);st.update(initial=before,initial_geometry=geometry(q),initial_ports=ports(q));save()
        physical=np.r_[np.arange(SLICES[1].stop),np.arange(POSE,COUNT)]
        chart=np.arange(SLICES[2].start,SLICES[3].stop)
        for kind,cols in (('free-spatial',physical),('registration',chart),('joint',np.arange(COUNT)),
                          ('free-spatial',physical),('joint',np.arange(COUNT))):
            blocks=[]
            for gr,hh in zip(grids,H,strict=True):blocks.extend(gr.subset(np.max(abs(np.linalg.eigvalsh(hh)-1),axis=1)))
            J,z,ev,d,tests=model(blocks,q,cols)
            row=dict(kind=kind,columns=cols,signed_direction_errors=tests,trials=[]);st['rounds'].append(row)
            if not np.all(np.isfinite(tests)) or max(tests)>3e-4:row['reject']='signed derivative';save();break
            JJ,g,w,spec=system([J],[z]);row['full_singular_spectrum']=spec
            offers=[('ridge-0.05',propose(JJ,g,w,.05)),('ridge-0.25',propose(JJ,g,w,.25))]
            scales=np.maximum(.015,np.max(abs(ev.reshape(-1,len(cols))),axis=0))
            a=ev.reshape(-1,len(cols))/scales;b=d.ravel()
            lp=linprog(np.r_[np.zeros(len(cols)),1.],A_ub=np.c_[np.vstack((a,-a)),-np.ones(2*len(a))],
                b_ub=np.r_[-b,b],bounds=[(-.3,.3)]*len(cols)+[(0,None)],method='highs')
            if lp.success:offers.insert(0,('two-sided-spectrum',lp.x[:-1]/scales))
            if kind=='free-spatial':
                for sign in (-1,1):
                    pose=np.zeros(COUNT);pose[POSE+2]=.7*sign;pose[POSE]=-.23*sign
                    offers.append(('independent-blind-cap-translation-'+str(sign),pose[cols]))
            candidates=[]
            for name,step in offers:
                v=np.zeros(COUNT);v[cols]=step
                if not np.all(np.isfinite(v)):continue
                v[1]=max(v[1],-q[1])
                limits=np.full(COUNT,.90);limits[:2]=(.18,.55);limits[POSE:POSE+3]=1.2;limits[POSE+3:EDGE]=.28;limits[START:FOLD]=.35;limits[FOLD:]=.07
                v/=max(1.,np.max(abs(v)/limits))
                for scale in (1.,.5,.25,.125,.0625,.03125,.015625):
                    cand=q+scale*v
                    if not admissible(cand) or np.max(abs(cand[FOLD:]))>.35:continue
                    work=grids[0].read(cand)[0];rec=dict(name=name,scale=scale,work=work)
                    row['trials'].append(rec)
                    if not improves([work],before[:1]):continue
                    full,hs=read(cand);rec['three']=full
                    if improves(full,before):
                        candidates.append((merit(full),name,scale,cand,full,hs));break
            for _,name,scale,cand,full,hs in sorted(candidates,key=lambda it:it[0]):
                try:
                    geo=geometry(cand)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    row.setdefault('actual_candidate_geometry',[]).append(dict(rejected=str(exc)))
                    continue
                row.setdefault('actual_candidate_geometry',[]).append(geo)
                if not geo['passed_sampled']:continue
                moved=bool(np.any(cand[physical]!=q[physical]));mapped=bool(np.any(cand[chart]!=q[chart]))
                q,before,H=cand,full,hs
                st['accepted'].append(dict(kind=kind,name=name,scale=scale,spatial=moved,registration=mapped,
                    three=full,geometry=geo,ports=ports(q)));save();break
            save()
        st.update(complete=True,final=before,final_geometry=geometry(q),final_ports=ports(q))
    except Exception as exc:
        st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save()
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),initial=st.get('initial'),final=st.get('final'),
            actual_accepts=[(r['kind'],r['spatial'],r['registration'],r['name'],r['scale']) for r in st['accepted']],
            geometry=st.get('final_geometry'),ports=st.get('final_ports'),
            signed_checks=[r['signed_direction_errors'] for r in st['rounds']],
            continuum_metric_verified=False,exclusive_scientific_ns=st['exclusive_scientific_ns']),
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('out',type=Path);main(parser.parse_args().out)
