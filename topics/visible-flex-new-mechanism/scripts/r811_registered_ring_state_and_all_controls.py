"""R811. Paid positive length roots, inverse labels, and all derivatives of the finite position.

Direction batches keep only their genuinely active radial rows and control
coordinates. The undeformed original trial is accessible when the nonlinear
length branch does not exist on a candidate.
"""
from collections import OrderedDict

import numpy as np

import r775_true_annulus_data as native
import r805_complete_angular_position as position
import r811_eight_marked_length_roots as roots
import r811_full_original_material_ring_operands as operands
import r811_literal_periodic_displacement as literal
import r811_shifted_true_angular_displacements as transport


def narrow(q,d,half):
    if d!=5:return None
    b,a,c=position.split(q,d,half);n3,t3=position.sizes(3,half)
    p3=n3-position.old.EXTRA
    if np.any(b[p3:-position.old.EXTRA]) or np.any(c[t3:]):return None
    coarse=np.r_[b[:p3],b[-position.old.EXTRA:],a,c[:t3].ravel()]
    if not np.array_equal(position.extend(coarse,5,half),q):
        raise ArithmeticError('Wide-vector restriction is not the actual zero embedding.')
    return coarse


class Rings:
    def __init__(self,job):
        self.job,self.p=job,job.p
        self.grids={};self.shapes={};self.tables=OrderedDict()

    def info(self,phase,ref):
        if ref not in self.grids:
            self.grids[ref]=self.p.get('r811_full_native_material_mesh',[self.job.level,ref],
                                       lambda:literal.meshes(self.job.build,self.job.level,ref))
        grid=self.grids[ref];base=[phase,self.job.level,ref,self.job.array_id(grid['sigma'])]
        ident=tuple(base[:3])
        if ident not in self.shapes:
            self.shapes[ident]=self.p.get('r811_eight_marked_true_cutoff_fields',base,
                              lambda:roots.cuts(self.job.build,grid['sigma'],phase))
        return grid,base,self.shapes[ident]

    def key(self,phase,d,ref,q):
        return [phase,d,self.job.level,ref,self.job.array_id(q)]

    def row(self,phase,d,ref,q,ir):
        low=narrow(q,d,self.job.build.ring.length/2.)
        if low is not None:return self.row(phase,3,ref,low,ir)
        grid,_,shapes=self.info(phase,ref);e=grid['ell'][ir]
        key=self.key(phase,d,ref,q)+[float(e).hex()]
        name='r811_eight_roots_inverse_labels_and_true_nodal_positions'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        rawkind='r811_full_original_and_new_speeds_at_original_material_positions'
        if not self.p.filename(rawkind,key).is_file():
            data=operands.common(self.job,phase,d,ref,e,grid)
            raw=self.p.get(rawkind,key,lambda:operands.assemble(self.job,phase,d,ref,e,grid,q,data))
        else:raw=self.p.get(rawkind,key,None)
        marked='r811_original_component_length_branches'
        def solve():
            try:
                state=roots.solve_lengths(e,grid['sigma'],raw['raw_angular_velocity'],
                                          raw['raw_speed'],raw['source_minus_raw_speed'],shapes,
                                          e<=native.HC or e>=native.FREE)
                return dict(regular=True,state=state)
            except roots.BranchUnavailable as exc:
                return dict(regular=False,error=str(exc),true_ell=float(e),phase=float(phase),
                            q=self.job.array_id(q),smallest_speed=float(np.min(raw['raw_speed'])))
        result=self.p.get(marked,key,solve)
        if not result['regular']:
            return self.p.get(name,key,lambda:result)
        st=result['state']
        def actual():
            try:
                m=transport.physical(grid['sigma'],raw['raw_position'],st,shapes,
                                     raw['forced']|grid['hard_vertices'][ir])
                return dict(regular=True,measured=m)
            except roots.BranchUnavailable as exc:
                return dict(regular=False,error=str(exc),true_ell=float(e),phase=float(phase),
                            q=self.job.array_id(q),smallest_speed=float(np.min(st['v'])))
        return self.p.get(name,key,actual)

    def table(self,phase,d,ref,q):
        low=narrow(q,d,self.job.build.ring.length/2.)
        if low is not None:return self.table(phase,3,ref,low)
        key=self.key(phase,d,ref,q)
        mem=(phase,d,ref,key[-1]['sha256'])
        name='r811_true_periodic_tensor_quintic_position_and_all_nine_vertex_jets'
        if mem in self.tables:
            self.tables.move_to_end(mem);return self.tables[mem]
        grid,_,_=self.info(phase,ref)
        if self.p.filename(name,key).is_file():
            rec=self.p.get(name,key,None)
        else:
            dis=[];max_residual=0.;min_speed=np.inf
            for ir,e in enumerate(grid['ell']):
                v=self.row(phase,d,ref,q,ir)
                if not v['regular']:
                    fail=dict(regular=False,error=v['error'],ell=float(e),phase=float(phase),
                              smallest_speed=v['smallest_speed'])
                    rec=self.p.get(name,key,lambda:fail)
                    break
                dis.append(v['measured']['displacement'])
                st=self.p.get('r811_original_component_length_branches',key+[float(e).hex()],None)['state']
                max_residual=max(max_residual,max(abs(z['actual_signed_residual']) for z in st['receipts']))
                min_speed=min(min_speed,float(np.min(st['v'])))
            else:
                rec=self.p.get(name,key,lambda:dict(regular=True,coefficients=literal.table(grid,np.stack(dis)),
                         marked_max_abs_residual=max_residual,minimum_vertex_corrected_speed=min_speed))
        self.tables[mem]=rec
        while len(self.tables)>2:self.tables.popitem(last=False)
        return rec

    def direction_row(self,phase,d,ref,q,ir,first,stop):
        grid,_,shapes=self.info(phase,ref);e=grid['ell'][ir];s=grid['sigma']
        qkey=self.key(phase,d,ref,q)+[float(e).hex()]
        key=qkey+[first,stop];name='r811_full_implicit_marked_and_material_inverse_directions'
        if self.p.filename(name,key).is_file():return self.p.get(name,key,None)
        zero=lambda:dict(active=np.empty(0,dtype=np.int64),value=np.empty((len(s),3,0)))
        if grid['hard_vertices'][ir].all():return self.p.get(name,key,zero)
        # Linear raw position columns depend on labels and phase, never on q.
        bkey=[phase,d,self.job.level,ref,float(e).hex(),first,stop]
        nraw='r811_original_material_velocity_and_position_directions'
        if not self.p.filename(nraw,bkey).is_file():
            data=operands.common(self.job,phase,d,ref,e,grid)
            def base():
                z=operands.true_directions(self.job,phase,d,ref,e,grid,first,stop,data)
                active=np.flatnonzero(np.any(z!=0.,axis=(0,1,2)))
                return dict(active=active,value=z[...,active])
            old=self.p.get(nraw,bkey,base)
        else:old=self.p.get(nraw,bkey,None)
        if not len(old['active']):return self.p.get(name,key,zero)
        v=self.row(phase,d,ref,q,ir)
        if not v['regular']:raise roots.BranchUnavailable(v['error'])
        low=narrow(q,d,self.job.build.ring.length/2.)
        rootkey=qkey if low is None else self.key(phase,3,ref,low)+[float(e).hex()]
        st=self.p.get('r811_original_component_length_branches',rootkey,None)['state']
        def differentiated():
            P,V=old['value']
            out=transport.variations(s,shapes,st,v['measured'],P,V)
            out[grid['hard_vertices'][ir]]=0.
            mask=np.flatnonzero(np.any(out!=0.,axis=(0,1)))
            return dict(active=old['active'][mask],value=out[...,mask])
        return self.p.get(name,key,differentiated)

    def columns(self,phase,d,ref,q,first,stop,ell,sigma,second=True):
        """Only the radial vertex rows supporting these material points are opened.

        Boundary-gradient stencils at an interior vertex use both adjacent
        original knots, including if a requested point lies exactly on a knot.
        Restricting to one additional knot on either end keeps every one of
        those original derivative stencils intact on the queried cells.
        """
        grid,_,_=self.info(phase,ref);e=grid['ell'];s=grid['sigma']
        ix=np.clip(np.searchsorted(e,ell,side='right')-1,0,len(e)-2)
        lo=max(0,int(ix.min())-1);hi=min(len(e),int(ix.max())+3)
        # literal.derivative_triplet also accepts the four-endpoint
        # one-sided window needed at the physical boundary.
        if hi-lo<4:
            lo=max(0,min(lo,len(e)-4));hi=min(len(e),max(hi,lo+4))
        small={**grid,'ell':e[lo:hi],'hard_vertices':grid['hard_vertices'][lo:hi]}
        ck=self.key(phase,d,ref,q)+[lo,hi,first,stop]
        kind='r811_implicit_angular_columns_on_true_radial_stencil'
        if self.p.filename(kind,ck).is_file():
            tr=self.p.get(kind,ck,None)
        else:
            rows=[self.direction_row(phase,d,ref,q,i,first,stop) for i in range(lo,hi)]
            def bundle():
                active=np.unique(np.concatenate([z['active'] for z in rows]))
                if not len(active):return dict(active=active)
                f=np.zeros((len(rows),len(s),3,len(active)))
                for k,z in enumerate(rows):
                    if len(z['active']):f[k][:,:,np.searchsorted(active,z['active'])]=z['value']
                return dict(active=active,coefficients=literal.table(small,f))
            tr=self.p.get(kind,ck,bundle)
        active=tr['active']
        if not len(active):
            return np.zeros((6 if second else 3,len(ell),len(sigma),3,stop-first))
        arr=tr['coefficients']
        vals=literal.read(small,arr,ell,sigma,second)
        out=np.zeros((*vals.shape[:-1],stop-first));out[...,active]=vals
        return out

    def displacement(self,phase,d,ref,q,e,s,side,second=True):
        z=self.table(phase,d,ref,q)
        if not z['regular']:raise roots.BranchUnavailable(z['error'])
        grid=self.grids[ref];s=np.asarray(s)+(grid['half'] if side==-1 else 0.)
        F=literal.read(grid,z['coefficients'],e,s,second)
        if side==-1:F*=operands.AXES
        return F

    def raw_jets(self,phase,d,purpose,ref,q,second=True):
        spec,sample,extra=self.job.field(phase,d,purpose,ref);g=sample['source']
        x,tau=q[:-1],q[-1];fields=[]
        for side in (1,-1):
            v=position.evaluate(sample,spec,d,x,extra,side,second)
            if tau:
                v+=tau*self.displacement(phase,d,ref,x,g['ell'],g['sigma'],side,second)
            fields.append(v)
        return fields

    def jet_columns(self,phase,d,ref,q,sample,spec,extra,side,first,stop,second=True):
        p=len(q)-1;x,tau=q[:-1],q[-1];g=sample['source'];e=g['ell'];s=g['sigma']
        njet=6 if second else 3
        out=np.zeros((njet,len(e),len(s),3,stop-first))
        end=min(stop,p)
        if first<end:
            out[...,:end-first]=position.column_array(sample,spec,d,extra,side,first,end)[:njet]
            if tau:
                grid=self.info(phase,ref)[0];label=s+(grid['half'] if side==-1 else 0.)
                delta=self.columns(phase,d,ref,x,first,end,e,label,second)
                if side==-1:delta*=operands.AXES[None,None,None,:,None]
                out[...,:end-first]+=tau*delta
        if first<=p<stop:
            out[...,p-first]=self.displacement(phase,d,ref,x,e,s,side,second)
        return out
