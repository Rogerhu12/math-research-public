"""A single fixed-radius correction of both axes and its whole Cartesian four-quadrant extension."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.spatial import cKDTree

import r938_close_the_four_real_spindle_mirror_displacements_at_the_frozen_rational_radius as correction
import r938_lift_both_continuous_mirror_curvatures_into_one_twice_differentiable_spindle_position as physical
import r938_register_the_exact_spindle_taper_and_wide_ruled_receiver_to_the_paid_relief_shoulder as parent


def archive(path,**obj):
    np.savez_compressed(path,**obj)
    with path.open('rb') as fd:sha=hashlib.file_digest(fd,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=sha)


def receiver(z):
    tap=parent.wide.tap;c=tap.Taper.__new__(tap.Taper);c.H=float(z['height']);c.delta=float(z['delta'])
    c.cap=tap.physical.Spindle(.35,.21,.94);c.p0,c.v0=c.cap.P,c.cap.v
    c.u=z['angular_nodes'].copy();c.n=len(c.u);c.state=z['final_scaled_evolution'].copy()
    c.jets=z['scaled_position_coeffs_tau_twojets'].copy()
    c.glast=c.jets[-1,0];c.tlast=c.jets[-1,1];c.blast=tap.fourier(c.state[1])
    c.P=c.p0+c.delta*c.state[2,0];c.v=c.v0+c.delta*c.state[3,0]
    return c,parent.wide.Ruled(c)


class Complete:
    def __init__(self,field,cf,wa,c,R,donors,op,cache):
        self.f=field;self.cf=cf;self.wa=wa;self.c=c;self.R=R;self.donors=donors;self.op=op
        self.dh=field.height-c.H;self.memo=cache
    def ends(self,u):
        key=u.tobytes()
        if key not in self.memo:
            left=[];right=[]
            for j in range(0,len(u),64):
                a=u[j:j+64]
                left.append(parent.geom.AngleRead(self.wa,a,32768).all(self.cf))
                p=self.R.jet((.55-self.c.P)/self.c.v,a,arrival=True)[0]
                p[0,0,:,2]+=self.dh;right.append(p)
            self.memo[key]=[np.concatenate(v,axis=2) for v in (left,right)]
        return self.memo[key]
    def position(self,s,u):
        W=self.f.jets(s,u);src=self.ends(u);L=self.f.L
        for side,end in enumerate(src):
            d=end-self.f.rim(side,u);name=('left','right')[side]
            for j,(a,b) in enumerate(parent.orders):
                for i in range(3):
                    w=parent.geom.polar.hermite_weight(s/L,name,i,a,L,self.op['port_width']/L)
                    W[j]+=w[:,None,None]*d[i,b]
        return W
    def read(self,spec,fields=False):
        nt,nu,shf,angle_offset=spec;L=self.f.L
        # Directly visit radial knots and both sides of corner tubes in addition to shifted bulk rows.
        base=L*(np.arange(1,nt-1)+shf)/(nt-1)
        off=self.f.ratio*self.f.knot_sizes[1:-1]*.23
        s=np.unique(np.clip(np.r_[0.,L,base,self.f.knot,self.f.knot[1:-1]+off,self.f.knot[1:-1]-off],0,L))
        u=np.unique(np.r_[np.arange(4)*np.pi/2,2*np.pi*(np.arange(nu)+angle_offset)/nu])
        W=self.position(s,u);f=self.f
        pp=np.array([f.spans[min(len(f.spans)-1,np.searchsorted(f.knot,x,side='right')-1)]['p'](
            x-f.knot[min(len(f.spans)-1,np.searchsorted(f.knot,x,side='right')-1)]) for x in s])
        g=parent.geom.measures(W,.25,pp)
        if not g['regular']:return dict(regular=False,min_area=g['area_min']),dict(s=s,u=u,six=W,p=pp)
        T,U=W[1],W[2]/pp[:,None,None];D=np.stack((T,U),axis=-1)
        G=D.swapaxes(-1,-2)@D
        Gmax=np.max(abs(np.linalg.eigvalsh(G)-1),axis=-1)
        def loc(z):
            ij=np.unravel_index(z.argmax(),z.shape)
            return [float(z[ij]),float(s[ij[0]]),float(u[ij[1]])]
        def cloud(J):
            X=J[0].reshape(-1,3);n=np.cross(J[2],J[1]).reshape(-1,3);nn=np.linalg.norm(n,axis=1)
            bad=nn<1.e-12
            if np.any(bad&(np.linalg.norm(X[:,:2],axis=1)>1e-9)):raise ValueError('Nonpolar degenerate donor point')
            n=n/np.where(bad,1,nn)[:,None];n[bad]=[0,0,1]
            return X,n
        R=np.array([1.,1.,-1.]);X=[];N=[]
        for i,Z in enumerate([W,*self.donors]):
            X0,n=cloud(Z)
            if i==2:X0=X0+[0,0,self.dh]
            X.extend([X0,R*X0]);N.extend([n,R*n])
        X=np.vstack(X);N=np.vstack(N);tree=cKDTree(X);r=.25;balls=[]
        for sign in (-1,1):
            distance,j=tree.query(X+sign*r*N,k=1);i=int(distance.argmin());idx=int(j[i])
            balls.append(dict(sign=sign,margin=float(distance[i]-r),pair=[i,idx],chord=float(np.linalg.norm(X[idx]-X[i]))))
        diameter=2*self.f.height
        for i in (0,1,2):
            a=int(np.argmin(X[:,i]));b=int(np.argmax(X[:,i]));diameter=max(diameter,float(np.linalg.norm(X[a]-X[b])))
        # Every contributing chord has two actual cloud endpoints or the two known poles.
        pole_cap=1/(self.c.cap.S*self.c.cap.h)
        donor_peaks=[]
        for q in self.donors:
            area=np.linalg.norm(np.cross(q[2],q[1]),axis=-1)
            rows=np.all(area>1.e-12,axis=1)
            donor_peaks.append(parent.geom.measures(q[:,rows],.25))
        known_peak=max([g['curvature_peak'],pole_cap]+[row['curvature_peak'] for row in donor_peaks if row['regular']])
        g['sampled_donor_curvature']=donor_peaks;g['covered_whole_curvature']=float(known_peak)
        hard=self.ends(u);seams=[np.linalg.norm(W[:,i]-parent.six(tr),axis=-1).max(axis=-1).tolist() for i,tr in ((0,hard[0]),(-1,hard[1]))]
        if np.max(seams)>5e-7:raise ValueError('The same Cartesian hard rim lost its radial or angular second trace')
        g.update(fixed_metric=loc(Gmax),radial=loc(abs(G[...,0,0]-1)),mixed=loc(abs(G[...,0,1])),angular=loc(abs(G[...,1,1]-1)),
                 height=f.height,observed_D_lower=float(diameter),axis_aware_curvature_times_diameter=float(known_peak*diameter),
                 donor_and_bridge_radius=float(np.linalg.norm(X,axis=1).max()),signed_balls=balls,original_label_seams=seams,
                 all_label_count=len(X),stations=len(s),angles=len(u))
        return g,dict(s=s,u=u,six=W,p=pp,fixed_gram=G)


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','out','parent'):ap.add_argument('--'+name,required=True,type=Path)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());opt=cfg['operator'];out=args.out
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns();doc=dict(status='entered',new_axes=[],world_seeds=[],independent=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for r in cfg['files']:
            f=args.parent/r['name']
            if f.stat().st_size!=r['bytes'] or correction.radius.file_sha(f)!=r['sha256']:raise ValueError('Parent archive changed')
        with np.load(args.parent/cfg['files'][2]['name'],allow_pickle=False) as z:data={k:z[k].copy() for k in z}
        receipt=json.loads((args.parent/cfg['files'][3]['name']).read_bytes());b=receipt['best']
        if b['index']!=int(data['option']) or b['sha256']!=cfg['files'][2]['sha256']:raise ValueError('The selected fixed radius was not the paid one')
        raw=data['coefficients'].copy();m=len(data['spans'])
        def checkpoint(z,row):
            doc['axis_progress']=row
            doc['checkpoint']=archive(out/'current-frozen-meridian-axis-turns.npz',b_and_height=z,frozen_radius_sha256=cfg['files'][2]['sha256']);save()
        y,rep=correction.solve(data,opt,checkpoint);data['coefficients']=y;data['height']=rep['height']
        doc['new_axes']=rep;doc['source_candidate']=b
        doc['corrected_field']=archive(out/'new-mirrors-on-the-same-rational-radius.npz',**data);save()
        with np.load(args.parent/cfg['files'][0]['name'],allow_pickle=False) as z:
            cf=z['shoulder_primary_coefficients'][-1].copy();lower=z['six_at_labels'].transpose(1,0,2,3).copy()
        with np.load(args.parent/cfg['files'][1]['name'],allow_pickle=False) as z:
            c,R=receiver(z);cap=z['physical_covered_cap_six'].copy()
            idx=int(np.flatnonzero(z['selected_p']==.55)[0]);X=z['all_nine_at_selected_radii'][idx].copy()
        used=np.linspace(c.P,.75,19)<.55
        cap=np.concatenate((cap[:,:28],cap[:,28:][:,used],parent.six(X)[:,None,::2]),axis=1)
        wa=parent.prev.relief.Waist(cfg['design'],160);best=None;score=np.inf;cache={}
        for width in opt['mirror_widths']:
            f=physical.MirrorLift(data,angular_width=width);body=Complete(f,cf,wa,c,R,(lower[:,:,::4],cap[:,:,::2]),opt,cache)
            w,_=body.read(opt['work']);doc['world_seeds'].append(dict(width=width,actual=w));save()
            if w['regular']:
                g=w['fixed_metric'][0]+max(0.,w['axis_aware_curvature_times_diameter']/10-1)+sum(max(0.,-v['margin']/.25) for v in w['signed_balls'])
                if g<score:best=width;score=g
        if best is None:best=opt['mirror_widths'][0]
        f=physical.MirrorLift(data,angular_width=best);body=Complete(f,cf,wa,c,R,(lower,cap),opt,cache)
        doc['selected_width']=best;save()
        for k,spec in enumerate(opt['held']):
            w,field=body.read(spec,True);w['field']=archive(out/f'full-hard-rim-mirror-lift-{k}.npz',**field);doc['independent'].append(w);save()
        doc.update(status='complete',scope='One exact stored rational radius. Curvature and sign of each modeled mirror use an all-span certificate; its endpoint displacement uses direct independent integration. The four-quadrant Cartesian position is twice differentiable at radial knots. Its full original hard rims are restored with an explicit compact correction. Spatial metric, curvature, size and two-sided contact margins are numerical holdouts on this complete map.')
        save()
    except Exception as exc:
        doc.update(status='partial',exception=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
