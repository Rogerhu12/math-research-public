"""The exact stored B11 physical donor, its fixed induced tensor, and whole-sphere phase-dependent Cartesian fields."""
import json
import numpy as np
from scipy.interpolate import BPoly,PPoly,BSpline
from scipy import sparse
from r940b_actual_nine_update_surface_and_overlapping_rectifying_latitudes import receive,Atlas,unit_scale
from r940b_align_whole_neighboring_rectifying_strips_and_move_the_new_B9_peaks import Local
from r940b_finite_rectifying_circles_and_complete_fixed_material_transition_jets import Donor,Sewn
from r940b_sew_actual_rectifying_tube_circles_and_compare_the_full_original_metric import World
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import (
    L,A,B,R,CAP,THETA,COUNT,MATERIAL,cap,frozen,upper_static)
from r935_shallow_stationary_relief_for_reach_one_tenth import polar
from r912_displaced_circular_meridian_and_folded_sheet import TOP
from r912_entire_displaced_and_folded_closed_shell_observations import MARKS
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


ID='R940B11-once-frozen-true-source-metric-46483652941-and-phase-dependent-closed-sphere-v1'
FINAL='r940b-nine-update-and-complete-neighboring-rectifying-atlas-state.npz'
ZERO=np.zeros(COUNT);ZERO[0]=-THETA
T=2*A+2*(CAP+R)+L-1.13


def donor(a,p):
    d=Donor.__new__(Donor);v=a[p+'info'];d.center=v[:3];d.tstar=float(v[3]);d.scaled=bool(v[4])
    d.sign,d.a,d.vmax=v[5:];d.coeff=a[p+'c'];d.dscale=unit_scale
    for name in ('g','W','q','ell','clock'):
        z=PPoly if name=='clock' else BPoly;setattr(d,name,z(a[p+name+'_coefficients'],a[p+name+'_knots']))
    d.qmax=float(np.max(abs(d.q.c)));return d


@measured('B11_restore_two_complete_neighboring_physical_atlases_and_both_prior_sewn_steps')
def actual(path):
    f=next(path.rglob(FINAL));old=json.loads(f.with_name('summary.json').read_text())
    if not old['complete'] or old['fixed_material']!=MATERIAL or len(old['accepted'])!=2 or old['source_run']!=46480009836:
        raise ValueError('wrong B11 physical source')
    w,a=receive(f)
    for i in range(2):
        k=str(i);bs=[]
        for j,typ in enumerate(a['matched_B9_types_'+k]):
            p='matched_B9_'+k+'_'+str(j)+'_'
            if typ:
                phase,power,core,span=a[p+'local'];item=Local(Sewn(donor(a,p),core,span),phase,int(power))
            else:
                cuts=a[p+'cuts'];ds=[donor(a,p+'donor_'+str(b)+'_') for b in range(len(cuts)+2)]
                item=Atlas(ds,cuts,a[p+'padding'])
                item.rotation=a[p+'rotation'];item.motion=a[p+'motion'];item.angle=a[p+'angle'];item.width=a[p+'width']
            bs.append(item)
        w=World(w,bs,a['matched_B9_controls_'+k])
    return w,old


def meridian(k,t):
    zeros=np.zeros_like(t);one=np.ones_like(t)
    if k=='upper-disk':return t/1.13,one/1.13,zeros
    if k=='lower-flat':return t/T,one/T,zeros
    if k=='tube':return (A+CAP+R+L-t)/T,-one/T,zeros
    if k=='upper-flat':return (T+1.13-t)/T,-one/T,zeros
    tt,idx=np.unique(t,return_inverse=True);Y=cap(tt,0*tt,k=='lower',ZERO,False,False)
    z=Y[:,[0,1,3],2];r=Y[:,[0,1,3],0]
    if k=='lower':a=z+r;a[:,0]+=L+CAP+R
    else:a=z-r;a[:,0]+=2*A+CAP+R+L
    return tuple(a[idx,i]/T for i in range(3))


def reference(w,k,t,p):
    if k!='upper-disk':return w.six(k,t,p)
    y=np.zeros((len(t),6,3));c,s=np.cos(p),np.sin(p);U=np.column_stack((c,s));V=np.column_stack((-s,c))
    y[:,0,:2]=t[:,None]*U;y[:,0,2]=CAP+R;y[:,1,:2]=U;y[:,2,:2]=t[:,None]*V
    y[:,4,:2]=V;y[:,5,:2]=-t[:,None]*U
    ids=t<=.305
    if np.any(ids):
        a=polar(t[ids],p[ids],1)['six'];a[:,0,2]+=CAP+R-TOP;a[:,[1,4]]*=-1;y[ids]=a
    return y


