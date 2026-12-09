"""Recover one better resolved physical position on the entire hard shoulder.

Integrate the nonconstant angular tangent from a scalar-periodic primitive and
retain the true mean position from meridian development. Compare against the
original meridian position at the same time/angle resolution.
"""
import json
import sys
from pathlib import Path

import numpy as np
import r940_develop_the_long_chiral_terminal_curve_and_its_free_waist_variations_before_filling_the_complete_polar_cap as seam


def primitive(field):
    coeff = np.fft.rfft(field, axis=0)
    coeff[0] = 0.
    coeff[-1] = 0.
    coeff[1:-1] /= (1j*np.arange(1, len(coeff)-1))[:, None]
    return np.fft.irfft(coeff, n=len(field), axis=0)


def node_price(u, ul, ll, uu, l, J):
    tangent = np.stack((l, u/J), axis=1)
    metric = tangent @ tangent.swapaxes(1, 2)
    eig = np.linalg.eigvalsh(metric)
    inward = np.cross(l, u)
    inward /= np.linalg.norm(inward, axis=1)[:, None]
    H = np.empty_like(metric)
    for i, j, f in ((0,0,ll),(0,1,ul/J),(1,1,uu/J**2)):
        H[:,i,j] = H[:,j,i] = np.sum(f*inward, axis=1)
    W = np.linalg.inv(np.linalg.cholesky(metric))
    return [float(np.max(abs(eig-1))),
            float(.284*np.max(abs(np.linalg.eigvalsh(W @ H @ W.swapaxes(1,2)))))]


class AngularPosition(seam.Developed):
    def cache(self, state, ell, par, last):
        d,dp,J,Jp = par
        p,v = state[:,0],state[:,1]
        T,V,N = state[:,5:8],state[:,8:11],state[:,11:]
        k = 1/p
        m = d*v/p
        n = -d*d*(p*p-v*v)/p
        rhs = self.rhs(state,par)
        md = (dp*v+d*rhs[:,1]-m*rhs[:,0])/p
        withmean = lambda g,mean: primitive(g)+mean.mean(axis=0)
        D = self.t0
        N0 = self.k0[:,None]*self.n0
        A = J*T-D
        B = Jp*T+(J*m)[:,None]*N
        C = (d*d*J)*T+(2*Jp*m+J*md)[:,None]*N+(J*m)[:,None]*rhs[:,11:]
        pack = np.empty((self.n,3,3,3))
        for i,(g,mean) in enumerate(((A,state[:,2:5]),(B,V-seam.DOWN),(C,n[:,None]*N))):
            pack[:,i,0] = withmean(g,mean)
            pack[:,i,1] = seam.du(pack[:,i,0])
            pack[:,i,2] = seam.du(pack[:,i,0],2)
        original_u = D+seam.du(state[:,2:5])
        original_l = V
        new_u = D+pack[:,0,1]
        new_l = seam.DOWN+pack[:,1,0]
        old = node_price(original_u,seam.du(V),n[:,None]*N,N0+seam.du(state[:,2:5],2),original_l,J)
        new = node_price(new_u,pack[:,1,1],pack[:,2,0],N0+pack[:,0,2],new_l,J)
        err = np.stack((pack[:,0,0]-state[:,2:5], new_l-V, new_u-J*T,
                        pack[:,2,0]-n[:,None]*N,pack[:,1,1]-B,N0+pack[:,0,2]-(J**2*k[:,None]*N-J*Jp*V)))
        if not self.rows:
            self.audit=[]
        self.audit.append([float(ell),*old,*new,*np.max(abs(err),axis=(1,2)).tolist()])
        self.rows.append(pack)
        if last:
            base = self.x+(.025+ell)*seam.DOWN
            self.six=np.stack((base+pack[:,0,0],new_l,new_u,pack[:,2,0],pack[:,1,1],N0+pack[:,0,2]),axis=1)
            self.frame=np.stack((T,V,N),axis=1)
            self.II=np.c_[k,m,n]


def off_grid(dev):
    worst=np.zeros((4,)); feet=np.zeros((4,2))
    for i in range(dev.nr):
        for zfrac,ufrac in ((.2113248654,.3873),(.6547,.9337),(.8873,.1529)):
            u=dev.u+ufrac*dev.du
            z=np.full(len(u),(i+zfrac)*dev.dz)
            x,t,k=dev.waist.jets(u)
            J,_=dev.rad(z[0])
            T0=np.c_[t,0*k]
            N0=np.c_[-t[:,1],t[:,0],0*k]
            X0=np.c_[x,.025+z]
            X=X0+dev.interpolate(z,u,0,0)
            V=seam.DOWN+dev.interpolate(z,u,1,0)
            U=T0+dev.interpolate(z,u,0,1)
            UU=k[:,None]*N0+dev.interpolate(z,u,0,2)
            UV=dev.interpolate(z,u,1,1)
            VV=dev.interpolate(z,u,2,0)
            shape=node_price(U,UV,VV,UU,V,J)
            N=np.cross(U,V);N/=np.linalg.norm(N,axis=1)[:,None]
            support=np.sum((X-.284*N)*N*np.array([1,1,.01]),axis=1)
            sn=np.zeros(len(u));sn[:]=-1
            maxs=np.array([*shape,np.max(2*np.linalg.norm(X,axis=1)),-np.min(support)])
            np.maximum(worst[:3],maxs[:3],out=worst[:3])
            if i==0 and zfrac<.3:worst[3]=maxs[3]
            worst[3]=max(worst[3],maxs[3])
    return worst.tolist()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    results=[]
    old=None
    for n,steps,nz in cfg["refinements"]:
        dev=AngularPosition(n,steps,nz,np.zeros(seam.NCONTROL))
        audit=np.asarray(dev.audit)
        item=dict(n=n,steps=steps,nz=nz,knot_worst=np.max(audit[:,1:],axis=0).tolist(),
                  independent_position_gram_focal_diameter_negative_support=off_grid(dev))
        if old is not None:
            item["two_resolutions_at_parents_angles"]=np.max(abs(dev.six[::n//len(old)]-old),axis=(0,2)).tolist()
        old=dev.six.copy();results.append(item)
        print(json.dumps(item),flush=True)
        if n==cfg["refinements"][-1][0]:
            np.savez_compressed(out/"angular-primitive-single-position-chiral-shoulder.npz",
                ell=np.linspace(0,seam.L,nz+1),u=dev.u,shared_deviation_jet=dev.rows,
                terminal_six=dev.six,terminal_frame=dev.frame,terminal_II=dev.II,
                terminal_radial=dev.rad(seam.L),control_coefficients=np.zeros(seam.NCONTROL))
        del dev
    (out/"angular-primitive-physical-shoulder-comparison.json").write_text(json.dumps(results,indent=2))


if __name__=="__main__":
    main()
