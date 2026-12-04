"""Change the physical spindle anisotropy together with the complete C² wide graph and its two mirror roots."""
import numpy as np
from r938_recover_the_wide_rim_curvature_peak_and_measure_the_physical_normal_geodesics_of_the_released_world import old,G,model,fit,cuttail
from r938_measure_the_signed_wide_normal_fan_and_fixed_endpoint_lengths_on_a_moving_physical_spindle import Physical,Paths

class Reference:
    def __init__(self,seed,angular):
        self.true=seed;self.angular=angular;self.P=seed.P;self.Q=seed.Q;self.B=seed.B
        self.edges=seed.edges;self.target=angular.target;self.end_width=seed.end_width;self.cache={}
    def base(self,x,i):return self.true.base(x,i)
    def data(self,phi):
        key=phi.tobytes()
        if key not in self.cache:
            self.cache[key]=dict(self.true.data(phi),amp=self.angular.data(phi)['amp'])
        return self.cache[key]

class Donors:
    def __init__(self,seed,geometry,collar,opt):
        self.original=seed;self.g=geometry;self.collar=collar;self.opt=opt;self.cache={}
    def family(self,h):
        h=float(h)
        if h not in self.cache:
            S,H,cut,axis,L,lo=self.g;cap=(S,H,cut,h,axis,L)
            nodes,w=np.polynomial.legendre.leggauss(self.opt['hard_collar_order'])
            t=lo*(1+nodes)/2;w=lo*w/2
            Q=G.Port(None,1-lo,cap)
            edges=self.original.edges[:len(w)]+[(G.Port(None,1-x,cap),a) for x,a in zip(t,w)]
            plain=G.World(self.original.P,Q,self.original.B,False,None,self.original.quad,edges,self.original.end_width)
            src=Reference(plain,self.original);op=self.opt
            local=cuttail.Localized(cuttail.Spectrum(src,op['rim_spectrum_count']),*self.collar)
            self.cache[h]=model.Family(local,op['two_mirror_controls'],op['two_mirror_degree'],op['rim_root_order'])
        return self.cache[h]
    def world(self,params):return model.Model(self.family(params[-1]),params[:-1])

class Directions:
    def __init__(self,family,opt):
        R=family.nrad;K=family.degree+1;x=(np.arange(R)+.5)/R
        profile=[]
        # Smooth broad physical deformations have more leverage on an entire
        # normal ray than the narrow modes needed only at the hard rim.
        for frequency,center,width in opt['ray_shape_modes']:
            v=np.zeros((R,K))
            v[:,frequency]=np.exp(-.5*((x-center)/width)**2)
            v/=max(abs(v[:,frequency]))
            profile.append(np.r_[v.ravel()*opt['mode_scale'],0.,0.,0.])
        eye=np.eye(family.size+1)
        self.M=np.array([*profile,opt['length_scale']*eye[-3],opt['release_scale']*eye[-2],opt['anisotropy_scale']*eye[-1]])
    def move(self,p,y):return p+y@self.M

class Experiment:
    def __init__(self,donors,left,xlo,nlo,layout,opt):
        self.donors=donors;self.left=left;self.xlo=xlo;self.nlo=nlo;self.o=opt
        S,H,cut,axis,L,lo=donors.g
        self.disk_grid=np.meshgrid(np.linspace(0,cut,39),old.ring(opt['joint_hard_angles']),indexing='ij')
        nx,na,nmark,shift=layout
        self.ph=np.unique(np.mod(np.r_[2*np.pi*(np.arange(na)+shift)/na,*[j*np.pi/2+np.array([-.012,-.0042,0,.0042,.012]) for j in range(4)]],2*np.pi))
        self.x=np.unique(np.r_[np.linspace(0,1,nx),np.linspace(.003,.097,9),.105,.188,.305,.50,.688,.895,1-.048,.981])
        self.sx=np.linspace(.012,.988,opt['joint_chain_rings']);self.pnet=2*np.pi*(np.arange(nmark)+shift)/nmark
        self.nmark=nmark;self.shift=shift;self.hard={}
    def ports(self,h):
        if h not in self.hard:
            S,H,cut,axis,L,lo=self.donors.g
            X,N=old.actual_disk(S,H,h,axis,*self.disk_grid)
            hard=(np.vstack((self.xlo,X.reshape(-1,3))),np.vstack((self.nlo,N.reshape(-1,3))))
            le,ri,need=old.last.registered_points(self.left,H,S,cut,h,axis,self.nmark,self.shift,self.o)
            self.hard[h]=hard,le,ri,need
        return self.hard[h]
    def spatial(self,world,h):
        hard,le,ri,need=self.ports(h);f,R=world.evaluate(self.x,self.ph);f=f.reshape(6,-1,3)
        if min(R.ravel())<=.04:raise ValueError('Invalid positive radius graph')
        N,D,area,k,ray=old.geometry(f)
        balls,_=fit.contact(f,None,hard,self.o['design_reach'],0)
        pts=np.vstack((le,world.evaluate(self.sx,self.pnet)[0][0].reshape(-1,3),ri))
        worst=old.last.chain(pts,self.nmark,need,self.donors.g[1]/5)[0]
        mx=float(np.max(np.linalg.norm(f[0],axis=1)));rad=self.o['design_reach']
        return dict(peak=float(np.max(abs(k))),radius=mx,balls=balls,path=worst,minimum_radial=float(np.min(R)),area=float(min(area)))
    def evaluate(self,params,rayopt,paths,c,refit):
        world=self.donors.world(params);table=Physical(world,rayopt[2]);s=self.spatial(world,params[-1])
        fan,raw,history=table.fan(rayopt[0],rayopt[1],rayopt[3],self.o['fit_equal_arcs'])
        if refit:br,bvec,c=paths.fit(table,c,refit)
        else:br,bvec=paths.measure(table,c)
        r=self.o['design_reach'];p=self.o
        # These physical terms are unitless and have actual zero at their goals.
        # Store the signed family values even when their positive parts vanish.
        spat=np.array([r*s['peak']-1,p['joint_ball_scale']*s['balls'][0]['penetration']/r,p['joint_ball_scale']*s['balls'][1]['penetration']/r,
                       p['joint_short_scale']*(1-s['path']['ratio']),p['joint_radius_scale']*(s['radius']/(5*r)-1)])
        vec=np.r_[raw/np.sqrt(len(raw)),p['joint_path_scale']*bvec/np.sqrt(len(bvec)),p['joint_geometry_scale']*np.maximum(spat,0)]
        return dict(h=float(params[-1]),world=s,fan=fan,boundary_paths=br,spatial_excess=spat.tolist(),objective=float(np.linalg.norm(vec))),vec,c,history
