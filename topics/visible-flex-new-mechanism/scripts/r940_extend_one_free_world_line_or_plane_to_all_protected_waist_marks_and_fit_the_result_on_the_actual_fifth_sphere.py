"""Extend one unknown line or plane coordinate to the whole protected rim.

The finite tests use ordinary positions. They allow independent displacements
at each interior point before a globally integrable physical fit is attempted.
"""
from fractions import Fraction

import numpy as np
from scipy.optimize import lsq_linear
from scipy.sparse import csr_matrix, hstack, vstack
from scipy.sparse.csgraph import dijkstra


def star_dual(offset, squared_budget, axis, plane, iterations=75):
    """Enclose the least maximum squared ball excess by primal and dual values."""
    along = (offset @ axis)[:, None] * axis
    free = offset if plane == 2 else (offset - along if plane else along)
    raw = np.sum(offset * offset, axis=1) - squared_budget
    weights = np.zeros(len(raw))
    weights[np.argmax(raw - np.sum(free * free, axis=1))] = 1.
    for _ in range(iterations):
        shift = weights @ free
        objective = raw - 2. * (free @ shift)
        enter = np.argmax(objective)
        leave = np.argmin(np.where(weights > 0., objective, np.inf))
        improvement = objective[enter] - objective[leave]
        if improvement <= 5.e-13 or enter == leave:
            break
        delta = free[enter] - free[leave]
        limit = weights[leave]
        square = delta @ delta
        step = min(limit, improvement / (2. * square)) if square else limit
        weights[leave] -= step
        weights[enter] += step
    shift = weights @ free
    primal = np.max(raw - 2. * (free @ shift)) + shift @ shift
    dual = weights @ raw - shift @ shift
    return dual, primal, weights, shift


def positive_form(center, anchors, squared_budget, weights, plane):
    """Return the quadratic upper-window form on a common unit axis."""
    weights = weights / weights.sum()
    offsets = anchors - center
    mean = weights @ offsets
    free_budget = weights @ (squared_budget - np.sum(offsets * offsets, axis=1))
    if plane == 2:
        return (free_budget + mean @ mean) * np.eye(3)
    if plane:
        return (free_budget + mean @ mean) * np.eye(3) - np.outer(mean, mean)
    return free_budget * np.eye(3) + np.outer(mean, mean)


def paths_to_center(predecessors, anchor, center):
    path = [int(center)]
    while path[-1] != anchor:
        parent = int(predecessors[anchor, path[-1]])
        if parent < 0 or parent in path:
            raise ArithmeticError('incomplete initial material path')
        path.append(parent)
    return path


def certify_star_combination(material, initial, later, paths, selected, outer, R, plane):
    """Test a finite positive combination for whole coordinate boxes."""
    from flint import arb, ctx
    from r940_enclose_the_winning_off_axis_waist_pair_and_each_short_initial_world_chord_in_the_actual_fifth_cap import ar, hull
    ctx.prec = max(168, ctx.prec)
    support = []
    nodes = set()
    for (site, weight), multiplier in zip(selected, outer):
        use = np.flatnonzero(weight > 0.)
        items = []
        for anchor in use:
            chain = paths_to_center(paths, int(anchor), site)
            nodes.update(chain)
            items.append((chain, float(weight[anchor])))
        support.append((site, items, float(multiplier)))
    nodes = sorted(nodes)
    def succeeds(exponent, epsilon):
        rad = ar(0 if exponent is None else Fraction(1, 1 << exponent))
        def boxes(x):
            return {i: [hull(ar(float(z)) - rad, ar(float(z)) + rad) for z in x[i]] for i in nodes}
        p0, pt = boxes(initial), boxes(later)
        r = ar(R)
        k2 = ar((1 + epsilon) / (1 - epsilon))
        matrix = [[arb(0) for j in range(3)] for i in range(3)]
        edges = {}
        for site, items, multiplier in support:
            mean = [arb(0) for _ in range(3)]
            budget = arb(0)
            total = sum((ar(w) for chain, w in items), arb(0))
            for chain, w in items:
                length = arb(0)
                for i, j in zip(chain, chain[1:]):
                    edge = min(i,j), max(i,j)
                    if edge not in edges:
                        chord = sum(((a-b)**2 for a,b in zip(p0[i],p0[j])),arb(0)).sqrt()
                        if not chord < 2*r:
                            return False
                        edges[edge] = 2*r*(chord/(2*r)).asin()
                    length += edges[edge]
                d = [a-b for a,b in zip(pt[chain[-1]],pt[site])]
                scale = ar(w)/total
                budget += scale*(k2*length**2 - sum((v*v for v in d),arb(0)))
                for i in range(3):
                    mean[i] += scale*d[i]
            if plane:
                budget += sum((v*v for v in mean),arb(0))
            for i in range(3):
                for j in range(3):
                    matrix[i][j] += ar(multiplier)*(budget*(i==j) + (0 if plane == 2 else -1 if plane else 1)*mean[i]*mean[j])
        a,b,c = matrix[0]
        _,d,e = matrix[1]
        f = matrix[2][2]
        return bool(a < 0 and a*d-b*b > 0 and a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b < 0)
    ppm = Fraction(1,10**6)
    if not succeeds(None, ppm):
        return None
    exponent = next((i for i in range(10,63) if succeeds(i,ppm)),None)
    a,b = 0, 1<<22
    for _ in range(22):
        m = (a+b)//2
        if succeeds(None,Fraction(m,1<<22)):
            a=m
        else:
            b=m
    return dict(material=material[nodes].tolist(), initial_world=initial[nodes].tolist(),
                later_world=later[nodes].tolist(), original_node_indices=nodes, weighted_paths=support,
                absolute_coordinate_tolerance_exponent=exponent, epsilon_lower=[a,22],
                conditional_on_true_reach_and_both_position_boxes=True)


def evaluate(parent, current, field, coef, limits, times, clocks, axes, radius, common, dual_rows):
    """Use the same attained sphere and its actual upper paths in all tests."""
    count = 31
    angle = (np.arange(count)+.174)/count
    depth = np.array([0.,.024,.052,.102,.186,.31,.47,.67,.84,.955,.99])
    yy, vv = np.meshgrid(depth,angle,indexing='ij')
    material = np.c_[yy.ravel(),vv.ravel()]
    def points(w,t,ids):
        q = material[ids]
        return common(w,float(t),q[:,0],q[:,1])[0]
    ids = np.arange(len(material))
    x0 = points(current,0.,ids)[:,0]
    length = np.linalg.norm(x0[:,None,:]-x0[None,:,:],axis=2)
    link = (length>0) & (length<1.85*radius)
    length[link] = 2*radius*np.arcsin(length[link]/(2*radius))
    length[~link] = 0
    dist, paths = dijkstra(csr_matrix(length),indices=np.arange(count),return_predecessors=True,directed=False)
    interior = np.flatnonzero(np.all(np.isfinite(dist),axis=0)&(ids>=count))
    if not len(interior):
        return dict(unresolved='no interior site with true paths to the full protected rim'), None
    k2 = 1000001/999999
    limits_sq = k2*dist**2
    directions = np.vstack((np.eye(3),np.array([[np.sqrt(1-z*z)*np.cos(i*2.399963),np.sqrt(1-z*z)*np.sin(i*2.399963),z]
                                                for i,z in enumerate((np.arange(41)+.5)/41)])))
    records, fitting, targets, evidence = [], [], [], []
    coeffs = coef.shape[1]
    for j,(t,clock) in enumerate(zip(times[1:],clocks[1:])):
        actual = points(current,t,ids)[:,0]
        anchors = actual[:count]
        row = dict(time=float(t))
        fits = []
        for plane, name in enumerate(('line','plane','arbitrary_center')):
            axis = axes[min(plane,1)][j]
            all_forms, all_weights = [], []
            candidates = []
            max_gap = 0.
            max_primal = -np.inf
            for site in interior:
                offset = anchors-actual[site]
                allowed = limits_sq[:,site]
                dual,primal,w,shift = star_dual(offset,allowed,axis,plane)
                max_gap = max(max_gap,float(primal-dual))
                max_primal = max(max_primal,float(primal))
                if plane < 2 and primal > 0 and np.linalg.norm(shift) > 1.e-8:
                    candidates.append((float(primal),int(site),shift))
                if dual > (-2.e-3 if plane < 2 else 1.e-8):
                    all_forms.append(positive_form(actual[site],anchors,allowed,w,plane))
                    all_weights.append((int(site),w))
            row[name+'_primal_dual_max_gap']=max_gap
            row[name+'_max_upper_excess']=max_primal
            fits += [(max(v,1.e-8),site,shift,name) for v,site,shift in sorted(candidates,key=lambda a:-a[0])[:5]]
            if all_forms:
                if plane < 2:
                    dual=dual_rows(np.stack(all_forms),directions)
                else:
                    values=np.array([m[0,0] for m in all_forms]); index=np.argmin(values)
                    w=np.zeros(len(values)); w[index]=1.
                    dual=values[index],w
                if dual is not None and dual[0]<-1.e-7:
                    use=np.flatnonzero(dual[1]>1.e-9)
                    cert=certify_star_combination(material,x0,actual,paths,[all_weights[i] for i in use],dual[1][use],radius,plane)
                    if cert:
                        cert['quantity']=('one free world coordinate','two free world coordinates','all three free world coordinates')[plane]
                        row[name+'_all_axes_certificate']=cert
                        evidence.append(cert)
        if fits:
            sites=np.array([s for _,s,_,_ in fits])
            delta=field.columns(points(parent,t,sites))[:,0]
            w=np.sqrt(np.array([v for v,_,_,_ in fits])/max(v for v,_,_,_ in fits))
            a=csr_matrix((delta*w[:,None,None]).reshape(-1,coeffs))
            fitting.append(hstack([v*a for v in clock[1:]],format='csr'))
            targets.append((np.array([v for _,_,v,_ in fits])*w[:,None]).ravel())
        records.append(row)
        current.cache.clear()
        parent.cache.clear()
    proposal=None
    if fitting:
        design=vstack(fitting,format='csr')
        rhs=np.concatenate(targets)
        lo=np.maximum((limits[0]-coef)[1:].ravel(),-.06)
        hi=np.minimum((limits[1]-coef)[1:].ravel(),.06)
        use=hi-lo>1.e-13
        if np.any(use):
            sol=lsq_linear(design[:,use],rhs,bounds=(lo[use],hi[use]),lsq_solver='lsmr',tol=2.e-5,lsmr_tol=2.e-5,lsmr_maxiter=100,max_iter=25)
            d=np.zeros_like(coef)
            d[1:].reshape(-1)[use]=sol.x
            if np.linalg.norm(design@d[1:].ravel()-rhs)<np.linalg.norm(rhs)-1.e-10:
                proposal=coef+d
    return dict(whole_waist_anchors=count,connected_interior_sites=len(interior),phases=records,
                initial_enclosure_requests=evidence,full_upper_windows_only=True),proposal

def spatial_projection(normal, mode):
    if mode == 2:
        return np.eye(3)
    along = np.outer(normal,normal)
    return np.eye(3)-along if mode else along


def physical_contact_rows(z, basis, projection, hull, radius):
    """Differentiate both signed physical cap contacts and the protected cylinder."""
    m=basis.shape[-1]
    D=np.einsum('nsm,ab->nsbma',basis,projection).reshape(len(z),6,3,3*m)
    hull.dvertices=np.zeros((len(hull.vertices),2,3*m))
    hull.dnormals=np.zeros_like(hull.dvertices)
    loss,_,d_loss,*_=hull.price(z,D)
    values=[];loads=[]
    for signed,grad in zip(loss,d_loss):
        ids=np.argsort(signed)[-10:]
        values.extend(1.+signed[ids]);loads.extend(grad[ids])
    X=z[:,0];T=z[:,1:3]
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    inverse=np.linalg.inv(T@T.swapaxes(1,2))
    for reflected in (False,True):
        reflect=np.array([1.,1.,-1. if reflected else 1.])
        d=X[None,:,:]*reflect-X[:,None,:]
        square=np.einsum('ijk,ijk->ij',d,d)
        dot=np.einsum('ij,ikj->ik',n,d)
        valid=square>1.e-12
        for sign in (-1.,1.):
            ray=np.full_like(square,-np.inf)
            np.divide(sign*2*radius*dot,square,where=valid,out=ray)
            flat=np.argsort(ray,axis=None)[-10:]
            i,j=np.unravel_index(flat,ray.shape)
            value=ray[i,j];chord=d[i,j];sq=square[i,j,None]
            unit_load=sign*2*radius*n[i]/sq-2*value[:,None]*chord/sq
            beta=(inverse[i]@(T[i]@chord[:,:,None]))[:,:,0]
            normal_gradient=np.einsum('ni,nim->nm',beta,basis[i,1:3])
            grad=(basis[j,0,:,None]*((unit_load*reflect)@projection)[:,None,:]-
                  basis[i,0,:,None]*(unit_load@projection)[:,None,:]-
                  normal_gradient[:,:,None]*((sign*2*radius/sq)*(n[i]@projection))[:,None,:])
            values.extend(value);loads.extend(grad.reshape(len(i),3*m))
    return np.asarray(values),csr_matrix(np.asarray(loads))


