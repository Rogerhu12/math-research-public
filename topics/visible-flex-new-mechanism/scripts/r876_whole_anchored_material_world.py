"""A whole-domain signed offset from a retained physical shell to a new positive clock."""
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid,plain
from r862_single_synchronized_world_tensor import at
from r862_full_true_material_cartesian_and_synchronization import labels
from r862_two_real_signed_worlds_at_the_original_material_labels import primitive,raw,target,evaluate_table
from r876_positive_C2_speed_and_C3_Cartesian_preparation import Preparation,payload,restored,REAL


def controls_digest(rows):
    import hashlib
    result=[]
    for row in rows:
        t=np.ascontiguousarray(row['t'])
        c=np.ascontiguousarray(row['coeff'])
        def identity(x):
            return dict(size=x.nbytes,shape=list(x.shape),dtype=x.dtype.str,
                        sha256=hashlib.sha256(x.tobytes()).hexdigest())
        if t.ndim!=1 or c.ndim!=4 or c.shape[:2]!=(3,len(t)) or c.shape[-1]!=3 or row['factor'] not in (-1,1):
            raise ValueError('invalid actual parent correction table')
        if not (np.all(c[:,0]==0) and np.all(c[:,-1]==0)):
            raise ValueError('parent correction does not preserve both hard boundary traces')
        result.append(dict(t=identity(t),coeff=identity(c),factor=int(row['factor']),evaluation=row.get('evaluation','r862')))
    return result


