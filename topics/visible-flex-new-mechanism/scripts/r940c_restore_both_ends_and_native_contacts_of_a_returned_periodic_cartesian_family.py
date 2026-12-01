"""Restore the chosen C180 surface and carry each measured contact at its original material label and physical phase."""
from fractions import Fraction
import json
from pathlib import Path
import numpy as np
from r940c_the_returned_material_winding_and_the_carried_native_spatial_contacts import (
    ID, Received, Rule, receive_final, marked_positions_and_jets, keys, label, spectra, geometry)
from r940c_measured_closed_ring_requests_for_a_periodic_bend_and_a_common_spatial_field import reconstruct
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import chart


def saved(donor, prior):
    f=next(Path(donor).rglob('periodic-chord-and-xyz.npz'))
    st=json.loads(f.with_name('summary.json').read_text())
    if not st.get('complete') or st['fixed_metric']!=ID or st['physical_parent_count']!=25:
        raise ValueError('expected the completed C180 decision after the actual C25 reference')
    raw,arrays=receive_final(prior)
    original=Received(raw,arrays)
    unique={}
    for kind in ('independent','wide_actual','image_actual'):
        r=st.get(kind)
        if r is None:continue
        i=int(r['index'])
        if i in unique:unique[i]['roles'].append(kind);continue
        unique[i]=dict(roles=[kind],candidate=r,index=i,
             inherited_accepted=any(int(a['index'])==i for a in st['accepted']))
    if not unique:raise ValueError('no completed physical candidate was saved in the C180 return')
    with np.load(f,allow_pickle=False) as z:
        for b in unique.values():
            rec=b['candidate']
            b['q']=np.asarray(z[rec['spatial_array']],float).reshape(60,3).copy()
            b['op'],b['model']=reconstruct(rec['field'])
    return original,st,list(unique.values())


def turn(x):
    return (float(x)+np.pi)%(2*np.pi)-np.pi