def axis_controls(times, coefficients, normals, t, plane):
    """Interpolate a real density of translations and a continuous line on the upper cap."""
    j=min(len(times)-2,max(0,int(np.searchsorted(times,t,side='right')-1)))
    s=(t-times[j])/(times[j+1]-times[j])
    n=(1.-s)*normals[j]+s*normals[j+1];n=n/np.linalg.norm(n)
    P=spatial_projection(n,plane)
    k=j//2
    a=(t-times[2*k])/(times[2*k+2]-times[2*k])
    return ((1-a)*coefficients[k]+a*coefficients[k+1])@P


class LocalWorldJets:
    """Compact ambient quadratic fields on disjoint balls in the actual upper cap."""
    def __init__(self,base,balls):
        self.base=base;self.balls=[(list(map(float,c)),float(r)) for c,r in balls]
        self.n=base.n+10*len(balls);self.m=base.m
        self.linear=np.vstack(([0.,0.,0.],np.eye(3),np.zeros((6,3))))
        self.hessian=np.zeros((10,3,3));self.degree=np.r_[0,1,1,1,2,2,2,2,2,2]
        for k,(a,b) in enumerate(((0,0),(0,1),(0,2),(1,1),(1,2),(2,2)),4):
            self.hessian[k,a,b]+=1.;self.hessian[k,b,a]+=1.
        rat=lambda x:Fraction.from_float(float(x))
        self.initial_allowed=np.r_[np.arange(base.n)<base.m,np.zeros(10*len(balls),bool)]
        for i,(c,R) in enumerate(balls):
            x=[rat(v) for v in c];r=rat(R);L=rat(base.L[0])
            if r<=0 or x[2]-r<=rat(base.H):raise ValueError('local field enters the protected cylinder slab')
            if r<=L and sum(v*v for v in x)<=(L-r)**2:self.initial_allowed[base.n+10*i:base.n+10*i+10]=True
            for other,D in balls[:i]:
                if sum((v-rat(w))**2 for v,w in zip(x,other))<=(r+rat(D))**2:
                    raise ValueError('the local ambient control balls intersect')
    def __getattr__(self,k):return getattr(self.base,k)
    def scalar_columns(self,z):
        initial=self.base.scalar_columns(z);n=len(z)
        result=np.zeros((n,6,self.n));result[:,:,:self.base.n]=initial
        for i,(c,r) in enumerate(self.balls):
            d=(z[:,0]-np.asarray(c))/r;t=1.-np.einsum('na,na->n',d,d);ids=np.flatnonzero(t>0.)
            if not len(ids):continue
            x=d[ids];g=t[ids];count=len(ids);T=z[ids,1:3]
            p=np.zeros((count,10));p[:,0]=1.
            p+=x@self.linear.T+.5*np.einsum('na,kab,nb->nk',x,self.hessian,x)
            dp=self.linear[None]+np.einsum('kab,nb->nka',self.hessian,x)
            val=g**4;dg=-8*g[:,None]**3*x
            ddg=48*g[:,None,None]**2*x[:,:,None]*x[:,None,:]-8*g[:,None,None]**3*np.eye(3)
            grad=val[:,None,None]*dp+p[:,:,None]*dg[:,None,:]
            H=(val[:,None,None,None]*self.hessian[None]+p[:,:,None,None]*ddg[:,None]+
               np.einsum('na,nkb->nkab',dg,dp)+np.einsum('nka,nb->nkab',dp,dg))/r
            jet=np.empty((count,6,10));jet[:,0]=r*val[:,None]*p
            jet[:,1:3]=np.einsum('nia,nka->nik',T,grad)
            for m,(a,b) in enumerate(((0,0),(0,1),(1,1)),3):
                jet[:,m]=np.einsum('na,nka->nk',z[ids,m],grad)+np.einsum('na,nkab,nb->nk',T[:,a],H,T[:,b])
            result[ids,:,self.base.n+10*i:self.base.n+10*i+10]=jet
        return result

