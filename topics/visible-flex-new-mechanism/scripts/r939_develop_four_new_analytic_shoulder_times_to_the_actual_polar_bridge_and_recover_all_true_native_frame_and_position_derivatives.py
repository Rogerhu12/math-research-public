"""Compute the four unsampled material times on the moving analytic waist at two genuine angular resolutions."""
from pathlib import Path
import numpy as np
import r939_develop_the_analytic_support_waist_and_bending_spherical_caps_and_read_all_original_material_derivatives_on_the_entire_shoulder as hard
PER=2*np.pi

def develop(t,op,out,emit):
    spec=dict(op,end=.235);clock=hard.inlet.Clock(spec);beta=.33*t
    wa=hard.Waist(spec['R'],spec['d'],beta)
    levels=op['levels'];key=round(8*t);summary=[];previous=None
    for resolution,lev in enumerate(levels):
        N=lev['angles'];flow=hard.inlet.native.Evolution(clock,wa,N);u=flow.u
        rs=np.unique(np.r_[np.linspace(0,clock.floor,6+resolution),
              np.linspace(clock.floor,clock.plateau,lev['rise_intervals']+1),
              np.linspace(clock.plateau,.15,15+9*resolution),np.linspace(.15,.235,4+2*resolution)])
        src=[];means=[];states=[];frames=[];forms=[]
        for i,s in enumerate(rs):
            if i:flow.advance(float(rs[i-1]),float(s),lev['max_step'],lev['cfl'])
            _,shape,_=flow.quantities(float(s));p,v,pp,q=clock.data(float(s))
            X,T,e,N0=flow.body
            c,_=hard.primitive.data(flow.theta,u,flow.rho,flow.rhot,
                 dict(s=s,metric=np.array([p,v,pp,q]),frame=flow.body,state=flow.state,shape_lmn=shape),clock)
            src.append(c);means.append(hard.state_mean(u,np.stack((X,T,shape[2][:,None]*N0))))
            states.append(np.array(flow.state,copy=True));frames.append(np.array(flow.body,copy=True));forms.append(np.array(shape,copy=True))
        data=dict(u=u,s=rs,theta=flow.theta,rho=flow.rho,rhot=flow.rhot,source=np.array(src),means=np.array(means),beta=beta,
                  cap=np.array([1.49,.723,.944,1.,1.771,1.796]),cut=.045)
        shoulder=hard.Shoulder(u,rs,data['source'],data['means']);points=[];normals=[];jets=[];K=0.;gram=0.
        angles=PER*(np.arange(845)+.383)/845
        for s in np.unique(np.r_[np.linspace(0,.145,52),.045,.0532,.075,.13,.22]):
            W=hard.six(shoulder.traces(float(s)),angles);normal,info=hard.inlet.rim_measures(W,clock.data(float(s))[0])
            if s<=.145:
                points.append(W[0,::2]);normals.append(normal[::2]);K=max(K,info['curvature']);gram=max(gram,info['gram'])
            jets.append(W)
        jets=np.array(jets)
        data.update(hardX=np.concatenate(points),hardN=np.concatenate(normals))
        stem=f'eighth-analytic-waist-{key}-{N}'
        np.savez_compressed(out/(stem+'.npz'),**data)
        np.savez_compressed(out/(stem+'-native-state.npz'),s=rs,state=states,frame=frames,shape_lmn=forms)
        row=dict(time=t,angles=N,steps=flow.steps,stations=len(rs),gram=gram,peak=K,
                 cross_six=None if previous is None else np.linalg.norm(jets-previous,axis=3).max(axis=(0,2)))
        emit('new_hard_time',row);summary.append(row);previous=jets
    return data
