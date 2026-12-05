"""Certify the initial full-width rectangle enclosure and refine every physical focal witness without refitting a mirror already stored."""
import argparse
import base64
import hashlib
import io
import json
import time
from fractions import Fraction as Q
from math import comb, isqrt
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
import r939_recover_the_stored_moving_center_surfaces_change_their_noncollinear_cross_sections_and_register_every_positive_outer_orbit_without_a_height_order_assumption as old
import r939_recover_the_three_saved_physical_center_fits_and_exchange_their_actual_off_grid_focal_witnesses_for_a_positive_world_height_clock as fresh
import r939_close_the_whole_widening_polar_receiver_by_a_constant_meridian_radius_and_use_its_real_parallel_in_every_mirror_normalized_section as receiver
op=old.op

def sq(x):
    n=len(x)-1
    return [sum(Q(comb(n,i)*comb(n,k-i),comb(2*n,k))*x[i]*x[k-i]
            for i in range(max(0,k-n),min(n,k)+1)) for k in range(2*n+1)]
def upper(q,n=10**12):
    return (q.numerator*n+q.denominator-1)//q.denominator/n
def width_bound(curve,r):
    m=Q(0);xmax=Q(0);ymax=Q(0);idx=None
    for i in range(curve.c.shape[1]):
        x=list(map(Q,map(float,curve.c[:,i,0])));y=list(map(Q,map(float,curve.c[:,i,1])))
        z0=Q(float(curve.x[i]));z1=Q(float(curve.x[i+1]))
        n=len(x)-1;z=[z0+(z1-z0)*Q(j,n) for j in range(n+1)]
        v=max(a+b+c for a,b,c in zip(sq(x),sq(y),sq(z)))
        if v>m:m=v;idx=i
        xmax=max(xmax,max(x));ymax=max(ymax,max(y))
    n=10**12;top=isqrt(m.numerator*n*n//m.denominator)+1
    return dict(center_rectangle_squared=str(m),largest_cell=idx,
                free_outer_origin_radius_upper=upper(Q(top,n)+Q(float(r))),
                free_outer_weak_halfwidth_upper=upper(ymax+Q(float(r))),
                center_maximum_widths=[upper(xmax),upper(ymax)])
class Inspect:
    def __init__(self,S):
        self.S=S;self.zl=S.zl;self.zr=S.zr;self.L=S.zr-S.zl;self.r=S.r
    def table(self,z,u,H=None):
        if H is None:H=np.concatenate([self.S.center(z[j:j+900],u[j:j+900]) for j in range(0,len(z),900)],axis=1)
        return z,u,H
    def evaluate(self,table):
        z,u,H=table
        p,k,b,rho=H[[1,2,4,5]];a=np.hypot(1.,p);g=1/(a*rho);m=b/a;q=k/a**3
        return H,z,.5*(g+g*m*m-q-np.hypot(g-g*m*m+q,2*g*m))
    def stats(self,tab):
        z,u,H=tab;e=self.evaluate(tab)[2];i=int(e.argmin());k=float(e[i]);r=self.r
        return dict(minimum_center_curvature=k,site=[float(z[i]),float(u[i])],support=H[:,i].tolist(),
                factor=1+r*k,critical_outer_radius=(-1/k-r) if k<0 else None,
                outer_curvature=k/(1+r*k) if 1+r*k!=0 else None,
                minimum_section_radius=float(H[5].min()),minimum_height_guard=float((1-r*H[2]/(1+H[1]**2)**1.5).min()))
def main():
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    a=cli.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True)
    archive=old.Archive(a.input/'enlarged_return');fam=archive.summary['families'][2];par=fam['parameters'];r=par['r']
    doc=dict(status='begin',frames=[]);start=time.perf_counter_ns()
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**kw):
        f=out/name;np.savez_compressed(f,**kw);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    def read(key,k):return op.prior.before.read(a.input/key,cfg[key][k])
    try:
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
        wide=F.wide;u=np.arange(2048)*2*np.pi/2048;P=wide.raw(np.full_like(u,wide.ta),u)
        N=np.cross(P[2],P[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        lo=float(np.max(P[0,:,2]-r*N[:,2])+.0045);left=old.old.ports.Donor(wide,False,r)
        weights=np.stack([archive.member(v['file'])['weights'] for v in fam['anchors']])
        curves={float(v['time']):archive.member(v['mirror_curve']) for v in fam['frames']}
        cache=dict(weights=weights,times=np.array(list(curves)))
        for i,arr in enumerate(curves.values()):
            cache['c'+str(i)]=arr['c'];cache['z'+str(i)]=arr['z']
        raw=io.BytesIO();np.savez_compressed(raw,**cache);data=raw.getvalue()
        doc['archived_parent_coefficients']=dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),base64=base64.b64encode(data).decode())
        saved={v['time']:v for v in fam['frames']}
        for it,tau in enumerate(sorted(set(np.arange(25)/24.)|set(curves))):
            v=dict(t=float(tau),paid=tau in curves);doc['frames'].append(v);write()
            try:
                raw,_,_=F.field(tau)
                cached=(curves[tau],saved[tau]['mirror_displacements']) if tau in curves else None
                S=receiver.Body(raw.body,cfg['round_centers'],tau,par,left,lo,r,cached=cached)
                S.weights=np.einsum('i,ijk->jk',old.paid.audit.weights(tau),weights)
                if tau==0.:v['initial_rectangle']=width_bound(S.curve,r)
                z=S.curve.x;d=np.diff(z)
                pts=np.unique(np.r_[z,np.ravel(z[:-1,None]+d[:,None]*[.017,.193,.47,.717,.956]),
                    S.zl+(S.zr-S.zl)*np.r_[.0001,.0003,.0006,.0012,.0025,.996,.999,.9997]])
                # The three normalized profiles and both true donors have both vertical reflection symmetries.
                ang=np.unique(np.r_[[0.,np.pi/2],np.pi/2*(np.arange(72)+.446)/72])
                zz,uu=np.meshgrid(pts,ang,indexing='ij');law=Inspect(S);table=law.table(zz.ravel(),uu.ravel())
                v['grid']=law.stats(table);ex=fresh.local_search(law,table,23,7);v['local']=law.stats(ex)
                def fn(y):
                    zz=np.array([law.zl+law.L*y[0]]);tt=np.array([np.pi*y[1]/2])
                    return float(law.evaluate(law.table(zz,tt))[2][0])
                best=v['local'];seeds=list(np.argsort(law.evaluate(ex)[2])[:3])
                for j in seeds:
                    ux=np.arccos(abs(np.cos(ex[1][j])))/(np.pi/2)
                    fit=minimize(fn,[(ex[0][j]-law.zl)/law.L,ux],bounds=[(0.,1.),(0.,1.)],method='L-BFGS-B',
                        options={'ftol':3e-13,'gtol':1e-8,'maxiter':35,'maxls':12})
                    if fit.fun<best['minimum_center_curvature']:
                        best=law.stats(law.table(np.array([law.zl+law.L*fit.x[0]]),np.array([np.pi*fit.x[1]/2])))
                v['site']=best;v['witness']=save(f'new-focal-witnesses-{it}.npz',z=ex[0],phi=ex[1],H=ex[2],k=law.evaluate(ex)[2],
                    c=S.curve.c,knots=S.curve.x,weights=S.weights);write()
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as error:v['issue']=repr(error);write()
        doc['status']='complete';write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise
if __name__=='__main__':main()
