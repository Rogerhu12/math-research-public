"""Full physical 64-span Rayleigh and principal-curvature rows for the ascending crown."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr


def signed_sites(models, residuals, lower=.85):
    """Choose each sign on every training latitude and each of 16 D3 angular intervals."""
    retained = {}
    for h, (model, values) in enumerate(zip(models, residuals, strict=True)):
        a, b, c = np.moveaxis(values, -1, 0)
        center = (a+c)/2
        radius = np.hypot((a-c)/2, b)
        angle = .5*np.arctan2(b, (a-c)/2)
        t, u = model["t"], model["u"]
        fold = np.arccos(np.clip(np.cos(3*u), -1., 1.))/np.pi
        band = np.minimum((16*fold).astype(int), 15)
        for sign in (-1, 1):
            peak = sign*center+radius
            for block in np.unique(band):
                js = np.flatnonzero(band == block)
                ks = js[peak[:,js].argmax(axis=1)]
                for i in np.flatnonzero(peak[np.arange(len(t)), ks] > lower):
                    k = int(ks[i])
                    key = (int(384*t[i]), int(128*fold[k]), sign)
                    score = float(peak[i,k])
                    if key not in retained or score > retained[key][0]:
                        phi = float(angle[i,k]+(np.pi/2 if sign < 0 else 0.))
                        retained[key] = (score,h,int(i),k,sign,phi)
    # Bound memory without losing the strongest signed row in any of 64 radial
    # by 16 angular bins. Keep the remaining highest true rows up to 4096.
    result=sorted(retained.values(), key=lambda v:-v[0])
    if len(result)<=4096:return result
    coarse={}
    for z in result:
        _,h,i,k,sign,_=z
        model=models[h]
        fold=np.arccos(np.clip(np.cos(3*model["u"][k]),-1.,1.))/np.pi
        coarse.setdefault((min(63,int(64*model["t"][i])),min(15,int(16*fold)),sign),z)
    chosen=dict.fromkeys(coarse.values())
    for z in result:
        chosen[z]=None
        if len(chosen)>=4096:break
    return list(chosen)


def material_pair(model,v,u):
    chart=model.get("material_chart")
    if chart is None:return v,u
    bs,p=chart
    angular=u/p[...,None]
    return v-bs[...,None]*angular,angular


def material_forms(fixed,model,jets):
    v,u=material_pair(model,jets[1],jets[2])
    return fixed.forms(model,(jets[0],v,u,*jets[3:]))


def material_variation(opt,model,jets,d):
    if "material_chart" not in model:return opt.variation(model,jets,d)
    v,u=material_pair(model,jets[1],jets[2])
    dv,du=material_pair(model,*opt.velocities(model,d))
    return opt.variation(model,(jets[0],v,u,*jets[3:]),d,precomputed=(dv,du))


def signed_row(model,jets,i,k,sign,phi):
    """The working row acts on physical coefficients in radial-major order."""
    R,A = model["ops"]
    eg = model["g"][i]
    p,q = np.cos(phi)/np.sqrt(eg[0]), np.sin(phi)/np.sqrt(eg[1])
    if "material_chart" in model:
        bs,chart_derivative=model["material_chart"]
        q=(q-p*bs[i,k])/chart_derivative[i,k]
    active = np.flatnonzero((R[0][i] != 0.) | (R[1][i] != 0.))
    v = p*jets[1][i,k]+q*jets[2][i,k]
    dv = p*(A[0][k].T@v)
    du = q*(A[1][k].T@v)
    row = 2*sign*(R[1][i,active,None]*dv+R[0][i,active,None]*du)
    channels = len(dv)
    indices = channels*active[:,None]+np.arange(channels)
    return indices.ravel(),row.ravel()


def build_rows(models,jets,sites,raw,peak,scales):
    data = []
    columns = []
    offsets = [0]
    values = []
    for _,h,i,k,sign,phi in sites:
        index,g = signed_row(models[h],jets[h],i,k,sign,phi)
        data.append(g*scales[index]/peak)
        columns.append(index)
        offsets.append(offsets[-1]+len(index))
        a,b,c = raw[h][i,k]
        x,y = np.cos(phi),np.sin(phi)
        values.append(sign*(x*x*a+2*x*y*b+y*y*c))
    if not data:raise ArithmeticError("No active physical signed eigenvalue")
    J = sparse.csr_matrix((np.concatenate(data),np.concatenate(columns),offsets),
                          shape=(len(values),len(scales)))
    return J,np.asarray(values)


def curvature_rows(curvature,models,jets,guard,gj,cap,scales):
    mats = []
    walls = []
    for model,jet,limit in [(guard,gj,cap)]+[(m,j,curvature.RESERVE) for m,j in zip(models,jets,strict=True)]:
        rows,ks,_ = curvature.loads(model,jet)
        select = ks > limit-.65
        if not np.any(select):continue
        # A .006 training reserve gives the predictor room for its true quadratic error.
        # The downstream geometry still tests the given actual cap.
        mats.append(sparse.csr_matrix(rows[select]*scales[None,:]/.08))
        walls.append((limit-.006-ks[select])/.08)
    n = len(scales)
    if not mats:return sparse.csr_matrix((0,n)),np.empty(0)
    return sparse.vstack(mats,format="csr"),np.concatenate(walls)


def model_directions(fixed, curvature, opt, models, jets, before, guard, gj, cap):
    peak = max(v["gram"] for v in before)
    raw = [material_forms(fixed,m,j)/peak for m,j in zip(models,jets,strict=True)]
    nr = models[0]["ops"][0][0].shape[1]
    na = models[0]["ops"][1][0].shape[-1]
    if (nr,na)!=(63,50):raise ValueError("Expected 3150 true clamped 64-span physical coefficients")
    mode = np.r_[0,0,np.repeat(np.arange(1,17),3)]
    scale = np.tile(.003/(1+(mode/6.)**2),nr)
    K,wall = curvature_rows(curvature,models,jets,guard,gj,cap,scale)
    first = sparse.diags([-np.ones(nr-1),np.ones(nr-1)],[0,1],shape=(nr-1,nr))
    second = sparse.diags([np.ones(nr-2),-2*np.ones(nr-2),np.ones(nr-2)],[0,1,2],shape=(nr-2,nr))
    reg = sparse.vstack((sparse.eye(nr*na),sparse.kron(first,sparse.eye(na)),
                         2*sparse.kron(second,sparse.eye(na))),format="csr")
    original = signed_sites(models,raw)
    if not original:raise ArithmeticError("No actual peak in the ten-grid union")
    for name,damping,goal in (("sparse-physical-mild",.25,.94),("sparse-physical-deep",.10,.89)):
        pool = {}
        y = np.zeros(len(scale))
        trace = []
        predicted = raw
        for iteration in range(4):
            for site in original if iteration==0 else signed_sites(models,predicted):
                # Old supporting planes remain when this physical point acquires a new eigenvector.
                _,h,i,k,sign,phi = site
                key=(h,i,k,sign,float(phi).hex())
                pool[key]=site
            J,offset = build_rows(models,jets,pool.values(),raw,peak,scale)
            post = offset+J@y
            # Independent all-grid contractions include the original nonzero
            # donor, 32-span base and the actual retained 64-span field.
            if iteration:
                check=[]
                for _,h,i,k,sign,phi in pool.values():
                    a,b,c=predicted[h][i,k]
                    co,si=np.cos(phi),np.sin(phi)
                    check.append(sign*(co*co*a+2*co*si*b+si*si*c))
                if np.max(abs(post-check))>3e-10:
                    raise ArithmeticError("The sparse rows differ from the whole ten-grid physical Jacobian")
            select = np.maximum(post,offset) > goal-.045
            if not np.any(select):break
            w = np.sqrt(np.clip((post[select]-goal+.045)/.045,.08,6.))
            use = (K@y-wall > -.12) if len(wall) else np.zeros(0,dtype=bool)
            mats=[J[select].multiply(w[:,None]),reg*damping]
            rhs=[w*(goal-offset[select]),np.zeros(reg.shape[0])]
            if np.any(use):
                mats.append(8*K[use]);rhs.append(8*wall[use])
            A = sparse.vstack(mats,format="csr")
            b = np.concatenate(rhs)
            # Jacobi scaling changes only the LSMR variable, including the full regularizer.
            col = 1/np.maximum(np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel()),1e-14)
            sol = lsmr(A.multiply(col),b,atol=1e-8,btol=1e-8,maxiter=110)
            trial = col*sol[0]
            if not np.isfinite(trial).all():raise ArithmeticError("Nonfinite physical LSMR step")
            # Retain the best among the actual signed affine union on a few scalar fractions.
            dt = scale*(trial-y)
            changes = [material_variation(opt,m,j,dt).reshape(q.shape)/peak
                       for m,j,q in zip(models,jets,raw,strict=True)]
            def score(a):
                return max(float(opt.spectrum((p+a*v).reshape(-1,3))[0].max())
                           for p,v in zip(predicted,changes,strict=True))
            alphas=(1.,.65,.35,.15,.06,.025,.01,0.)
            alpha=min(alphas,key=score)
            y += alpha*(trial-y)
            predicted=[q+alpha*v for q,v in zip(predicted,changes,strict=True)]
            miss=float(np.max(K@y-wall)) if len(wall) else 0.
            trace.append(dict(rows=J.shape[0],shape_rows=int(use.sum()),lsmr_iterations=int(sol[2]),
                              predicted_union=score(0.),blend=alpha,predicted_shape_excess=miss*.08))
            if alpha==0. and iteration>0:break
        d=scale*y
        norm=float(np.linalg.norm(d))
        yield name,(d if norm else None),dict(trace=trace,physical_norm=norm,peak=peak,
                                              source_shape=[nr,na],original_rows=len(original),curvature_rows=K.shape[0])


def fixture():
    rng = np.random.default_rng(382260)
    nt,nu,nr,na=4,9,7,8
    m=dict(t=np.linspace(0,1,nt),u=np.linspace(0,np.pi/3,nu),g=.8+rng.random((nt,2)))
    R=[rng.normal(size=(nt,nr)) for _ in range(2)]
    R[0][:,0]=0.;R[1][:,0]=0.
    A=[rng.normal(size=(nu,3,na)) for _ in range(2)]
    m["ops"]=(R,A)
    v=rng.normal(size=(nt,nu,3));u=rng.normal(size=(nt,nu,3))
    jets=(None,v,u)
    d=rng.normal(size=(nr,na));raw=rng.normal(size=(nt,nu,3));scales=.5+rng.random(d.size)
    sites=[(1.,0,1,2,1,.39),(1.,0,0,7,-1,1.18)]
    scan=signed_sites([m],[raw],lower=-1.)
    if not scan or set(z[4] for z in scan)!={-1,1}:raise ArithmeticError("The histogram lost a Rayleigh branch")
    J,val=build_rows([m],[jets],sites,[raw],1.,scales)
    analytic=J@(d.ravel()/scales)
    finite=[]
    for _,_,i,k,sgn,phi in sites:
        p,q=np.array([np.cos(phi),np.sin(phi)])/np.sqrt(m["g"][i])
        base=p*v[i,k]+q*u[i,k]
        step=p*A[0][k]@(R[1][i]@d)+q*A[1][k]@(R[0][i]@d)
        eps=1e-6
        finite.append(sgn*((base+eps*step)@(base+eps*step)-(base-eps*step)@(base-eps*step))/(2*eps))
    err=float(np.max(abs(analytic-finite)))
    if err>3e-8:raise ArithmeticError(("Physical sparse Rayleigh row differs from central difference",err))
    m["material_chart"]=(.13*rng.normal(size=(nt,nu)),.7+.6*rng.random((nt,nu)))
    marked,_=build_rows([m],[jets],sites,[raw],1.,scales)
    tangent=marked@(d.ravel()/scales)
    vm,um=material_pair(m,v,u)
    dV=np.einsum("tk,uck->tuc",R[1]@d,A[0],optimize=True)
    dU=np.einsum("tk,uck->tuc",R[0]@d,A[1],optimize=True)
    dm,am=material_pair(m,dV,dU)
    check=[]
    for _,_,i,k,sgn,phi in sites:
        p,q=np.array([np.cos(phi),np.sin(phi)])/np.sqrt(m["g"][i])
        y=p*vm[i,k]+q*um[i,k];h=p*dm[i,k]+q*am[i,k];eps=1e-6
        check.append(sgn*((y+eps*h)@(y+eps*h)-(y-eps*h)@(y-eps*h))/(2*eps))
    cerr=float(np.max(abs(tangent-check)))
    if cerr>3e-8:raise ArithmeticError(("True charted position Jacobian is inconsistent",cerr))
    return dict(two_signs=len(sites),physical_rows_shape=list(J.shape),centered_error=err,charted_error=cerr)
