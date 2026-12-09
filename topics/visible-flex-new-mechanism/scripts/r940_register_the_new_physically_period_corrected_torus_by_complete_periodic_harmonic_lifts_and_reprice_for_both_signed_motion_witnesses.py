"""Build one periodic material atlas on the returned physical torus, price the full three-component metric and register the same material markers at both endpoints."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import map_coordinates
from geometry import Basis
from period_return_before_conformal_area import ReturnedWorld
from exact_periods import Periods
from affine_seven_step import sqrtp
from conformal_equal_area_physical_family import move,qval
from coordinate_accepted_torus import fullchart
from physical_ridge_work import signed
from wide_physical_endpoints import time_pair
from canonical_joint_normal import report

CAP=2.634433801231

def grid(n):
    return np.indices(n).reshape(2,-1).T/np.asarray(n)

def coefficient(values):
    n,m=values.shape[:2]
    def symbol(n):
        u=2*np.pi*np.fft.fftfreq(n)
        return (66+52*np.cos(u)+2*np.cos(2*u))/120.
    f=np.fft.fft2(values,axes=(0,1))/(symbol(n)[:,None,None]*symbol(m)[None,:,None])
    return np.fft.ifft2(f,axes=(0,1)).real

def chart_coefficients(D):
    n,m=D.shape[:2]
    # Subtract the degree-one affine lift and recover the unique zero-mean
    # potentials. No choice of origin from the harmonic package is assumed.
    k=np.stack(np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(m)*m,indexing='ij'),axis=-1)
    g=np.fft.fft2(D-np.eye(2),axes=(0,1))
    den=(k*k).sum(axis=-1);den[0,0]=1
    p=np.einsum('abi,abij->abj',k,g)/(2j*np.pi*den[:,:,None]);p[0,0]=0
    back=np.fft.ifft2(2j*np.pi*k[:,:,:,None]*p[:,:,None,:],axes=(0,1)).real
    err=float(np.max(abs(back-(D-np.eye(2)))))
    if err>1e-6:raise ArithmeticError(('harmonic gradients are not complementary closed lifts',err))
    return coefficient(np.fft.ifft2(p,axes=(0,1)).real),err

def extraction():
    from math import comb
    return np.array([[sum((-1)**k*comb(6,k)*sum(comb(i,p)*(5-j-k)**(5-p) for p in range(i+1))
                      for k in range(6-j)) for j in range(6)] for i in range(6)],dtype=np.int64)

def patches(C):
    E=extraction()
    a=sum(np.roll(C,2-j,axis=-3)[...,None,:,:]*E[:,j,None,None] for j in range(6))
    # (time,n,m,dim) -> (time,n,6,m,dim)
    a=np.swapaxes(a,-3,-2)
    b=sum(np.roll(a,2-j,axis=-3)[...,None,:]*E[:,j,None] for j in range(6))
    return b

def bern(q,n):
    from math import comb
    return np.column_stack([comb(n,i)*q**i*(1-q)**(n-i) for i in range(n+1)])

def spline(z,C,derivative=True):
    n,m=C.shape[:2];v=(z%1)*[n,m];i=np.floor(v).astype(int);a=v-i;i%=np.array([n,m]);P=C[i[:,0],i[:,1]]
    b,e=bern(a[:,0],5),bern(a[:,1],5)
    value=np.einsum('pi,pj,pijc->pc',b,e,P)
    if not derivative:return value
    x=5*n*np.einsum('pi,pj,pijc->pc',bern(a[:,0],4),e,np.diff(P,axis=1))
    y=5*m*np.einsum('pi,pj,pijc->pc',b,bern(a[:,1],4),np.diff(P,axis=2))
    return value,np.stack((x,y),axis=-1)

def chart(x,C):
    v,d=spline(x,C)
    return x+v,np.eye(2)+d

def split(a,axis):
    z=np.moveaxis(a,axis,0);n=len(z)-1;power=1 if axis==0 else 5
    left=[];right=[]
    for i in range(n+1):
        left.append(z[0]*2**(power-i));right.append(z[-1]*2**(power-i));z=z[:-1]+z[1:]
    return [np.moveaxis(np.stack(k),0,axis) for k in (left,right[::-1])],2**power

def products(a,b):
    return [int(i)*int(j) for i in a for j in b]

def integer_atlas(c):
    den=14400*2**32
    if np.max(abs(c))*14400.*max(c.shape[1:3])*10>=2**61:raise ArithmeticError('integer conversion exceeds checked word range')
    B=patches(c);n,m=B.shape[1:3]
    X=np.diff(B,axis=3)*(5*n);Y=np.diff(B,axis=4)*(5*m)
    X[...,0]+=den;Y[...,1]+=den
    visits=0;minimum=1.;failed=0
    def cell(x,y,d,depth):
        nonlocal visits,minimum
        visits+=1
        ranges=lambda w,j:(w[...,j].min(),w[...,j].max())
        a=min(products(ranges(x,0),ranges(y,1)))-max(products(ranges(x,1),ranges(y,0)))
        if a>0:
            minimum=min(minimum,a/d**2);return True
        if depth>=9:return False
        axis=(1,2,0)[depth%3];xx,mul=split(x.astype(object),axis);yy,_=split(y.astype(object),axis)
        return all(cell(q,r,d*mul,depth+1) for q,r in zip(xx,yy))
    for i in range(len(B)-1):
        for j in range(n):
            for k in range(m):
                if not cell(X[i:i+2,j,k],Y[i:i+2,j,k],den,0):
                    failed+=1;return None,(visits,failed,0.)
    return B.astype(float)/den,(visits,failed,minimum)

def lift_inverse(z,C):
    x=z.copy()
    for count in range(25):
        y,J=chart(x,C);e=y-z
        r=np.linalg.norm(e,axis=1)
        if r.max()<2e-10:return x%1.,J
        d=np.linalg.solve(J,e[:,:,None])[:,:,0]
        for _ in range(12):
            n=chart(x-d,C)[0]-z;bad=(np.linalg.norm(n,axis=1)>r*.99999)&(r>3e-12)
            if not bad.any():break
            d[bad]*=.5
        x-=d
    raise ArithmeticError(('inverse lift residual',float(np.max(abs(chart(x,C)[0]-z)))))

def sample(a,z):
    n,m=a.shape[:2]
    args=np.vstack((z[:,0]*n,z[:,1]*m))
    flat=a.reshape(n,m,-1)
    out=np.column_stack([map_coordinates(flat[:,:,j],args,order=3,mode='grid-wrap') for j in range(flat.shape[2])])
    return out.reshape(len(z),*a.shape[2:])

def mix(t,x,C):
    i,h=time_pair(t,x)
    return (1-h)*C[i]+h*C[i+1]

def whole(w,t,x,C,b,s):
    y,J=lift_inverse(x,C);W=w.physical(t,y);den=qval(W[:,0],b)[0]
    if den.min()<=.2:raise ArithmeticError('near conformal pole')
    T=np.linalg.solve(J.transpose(0,2,1),W[:,1:3])*(s/den)[:,None,None]
    return move(W[:,0],b,s),T@T.transpose(0,2,1),float(np.linalg.det(J).min())

def improve_witness(X,Y,sign,niter,cap):
    n=len(X);w=np.full(n,1/n);best=(-1.,None)
    for it in range(niter+1):
        xc=X-w@X;yc=Y-w@Y;u,_,vh=np.linalg.svd(xc.T@(w[:,None]*yc))
        u[:,-1]*=sign*np.sign(np.linalg.det(u@vh));res=np.sum((xc@(u@vh)-yc)**2,axis=1)
        f=w@res
        if f>best[0]:best=(f,w.copy())
        j=int(np.argmax(res))
        if res[j]-f<1e-8:break
        rate=2/(it+4);w*=1-rate;w[j]+=rate
    weights=np.rint(best[1]*2**35)/2**35
    record=dict(labels=list(range(n)),weights=weights.tolist(),sign=int(sign))
    return signed(X,Y,record)[0]/cap,weights

def main(factory=None):
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    if factory is None:
        Z=np.load(p/'physically_returned_five_step_torus_with_independent_conformal_area_and_contact_response.npz')
        w=ReturnedWorld(p);w.saved.update({float(t):c.copy() for t,c in zip(Z['tref'],Z['affine'])})
        bs,bt=Z['mob'],Z['knots'];parameter=lambda t:mix(t,bt,bs);cap=CAP;label='originally returned world with independent focal failure'
    else:
        w,parameter,cap,label=factory(p)
    tc=np.linspace(0,1,17);sh=(35,43);x=grid(sh)
    cache=w.chart(x),[v.toarray() for v in Basis(x,*w.shape,2).b]
    C=[];scales={};check=[];target=None
    hard=fullchart(np.array(w.base.f.raw_marks),w.base.f.layers)[0]
    prev=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
    def scale(t):
        if t not in scales:
            W=w.physical(t,x,cache);b=parameter(t)
            area=(np.linalg.norm(np.cross(W[:,1],W[:,2]),axis=1)/qval(W[:,0],b)[0]**2).mean()
            scales[t]=(area,np.sqrt(scales[0.][0]/area) if t else 1.)
        return scales[t][1]
    for t in tc:
        W=w.physical(t,x,cache);h=Periods(W[:,1:3].reshape(*sh,2,3))
        H=h.H/np.sqrt(np.linalg.det(h.H))
        if target is None:target=np.linalg.inv(H)
        c,e=chart_coefficients(h.D);u,J=chart(x,patches(c)/14400)
        check.append([t,e,np.linalg.det(J).min(),float(np.max(abs(J.transpose(0,2,1).reshape(*sh,2,2)-h.D)))])
        if check[-1][2]<=0:raise ArithmeticError(('orientation of sampled harmonic lift',check[-1]))
        C.append(c);scale(t)
    raw=np.asarray(C);certificate=[]
    for alpha in (1.,.99,.97,.93,.85,.7,.5,.25,0.):
        ca=np.rint(raw*(alpha*2**32)).astype(np.int64);C,proof=integer_atlas(ca);certificate.append((alpha,*proof))
        if C is not None:break
    if C is None:raise ArithmeticError('identity atlas failed its integer proof')
    lam,U=np.linalg.eigh(target);vh=(U*lam**(-.5))@U.T
    marks=chart(hard,C[0])[0];X0=move(w.physical(0.,hard)[:,0],parameter(0.),1.)
    shape=(29,37);g=grid(shape);A=[];positions=[]
    for t,c in zip(tc,C):
        X,G,j=whole(w,t,g,c,parameter(t),scale(t))
        A.append(np.linalg.eigvalsh(vh@G@vh).reshape(*shape,2));positions.append(X.reshape(*shape,3))
    A=np.asarray(A);span=lambda l,r:float(np.max((r-l)/(r+l)))
    def signed_witness(Y):
        return np.asarray([signed(X0,Y,record)[0]/cap for record in prev])
    extra=(grid((11,13))+[.337/11,.421/13])%1.;codes=np.vstack((marks,extra));Xextra=whole(w,0.,extra,C[0],parameter(0.),scale(0.))[0];XT=np.vstack((X0,Xextra))
    l0=A[0,:,:,0].ravel();r0=A[0,:,:,1].ravel()
    shifts=(grid((27,31))+.5)%1-.5;pool=[]
    for beta in shifts:
        cand=sample(A[-1],g+beta)
        l=np.minimum(l0,cand[:,0]);r=np.maximum(r0,cand[:,1])
        Y=sample(positions[-1],codes+beta);motion=np.maximum(signed_witness(Y[:len(marks)]),[improve_witness(XT,Y,int(row['sign']),12,cap)[0] for row in prev])
        pool.append([span(l,r),*motion,*beta])
    pool=np.asarray(pool);idx=np.argsort(pool[:,0]+50*np.maximum(0,.301-pool[:,1:3].min(axis=1)))
    best=None
    for j in idx[:18]:
        beta=pool[j,-2:];Y=whole(w,1.,codes+beta,C[-1],parameter(1.),scale(1.))[0];orig=signed_witness(Y[:len(marks)])
        extra_w=[improve_witness(XT,Y,int(row['sign']),140,cap) for row in prev];m=np.maximum(orig,[v[0] for v in extra_w])
        key=pool[j,0]+50*max(0,.3008-min(m))
        if best is None or key<best[0]:best=(key,beta.copy(),m.copy(),orig.copy(),np.stack([v[1] for v in extra_w]))
    end=best[1];signed_end=best[2];oldmarks=best[3];weights=best[4];offset=np.outer(tc,end)
    # Each knot has its own translation; the terminal reference and both
    # signed witnesses are retained exactly under the interior search.
    def extrema(offset):
        vals=np.stack([sample(a,g+z) for a,z in zip(A,offset)])
        return vals[:,:,0],vals[:,:,1]
    history=[]
    for radius in (.08,.037,.019,.009):
        for i in range(1,len(tc)-1):
            low,high=extrema(offset);l=np.min(np.delete(low,i,axis=0),axis=0);r=np.max(np.delete(high,i,axis=0),axis=0)
            choices=offset[i]+radius*(np.indices((3,3)).reshape(2,-1).T-1)
            best=min(((span(np.minimum(l,v[:,0]),np.maximum(r,v[:,1])),j) for j,z in enumerate(choices)
                      for v in [sample(A[i],g+z)]),key=lambda z:z[0])
            offset[i]=choices[best[1]]
        low,high=extrema(offset);history.append(span(low.min(0),high.max(0)))
    low,high=extrema(offset);mid=.5*(low.min(axis=0)+high.max(axis=0))
    if min(mid)<=0:raise ArithmeticError('target not positive')
    cf=coefficient(np.log(mid.reshape(*shape,1)));sf=patches(cf)/14400
    def price(t,points):
        c=mix(t,tc,C);beta=mix(t,tc,offset);X,G,j=whole(w,t,points+beta,c,parameter(t),scale(t))
        f=np.exp(spline(points,sf,False)[:,0])
        all_e=np.linalg.eigvalsh(vh@G@vh)/f[:,None]
        return [t,all_e.min(),all_e.max(),j,float(np.mean(np.sqrt(np.linalg.det(G)))),float(f.mean())]
    held=(grid((43,51))+[.331/43,.217/51])%1
    rows=np.array([price(t,held) for t in np.unique(np.r_[np.linspace(0,1,17),(np.arange(24)+.417)/24])])
    np.savez_compressed(out/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz',integer_periodic_quintic_controls=ca,control_denominator=2**32,exact_determinant_certificate=certificate,times=tc,
        translations=offset,target_log_control=cf,base_tensor=target,checks=check,signed_endpoint=signed_end,unchanged_17_signed=oldmarks,extra_material_coordinates=codes,extra_weights=weights,anchors=marks,
        held=rows,screen=pool)
    ans=dict(physical_input=label,diameter_budget=cap,certified_atlas=certificate,exactly_verified_inverse_orientation=True,target_type='exp(periodic quintic field) times initial determinant-one flat tensor',harmonic_complement=float(np.max(np.array(check)[:,1])),working_lift_minimum_determinant=float(np.min(np.array(check)[:,2])),
        original_unchanged_witness=oldmarks.tolist(),working_jet_discretization=float(np.max(np.array(check)[:,3])),workspace_shape=shape,signed_endpoint=signed_end.tolist(),final_shift=end.tolist(),
        terminal_registered_feasible_count=int(np.sum(pool[:,1:3].min(axis=1)>=.3)),search_peak_history=history,held_sites=len(held),held_times=len(rows),
        true_spectrum=[float(rows[:,1].min()),float(rows[:,2].max())],held_minimum_jacobian=float(rows[:,3].min()),physical_area_range=[float(rows[:,4].min()),float(rows[:,4].max())])
    report(out,'independent-whole-period-corrected-torus-harmonic-registration-and-marked-spectrum.json',ans)
    print('whole returned harmonic physical torus',ans,flush=True)
if __name__=='__main__':main()
