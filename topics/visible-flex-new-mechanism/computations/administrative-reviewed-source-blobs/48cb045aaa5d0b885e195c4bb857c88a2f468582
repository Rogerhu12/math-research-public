"""Find a secondary signed meridian channel while calibrating a new primary threefold ground and static ellipse."""
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import Legendre,leggauss
from scipy.special import eval_jacobi
from r935_select_a_new_bernstein_meridian_by_its_twofold_ground_mode_and_cubic_stress import spectral
from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import FixedInverse,meridian,first,targets,parts,Jacobi


def profile(b,a,d):
    return Polynomial([b,0,1-b+a-d,0,-a+3*d,0,-2*d])


def primary(a,d,cfg,z,w):
    deg=cfg['primary_degree']
    def read(b):
        return spectral(profile(b,a,d),3,z,w,deg)
    left,right=cfg['b_range']
    def positive(b):
        return min(b,b+(1-b+a-d)/3,b+2*(1-b)/3+(a+d)/3,1.)>.045
    bracket=None;rows=[]
    for b in np.linspace(left,right,9):
        if not positive(b):continue
        x=float(read(b)[0][0]);rows.append((float(b),x))
        if len(rows)>1 and rows[-2][1]<0<x:
            bracket=(rows[-2][0],float(b));break
    if bracket is None:raise ValueError(('no positive threefold bracket',a,d,rows))
    l,r=bracket
    for _ in range(cfg['bisect']):
        b=(l+r)/2
        if read(b)[0][0]<0:l=b
        else:r=b
    b=(l+r)/2;e,vec,*_=read(b);co=np.zeros(2*deg-1);co[::2]=vec[:,0];co/=Legendre(co)(0.)
    return dict(a=float(a),secondary_bias=float(d),b=b,m=3,aspect=1.,A=co.tolist(),primary_eigenvalue=float(e[0]),
                primary_bracket=[l,r],positive_bracket_probes=rows,
                definition='U=b+(1-b)v+a*v*(1-v)+d*v*(1-v)*(2v-1), v=z^2')


def eigen(model,k,z,w,cfg):
    U=profile(model['b'],model['a'],model['secondary_bias'])
    vals,vec,*_=spectral(U,k,z,w,cfg['secondary_degree'],cfg['eigen_count'])
    return vals,vec


def eigen_field(model,k,co,deg):
    # co uses an L2-normalized full-meridian Frobenius field s^(k+1) A.
    f=Legendre(co);n=2*deg+7;z=np.cos((np.arange(n)+.5)*np.pi/n)
    s,S,R,Rp,*_=meridian(model,z)
    C=(k*(k+1)*z*R*f(z)-S*(R*f.deriv()(z)+(k*k-1)*Rp*f(z)))/(k*k)
    values=[(k-1)*f(z)/(2*k),(k+1)*S*f(z)/(2*k),C];fields=[]
    for alpha,odd,v in zip((k,k-2,k-1),(0,0,1),values):
        ids=np.arange(odd,deg+1,2)
        mat=np.column_stack([eval_jacobi(int(j),alpha,alpha,z) for j in ids])
        scale=np.maximum(1e-22,np.linalg.norm(mat,axis=0))
        x=np.linalg.lstsq(mat/scale,v,rcond=1.e-13)[0]/scale
        cs=np.zeros(deg+1);cs[ids]=x;fields.append(Jacobi(alpha,cs))
    return {k:fields}


def coupling(model,k,co,inv,P,W):
    z=inv.check_z;w=inv.check_w;p=inv.p
    s,S,R,Rp,rho,rp,h,*_=meridian(model,z)
    f=Legendre(co);u=s**(k+1)*f(z);up=s**(k-1)*(-(k+1)*z*f(z)+S*f.deriv()(z))
    E,D,G=(-v for v in targets([first(model,z,p),parts(W,z,p,3)],p,P))
    def score(vw,ww):
        return np.sum(w*(-k*k*u*(E@vw)/(2*rho)+k*(up/rho-u*rp/rho**2)*(D@ww)-k*k*u*h*(G@vw)/(2*rho)))*2/len(p)
    return [float(score(np.cos(k*p),np.sin(k*p))),float(score(np.sin(k*p),-np.cos(k*p)))]


