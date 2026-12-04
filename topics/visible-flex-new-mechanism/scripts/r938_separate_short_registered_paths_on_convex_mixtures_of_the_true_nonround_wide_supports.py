"""Choose convex mixtures of genuine support surfaces against all angular offsets and finite spatial chains."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
import r938_add_oblique_wide_support_sections_and_choose_their_weight_against_five_registered_distance_offsets as fan
import r938_lengthen_each_registered_wide_mirror_by_support_centers_in_its_own_spatial_plane as bank

source=bank.source

def sections(rim_x,rim_n,H,S,cut,r,o):
    # All quadrant directions share the same two real sets of hard supporting
    # planes. They are not required to leave either complete mirror fixed.
    angles=np.asarray(o['chain_model_azimuths'])
    disk=np.arange(192)*2*np.pi/192
    start=(o['origin_budget']-r-.012)*np.column_stack((np.cos(disk),np.sin(disk)))
    core=S-r;z=H-S;room=o['new_center_clearance']
    ds=rim_x-r*rim_n;bound=np.sum(ds*rim_n,axis=1)-room
    polar=np.linspace(0,cut+o['polar_taper']/3,129)
    cand=np.linspace(cut,2.85,257);dr=np.column_stack((np.sin(cand),np.cos(cand)))
    banks=[];oblique=[]
    for angle in angles:
        e=np.array([np.cos(angle),np.sin(angle)])
        if abs(angle-np.pi/2)<1e-12:e[0]=0
        poly=bank.clip(start,np.array([-1.,0.]),0.)
        normals=np.column_stack((abs(rim_n[:,:2])@e,rim_n[:,2]))
        for normal,limit in zip(normals,bound):poly=bank.clip(poly,normal,limit)
        for v in polar:
            n=np.array([np.sin(v),np.cos(v)])
            poly=bank.clip(poly,n,core+z*n[1]-room-(o['origin_budget']+abs(z))*(polar[1]-polar[0])/2)
        if not len(poly):raise ValueError('No interior center on a requested physical azimuth')
        js=np.unique(np.argmax(dr@poly.T,axis=1)[::14])
        pts=[(float(p[0]*e[0]),float(p[0]*e[1]),float(p[1])) for p in poly[js] if p[0]>.001]
        if angle==angles[0] or angle==angles[-1]:banks.append(dict(centers=pts))
        else:oblique.extend(pts)
    return dict(banks=banks),np.asarray(oblique).reshape(-1,3)

def turn_bound(hard,necessary_r,hard_lower):
    results=[]
    for u in [0.,np.pi/2]:
        f0,f1=[h(np.array([float(i)]),np.array([u])) for i,h in enumerate(hard)]
        e=np.array([np.cos(u),np.sin(u),0.]);D=f1[0,0]-f0[0,0]
        # Every tangent belongs to this real mirror plane. Choose its oriented
        # short arc between the two endpoint directions. The result applies
        # to this lift, or to an arbitrary curve with the stated heading cone.
        def unit(f):
            t=np.array([f[1,0]@e,f[1,0,2]]);return t/np.linalg.norm(t)
        p,q=unit(f0),unit(f1);delta=np.arccos(np.clip(p@q,-1,1));mid=(p+q)/np.linalg.norm(p+q)
        axial=mid@np.array([D@e,D[2]])
        options=[]
        for extra in (.0,.02,.04,.065,.1,.16,.25,.35):
            c=np.cos(delta/2+extra)
            if c<=0:continue
            upper=(axial-necessary_r*(2*np.sin(delta/2)-delta*c))/c
            options.append(dict(negative_turn_allowance=extra,length_upper=float(upper),required_minus_upper=float(hard_lower-upper)))
        results.append(dict(material_angle=u,endpoint_turn=float(delta),chord_mid_projection=float(axial),cases=options))
    return results

class Mixtures(bank.Joined):
    def __init__(self,world,row,oblique,o):
        self.base=world;self.row=row;self.r=world.r;self.rims=world.rims;self.info={};self.stats={}
        self.opt=o;self.angles=o['chain_model_azimuths'][1:-1];self.variants=[]
        pts=np.asarray(oblique).reshape(-1,3);self.groups=[]
        if len(pts):
            for angle in self.angles:
                hits=np.isclose(np.arctan2(pts[:,1],pts[:,0]),angle,atol=1e-7)
                if np.any(hits):self.groups.append(pts[hits])
        self.variants=[('base',0),('first_mirror',1),('second_mirror',2),('both_mirrors',3)]
        self.variants.extend(('oblique_section',i) for i in range(len(self.groups)))
        if self.groups:self.variants.append(('all_oblique_sections',-1))
        self.weights=np.zeros(len(self.variants));self.weights[0]=1.
    def all(self,x,p):
        # Evaluate true Gaussian coordinates once. The basis surfaces are complete
        # convex bodies; their positions share precisely the same normal labels.
        init=self.base.block(x,p)
        class Reader:
            pass
        cache=Reader();cache.r=self.r;cache.rims=self.rims
        cache.normal=self.base.normal;cache.block=lambda a,b:init
        fields=[init[2]]
        for w in ((1.,0.),(0.,1.),(1.,1.)):
            fields.append(bank.Joined(cache,self.row,w,self.opt).block(x,p)[2])
        for pts in self.groups+([np.vstack(self.groups)] if self.groups else []):
            fields.append(fan.Whole(cache,pts,1.,self.opt).block(x,p)[2])
        return np.stack(fields)
    def block(self,x,p):
        init=self.base.block(x,p)
        class Reader:pass
        v=Reader();v.r=self.r;v.rims=self.rims;v.normal=self.base.normal;v.block=lambda x,p:init
        f=self.weights[0]*init[2]
        for j,w in enumerate(self.weights[1:],1):
            if w==0:continue
            if j<=3:
                model=bank.Joined(v,self.row,[(1.,0.),(0.,1.),(1.,1.)][j-1],self.opt)
            else:
                pts=self.groups[j-4] if j-4<len(self.groups) else np.vstack(self.groups)
                model=fan.Whole(v,pts,1.,self.opt)
            f+=w*model.block(x,p)[2]
        N,low,high=source.original.figure.combine(f)
        Q=np.zeros((len(x),2,2))
        for j,k in enumerate((low,high)):
            active=abs(k)>1e-13;Q[:,j,j]=np.where(active,1/np.where(active,k,1)-self.r,np.nan)
        return Q,f[0]-self.r*N,f

class FiniteChains:
    def __init__(self,world,hard,levels,n,o,phase=0.):
        self.world=world;self.n=n;self.r=o['necessary_reach'];self.opt=o
        self.levels=np.asarray(levels)
        phi=(np.arange(n)+phase)*2*np.pi/n;self.angles=phi
        ends=[h(np.full(n,i,dtype=float),phi) for i,h in enumerate(hard)]
        left=world.rims[0].lift(phi);right=world.rims[1].lift(phi)
        diff=(right-left+np.pi)%(2*np.pi)-np.pi
        self.blocks=[]
        k=len(world.weights)
        pts=[np.broadcast_to(ends[0][0][None],(k,n,3)).copy()]
        for x in levels:
            f=world.all(np.full(n,x),left+x*diff);self.blocks.append(f)
            pts.append(f[:,0])
        pts.append(np.broadcast_to(ends[1][0][None],(k,n,3)).copy())
        self.points=np.concatenate(pts,axis=1);self.last=self.points.shape[1]-n
        # Use a distinct finer hard circle to bound the largest physical
        # endpoint distance for each angular difference.
        m=n*o['hard_refinement'];u=2*np.pi*(np.arange(m)+phase)/m
        ff=[h(np.full(m,i,dtype=float),u) for i,h in enumerate(hard)]
        normals=[source.original.figure.combine(f)[0] for f in ff]
        self.needed=[]
        for offset in range(n):
            j=offset*o['hard_refinement']
            _,bound=bank.port.turns(ff[0][0],np.roll(ff[1][0],-j,axis=0),normals[0],np.roll(normals[1],-j,axis=0),1/self.r)
            self.needed.append(float(max(bound)))
        self.needed=np.array(self.needed)
    def read(self,w,include_rows=False):
        X=np.tensordot(w,self.points,axes=1);r=self.r;n=self.n
        edge=cKDTree(X).query_pairs(2*r*(1-1e-10),output_type='ndarray')
        if not len(edge):raise ArithmeticError('Empty spatial chain graph')
        i,j=edge.T;d=np.linalg.norm(X[j]-X[i],axis=1)
        cost=2*r*np.arcsin(np.clip(d/(2*r),0,1))
        # Keep exact-coincident graph vertices identifiable as a limiting
        # zero-cost edge in scipy, where dense zeros would be treated as absent.
        graph=csr_matrix((np.r_[cost,cost],(np.r_[i,j],np.r_[j,i])),shape=(len(X),len(X)))
        dist,pred=dijkstra(graph,directed=False,indices=np.arange(n),return_predecessors=True)
        result=[];active=[];missing=[]
        for off,need in enumerate(self.needed):
            dest=self.last+(np.arange(n)+off)%n
            lengths=dist[np.arange(n),dest]
            if not np.isfinite(lengths).any():missing.append(off);continue
            i=int(np.argmin(lengths));j=int(dest[i]);ell=float(lengths[i]);path=[j]
            while j!=i:
                j=int(pred[i,j])
                if j<0:raise ValueError('Disconnected chain predecessor')
                path.append(j)
            path=path[::-1];ratio=ell/need
            result.append(dict(offset=off,start=i,chain=path,length=ell,required=float(need),ratio=ratio,
                epsilon=(1-ratio**2)/(1+ratio**2)))
            if include_rows:
                u,v=np.array(path[:-1]),np.array(path[1:]);ds=X[v]-X[u]
                d=np.linalg.norm(ds,axis=1);safe=np.clip(d/(2*r),0,1-1e-12)
                g=ds/np.maximum(1e-16,d[:,None])/np.sqrt(1-safe*safe)[:,None]
                cols=np.einsum('ij,kij->k',g,self.points[:,v]-self.points[:,u])
                active.append((cols/need,(ell-cols@w)/need,i,tuple(path)))
        result.sort(key=lambda row:row['ratio'])
        return dict(worst=result[:5],all_offsets=result,unreachable_offsets=missing),active
    def fit(self):
        n=len(self.world.weights);starts=np.r_[np.eye(n),np.full((1,n),1/n)]
        scored=[];solves=[];known=set()
        def submit(w):
            res,_=self.read(w)
            if not res['worst']:raise ValueError('No connected pair of hard circles')
            scored.append(dict(weights=w.tolist(),minimum_ratio=res['worst'][0]['ratio'],worst=res['worst'][0]))
            for row in res['all_offsets']:known.add((row['offset'],tuple(row['chain'])))
        for w in starts:submit(w)
        for _ in range(self.opt['chain_exchanges']):
            top=max(scored,key=lambda row:row['minimum_ratio']);base=np.array(top['weights'])
            X=np.tensordot(base,self.points,axes=1);rows=[];intercepts=[]
            for off,path in sorted(known):
                u,v=np.array(path[:-1]),np.array(path[1:]);diff=X[v]-X[u];d=np.linalg.norm(diff,axis=1)
                if np.any(d>=2*self.r*(1-1e-10)):continue
                ell=np.sum(2*self.r*np.arcsin(d/(2*self.r)))
                grad=diff/np.maximum(1e-16,d[:,None])/np.sqrt(1-(d/(2*self.r))**2)[:,None]
                cols=np.einsum('ij,kij->k',grad,self.points[:,v]-self.points[:,u])/self.needed[off]
                rows.append(np.r_[-cols,1.]);intercepts.append(ell/self.needed[off]-cols@base)
            pr=linprog(np.r_[np.zeros(n),-1.],A_ub=np.array(rows),b_ub=intercepts,A_eq=np.array([np.r_[np.ones(n),0.]]),
                b_eq=[1.],bounds=[(0.,1.)]*n+[(0.,2.)],method='highs')
            solves.append(dict(rows=len(rows),ok=bool(pr.success),message=str(pr.message),epigraph=float(pr.x[-1]) if pr.success else None))
            if not pr.success:break
            v=np.maximum(pr.x[:-1],0.);v/=sum(v);previous=len(scored)
            for alpha in (1.,.5,.25):
                proposal=base+alpha*(v-base)
                if not any(max(abs(proposal-np.asarray(s['weights'])))<1e-8 for s in scored):submit(proposal)
            if previous==len(scored):break
        top=max(scored,key=lambda s:s['minimum_ratio']);w=np.array(top['weights'])
        return w,dict(variants=self.world.variants,proposals=scored,solves=solves,selected=top,
            selected_read=self.read(w)[0],sites=self.points.shape[1],levels=self.levels.tolist(),phases=self.n,
            scope='All offsets are discrete registered offsets. Distances are finite-chain upper bounds conditional on the proposed reach and on retaining the indicated surface points. The search does not certify distance equality between untested material phases.')
