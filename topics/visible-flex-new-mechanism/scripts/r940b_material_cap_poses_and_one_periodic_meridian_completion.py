"""One closed B1 position with rigid material-cap collars and a periodic two-dimensional Cartesian completion."""
from math import comb
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.spatial.transform import Rotation
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import chain
from r940b_two_independent_material_coordinates_and_noncoaxial_full_surface_frames import prod
from r940b_independent_finite_cap_poses_and_shared_cartesian_interior_positions import gate
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import LENGTH,native_labels,sphere_rows,compose,unfold
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def original(shell,S):
    names,rp=native_labels(S[:,0]);K=sphere_rows(names,*rp.T);Y=np.empty_like(S)
    zero=np.zeros((shell.fields.count+4+len(shell.data['ambient_widths']),3))
    for name in np.unique(names):
        ix=np.flatnonzero(names==name);x,p=rp[ix].T
        Y[ix]=shell.regular_native(name,x,p,(x==0.)&(name in ('lower-flat','upper-disk')),np.eye(3),zero)
    return compose(Y,*unfold(S,K))


class MeridianField:
    """Original material coordinates, two independent true cap motions and one clamped global annular field."""
    def __init__(self,origins,D,radial_degree,angular_modes,time_degree):
        self.origins=np.asarray(origins).reshape(2,3);self.D=float(D)
        self.rd=int(radial_degree);self.am=int(angular_modes);self.nt=int(time_degree)
        self.k=(self.rd+1)*(2*self.am+1);self.width=LENGTH-.32-1.16
        self.shoulder=min(.13*self.width,.72)
    def spec(self):
        return dict(origins=self.origins,D=self.D,radial_degree=self.rd,angular_modes=self.am,time_degree=self.nt)
    def season(self,t):
        s=clock(t);n=self.nt
        return np.array([comb(n,j)*s**j*(1.-s)**(n-j) for j in range(1,n+1)])
    def fields(self,S):
        cap=np.stack((gate(S,1.,.32+.012*self.width,self.shoulder),
                      gate(S,-1.,1.16+.012*self.width,self.shoulder)),axis=2)
        win=-cap.sum(axis=2);win[:,0]+=1.
        field=np.zeros((len(S),6,self.k));active=np.flatnonzero(np.any(win!=0.,axis=1))
        if len(active):
            U=S[active];z=U[:,:,2]
            u=chain(z,np.arccos,lambda v:-1./np.sqrt(1.-v*v),lambda v:-v/(1.-v*v)**1.5)*LENGTH/(np.pi*self.width)
            u[:,0]-=.32/self.width;u*=2.;u[:,0]-=1.
            one=np.zeros_like(z);one[:,0]=1.
            hol=prod(U[:,:,0]+1j*U[:,:,1],chain(z,lambda v:(1.-v*v)**-.5,
                     lambda v:v*(1.-v*v)**-1.5,lambda v:(1.+2.*v*v)*(1.-v*v)**-2.5))
            a=[one];w=one
            for j in range(1,self.am+1):
                w=prod(w,hol);a.extend((w.real,w.imag))
            a=np.stack(a,axis=2)
            for j in range(self.rd+1):
                P=Chebyshev.basis(j);v=chain(u,P,P.deriv(),P.deriv(2))
                sl=slice(j*(2*self.am+1),(j+1)*(2*self.am+1))
                field[active,:,sl]=prod(prod(win[active],v)[:,:,None],a)
        return cap,field
    def mantle(self,X,cap,t,pose):
        y=X.copy();part=self.season(t)@pose.reshape(self.nt,-1)
        for j,(d,o) in enumerate(zip(part.reshape(2,6),self.origins,strict=True)):
            base=X.copy();base[:,0]-=o
            delta=base@(Rotation.from_rotvec(d[:3]).as_matrix()-np.eye(3)).T;delta[:,0]+=d[3:]*self.D
            y+=prod(cap[:,:,j,None],delta)
        return y
    def at(self,X,F,t,pose,co):
        cap,b=F;z=self.mantle(X,cap,t,pose)
        return z+self.D*b@(self.season(t)@co.reshape(self.nt,-1)).reshape(self.k,3)
    def system(self,b,t):
        return (self.D*self.season(t)[None,None,:,None]*b[:,:,None,:]).reshape(len(b),6,self.nt*self.k)


def rigid_fit(x,y,origin,D):
    a=x-x.mean(axis=0);b=y-y.mean(axis=0);U,_,V=np.linalg.svd(a.T@b)
    R=V.T@np.diag((1.,1.,np.linalg.det(V.T@U.T)))@U.T
    shift=y.mean(axis=0)-origin-R@(x.mean(axis=0)-origin)
    res=(x-origin)@R.T+origin+shift-y
    return np.r_[Rotation.from_matrix(R).as_rotvec(),shift/D],float(np.max(np.linalg.norm(res,axis=1)))


@measured('B1_measured_cap_frames_on_both_complete_material_end_open_sets_and_an_optional_physical_chord')
def cap_controls(model,g,src,times,D,change_chord):
    z=g.sphere[:,0,2];ids=[np.flatnonzero(z>=np.cos(np.pi*.32/LENGTH)),np.flatnonzero(z<=-np.cos(np.pi*1.16/LENGTH))]
    if min(map(len,ids))<3:raise ValueError('less than three measured labels in a physical cap')
    I,J=ids;d0=g.Y[J,0][None,:,:]-g.Y[I,0][:,None,:];lens=np.linalg.norm(d0,axis=2)
    i,j=np.unravel_index(np.argmax(lens),lens.shape);i,j=I[i],J[j];length=float(np.max(lens))
    w=[];targets=[];res=[]
    for t in times:
        Y,_=src.at(g,t,True);items=[rigid_fit(g.Y[q,0],Y[q,0],o,D) for q,o in zip(ids,model.origins,strict=True)]
        pair=np.array([v[0] for v in items]);res.append([v[1] for v in items])
        w.append(model.season(t));targets.append(pair.ravel())
    pose=np.linalg.lstsq(w,targets,rcond=None)[0].reshape(model.nt,2,6)
    if change_chord:
        d=pose[-1];pts=[]
        for m,idx in enumerate((i,j)):
            o=model.origins[m];R=Rotation.from_rotvec(d[m,:3]).as_matrix()
            pts.append(o+R@(g.Y[idx,0]-o)+D*d[m,3:])
        vec=pts[1]-pts[0];old=np.linalg.norm(vec)
        if old==0.:vec=d0[np.unravel_index(np.argmax(lens),lens.shape)];old=0.
        unit=vec/np.linalg.norm(vec);goal=length-.61*D if length>=.61*D else length+.61*D
        offset=.5*(goal-old)*unit/D
        # Bernstein coefficients j/n reproduce clock(t), with the initial cap placement exactly unchanged.
        shape=np.arange(1,model.nt+1)[:,None]/model.nt
        pose[:,0,3:]-=shape*offset;pose[:,1,3:]+=shape*offset
    return pose,dict(original_cap_fit_errors=res,terminal_material_pair_indices=[int(i),int(j)],
                     initial_chord=length,requested_changed_chord=bool(change_chord))
