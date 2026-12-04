"""Equal physical arclength between a true Smyth rim and an early completed receiver bend."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre

from r938_release_the_size_and_terminal_turn_of_the_flat_rolled_southern_polar_receiver import ReleasedReceiver
from r938_measure_full_two_ended_spatial_turns_and_the_horizontally_ruled_bridge_on_the_single_smyth_carrier import RegisteredPatch, ShiftedCap
from r938_turn_the_complete_smyth_and_rolled_polar_rims_toward_vertical_rulings_and_join_the_two_space_curves import SpatialTurn, mul
from r938_measure_whole_spheres_after_the_true_curvature_diameter_and_normal_ball_tests_on_both_released_polar_meridians import (
    actual, clean, cross_chords, frozen, layout, mag, PER, sc, sparse, with_hard
)
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic


class EarlyReceiver(ReleasedReceiver):
    def __init__(self, cut, bend, pole, axis, start, turning_radius, edge=.075):
        super().__init__(cut, bend, pole, axis, start, edge)
        self.turning_radius = turning_radius
        self.bend_end = start + turning_radius * abs(bend) / (1-edge)
        if not (0 < start < self.bend_end < cut and 0 < bend < np.pi/2):
            raise ValueError('No straight inclined outer material interval')
        self.development = ReleasedReceiver(self.bend_end, bend, pole, axis, start, edge)

    def rolled(self, x):
        return self.development.rolled(x)

    def donor_info(self):
        sphere_factor = np.sqrt(4-self.flat**2)
        dome_bound = 4/sphere_factor**3 + 1.875*self.flat/(sphere_factor*(self.flat-self.inner))
        return dict(turn_end=self.bend_end, inclined_strip=self.cut-self.bend_end,
                    principal_bound=max(dome_bound, 1/self.turning_radius),
                    height=[self.pole, self.plate+float(self.rolled(np.array(self.cut))[1])])

    def cloud(self, nr=32, nu=164):
        xs, ns = super().cloud(nr, nu)
        u = 2*np.pi*np.arange(nu)/nu
        for radius in [self.bend_end, (self.bend_end+self.cut)/2]:
            X, T, U, *_ = self.jet(radius, u)
            N = np.cross(T,U)
            xs=np.vstack((xs,X))
            ns=np.vstack((ns,N/mag(N)[:,None]))
        return xs,ns


class SharedLengthWorld(RegisteredPatch):
    def __init__(self, north, south, angles, mode, fraction, margin):
        self.angles=angles
        self.n=len(angles)
        self.north=north
        self.south=south
        self.a=north.terminal
        self.b=south.terminal
        self.D=self.b[:,:2]-self.a[:,:2]
        self.G=self.a[:,2]-self.b[:,2]
        if self.G.min()<=.02:
            raise ValueError('The two vertical ends cross in height')
        horizontal=self.a[:,:2]+self.b[:,:2]
        if mag(horizontal).min()<=.05:
            raise ValueError('The chosen horizontal direction vanishes')
        horizontal=horizontal/mag(horizontal)[:,None]
        angle=mode[0]+mode[1]*np.sin(2*angles)
        self.direction=np.stack((np.cos(angle)*horizontal[:,0]-np.sin(angle)*horizontal[:,1],
                                 np.sin(angle)*horizontal[:,0]+np.cos(angle)*horizontal[:,1]),axis=-1)
        # The same smooth direction along the whole circle avoids sign choices per angle.
        self.mid_knots=np.linspace(0,1,193)
        nodes,w=roots_legendre(9)
        cells=np.linspace(0,1,25)
        t=(cells[:-1,None]+cells[1:,None]+np.diff(cells)[:,None]*nodes)/2
        self.qweight=(np.diff(cells)[:,None]*w/2).ravel()
        q=t.ravel()[:,None]
        self.dg=quintic(q)[1]
        self.dh=192*(q*(1-q))**2*(1-2*q)
        def total(amplitude):
            slope=mul(self.dg,self.D)+mul(self.dh, mul(amplitude,self.direction))
            return north.length+south.length+self.qweight@np.sqrt(self.G**2+np.sum(slope**2,axis=-1))
        zero=np.zeros(self.n)
        self.original=total(zero)
        self.target=float(self.original.max()+margin)
        target=(1-fraction)*self.original+fraction*self.target
        if fraction:
            low=zero.copy()
            high=np.ones(self.n)
            for _ in range(6):
                missing=total(high)<target
                if not np.any(missing):
                    break
                high[missing]*=2
            if np.any(total(high)<target):
                raise ValueError('Could not bracket the positive middle amplitude')
            for _ in range(38):
                mid=(low+high)/2
                short=total(mid)<target
                low=np.where(short,mid,low)
                high=np.where(short,high,mid)
            self.amplitude=(high+low)/2
        else:
            self.amplitude=zero
        self.side=mul(self.amplitude,self.direction)
        kn=self.mid_knots
        t=(kn[:-1,None]+kn[1:,None]+np.diff(kn)[:,None]*nodes)/2
        speed=mag(self.middle(t[:,:,None])[1])
        self.mid_arc=np.vstack((zero,np.cumsum(np.einsum('iju,j,i->iu',speed,w,np.diff(kn)/2),axis=0)))
        self.total=north.length+south.length+self.mid_arc[-1]
        self.independent_length_error=float(np.max(abs(self.total-target)))
        self.L=float((self.total.min()+self.total.max())/2)
        if min(self.L+1.875*(self.total-self.L))<=.05:
            raise ValueError('The registered clock folds')

    def inverse_error(self):
        k=np.arange(self.n)[None,:]
        s=self.mid_arc[-1]*np.linspace(.003,.997,47)[:,None]
        y=np.column_stack([np.interp(s[:,j],self.mid_arc[:,j],self.mid_knots) for j in range(self.n)])
        cell=np.clip(np.searchsorted(self.mid_knots,y,side='right')-1,0,len(self.mid_knots)-2)
        left=self.mid_knots[cell]
        base=self.mid_arc[cell,k]
        def error(y,order):
            n,w=roots_legendre(order)
            h=y-left
            q=left[None,:,:]+(n[:,None,None]+1)*h[None,:,:]/2
            return base+h*np.einsum('k,kiu->iu',w,mag(self.middle(q)[1]))/2-s
        for _ in range(3):
            y=np.clip(y-error(y,5)/mag(self.middle(y)[1]),left,self.mid_knots[cell+1])
        return float(np.max(abs(error(y,13))))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    out=Path(sys.argv[2])
    beg=time.perf_counter_ns()
    raw=Path('restored-fine.npz')
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==cfg['fine_sha256']
    z=np.load(raw)
    X,u=z['X'],z['u']
    T,E,N=[z['F'][:,:,k] for k in range(3)]
    P,v=float(z['P']),float(z['v'])
    donor=(X,T,P*E,-sc(z['n'],N),v*E-P*sc(z['m'],N),-P*v*T-P**2*sc(z['ell'],N))
    xh=z['cloud_X'].reshape(-1,3)
    nh=z['cloud_N'].reshape(-1,3)
    xh,nh=sparse(xh,nh/mag(nh)[:,None],1200)
    r=cfg['radius']
    rec=dict(screens=[],cases=[],held=[],old_field_solves=0)
    def save():
        rec['elapsed_ns']=time.perf_counter_ns()-beg
        tmp=out/'summary.tmp'
        tmp.write_text(json.dumps(rec,indent=2,default=clean)+'\n')
        tmp.replace(out/'summary.json')
    save()
    def bank(n):
        assert len(u)%n==0 and n%2==0
        ids=np.arange(0,len(u),len(u)//n)
        uu=u[ids]
        assert np.max(abs(uu-PER*np.arange(n)/n))<1e-12
        left=tuple(a[ids] for a in donor)
        rn=cfg['north_radius']+cfg['north_variation']*np.cos(uu)**2
        return uu,SpatialTurn(left[0],left[1],left[3],-1,rn,cfg['width'],0.,uu)
    def mouths(parameters,uu):
        cut,bend,pole,axis,phase,start,rc=parameters
        cap=EarlyReceiver(cut,bend,pole,axis,start,rc)
        shift=ShiftedCap(cap,phase)
        right=shift.jet(cut,uu)
        south=SpatialTurn(right[0],-right[1],right[3],1,cfg['south_radius'],cfg['width'],0.,uu)
        return cap,shift,south
    uu,north=bank(cfg['screen_angles'])
    rankings=[]
    for j,data in enumerate(cfg['hardware']):
        row=dict(index=j,hardware=data)
        rec['screens'].append(row)
        try:
            cap,shift,south=mouths(data,uu)
            obj=SharedLengthWorld(north,south,uu,[0.,0.],0.,cfg['margin'])
            cx,cn=cap.cloud(11,64)
            x1,n1=sparse(xh,nh,360)
            cx,cn=sparse(cx,cn,360)
            points=np.vstack((cx,x1))
            centers=np.vstack((cx-r*cn,x1-r*n1))
            def diameter(a):
                return float(np.sqrt(np.max(np.sum((a[:,None]-a[None,:])**2,axis=-1))))
            row.update(meridians=[float(obj.total.min()),float(obj.total.max())],
                       vertical_gap=float(obj.G.min()),point_diameter=diameter(points),
                       inner_diameter=diameter(centers)+2*r,donor=cap.donor_info())
            span=np.ptp(obj.total)
            score=span+2*max(0.,row['inner_diameter']-2.90)+max(0.,row['point_diameter']-2.90)
            rankings.append((score,j))
            row['selection_cost']=score
        except (ValueError,ArithmeticError) as err:
            row['error']=str(err)
        print('EARLY_HARDWARE',json.dumps(row,default=clean),flush=True)
        save()
    uw,top=bank(cfg['angular_nodes'])
    workx=np.unique(np.r_[np.linspace(0,1,55),.0003,.0017,.0037,.006,.009,.016,.031,.052,.081,.907,.945,.976,.986,.996,.9992])
    worku=layout(156,.70)
    ranks=[]
    for _,j in sorted(rankings)[:cfg['keep']]:
        cap,shift,south=mouths(cfg['hardware'][j],uw)
        cx,cn=cap.cloud(15,64)
        y,yn=sparse(xh,nh,420)
        cloud=(np.vstack((y,cx)),np.vstack((yn,cn)))
        for i,(phase,modulation,fraction) in enumerate(cfg['middle_shapes']):
            row=dict(hardware=j,shape=i,mode=[phase,modulation],fraction=fraction)
            rec['cases'].append(row)
            try:
                obj=SharedLengthWorld(top,south,uw,[phase,modulation],fraction,cfg['margin'])
                stats,field=actual(obj,workx,worku,obj.L)
                sw=with_hard(field,cloud,r)
                qt=cross_chords(field,r,shift,X,u)
                row.update(working=stats,signed_world=sw,quarter=qt,
                           original=[float(obj.original.min()),float(obj.original.max())],
                           achieved=[float(obj.total.min()),float(obj.total.max())],
                           independent_arc_error=obj.independent_length_error,amplitude=[float(obj.amplitude.min()),float(obj.amplitude.max())])
                score=stats['max_curvature']+10*max(sw['self_signed'])+3*stats['gram']+2*qt
                ranks.append((score,j,i))
            except (ValueError,ArithmeticError) as err:
                row['error']=str(err)
            print('EARLY_WORLD',json.dumps(row,default=clean),flush=True)
            save()
    picks=[]
    for fraction in [1.,.5,0.]:
        group=[(score,j,i) for score,j,i in ranks if cfg['middle_shapes'][i][2]==fraction]
        if group:picks.append(min(group)[1:])
    for j,i in picks:
        cap,shift,south=mouths(cfg['hardware'][j],uw)
        ph,mod,frac=cfg['middle_shapes'][i]
        obj=SharedLengthWorld(top,south,uw,[ph,mod],frac,cfg['margin'])
        cx,cn=cap.cloud(30,127)
        cloud=(np.vstack((xh,cx)),np.vstack((nh,cn)))
        right=shift.jet(cap.cut,u)
        row=dict(hardware=j,shape=i,fraction=frac,hard_six=[obj.edge_error(donor,u,0),obj.edge_error(right,u,1)],
                 inverse_residual=obj.inverse_error(),observations=[])
        rec['held'].append(row)
        fx=np.unique(np.r_[workx,np.linspace(0,1,93)])
        _,fd=actual(obj,fx,layout(256,0),obj.L)
        spl=[CubicSpline(fx,np.log(fd[k])) for k in ('P','lapse')]
        name='early-receiver-'+str(j)+'-bridge-'+str(i)
        np.savez_compressed(out/(name+'-complete-definition.npz'),hardware=cfg['hardware'][j],middle=cfg['middle_shapes'][i],
            angles=uw,amplitude=obj.amplitude,side=obj.side,common_L=obj.L,original=obj.original,total=obj.total,
            north_x=top.curve.x,north_c=top.curve.c,north_length=top.length,
            south_x=south.curve.x,south_c=south.curve.c,south_length=south.length,
            terminal_upper=obj.a,terminal_lower=obj.b,middle_x=obj.mid_knots,middle_arc=obj.mid_arc,
            frozen_x=fx,frozen_P=fd['P'],frozen_lapse=fd['lapse'])
        for nr,nu,offset in cfg['held']:
            xx=np.unique(np.r_[0.,1.,(np.arange(nr)+offset)/nr,.00033,.00083,.0019,.0037,.0053,.009,.014,.024,.039,.052,.946,.972,.985,.994,.9993])
            stats,f=actual(obj,xx,layout(nu,1+offset),obj.L)
            stats['frozen_gram']=frozen(f,spl)
            stats['signed_world']=with_hard(f,cloud,r)
            stats['quarter']=cross_chords(f,r,shift,X,u)
            row['observations'].append(stats)
            np.savez_compressed(out/(name+'-'+str(nu)+'.npz'),**f)
            save()
        print('EARLY_HELD',json.dumps(row,default=clean),flush=True)
    rec['complete']=True
    save()
    print('EARLY_TOTAL',json.dumps(dict(hardware=len(rec['screens']),complete=len(ranks),held=len(picks),elapsed_ns=rec['elapsed_ns'])),flush=True)

if __name__=='__main__':
    main()
