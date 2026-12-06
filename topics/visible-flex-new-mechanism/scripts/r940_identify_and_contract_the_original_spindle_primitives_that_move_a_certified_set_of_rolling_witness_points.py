"""Modify the original primitives at the physical stage selected by the finite position witnesses."""
from pathlib import Path
import numpy as np
import r940_replay_the_joint_endpoint_rotations_translations_and_dilations_on_the_complete_material_spindle_movie as movie
import r940_bound_the_complete_polar_of_the_four_spindle_point_sets_and_certify_which_upstream_graphs_vanish_on_their_coordinate_balls as polar
import r940_trace_the_sixteen_unmoved_terminal_and_middle_spindle_witness_points_to_their_original_physical_and_material_source_layers as history
import r939_repair_overlapping_clusters_of_both_signed_normal_curvatures_on_the_actual_middle_spindles_and_their_eight_registered_layouts as fields
import r940_recover_the_incident_surface_jet_of_a_verified_parameter_independent_spindle_ambient_block_by_three_affine_test_planes as ambient

core=movie.full.base.core


def map_nodes(whole,j):
    early=whole.parent.parent.parent.parent
    chain=history.make_nodes(early)
    module=('r940_restore_the_complete_moving_spindle_with_all_the_flattened_focal_contact_and_area_changes_on_its_three_new_physical_frames'
            if j==8 else 'r940_recover_the_entire_moving_spindle_after_the_signed_curvature_corrections_on_the_two_contact_passing_middle_frames')
    target=next(k for k,n in enumerate(chain) if type(n).__module__==module)
    if target!=(6 if j==8 else 7):raise ArithmeticError('The actual physical source depth differs from its registered ancestry')
    return early,chain,target


class Suffix(ambient.AmbientBlock):
    """Supply the full incident jet at the original input to one earlier physical stage."""
    def __init__(self,outer,target,t):
        self.outer=outer;self.source=target.parent;self.time=t
        self.name='complete_physical_suffix_from_'+type(target).__module__

    def apply_with_coordinates(self,W,N,q):
        old=self.source.__dict__.get('eval')
        calls=[]
        def supplied(t,x,u,second=True):
            if t!=self.time or not np.array_equal(x,q[:,0]) or not np.array_equal(u,q[:,1]):
                raise ArithmeticError('A retained spatial suffix requested a different material coordinate')
            F,_,_=core.area.forms(W,N);F.update(frame=F['T'],I=F['G']);calls.append(len(x))
            return F
        self.source.eval=supplied
        try:
            f=self.outer.eval(self.time,q[:,0],q[:,1],True)
            if calls!=[len(q)]:raise ArithmeticError(('Unexpected physical suffix source calls',calls))
            return core.pack(f),f['N']
        finally:
            if old is None:del self.source.eval
            else:self.source.eval=old

    def apply(self,W):
        a=np.cross(W[1],W[2]);a/=np.linalg.norm(a,axis=1)[:,None]
        q=np.broadcast_to([.41379,1.21832],(len(a),2))
        return self.apply_with_coordinates(W,a,q)[0]


def raw_field(F,names):
    while id(F) not in names:
        if not hasattr(F,'original'):raise ArithmeticError(('An averaged primitive has no original field',type(F).__name__))
        F=F.original
    return names[id(F)]


