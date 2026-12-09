"""Move the outer side of an existing C2 weld and continue only its small donor displacement."""
import json
from pathlib import Path
import numpy as np
from r940_complete_the_larger_flat_polar_component_of_the_fixed_long_meridian_with_four_disjoint_cylindrical_ears import registered,donor,ear
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import Grid,FreeWorld,jvars,J,step,pack,unpack
from r940_continue_the_complete_flat_cap_world_with_local_periodic_physical_splines_and_the_analytic_full_tensor_derivative import Local
from r940_move_the_entire_developable_polar_component_and_the_outer_elliptic_annulus_at_one_fixed_metric import Released
from r940_local_elliptic_reflection_orbits_for_the_remaining_metric_defect import orbit_columns
from r940_align_two_different_complete_meridian_lengths_at_both_real_arclength_ends import physical_price

def compose(w,x,t):
    i,j=x.q[1:3];k,l=t.q[1:3];out=w.copy()
    out[:,1]=i[:,None]*w[:,1]+k[:,None]*w[:,2]
    out[:,2]=j[:,None]*w[:,1]+l[:,None]*w[:,2]
    for slot,ax,bx,at,bt in ((3,i,i,k,k),(4,i,j,k,l),(5,j,j,l,l)):
        out[:,slot]=(ax*bx)[:,None]*w[:,3]+(ax*bt+at*bx)[:,None]*w[:,4]+(at*bt)[:,None]*w[:,5]+x.q[slot][:,None]*w[:,1]+t.q[slot][:,None]*w[:,2]
    return out

def oldface(t,angle,L0,L1,H,shape):
    radius=.30+.05*L0+.95*L1-t
    X=radius*angle.cos();Z=radius*angle.sin();Y=J(np.full_like(t.v,H))
    dx,dy=ear(X,.41,*shape[:2]);dz,dz_y=ear(Z,.41,*shape[2:])
    return pack([X+dx,Y+dy+dz_y,Z+dz])

def full_points(s,u,physical,old,prev,front,k,frozen,L0,L1,oldcenters,checkpoint):
    if len(s)>512:
        return np.concatenate([full_points(s[i:i+512],u[i:i+512],physical,old,prev,front,k,frozen,L0,L1,oldcenters,checkpoint) for i in range(0,len(s),512)])
    g=Grid.__new__(Grid);g.A=physical;g.r,g.u=jvars(s,u);g.us=u[s<.95]
    if not len(g.us):raise ValueError('transport asks only for the exterior side of the old seam')
    g.base=physical.world(s,u);g.prepare(.95,.02);g.form(-1.6,-1.6)
    previous=FreeWorld(g,g.field(.32,.035),.95,old['world_knots'])
    local=Local(physical,s,u,prev['new_knots'],int(prev['angular_count']));local.base=previous.world(old['world'])
    body=Released(s,u,local.field(prev['new_world']),physical)
    body.columns.extend(front.local_columns(s,u,body.base,k,frozen,L0,L1))
    body.columns.extend(orbit_columns(s,u,oldcenters))
    return body.world(checkpoint['profile'],checkpoint['wide_world'])

