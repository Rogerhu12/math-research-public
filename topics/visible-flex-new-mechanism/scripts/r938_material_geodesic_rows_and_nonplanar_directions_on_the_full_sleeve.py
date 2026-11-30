"""The same closed translated strip, with donor peaks, noncentral spatial sections and geodesic residuals."""
import numpy as np
from r938_complete_side_wall_and_longitudinal_fields_on_the_translating_strip import (
    RollSphere,forms,exponential,square,ball_table)
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import (
    canonical,material_grid,chart,tip_labels,L,W,R,SIGMA,EDGE,RAMP,hinge,theta,S,position,
    ideal_metric,registered,ring_sites,constant,compose,prod)
from r938_an_actual_noncentral_spatial_section_and_its_periodic_primitive import (
    unbent_length,profile,arclength_constants,section_coordinates)

def smoothstep(x):
    z=np.clip(x[:,0],0.,1.)
    return compose(x,S(z),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z))

def adjoint(axial,tangent,second,x):
    return tuple(np.einsum('nk,nkd->nd',direction,x) for direction in (axial,tangent,second))

def extra_labels(times,strength,independent):
    out=set();ang=([.40,1.36,2.46] if independent else [.29,1.18,2.24])
    off=([.13,.51,.88] if independent else [.20,.58,.93])
    for t in times:
        d=.27*S(t)
        for x in np.r_[-EDGE+RAMP*np.asarray(off),EDGE-RAMP*np.asarray(off)]:
            for a in ang:
                h=R*np.cos(a);y=W+SIGMA/2+np.sqrt((R*np.sin(a))**2-SIGMA**2/28)
                target=x+strength*h*theta(np.array([x]))[0][0]+d
                low=-.5;high=.5
                for _ in range(53):
                    mid=(low+high)/2
                    if mid+strength*h*theta(np.array([mid]))[0][0]<target:low=mid
                    else:high=mid
                u=(low+high)/2
                if -.4999<u<.4999:
                    for sign in (-1.,1.):out.add(canonical((u,sign*y,h)))
    return out

def material_geodesics(material):
    g=material;uy=g[:,:,0];y=g[:,:,1];h=g[:,:,2]
    # Oriented transverse arclength increases counterclockwise in (y,h). Chart transformations use only six jets.
    vy=-2*h[:,0];vh=np.sign(y[:,0])*hinge(abs(y[:,0])-W)[1];length=np.hypot(vy,vh)
    active=(abs(uy[:,0])<.499)&(length>1.e-6)
    ids=np.flatnonzero(active)
    uy=uy[ids];y=y[ids];h=h[ids]
    vy=vy[ids]/length[ids];vh=vh[ids]/length[ids]
    p=vy[:,None]*y+vh[:,None]*h
    mat=np.stack((uy[:,1:3],p[:,1:3]),axis=1)
    inv=np.linalg.inv(mat);ax=inv[:,:,0];tr=inv[:,:,1]
    U=np.zeros((len(ids),6));P=U.copy();PP=U.copy()
    U[:,1:3]=ax;P[:,1:3]=tr
    weights=np.column_stack((tr[:,0]**2,2*tr[:,0]*tr[:,1],tr[:,1]**2))
    PP[:,3:]=weights
    PP[:,1:3]=-np.sum(weights*uy[:,3:],axis=1)[:,None]*ax-np.sum(weights*p[:,3:],axis=1)[:,None]*tr
    return ids,U,P,PP

def shortcut_sites(independent):
    left=(-.5,-.459,-.373,-.282) if independent else (-.5,-.451,-.363,-.291)
    right=(.252,.27,.337,.419,.5) if independent else (.245,.27,.355,.411,.5)
    angles=(-.51,0.,.46) if independent else (-.45,0.,.52)
    rc=np.sqrt(R**2-SIGMA**2/28);rows=[]
    routes=np.array([-.52,-.15,.25,.65,np.pi/3,1.26,1.43])
    for side in (-1,1):
        for x in left:
            for z in right:
                for ph in angles:
                    for rh in angles:
                        def xy(t):
                            return side*(W+SIGMA/2+rc*np.cos(t)),-rc*np.sin(t)
                        first=canonical((x,*xy(ph)));second=canonical((z,*xy(rh)))
                        limits=(np.hypot(-EDGE-x,rc*(routes-ph))+2*EDGE-np.pi*rc*np.sin(routes)
                                +np.hypot(z-EDGE,rc*(routes-rh)))
                        best=int(np.argmin(limits))
                        rows.append((first,second,float(limits[best]),float(routes[best])))
    return rows

