"""True R827 material inputs, actual weighted closure, and one literal whole-ring polynomial."""
import numpy as np

import r811_full_original_material_ring_operands as operands
import r811_literal_periodic_displacement as tensor
import r821_closed_rings_on_the_original_two_material_halves as parent
import r821_periodic_tensor_primitives_and_all_position_jets as primitive
import r827_fixed_source_speed_and_actual_root_columns as speed


class Names:
    """Keep the frozen parent namespace intact while reusing its integration code for the child."""
    def __init__(self,paid):
        self.paid=paid

    def __getattr__(self,name):return getattr(self.paid,name)

    @staticmethod
    def named(kind):
        return 'r827_'+kind[5:] if kind.startswith('r821_') else kind

    def filename(self,kind,key):return self.paid.filename(self.named(kind),key)

    def get(self,kind,key,compute):return self.paid.get(self.named(kind),key,compute)


class ParentView:
    def __init__(self,material):
        self.original=material
        for name in ('p','raw','level','build','array_id','half'):
            setattr(self,name,getattr(material,name))

    def parts(self,d,q):return self.original.rings.split(d,q)

    def on_true_point_set(self,ph,d,ref,q,sm,spec,ex,side,second):
        return self.original.rings.position(ph,d,ref,q,sm,spec,ex,side,second)

    def direction_set(self,ph,d,ref,q,sm,spec,ex,side,i,j,second):
        return self.original.rings.columns(ph,d,ref,q,sm,spec,ex,side,i,j,second)


class Rings(parent.Rings):
    def __init__(self,material):
        super().__init__(ParentView(material));self.p=Names(material.p)

    def grid(self,ref):
        if ref not in self.meshes:
            old=self.parent.original.rings.grid(ref)
            def build():
                e=tensor.merge_labels([0.,.045,.050,speed.FOOT,speed.CENTRAL_LEFT,.053,
                                       speed.CENTRAL_RIGHT,speed.END,old['ell'][-1]],old['ell'])
                hard=np.broadcast_to(((e<=speed.FOOT)|(e>=speed.END))[:,None],
                                     (len(e),len(old['sigma']))).copy()
                return dict(**{**old,'ell':e,'hard_vertices':hard})
            self.meshes[ref]=self.p.get('r827_weighted_correction_complete_material_grid',[self.level,ref],build)
        return self.meshes[ref]

    def split(self,d,q):
        q=np.asarray(q,float)
        if q.ndim!=1 or not len(q) or not np.isfinite(q).all():raise ValueError('Finite original and one new speed coordinate required.')
        b=q[:-1];self.parent.parts(d,b)
        return b,q[-1:]

    def fixed(self,ph,d,ref,ir):
        g=self.grid(ref);e=float(g['ell'][ir]);s=g['sigma']
        key=[ph,self.level,e.hex(),self.parent.array_id(s)]
        kind='r827_original_fixed_material_speed_and_reference_entrance'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        u,ix,pos=operands.folded(g)
        row=operands.material_row(self.raw,ph,d,ref,e,u)
        def exact():
            sg=row['source']
            v=sg['ref'][2,0,ix].copy()
            v[~pos]*=np.array([1.,-1.,-1.])
            return speed.reference_operand(e,sg['h'][0,ix],v,row['reference_square_gap'][ix])
        return self.p.get(kind,key,exact)

    def row(self,ph,d,ref,q,ir):
        b,x=self.split(d,q);g=self.grid(ref);e=float(g['ell'][ir])
        key=self.key(ph,d,ref,q)+[e.hex()];kind='r827_positive_speed_true_weighted_period'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        fixed=self.fixed(ph,d,ref,ir)
        v=self.velocity(ph,d,ref,b,ir)
        def make():
            try:
                z=speed.input_data(g['sigma'],v,x[0],fixed)
                return dict(regular=True,data=z,root=speed.solve(z),true_parent_seam_velocity=v[-1]-v[0])
            except speed.ClosureUnavailable as exc:
                return dict(regular=False,error=str(exc),physical_ell=e,full_q=self.parent.array_id(q))
        return self.p.get(kind,key,make)

    def values(self,ph,d,ref,q,ir,cols):
        b,x=self.split(d,q);g=self.grid(ref);n=len(g['sigma'])
        if g['hard_vertices'][ir].all() or (x[0]==0. and
                                            (cols is None or cols[1]<=len(b))):
            return np.zeros((n,3) if cols is None else (n,3,cols[1]-cols[0]))
        rec=self.row(ph,d,ref,q,ir)
        if not rec['regular']:raise speed.ClosureUnavailable(rec['error'])
        if cols is None:return rec['root']['E']
        lo,hi=cols;key=self.key(ph,d,ref,q)+[float(g['ell'][ir]).hex(),lo,hi]
        kind='r827_compensated_every_old_and_target_speed_actual_direction'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)['E']
        dp=np.zeros((n,3,hi-lo));dt=np.zeros(hi-lo)
        if x[0]!=0. and lo<len(b):
            end=min(hi,len(b));dp[:,:,:end-lo]=self.velocity_columns(ph,d,ref,b,ir,lo,end)
        if lo<=len(b)<hi:dt[len(b)-lo]=1.
        return self.p.get(kind,key,lambda:speed.columns(rec['data'],rec['root'],dp,dt))['E']