class Transport:
    def __init__(self,G,A,checkpoint,oldcenters,k,L0,L1,parent):
        self.s=G.s;self.u=G.u;self.old=G.world(checkpoint['profile'],checkpoint['wide_world'])
        self.p=checkpoint['comparison'];self.c=checkpoint['radius_controls'];self.k=k;self.L0=L0;self.L1=L1;self.A=A
        self.H=A.H+checkpoint['wide_world'][0];self.shape=checkpoint['profile'];self.edge=.95*L1
        self.y,self.th=registered(self.s,self.u,k,self.p,L0,L1)
        self.flat=self.y.v>=self.edge;self.oldcenters=oldcenters;self.parent=parent;self.ck=checkpoint
    def outside(self,width):
        yy=self.y;ids=np.flatnonzero((yy.v>self.edge-width)&(~self.flat))
        S,U=jvars(self.s[ids],self.u[ids]);y=J.raw(tuple(z[ids] for z in yy.q));th=J.raw(tuple(z[ids] for z in self.th.q))
        h=self.edge-y;cut=step(y,self.edge-width,self.edge)
        ss=S+cut*(.95-h/self.L0-S);tt=U+cut*(th-U)
        if ss.v.max()>=.95:raise ArithmeticError('mapped exterior failed to approach the seam from below')
        physical,old,prev,front,frozen=self.parent
        re=full_points(ss.v,tt.v,physical,old,prev,front,self.k,frozen,self.L0,self.L1,self.oldcenters,self.ck)
        return ids,compose(re,ss,tt),y,th,cut
    def actual(self,cache,scale,depth):
        ids,base,y,th,cut=cache
        w=self.old.copy();h=self.edge-y;virtual=self.edge-h/(1+(h/depth)**2)**.5
        diff=donor(virtual,th,self.L1,self.H,self.shape*scale)-oldface(virtual,th,self.L0,self.L1,self.H,self.shape)
        w[ids]=base+pack([v*cut for v in unpack(diff)])
        yy=J.raw(tuple(z[self.flat] for z in self.y.q));angle=J.raw(tuple(z[self.flat] for z in self.th.q))
        w[self.flat]=donor(yy,angle,self.L1,self.H,self.shape*scale)
        return w
    def price(self,w):
        return physical_price(w,self.s,self.u,self.A,self.k,self.p,self.c)

def audit(G,bank,A,checkpoint,centers,k,L0,L1,out,parent):
    A.c=checkpoint['radius_controls']
    work=Transport(G,A,checkpoint,centers,k,L0,L1,parent);old=work.price(work.old).max(0)
    if abs(max(old[:2])-.21389787697960438)>3e-10:raise ValueError('initial tensor does not match the 329th world')
    cases=[]
    for width in (.24,.42,.67,1.05):
        cache=work.outside(width)
        for scale in (1.,.90,.75,1.1):
            for depth in (.025,.065,.12):
                w=work.actual(cache,scale,depth)
                v=work.price(w);worst=v.max(0)
                score=10*max(0.,max(worst[2:5])-.9995,worst[5]+.025)+max(worst[:2])
                cases.append(dict(width=width,depth=depth,scale=scale,score=score,maxima=worst.tolist(),flat=float(abs(v[work.flat,:2]).max())))
        print('TRANSPORTED_FLAT_WELD_BANK',width,min(cases,key=lambda d:d['score']),flush=True)
    valid=[d for d in cases if max(d['maxima'][2:5])<.9995 and d['maxima'][5]<-.025 and d['flat']<5e-12]
    d=min(valid or cases,key=lambda x:(x['score'],abs(x['scale']-1.)))
    instance=dict(width=d['width'],depth=d['depth'],scale=d['scale'],shape=checkpoint['profile'],L0=L0,L1=L1,height=work.H)
    np.savez_compressed(out/'actual-transported-whole-flat-component.npz',**instance)
    independent=bank(245,253,.535);independent.columns.extend(orbit_columns(independent.s,independent.u,centers))
    grid=Transport(independent,A,checkpoint,centers,k,L0,L1,parent)
    field=grid.actual(grid.outside(d['width']),d['scale'],d['depth']);v=grid.price(field)
    report=dict(feasible=len(valid),selected=d,independent=v.max(0).tolist(),whole_flat=float(abs(v[grid.flat,:2]).max()),worst_points=np.c_[grid.s[np.argmax(v,axis=0)],grid.u[np.argmax(v,axis=0)]].tolist())
    print('INDEPENDENT_TRANSPORTED_COMPLETE_POLAR_REGION',json.dumps(report),flush=True)
    Path(out/'actual-transported-component-prices.json').write_text(json.dumps(dict(cases=cases,report=report)))
