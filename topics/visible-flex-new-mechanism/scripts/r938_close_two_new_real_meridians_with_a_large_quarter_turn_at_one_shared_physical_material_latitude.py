"""Close two actual positive-turn meridians with a large visible mark at the same physical pole distance."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
import r938_integrate_positive_turning_angle_densities_into_two_real_closed_polar_meridians_and_one_shared_radius as mer


def archive(path,**arrays):
    np.savez_compressed(path,**arrays)
    with path.open('rb') as stream:
        return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(stream,'sha256').hexdigest())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4])
    before=time.perf_counter_ns();doc=dict(attempts=[],worlds=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-before
        p=out/'next.json';p.write_text(json.dumps(mer.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def log(key,value):print('REGISTERED_LARGE_MARK',key,json.dumps(mer.plain(value),allow_nan=False),flush=True)
    def source(key):
        record=cfg['input_objects'][key];p=tmp/record['name']
        with p.open('rb') as f:
            assert p.stat().st_size==record['bytes'] and hashlib.file_digest(f,'sha256').hexdigest()==record['sha256']
        with np.load(p,allow_pickle=False) as f:return {k:f[k].copy() for k in f.files}
    raw=source('root');orig=source('shoulder');edge=source('disk')
    x=orig['six_at_labels'][::3,0,::17].reshape(-1,3)
    W=orig['six_at_labels'][::3,:,::17]
    ns=np.cross(W[:,2],W[:,1]);ns/=np.linalg.norm(ns,axis=-1,keepdims=True)
    hard=(np.vstack((x,edge['six_physical_jets'][0,-1])),np.vstack((ns.reshape(-1,3),edge['physical_normal'][-1])))
    H0=float(raw['H']);ports=raw['positions'];angles=raw['theta'];ell=raw['ell']
    defs=dict(H=H0,D=np.column_stack((ports[:,0],H0-ports[:,1])),angles=angles,ell=ell,Pj=raw['Pj'],vj=raw['vj'])
    opt=cfg['operator'];br=np.unique(np.r_[np.linspace(0,1,opt['break_count']),.012,.025,.055,.945,.975,.988])
    shape=mer.Integrals(br,angles)
    work=mer.Physical(shape,defs,hard,opt,np.linspace(0.,1.,opt['axis_grid']))
    # The physical shoulder has already paid the endpoint data. Its maximum
    # curvature implies this separate necessary upper bound on the design r.
    work.bounds[1]=(max(work.bounds[1][0],max(ell)),work.bounds[1][1])
    if work.bounds[1][0]>=work.bounds[1][1]:raise ValueError('Empty admissible inverse-radius interval')
    act=np.array(opt['heading_labels']);m=len(act);npos=shape.n;dd=work.dim
    X,N=work.maps(act,22)
    lengths=[]
    for i in range(2):
        a=np.zeros((m,dd+1));a[:,-1]=(1+work.delta)*angles[i]*mer.psi(act)
        a[:,2+i*npos:2+(i+1)*npos]=shape.mass(act);lengths.append(a)
    A=np.array(work.A);b=np.array(work.b);E=np.array(work.E);d=np.array(work.d)
    # Density is nonnegative everywhere. The cap on adjacent control changes
    # controls interpolation and makes extremely concentrated straight holds optional.
    extra=[]
    for i in range(2):
        for j in range(npos-1):
            a=np.zeros(dd);a[2+i*npos+j]=1.;a[2+i*npos+j+1]=-1.;extra.extend((a,-a))
    A=np.vstack((A,extra));b=np.r_[b,np.full(len(extra),opt['adjacent_difference_bound'])]
    # The freely varying pole-height interval in world units.
    for sg,h in [(-1,opt['height_window'][0]),(1,opt['height_window'][1])]:
        a=np.zeros(dd);a[0]=sg;a[1]=-sg*h;A=np.vstack((A,a));b=np.r_[b,0.]
    best=[];directions=np.asarray(opt['support_angles'])*np.pi/180
    for i,ai in enumerate(act):
        group=[]
        for j,aj in enumerate(act):
            x0,x1=X[0][i],X[1][j];dr=x0[0]-x1[1];dz=x0[2]-x1[2]
            same=lengths[0][i]-lengths[1][j];eq=np.vstack((E,same[:-1]));tar=np.r_[d,-same[-1]]
            for ang in directions:
                obj=dr*np.cos(ang)+dz*np.sin(ang)
                sol=linprog(-obj[:-1],A_ub=A,b_ub=b,A_eq=eq,b_eq=tar,bounds=work.bounds,method='highs')
                if not sol.success:
                    group.append([int(j),float(ang),None]);continue
                score=obj@np.r_[sol.x,1.];group.append([int(j),float(ang),float(score)])
                # Keep different true material sites/orientations, including
                # the best computed example if the sufficient mark floor fails.
                best.append((float(score),i,j,float(ang),obj.copy(),eq,tar,sol.x.copy()))
        doc['attempts'].append(group);save()
    if not best:
        doc['status']='no feasible member with those physical endpoint, radius and height bounds';save()
        log('result',dict(status=doc['status'],total=sum(map(len,doc['attempts']))));return
    best.sort(key=lambda v:-v[0]);picked=[];seen=set()
    for record in best:
        score,i,j,ang,obj,eq,tar,y=record
        if not picked or (score>=opt['minimum_retained_support'] and (i,j) not in seen and len(picked)<opt['retained']):
            picked.append(record);seen.add((i,j))
    doc['sampled_support']=dict(maximum=best[0][0],feasible=len(best),total=sum(map(len,doc['attempts'])),
        support_above_three=sum(b[0]>3 for b in best),distinct_mark_stations=len(seen),new_height_world=opt['height_window'])
    save();log('support',doc['sampled_support'])
    for index,(score,i,j,ang,obj,eq,tar,proposal) in enumerate(picked):
        # Restore a smooth member within the actual mark room.
        floor=min(score-1e-7,max(3.002,score-opt['allow_mark_loss']))
        cost=np.zeros(dd);cost[-1]=1.;AA=np.vstack((A,-obj[:-1]));bb=np.r_[b,obj[-1]-floor]
        smooth=linprog(cost,A_ub=AA,b_ub=bb,A_eq=eq,b_eq=tar,bounds=work.bounds,method='highs')
        y=smooth.x if smooth.success else proposal
        rho=lengths[0][i]@np.r_[y,1.]/y[1]
        xstar=(lengths[0][i]@np.r_[y,1.])/((1+work.delta)*angles[0]+shape.mass(1.)@y[2:2+npos])
        grid=np.unique(np.r_[0.,.00013,(np.arange(opt['clock_tests'])+.51)/opt['clock_tests'],xstar,.99991,1.])
        initial=work.sample(y,grid,24)
        mu,clock=work.clock(initial,grid)
        rec=dict(index=index,heading_labels=[act[i],act[j]],physical_mark_rho=rho,fraction=xstar,
                 optimized_direction=ang,support_allowance=floor,clock=clock,held=[])
        df=dict(parameters=y,axes=initial['coeff'],breaks=br,delta=work.delta,theta=angles,positions=ports,
                Pj=work.P,vj=work.v,ell=ell,H=initial['H'],r=initial['r'],R=initial['R'],mark=xstar)
        if mu is not None:df.update(mu_knots=mu[0],mu=mu[1])
        rec['definition']=archive(out/f'new-closed-real-mirror-mark-{index}.npz',**df)
        doc['worlds'].append(rec);save()
        for level,(n,shift,order) in enumerate(opt['held']):
            xx=np.unique(np.r_[0.,.00011,(np.arange(n)+shift)/n,xstar,.99991,1.])
            rep,F=work.read(y,xx,order,mu,hard)
            jj=np.argmin(abs(xx-xstar));diff=F['pos'][:,0]-F['pos'][:,1]
            fit=np.linalg.norm(diff,axis=1)
            mark=float(fit[jj]);mx=rep['largest_origin_radius']
            # For an embedded D2 upper disk and its horizontal reflection, the
            # eight material marks have this exact quarter-turn lower bound.
            rep.update(mark_norm=mark,measured_mark_per_design_r=mark/initial['r'],
                       mark_minus_three_r=mark-3*initial['r'],mark_minus_three_tenths_sampled_diameter=mark-.6*mx,
                       maximum_quarter_mark=float(fit.max()),at_rho=float(F['rho'][fit.argmax()]),
                       mark_difference_horizontal_vertical=diff[jj]*np.array([1.,-1.]))
            rep['object']=archive(out/f'new-closed-real-mirror-mark-{index}-grid-{level}.npz',**F)
            rec['held'].append(rep);save()
        log('actual',rec)
    doc['status']='complete';save()


if __name__=='__main__':main()
