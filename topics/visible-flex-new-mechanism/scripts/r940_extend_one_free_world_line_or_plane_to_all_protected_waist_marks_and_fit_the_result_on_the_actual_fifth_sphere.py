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

def axis_controls(times, coefficients, normals, t, plane):
    """Interpolate a real density of translations and a continuous line on the upper cap."""
    j=min(len(times)-2,max(0,int(np.searchsorted(times,t,side='right')-1)))
    s=(t-times[j])/(times[j+1]-times[j])
    n=(1.-s)*normals[j]+s*normals[j+1];n=n/np.linalg.norm(n)
    P=np.eye(3)-np.outer(n,n) if plane else np.outer(n,n)
    k=j//2
    a=(t-times[2*k])/(times[2*k+2]-times[2*k])
    return ((1-a)*coefficients[k]+a*coefficients[k+1])@P


def field_lipschitz(field,C):
    """Rational upper bound valid at every real time and everywhere in space."""
    def q(x):return Fraction.from_float(float(x))
    total=Fraction()
    for j,(size,(low,high),k,amp) in enumerate(zip(field.L,field.windows,field.angular_rate,field.amplitude)):
        L,a,b,r=q(size),q(low),q(high),q(k)
        block=C[:,j*field.m:(j+1)*field.m]
        limit=max(sum(abs(q(x)) for x in row) for knot in block for row in knot)
        total+=q(amp)*limit*(6/L+15*b/(4*(b*b-a*a))+15*r/(4*b))
    return total


