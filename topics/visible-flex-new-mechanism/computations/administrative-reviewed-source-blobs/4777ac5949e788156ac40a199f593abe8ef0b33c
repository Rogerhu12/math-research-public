"""Fit all Cartesian jets of the coupled C position while keeping spatial chord and two-ended material loads in the same update."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
from r940c_two_independent_physical_differences_and_their_integrable_material_weights import two_direction_seeds
from r940c_the_two_real_material_slopes_and_the_quartic_for_a_spatial_mixture import mixture_seeds
from r940c_restore_both_ends_and_native_contacts_of_a_returned_periodic_cartesian_family import spectra
from r940c_observe_the_two_macro_positions_on_all_original_material_sites_and_actual_phase_partners import (
    native_grid,initial_cloud,phase,speeds)
from r940c_the_returned_material_winding_and_the_carried_native_spatial_contacts import site
from r940c_distances_between_three_moving_spatial_marker_rims import farthest
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import select_frame
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import FiniteCones,OrderedBallCones
from r940_two_direction_material_contractions_and_both_moving_spatial_endpoints import both_directions,MaterialSupport


def records(rule,sites,family,c):
    D,_,initial=initial_cloud([rule],sites,family,c);upper=family.diameter_upper(c)
    data=[];packets=[];chords=[]
    def append(X,S,ref,pairs,images,t,keep):
        y,J=family.apply(X,S,t,c,True);g=ref[:,1:3]@ref[:,1:3].swapaxes(1,2)
        ids=np.arange(len(y));ij=np.asarray(pairs,int).reshape(-1,2)
        if len(images):
            ii,jj=images.T
            k=np.argmax(np.linalg.norm(y[ii,0]-y[jj,0],axis=1));i,j=ii[k],jj[k]
            chords.append((t,y[i,0]-y[j,0],J[i,0]-J[j,0]))
        if keep:
            e,k,_=speeds(y,g,D)
            ids=np.unique(np.r_[ij.ravel(),e.argsort()[-5:],k.argsort()[-5:]])
            ij=np.searchsorted(ids,ij)
        data.append((y[ids],J[ids],ref[ids],g[ids],ij))
    for t,tags,X,S,ref,pairs,images in sites.frames:
        append(X,S,ref,pairs,images,t,True)
    d=rule.d;parent=rule.parent
    for j in rule.times:
        z,Y,e,k,listed=phase(rule,family,c,j,D,initial[0],upper)
        time=2*np.pi*j/d.angles
        modelpairs=list(rule.old_pairs)
        for p in listed:
            modelpairs.append((site(d.names,d.material,p['source']),site(d.names,d.material,p['target']),int(p['sign'])))
        pairs=np.array([(i,l) for i,l,_ in modelpairs if i!=l],int).reshape(-1,2)
        idx=np.unique(np.r_[rule.anchor,pairs.ravel(),np.linspace(0,d.n-1,19,dtype=int),
                            e.argsort()[-9:],k.argsort()[-9:]])
        raw=parent.coords(d,idx,j);ref=d.reference[raw];X=rule.base(idx,j);S=d.sphere[raw]
        append(X,S,ref,np.searchsorted(idx,pairs),np.empty((0,2),int),time,False)
        if j:
            # One fixed registered packet carries both moving physical endpoints. The
            # source and target of its longest terminal chord are also varied as true XYZ.
            base=rule.sub;idx=base[np.unique(np.linspace(0,len(base)-1,min(110,len(base)),dtype=int))]
            raw=parent.coords(d,idx,j)
            yy,J=native_grid(rule,family,c,j,idx,True)
            xx,P=native_grid(rule,family,c,0,raw,True)
            weights,_=both_directions(xx[:,0],yy[:,0],D)
            for back,w in weights:
                if np.any(w):
                    model=MaterialSupport(w,back,xx[:,0],yy[:,0],P[:,0],J[:,0])
                    packets.append((model.value(np.zeros(family.size))[0],time,model))
            length,i,l=farthest(yy[:,0],yy[:,0])
            if length>0.:chords.append((time,yy[i,0]-yy[l,0],J[i,0]-J[l,0]))
    packets.sort(key=lambda r:-r[0]);chords.sort(key=lambda r:-np.linalg.norm(r[1]))
    return D,data,packets,chords


def operators(data,D,n):
    matrix=np.zeros((n,n));rhs=np.zeros(n);cones=[]
    for y,J,ref,g,pairs in data:
        e,k,dirs,L,_=spectra(y,g)
        a,b,L,W,G,_,_=select_frame(y,ref,g,D)
        t=np.einsum('nij,njck->nick',L,J[:,1:3])
        h=np.einsum('nij,njck->nick',W,J[:,3:]-np.einsum('nij,njck->nick',G,J[:,1:3]))
        w=np.sqrt((.3+np.minimum(3.,np.max(abs(e),axis=1))+2*np.minimum(4.,.1*D*np.max(abs(k),axis=1)))/len(y))
        for A,B,s in ((t,a,1.),(h,b,.05*D)):
            M=(A*(s*w[:,None,None,None])).reshape(-1,n)
            target=(B*(s*w[:,None,None])).ravel()
            matrix+=M.T@M;rhs+=M.T@target
        pp=set(tuple(map(int,a)) for a in pairs)
        pp|={(j,i) for i,j in list(pp)}
        cones.append((FiniteCones(y,J,L,dirs,.1*D),OrderedBallCones(y,J,pp,D)))
    scale=np.maximum(1.e-3,np.sqrt(matrix.diagonal()))
    reg=cho_factor(matrix/scale[:,None]/scale[None,:]+.035**2*np.eye(n),lower=True)
    ls=cho_solve(reg,rhs/scale)/scale
    return cones,ls


def proposal(rule,sites,family,c):
    D,data,loads,chords=records(rule,sites,family,c)
    cones,ls=operators(data,D,len(c))
    mixed,branches=mixture_seeds(family,c,data)
    coupled,pairs=two_direction_seeds(family,c,data)
    offered=[('joint_tangent_and_curvature',ls),*mixed,*coupled]
    reports=[dict(quartic_branches=branches,two_independent_position_differences=pairs)]
    other=next((v for v in loads if loads and v[1]!=loads[0][1]),None)
    chosen=[(None,None),(loads[0] if loads else None,chords[0] if chords else None)]
    if other is not None:chosen.append((other,chords[0] if chords else None))
    bound=np.r_[np.full(family.cut,.28),np.full(180,.045)]
    n=len(c)
    for load,edge in chosen:
        q=np.zeros(n);obj=np.array([1.,1.5,2.5,2.,2.5])
        if edge is not None:
            unit=edge[1]/np.linalg.norm(edge[1])
        def rows(x):
            for metric,contact in cones:
                yield from metric.maxima(x)
                b=contact.maximum(x)
                if b is not None:yield b
            if load is not None:
                upper,der=family.initial_upper_support(c+x)
                amp,da=load[2].value(x)
                yield 3,(.3*upper-amp)/D,(.3*der-da)/D
            if edge is not None:
                upper,der=family.initial_upper_support(c+x)
                # This optional search load calls for a spaced pair of terminal physical
                # points exceeding the entire initial diameter. No material correspondence is used here.
                yield 4,(1.04*upper-unit@(edge[1]+edge[2]@x))/D,(1.04*der-unit@edge[2])/D
        A=[];b=[];best=None
        for step in range(10):
            r=list(rows(q));top=np.array([max((v for i,v,_ in r if i==k),default=0.) for k in range(5)])
            if step==0:scale=np.maximum(1.,np.maximum(top,0.))
            value=float(np.dot(obj,np.maximum(top,0.)/scale))
            if best is None or value<best[0]:best=value,q.copy()
            for k,v,dv in r:
                if v<top[k]-.025*max(.002,abs(top[k])):continue
                row=np.zeros(n+5);row[:n]=dv;row[n+k]=-scale[k]
                A.append(row);b.append(float(dv@q-v))
            sol=linprog(np.r_[np.zeros(n),obj],A_ub=np.stack(A),b_ub=b,
                        bounds=list(zip(-bound,bound,strict=True))+[(0,None)]*5,method='highs')
            if not sol.success:break
            trial=sol.x[:n]
            if np.max(abs(trial-q))<1.e-9:break
            q=trial
        last=list(rows(q));vv=sum(obj[k]/scale[k]*max(0.,max((v for j,v,_ in last if j==k),default=0.)) for k in range(5))
        if vv<best[0]:best=float(vv),q.copy()
        offered.append(('joined_degree_two_space_and_both_endpoint_loads_'+str(len(reports)),best[1]))
        reports.append(dict(finite_model_loss=best[0],load_phase=load[1] if load else None,
                            physical_chord_phase=edge[0] if edge else None))
    return offered,reports,(D,data,loads,chords)


def preview(family,c,dx,model):
    D,records,loads,chords=model
    upper=family.diameter_upper(c+dx)
    material=max([0.]+[v.value(dx)[0] for _,_,v in loads])
    edge=max([0.]+[.5*(np.linalg.norm(d+J@dx)-upper) for _,d,J in chords])
    eta=curvature=0.;ball=-np.inf
    for y,J,ref,g,pairs in records:
        z=y+J@dx;e,k,_,_,N=spectra(z,g)
        eta=max(eta,float(np.max(abs(e))));curvature=max(curvature,float(.1*D*np.max(abs(k))))
        if len(pairs):
            i,j=pairs.T;d=z[j,0]-z[i,0]
            contact=np.maximum(abs(np.einsum('ij,ij->i',d,N[i])),abs(np.einsum('ij,ij->i',d,N[j])))
            ball=max(ball,float(np.max(.2*D*contact-np.einsum('ij,ij->i',d,d))))
    return dict(eta=eta,curvature=curvature,ball=ball if np.isfinite(ball) else 0.,
                full_image_chord_lower=float(edge),material_lower_over_D_upper=float(material/upper),
                analytic_D_upper=upper,D=D)
