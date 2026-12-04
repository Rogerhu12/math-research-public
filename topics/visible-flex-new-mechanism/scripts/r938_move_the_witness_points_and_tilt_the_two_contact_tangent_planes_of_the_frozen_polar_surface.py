"""Physical six jets that can translate a contact pair and tilt its tangent planes."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack
import r938_correct_the_actual_principal_normal_curvatures_on_the_new_polar_metric_at_selected_free_material_stations as principal

forms=principal.fixed.direct.forms


def flat_window(t,width):
    # Value 1 and both derivatives zero at the center. At the edge all three vanish.
    z=t/width
    q=np.maximum(0.,1-z**4)
    return q**3, -12*z**3*q**2/width, (96*z**6*q-36*z*z*q*q)/width**2


def scalar_jets(x,u,term):
    sx,au,wx,wu,v0,rx,ru=term[:7]
    vec=np.asarray(term[7:])
    dx=x-sx
    w,wp,wpp=flat_window(dx,wx)
    out=np.zeros((6,len(x),3))
    for angle,parity,mirror in ((au,1,[1,1,1]),(-au,-1,[1,-1,1]),
                                  (au+np.pi,1,[-1,-1,1]),(np.pi-au,-1,[-1,1,1])):
        da=(u-angle+np.pi)%(2*np.pi)-np.pi
        a,ap,app=flat_window(da,wu)
        val=v0+rx*dx+parity*ru*da
        zero=np.zeros_like(x)
        jet=principal.product((val,rx+zero,parity*ru+zero,zero,zero,zero),
                              (w*a,wp*a,w*ap,wpp*a,wp*ap,w*app))
        out+=jet[:,:,None]*(vec*mirror)
    return out


class World(principal.World):
    @classmethod
    def extend(cls,parent,coeff,columns):
        w=cls.__new__(cls)
        w.__dict__.update(parent.__dict__)
        w.before_contacts=parent.ns
        w.moves=columns
        w.ns=w.before_contacts+len(columns)
        w.size=w.ns+w.nx+w.nu
        w.move_cache=[]
        start=np.r_[coeff[:parent.ns],np.zeros(len(columns)),coeff[parent.ns:]]
        return w,start

    def values(self,x,u,coeff=None,columns=False,first_only=False):
        original=super().values(x,u,coeff,columns,first_only)
        cached=next((data for xx,uu,data in self.move_cache if xx is x and uu is u),None)
        if cached is None:
            cached=[]
            for terms in self.moves:
                support=np.zeros(len(x),dtype=bool)
                for sx,au,wx,wu,*_ in terms:
                    fold=np.minimum(abs((u-au+np.pi/2)%np.pi-np.pi/2),
                                    abs((u+au+np.pi/2)%np.pi-np.pi/2))
                    support|=(abs(x-sx)<wx)&(fold<wu)
                ids=np.flatnonzero(support)
                V=sum((scalar_jets(x[ids],u[ids],term) for term in terms),
                      start=np.zeros((6,len(ids),3)))
                cached.append((ids,V))
            if len(x)>1200:
                self.move_cache.append((x,u,cached))
                self.move_cache=self.move_cache[-5:]
        for i,(ids,V) in enumerate(cached,self.before_contacts):
            if columns:original[...,i][:,ids,:]=V[:len(original)]
            elif coeff[i]!=0:original[:,ids]+=coeff[i]*V[:len(original)]
        return original


def make_modes(parent,coeff,certificate,sites,widths):
    strongest={}
    for result in certificate["results"]:
        for test in result["tests"]:
            if test["excluded"] and test["microns"]==2000:
                anchor=test["center"]; neighbors=test["neighbors"]
                x,u=anchor["working"]
                # Mirror representatives of the same contact on the two independent grids.
                angle=np.arccos(abs(np.cos(u)))
                if not any(abs(x-a)<.035 and abs(angle-b)<.12 for a,b in strongest):
                    strongest[x,angle]=(anchor,neighbors)
    columns=[];pairs=[];metadata=[]
    def get(pair):
        return parent.physical(np.array([pair[0]]),np.array([pair[1]]),coeff)[:,0,:]
    def term(pair,value,rx,ru,vec):
        x,u=pair
        width=min(widths[0],.97*(x-parent.xh),.97*(1-x))
        if width<=.045:return None
        return [float(x),float(u),width,widths[1],value,rx,ru,*vec.tolist()]
    def add(*terms):
        active=[t for t in terms if t is not None]
        if active:columns.append(active)
    def offer(p0,p1,sign,description):
        key=tuple(np.round([*p0,*p1,sign],9))
        if any(z["key"]==list(key) for z in metadata):return
        W=get(p0);V=get(p1);n=np.cross(W[2],W[1]);n/=np.linalg.norm(n)
        chord=V[0]-W[0]
        vec=chord-sign*.36*n
        length=np.linalg.norm(vec)
        if length<1e-6:return
        e=vec/length
        add(term(p0,-1.,0.,0.,e),term(p1,1.,0.,0.,e))
        # For displacement f*n, dN=-grad_surface f when f vanishes at the center.
        # Choosing df_i=sign*e.X_i turns the center away from this target.
        add(term(p0,0.,sign*float(e@W[1]),sign*float(e@W[2]),n))
        metadata.append(dict(key=list(key),reason=description,depth=.36-length))
        pairs.append([*p0,*p1,int(sign)])
    for item in sites:
        offer(item[:2],item[2:4],int(item[4]),"actual ordered contact")
    for a,neighbors in strongest.values():
        p0=a["working"];W=get(p0);n=np.cross(W[2],W[1]);n/=np.linalg.norm(n)
        items=[]
        for b in neighbors:
            p1=b["working"];ch=get(p1)[0]-W[0];sg=1 if ch@n>=0 else -1
            items.append((.36-np.linalg.norm(ch-sg*.36*n),p1,sg))
        # Each width and position comes from a genuine C0 witness. Include local
        # bends as well as distant targets; the certificate used no orientation.
        for _,p1,sg in sorted(items,key=lambda z:-z[0])[:3]:
            offer(p0,p1,sg,"integer normal-slab certificate")
        for v in (np.array([np.cos(p0[1]),np.sin(p0[1]),0.]),np.array([0.,0.,1.])):
            add(term(p0,1.,0.,0.,v))
    return columns,np.array(pairs,float),metadata


def witness_rows(w,y,pairs):
    a,p,b,q,sign=pairs.T
    W,V=w.physical(a,p,y,True);Y,U=w.physical(b,q,y,True)
    norm=np.cross(W[2],W[1]);area=np.linalg.norm(norm,axis=1)
    normal=norm/area[:,None]
    dN=forms.normal_columns(W,V,normal,area)
    displacement=Y[0]-W[0]-.36*sign[:,None]*normal
    length=np.linalg.norm(displacement,axis=1)
    if np.min(length)<1e-8:raise ValueError("Undefined contact ray")
    ray=displacement/length[:,None]
    derivative=np.einsum('ni,niv->nv',ray,V[0]+.36*sign[:,None,None]*dN-U[0])
    return .36-length,np.pad(derivative,((0,0),(0,w.nx+w.nu)))


def direction(w,rows,weight,shape_limit,material_limits,l1):
    # Older Cartesian and principal-mode coefficients stay fixed. Material
    # variables still move under the one saved metric and chart definition.
    ids=np.arange(w.before_contacts,w.size)
    scales=np.r_[np.full(len(w.moves),shape_limit),
                 np.full(w.nx,material_limits[0]),np.full(w.nu,material_limits[1])]
    n=len(ids);I=eye(n);Z=csr_matrix((n,4));lhs=[];rhs=[]
    for value,grad,g in rows:
        ep=np.zeros((len(value),4));ep[:,g]=-1
        lhs.append(hstack((csr_matrix(grad[:,ids]*scales),csr_matrix(ep)),format='csr'))
        rhs.extend(-value)
    base=vstack(lhs,format='csr')
    A=vstack((hstack((base,csr_matrix((base.shape[0],n)))),hstack((I,Z,-I)),hstack((-I,Z,-I))),format='csr')
    sol=linprog(np.r_[np.zeros(n),weight,np.full(n,l1/n)],A_ub=A,b_ub=np.r_[rhs,np.zeros(2*n)],
                bounds=[(-1,1)]*n+[(0,None)]*4+[(0,1)]*n,method='highs')
    if not sol.success:raise ValueError(sol.message)
    dx=np.zeros(w.size);dx[ids]=sol.x[:n]*scales
    return dx,dict(active_columns=n,new_spatial_columns=len(w.moves),epigraph=sol.x[n:n+4].tolist(),rows=len(rhs))
