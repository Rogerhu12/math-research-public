"""Verify an all-continuum reach lower bound by a directed three-dimensional power cover."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import subprocess
import time
import numpy as np


def lower(x):return x.numerator//x.denominator
def upper(x):return -lower(-x)
def digest(path):return sha256(Path(path).read_bytes()).hexdigest()
def number(x):return Q.from_float(float(x))
def point_box(row,den,err,scale):
    return ([lower((Q(int(x),den)-err)*scale) for x in row],
            [upper((Q(int(x),den)+err)*scale) for x in row])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cloud',required=True);ap.add_argument('--support-return',required=True)
    ap.add_argument('--power-helper',required=True);ap.add_argument('--return-file',required=True)
    ap.add_argument('--frontier',required=True);ap.add_argument('--prior-return');ap.add_argument('--prior-frontier')
    ap.add_argument('--site-file',required=True);ap.add_argument('--s-stride',type=int,default=4)
    ap.add_argument('--u-stride',type=int,default=5);ap.add_argument('--bits',type=int,default=22)
    ap.add_argument('--budget',type=int,default=1000000);ap.add_argument('--depth',type=int,default=39)
    ap.add_argument('--coalesce-depth',type=int,default=-1,help='On resume only, replace each frontier box by its containing aligned ancestor at this depth and deduplicate')
    ap.add_argument('--fit-rounds',type=int,default=13);ap.add_argument('--rho',help='Optional exact positive rational target')
    o=ap.parse_args();start=time.perf_counter_ns()
    try:
        for name in (o.return_file,o.frontier,o.site_file):Path(name).parent.mkdir(parents=True,exist_ok=True)
        if bool(o.prior_return)!=bool(o.prior_frontier):raise ValueError('Resume requires both returned metadata and its frontier')
        if (o.prior_frontier and Path(o.prior_frontier).resolve()==Path(o.frontier).resolve()):
            raise ValueError('Use a new output path for the child frontier')
        z=json.loads(Path(o.support_return).read_text());old=None
        if o.prior_return:old=json.loads(Path(o.prior_return).read_text())
        with np.load(o.cloud,allow_pickle=False) as d:
            grid=d['centers_grid'];S=int(d['grid_denominator']);E=int(d['error_denominator'])
            ec=Q(int(d['center_node_error_numerator']),E)
            Css=Q(int(d['center_ss_numerator']),E);Cuu=Q(int(d['center_uu_numerator']),E)
            h=number(d['quarter_length']);w=Q(*map(int,d['halfwidth_fraction']))
            ns,nu=int(d['ns']),int(d['nu']);r=number(d['support_radius'])
            extra=d['auxiliary_centers'];qold=[number(v) for v in d['auxiliary_q2']]
            addr={str(d[k]) for k in ('core_spec_sha256','core_summary_sha256','finite_input_sha256')}
        cloudhash=digest(o.cloud);supporthash=digest(o.support_return)
        if addr!=set(z['source_sha256'].values()) or (ns,nu)!=(z['ns'],z['nu']):
            raise ArithmeticError('The generator cloud and directed support return have different addresses')
        if grid.shape!=(ns*nu,3) or len(extra)!=12 or len(qold)!=12:raise ArithmeticError('Incomplete addressed cloud')
        if min(o.s_stride,o.u_stride)<1 or ns%o.s_stride or (nu-1)%o.u_stride:
            raise ValueError('Strides must evenly partition the closed angular and full transverse domains')
        if not 14<=o.bits<=25:raise ValueError('Unsupported integer coordinate scale')
        K=1<<o.bits;grid=grid.reshape(ns,nu,3)
        D=Q(z['exact_D_upper']);rho=Q(o.rho) if o.rho else D/10
        if rho<=0:raise ValueError('Positive reach target required')
        T=upper(2*rho*rho*K*K)
        caps=sorted(z['auxiliary_caps'],key=lambda a:a['site'])
        if len(caps)!=12 or [v['site'] for v in caps]!=list(range(840,852)):
            raise ArithmeticError('Expected exactly the addressed twelve auxiliary radii')
        # Take the largest common guaranteed weight within each original D2 orbit.
        qnew=[]
        for i in range(0,12,4):
            size=min(qold[i:i+4]+[Q(v['certified_q2_floor']) for v in caps[i:i+4]])
            if size<=0 or size>r*r:raise ArithmeticError('No positive certified auxiliary radius in this orbit')
            qnew.extend([size]*4)
        identity=dict(cloud_sha256=cloudhash,support_return_sha256=supporthash,
                      auxiliary_squared_radii=[str(q) for q in qnew],rho=str(rho),coordinate_scale=K)
        if old and (old['geometry_and_target']!=identity or old['frontier_sha256']!=digest(o.prior_frontier)):
            raise ArithmeticError('Parent frontier differs in geometry, scale, target or digest')
        if old and (old.get('chain_complete_from_full_root') is not True):
            raise ArithmeticError('The parent result is missing its complete root provenance')
        sites=[];ds=4*h*o.s_stride/ns;du=2*w*o.u_stride/(nu-1)
        panel=ec+(Css*ds*ds+Cuu*du*du)/8
        original_weight=2*r*r*K*K
        for i in range(0,ns,o.s_stride):
            k=(i+o.s_stride)%ns
            for j in range(0,nu-1,o.u_stride):
                v=j+o.u_stride;corners=grid[[i,i,k,k],[j,v,j,v]]
                blo=point_box(corners.min(axis=0),S,panel,K)[0]
                bhi=point_box(corners.max(axis=0),S,panel,K)[1]
                nlo,nhi=point_box(grid[i,j],S,ec,K)
                sites.append((blo,bhi,nlo,nhi,lower(original_weight),upper(original_weight)))
        for center,size in zip(extra,qnew):
            lo=[lower(number(x)*K) for x in center];hi=[upper(number(x)*K) for x in center]
            weight=2*size*K*K;sites.append((lo,hi,lo,hi,lower(weight),upper(weight)))
        # theta<=T implies distance to an active generator <=sqrt(T+max weight).
        radius=isqrt(T+max(p[5] for p in sites))+1
        rootlo=[min(p[0][j] for p in sites)-radius for j in range(3)]
        roothi=[max(p[1][j] for p in sites)+radius for j in range(3)]
        if old:
            # A refined panel enclosure can shrink the new outer box.  Retain
            # the preceding entire domain, including each archived frontier box.
            plo,phi=old['integer_dual_domain']
            rootlo=[min(x,y) for x,y in zip(rootlo,plo)];roothi=[max(x,y) for x,y in zip(roothi,phi)]
        with Path(o.site_file).open('w') as f:
            print(len(sites),T,file=f);print(*rootlo,*roothi,file=f)
            for lo,hi,a,b,l,u in sites:print(*lo,*hi,*a,*b,l,u,file=f)
        print('CONTINUOUS_DUAL_INPUT '+json.dumps(dict(panels=len(sites)-12,cloud=cloudhash,auxiliary_q2=identity['auxiliary_squared_radii'],
            D=str(D),rho=str(rho),coordinate_scale=K,center_panel_total_error=str(panel))),flush=True)
        run=subprocess.run([o.power_helper,o.site_file,o.prior_frontier or '-',o.frontier,str(o.budget),
                            str(o.depth),str(o.fit_rounds),str(o.coalesce_depth)],check=True,stdout=subprocess.PIPE,text=True)
        numbers=list(map(int,run.stdout.split()))
        if len(numbers)!=11:raise ArithmeticError('Incomplete integer-cover return')
        visits,left,maxcand,deepest,*bins=numbers
        with Path(o.frontier).open() as f:
            rows=sum(1 for _ in f)
        if rows!=left:raise ArithmeticError('Frontier row count differs from helper')
        if o.prior_frontier and sum(1 for _ in Path(o.prior_frontier).open())!=old['unresolved_boxes']:
            raise ArithmeticError('Prior frontier row count differs from its checkpoint')
        result=dict(geometry_and_target=identity,chain_complete_from_full_root=True,
            parent_return_sha256=digest(o.prior_return) if o.prior_return else None,parent_unresolved=old['unresolved_boxes'] if old else None,
            integer_dual_domain=[rootlo,roothi],sites_sha256=digest(o.site_file),frontier_sha256=digest(o.frontier),
            original_auxiliary_squared_radii=[str(q) for q in qold],s_stride=o.s_stride,u_stride=o.u_stride,
            represented_panels=len(sites)-12,theta_upper_integer=T,coalesce_depth=o.coalesce_depth,visited=visits,unresolved_boxes=left,max_candidates=maxcand,
            deepest=deepest,counts=dict(zip(('subdivide_or_unresolved','negative_power','above_goal_or_empty',
                 'all_active_weights_small','box_hull_separation','weighted_variance','normal_projection'),bins)),
            continuous_whole_skin_reach_at_least_rho=(left==0),at_least_one_tenth_D=(left==0 and rho>=D/10),
            certified_D_upper=str(D),source_material_diameter_compatible=bool(z['material_ratio_certified_on_any_carrier_with_this_D_bound']),
            science_ns=time.perf_counter_ns()-start,
            scope='The new continuous compact generator family with the twelve directed capped weights. A remaining dual box is inconclusive. Topology, sheet realization, relative C2 smoothing and closed material flow are independent.')
        Path(o.return_file).write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n')
        print('CONTINUOUS_POWER_RETURN '+json.dumps(result,sort_keys=True),flush=True)
    finally:
        print('CONTINUOUS_POWER_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