def scan(cfg,pay,record,save):
    z,w=leggauss(cfg['ground_nodes']);cache={}
    def probe(a,d):
        key=(float(a),float(d))
        if key in cache:return cache[key]
        model=pay('new primary meridian and all elliptic pole data',lambda:primary(*key,cfg,z,w))
        spectra={}
        for k in cfg['channels']:
            vals,vec=pay('new secondary signed eigenpairs on the same static meridian',lambda:eigen(model,k,z,w,cfg))
            spectra[k]=(vals,vec)
        cache[key]=model,spectra
        record.append(dict(shape=key,b=model['b'],spectra={k:v[0].tolist() for k,v in spectra.items()}));save()
        return model,spectra
    for a in cfg['shape_parameters']:
        for d in cfg['biases']:
            try:probe(a,d)
            except (ValueError,np.linalg.LinAlgError) as e:record.append(dict(shape=[a,d],error=repr(e)));save()
    edges=[]
    for a in cfg['shape_parameters']:
        line=sorted(d for aa,d in cache if aa==a)
        for l,r in zip(line,line[1:]):
            for k in cfg['channels']:
                v=cache[(a,l)][1][k][0];w1=cache[(a,r)][1][k][0]
                for j in range(len(v)):
                    if v[j]*w1[j]<0:edges.append((min(abs(v[j]),abs(w1[j])),k,j,a,l,r))
    for _,k,j,a,l,r in sorted(edges)[:cfg['max_crossings']]:
        ll=float(cache[(a,l)][1][k][0][j])
        for _ in range(cfg['secondary_bisect']):
            d=(l+r)/2
            if abs(d)<1.e-9:d=l+.46*(r-l)
            try:x=float(probe(a,d)[1][k][0][j])
            except (ValueError,np.linalg.LinAlgError):break
            if np.sign(x)==np.sign(ll):l=d
            else:r=d
    candidates=[]
    for key,(model,sp) in cache.items():
        for k,(vals,vec) in sp.items():
            for j,x in enumerate(vals):
                guard=cfg['secondary_guard']
                distance=abs(np.log(max(1.e-10,abs(x))/guard))
                candidates.append((distance,key,k,j))
    chosen=[];seen=set()
    ordered=sorted(candidates)
    # Reserve one candidate per sampled sign before using the remaining profiles.
    for side in (-1,1,0):
        for distance,key,k,j in ordered:
            if key in seen or (side and np.sign(cache[key][1][k][0][j])!=side):continue
            chosen.append((key,k,j));seen.add(key)
            if side or len(chosen)>=cfg['profile_finalists']:break
        if len(chosen)>=cfg['profile_finalists']:break
    rows=[];models={}
    for key,k,j in chosen:
        model,sp=cache[key];models[key]=model
        vals,vec=sp[k];co=np.zeros(2*len(vec)-1);co[::2]=vec[:,j]
        if Legendre(co)(0.)<0:co=-co
        inv=pay('static compatible cubic projection with one fixed signed inverse',lambda:FixedInverse(model,cfg['projection']))
        def cubic(P):
            return pay('true meridional test data for the numerical cubic axis',lambda:inv.series(P,3,False)[1][3][0])
        hh=cubic((1,0,0));zz=cubic((0,0,1));hz=cubic((1,0,1))-hh-zz;ee=cubic((0,1,0))
        for sig in cfg['means']:
            q2=-(hh*sig*sig+hz*sig+zz)/ee if abs(ee)>1e-13 else -1.
            for sign in (-1,1):
                pos=q2>0 and np.sqrt(q2)<sig
                q=sign*(np.sqrt(q2) if pos else min(.05,.13*sig));P=(sig,float(q),1.)
                fields,work,debt=pay('new unsquared fifth work and third forcing of the selected secondary mode',
                                     lambda:inv.series(P,5,False))
                J=pay('coupling both quadratures with the L2-normalized secondary eigenfunction',
                      lambda:coupling(model,k,co,inv,P,fields[0]))
                lam=float(vals[j]);residue=3*(9/8)*((k*k-1)/(k*k))*sum(x*x for x in J)
                row=dict(key=key,a=key[0],d=key[1],s=sig,q=float(q),index=j,k=k,secondary_eigenvalue=lam,
                         secondary_legendre=co.tolist(),two_couplings=J,residue=residue,
                         predicted_singular_term=residue/lam if lam!=0 else None,
                         cubic_curve_positive=bool(pos),cubic=work[3],fifth=work[5],
                         cost=float(abs(work[5][0])+cfg['cubic_penalty']*abs(work[3][0])))
                rows.append(row)
        record.append(dict(ellipse_fits_for=key,selected_k=k,secondary_index=j,ellipses=rows[-2*len(cfg['means']):]));save()
    if not rows:raise ValueError('no finite regular secondary proposal')
    final=[];seen=set()
    for row in sorted(rows,key=lambda a:a['cost']):
        tag=(row['key'],np.sign(row['q']))
        if tag in seen:continue
        final.append(row);seen.add(tag)
        if len(final)>=cfg['finalists']:break
    return models,final