class Carried:
    """The actual native angular material coordinate is the storage angle minus the registered angular shift."""
    def __init__(self, received, branch):
        self.original=received;self.op=branch['op'];self.model=branch['model']
        bag={}
        def add(phase,labels,pairs=()):
            key=Fraction(phase)
            tags,edges=bag.setdefault(key,({},set()))
            def put(p):
                n,r,a=keys(p)
                item=(str(n),float(r),turn(float(a)-2*np.pi*float(key)*(1+received.winding)))
                if item not in tags:tags[item]=len(tags)
                return tags[item]
            for p in labels:put(p)
            for a,b in pairs:
                i,j=put(a),put(b)
                if i!=j:edges.add((i,j))
        for rule,m,c,a,b,sign,phase_id in received.rows:
            n,k,offset,steps=rule
            for j in range(0,k,k//steps):
                add(Fraction(j,k),(m,c,a,b),[(a,b)] if j==phase_id else ())
        reads=branch['candidate']['measurement']
        def from_measurement(x):
            for row in x['grid_rows']:
                for t in row['phases']:
                    p=t['pair']
                    add(Fraction(int(t['j']),int(t['angles'])),(t['eta_label'],t['curvature_label']),
                        [(p['source'],p['target'])])
        from_measurement(reads)
        self.groups=[]
        for ph,(tags,pairs) in sorted(bag.items()):
            t=2*np.pi*float(ph);items=list(tags);names=np.array([v[0] for v in items])
            coords=np.array([v[1:] for v in items])
            ref=marked_positions_and_jets(names,coords);S=chart(received.world.mer,names,coords)
            R,b=received.op.pose(t);y=ref@R.T;y[:,0]+=b
            if self.op is not None:y=self.op.world(y,t)
            B=self.model.columns(self.model.fields(S),t)
            g=ref[:,1:3]@ref[:,1:3].swapaxes(1,2)
            ix=np.array(sorted(pairs),int).reshape(-1,2)
            self.groups.append((float(t),items,y,g,ref,B,ix))
        self.prior_diameter=reads['union']['D']
        self.prior_diameter_labels=[keys(p) for p in reads['pooled_diameter_labels']]
        # A diameter label may have been transferred across a stored rule; read the
        # two actual Cartesian points at beta=0 directly even when radius/angle is off-grid.
        tags=self.prior_diameter_labels
        names=np.array([str(v[0]) for v in tags]);coords=np.array([v[1:] for v in tags],float)
        self.dref=marked_positions_and_jets(names,coords)
        self.ds=chart(received.world.mer,names,coords)
        r,b=received.op.pose(0.)
        self.dx=self.dref@r.T;self.dx[:,0]+=b
        self.db=self.model.columns(self.model.fields(self.ds),0.)
    def diameter(self,q):
        y=self.dx[:,0]+self.db[:,0]@q
        return float(np.linalg.norm(y[0]-y[1]))
    def measure(self,q,D):
        rows=[];worst=[0.,0.,-np.inf]
        for t,items,y,g,ref,B,ix in self.groups:
            Z=y+B@q
            E,K,_,_,N=spectra(Z,g)
            eta=np.max(abs(E),axis=1);curv=.1*D*np.max(abs(K),axis=1)
            i=int(eta.argmax());j=int(curv.argmax());pair=None;ball=None
            if len(ix):
                h=Z[ix[:,1],0]-Z[ix[:,0],0]
                proj=np.maximum(abs(np.einsum('ij,ij->i',N[ix[:,0]],h)),abs(np.einsum('ij,ij->i',N[ix[:,1]],h)))
                defect=.2*D*proj-np.einsum('ij,ij->i',h,h);k=int(np.argmax(defect))
                ball=float(defect[k]);pair=[items[ix[k,0]],items[ix[k,1]]]
                worst[2]=max(worst[2],ball)
            worst[0]=max(worst[0],float(eta[i]));worst[1]=max(worst[1],float(curv[j]))
            rows.append(dict(beta=t,eta=float(eta[i]),eta_material=items[i],curvature=float(curv[j]),
                            curvature_material=items[j],ball=ball,material_pair=pair))
        return dict(eta=worst[0],curvature=worst[1],ball=worst[2] if np.isfinite(worst[2]) else None,rows=rows)
    def observations(self,q):
        return [(y+B@q,g,ref,B,ij) for t,items,y,g,ref,B,ij in self.groups]


def current_training(rule, carried, q, D):
    op,model=carried.op,carried.model
    d=rule.d;ids=rule.indices;P=rule.parent
    records=carried.observations(q);selected=[];packets=[]
    for j in rule.times:
        t=2*np.pi*j/d.angles
        raw=P.coords(d,ids,j)
        ref=d.reference[raw];g=d.target(ids,(1+P.winding)*j,False)
        Z=rule.read(ids,j,op,model,q);E,K,_,_,_=spectra(Z,g)
        e=np.max(abs(E),axis=1);k=.1*D*np.max(abs(K),axis=1)
        _,pairs=geometry(d,Z,D)
        sites=[*rule.old_pairs]
        from r940c_continue_the_actual_strong_force_return_with_timed_cartesian_hermite_corrections import site
        for p in pairs:sites.append((site(d.names,d.material,p['source']),site(d.names,d.material,p['target']),int(p['sign'])))
        edges=np.array([(a,b) for a,b,s in sites],int).reshape(-1,2)
        chosen=np.unique(np.r_[rule.anchor,edges.ravel(),np.linspace(0,len(ids)-1,32,dtype=int),e.argsort()[-13:],k.argsort()[-13:]])
        B=model.columns(model.fields(d.sphere[raw[chosen]]),t)
        records.append((Z[chosen],g[chosen],ref[chosen],B,np.searchsorted(chosen,edges)))
        selected.append(dict(beta=t,labels=[label(d,int(chosen[np.argmax(e[chosen])])),label(d,int(chosen[np.argmax(k[chosen])]))],
                             points=len(chosen),eta=e.max(),curvature=k.max()))
        if j:
            ix=rule.sub;key=raw[ix]
            X=rule.read(key,0,op,model,q)[:,0]
            b0=model.columns(model.fields(d.sphere[key]),0.)[:,0]
            b1=model.columns(model.fields(d.sphere[key]),t)[:,0]
            packets.append((t,X,Z[ix,0],b0,b1))
    all0=[]
    for i in range(0,d.n,1500):
        V=model.columns(model.fields(d.sphere[i:i+1500]),0.)
        all0.append(V[:,0])
    all0.append(carried.db[:,0])
    return records,packets,np.concatenate(all0),selected