class World:
    """Use one explicit center, full signed parent tables, and unchanged raw material on all labels."""
    def __init__(self,book,raw_world,anchor,old_tables,physical_parent,paid_fields=None):
        # raw_world is the original stage World with its already paid W/geometry datum access.
        self.source=raw_world;self.book=book
        self.anchor=np.asarray(anchor,float)
        self.parent_tables=list(old_tables)
        self.ownership=physical_parent;self.paid_fields={} if paid_fields is None else dict(paid_fields)
        self.tags=labels(self.stage)
        if self.anchor.shape!=(len(self.tags),):
            raise ValueError('center has different actual Cartesian and design controls')
        self.anchor_id=aid(self.anchor)
        pins=controls_digest(self.parent_tables)
        for row in self.parent_tables:
            k=row['t'];c=row['coeff']
            if k[0]!=0 or k[-1]!=1 or not np.any(k==self.cut) or np.any(c[:,k>=self.cut]!=0):
                raise ValueError('inherited represented surface changes the protected deep tail')
        self.offset_id=[physical_parent,self.anchor_id,pins]
        self.key=[raw_world.key[0],'r876_positive_clock_same_complete_world',raw_world.key,self.offset_id]
        self._prep={};self._anchor_f={};self._control={}

    def __getattr__(self,key):return getattr(self.source,key)

    def prepare(self,q):
        q=np.asarray(q,float);key=aid(q);ident=key['sha256']
        if ident not in self._prep:
            def make():
                qq=np.asarray(q,dtype=REAL)
                # The three physical input jets are evaluated from the same exact affine
                # basis as the raw field, directly at their registered finite angles.
                three=raw(self.chart_base,qq,qq,REAL(1),[0,1,3]).lo
                m,_,md=target(self.chart_base,qq,qq,REAL(1))
                mr,_,_=target(self.quad_base,qq,qq,REAL(1))
                ell=primitive(self,mr).lo
                prepared=Preparation(self.t,self.read_t,three,m.lo,md.lo,ell,self.cut)
                return dict(data=payload(prepared),controls=prepared.state())
            obj=self.book.unit('r876_entire_cartesian_septic_and_true_regular_clock',[self.key,key],make)
            if len(self._prep)>=3:
                oldest=next(iter(self._prep));self._prep.pop(oldest);self._control.pop(oldest)
            self._prep[ident]=restored(obj['data']);self._control[ident]=obj['controls']
        return self._prep[ident],self._control[ident]

    def state(self,q):return self.prepare(q)[1]

    def exported_controls(self,q):
        if aid(q)==self.anchor_id:return list(self.parent_tables)
        c=self.state(q);a=self.state(self.anchor)
        # Combine only the two tables on this exact same knot/frequency layout.
        # Separate inherited tables retain their own knot sequences and stored signs.
        if not np.array_equal(c['control_t'],a['control_t']) or c['coeff'].shape!=a['coeff'].shape:
            raise ValueError('incompatible new and center correction tables')
        return [*self.parent_tables,dict(t=c['control_t'],coeff=c['coeff']-a['coeff'],factor=1,evaluation='r876')]

    def anchor_field(self,grid):
        gridkey=[aid(grid.t),aid(grid.phi)]
        name=plain(gridkey)
        if name in self._anchor_f:return self._anchor_f[name]
        if name in self.paid_fields:
            field=self.paid_fields[name]
            if field['q']!=self.anchor_id or field['t']!=gridkey[0] or field['phi']!=gridkey[1] or field['physical_parent']!=self.ownership:
                raise ValueError('different recorded full physical anchor at these material labels')
            value={k:field['value'][k] for k in ('physical','m','D')}
            if value['physical'].shape!=(7,len(grid.t),len(grid.phi),3):raise ValueError('incomplete paid baseline jets')
            self._anchor_f[name]=value
            return value
        def make():
            F,m,D,_=grid.raw(self.anchor)
            F=F.copy()
            for z in self.parent_tables:
                if z.get('evaluation')=='r876':
                    F+=z['factor']*np.asarray(evaluate_table(z['t'],z['coeff'],grid),float)
                else:
                    F+=z['factor']*at(z['t'],z['coeff'],grid.t[:,None],grid.phi[None,:])
            return dict(physical=F,m=m,D=D)
        value=self.book.unit('r876_read_full_physical_anchor_on_actual_material_labels',
                             [self.offset_id,self.source.key,gridkey],make)
        self._anchor_f[name]=value
        return value

    def relative_field(self,q,grid):
        # Fixed inherited tables cancel in the whole physical neighborhood, preserving the
        # exact relative field even if their coefficients greatly exceed the new increment.
        base=self.anchor_field(grid)
        q=np.asarray(q,float);st=self.state(q)
        if aid(q)==self.anchor_id:
            return dict(**base,chart=st['branch'],absolute_source_W_error=grid.material_source_error(q))
        d=np.asarray(q,dtype=REAL)-np.asarray(self.anchor,dtype=REAL)
        change=np.zeros_like(base['physical'],dtype=REAL)
        for i in np.flatnonzero(d[:-2*(self.stage['design']+1)]):
            change+=d[i]*grid.linear(self.tags[i])
        a=self.state(self.anchor)
        delta=evaluate_table(self.t,st['coeff']-a['coeff'],grid)
        m,D,unused=target(grid,q,q,REAL(1))
        return dict(physical=np.asarray(np.asarray(base['physical'],dtype=REAL)+change+delta,float),
                    m=np.asarray(m.lo,float),D=np.asarray(D.lo,float),
                    chart=st['branch'],absolute_source_W_error=grid.material_source_error(q))

    def field(self,q,grid):
        key=[self.key,aid(grid.t),aid(grid.phi),aid(q)]
        return self.book.unit('r876_new_complete_single_material_position_and_all_jets',key,
                              lambda:self.relative_field(q,grid))

    def correction_derivative(self,q,v):
        key=[self.key,aid(q),aid(v)]
        def make():
            qp=np.asarray(q,dtype=REAL);v=np.asarray(v,dtype=REAL)
            prep,_=self.prepare(q)
            G=self.chart_base;Q=self.quad_base
            dF=np.zeros_like(G.base[[0,1,3]],dtype=REAL)
            nd=self.stage['design']+1
            for i in np.flatnonzero(v[:-2*nd]):
                dF+=v[i]*G.linear(self.tags[i])[[0,1,3]]
            vp=v[-2*nd:-nd]
            m,_,md=target(G,qp,qp,REAL(1))
            lm=np.asarray(G.dt,dtype=REAL)@vp
            dm=m.lo*lm
            dmd=md.lo*lm+m.lo*(np.asarray(G.dlog,dtype=REAL)@vp)
            mr,_,_=target(Q,qp,qp,REAL(1))
            dmr=mr.lo*(np.asarray(Q.dt,dtype=REAL)@vp)
            zv=np.zeros_like(dmr)
            dell=primitive(self,SimpleNamespace(lo=zv,hi=zv,d=dmr)).d
            return prep.derivative(dF,dm,dmd,dell)
        return self.book.unit('r876_entire_implicit_clock_direction',key,make)
