"""Independent complete positions, inclusive of both source-mouth tangent planes."""
import json,hashlib,time,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from r938_turn_the_complete_smyth_and_rolled_polar_rims_toward_vertical_rulings_and_join_the_two_space_curves import VerticalWorld
from r938_release_the_size_and_terminal_turn_of_the_flat_rolled_southern_polar_receiver import ReleasedReceiver
from r938_measure_whole_spheres_after_the_true_curvature_diameter_and_normal_ball_tests_on_both_released_polar_meridians import sparse,with_hard,cross_chords,clean,sc,mag,actual,frozen,layout,PER

class RegisteredPatch(VerticalWorld):
    def transport(self,x,phi,L):
        t=np.broadcast_to(x[:,None],(len(x),len(phi)));z=np.zeros_like(t)
        return ((t,np.ones_like(t)),(z,z),(z,z))
    def xyz(self,x,u):return self.representation(x[:,0],u[0])
    def edge_error(self,jets,u,i):
        A=self.representation(np.array([float(i)]),u)
        scale=[1,self.L,1,self.L**2,self.L,1]
        return [float(mag(z[0]/d-v).max()) for z,d,v in zip(A,scale,jets)]

class ShiftedCap:
    def __init__(self,cap,phase):self.cap=cap;self.phase=phase;self.cut=cap.cut
    def jet(self,r,u):return self.cap.jet(r,u+self.phase)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());out=Path(sys.argv[2]);beg=time.perf_counter_ns()
    path=Path('restored-fine.npz')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==cfg['fine_sha256']
    z=np.load(path);X=z['X'];u=z['u'];T,E,N=[z['F'][:,:,k] for k in range(3)];P=float(z['P']);v=float(z['v'])
    donor=(X,T,P*E,-sc(z['n'],N),v*E-P*sc(z['m'],N),-P*v*T-P**2*sc(z['ell'],N))
    idx=np.arange(0,len(u),len(u)//cfg['angular_nodes'])
    assert len(idx)==cfg['angular_nodes'] and len(u)%len(idx)==0 and cfg['angular_nodes']%2==0
    uu=u[idx]
    assert np.max(abs(uu-PER*np.arange(len(uu))/len(uu)))<1e-12
    left=tuple(x[idx] for x in donor)
    xh=z['cloud_X'].reshape(-1,3);nh=z['cloud_N'].reshape(-1,3);xh,nh=sparse(xh,nh/mag(nh)[:,None],1200)
    r=cfg['radius'];cases=[];held=[];rec=dict(cases=cases,held=held,previous_layout_or_mirror_solves=0)
    def save():
        rec['elapsed_ns']=time.perf_counter_ns()-beg;tmp=out/'summary.tmp';tmp.write_text(json.dumps(rec,default=clean,indent=2)+'\n');tmp.replace(out/'summary.json')
    save()
    workx=np.unique(np.r_[np.linspace(0,1,48),[.0003,.0017,.0037,.006,.009,.016,.031,.052,.081,.907,.945,.976,.986,.996,.9992]])
    worku=layout(150,.75);rank=[]
    def make(parameters):
        cut,bend,pole,axis,phase,rn,rs,width,twist,bulge=parameters
        cap=ReleasedReceiver(cut,bend,pole,axis,start=.17);shift=ShiftedCap(cap,phase);right=shift.jet(cut,uu)
        obj=RegisteredPatch(left,right,uu,rn,rs,width,twist,bulge)
        return cap,shift,obj
    for j,data in enumerate(cfg['cases']):
        row=dict(index=j,parameters=data);cases.append(row)
        try:
            cap,shift,obj=make(data);stats,field=actual(obj,workx,worku,obj.L)
            cx,cn=cap.cloud(14,64);y,yn=sparse(xh,nh,400);cloud=(np.vstack((y,cx)),np.vstack((yn,cn)))
            measures=with_hard(field,cloud,r);qt=cross_chords(field,r,shift,X,u)
            minimum=[]
            for end in [obj.north,obj.south]:
                xy=end.terminal[:,:2];dxy=np.roll(xy,-1,axis=0)-np.roll(xy,1,axis=0)
                angle=(xy[:,0]*dxy[:,1]-xy[:,1]*dxy[:,0])/(mag(xy)**2)*(len(uu)/(2*PER))
                minimum.append(dict(radial_range=[float(mag(xy).min()),float(mag(xy).max())],z_range=[float(end.terminal[:,2].min()),float(end.terminal[:,2].max())],minimum_planar_angle_speed=float(angle.min()),angle=end.range,
                    hard_tangent_error=end.initial_tangent_error,hard_acc_error=end.initial_curvature_error))
            row.update(working=stats,signed_world=measures,quarter=qt,turns=minimum,total=[float(obj.total.min()),float(obj.total.max())],
                       vertical_gap=[float(obj.G.min()),float(obj.G.max())])
            rank.append((stats['max_curvature']+12*max(measures['self_signed'])+2*qt+3*stats['gram'],j))
        except (ValueError,ArithmeticError) as e:row['error']=str(e)
        print('SPATIAL_TURN_TRIAL',json.dumps(row,default=clean),flush=True);save()
    for _,j in sorted(rank)[:cfg['holdouts']]:
        cap,shift,obj=make(cfg['cases'][j]);cx,cn=cap.cloud(31,132);cloud=(np.vstack((xh,cx)),np.vstack((nh,cn)))
        # The hard check uses all original fine angles, independent of the Fourier bank.
        right=shift.jet(cap.cut,u)
        row=dict(index=j,end_six=[obj.edge_error(donor,u,0),obj.edge_error(right,u,1)],observations=[])
        held.append(row)
        fx=np.unique(np.r_[workx,np.linspace(0,1,91)]);fu=layout(256,0.);_,fd=actual(obj,fx,fu,obj.L)
        spl=[CubicSpline(fx,np.log(fd[k])) for k in ('P','lapse')]
        name='two-ended-spatial-turn-'+str(j)
        np.savez_compressed(out/(name+'-registered-definition.npz'),angles=uu,parameters=cfg['cases'][j],common_L=obj.L,
             north_x=obj.north.curve.x,north_c=obj.north.curve.c,north_length=obj.north.length,
             south_x=obj.south.curve.x,south_c=obj.south.curve.c,south_length=obj.south.length,
             terminal_upper=obj.a,terminal_lower=obj.b,middle_side=obj.side,middle_x=obj.mid_knots,middle_arc=obj.mid_arc,
             total=obj.total,frozen_x=fx,frozen_P=fd['P'],frozen_lapse=fd['lapse'])
        for nr,nu,offset in cfg['held']:
            xx=np.unique(np.r_[0.,1.,(np.arange(nr)+offset)/nr,.00033,.00083,.0019,.0037,.0053,.009,.014,.024,.039,.052,.946,.972,.985,.994,.9993])
            stat,f=actual(obj,xx,layout(nu,1+offset),obj.L)
            stat['frozen_gram']=frozen(f,spl);stat['signed_world']=with_hard(f,cloud,r);stat['quarter']=cross_chords(f,r,shift,X,u)
            row['observations'].append(stat);save()
            np.savez_compressed(out/(name+'-'+str(nu)+'.npz'),**f)
        print('SPATIAL_TURN_HELD',json.dumps(row,default=clean),flush=True)
    rec['complete']=True;save()
    print('SPATIAL_TURN_TOTAL',json.dumps(dict(cases=len(cases),complete_fields=len(rank),held=len(held),elapsed_ns=rec['elapsed_ns'])),flush=True)
if __name__=='__main__':main()