def complete_axis_worlds(parent,field,radial_coeff,material,times,selected,common,r,waist,tensor,polar,checkpoint):
    """Solve directly in finite translations on the moving spatial line and plane.

    This produces two explicit world movies. The entire initial movie section
    and both protected waist collars are fixed. Spatial complements on the
    south cap use the reflected upper-cap axis.
    """
    from scipy.optimize import linprog
    from scipy.sparse import eye as speye
    times=np.asarray(times);knots=times[::2]
    if len(times)!=2*len(knots)-1:
        raise ValueError('complete axis clocks require midpoint knots')
    m=field.n;report=dict(radial_parent_coefficients=radial_coeff.tolist(),times=times.tolist(),
                           upper_cap_basis='RadialFields.scalar_columns',initial_coefficients_zero=True)
    def samples(t,xy):
        return np.concatenate([common(parent,float(t),a[:,0],a[:,1])[0] for a in np.array_split(xy,max(1,int(np.ceil(len(xy)/280))))])
    data=[samples(t,material) for t in times]
    init=data[0];T0=init[:,1:3];iv0=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    def clearance(z,z0):
        T=z[:,1:3];T0=z0[:,1:3];iv=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));u=iv@T
        gram=float(abs(np.linalg.eigvalsh(u@u.swapaxes(1,2))-1.).max())
        no=np.cross(T[:,0],T[:,1]);no/=np.linalg.norm(no,axis=1)[:,None]
        ii=np.einsum('nki,ni->nk',z[:,3:],no)[:,[0,1,1,2]].reshape(-1,2,2)
        h=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        focal=float(r*abs(np.linalg.eigvalsh(h@ii@h.swapaxes(1,2))).max())
        B=z[:,0];allp=np.vstack((B,B*np.array([1.,1.,-1.])))
        far=0.
        for i in range(0,len(B),80):
            d=allp[None]-B[i:i+80,None];sq=np.einsum('nki,nki->nk',d,d)
            dot=np.einsum('nki,ni->nk',d,no[i:i+80])
            price=np.divide(2*r*abs(dot),sq,out=np.zeros_like(sq),where=sq>1.e-12)
            far=max(far,float(price.max()))
        return np.array([gram,focal,far])
    def fit(plane,axes):
        normals=np.vstack((axes[0],axes)).copy()
        for j in range(1,len(normals)):
            if normals[j]@normals[j-1]<0:normals[j]*=-1
        # Validate each literal pair before normalizing its entire interpolating segment.
        exact=lambda u: Fraction.from_float(float(u))
        for a,b in zip(normals,normals[1:]):
            if min(sum(exact(v)**2 for v in row) for row in (a,b))<Fraction(3,4) or sum(exact(v)*exact(w) for v,w in zip(a,b)) < Fraction(-1,4):
                raise ArithmeticError('an interpolated literal free axis may vanish')
        rows=[[],[]];vals=[[],[]]
        for j,z in enumerate(data[1:],1):
            t=times[j];kk=min(j//2,len(knots)-2)
            w=np.zeros(len(knots));a=(t-knots[kk])/(knots[kk+1]-knots[kk]);w[kk]=1-a;w[kk+1]=a
            P=np.eye(3)-np.outer(normals[j],normals[j]) if plane else np.outer(normals[j],normals[j])
            T=z[:,1:3];g=T@T.swapaxes(1,2);iv=np.linalg.inv(np.linalg.cholesky(g))
            n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
            ii=np.einsum('nji,ni->nj',z[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
            scal=field.scalar_columns(z)
            for typ,h,G in ((0,iv0,g),(1,iv,ii)):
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
                        rows[typ].append(hstack([u*unweighted for u in w[1:]],format='csr'))
                        vals[typ].extend(sign*price[ii0])
        total=(len(knots)-1)*3*m;constraints=[];rhs=[]
        for typ,group in enumerate(rows):
            mat=vstack(group,format='csr');slack=np.zeros((mat.shape[0],2));slack[:,typ]=-1.
            constraints.append(hstack((mat,csr_matrix(mat.shape),csr_matrix(slack))))
            rhs.extend((float(typ)-np.asarray(vals[typ])).tolist())
        I=speye(total);Z=csr_matrix((total,2))
        constraints.extend((hstack((I,-I,Z)),hstack((-I,-I,Z))));rhs.extend([0.]*(2*total))
        sol=linprog(np.r_[np.zeros(total),np.full(total,.0006),1.,1.4],A_ub=vstack(constraints).tocsr(),
                    b_ub=rhs,bounds=[(-.03,.03)]*total+[(0.,.03)]*total+[(0.,None),(0.,None)],method='highs')
        if not sol.success:return normals,None,dict(unresolved=sol.message)
        C=np.zeros((len(knots),m,3));C[1:]=sol.x[:total].reshape(len(knots)-1,m,3)
        bound=field_lipschitz(field,C)
        factor=min(1.,float(Fraction(3,4)/bound)) if bound else 1.
        C*=factor
        checked=field_lipschitz(field,C)
        if checked>=1:raise ArithmeticError('the attained axis coefficients do not give a global diffeomorphism')
        return normals,C,dict(full_world_coefficient_count=total,linear_peak_and_focal_excess=sol.x[-2:].tolist(),
                              exact_global_spatial_displacement_lipschitz_upper=str(checked),construction_scale=factor)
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
    for plane,axes in enumerate(selected):
        key=('line','plane')[plane];normals,C,row=fit(plane,np.asarray(axes))
        report[key]=row
        if C is None or not np.any(C):
            row['new_nonzero_world']=False
            checkpoint(report);continue
        row['new_nonzero_world']=True
        row['signed_hemisphere_axis_table']=normals.tolist();row['actual_knot_coefficients']=C.tolist();row['trials']=[]
        test_j=int(np.argmax(np.max(abs(C),axis=(1,2))));test_t=knots[test_j];z=data[2*test_j][::9]
        c_test=axis_controls(times,C,normals,test_t,plane);D=field.scalar_columns(z)@c_test
        velocity=np.array([.37,-.81]);vv=np.array([velocity[0]**2,2*np.prod(velocity),velocity[1]**2])
        T=np.einsum('i,nij->nj',velocity,z[:,1:3]);S=np.einsum('i,nij->nj',vv,z[:,3:])
        def ambient(s):
            q=np.zeros_like(z);q[:,0]=z[:,0]+s*T+.5*s*s*S;q[:,1]=T+s*S
            updated=q+field.scalar_columns(q)@c_test
            return updated[:,0],updated[:,1]
        h=3.e-7;xp,tp=ambient(h);xm,tm=ambient(-h)
        v=np.einsum('i,nij->nj',velocity,(z+D)[:,1:3]);b=np.einsum('i,nij->nj',vv,(z+D)[:,3:])
        error=max(np.max(abs((xp-xm)/(2*h)-v)/(1+abs(v))),np.max(abs((tp-tm)/(2*h)-b)/(1+abs(b))))
        row['actual_world_directional_two_jet_error']=float(error)
        if not np.isfinite(error) or error>2.e-5:
            row['unresolved']='actual directional position, velocity, or acceleration disagrees';checkpoint(report);continue
        checkpoint(report)
        for scale in (1.,.5,.25,.125):
            prices=[];cylinder=-np.inf
            for t,(z,basis,S) in zip(times2,saved):
                c=axis_controls(times,scale*C,normals,t,plane)
                updated=z+basis@c
                prices.append(clearance(updated,saved[0][0]))
                # The ambient correction vanishes on the entire cylinder, so the old
                # waist object supplies exactly the cylinder of the updated world.
                direct=S.price(updated[inside],np.zeros((*updated[inside].shape,0)))[0]
                cylinder=max(cylinder,float(direct.max()))
            peak=np.max(prices,axis=0);old=baseline.max(axis=0)
            row['trials'].append(dict(factor=scale,independent_gram_focus_cap_chords=peak.tolist(),
                                      new_cylinder= cylinder,parent_cylinder=parent_cylinder))
            if peak[0]<old[0]-1.e-7 and peak[1]<=old[1]+1.e-5 and peak[2]<=old[2]+1.e-5 and cylinder<=parent_cylinder+1.e-5:
                row['accepted_real_factor']=scale
                row['new_world_requires_continuous_spatial_and_temporal_geometry']=True
                break
        checkpoint(report)
    return report
