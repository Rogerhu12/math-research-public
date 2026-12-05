"""Exact Bernstein focal certificates and directed arc lengths on the two physical mirrors at all 26 states."""
import argparse
import hashlib
import io
import json
import time
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r939_recover_the_stored_moving_center_surfaces_change_their_noncollinear_cross_sections_and_register_every_positive_outer_orbit_without_a_height_order_assumption as previous
import r939_close_the_whole_widening_polar_receiver_by_a_constant_meridian_radius_and_use_its_real_parallel_in_every_mirror_normalized_section as receiver
op=previous.op
def A(q):
    return arb(q.numerator)/q.denominator if isinstance(q,Q) else arb(q)
def split(row):
    lo,hi=[],[]
    while row:
        lo.append(row[0]);hi.append(row[-1]);row=[(v+w)/2 for v,w in zip(row,row[1:])]
    return lo,hi[::-1]
def limits(v):
    lo,hi=min(v),max(v)
    return (Q(0) if lo<=0<=hi else min(abs(lo),abs(hi))),max(abs(lo),abs(hi))
def arc_and_shape(curve,z,j,B,refine):
    low=A(0);high=A(0);count=0;depth=0;bad=0;qmax=0.
    ep=[]
    for i in range(len(z)-1):
        d=Q(float(z[i+1]))-Q(float(z[i]));h=[Q(float(x)) for x in curve[:,i,j]]
        v=[5*(b-a)/d for a,b in zip(h,h[1:])];k=[4*(b-a)/d for a,b in zip(v,v[1:])]
        if i==0:ep.append(v[0])
        if i==len(z)-2:ep.append(v[-1])
        def visit(p,k,width,level):
            nonlocal low,high,count,depth,bad,qmax
            pm,px=limits(p);km=max(Q(0),max(k))
            ok=km**2<=B**2*(1+pm**2)**3
            if level<refine or (not ok and level<15):
                p0,p1=split(p);k0,k1=split(k);visit(p0,k0,width/2,level+1);visit(p1,k1,width/2,level+1);return
            count+=1;depth=max(depth,level)
            if not ok:bad+=1
            qmax=max(qmax,float((A(km)/(1+A(pm)**2)**1.5).upper()))
            low+=A(width)*(1+A(pm)**2).sqrt();high+=A(width)*(1+A(px)**2).sqrt()
        visit(v,k,d,0)
    charge=A(Q(3,10))*(A(ep[1]).atan()-A(ep[0]).atan())
    return dict(interval=[float((low-charge).lower()),float((high-charge).upper())],
                leaf_count=count,depth=depth,failed_subcells=bad,certified_shape=bad==0,max_qz_upper=qmax)
def main():
    c=argparse.ArgumentParser()
    for k in ('config','input','out'):c.add_argument('--'+k,type=Path,required=True)
    a=c.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True)
    ctx.prec=128;start=time.perf_counter_ns();ar=previous.Archive(a.input/'deep_return')
    doc=dict(status='begin',frames=[]);B=Q(1,1)/(Q(3,10)+Q(299,1000))
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(k,p):return op.prior.before.read(a.input/k,cfg[k][p])
    n=read('native','samples');ns=[read('joint_return','net'+str(i)) for i in range(5)];amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
    F=op.physical.transport.Family(n,cfg['shifted']['ring'],ns,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
    F.schedule=dict(cfg['outer_transport'],initial_H=1.44,terminal_H=1.38)
    for j,fr in enumerate(ar.summary['frames']):
        g=ar.member(fr['witness']);z=g['knots'];co=g['c'];tau=fr['t'];src,_,_=F.field(tau);body=src.body
        rows=[arc_and_shape(co,z,i,B,4) for i in range(2)]
        # Numeric native collar roots on the actual original registered vertical mirrors.
        u=np.array([0.,np.pi/2]);lo=np.full(2,F.wide.ta);hi=lo+.080
        def height(t):
            W=F.wide.raw(t,u)
            N=np.cross(W[2],W[1]);N/=np.linalg.norm(N,axis=1)[:,None]
            return W[0,:,2]-.3*N[:,2]
        if np.any(height(lo)>z[0]) or np.any(height(hi)<z[0]):raise ValueError('Missing genuine native-coordinate bracket')
        for _ in range(43):
            m=(lo+hi)/2;v=height(m)<z[0];lo=np.where(v,m,lo);hi=np.where(v,hi,m)
        native=(lo+hi)/2-F.wide.ta
        h=body.h;H=body.H;S=body.S;cut=body.q;cap=receiver.Uniform(S,h,H,cut)
        O=H-S*h;d=z[-1]-O
        weak=S*h*(np.arccos(d/(S*h-.3))-cut/h)
        cg=cap.c;end=d/(cap.b-.3)
        if end>=cg:raise ValueError('The center cut did not enter the completed meridian')
        u0=np.arccos(cg);u1=np.arccos(end)
        # The donor is in its constant-radius sector or its adjacent explicitly polynomial collar.
        nodes,wt=np.polynomial.legendre.leggauss(48)
        angles=np.unique(np.clip([u0,np.arccos(cg-cap.width),u1],u0,u1))
        strong=S*(.836-cut)
        for a0,b0 in zip(angles,angles[1:]):
            theta=(a0+b0)/2+(b0-a0)*nodes/2
            strong+=(b0-a0)/2*(wt@cap.profile(np.cos(theta),position=False)[2])
        donor=np.asarray([strong,weak])+native
        complete=np.array([r['interval'] for r in rows])+donor[:,None]
        doc['frames'].append(dict(t=tau,certified_free=rows,measured_native=native.tolist(),
            measured_cap=[strong,weak],complete_with_measured_donors=complete.tolist(),
            difference=[float(complete[0,0]-complete[1,1]),float(complete[0,1]-complete[1,0])]))
        write()
    doc['status']='complete';write()
if __name__=='__main__':main()
