"""Evaluate two independently computed full-field Newton displacements on the same marked closed world."""
import json
from pathlib import Path
import numpy as np
from canonical_joint_normal import (CanonicalWorld,Station,GeometryConstraints,material,at_coeff,E,SH,
                       invariants,report,moment,K,unit_hodge,scale_at,character_price,signed,price_all)
from mode_quotient import FREQUENCIES


def main():
    previous=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    selected=json.loads(Path('canonical_world_selection.json').read_text())['source']
    world=CanonicalWorld(previous,selected);cap=world.cap*world.lam
    def chart(t,z):
        return z,np.broadcast_to(np.eye(2),(len(z),2,2))
    d=np.load(previous/'complete-simultaneous-density-normal-world-steps.npz')
    if str(d['source'])!=world.source:raise ArithmeticError('world/source mismatch')
    knots=d['time'];directions=d['coeff'];old3=np.array([np.flatnonzero((K==x).all(1)|(K==-np.asarray(x)).all(1))[0] for x in FREQUENCIES])
    if directions.shape!=(2,len(knots),*SH,3):raise ArithmeticError('missing full physical field')
    times=np.unique(np.r_[knots,(np.arange(37)+.137)/37,[.096,.098,.101,.806,.81,.814]])
    material_sites=material((43,53),.721)
    samples=material((75,87),.483);hshape=(77,89);hgrid=material(hshape,0.)
    steps=[(0,0.)]+[(j,s) for j in range(2) for s in (1/128,1/32,1/8,.5,1.)]
    n=len(steps);grams=[[] for _ in steps];geometry=[[] for _ in steps];periods=[[] for _ in steps]
    char=[[] for _ in steps];edges=[[] for _ in steps]
    for ti,t in enumerate(times):
        st=Station(world,t);q,J=chart(t,material_sites);end=t in (0.,1.)
        mark=chart(t,world.labels)[0] if end else np.empty((0,2))
        z=np.vstack([q,samples,hgrid,mark]);X=world.jets(t,z);model=E.Basis(z,*SH,2)
        cs=[at_coeff(t,knots,dir) for dir in directions];vs=[model.jets(c) for c in cs]
        a=len(q);b=a+len(samples);e=b+len(hgrid)
        for j,(which,h) in enumerate(steps):
            c,res,its=st.correction(cs[which],h);Y=st.evaluate(X,vs[which],h,c)
            T=J.swapaxes(1,2)@Y[:a,1:3];grams[j].append(T@T.swapaxes(1,2))
            g=GeometryConstraints(Y[a:b],cap/10,cap if end else None,3)
            geometry[j].append([g.max_curvature,g.full_sampled_chord_upper,max(g.diameter,default=0.)])
            vals,o=invariants(Y[b:e],hshape);periods[j].append([*vals,o.H[1,1],abs(res).max(),st.min_response])
            char[j].append(moment(o))
            if end:edges[j].append(Y[e:,0])
        if (ti+1)%8==0:
            print('two complete physical Newton directions returned at independent material and geometry times',ti+1,len(times),flush=True)
    ans=[]
    for j,(which,h) in enumerate(steps):
        m=np.array(char[j]);v=np.array(periods[j]);g=np.array(geometry[j]);G=np.array(grams[j])
        primal,H=price_all(G,19);d0,dt=g[[0,-1],2]*cap
        def hform(i):return unit_hodge(np.array([[v[i,0],v[i,1]],[v[i,1],v[i,3]]]))
        cost=character_price(K,m[-1],m[0],scale_at(K,hform(0),hform(-1),0.))
        witness=signed(*edges[j],world.rec)
        row=dict(direction=which,step=h,complete_metric=primal,max_focal=g[:,0].max(),max_signed_ball=g[:,1].max(),
                 initial_diameter=d0,terminal_diameter=dt,cap=cap,signed=np.array(witness)/cap,
                 whole_endpoint_character=cost['upper'],amplitude_gaps=abs(abs(m[-1,old3])-abs(m[0,old3])),
                 independent_H_area_ranges=np.ptp(v[:,:4],axis=0),nonlinear_return=v[:,4].max(),return_min_singular=v[:,5].min())
        ans.append(row)
        np.savez_compressed(out/f'whole-normal-newton-physical-trial-{j}.npz',time=times,sites=material_sites,H=H,moments=m,geometry=g,invariants=v)
        report(out,'whole-torus-complete-normal-newton-physical-trials.json',dict(source=selected,grid=[len(times),len(material_sites),len(samples)],rows=ans))
        print('complete nonlinear normal-density physical and registered metric evaluation',row,flush=True)


if __name__=='__main__':main()