def radial_rule(n):
    return [('lower-flat',np.unique(np.r_[0.,.016,.10,.25,.32])),
            ('lower',np.linspace(0,1,max(9,n//3))),
            ('tube',np.unique(np.r_[np.linspace(0,L,n),.1,.59,2.4246031746031744,4.663,4.75])),
            ('upper',np.linspace(0,1,max(10,n//3))),
            ('upper-flat',np.linspace(1.13,1.16,4)),
            ('upper-disk',np.array([0.,.08,.15,.205,.265,.305,.64,1.,1.13]))]


class Fields:
    def __init__(self):
        self.spaces=[]
        for edges,angular in ((np.r_[np.linspace(0,.97,14),.987,.995,.99994],4),
                              (np.array([0.,.18,.46,.72,.975]),2)):
            knot=np.r_[[0.]*3,edges**2,[edges[-1]**2]*3]
            # Last three B-spline coefficients vanish; the value and the first two derivatives
            # join an identically zero collar. At the pole each mode is smooth in Cartesian coordinates.
            count=len(knot)-4;sp=BSpline(knot,np.eye(count)[:,:count-3],3,extrapolate=False)
            self.spaces.append((sp,count-3,angular,edges[-1]))
        self.count=sum(n*(1+2*f) for _,n,f,_ in self.spaces)

    def basis(self,k,t,p):
        u,ut,utt=meridian(k,t);ii=int(k=='upper-disk');sp,n,freq,lim=self.spaces[ii]
        ids=np.minimum(u,lim);on=u<lim
        vals=[sp(np.clip(ids**2,0,lim**2),nu=j)*on[:,None] for j in range(3)]
        v,d,h=vals;dd=4*ids[:,None]**2*h+2*d
        dv=2*ids[:,None]*d;lists=[[] for _ in range(6)];a=.12;K=ids*ids+a*a
        for m in range(freq+1):
            rho=np.ones_like(u) if m==0 else ids**m/K**(.5*m)
            rp=np.zeros_like(u) if m==0 else m*a*a*ids**(m-1)*K**(-m/2-1)
            rpp=np.zeros_like(u)
            if m:rpp-=(m+2)*m*a*a*ids**m*K**(-m/2-2)
            if m>1:rpp+=m*(m-1)*a*a*ids**(m-2)*K**(-m/2-1)
            D=v*rho[:,None];D1=dv*rho[:,None]+v*rp[:,None];D2=dd*rho[:,None]+2*dv*rp[:,None]+v*rpp[:,None]
            Dt=ut[:,None]*D1;Dtt=ut[:,None]**2*D2+utt[:,None]*D1
            for a0,a1 in ([(np.ones_like(p),np.zeros_like(p))] if m==0 else
                          [(np.cos(m*p),-m*np.sin(m*p)),(np.sin(m*p),m*np.cos(m*p))]):
                for i,z in enumerate((D*a0[:,None],Dt*a0[:,None],D*a1[:,None],Dtt*a0[:,None],
                                      Dt*a1[:,None],-m*m*D*a0[:,None])):lists[i].append(z)
        other=self.count-n*(1+2*freq);zero=sparse.csr_matrix((len(t),other));out=[]
        for z in lists:
            S=sparse.csr_matrix(np.hstack(z));out.append(sparse.hstack((zero,S) if ii else (S,zero),format='csr'))
        return out


def polar_origin(y,selector,angles):
    # Both material poles are regular Cartesian points. Reconstruct their derivatives
    # in the moving pair of real radial directions instead of dividing by zero.
    if not np.any(selector):return y
    ids=np.where(selector)[0].reshape(-1,angles)
    b=np.roll(ids,-angles//4,axis=1).ravel();c=np.roll(ids,-angles//8,axis=1).ravel();a=ids.ravel()
    y[a,2]=y[b,1];y[a,5]=y[b,3];y[a,4]=y[c,3]-(y[b,3]+y[a,3])/2
    return y


class Samples:
    @measured('B11_all_five_spatial_pieces_and_marked_cap_with_six_actual_derivatives_per_material_label')
    def __init__(self,w,fields,n,angles,offset):
        if angles%8:raise ValueError('pole reconstruction requires a full grid divisible by eight')
        self.offset=offset;self.angles=angles;self.fields=fields;blocks=[];samples=[];GG=[];pars=[];patch=[];labs=[];nodes=[]
        blocks0=[(k,v,None) for k,v in radial_rule(n)]
        for ax,ay,mi in MARKS:
            if mi==4:continue
            for dr in (-.0015,0.,.0015):
                blocks0.append(('upper-disk',np.array([np.hypot(ax+dr,ay)]),np.arctan2(ay,ax+dr)))
        for k,v,phase in blocks0:
            t,p=np.meshgrid(v,2*np.pi*(np.arange(angles)+offset)/angles,indexing='ij');t=t.ravel();p=p.ravel()
            if phase is not None:p=p+phase-2*np.pi*offset/angles
            y=reference(w,k,t,p).copy();sg=fields.basis(k,t,p);pole=(t==0)&(k in ('lower-flat','upper-disk'))
            polar_origin(y,pole,angles)
            if np.any(pole):
                s=[a.tolil() for a in sg];ids=np.where(pole)[0].reshape(-1,angles)
                a=ids.ravel();b=np.roll(ids,-angles//4,axis=1).ravel();c=np.roll(ids,-angles//8,axis=1).ravel()
                s[2][a]=s[1][b];s[5][a]=s[3][b];s[4][a]=s[3][c]-.5*(s[3][a]+s[3][b])
                sg=[v0.tocsr() for v0 in s]
            samples.append(y);blocks.append(sg);G=y[:,1:3]@y[:,1:3].swapaxes(1,2)
            if k=='upper-disk':base=G.copy()
            else:
                h=frozen(t,p,k);base=np.zeros_like(G);base[:,0,0]=h[:,0];base[:,1,1]=h[:,1]
                if np.any(pole):base[pole]=np.eye(2)
            GG.append(base);patch.extend([k]*len(t));labs+=list(zip(t.tolist(),p.tolist(),strict=True));nodes.append(v)
        self.Y=np.concatenate(samples);self.metric=self.Y[:,1:3]@self.Y[:,1:3].swapaxes(1,2)
        self.old=np.concatenate(GG);self.names=np.array(patch);self.material=np.array(labs);self.n=len(self.Y)
        self.moving=self.names!='upper-disk';self.orientation=np.where(np.isin(self.names,['upper','lower-flat']),-1.,1.)
        self.B=[sparse.vstack([z[j] for z in blocks],format='csr') for j in range(6)]
        self.ring_nodes=nodes

    def target(self,ix,j,new):
        k=self.shift(ix,j)
        return self.metric[k] if new else self.old[k]

    def shift(self,idx,j):
        return (idx//self.angles)*self.angles+(idx%self.angles-j)%self.angles

    def ops(self,idx,turn,new):
        j=int(turn);a=2*np.pi*j/self.angles
        ix=self.shift(idx,j);origin=np.where(self.moving[idx],idx,ix)
        if not new:return [b[origin] for b in self.B],origin
        if j%self.angles==0:
            return [sparse.csr_matrix((len(idx),3*self.fields.count)) for _ in range(6)],origin
        return [sparse.hstack((b[ix]-b[idx],np.sin(a)*b[origin],(1-np.cos(a))*b[origin]),format='csr') for b in self.B],origin

    def actual(self,co,idx,j,new):
        ops,orig=self.ops(idx,j,new)
        return self.Y[orig]+np.stack([v@co for v in ops],axis=1)

    def parts(self,co):
        v=co.reshape(-1,self.fields.count,3)
        return [np.stack([b@a for b in self.B],axis=1) for a in v]

    def value(self,parts,idx,j,new):
        c=self.shift(idx,j);origin=np.where(self.moving[idx],idx,c)
        y=self.Y[origin].copy()
        if not new:return y+parts[0][origin]
        if not j%self.angles:return y
        a=2*np.pi*j/self.angles
        return y+parts[0][c]-parts[0][idx]+np.sin(a)*parts[1][origin]+(1-np.cos(a))*parts[2][origin]

    def world(self,y,idx,j):
        from r940_material_labeled_rigid_alignment_for_closed_shell_positions import rotation
        z=y.copy();u=self.moving[idx];z[u]=y[u]@rotation(2*np.pi*j/self.angles).T
        return z
