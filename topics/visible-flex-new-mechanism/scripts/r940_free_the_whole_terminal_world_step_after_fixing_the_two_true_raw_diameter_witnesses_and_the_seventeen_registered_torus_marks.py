"""Continue the saved physical field with directions that vanish at both
actual endpoints of the terminal diameter chord as well as all seventeen
registered motion marks. The former global amplitude bound leaves the solve.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from canonical_joint_normal import report
from registered_period_return import mix
from rigid_reference_world_neighborhoods import Carrier, Station, Work, mask, identity, product, peak

class Anchored(Station):
    def __init__(self,f,t,sh,offset,extra):
        super().__init__(f,t,sh,offset,extra)
        original=self.value(mix(t,f.knots,f.previous));new=[]
        w=mask(identity(self.q),f.chord, .050)
        for ix,v,n in self.dr:new.append((ix,product(v,w[ix]),n))
        self.W=original;self.dr=new
        if np.max(abs(mask(identity(f.chord),f.chord,.050)[:,0]))>3e-14:
            raise ArithmeticError('terminal chord coordinates')

class Bank(Work):
    def __init__(self,f,times,shape,shift,extra):
        self.f=f;self.s=[Anchored(f,float(t),shape,shift,extra) for t in times]

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);f=Carrier(p)
    parent=np.load(p/'true_rigid_reference_neighborhoods_on_the_registered_world_torus.npz')
    f.previous=parent['control'];f.knots=parent['time'];f.kind=parent['kind'];f.width=parent['width'];f.groups=parent['order']
    f.centers=parent['centers'];f.rotation=parent['rotation_quaternions'];f.normals=parent['normal_knots'];f.direction=parent['quadratic_directions']
    sim=np.load(p/'explicit_whole_torus_similarity_and_common_scale_after_all_measured_raw_metric_and_tube_constraints.npz')
    f.chord=sim['terminal_raw_chord_pair']
    if f.chord.shape!=(2,2) or np.any(f.previous[0]):raise ArithmeticError('unchanged start and true end chord')
    ff=parent['feet'];extra=np.unique(np.round(np.vstack((f.extra,f.chord,ff[:,1:3],ff[:,3:5],ff[:,5:7]))%1,10),axis=0)
    times=np.unique(np.r_[np.linspace(0,1,21),f.knots,(np.arange(12)+.510)/12])
    work=Bank(f,times,(41,47),.525,extra);C=np.zeros_like(f.previous)
    w=work.price(C);ex=np.unique(np.round(np.vstack((extra,w[1][:,1:3],w[1][:,3:5],w[1][:,5:7]))%1,10),axis=0)
    hold=Bank(f,np.unique(np.r_[0,1,(np.arange(33)+.283)/33]),(51,59),.371,ex)
    hist=[];trust=1.
    for it in range(12):
        p0=np.maximum(peak(work.price(C)[0]),peak(hold.price(C)[0]));geo=p0[1:].max()>=1.
        cap=p0[0]+.0008;rr=[bank.price(C,True,geo,cap) for bank in (work,hold)]
        J=csr_matrix(np.vstack(rr[0][2]+rr[1][2]));v=np.r_[rr[0][3],rr[1][3]];M=J[:,:-1]
        A=hstack((M,-M,J[:,-1:]),format='csr')
        lim=trust*np.tile(np.repeat(np.where(f.kind==0,.036,.10),f.groups),len(C));lim[:C.shape[1]]=0
        reg=np.tile(np.repeat(np.where(f.kind==0,.0005,.00009),f.groups),len(C))
        s=linprog(np.r_[reg,reg,1.],A_ub=A,b_ub=v,bounds=[(0,u) for u in np.r_[lim,lim]]+[(.8,1.15) if geo else (0.,3.)],method='highs')
        if not s.success:hist.append(dict(step=it,status=s.message));break
        dx=s.x[:C.size]-s.x[C.size:-1];ok=False;trials=[]
        for h in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            cc=np.rint((C+h*dx.reshape(C.shape))*2**38)/2**38
            q=np.maximum(peak(work.price(cc)[0]),peak(hold.price(cc)[0]));trials.append([h,*q])
            if geo:ok=q[1:].max()<p0[1:].max()-3e-7 and q[0]<=cap
            else:ok=q[0]<p0[0]-3e-7 and q[1:].max()<1.
            if ok:C=cc;break
        hist.append(dict(step=it,accepted=bool(ok),before=p0.tolist(),geometry=bool(geo),trials=trials))
        if not ok:trust*=.43
        if trust<.014:break
    fw=work.price(C)[1];fh=hold.price(C)[1]
    extra=np.unique(np.round(np.vstack((ex,fw[:,1:3],fw[:,3:5],fw[:,5:7],fh[:,1:3],fh[:,3:5],fh[:,5:7]))%1,10),axis=0)
    del work,hold
    fin=Bank(f,np.unique(np.r_[0,1,(np.arange(53)+.592)/53]),(67,73),.167,extra)
    initial=fin.price(C*0);out=fin.price(C,full=True)
    rr=dict(independent_before=peak(initial[0]).tolist(),independent_after=peak(out[0]).tolist(),
       history=hist,endpoint_control_l1=float(abs(C[-1]).sum()),all_control_l1=float(abs(C).sum()),
       original_signed_material_thresholds=[.30275191367,.46552787780],
       terminal_raw_chord_labels=f.chord.tolist(),initial_world_identity=bool(np.all(C[0]==0)),
       inherited_absolute_unmarked_lower=.07060563148-.040,remaining='independent finite geometry and three-Gram prices; whole spacetime tube remains to certify')
    np.savez_compressed(o/'diameter_chord_anchored_local_rigid_world_correction_on_the_common_embedded_reference.npz',
      time=f.knots,control=C,original=f.previous,centers=f.centers,kind=f.kind,width=f.width,chord=f.chord,
      before=initial[0],after=out[0],feet=out[1],periods=out[4])
    report(o,'true_reference_patch_world_after_fixing_the_two_terminal_diameter_feet.json',rr)
    print('true rigid physical closures retaining the two diameter feet',rr,flush=True)
if __name__=='__main__':main()