class SpatialSections(RollSphere):
    def __init__(self,size,hot,centers,times,independent=False):
        original,_,_=material_grid(size,independent)
        labels=set(original)|set(hot)|extra_labels(times,.5,independent)
        paths=shortcut_sites(independent)
        labels.update(v for i,j,d,z in paths for v in (i,j))
        self.quads=[]
        for u in ring_sites(independent):
            pairs=[]
            angles=np.arange(16,dtype=float)*arclength_constants()[2]/32
            y,h=section_coordinates(constant(angles))
            for yy,hh in zip(y[:,0],h[:,0]):
                a=canonical((u,yy,hh));b=canonical((u,-yy,-hh));labels.update((a,b));pairs.append((a,b))
            self.quads.append((u,pairs))
        self.labels=sorted(labels);loc={label:i for i,label in enumerate(self.labels)}
        self.quads=[(u,np.array([[loc[a],loc[b]] for a,b in pairs])) for u,pairs in self.quads]
        self.route_i=np.array([loc[a] for a,b,d,z in paths]);self.route_j=np.array([loc[b] for a,b,d,z in paths])
        self.route_bound=np.array([d for a,b,d,z in paths]);self.route_angle=np.array([z for a,b,d,z in paths])
        self.material=chart(self.labels);self.ids=[loc[canonical(x)] for x in tip_labels()]
        self.s=np.arange(len(self.labels));self.w=[self.ids[0],self.ids[1],self.ids[2]]
        self.f=position(self.material,1.);self.g=self.f[:,1:3]@self.f[:,1:3].transpose(0,2,1)
        self.W=np.linalg.inv(np.linalg.cholesky(self.g));self.dh=self.material[:,1:3,2]
        tar=ideal_metric(self.material,1.);self.initial_difference=float(abs(np.linalg.eigvalsh(self.W@tar@self.W.transpose(0,2,1))-1).max())
        self.mask,self.splines=forms(self.material)
        self.packets={};self.strength=.5;self.phase=None;self.cache=None;self.amplitude=0.
        self.D0=ball_table(self.f[:,0],np.zeros_like(self.f[:,0]),0.,1)[1]
        self.rings=[(u,np.where(abs(self.material[:,0,0]-u)<2.e-14)[0]) for u in ring_sites(independent)]
        self.caps=abs(self.material[:,0,0])>=.5;self.faces=(abs(self.material[:,0,1])<W)&(abs(self.material[:,0,0])<.5)
        self.gids,self.U,self.P,self.PP=material_geodesics(self.material)
        u,y,h=np.moveaxis(self.material,-1,0)
        self.band=np.flatnonzero(abs(u[:,0])<.498)
        ids=self.band;self.p=unbent_length(y[ids],h[ids]);self.PER=arclength_constants()[2]
        xb=u[ids];self.amp=prod(smoothstep((xb+constant(.498))/.098),smoothstep((constant(.498)-xb)/.098))
        zeta=self.p*(2*np.pi/self.PER);extra=[]
        for center in (-.36,-.19,-.035,.115,.25,.395):
            factor=prod(self.amp,exponential(-square((xb-constant(center))/.116)))
            for j in (1,2,3,4):
                v=j*zeta;x=v[:,0]
                for mode in (compose(v,np.sin(x),np.cos(x),-np.sin(x)),
                             compose(v,1.-np.cos(x),np.sin(x),np.cos(x))):
                    out=constant(np.zeros(len(u)));out[ids]=prod(factor,mode);extra.append(prod(self.mask,out))
        for index in centers:
            x0,y0,h0=chart([index])[0,0]
            local=exponential(-square((u-constant(x0))/.046)-square((y-constant(y0))/.041)-square((h-constant(h0))/.041))
            for coord,center,scale in ((u,x0,.046),(y,y0,.041),(h,h0,.041)):
                extra.append(prod(self.mask,prod(local,(coord-constant(center))/scale)))
        # Cardinal displacements separately release the two former diameter witnesses while preserving both lower labels.
        mask2=constant(np.ones(len(u)))
        for a,c,d in tip_labels()[:2]:
            distance=square((u-constant(a))/.069)+square((y-constant(c))/.047)+square((h-constant(d))/.047)
            mask2=prod(mask2,constant(1.)-exponential(-distance))
        functions=[]
        for a,c,d in tip_labels()[2:]:
            dist=square((u-constant(a))/.185)+square((y-constant(c))/.11)+square((h-constant(d))/.115)
            functions.append(prod(mask2,exponential(-dist)))
        endpoint=np.stack(functions,axis=2)
        self.cardinal=endpoint@np.linalg.inv(endpoint[self.ids[2:],0,:])
        extra.extend([self.cardinal[:,:,0],self.cardinal[:,:,1]])
        self.extra=np.stack(extra,axis=2)
        self.old_n=self.splines.shape[2]+20;self.nvar=self.old_n+self.extra.shape[2]
        self.section_packet={}
    def choose_section(self,a):
        self.amplitude=float(a);self.phase=None;self.cache=None
    def select(self,t):
        if self.phase==float(t):return
        super().select(t)
        X=self.primitives[float(t)];self.b=np.concatenate((self.b,self.extra),axis=2)
        if self.amplitude==0. or t==0.:return
        key=(float(t),self.amplitude)
        if key not in self.section_packet:
            ids=self.band;raw=registered(self.material[ids],t,0.)[0]
            dy,dh,axial=profile(self.p,self.amplitude)
            u=self.material[ids,:,0]-constant(.27*S(t));a,k,dk=theta(u[:,0])
            ang=compose(u,a,k,dk);ev=np.exp(-1j*a);T=compose(ang,ev,-1j*ev,-ev)
            cp=prod(T,axial+1j*dh)
            shape=raw+np.stack((cp.real,dy,cp.imag),axis=-1)
            factor=self.amp*S(t)
            delta=np.stack([prod(factor,shape[:,:,j]-X[ids,:,j]) for j in range(3)],axis=-1)
            field=X.copy();field[ids]+=delta;self.section_packet[key]=field
        self.primitives={float(t):self.section_packet[key]}
    def geodesic(self,Y):
        a,p,pp=adjoint(self.U,self.P,self.PP,Y[self.gids])
        return a,p,pp
    def midpoint_row(self,P,tau):
        om=2*np.pi/self.PER
        # Upper period enclosure; RHS is increasing in the period. The .52 bound encloses the original transverse profile.
        low=2*np.pi/.520
        limit=2*np.sqrt(2*max(0.,tau**-2-low**2)*(.5-np.pi**2/24))/low**2
        records=[]
        for u,pairs in self.quads:
            m=P[pairs].mean(axis=1);d=m[:,None]-m[None];dd=np.einsum('ijk,ijk->ij',d,d)
            i,j=np.unravel_index(np.argmax(dd),dd.shape)
            records.append((float(np.sqrt(dd[i,j])),float(limit),*pairs[i],*pairs[j],u))
        return records
    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau);Y=packet[0]
        U,P,PP=self.geodesic(Y)
        scale=1+self.material[self.gids,0,2]*theta(self.material[self.gids,0,0])[1]
        errors=np.column_stack((tau*np.sum(P*PP,axis=1),tau*np.sum(U*PP,axis=1)/scale))
        i,j=np.unravel_index(np.argmax(abs(errors)),errors.shape)
        row['true_transverse_geodesic_error']=[float(errors[i,j]),int(j),self.label(self.gids[i])]
        mid=max(self.midpoint_row(Y[:,0],tau),key=lambda z:z[0])
        row['maximum_opposite_midpoint_separation']=[mid[0],mid[1],mid[-1]]
        distance=np.linalg.norm(Y[self.ids[2],0]-Y[self.ids[3],0])
        row.pop('image_diameter_lower_from_preserved_points',None)
        row['selected_mobile_diameter_chord']=float(distance)
        row['independent_image_lower_using_proven_initial_diameter']=float((distance-.600)/2)
        row['mobile_diameter_vertex_displacements']=np.linalg.norm((self.b@q[0])[self.ids[2:],0],axis=1).tolist()
        row['fixed_material_witness_displacements']=np.linalg.norm((self.b@q[0])[self.ids[:2],0],axis=1).tolist()
        row.pop('largest_displacement_at_four_labels',None)
        chords=np.linalg.norm(Y[self.route_j,0]-Y[self.route_i,0],axis=1)
        ex=chords/self.route_bound-1.;ii=int(np.argmax(ex))
        row['largest_intrinsic_shortcut_excess']=[float(ex[ii]),float(chords[ii]),float(self.route_bound[ii]),self.label(self.route_i[ii]),self.label(self.route_j[ii]),float(self.route_angle[ii])]
        row['merit']+=3.*max(0.,ex[ii])+4.*max(0.,.603-distance)*S(self.phase)**5 if self.phase>=.99999999 else 3.*max(0.,ex[ii])
        row['merit']+=.11*float(np.max(abs(errors)))+.36*max(0.,mid[0]/max(1.e-9,mid[1])-1.)
        return row,packet
