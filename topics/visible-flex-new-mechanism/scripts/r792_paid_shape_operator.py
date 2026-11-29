"""All shape/pose Jacobian columns, deterministic radial support and complete augmented QR/SVD."""
import numpy as np
from r785_actual_matched_pose_search import arrays
from r792_same_material_full_observer import integral,active_radii,derivative_part,constrained_rows


def scales(g):
    d=g.D;s=np.ones(d.size);p,a,b=d.split(s);p[:]=(.12,.02,.02,.02)
    a[:]=(.15,.15,.15,.025,.025,.025)
    js=np.array([0]+[j for j in range(1,d.k+1) for _ in (0,1)])
    b[:]=.0025/(1+.20*js[None,:,None]);return s


def model(book,key,g,x,theta,opt,method='complex'):
    sc=scales(g);w,dw=integral(g.r);n=len(x)
    raw=arrays(book,key+'_actual_rows',lambda:dict(zip(('r','cap'),constrained_rows(g,x,theta))))
    R=raw['r'];cap=float(raw['cap']);width=R.shape[1];cols=[]
    for j in range(n):
        def col():
            ix=active_radii(g,j)
            if method=='complex':
                z=x.astype(complex);z[j]+=1j*1e-25*sc[j]
                r,p=derivative_part(g,ix,z,theta,w,dw)
                dr,dp=r.imag/1e-25,p.imag/1e-25
            else:
                for i,eps in enumerate((3e-6,7e-7,1.5e-7)):
                    def evaluate(sign):
                        y=x.copy();y[j]+=sign*eps*sc[j]
                        try:
                            r,p=derivative_part(g,ix,y,theta,w,dw)
                            return dict(rows=r,phase=np.array(p),regular=np.array(True))
                        except (FloatingPointError,ArithmeticError) as e:
                            return dict(regular=np.array(False),why=np.frombuffer(str(e).encode(),np.uint8))
                    a,b=[arrays(book,key+f'_trueFD_{j}_{i}_{t}',lambda sign=sign:evaluate(sign)) for t,sign in enumerate((-1.,1.))]
                    if bool(a['regular']) and bool(b['regular']):
                        dr=(b['rows']-a['rows'])/(2*eps);dp=float((b['phase']-a['phase'])/(2*eps));break
                else:raise FloatingPointError('No actual two-sided shape column '+str(j))
            return dict(ids=ix,dr=dr,endpoint=np.array(.1*(dp+(sc[0] if j==0 else 0.))))
        cols.append(arrays(book,key+f'_complete_column_{j}',col))
    def qr(name,ids,fn):
        saved=arrays(book,name,lambda:dict(ids=ids,R=np.linalg.qr(fn(),mode='r')))
        return saved['ids'],saved['R']
    ref=[];block=opt['radial_rows_per_qr']
    for l in range(0,len(g.r),block):
        h=min(l+block,len(g.r));slots=[]
        for j,c in enumerate(cols):
            a,b=np.searchsorted(c['ids'],(l,h))
            if a<b:slots.append((j,a,b))
        ids=np.array([a for a,b,c in slots],int)
        def leaf():
            z=np.zeros((h-l,width,len(slots)+1));z[:,:,-1]=R[l:h]
            for i,(j,a,b) in enumerate(slots):
                c=cols[j];z[c['ids'][a:b]-l,:,i]=c['dr'][a:b]
            return z.reshape((h-l)*width,-1)
        ref.append(qr(key+f'_leaf_{l}',ids,leaf))
    ref.append((np.arange(n),np.array([[*[float(c['endpoint']) for c in cols],cap]])))
    depth=0
    while len(ref)>1:
        nxt=[]
        for i in range(0,len(ref),2):
            if i+1==len(ref):nxt.append(ref[i]);continue
            pair=ref[i:i+2];ids=np.union1d(pair[0][0],pair[1][0])
            def merge():
                zz=[]
                for support,m in pair:
                    z=np.zeros((len(m),len(ids)+1));z[:,np.searchsorted(ids,support)]=m[:,:-1];z[:,-1]=m[:,-1];zz.append(z)
                return np.vstack(zz)
            nxt.append(qr(key+f'_qr_merge_{depth}_{i}',ids,merge))
        ref=nxt;depth+=1
    ids,root=ref[0]
    if not np.array_equal(ids,np.arange(n)):raise ArithmeticError('An actual Jacobian column disappeared.')
    def decompose():
        u,s,Vh=np.linalg.svd(root[:,:-1],full_matrices=False)
        if len(s)!=n:raise ArithmeticError('Incomplete singular space.')
        co=u.T@root[:,-1];ds=[-Vh.T@((s/(s*s+mu*mu))*co) for mu in opt['ridge']]
        return dict(original_shape=x,all_scalings=sc,all_s=s,all_vh=Vh,all_u=u,all_rhs_coordinates=co,
                    original_augmented_R=root,directions=np.array(ds))
    out=arrays(book,key+'_actual_svd_and_directions',decompose)
    if not np.array_equal(out['original_shape'],x):raise ValueError('Different accepted shape state.')
    return out,cols


def check(book,key,g,x,theta,svd,cols):
    sc=svd['all_scalings'];n=len(sc)
    for j in range(2):
        q=np.cos((1+j)*(np.arange(n)+.5));q/=np.linalg.norm(q);eps=3e-6
        def side(sign):
            try:
                r,p=constrained_rows(g,x+sign*eps*q*sc,theta)
                return dict(rows=r,endpoint=np.array(p),regular=np.array(True))
            except (FloatingPointError,ArithmeticError) as e:
                return dict(regular=np.array(False),reason=np.frombuffer(str(e).encode(),np.uint8))
        a,b=[arrays(book,key+f'_direction_{j}_side_{i}',lambda sign=sign:side(sign)) for i,sign in enumerate((-1,1))]
        if not (bool(a['regular']) and bool(b['regular'])):return False
        def compare():
            v=np.zeros_like(a['rows']);p=0.
            for t,c in zip(q,cols):v[c['ids']]+=t*c['dr'];p+=t*float(c['endpoint'])
            obs=(b['rows']-a['rows'])/(2*eps);oe=float((b['endpoint']-a['endpoint'])/(2*eps))
            err=np.hypot(np.linalg.norm(obs-v),oe-p);nm=np.hypot(np.linalg.norm(v),p)
            return dict(expected_rows=v,expected_endpoint=np.array(p),observed_rows=obs,observed_endpoint=np.array(oe),
                        relative_error=np.array(err/max(nm,1e-8)),all_scaled_direction=q)
        d=arrays(book,key+f'_direction_{j}_actual_difference',compare)
        if float(d['relative_error'])>4e-4:return False
    return True