def choose_local_world_balls(world,pole,material,times,common,base,radius):
    """Choose fixed spatial balls from the actual parent metric and both true principal radii."""
    z0=np.concatenate((common(world,0.,*material.T)[0],pole.pole_jet(0.)[None]))
    T0=z0[:,1:3]
    inverse=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    sites=np.vstack((material,[1.,0.]));pools=[[],[],[]]
    for t in times:
        z=np.concatenate((common(world,float(t),*material.T)[0],pole.pole_jet(float(t))[None]))
        T=z[:,1:3];normal=np.cross(T[:,0],T[:,1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        ii=np.einsum('nki,ni->nk',z[:,3:],normal)[:,[0,1,1,2]].reshape(-1,2,2)
        inv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        shape=radius*np.linalg.eigvalsh(inv@ii@inv.swapaxes(1,2))
        E=inverse@T;gram=np.linalg.eigvalsh(E@E.swapaxes(1,2))-1.
        error=np.max(abs(gram),axis=1)
        for group,(score,position) in enumerate(((error,z[:,0]),(error,z0[:,0]),(np.max(abs(shape),axis=1),z[:,0]))):
            mask=position[:,2]>base.H+.04*radius
            if group==1 or t==0.:mask&=np.linalg.norm(position,axis=1)<base.L[0]-.04*radius
            ids=np.flatnonzero(mask)
            for i in ids[np.argsort(score[ids])[-16:]]:
                pools[group].append((float(score[i]),float(t),sites[i].tolist(),position[i].copy()))
    balls=[];details=[]
    for label,options in zip(('full metric at its late section','initial section at a material metric peak','absolute principal curvature'),pools):
        for cost,t,site,center in sorted(options,key=lambda u:-u[0]):
            if cost<=0:break
            rad=min(.55*radius,.7*(center[2]-base.H))
            if label.startswith('initial') or t==0.:rad=min(rad,.7*(base.L[0]-np.linalg.norm(center)))
            for p,R in balls:rad=min(rad,.8*(np.linalg.norm(center-p)-R))
            if rad<=.025*radius:continue
            balls.append((center.tolist(),float(rad)))
            details.append(dict(quantity=label,parent_peak=cost,time=t,material=site,center=center.tolist(),radius=float(rad)))
            break
    return balls,details


def initial_columns(field):
    return getattr(field,'initial_allowed',np.arange(field.n)<field.m)


def field_lipschitz(field,C):
    """Outward rational derivative bound for each literal angular partition layer."""
    from math import isqrt
    def q(x):return Fraction.from_float(float(x))
    def root(z):
        if not z:return Fraction()
        den=1<<70;n=isqrt((z.numerator*den**2)//z.denominator)
        return Fraction(n+int(n*n*z.denominator<z.numerator*den**2),den)
    if isinstance(field,LocalWorldJets):
        base_bound=field_lipschitz(field.base,C[:,:field.base.n])
        extra=Fraction()
        for i in range(len(field.balls)):
            cols=C[:,field.base.n+10*i:field.base.n+10*i+10]
            for knot in cols:
                bound=sum((2+int(d))*root(sum(q(x)**2 for x in v)) for d,v in zip(field.degree,knot))
                extra=max(extra,bound)
        return base_bound+extra
    axes=[[q(x) for x in e] for e in field.e]
    axis_diameter=root(max(sum((x-y)**2 for x,y in zip(a,b)) for i,a in enumerate(axes) for b in axes[i:]))
    axis_norm=max(Fraction(1),root(max(sum(x*x for x in e) for e in axes)))
    simple=[Fraction() for _ in C];sharp=[Fraction() for _ in C]
    for j,(size,(low,high),rate,amp) in enumerate(zip(field.L,field.windows,field.angular_rate,field.amplitude)):
        L,a,b,k=q(size),q(low),q(high),q(rate)
        rows=[[[q(x) for x in v] for v in knot] for knot in C[:,j*field.m:(j+1)*field.m]]
        if a>=L:continue
        # Where the height window is active, this also bounds the radial cutoff.
        g=(1-a*a/(L*L))**3
        radial=Fraction(96,125)*root(Fraction(5))/L
        vertical=15*b*g/(4*(b*b-a*a))
        # The radial and vertical cutoff gradients make a non-positive angle
        # product when their heights increase and their radii decrease.
        cutoff=root(radial*radial+vertical*vertical)
        # max_{0<t<=1} smootherstep(t^2)/t occurs at t^2=5/6.
        angular=g*Fraction(625,648)*root(Fraction(6,5))*k*axis_diameter/(4*b)
        for i,knot in enumerate(rows):
            M=root(max(sum(x*x for x in v) for v in knot))
            diameter=root(max(sum((x-y)**2 for x,y in zip(v,w)) for j,v in enumerate(knot) for w in knot[j:]))
            l1=max(sum(map(abs,v)) for v in knot)
            simple[i]+=q(amp)*l1*(6/L+15*b/(4*(b*b-a*a))+15*k*axis_norm/(4*b))
            sharp[i]+=q(amp)*(M*cutoff+diameter*angular)
    # Each sum is convex on every linear coefficient-time segment, even when
    # the material-independent projection varies within that segment.
    return min(max(simple),max(sharp))

class ProjectedMaterialPaths:
    """Keep the same physical projection axis along an entire protected-rim path."""
    def __init__(self, auxiliary, samples, polar, field, times, radius):
        import json
        data=json.loads(next(auxiliary.rglob('proved_all_waist_distance_star_of_the_actual_initial_world_and_true_terminal_chord.json')).read_text())
        nodes={};chains=set()
        for stage in data['stages']:
            for path in stage.get('supporting_paths',[]):
                seq=[]
                for y,v in path['material_points']:
                    p=(float(y),float(Fraction(v))%1. if float(y)<1. else 0.)
                    i=nodes.setdefault(p,len(nodes))
                    if not seq or seq[-1]!=i:seq.append(i)
                if len(seq)>=2:chains.add(min(tuple(seq),tuple(reversed(seq))))
        if not chains:raise ValueError('the archived protected-rim routes are empty')
        self.xy=np.asarray(list(nodes));self.chains=[np.array(route) for route in sorted(chains)]
        self.x=[];self.b=[];self.r=radius;self.k2=1000001/999999
        u=self.xy[:,0]<1.
        for t in times:
            z=np.empty((len(nodes),6,3))
            if np.any(u):z[u]=samples(t,self.xy[u])
            if np.any(~u):z[~u]=polar.pole_jet(t)
            self.x.append(z[:,0].copy());self.b.append(field.scalar_columns(z)[:,0].copy())
        self.witnesses=[];self.phases=[]

    def calculate(self, start, end):
        """Return scalar route prices at fixed genuine endpoints and fixed rays.
        
        For a fixed unit e all admissible increments transverse to e are disks.
        A positive weighted quadratic tests their exact Minkowski sum. Values are
        normalized by a fixed length scale before being differentiated.
        """
        from numpy.linalg import eigh
        out=[];skipped=0
        for index,ids in enumerate(self.chains):
            d0=np.diff(start[ids],axis=0);d=np.diff(end[ids],axis=0)
            initial_length=np.linalg.norm(d0,axis=1)
            if np.min(initial_length)<1.e-12 or np.max(initial_length)>=2*self.r*(1.-1.e-9):
                skipped+=1;continue
            length=2*self.r*np.arcsin(initial_length/(2*self.r))
            sk=self.k2*length**2;w=d.sum(axis=0);D2=sk.sum() if len(d)==1 else self.k2*length.sum()**2
            # The largest unrestricted scalar projection on one edge is its full chord.
            k=int(np.argmax(np.sum(d*d,axis=1)/sk))
            edge=d[k];ne=np.linalg.norm(edge)
            if ne>0:out.append((float(ne**2/sk[k]-1.),index,k,edge/ne,None,float(sk[k])))
            def matrix(u):
                centered=d-u[:,None]*w
                return (w@w-sk@(1./u))*np.eye(3)+(centered.T/u)@centered
            def keep(e,u):
                M=matrix(u)
                out.append((float(e@M@e/D2),index,-1,e.copy(),u.copy(),float(D2)))
            # Each saved ray and positive weight is an admissible finite witness,
            # irrespective of convergence of the search for additional witnesses.
            guesses=list(np.eye(3))
            if np.linalg.norm(w)>1.e-14:guesses.append(w/np.linalg.norm(w))
            for e in guesses:
                for _ in range(6):
                    remain=(sk-(d@e)**2)/sk
                    weights=np.sqrt(sk*np.maximum(remain,1.e-5));weights/=weights.sum()
                    eigen,rays=eigh(matrix(weights))
                    new=rays[:,-1];new=new if new@e>=0 else -new
                    if np.linalg.norm(new-e)<2.e-8:break
                    e=new
                keep(new,weights)
        out.sort(key=lambda row:-row[0])
        return out,skipped

    def prepare(self,j):
        if len(self.witnesses)!=j:raise RuntimeError('path phases must be installed in real time order')
        out,bad=self.calculate(self.x[0],self.x[j])
        # Preserve distinct node sequences and distinct single-edge or whole-path rows.
        selected=[];seen=set()
        for row in out:
            key=(row[1],row[2])
            if key in seen:continue
            selected.append(row);seen.add(key)
            if len(selected)>=12:break
        self.witnesses.append(selected)
        summary=dict(missing_long_or_zero_edge_chains=bad,valid_route_witnesses=len(out))
        if selected:
            p,i,k,e,weights,size=selected[0]
            summary.update(max_normalized_squared_excess=float(p),material_route=self.xy[self.chains[i]].tolist(),
                           edge=k,axis=e.tolist(),edge_weights=None if weights is None else weights.tolist())
        if j==1 and selected:
            m=self.b[0].shape[1]
            d0=.1*np.sin(np.arange(3*m).reshape(m,3)+.21)
            dt=.1*np.cos(np.arange(3*m).reshape(m,3)+.31)
            _,g0,gt=self.values(j)
            exact=np.asarray(g0)@d0.ravel()+np.asarray(gt)@dt.ravel()
            error=np.inf
            for h in (2.e-7,1.e-7,5.e-8,2.e-8):
                vp,_,_=self.values(j,h*d0,h*dt);vm,_,_=self.values(j,-h*d0,-h*dt)
                if len(vp)!=len(exact) or len(vm)!=len(exact):continue
                fd=(np.asarray(vp)-np.asarray(vm))/(2*h)
                error=min(error,float(np.max(abs(fd-exact)/(1+abs(exact)))))
            summary['independent_finite_difference_error']=error
            if not np.isfinite(error) or error>2.e-4:
                raise ArithmeticError(('moving two-end route derivative',error))
        self.phases.append(summary)

    def plane_cost(self,j,rays):
        """Eliminate all free transverse vertex coordinates for each actual route."""
        result=np.full(len(rays),-np.inf)
        for ids in self.chains:
            d0=np.diff(self.x[0][ids],axis=0);d=np.diff(self.x[j][ids],axis=0)
            a=np.linalg.norm(d0,axis=1)/(2*self.r)
            if np.min(a)<=1.e-10 or np.max(a)>=1.-1.e-9:continue
            budget=self.k2*(2*self.r*np.arcsin(a))**2
            fixed=d@rays.T
            edge=np.max(fixed**2/budget[:,None]-1.,axis=0)
            w=d.sum(axis=0);rad=np.sqrt(np.maximum(0.,budget[:,None]-fixed**2)).sum(axis=0)
            close=(w@w-(rays@w)**2-rad**2)/np.sqrt(budget).sum()**2
            result=np.maximum(result,np.where(edge>0,edge,np.maximum(edge,close)))
        return result

    def values(self,j,c0=None,ct=None,positions=None):
        if positions is None:
            points0=self.x[0] if c0 is None else self.x[0]+self.b[0]@c0
            pointst=self.x[j] if ct is None else self.x[j]+self.b[j]@ct
        else:points0,pointst=positions
        values=[];g0=[];gt=[]
        for old,i,k,e,weight,size in self.witnesses[j]:
            ids=self.chains[i]
            if k>=0:ids=ids[k:k+2]
            d0=np.diff(points0[ids],axis=0);d=np.diff(pointst[ids],axis=0)
            a=np.linalg.norm(d0,axis=1)/(2*self.r)
            if np.max(a)>=1. or np.min(a)<=0.:
                if c0 is not None:continue
                raise ValueError('short-chord margin lost at its stored base')
            length=2*self.r*np.arcsin(a)
            inv=np.ones(1) if k>=0 else 1./weight
            p=d@e
            penalty=float((p*p-self.k2*length**2)@inv)
            late=2*inv[:,None]*p[:,None]*e
            if k<0:
                w=d.sum(axis=0);transverse=w-(w@e)*e
                penalty+=transverse@transverse;late=late+2*transverse
            initial=(-2*self.k2*length*inv/(2*self.r*a*np.sqrt(1.-a*a)))[:,None]*d0
            values.append(penalty/size)
            if c0 is None:
                g0.append((np.diff(self.b[0][ids],axis=0).T@initial/size).reshape(-1))
                gt.append((np.diff(self.b[j][ids],axis=0).T@late/size).reshape(-1))
        return values,g0,gt


class SharedPathNetwork:
    """One planar position per distinct material site, including branch points."""
    def __init__(self, paths):
        from scipy.sparse.csgraph import connected_components
        self.paths=paths
        edges=sorted({(min(a,b),max(a,b)) for chain in paths.chains for a,b in zip(chain,chain[1:])})
        edge=np.asarray(edges,int)
        initial=paths.x[0]
        ratio=np.linalg.norm(initial[edge[:,1]]-initial[edge[:,0]],axis=1)/(2*paths.r)
        good=(ratio>1.e-9)&(ratio<1.-1.e-8)
        self.edges=edge[good];ratio=ratio[good];self.budget=paths.k2*(2*paths.r*np.arcsin(ratio))**2
        n=len(initial);ne=len(ratio);k=np.arange(ne)
        self.inc=csr_matrix((np.r_[-np.ones(ne),np.ones(ne)],(np.r_[k,k],np.r_[self.edges[:,0],self.edges[:,1]])),shape=(ne,n))
        adjacency=self.inc.T@self.inc
        nc,labels=connected_components(adjacency,directed=False)
        fixed=set(int(i) for route in paths.chains for i in route[[0,-1]])
        # With no prescribed vertex in a component its planar translation is free.
        # Fix one gauge point there. Isolated vertices produce zero energy.
        for label in set(range(nc))-{int(labels[i]) for i in fixed}:fixed.add(int(np.flatnonzero(labels==label)[0]))
        marked=sorted({int(i) for route in paths.chains for i in route[[0,-1]]})
        self.true_anchors=np.asarray(marked,int);self.free_heights=np.asarray(sorted(set(range(n))-set(marked)),int)
        if any(np.max(abs(b[marked]))>1.e-11 for b in paths.b):
            raise ArithmeticError('a protected route endpoint moves under the proposed world field')
        self.free=np.asarray(sorted(set(range(n))-fixed),int)
        self.anchored=np.asarray(sorted(fixed),int)
        self.aid=self.inc[:,self.anchored];self.fid=self.inc[:,self.free]
        self.targets={};self.neighbours=[[] for _ in range(n)]
        for k,(i,j) in enumerate(self.edges):
            self.neighbours[i].append((int(j),k));self.neighbours[j].append((int(i),k))

    def weighted(self,j,mass):
        from scipy.sparse.linalg import splu
        weight=mass/self.budget
        weight=np.maximum(weight,max(weight)*1.e-9);weight/=weight@self.budget
        y=self.paths.x[j];H=y.copy()
        if len(self.free):
            forcing=self.aid@y[self.anchored]
            L=self.fid.T@self.fid.multiply(weight[:,None])
            H[self.free]=splu(L.tocsc()).solve(-(self.fid.T@(weight[:,None]*forcing)))
        dh=self.inc@H;dy=self.inc@y
        e=dh.T@(weight[:,None]*dh)
        rest=dy-dh
        matrix=(np.trace(e)-weight@self.budget)*np.eye(3)+rest.T@(weight[:,None]*rest)
        return H,dh,dy,weight,matrix

    def select(self,j,axes,base_score):
        """Each harmonic interpolation supplies a whole-axis quadratic form."""
        if not len(self.budget):return int(np.argmin(base_score)),dict(no_valid_short_edges=True)
        y=self.paths.x[j];dy=self.inc@y;old=np.sum(dy*dy,axis=1)/self.budget
        mass0=np.ones_like(old);mass0/=len(mass0)
        weights=[mass0,(old+.1)**2/np.sum((old+.1)**2)]
        first=self.weighted(j,mass0)
        forms=[first[-1]];states=[first];best_index=0
        def prices(H,dh,dy,e):
            # Project one shared planar embedding, restoring every old scalar height.
            high=dy@e;cart=dh-(dh@e)[:,None]*e+high[:,None]*e
            return np.sum(cart*cart,axis=1)/self.budget,cart
        for _ in range(16):
            state=self.weighted(j,weights[-1]);states.append(state)
            H,dh,dy,weight,M=state;forms.append(M)
            lower=np.max([np.einsum('ia,ab,ib->i',axes,m,axes) for m in forms],axis=0)
            best_index=int(np.argmin(np.maximum(base_score,lower)))
            price,cart=prices(H,dh,dy,axes[best_index])
            # Mirror ascent stays strictly feasible in the edge-weight simplex.
            spread=max(.01,float(np.ptp(price)))
            new_mass=weight*self.budget*np.exp(np.clip(2.*(price-price.mean())/spread,-3.,3.))
            weights.append(.999*new_mass/new_mass.sum()+.001*mass0)
        e=axes[best_index];best_upper=np.inf;best_lower=-np.inf;best_cart=None
        states.append(self.weighted(j,weights[-1]))
        for H,dh,dy,weight,M in states:
            price,cart=prices(H,dh,dy,e)
            best_lower=max(best_lower,float(e@M@e+1.))
            if price.max()<best_upper:
                best_upper=float(price.max());best_cart=cart
        if best_lower>best_upper+2.e-6*(1.+best_upper):
            raise ArithmeticError('contradictory weighted graph and primal network prices')
        self.targets[j,1]=(best_cart,e)
        return best_index,dict(valid_edges=len(self.edges),material_vertices=len(y),fixed_and_gauge_vertices=len(self.anchored),
                               selected_axis=e.tolist(),weighted_dirichlet_lower=best_lower,
                               achieved_shared_vertex_upper=best_upper,physical_parent_upper=float(old.max()),
                               best_ray_in_finite_axis_table=best_index,numerical_condition_on_initial_reach=True)

    def scalar_envelope(self,seed,initial,edge_cost):
        """Compute min_j(initial_j + graph_distance(j,i)) for every vertex."""
        import heapq
        dist=np.full(len(self.paths.xy),np.inf);heap=[]
        for i,x in zip(seed,initial):
            dist[i]=x;heap.append((float(x),int(i)))
        heapq.heapify(heap)
        while heap:
            u,i=heapq.heappop(heap)
            if u>dist[i]:continue
            for j,k in self.neighbours[i]:
                score=u+edge_cost[k]
                if score<dist[j]:
                    dist[j]=score;heapq.heappush(heap,(score,j))
        return dist

    def scalar_fit(self,j,e):
        y=self.paths.x[j];old=y@e;d=self.inc@y;vertical=d@e
        transverse=np.sum((d-vertical[:,None]*e)**2,axis=1)
        upper=float(np.max((transverse+vertical**2)/self.budget))*(1.+3.e-12)+1.e-13
        lower=float(np.max(transverse/self.budget));a=self.true_anchors
        def radii(p):return np.sqrt(np.maximum(0.,p*self.budget-transverse))
        for _ in range(25):
            mid=(lower+upper)/2;bound=self.scalar_envelope(a,old[a],radii(mid))
            if np.max(old[a]-bound[a])<=1.e-13:upper=mid
            else:lower=mid
        cost=radii(max(1.,upper)*(1.+1.e-10))
        hi=self.scalar_envelope(a,old[a],cost);lo=-self.scalar_envelope(a,-old[a],cost)
        # Find the closest registered heights to the old world in sup norm.
        radius=max(0.,float(np.max(old-hi)),float(np.max(lo-old)))
        free=self.free_heights
        if len(free):
            own=self.scalar_envelope(free,old[free],cost)
            radius=max(radius,.5*float(np.max(old[free]-own[free])))
        window=np.full(len(old),radius+1.e-13);window[a]=0.
        all_ids=np.arange(len(old))
        hi=self.scalar_envelope(all_ids,old+window,cost)
        lo=-self.scalar_envelope(all_ids,-old+window,cost)
        new=(hi+lo)/2
        if np.max(abs(new[a]-old[a]))>1.e-8 or np.max(lo-hi)>2.e-8:
            raise ArithmeticError('the completed graph heights disagree on a shared vertex')
        new[a]=old[a]
        cart=d+((self.inc@new)-vertical)[:,None]*e
        applied=float(np.max(np.sum(cart*cart,axis=1)/self.budget))
        return lower,upper,applied,float(np.max(abs(new-old))),cart

    def select_line(self,j,axes,metric):
        if not len(self.budget):return int(np.argmin(metric)),dict(no_valid_short_edges=True)
        dy=self.inc@self.paths.x[j]
        transverse=np.maximum(0.,np.sum(dy*dy,axis=1)[:,None]-(dy@axes.T)**2)
        bound=np.maximum(metric,np.max(transverse/self.budget[:,None],axis=0)-1.)
        candidates=np.unique(np.r_[0,np.argsort(bound)[:5]])
        result=[]
        for i in candidates:
            low,high,actual,dist,cart=self.scalar_fit(j,axes[i])
            result.append((max(float(metric[i]),high-1.),int(i),low,high,actual,dist,cart))
        _,best,low,high,actual,dist,cart=min(result,key=lambda x:x[0])
        self.targets[j,0]=(cart,axes[best])
        return best,dict(axis=axes[best].tolist(),numerical_fixed_axis_minimum_squared_edge_ratio=[low,high],
                         actual_shared_heights_upper=actual,largest_absolute_world_displacement=dist,
                         screened_axes=len(axes),completed_axes=len(candidates))

    def direction(self,j,projection,mode):
        """Target only actual overlength edges that the shared graph improves."""
        if (j,mode) not in self.targets:return None
        cart,_=self.targets[j,mode]
        dy=self.inc@self.paths.x[j];length=np.sqrt(self.budget)
        diff=dy-cart
        aligned=diff@projection;distance=np.linalg.norm(aligned,axis=1)
        old=np.linalg.norm(dy,axis=1);new=np.linalg.norm(cart,axis=1)
        reduction=np.minimum.reduce((distance,old-new,old-length))
        good=np.flatnonzero(reduction>1.e-8*length)
        if not len(good):return None
        ids=good[np.argsort(reduction[good]/length[good])[-12:]]
        unit=aligned[ids]/distance[ids,None];span=(self.inc@self.paths.b[j])[ids]
        loads=(span[:,:,None]*unit[:,None,:]/length[ids,None,None]).reshape(len(ids),-1)
        return reduction[ids]/length[ids],csr_matrix(loads)

def apply_world_correction(field,z,one_step,steps,first_basis=None):
    """A fixed integer composition of literal C2 near-identity world maps."""
    out=z
    for i in range(steps):
        basis=first_basis if i==0 and first_basis is not None else field.scalar_columns(out)
        out=out+basis@one_step
    return out


def finite_geometric_supports(z, basis, transform, projection, radius, focal_slack, contact_slack):
    """Finite-step supports at deformed principal directions and deformed contact pairs."""
    T=z[:,1:3];P=projection
    A=basis@transform;new=z+A;Tn=new[:,1:3]
    g=T@T.swapaxes(1,2);gn=Tn@Tn.swapaxes(1,2)
    normal=np.cross(Tn[:,0],Tn[:,1]);normal/=np.maximum(np.linalg.norm(normal,axis=1),1.e-20)[:,None]
    ii=np.einsum('nik,nk->ni',new[:,3:],normal)[:,[0,1,1,2]].reshape(-1,2,2)
    # A tiny old metric stabilizes the test-direction selection even when a
    # proposed immersion is nearly singular. Each selected direction is valid.
    hi=np.linalg.inv(np.linalg.cholesky(gn+1.e-8*g))
    _,vec=np.linalg.eigh(hi@ii@hi.swapaxes(1,2));vec=hi.swapaxes(1,2)@vec
    out=[]
    for v in vec.transpose(2,0,1):
        tangent=np.einsum('ni,nia->na',v,T);sq=np.sum(tangent*tangent,axis=1)
        v=v/np.sqrt(sq[:,None]);tangent=tangent/np.sqrt(sq[:,None])
        vv=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
        acceleration=np.einsum('ni,nia->na',vv,z[:,3:])
        beta=np.linalg.solve(g,(T@acceleration[:,:,None]))[:,:,0]
        H=acceleration-np.einsum('ni,nia->na',beta,T)
        Hcols=np.einsum('ni,nim->nm',vv,basis[:,3:])-np.einsum('ni,nim->nm',beta,basis[:,1:3])
        H=H+Hcols@transform
        d1=np.einsum('ni,nim->nm',v,basis[:,1:3])
        norm=np.linalg.norm(H,axis=1);grad_dir=H/np.maximum(norm,1.e-24)[:,None]
        val=radius*norm-1.-2*np.einsum('na,na->n',tangent,d1@transform)
        choose=np.flatnonzero(val>focal_slack+2.e-7);choose=choose[np.argsort(val[choose])[-5:]]
        if len(choose):
            jac=radius*Hcols[choose,:,None]*(grad_dir[choose]@P)[:,None,:]-2*d1[choose,:,None]*(tangent[choose]@P)[:,None,:]
            out.append((1,val[choose],csr_matrix(jac.reshape(len(choose),-1))))
    if contact_slack is None:return out
    for reflected in (False,True):
        R=np.array([1.,1.,-1. if reflected else 1.]);X=new[:,0]
        d=X[None]*R-X[:,None]
        ss=np.einsum('ija,ija->ij',d,d);dot=np.einsum('ia,ija->ij',normal,d)
        ray=np.divide(2*radius*dot,ss,out=np.zeros_like(ss),where=ss>1.e-12)
        for sign in (-1.,1.):
            a,b=np.unravel_index(np.argsort(sign*ray,axis=None)[-5:],ray.shape)
            base=z[b,0]*R-z[a,0];den=np.sum(base*base,axis=1)
            ok=den>1.e-10
            if not np.any(ok):continue
            a,b,base,den=a[ok],b[ok],base[ok],den[ok]
            chord=d[a,b]
            beta=np.einsum('nij,nj->ni',np.linalg.pinv(Tn[a].swapaxes(1,2)),chord)
            rem=chord-np.einsum('ni,nia->na',beta,Tn[a])
            nrm=np.linalg.norm(rem,axis=1);u=rem/np.maximum(nrm,1.e-24)[:,None]
            lin=den+2*np.einsum('ni,ni->n',base,chord-base)
            val=(2*radius*nrm-lin)/den
            keep=val>contact_slack+2.e-7
            if not np.any(keep):continue
            direction=2*radius*u-2*base;fold=np.einsum('ni,nim->nm',beta,basis[a,1:3])
            jac=(basis[b,0,:,None]*((direction*R)@P)[:,None,:]-
                 basis[a,0,:,None]*(direction@P)[:,None,:]-
                 2*radius*fold[:,:,None]*(u@P)[:,None,:])/den[:,None,None]
            out.append((2,val[keep],csr_matrix(jac[keep].reshape(sum(keep),-1))))
    return out


def complete_axis_worlds(parent,field,radial_coeff,material,times,selected,common,r,waist,tensor,polar,checkpoint,move_initial=False,route_source=None,retained=None):
    """Solve in finite translations on the selected physical spatial subspaces.

    Both protected waist collars stay fixed. When the initial ball is released,
    all late phases share its actual new induced metric. The south cap uses the
    reflected physical correction.
    """
    from scipy.optimize import linprog
    from scipy.sparse import eye as speye
    times=np.asarray(times);knots=times[::2]
    if len(times)!=2*len(knots)-1:
        raise ValueError('complete axis clocks require midpoint knots')
    m=field.n;first=0 if move_initial else 1
    report=dict(radial_parent_coefficients=radial_coeff.tolist(),times=times.tolist(),
                upper_cap_basis='RadialFields.scalar_columns',initial_coefficients_fixed_zero=not move_initial)
    if isinstance(field,LocalWorldJets):
        report['local_world_balls']=field.balls
        report['upper_cap_basis']='RadialFields plus disjoint compact Cartesian quadratic jets'
    if move_initial:
        L=Fraction.from_float(float(field.L[0]));outer=max(field.outer,L)
        if 2*L>field.cap or L+outer>field.cap:raise ValueError('the free initial ball does not preserve the diameter bound')
        report['initial_ball']=dict(radius=str(L),outer_bound=str(outer),diameter_upper=str(field.cap),
                                    metric='pullback of the changed initial position')
    def samples(t,xy):
        return np.concatenate([common(parent,float(t),a[:,0],a[:,1])[0] for a in np.array_split(xy,max(1,int(np.ceil(len(xy)/280))))])
    paths=None;network=None
    if route_source is not None:
        paths=ProjectedMaterialPaths(route_source,samples,polar,field,times,r)
        network=SharedPathNetwork(paths)
        for j in range(len(times)):paths.prepare(j)
        report['registered_short_chord_paths_conditional_on_initial_reach']={'target_radius':float(r),'phases':paths.phases}
        checkpoint(report)
    data=[samples(t,material) for t in times]
    init=data[0];T0=init[:,1:3];iv0=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    if paths is not None and len(selected)>1 and retained is None:
        oldaxes=np.asarray(selected[1]);oldaxes=oldaxes if len(oldaxes)==len(times) else np.vstack((oldaxes[0],oldaxes))
        h=(np.arange(94)+.5)/94;az=2.399963229728653*np.arange(94)
        grid=np.vstack((np.eye(3),np.c_[np.sqrt(1-h*h)*np.cos(az),np.sqrt(1-h*h)*np.sin(az),h]))
        selected=list(selected);newaxes=[oldaxes[0]];axis_info=[]
        oldline=np.asarray(selected[0]);oldline=oldline if len(oldline)==len(times) else np.vstack((oldline[0],oldline))
        newlines=[oldline[0]];lines_info=[]
        for j in range(1,len(times)):
            rays=np.vstack((oldaxes[j],grid))
            E=iv0@data[j][:,1:3]
            g=np.max(np.sum((E@rays.T)**2,axis=1),axis=0)-1.-1.e-6
            p=paths.plane_cost(j,rays)
            score=np.maximum(g,p)
            a,net=network.select(j,rays,score);newaxes.append(rays[a])
            line_rays=np.vstack((oldline[j],grid))
            # A rank-one free height can repair the smaller planar eigenvalue.
            # Its pointwise optimal Gram error is |largest_planar_eigenvalue-1|.
            line_price=[]
            full=E@E.swapaxes(1,2)
            for ray in line_rays:
                height=E@ray
                fixed=full-height[:,:,None]*height[:,None,:]
                line_price.append(float(np.max(abs(np.linalg.eigvalsh(fixed)[:,-1]-1.))))
            hit,rec=network.select_line(j,line_rays,np.asarray(line_price))
            newlines.append(line_rays[hit]);lines_info.append(dict(time=float(times[j]),**rec))
            axis_info.append(dict(time=float(times[j]),axis=rays[a].tolist(),projection_gram_excess=float(g[a]),
                                  protected_route_excess=float(p[a]) if np.isfinite(p[a]) else None,
                                  original_cost=float(score[0]),selected_cost=float(score[a]),shared_vertex_network=net))
        selected[1]=newaxes;selected[0]=newlines
        report['line_axis_and_one_nearest_scalar_height_at_every_shared_vertex']=lines_info
        report['plane_axis_selected_against_true_chains_and_pointwise_unchanged_height']=axis_info
        checkpoint(report)
    def clearance(z,z0,sites=None):
        T=z[:,1:3];T0=z0[:,1:3];iv=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));u=iv@T
        spectrum=np.linalg.eigvalsh(u@u.swapaxes(1,2))-1.
        gram=float(abs(spectrum).max())
        no=np.cross(T[:,0],T[:,1]);no/=np.linalg.norm(no,axis=1)[:,None]
        ii=np.einsum('nki,ni->nk',z[:,3:],no)[:,[0,1,1,2]].reshape(-1,2,2)
        h=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        curvature=r*np.linalg.eigvalsh(h@ii@h.swapaxes(1,2))
        focal=float(abs(curvature).max())
        if sites is not None:
            for table in (spectrum,curvature):
                sites.update(np.argsort(table[:,0])[:2].tolist());sites.update(np.argsort(table[:,-1])[-2:].tolist())
        B=z[:,0];allp=np.vstack((B,B*np.array([1.,1.,-1.])))
        far=0.;contacts=[]
        for i in range(0,len(B),80):
            d=allp[None]-B[i:i+80,None];sq=np.einsum('nki,nki->nk',d,d)
            dot=np.einsum('nki,ni->nk',d,no[i:i+80])
            price=np.divide(2*r*abs(dot),sq,out=np.zeros_like(sq),where=sq>1.e-12)
            far=max(far,float(price.max()))
            if sites is not None:
                signed=np.sign(dot)*price
                for sign in (-1.,1.):
                    a,b=np.unravel_index(np.argmax(sign*signed),signed.shape)
                    contacts.append((float(sign*signed[a,b]),sign,i+int(a),int(b)%len(B)))
        if sites is not None:
            for sign in (-1.,1.):
                for _,_,a,b in sorted([q for q in contacts if q[1]==sign],reverse=True)[:2]:sites.update((a,b))
        return np.array([gram,focal,far])
    def fit(plane,axes):
        normals=np.array(axes if len(axes)==len(times) else np.vstack((axes[0],axes)),float,copy=True)
        if normals.shape!=(len(times),3):raise ValueError('an actual set of free world axes is missing')
        for j in range(1,len(normals)):
            if normals[j]@normals[j-1]<0:normals[j]*=-1
        # Validate each literal pair before normalizing its entire interpolating segment.
        exact=lambda u: Fraction.from_float(float(u))
        for a,b in zip(normals,normals[1:]):
            if min(sum(exact(v)**2 for v in row) for row in (a,b))<Fraction(3,4) or sum(exact(v)*exact(w) for v,w in zip(a,b)) < Fraction(-1,4):
                raise ArithmeticError('an interpolated literal free axis may vanish')
        use_paths=bool(plane==2 and paths is not None and any(paths.witnesses[1:]))
        use_plane_graph=bool(plane in (0,1) and network is not None and network.targets)
        groups=4 if use_paths else 3 if plane==2 or use_plane_graph else 2
        rows=[[] for _ in range(groups)];vals=[[] for _ in range(groups)]
        scal0=field.scalar_columns(init);finite_gram_data=[]
        proj0=spatial_projection(normals[0],plane)
        for j,z in enumerate(data[first:],first):
            t=times[j];kk=min(j//2,len(knots)-2)
            w=np.zeros(len(knots));a=(t-knots[kk])/(knots[kk+1]-knots[kk]);w[kk]=1-a;w[kk+1]=a
            P=spatial_projection(normals[j],plane)
            T=z[:,1:3];g=T@T.swapaxes(1,2);iv=np.linalg.inv(np.linalg.cholesky(g))
            n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
            ii=np.einsum('nji,ni->nj',z[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
            scal=field.scalar_columns(z)
            if route_source is not None and move_initial:
                finite_gram_data.append((j,w[first:].copy(),P.copy(),z,scal))
            for typ,h,G in ((0,iv0,g),(1,iv,ii)):
                if typ==0 and j==0:continue
                lam,E=np.linalg.eigh(h@G@h.swapaxes(1,2));E=h.swapaxes(1,2)@E
                for v,value in zip(E.transpose(2,0,1),lam.T):
                    tangent=np.einsum('ni,nij->nj',v,T)
                    grad=np.einsum('ni,nij->nj',v,scal[:,1:3])
                    DG=2*grad[:,:,None]*(tangent@P)[:,None,:]
                    if typ==0:
                        price=value-1.;jac=DG
                    else:
                        vv=np.column_stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2))
                        acceleration=np.einsum('ni,nij->nj',vv,z[:,3:])
                        link=np.linalg.solve(g,(T@acceleration[:,:,None]))[:,:,0]
                        D2=np.einsum('ni,nij->nj',vv,scal[:,3:])-np.einsum('ni,nij->nj',link,scal[:,1:3])
                        price=r*value;jac=r*(D2[:,:,None]*(n@P)[:,None]-value[:,None,None]*DG)
                    for sign in (-1.,1.):
                        ii0=np.argsort(sign*price)[-16:];unweighted=csr_matrix(sign*jac[ii0].reshape(len(ii0),-1))
                        blocks=[u*unweighted for u in w[first:]]
                        if typ==0 and move_initial:
                            base_tangent=np.einsum('ni,nij->nj',v[ii0],T0[ii0])@proj0
                            base_gradient=np.einsum('ni,nij->nj',v[ii0],scal0[ii0,1:3])
                            initial_derivative=-2*sign*value[ii0,None,None]*base_gradient[:,:,None]*base_tangent[:,None,:]
                            blocks[0]=blocks[0]+csr_matrix(initial_derivative.reshape(len(ii0),-1))
                        rows[typ].append(hstack(blocks,format='csr'))
                        vals[typ].extend(sign*price[ii0])
            if plane==2:
                hull=waist(parent,float(t),[],parent.sigma,83,tensor,r)
                loss,loads=physical_contact_rows(z,scal,P,hull,r)
                rows[2].append(hstack([u*loads for u in w[first:]],format='csr'))
                vals[2].extend(loss)
            if use_paths and j>0:
                score,early,late=paths.values(j)
                if score:
                    local=csr_matrix(late);blocks=[u*local for u in w[first:]]
                    if move_initial:blocks[0]=blocks[0]+csr_matrix(early)
                    rows[3].append(hstack(blocks,format='csr'));vals[3].extend(score)
            if (use_plane_graph or use_paths) and j>0:
                for graph_mode in ((0,1) if plane==2 else (plane,)):
                    direction=network.direction(j,P,graph_mode)
                    if direction is not None:
                        values,loads=direction
                        group=3 if plane==2 else 2
                        rows[group].append(hstack([u*loads for u in w[first:]],format='csr'))
                        vals[group].extend(values)
        total=(len(knots)-first)*3*m;constraints=[];rhs=[]
        for typ,group in enumerate(rows):
            if not group:continue
            mat=vstack(group,format='csr');slack=np.zeros((mat.shape[0],groups));slack[:,typ]=-1.
            constraints.append(hstack((mat,csr_matrix(mat.shape),csr_matrix(slack))))
            rhs.extend((float(typ==1 or (typ==2 and plane==2))-np.asarray(vals[typ])).tolist())
        I=speye(total);Z=csr_matrix((total,groups))
        constraints.extend((hstack((I,-I,Z)),hstack((-I,-I,Z))));rhs.extend([0.]*(2*total))
        bounds=[(-.03,.03)]*total
        if move_initial:
            for i in np.flatnonzero(~initial_columns(field)):bounds[3*i:3*i+3]=[(0.,0.)]*3
        penalties=[1.,1.4,.35] if use_plane_graph else [1.,1.4,1.5,.4][:groups]
        def solve():
            return linprog(np.r_[np.zeros(total),np.full(total,.0006),penalties],A_ub=vstack(constraints).tocsr(),
                           b_ub=rhs,bounds=bounds+[(0.,.03)]*total+[(0.,None)]*groups,method='highs')
        eps=1.e-6;cut_history=[]
        for exchange in range(10):
            sol=solve()
            if not sol.success:return normals,None,dict(unresolved=sol.message,finite_gram_cuts=cut_history)
            if not finite_gram_data:break
            x=sol.x[:total];cc=x.reshape(len(knots)-first,m,3);peak=0.;added=0;geometric_added=0
            d0=scal0[:,1:3]@(cc[0]@proj0);z0=T0+d0
            initial_linear=z0@T0.swapaxes(1,2)+T0@d0.swapaxes(1,2)
            initial_square=z0@z0.swapaxes(1,2);slack=float(sol.x[2*total])
            for j,w,P,z,basis in finite_gram_data:
                T=z[:,1:3];base=basis[:,1:3];transform=np.einsum('i,ima->ma',w,cc)@P
                dt=base@transform;zt=T+dt
                late_linear=zt@T.swapaxes(1,2)+T@dt.swapaxes(1,2)
                pairs=((zt@zt.swapaxes(1,2)-(1.+eps)*initial_linear,zt,T0,1.,-(1.+eps)),
                       ((1.-eps)*initial_square-late_linear,T,z0,-1.,1.-eps)) if j else ()
                for major,late_tangent,early_tangent,ls,es in pairs:
                    eig,rays=np.linalg.eigh(iv0@major@iv0.swapaxes(1,2))
                    residual=eig[:,-1]+eps-slack
                    peak=max(peak,float(residual.max()));ids=np.flatnonzero(residual>2.e-7)
                    if not len(ids):continue
                    ids=ids[np.argsort(residual[ids])[-5:]]
                    v=(iv0[ids].swapaxes(1,2)@rays[ids,:,-1:])[:,:,0]
                    b=np.einsum('bi,bim->bm',v,base[ids]);b0=np.einsum('bi,bim->bm',v,scal0[ids,1:3])
                    U=np.einsum('bi,bia->ba',v,late_tangent[ids])@P
                    U0=np.einsum('bi,bia->ba',v,early_tangent[ids])@proj0
                    late=csr_matrix((2*ls*b[:,:,None]*U[:,None,:]).reshape(len(ids),-1))
                    early=csr_matrix((2*es*b0[:,:,None]*U0[:,None,:]).reshape(len(ids),-1))
                    blocks=[a*late for a in w];blocks[0]=blocks[0]+early
                    jac=hstack(blocks,format='csr');ep=np.zeros((len(ids),groups));ep[:,0]=-1.
                    # Each support at the current trial is valid on the full
                    # coefficient box by convexity of its positive squared tangent.
                    if exchange<9:
                        constraints.append(hstack((jac,csr_matrix(jac.shape),csr_matrix(ep))))
                        rhs.extend((jac@x-eig[ids,-1]-eps).tolist());added+=len(ids)
                geometric=finite_geometric_supports(z,basis,transform,P,r,float(sol.x[2*total+1]),
                                                   float(sol.x[2*total+2]) if plane==2 else None)
                for group,val,local in geometric:
                    peak=max(peak,float(max(val-sol.x[2*total+group])))
                    if exchange==9:continue
                    jac=hstack([a*local for a in w],format='csr')
                    ep=np.zeros((jac.shape[0],groups));ep[:,group]=-1.
                    constraints.append(hstack((jac,csr_matrix(jac.shape),csr_matrix(ep))))
                    rhs.extend((jac@x-val).tolist());added+=len(val);geometric_added+=len(val)
            cut_history.append(dict(max_positive_inner_window_violation=peak,added=added,geometric_supports=geometric_added))
            if not added:break
        C=np.zeros((len(knots),m,3));C[first:]=sol.x[:total].reshape(len(knots)-first,m,3)
        if move_initial and np.any(C[0,~initial_columns(field)]):raise ArithmeticError('an initial displacement exceeds the protected ball')
        bound=field_lipschitz(field,C)
        factor=min(1.,float(Fraction(3,4)/bound)) if bound else 1.
        if route_source is None:
            C*=factor;factor=1.
        checked=field_lipschitz(field,C*factor)
        if checked>=1:raise ArithmeticError('the single-step trial has no positive inverse margin')
        return normals,C,dict(full_world_coefficient_count=total,finite_all_direction_moving_initial_gram_exchange=cut_history,linear_peak_focal_and_contact_excess=sol.x[-groups:].tolist(),
                              single_step_lipschitz_upper=str(checked),single_step_scale=factor,
                              unscaled_displacement_lipschitz_upper=str(field_lipschitz(field,C)))
    # Use a second temporal grid and a disjoint cap/waist grid for each candidate.
    ny,nu=11,31
    y,v=np.meshgrid(np.unique(np.r_[0.,.0007,.005,.021,.07,.14,.69,.91,.98,.998,(np.arange(ny)+.348)/ny]),
                    (np.arange(nu)+.337)/nu,indexing='ij')
    mesh=np.c_[y.ravel(),v.ravel()];times2=np.unique(np.r_[knots,np.linspace(0,1,17)])
    baseline=[];saved=[];parent_cylinder=-np.inf
    inside=np.r_[mesh[:,0]>0,True]
    for t in times2:
        z=np.concatenate((samples(t,mesh),polar.pole_jet(t)[None]))
        S=waist(parent,float(t),[],parent.sigma,2*nu+1,tensor,r)
        original=S.price(z[inside],np.zeros((*z[inside].shape,0)))[0]
        parent_cylinder=max(parent_cylinder,float(original.max()))
        saved.append((z,field.scalar_columns(z),S))
        baseline.append(clearance(z,saved[0][0]))
    baseline=np.array(baseline);report['independent_parent_gram_focus_cap_chords']=baseline.max(axis=0).tolist()
    modes=(2,0,1) if len(selected)==3 else range(len(selected))
    for plane in modes:
        axes=selected[plane]
        key=('line','plane','space')[plane]
        if retained is None:
            normals,C,row=fit(plane,np.asarray(axes))
        else:
            saved_row=retained[key]
            normals=np.asarray(saved_row['signed_hemisphere_axis_table'])
            C=np.asarray(saved_row['actual_knot_coefficients'])
            row={k:saved_row[k] for k in ('single_step_scale','single_step_lipschitz_upper','unscaled_displacement_lipschitz_upper','full_world_coefficient_count')}
            row['reused_true_spatial_direction']=True
        report[key]=row
        if C is None or not np.any(C):
            row['new_nonzero_world']=False
            checkpoint(report);continue
        row['new_nonzero_world']=True
        row['initial_field_actually_changes']=bool(np.any(C[0]))
        row['signed_hemisphere_axis_table']=normals.tolist();row['actual_knot_coefficients']=C.tolist();row['trials']=[]
        test_j=int(np.argmax(np.max(abs(C),axis=(1,2))));test_t=knots[test_j];z=data[2*test_j][::9]
        velocity=np.array([.37,-.81]);vv=np.array([velocity[0]**2,2*np.prod(velocity),velocity[1]**2])
        T=np.einsum('i,nij->nj',velocity,z[:,1:3]);S=np.einsum('i,nij->nj',vv,z[:,3:])
        def jet_error(one_step,parts,z=z,T=T,S=S):
            checked=apply_world_correction(field,z,one_step,parts)
            v=np.einsum('i,nij->nj',velocity,checked[:,1:3]);b=np.einsum('i,nij->nj',vv,checked[:,3:])
            def perturbed(s):
                q=np.zeros_like(z);q[:,0]=z[:,0]+s*T+.5*s*s*S;q[:,1]=T+s*S
                actual=apply_world_correction(field,q,one_step,parts)
                return actual[:,0],actual[:,1]
            error=np.inf
            for h in (3.e-7,1.e-7,7.e-7):
                xp,tp=perturbed(h);xm,tm=perturbed(-h)
                error=min(error,max(np.max(abs((xp-xm)/(2*h)-v)/(1+abs(v))),np.max(abs((tp-tm)/(2*h)-b)/(1+abs(b)))))
                if error<2.e-5:break
            return float(error)
        c_test=axis_controls(times,C*row['single_step_scale'],normals,test_t,plane)
        error=jet_error(c_test,1)
        row['actual_world_directional_two_jet_error']=float(error)
        if not np.isfinite(error) or error>2.e-5:
            row['unresolved']='actual directional position, velocity, or acceleration disagrees';checkpoint(report);continue
        checkpoint(report)
        restoration=[]
        single=row['single_step_scale']
        scales=[(single*s,1) for s in (1.,.5,.25,.125,.0625,.03125,.015625)]
        if single<1.:
            for gain in (.5,1.):
                scale=min(gain,16.*single)
                if scale<=single or any(q[0]==scale for q in scales):continue
                lu=field_lipschitz(field,C*scale)*Fraction(4,3)
                count=max(2,(lu.numerator+lu.denominator-1)//lu.denominator)
                scales.insert(0,(scale,count))
        def displaced_points(i,c,steps):
            xt=paths.x[i];jets=np.zeros((len(xt),6,3));jets[:,0]=xt
            return apply_world_correction(field,jets,c,steps)[:,0]
        for scale,steps in scales:
            Cstep=(scale*C)/steps
            lip=field_lipschitz(field,Cstep)
            if lip>=1:raise ArithmeticError('an actual spatial substep has lost its positive global margin')
            composed_error=jet_error(axis_controls(times,Cstep,normals,test_t,plane),steps) if steps>1 else error
            if not np.isfinite(composed_error) or composed_error>2.e-5:
                row['trials'].append(dict(factor=scale,substeps=steps,unresolved_spatial_two_jet=composed_error))
                continue
            prices=[];cylinder=-np.inf;hotspots=[]
            z0,b0,_=saved[0];c0=axis_controls(times,Cstep,normals,0.,plane)
            initial_actual=apply_world_correction(field,z0,c0,steps,b0)
            for t,(z,basis,S) in zip(times2,saved):
                c=axis_controls(times,Cstep,normals,t,plane)
                updated=apply_world_correction(field,z,c,steps,basis)
                sites=set();prices.append(clearance(updated,initial_actual,sites))
                # The ambient correction vanishes on the entire cylinder, so the old
                # waist object supplies exactly the cylinder of the updated world.
                direct=S.price(updated[inside],np.zeros((*updated[inside].shape,0)))[0]
                cylinder=max(cylinder,float(direct.max()))
                actual_indices=np.flatnonzero(inside)
                for signed in direct:sites.update(actual_indices[np.argsort(signed)[-2:]].tolist())
                hotspots.extend([float(t),*(mesh[i].tolist() if i<len(mesh) else [1.,0.])] for i in sorted(sites))
            peak=np.max(prices,axis=0);old=baseline.max(axis=0)
            row['trials'].append(dict(factor=scale,substeps=steps,actual_spatial_two_jet_error=composed_error,each_substep_global_lipschitz_upper=str(lip),independent_gram_focus_cap_chords=peak.tolist(),
                                      new_cylinder=cylinder,parent_cylinder=parent_cylinder,
                                      true_material_hotspots=hotspots))
            path_ok=True
            if plane==2 and paths is not None:
                fresh=[];parent_peak=[]
                initial_points=displaced_points(0,c0,steps) if steps>1 else None
                for j,tcheck in enumerate(times[1:],1):
                    ct=axis_controls(times,Cstep,normals,tcheck,plane)
                    actual=(initial_points,displaced_points(j,ct,steps)) if steps>1 else None
                    val,_,_=paths.values(j,c0,ct,actual);fresh.extend(val)
                    parent_peak.extend(q[0] for q in paths.witnesses[j])
                if fresh:
                    path_ok=max(fresh)<=max(0.,max(parent_peak))+1.e-6
                    row['trials'][-1]['selected_actual_path_excess']=[float(max(fresh)),float(max(parent_peak))]
                    row['trials'][-1]['path_improved_or_equal_to_tolerance']=bool(path_ok)
            before=np.r_[old[0],np.maximum(0.,old[1:]-1.),max(0.,parent_cylinder)]
            after=np.r_[peak[0],np.maximum(0.,peak[1:]-1.),max(0.,cylinder)]
            weights=np.array([1.,1.4,1.5,1.5])
            # A physical restoration can improve an already violated geometric
            # bound while slightly raising another construction residual.
            if (np.any(before[1:]>0.) and np.any(after[1:]<before[1:]-1.e-6) and
                    np.all(after[1:][before[1:]==0.]<=1.e-7) and (after-before)@weights < -1.e-6):
                restoration.append((float(after@weights),scale,steps))
            if peak[0]<old[0]-1.e-7 and peak[1]<=old[1]+1.e-5 and peak[2]<=old[2]+1.e-5 and cylinder<=parent_cylinder+1.e-5:
                row['accepted_real_factor']=scale;row['accepted_substeps']=steps
                row['new_world_requires_continuous_spatial_and_temporal_geometry']=True
                print('ACCEPTED PHYSICAL SPATIAL FIELD',key,scale,peak.tolist(),cylinder,flush=True)
                break
        if 'accepted_real_factor' not in row and restoration:
            merit,scale,steps=min(restoration)
            row.update(accepted_real_factor=scale,accepted_substeps=steps,independent_geometric_restoration=True,
                       independent_combined_measure=merit,new_world_requires_continuous_spatial_and_temporal_geometry=True)
            print('ATTAINED GEOMETRIC RESTORATION IN THE ACTUAL WORLD',key,scale,merit,flush=True)
        checkpoint(report)
    return report

def choose_line_axes_and_one_free_material_metric(T,choices,initial_axes,free):
    """Alternately fit all real phase axes and one positive inverse tensor per site."""
    inv0=np.linalg.inv(np.linalg.cholesky(T[0]@T[0].swapaxes(1,2)))
    B=inv0[None]@T
    G=B@B.swapaxes(-1,-2)
    directions=np.vstack((choices,initial_axes));dots=np.einsum('tnij,dj->tdni',B,directions)
    M=G[:,None]-dots[:,:,:,:,None]*dots[:,:,:,None,:]
    a=M[:,:,:,0,0];b=M[:,:,:,0,1];c=M[:,:,:,1,1];det=np.maximum(0.,a*c-b*b)
    seed=np.array([int(np.argmax(abs(directions@e))) for e in initial_axes])
    angle=2*np.pi*np.arange(24)/24
    uv=np.vstack((np.zeros((1,2)),*[rho*np.c_[np.cos(angle),np.sin(angle)] for rho in (.15,.34,.55,.76,.92,.999999)]))
    dt=1.-np.sum(uv*uv,axis=1);tidx=np.arange(len(T))
    def tensor_step(index):
        aa=a[tidx,index];bb=b[tidx,index];cc=c[tidx,index];dd=det[tidx,index]
        trace=aa[:,:,None]+cc[:,:,None]+(aa-cc)[:,:,None]*uv[:,0]+2*bb[:,:,None]*uv[:,1]
        lam=(trace+np.sqrt(np.maximum(0.,trace**2-4*dd[:,:,None]*dt)))/2
        hi=lam.max(axis=0);lo=lam.min(axis=0)
        scales=2/np.maximum(hi+lo,1.e-20)
        err=(hi-lo)/np.maximum(hi+lo,1.e-20)
        pick=err.argmin(axis=1);pick[~free]=0
        n=np.arange(len(pick));scale=scales[n,pick];scale[~free]=1.
        price=abs(lam[:,n,pick]*scale[None]-1)
        return uv[pick],scale,float(price.max())
    history=[];idx=seed
    for _ in range(9):
        u,s,start=tensor_step(idx);history.append(start)
        trace=a+c+(a-c)*u[None,None,:,0]+2*b*u[None,None,:,1]
        dets=1.-np.sum(u*u,axis=1)
        lam=(trace+np.sqrt(np.maximum(0.,trace**2-4*det*dets)))/2
        loss=abs(lam*s[None,None,:]-1)
        # Break equal maxima by actual mean squared error, without sacrificing the peak.
        per=loss.max(axis=2);best=per.min(axis=1)
        admissible=per<=best[:,None]+1.e-12
        nxt=np.where(admissible,np.mean(loss*loss,axis=2),np.inf).argmin(axis=1)
        _,_,new=tensor_step(nxt)
        if new>start+2.e-11 or np.array_equal(nxt,idx):break
        idx=nxt
    u,s,end=tensor_step(idx)
    return directions[idx],dict(full_tangent_table_initial=history[0],full_tangent_table_end=end,
                                alternation=history,free_initial_sites=int(free.sum()),fixed_initial_sites=int((~free).sum()),
                                material_inverse_disk_coordinates=u.tolist(),material_inverse_scale=s.tolist(),
                                inverse_tensors_are_construction_variables=True)


def protected_rim_horizontal_gap(x0, xt):
    """Certify the minimum centered RMS for all pairs of horizontal covectors."""
    xy=np.column_stack((x0[:,:2],-xt[:,:2]))
    n=len(xy)
    floating=xy-xy.mean(axis=0)
    matrix=floating.T@floating/n
    scale=max(1.,np.linalg.norm(matrix,2))
    smallest=max(0.,float(np.linalg.eigvalsh(matrix)[0])-2.e-13*scale)
    q=Fraction.from_float(smallest)
    raw=[[Fraction.from_float(float(z)) for z in row] for row in xy]
    avg=[sum(row[i] for row in raw)/n for i in range(4)]
    centered=[[u-v for u,v in zip(row,avg)] for row in raw]
    exact=[[sum(row[i]*row[j] for row in centered)/n-(q if i==j else 0)
            for j in range(4)] for i in range(4)]
    for i in range(4):
        if exact[i][i]<=0:
            q=Fraction()
            break
        for j in range(i+1,4):
            for k in range(i+1,4):
                exact[j][k]-=exact[j][i]*exact[i][k]/exact[i][i]
    return dict(squared_rms_per_sum_of_horizontal_squared_axis_lengths=[q.numerator,q.denominator],
                initial_xy=x0[:,:2].tolist(),later_xy=xt[:,:2].tolist(),
                squared_position_tolerance_rule='subtract 2 times the individual coordinate tolerance from the square root')


def free_projected_height(initial, final):
    """Minimize a material height difference over two unit axes and a translation."""
    from scipy.optimize import minimize_scalar
    sign = np.diag([1., 1., 1., -1., -1., -1.])
    positions = np.column_stack((initial, -final))
    centered = positions - positions.mean(axis=0)
    covariance = centered.T @ centered / len(centered)
    def lowest(multiplier):
        return np.linalg.eigvalsh(covariance + multiplier * sign)[0]
    radius = max(np.linalg.norm(covariance, 2), 1.e-15)
    optimum = minimize_scalar(lambda value: -lowest(value), bounds=(-radius, radius),
                              method='bounded', options={'xatol': 1.e-15})
    multiplier = max((0., -radius, float(optimum.x), radius), key=lowest)
    roots, basis = np.linalg.eigh(covariance + multiplier * sign)
    # At a multiple minimum take an isotropic combination in its null cluster.
    candidate_axes = []
    for count in range(1, 7):
        space = basis[:, :count]
        sv, rotation = np.linalg.eigh(space.T @ sign @ space)
        if sv[0] < 0. < sv[-1]:
            vector = space @ (rotation[:, 0] * np.sqrt(sv[-1]) +
                              rotation[:, -1] * np.sqrt(-sv[0]))
        else:
            vector = basis[:, 0]
        left, right = vector[:3], vector[3:]
        if min(np.linalg.norm(left), np.linalg.norm(right)) > 1.e-12:
            unit = np.r_[left / np.linalg.norm(left), right / np.linalg.norm(right)]
            candidate_axes.append((np.linalg.norm(centered @ unit) / np.sqrt(len(centered)), unit))
    upper, axes = min(candidate_axes, key=lambda item: item[0])
    # Exact centered Gram of the retained binary coordinates. A strictly positive
    # rational LDL proves a lower bound for every real pair of unit directions.
    exact = [[Fraction.from_float(float(v)) for v in row] for row in positions]
    n = len(exact)
    mean = [sum(row[i] for row in exact) / n for i in range(6)]
    exact = [[x - v for x, v in zip(row, mean)] for row in exact]
    shift = Fraction.from_float(multiplier)
    lower = max(0., float(roots[0]) - 3.e-13 * max(1., radius))
    q = Fraction.from_float(lower)
    mat = [[sum(row[i] * row[j] for row in exact) / n +
            ((shift if i < 3 else -shift) - q if i == j else 0)
            for j in range(6)] for i in range(6)]
    certified = True
    for i in range(6):
        if mat[i][i] <= 0:
            certified = False
            break
        for j in range(i + 1, 6):
            for k in range(i + 1, 6):
                mat[j][k] -= mat[j][i] * mat[i][k] / mat[i][i]
    return dict(minimum_rms_upper=float(upper), feasible_unit_axes=axes.reshape(2,3).tolist(),
                rational_lower_for_squared_rms=[2*q.numerator,q.denominator] if certified else [0,1],
                positive_definite_multiplier=[shift.numerator,shift.denominator],
                initial=initial.tolist(), final=final.tolist())


def continue_released_initial_and_moving_axes(root, auxiliary, output):
    """Restore a real whole-cap candidate and release its induced initial metric."""
    import hashlib,json,os
    from pathlib import Path
    from copy import copy
    from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import (
        restore, make_fields, DiskWorld, DiskAudit, RadialAudit, PhysicalHeight, HeightProfile,
        AnchorField, RadialFields, FiberWorld, bank, TIMES, TAU, Points, at, tensor,
        common, WaistContacts, boundary_path_envelope)
    from r940_correct_the_attained_radial_world_by_both_finite_squared_radius_metric_blocks_and_test_the_real_closed_cap import FixedRoutes, ZeroField
    from r940_move_the_shared_initial_metric_and_true_moving_caps_by_horizontal_contractions_toward_multiple_actual_reflected_vertical_fibers import ReturnedPaths
    def read(name,prefer_complete=False):
        all_values=[json.loads(p.read_text()) for p in auxiliary.rglob(name)]
        if prefer_complete:all_values=[v for v in all_values if 'independent' in v]
        if not all_values or any(x!=all_values[0] for x in all_values[1:]):
            raise ValueError(('missing or ambiguous attained world',name))
        return all_values[0]
    h=read('one_jointly_attained_initial_vertical_metric_and_all_true_waist_cap_phases.json',True)
    f=read('initial_convex_fibers_and_true_two_sided_control_of_every_relative_gram.json',True)
    radial_name='angular_radial_actual_fifth_waist_world_and_its_induced_initial_metric.json'
    if os.environ.get('FIFTH_CAP_IDENTITY_ON_COMPLETE_FIBER')=='true':
        saved=output/radial_name
        if saved.exists():rec=json.loads(saved.read_text())
        else:
            from r940_change_the_actual_fifth_sphere_by_angular_radial_world_layers_inside_a_fixed_ball_and_protect_its_macroscopic_waist import main as radius_data
            rec=radius_data(root,auxiliary,output,identity_schema=True)
        if not rec.get('zero_layer_on_the_independently_attained_fiber') or np.any(np.asarray(rec['coef'])):
            raise ValueError('the default layer is not the already completed fiber world')
    else:rec=read(radial_name)
    if rec.get('parent')!=f['independent']:
        raise ValueError('the attained radius was evaluated against a different fiber world')
    w,rim,_,tab,_=restore(root,auxiliary)
    ext=make_fields(w,rim,np.asarray(h['angular_controls']),h['waist_extension_order'])[0]
    base=DiskWorld(w,np.asarray(h['world_coefficients']),ext,h['waist_extension_sigma'])
    physical=PhysicalHeight(base,HeightProfile(np.asarray(h['height_breaks']),h['degree']),np.asarray(h['coef']))
    anchors=AnchorField(lambda q:physical.any(0.,q).z,f['collar_height'],np.asarray(f['anchor_material']))
    fc=np.asarray(f['coef'])
    if not anchors.proof(fc)['admissible'] or np.max(abs(anchors.points-f['anchor_points']))>1.e-9:raise ArithmeticError('different attained fibers')
    fibers=FiberWorld(physical,anchors,fc)
    low,hi=rec['physical_height_windows'][-1];pr=rec['proof']
    field=RadialFields(rec['support_radii'][0],rec['protected_height'],Fraction(pr['initial_radius_upper']),Fraction(pr['diameter_upper']),(low,hi-low,rec['near_waist_focal_witness']))
    field.windows=tuple(tuple(a) for a in rec['physical_height_windows']);field.amplitude=tuple(rec['amplitudes'])
    field.angular_rate=tuple(rec['angular_rates']);field.e=np.asarray(rec['angular_directions'])
    bank.RNEW=max(bank.RNEW,np.nextafter(float(field.cap/10),np.inf))
    output.mkdir(exist_ok=True);path=output/'literal_free_axis_cap_worlds_with_their_own_changed_initial_metric.json'
    axis_section=os.environ.get('FIFTH_CAP_AXES_SECTION','all')
    if axis_section not in ('all','fit','verify'):raise ValueError('unknown section of the spatial cap fit')
    identity=hashlib.sha256(json.dumps([h['coef'],h['world_coefficients'],h['angular_controls'],f['coef'],f['anchor_points'],f['collar_height'],rec['coef'],rec['proof'],rec.get('full_horizontal_world_elimination_from_thirteen_heights',{}).get('free_world_axes',{}).get('literal_line_and_plane_worlds',{})],separators=(',',':'),sort_keys=True).encode()).hexdigest()
    report=dict(upper_diameter=str(field.cap),candidates=[],small_initial_support=field.L[0],world_input_fingerprint=identity)
    def save():
        tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(report));tmp.replace(path)
    class RealAxisWorld:
        def __init__(self,mother,clock,controls,normals,plane,steps,spatial_field):
            self.parent=mother;self.F=mother.F;self.s=mother.s;self.c=mother.c;self.base=mother.base
            self.ext=mother.ext;self.sigma=mother.sigma;self.cache={};self.clock=np.asarray(clock)
            self.coef=np.asarray(controls);self.normals=np.asarray(normals);self.plane=plane;self.steps=steps
            self.changes_initial=bool(np.any(self.coef[0]));self.spatial_field=spatial_field
        def change(self,z,t):
            return apply_world_correction(self.spatial_field,z,axis_controls(self.clock,self.coef,self.normals,t,self.plane),self.steps)
        def point(self,t,y,v,parent=None):
            q=copy(self.parent.point(float(t),y,v));q.z=self.change(q.z,float(t))
            if self.changes_initial:
                Y,V,J,_=bank.map2(y,v,at(t,self.F.mc))
                orig=self.parent.any(0.,np.c_[Y,V]).z
                a=Points(self.F.W.p,Y,TAU*V).w;b=Points(self.F.W.p,y,TAU*v).w
                tr=J.swapaxes(-1,-2)*np.stack((a[0],TAU*a[1]),axis=1)[:,None,:]/np.stack((b[0],TAU*b[1]),axis=1)[:,:,None]
                T=tr@self.change(orig,0.)[:,1:3];q.inv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
            return q
        def any(self,t,xy):
            xy=np.asarray(xy);key=float(t),xy.tobytes()
            if key not in self.cache:
                if len(self.cache)>36:self.cache.clear()
                self.cache[key]=self.point(t,xy[:,0],xy[:,1])
            return self.cache[key]
    class TruePole:
        def __init__(self,S,underlying):self.world=S;self.underlying=underlying
        def pole_jet(self,t):return self.world.change(self.underlying.pole_jet(t)[None],float(t))[0]
    class FullAudit(DiskAudit):
        def polar(self,t):
            z=self.pole.pole_jet(t);z0=self.pole.pole_jet(0.);q=np.linalg.solve(np.linalg.cholesky(z0[1:3]@z0[1:3].T),z[1:3])
            return float(np.max(abs(np.linalg.eigvalsh(q@q.T)-1))),float(bank.RNEW*abs(tensor(z[None])[3]).max())
    pole_repair=os.environ.get('FIFTH_CAP_POLAR_REPLAY')=='1'
    if pole_repair:
        from r940_restore_the_actual_cartesian_pole_position_before_composing_and_reflecting_both_fifth_sphere_caps import CompletePole,check_true_disk_pole
    def raw_world(raw):
        if not field.proof(raw)['admissible']:raise ArithmeticError('invalid restored radial coefficient')
        model=FiberWorld(fibers,field,raw)
        return model,(CompletePole if pole_repair else RadialAudit)(model,9,23,.441)
    def view(parent,pole,model,row,plane,scale):
        steps=int(row.get('accepted_substeps',1))
        if steps<1:raise ValueError('invalid number of attained ambient maps')
        C=np.asarray(row['actual_knot_coefficients'])*scale/steps
        maps=LocalWorldJets(field,model['local_world_balls']) if model.get('local_world_balls') else field
        if C.shape[1]!=maps.n:raise ArithmeticError('the restored coefficient counts disagree with the stored spatial balls')
        if field_lipschitz(maps,C)>=1:raise ArithmeticError('the recovered spatial correction has no uniform positive derivative margin')
        if np.any(C[0,~initial_columns(maps)]):raise ArithmeticError('a recovered initial field changes points outside the protected ball')
        body=RealAxisWorld(parent,model['times'],C,row['signed_hemisphere_axis_table'],plane,steps,maps)
        return body,TruePole(body,pole)
    raw=np.asarray(rec['coef'])
    if rec.get('steps') and not np.array_equal(raw,rec['steps'][-1]['coef']):raise ValueError('unidentified retained radial state')
    if not rec.get('independent') and not rec.get('steps') and np.any(raw):raise ValueError('no identified accepted radial coefficient')
    candidates=[('saved radial',*raw_world(raw),raw)]
    modes=rec.get('full_horizontal_world_elimination_from_thirteen_heights',{}).get('free_world_axes',{}).get('literal_line_and_plane_worlds',{})
    if modes:
        origin=np.asarray(modes['radial_parent_coefficients']);radial,pole=raw_world(origin)
        for typ,name in enumerate(('line','plane')):
            row=modes.get(name,{})
            if 'accepted_real_factor' in row:
                model,pole1=view(radial,pole,modes,row,typ,row['accepted_real_factor'])
                candidates.append((name,model,pole1,origin))
    k=np.asarray(TIMES);times=np.unique(np.r_[k,(k[:-1]+k[1:])/2])
    y,v=np.meshgrid(np.unique(np.r_[.001,.008,.029,.102,.26,.55,.75,.97,.997,(np.arange(9)+.419)/9]),(np.arange(21)+.229)/21,indexing='ij')
    xy=np.c_[y.ravel(),v.ravel()]
    def fit_registered_patches(body,pole,sigma=0.,held=None):
        from r940_fit_rigid_copies_of_the_true_initial_material_disks_and_one_common_spatial_rotation_on_both_closed_fifth_sphere_hemispheres import evaluate_on_returned_cap
        filename='actual_initial_disk_copies_and_their_shared_physical_rotation_over_both_caps.json'
        if sigma:filename='a_common_flattened_initial_patch_and_its_own_induced_metric_over_the_actual_fifth_sphere.json'
        target=output/filename
        selected=report.get('selected_new_world')
        row=report.get('new_free_initial_worlds',{}).get(selected,{})
        key=hashlib.sha256(json.dumps([identity,report['parent'],report['selected_radial_coefficients'],
            row.get('actual_knot_coefficients'),row.get('signed_hemisphere_axis_table'),row.get('accepted_real_factor'),
            row.get('accepted_substeps',1),report.get('new_free_initial_worlds',{}).get('local_world_balls'),sigma,
            'SE3-common-physical-pose', [held.get('attained_gain'),held.get('quaternions_scalar_first'),held.get('world_translations'),held.get('material_disks')] if held else None],sort_keys=True,separators=(',',':')).encode()).hexdigest()
        stored=[]
        for fpath in ([target] if target.exists() else [])+list(auxiliary.rglob(filename)):
            data=json.loads(fpath.read_text())
            if data.get('parent_world_fingerprint')==key:stored.append(data)
        prior=max(stored,key=lambda v:(bool(v.get('completed')),len(v.get('held_phases',[])),len(v.get('phase_fits',[])))) if stored else None
        if pole_repair and prior and not prior.get('uses_actual_polar_position'):
            # The local fits are saved, finite physical poses. Only the earlier
            # full precision/contact audit used the zero placeholder at the pole.
            prior={k:prior[k] for k in ('material_disks','actual_foot_selection','phase_fits') if k in prior} if not sigma else None
        def write(data):
            data['uses_actual_polar_position']=pole_repair
            data['parent_world_fingerprint']=key
            temp=target.with_suffix('.tmp');temp.write_text(json.dumps(data));temp.replace(target)
        def continue_initial(data):
            if sigma or not data.get('completed') or not data.get('peak'):return
            gain=data.get('attained_gain',0.);index=data.get('attained_trial_index',data['gains'].index(gain))
            val=data['peak'][index]
            if val is None or val[0]>1.e-6 or val[1]>1. or val[2]>1. or val[3]>0.:
                fit_registered_patches(body,pole,.25,data)
        def registered(t,sites):
            sites=np.asarray(sites);out=np.empty((len(sites),6,3));inside=sites[:,0]<1.
            ids=np.flatnonzero(inside)
            for numbers in np.array_split(ids,max(1,(len(ids)+259)//260)):
                if len(numbers):out[numbers]=common(body,t,*sites[numbers].T)[0]
            if np.any(~inside):out[~inside]=pole.pole_jet(t)
            return out
        def cylinder(t,sites):
            cs=WaistContacts(body,t,[],body.sigma,133,tensor,bank.RNEW)
            mask=sites[:,0]>0.;n=len(sites)
            def price(z):
                upper=z[:n][mask];south_reflection=z[n:][mask]*np.array([1.,1.,-1.])
                pts=np.concatenate((upper,south_reflection))
                scores=cs.price(pts,np.zeros((*pts.shape,0)))[0];side,j=np.unravel_index(np.argmax(scores),scores.shape)
                count=len(upper);i=np.flatnonzero(mask)[j%count]
                return float(scores[side,j]),dict(hemisphere='north' if j<count else 'south',material=sites[i].tolist(),
                                                  reflected_upper_cylinder_branch=(-1,1)[side])
            return price
        if os.environ.get('FIFTH_CAP_BROAD_REPAIRS')=='1':
            from r940_repair_the_measured_focal_and_ordered_contact_sites_of_the_complete_fifth_sphere_with_broad_temporal_world_jets import main as repair_broad
            if not pole_repair or not report.get('corrected_cartesian_pole'):
                raise ValueError('the actual pole and its completed full-cap comparison are required')
            retained=None
            if os.environ.get('FIFTH_CAP_COUPLED_CONTACTS')=='1':
                found=list(auxiliary.rglob('actual-curvature-and-chord-repairs-at-the-restored-fifth-sphere-pole.json'))
                if len(found)!=1:raise ValueError('exactly one four-layer physical archive is required')
                retained=found[0]
            repair_broad(registered,cylinder,times,bank.RNEW,field,output,retained);return
        if prior and prior.get('completed'):
            write(prior);continue_initial(prior);return
        hints=[]
        for a in row.get('trials',[]):
            if a.get('factor')==row.get('accepted_real_factor'):hints=a.get('true_material_hotspots',[]);break
        extra=[q[1:] for q in hints[::max(1,(len(hints)+47)//48)]]
        result=evaluate_on_returned_cap(registered,cylinder,times,bank.RNEW,extra,write,prior,held,field.L[0],sigma)
        print('ATTAINED COMPLETE HEMISPHERES AND RIGID MATERIAL PATCHES',sigma,result.get('attained_gain'),result.get('peak'),flush=True)
        continue_initial(result)

    def verify_saved_world(body,pole,info,typ,name,factor):
        new,final_pole=view(body,pole,info,info[name],typ,factor)
        data=np.load(next(auxiliary.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
        audit=FullAudit(new,55,171,.437);audit.pole=final_pole
        route=FixedRoutes(new,ZeroField(),data,18);graph=route.graph(new,data);energy=bank.MatrixEnergy(new,25,63)
        keep={}
        for t,a,b in rec['kept']:
            if a<1:keep.setdefault(float(t),set()).add((a,b))
        attained_trial=next(q for q in info[name]['trials'] if q['factor']==factor)
        for t,a,b in attained_trial.get('true_material_hotspots',[]):
            if a<1:
                # The exchange table uses registered material coordinates. The inherited
                # audit uses the chart before the time-dependent material map.
                y0,v0=bank.inverse(np.array([a]),np.array([b]),at(float(t),new.F.mc))
                keep.setdefault(float(t),set()).add((float(y0[0]),float(v0[0])))
        times2=np.unique(np.r_[np.linspace(0,1,33),TIMES,tab['time'],list(keep)])
        measured=audit.aggregate(np.zeros_like(np.asarray(h['world_coefficients'])),times2,graph,energy,keep,True,19)
        yv,uv=np.meshgrid(np.unique(np.r_[.00045,.006,.018,.055,.13,.177,.33,.695,.89,.979,.997,(np.arange(55)+.387)/55]),
                          (np.arange(171)+.267)/171,indexing='ij')
        grid=np.c_[yv.ravel(),uv.ravel()];peak=-np.inf;worst=None
        for t in times2:
            t=float(t);extra=np.array(sorted(keep.get(t,[]))).reshape(-1,2)
            xy1=np.vstack((grid,extra[extra[:,0]<1.]));q=new.any(t,xy1).z
            S=WaistContacts(new,t,[],new.sigma,343,tensor,bank.RNEW)
            p,l,*_=S.price(q,np.zeros((*q.shape,0)));ix=np.unravel_index(np.argmax(p),p.shape)
            if p[ix]>peak:peak=float(p[ix]);worst=[t,(-1,1)[ix[0]],xy1[ix[1]].tolist(),peak,float(l[ix])]
            for i in np.argsort(p.max(axis=0))[-3:]:keep.setdefault(t,set()).add(tuple(xy1[i]))
            new.cache.clear();body.cache.clear();fibers.cache.clear()
        old=measured['contact'];measured['contact']=max(old,peak)
        measured['score']+=1.5*(measured['contact']-old);measured['all_cylinder']=worst
        ReturnedPaths(new,ZeroField(),auxiliary).record(measured,np.zeros(1))
        report.update(independent_new_world=measured,waist_paths=boundary_path_envelope(graph,rim,new),
                      material_hotspots=[[t,*p] for t,rows in keep.items() for p in sorted(rows)]);save()
        print('NEW FREE INITIAL BALL AND ACTUAL SPATIAL AXIS CAP',name,factor,measured['gram'],measured['focus'],measured['contact'],measured['network_peak'],measured['energy_peak'],flush=True)
        fit_registered_patches(new,final_pole)


    if axis_section=='fit' and os.environ.get('FIFTH_CAP_BROAD_REPAIRS')=='1':
        current=read(path.name)
        if not current.get('corrected_cartesian_pole') or current['world_input_fingerprint']!=identity:
            raise ValueError('expected the pole-corrected attained cap')
        report.clear();report.update(current);save();return
    if axis_section=='fit':
        cached=[json.loads(p.read_text()) for p in auxiliary.rglob(path.name)]
        cached=[q for q in cached if q.get('completed_spatial_fit') and q.get('world_input_fingerprint')==identity]
        if cached and not pole_repair:
            if any(q['new_free_initial_worlds']!=cached[0]['new_free_initial_worlds'] for q in cached):
                raise ValueError('multiple attained spatial caps have different saved coefficients')
            report.clear();report.update(cached[0]);save();return
    if axis_section=='verify':
        if not path.exists():
            items=[json.loads(p.read_text()) for p in auxiliary.rglob(path.name)]
            items=[q for q in items if q.get('completed_spatial_fit') and q.get('world_input_fingerprint')==identity]
            if not items or any(q.get('new_free_initial_worlds')!=items[0].get('new_free_initial_worlds') for q in items):
                raise ValueError('no unambiguous stored physical cap with the selected full coefficients')
            prior=items[0]
        else:prior=json.loads(path.read_text())
        if prior.get('world_input_fingerprint')!=identity or not prior.get('completed_spatial_fit'):
            raise ValueError('the stored spatial fit belongs to a different physical input or is incomplete')
        report.clear();report.update(prior)
        found=[q for q in candidates if q[0]==report['parent'] and np.array_equal(q[3],report['selected_radial_coefficients'])]
        if len(found)!=1:raise ValueError('missing attained parent of the spatial cap')
        label,body,pole,raw0=found[0]
        if 'selected_new_world' not in report:
            save();fit_registered_patches(body,pole);return
        info=report['new_free_initial_worlds'];name=report['selected_new_world']
        typ=('line','plane','space').index(name);factor=report['accepted_factor']
        if info[name].get('accepted_real_factor')!=factor:raise ValueError('different saved physical step')
        if report.get('independent_new_world') is not None:
            new,final=view(body,pole,info,info[name],typ,factor)
            save();fit_registered_patches(new,final);return
        verify_saved_world(body,pole,info,typ,name,factor)
        return
    def evaluate_parent(body,pole):
        z0=np.concatenate((common(body,0.,*xy.T)[0],pole.pole_jet(0.)[None]));T0=z0[:,1:3]
        iv=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));peak=np.zeros(3)
        for t in times:
            z=np.concatenate((common(body,float(t),*xy.T)[0],pole.pole_jet(t)[None]));u=iv@z[:,1:3]
            C=WaistContacts(body,float(t),[],body.sigma,83,tensor,bank.RNEW)
            contacts=C.price(z,np.zeros((*z.shape,0)))[0]
            peak=np.maximum(peak,[abs(np.linalg.eigvalsh(u@u.swapaxes(1,2))-1).max(),bank.RNEW*np.abs(tensor(z)[3]).max(),contacts.max()])
            body.cache.clear()
        return peak
    if pole_repair:
        previous=read(path.name)
        if previous['world_input_fingerprint']!=identity or previous.get('selected_new_world'):
            raise ValueError('expected the saved unrepaired axis directions without an accepted additive layer')
        label,body,pole,raw0=next(v for v in candidates if v[0]==previous['parent'])
        report.update(parent=label,selected_radial_coefficients=raw0.tolist(),parent_radial_coefficients_nonzero=bool(np.any(raw0)))
        report['corrected_cartesian_pole']=check_true_disk_pole(body,pole,times)
        info=previous['new_free_initial_worlds']
        balls=info.get('local_world_balls',[])
        active=LocalWorldJets(field,balls) if balls else field
        if not np.array_equal(times,info['times']):raise ValueError('different retained physical times')
        def checkpoint(got):
            report['new_free_initial_worlds']=got;save()
        info=complete_axis_worlds(body,active,raw0,xy,times,[None]*3,common,bank.RNEW,WaistContacts,tensor,pole,checkpoint,True,auxiliary,info)
        eligible=[]
        for idx,name in enumerate(('line','plane','space')):
            row=info[name]
            if 'accepted_real_factor' not in row:continue
            tr=next(s for s in row['trials'] if s['factor']==row['accepted_real_factor'])
            g,k,b=tr['independent_gram_focus_cap_chords']
            eligible.append((g+1.4*max(k-1,0.)+max(b-1,0.)+1.5*max(tr['new_cylinder'],0.),name,row['accepted_real_factor']))
        if eligible:
            _,name,factor=min(eligible)
            report.update(selected_new_world=name,accepted_factor=factor)
        report.update(completed_spatial_fit=True,new_free_initial_worlds=info)
        print('RETAINED DIRECTIONS AT THE TRUE POLE',info['independent_parent_gram_focus_cap_chords'],
              [(k,info[k].get('accepted_real_factor'),{a:b for a,b in info[k]['trials'][0].items() if a in ('factor','substeps','independent_gram_focus_cap_chords','new_cylinder','unresolved_spatial_two_jet')}) for k in ('line','plane','space')],flush=True)
        save();return
    costs=[]
    for label,body,pole,raw0 in candidates:
        p=evaluate_parent(body,pole)
        costs.append(p[0]+1.4*max(p[1]-1.,0.)+1.5*max(p[2],0.))
        report['candidates'].append(dict(name=label,complete_registered_grid_gram_focal_cylinder=p.tolist()))
        save()
    chosen=int(np.argmin(costs));label,body,pole,raw0=candidates[chosen]
    report.update(parent=label,selected_radial_coefficients=raw0.tolist(),parent_radial_coefficients_nonzero=bool(np.any(raw0)),
                  parent_axis_definition=modes.get(label) if label in ('line','plane') else None)
    save()
    z0=common(body,0.,*xy.T)[0];T0=z0[:,1:3];iv=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    seq=(np.arange(91)+.5)/91
    trial=np.vstack((np.eye(3),np.c_[np.sqrt(1-seq**2)*np.cos(2.399963*np.arange(91)),np.sqrt(1-seq**2)*np.sin(2.399963*np.arange(91)),seq]))
    axes=[[],[]];touch=[T0]
    for t in times[1:]:
        z=common(body,float(t),*xy.T)[0];touch.append(z[:,1:3]);B=iv@z[:,1:3];g=B@B.swapaxes(1,2)
        line=[];plane=[]
        for e in trial:
            d=B@e
            line.append(abs(np.linalg.eigvalsh(g-d[:,:,None]*d[:,None,:])[:,-1]-1).max())
            plane.append(np.sum(d*d,axis=1).max())
        axes[0].append(trial[np.argmin(line)]);axes[1].append(trial[np.argmin(plane)])
    # One set of registered material sites in both actual worlds, spanning cap and rim.
    witness_sites=np.unique(np.linspace(0,len(xy)-1,31,dtype=int))
    rim_v=(np.arange(43)+.273)/43
    rim0=common(body,0.,np.zeros_like(rim_v),rim_v)[0][:,0]
    rim_rows={}
    height_rows={}
    for t in times[1:]:
        points=common(body,float(t),*xy[witness_sites].T)[0][:,0]
        height_rows[str(float(t))]=free_projected_height(z0[witness_sites,0],points)
        rimt=common(body,float(t),np.zeros_like(rim_v),rim_v)[0][:,0]
        rim_rows[str(float(t))]=protected_rim_horizontal_gap(rim0,rimt)
        # On the reflected partner of any northern foot, subtract the two
        # scalar heights. Translation and both horizontal-axis terms cancel.
        # The true centered height on the rim supplies the horizontal block.
        Z=[[Fraction.from_float(float(v)), -Fraction.from_float(float(w))]
           for v,w in zip(np.r_[z0[witness_sites,0,2],rim0[0,2]],
                          np.r_[points[:,2],rimt[0,2]])]
        count=len(Z)
        aa=sum(p*p for p,q in Z)/count;ab=sum(p*q for p,q in Z)/count
        bb=sum(q*q for p,q in Z)/count
        vz=(aa*bb-ab*ab)/(aa+bb) if aa+bb else Fraction()
        hz=Fraction(*rim_rows[str(float(t))]['squared_rms_per_sum_of_horizontal_squared_axis_lengths'])
        gap=2*hz*vz/(hz+vz) if hz+vz else Fraction()
        rim_rows[str(float(t))].update(
            reflected_heights_lower_for_vertical_squared_axis_lengths=[vz.numerator,vz.denominator],
            squared_global_sup_gap_over_all_pairs_of_axes=[gap.numerator,gap.denominator],
            last_vertical_pair=[float(rim0[0,2]),float(rimt[0,2])])
    report['free_horizontal_axes_on_the_protected_equal_speed_waist']={'material':rim_v.tolist(),'phases':rim_rows}
    report['minimum_registered_height_over_both_world_axes']={
        'material':xy[witness_sites].tolist(),'phases':height_rows}
    save()
    balls,locations=choose_local_world_balls(body,pole,xy,times,common,field,bank.RNEW)
    fit_field=LocalWorldJets(field,balls) if balls else field
    report['actual_parent_sites_for_the_local_spatial_jets']=locations
    active=np.max(abs(fit_field.scalar_columns(z0)[:,1:3,initial_columns(fit_field)]),axis=(1,2))>1.e-13
    axes[0],report['whole_movie_line_axis_and_material_metric_fit']=choose_line_axes_and_one_free_material_metric(np.asarray(touch),trial,np.vstack((axes[0][0],axes[0])),active)
    save()
    def checkpoint(info):
        report['new_free_initial_worlds']=info;save()
    # The third physical update allows both complementary subspaces at once.
    axes.append(np.repeat([[0.,0.,1.]],len(times),axis=0))
    info=complete_axis_worlds(body,fit_field,raw0,xy,times,axes,common,bank.RNEW,WaistContacts,tensor,pole,checkpoint,True,auxiliary)
    report['new_free_initial_worlds']=info;save()
    eligible=[]
    for typ,name in enumerate(('line','plane','space')):
        row=info.get(name,{})
        if 'accepted_real_factor' not in row:continue
        factor=row['accepted_real_factor'];rpt=next(a for a in row['trials'] if a['factor']==factor)
        scores=rpt['independent_gram_focus_cap_chords']
        eligible.append((scores[0]+1.4*max(0.,scores[1]-1.)+max(0.,scores[2]-1.)+1.5*max(0.,rpt['new_cylinder']),typ,name,factor))
    if not eligible:
        report.update(conclusion='no changed spatial cap passed the independent construction comparison',completed_spatial_fit=True);save();return
    _,typ,name,factor=min(eligible)
    report.update(selected_new_world=name,accepted_factor=factor,completed_spatial_fit=True);save()
    if axis_section!='fit':
        verify_saved_world(body,pole,info,typ,name,factor)


if __name__=='__main__':
    import sys
    from pathlib import Path
    continue_released_initial_and_moving_axes(*(Path(arg) for arg in sys.argv[1:4]))
