"""Construct the ten Cartesian material jets using the target curvature at a real spline site."""
import itertools
import numpy as np

PAIRS = ((0,0),(0,1),(1,1))
TRIPLES = ((0,0,0),(0,0,1),(0,1,1),(1,1,1))
TANGENT_SYSTEM = np.zeros((9,8))
for index, ((i,j),(k,l)) in enumerate(itertools.product(PAIRS,repeat=2)):
    for material, column in (((i,k,l), j), ((j,k,l), i)):
        TANGENT_SYSTEM[index,2*TRIPLES.index(tuple(sorted(material)))+column] += 1
TANGENT_INVERSE = np.linalg.pinv(TANGENT_SYSTEM)

def ten_jets(basis, sites, controls, shape):
    """Differentiate each actual quintic polynomial within its own material cell."""
    first = basis(sites,*shape,2).jets(controls)
    third = []
    factors = np.array([-137.,300.,-300.,200.,-75.,12.])/60
    for axis in range(2):
        forward = np.where((sites[:,axis]*shape[axis])%1 <= .5,1.,-1.)/(12*shape[axis])
        derivative = factors[0]*first[:,[3,4,5]]
        for step in range(1,6):
            moved = sites.copy()
            moved[:,axis] += step*forward
            other = basis(moved%1,*shape,2).jets(controls)
            derivative += factors[step]*other[:,[3,4,5]]
        third.append(derivative/forward[:,None,None])
    # d_x X_xx, d_y X_xx, d_x X_yy, d_y X_yy
    mixed_error = max(np.max(abs(third[1][:,0]-third[0][:,1])),
                      np.max(abs(third[0][:,2]-third[1][:,1])))
    if mixed_error > 3.e-7*(1+max(np.max(abs(entry)) for entry in third)):
        raise ArithmeticError('inconsistent mixed derivatives of the actual quintic field')
    return np.concatenate([first,np.stack((third[0][:,0],third[1][:,0],
                                           third[0][:,2],third[1][:,2]),axis=1)],axis=1)

def target_geometry(metric, sites):
    step = 2.**-14
    g = metric(sites)
    dg = []
    dd = np.empty((len(sites),2,2,2,2))
    directions = step*np.eye(2)
    for axis,e in enumerate(directions):
        m,p = metric((sites-e)%1), metric((sites+e)%1)
        dg.append((p-m)/(2*step))
        dd[:,axis,axis] = (p-2*g+m)/step**2
    e,f = directions
    mixed = (metric((sites+e+f)%1) - metric((sites+e-f)%1)
             - metric((sites-e+f)%1) + metric((sites-e-f)%1))/(4*step**2)
    dd[:,0,1] = dd[:,1,0] = mixed
    return g,np.stack(dg,axis=1),dd

def bounded_principal_values(old, product):
    if abs(product)>1 or not np.isfinite(product):
        raise ArithmeticError('target metric curvature exceeds the available radius at a center')
    if product==0:
        options = [np.array([0.,np.clip(old[1],-1,1)]),np.array([np.clip(old[0],-1,1),0.])]
    else:
        absolute = abs(product)
        options = []
        for sign in (-1.,1.):
            second = sign*np.sign(product)
            roots = np.roots([1.,-sign*old[0],0.,absolute*second*old[1],-absolute**2])
            trials = [absolute,1.]
            trials.extend(float(z.real) for z in roots if abs(z.imag)<1.e-7 and absolute<=z.real<=1)
            options.extend(np.array([sign*x,second*(absolute/x)]) for x in trials)
    return min(options,key=lambda x: np.linalg.norm(x-old))