class OriginalControls:
    def __init__(self,node,j,t,W,N,cap=16):
        self.node=node;self.j=j;self.t=t;self.saved=node.weights
        self.names={}
        for k,stage in enumerate(st for st in node.stages if st[0]==j):
            for i,f in enumerate(stage[1]):self.names[id(f)]=(k,i)
        rows=self.saved(t);influence={}
        self.audit=[]
        for fs,owner,coeff in rows:
            group_ids={}
            for i,(f,c) in enumerate(zip(fs,coeff,strict=True)):
                name=raw_field(f,self.names);group_ids[i]=name
                if not c:continue
                # Use the exact same active-region guard as the physical map.
                group=np.flatnonzero(owner==owner[i]);ids=fields.active(fs[group[0]],W[0])
                if not len(ids):continue
                val,gr,hs=f.read(W[0,ids],2)
                size=abs(c)*(np.abs(val)+.004*np.linalg.norm(gr,axis=1)+.004**2*np.linalg.norm(hs,axis=(1,2)))
                importance=float(np.max(size,initial=0))
                if importance:influence[name]=max(importance,influence.get(name,0.))
            W,N=fields.apply(W,N,fs,owner,coeff)
        self.keys=sorted(influence,key=lambda x:-influence[x])[:cap]
        self.audit=[dict(original_stage=k,original_primitive=i,witness_effect=influence[k,i]) for k,i in self.keys]
        self.coeff=np.ones(len(self.keys));self.active=dict(zip(self.keys,range(len(self.keys))))
        self.previous_instance=node.__dict__.get('weights')
        def use(now):
            ans=[]
            for ff,own,co in self.saved(now):
                scale=np.ones(len(co))
                for i,f in enumerate(ff):
                    while hasattr(f,'original') and id(f) not in self.names:f=f.original
                    key=self.names.get(id(f))
                    if key in self.active:scale[i]=self.coeff[self.active[key]]
                ans.append((ff,own,co*scale))
            return ans
        node.weights=use

    def set(self,factors):
        f=np.asarray(factors)
        if f.shape!=self.coeff.shape or f.min(initial=0)<0 or f.max(initial=1)>1:
            raise ValueError('An attenuation exceeds its global positive-speed certificate')
        self.coeff=f.copy()

    def close(self):
        if self.previous_instance is None:del self.node.weights
        else:self.node.weights=self.previous_instance


def source_jet(node,t,uv,known=None):
    known={} if known is None else known
    n=len(uv);W=np.empty((6,n,3));N=np.empty((n,3));fresh=[]
    for i,q in enumerate(uv):
        data=known.get(tuple(q))
        if data is None:fresh.append(i)
        else:W[:,i],N[i]=data
    for i in range(0,len(fresh),384):
        ids=np.asarray(fresh[i:i+384]);s=uv[ids];f=node.eval(t,s[:,0],s[:,1],True)
        W[:,ids]=core.pack(f);N[ids]=f['N']
    return W,N,len(fresh)


def evaluate(suffix,W,N,uv,batch=600):
    out=np.empty_like(W);nn=np.empty_like(N)
    for i in range(0,len(uv),batch):
        sl=slice(i,i+batch)
        out[:,sl],nn[sl]=suffix.apply_with_coordinates(W[:,sl],N[sl],uv[sl])
    values,_,_=core.area.forms(out,nn)
    return out,values['N'],values['K']


def tensor(W,G):
    P=np.linalg.solve(np.linalg.cholesky(G),W[1:3].transpose(1,0,2))
    return np.linalg.eigvalsh(P@P.transpose(0,2,1))-1.


def site_values(W,N,cases,masks):
    rows=[];all_chords=[]
    for c,indices in zip(cases,masks,strict=True):
        P=W[0,indices].copy();normal=N[indices].copy()
        for i,description in enumerate(c['source_and_targets']):
            if description['reflected']:P[i,2]*=-1;normal[i,2]*=-1
        d=P[1:]-P[0];den=np.einsum('ij,ij->i',d,d)
        u=np.array([2*(normal[0]@d.T)/den,-2*np.einsum('ij,ij->i',normal[1:],d)/den])
        all_chords.append(u.ravel())
    return np.concatenate(all_chords)


def exact_values(W,cases,masks):
    return history.exact_stage(W[0],cases,masks)


def source_hit(W,N,node,j,t,selected):
    """Points outside all actually altered supports have their old complete two-jet at every later stage."""
    lookup={}
    for k,r in enumerate(st for st in node.stages if st[0]==j):
        for i,f in enumerate(r[1]):lookup[id(f)]=(k,i)
    changed=np.zeros(len(N),bool)
    for fs,owner,co in node.weights(t):
        for k in np.unique(owner):
            ids=np.flatnonzero(owner==k)
            if any(co[i]!=0 and raw_field(fs[i],lookup) in selected for i in ids):
                changed[fields.active(fs[ids[0]],W[0])]=True
        W,N=fields.apply(W,N,fs,owner,co)
    return np.flatnonzero(changed)
