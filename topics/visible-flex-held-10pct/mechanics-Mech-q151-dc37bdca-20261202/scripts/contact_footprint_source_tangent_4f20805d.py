"""Assemble the existing harmonic tangent and the compact basis's exact cross and self terms at the same deformed surface."""
from copy import copy
import numpy as np
from contact_parent_stream_rule_4f20805d import StreamedShell
from contact_material_shoulder_moments_4f20805d import ShoulderMomentTangent
from contact_grouped_material_tangent_4f20805d import checked_action


class FootprintStream(StreamedShell):
    def __init__(self,original,foot,local_map,old_map,coupling,record,*args):
        super().__init__(original,*args)
        self.foot,self.local_map,self.old_map,self.coupling=foot,local_map,old_map,coupling
        self.old_shift=old_map@coupling
        self.size=original.size+foot.size
        self.record=record
        self.calibrated=set()

    def local(self,i):
        chart,side,q,_=self.schedule[i]
        if self.foot.support_rows(chart,q,side):
            return self.foot.cartesian_columns(chart,q[:,None],self.u[None,:],side)
        return None

    def block(self,i):
        b,j=super().block(i)
        added=self.local(i)
        if added is None:
            added=np.broadcast_to(0.,(6,len(b.grid.q),len(self.u),3,self.foot.size))
        b.basis.extra=list(b.basis.extra)+list(np.moveaxis(added,-1,0))
        return b,j

    def tangent(self,x,W):
        from koiter_block_tangent_kernel_4f20805d import local_material_tangent,cartesian_tangent
        n,k=self.old.size,self.old_map.shape[1]
        if (not np.array_equal(W[:n,:k],self.old_map) or not np.array_equal(W[n:,k:],self.local_map)
                or np.any(W[n:,:k]) or not np.allclose(W[:n,k:],-self.old_shift,rtol=2.e-12,atol=2.e-13)):
            raise ValueError('Changed archived or added coordinate map')
        probe=np.cos(.713*np.arange(W.shape[1]))/np.sqrt(W.shape[1])
        direction=W@probe
        oldx,newx=x[:n],x[n:]
        cross=np.zeros((n,self.foot.size));reverse=np.zeros((self.foot.size,n))
        small=np.zeros((self.foot.size,self.foot.size));expected=np.zeros_like(x)
        seen=set()
        outer=self
        class CurrentBulk:
            def __getattr__(self,name):return getattr(outer,name)
            def explicit_block(self,i):
                b,j=super(FootprintStream,outer).block(i)
                b.size=n;added=outer.local(i)
                if added is not None:
                    old_jets=b.jets
                    shift=added@newx
                    b.jets=lambda coeff:old_jets(coeff)+shift
                if i in seen:return b,j
                seen.add(i)
                if added is None:
                    expected[:n]+=b.hessian_action(oldx)(direction[:n])
                    return b,j
                full=copy(b);full.size=len(x);full.basis=copy(b.basis)
                full.basis.extra=list(b.basis.extra)+list(np.moveaxis(added,-1,0))
                full.jets=lambda coeff: full.grid.y0+full.basis.apply(coeff)
                expected[:]+=full.hessian_action(x)(direction)
                L=local_material_tangent(b,oldx)
                nr,nt=L.shape[:2]
                F=added[1:].transpose(1,2,0,3,4).reshape(nr,nt,15,outer.foot.size)
                right=L@F;left=L.swapaxes(-1,-2)@F
                for c in np.flatnonzero(np.any(F!=0,axis=(0,1,2))):
                    cross[:,c]+=b.basis.adj(right[:,:,:,c].reshape(nr,nt,5,3).transpose(2,0,1,3))
                    reverse[c]+=b.basis.adj(left[:,:,:,c].reshape(nr,nt,5,3).transpose(2,0,1,3))
                small[:]+=F.reshape(-1,outer.foot.size).T@right.reshape(-1,outer.foot.size)
                return b,j
            def tangent(self,point,mapping):
                H=np.zeros((n,n));err=0.
                probe0=mapping@np.cos(.713*np.arange(mapping.shape[1]))/np.sqrt(mapping.shape[1])
                for i in range(len(outer.schedule)):
                    outer.guard();b,_=self.explicit_block(i)
                    tile=cartesian_tangent(b,point)
                    err=max(err,checked_action(tile@probe0,b.hessian_action(point)(probe0),'original bulk fallback on current field'))
                    H+=tile
                return mapping.T@H@mapping,err
        bulk=ShoulderMomentTangent(CurrentBulk(),self.record)
        bulk.calibrated=self.calibrated
        H0,err=bulk.tangent(oldx,self.old_map)
        if len(seen)!=len(self.schedule):raise ValueError('Missing original material tiles')
        left=self.old_map.T@cross@self.local_map
        right=self.local_map.T@reverse@self.old_map
        delta=H0@self.coupling
        low=self.local_map.T@small@self.local_map
        low-=self.coupling.T@left+right@self.coupling
        low+=self.coupling.T@delta
        H=np.block([[H0,left-delta],[right-self.coupling.T@H0,low]])
        new_err=checked_action(H@probe,W.T@expected,'current complete bulk and compact allowed tangent')
        self.record(dict(status='complete augmented tangent',source_tiles=len(seen),old_allowed=k,
                         added=self.foot.size,complete_allowed=len(H),whole_allowed_HVP_relative=new_err))
        return H,max(err,new_err)