def metric_jet_increment(jets, goal, derivative, second, radius):
    T, H = jets[1:3], jets[3:6]
    old_factor = np.linalg.cholesky(T@T.T)
    new_factor = np.linalg.cholesky(goal)
    U = new_factor@np.linalg.solve(old_factor,T)
    normal = np.cross(T[0],T[1])
    normal /= np.linalg.norm(normal)
    old_b = np.array([[H[0]@normal,H[1]@normal],[H[1]@normal,H[2]@normal]])
    left = np.linalg.solve(old_factor,old_b)
    old_k,axes = np.linalg.eigh(np.linalg.solve(old_factor,left.T).T)
    tangent = np.empty((2,2,3))
    for i,j in PAIRS:
        connection = .5*np.array([derivative[i,j,m]+derivative[j,i,m]-derivative[m,i,j] for m in (0,1)])
        tangent[i,j] = tangent[j,i] = np.linalg.solve(goal,connection)@U
    curvature_numerator = (second[0,1,0,1]-.5*(second[1,1,0,0]+second[0,0,1,1])
                           +tangent[0,1]@tangent[0,1]-tangent[0,0]@tangent[1,1])
    product = radius**2*curvature_numerator/np.linalg.det(goal)
    principal = bounded_principal_values(radius*old_k,product)/radius
    b = new_factor@((axes*principal)@axes.T)@new_factor.T
    full_hessian = tangent+b[:,:,None]*normal
    rhs = np.array([second[k,l,i,j]-full_hessian[i,k]@full_hessian[j,l]
                    -full_hessian[i,l]@full_hessian[j,k]
                    for (i,j),(k,l) in itertools.product(PAIRS,repeat=2)])
    coefficients = TANGENT_INVERSE@rhs
    if np.linalg.norm(TANGENT_SYSTEM@coefficients-rhs)>1.e-8*(1+np.linalg.norm(rhs)):
        raise ArithmeticError('Gauss compatibility failed at the actual material center')
    cubic = np.linalg.solve(goal,coefficients.reshape(4,2).T).T@U
    cubic += (jets[6:]@normal)[:,None]*normal
    return np.vstack((np.zeros(3),U-T,
                      np.array([full_hessian[i,j] for i,j in PAIRS])-H,cubic-jets[6:]))

def control_patch(k, sites, K, d, width, strength, rho, white, cap, parent):
    if not sites:
        return np.zeros_like(K[k])
    law = parent.shifts.law
    q = np.asarray(sites)
    local_scale = float(parent.gain(k,rho))
    net = K[k]/d
    def goal(points):
        tangents = law.Basis(points,*law.SH,1).jets(net)[:,1:3]
        inverse = np.linalg.inv(white(points))
        reference = (inverse@inverse.swapaxes(-1,-2))/local_scale**2
        return (1-strength)*(tangents@tangents.swapaxes(-1,-2))+strength*reference
    jets = ten_jets(law.Basis,q,net,law.SH)
    g, dg, ddg = target_geometry(goal,q)
    wanted = np.stack([metric_jet_increment(j,G,D,H,float(cap)/(10*local_scale))
                       for j,G,D,H in zip(jets,g,dg,ddg)])
    grid = law.grid(law.SH,0.).reshape(*law.SH,2)
    fields = []
    for site in q:
        u,v = np.moveaxis(((grid-site+.5)%1-.5)/width,-1,0)
        window = np.maximum(0.,1-u*u-v*v)**6
        fields.extend(window*f for f in (1.,u,v,u*u/2,u*v,v*v/2,u**3/6,u*u*v/2,u*v*v/2,v**3/6))
    fields = np.stack(fields,axis=-1)
    evaluated = ten_jets(law.Basis,q,fields,law.SH)
    weights = width**np.array([0,1,1,2,2,2,3,3,3,3])
    equations = (evaluated*weights[None,:,None]).reshape(len(q)*10,-1)
    rhs = (wanted*weights[None,:,None]).reshape(len(q)*10,3)
    coeff = np.linalg.solve(equations,rhs)
    correction = fields@coeff
    if (not np.all(np.isfinite(correction)) or np.max(abs(correction))>.6
            or np.linalg.norm(equations@coeff-rhs)>2.e-8*(1+np.linalg.norm(rhs))):
        raise ArithmeticError('ill-conditioned physical cubic jet solve')
    return np.rint(correction*d).astype(np.int64)
