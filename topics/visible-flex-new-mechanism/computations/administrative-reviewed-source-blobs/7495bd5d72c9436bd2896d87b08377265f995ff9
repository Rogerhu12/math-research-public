"""Use two independent true spatial differences to initialize two integrable material weight functions."""
import numpy as np


def value_near(a,H,p):
    # Find the nearest weight to p in the (possibly unbounded) ellipse |a+Hw|<=1.
    # Singular directions are left at their input values. A relaxed finite witness is
    # returned when the ellipse is empty or would require the unbounded end of the chart.
    raw=a+H@p
    if np.linalg.norm(raw)<=1.:return p.copy()
    U,S,Vh=np.linalg.svd(H,full_matrices=False);r=U.T@raw;s2=S*S
    def candidate(lam):
        return p-Vh.T@(lam*S*r/(1.+lam*s2))
    lo,hi=0.,1.
    while np.linalg.norm(r/(1.+hi*s2))>1. and hi<1.e11:hi*=4.
    for _ in range(32):
        mid=(lo+hi)/2.
        if np.linalg.norm(r/(1.+mid*s2))<=1.:hi=mid
        else:lo=mid
    out=candidate(hi)
    return p+(out-p)/max(1.,np.linalg.norm(out-p)/2.)


def local(y,d1,d2,columns,L,p,orientation):
    V=np.column_stack((d1[0],d2[0]))
    s=np.linalg.svd(V,compute_uv=False)
    if s[1]<max(.00003,.0005*s[0]):return None
    # Choose a material-order frame. Its orientation divided by a coordinate
    # reversal is not used as a global promise on the whole physical sphere.
    u=V[:,0]/np.linalg.norm(V[:,0]);n=np.cross(V[:,0],V[:,1]);n/=np.linalg.norm(n)
    P=np.column_stack((u,np.cross(n,u)));K=P.T@V
    a=L@y[1:3]@n;H=L@np.column_stack((d1[1:3]@n,d2[1:3]@n))
    value=value_near(a,H,p)
    B=L@(y[1:3]+value[0]*d1[1:3]+value[1]*d2[1:3])
    nrow=B@n;R=np.eye(2)-np.outer(nrow,nrow)
    lam,axes=np.linalg.eigh(R);root=(axes*np.sqrt(np.maximum(0.,lam)))@axes.T
    before=B@P
    l,_,v=np.linalg.svd(root@before,full_matrices=False)
    O=l@v
    if orientation is not None and np.linalg.det(O)*orientation<0:
        l[:,-1]*=-1;O=l@v
    # Normalized slopes obey (L Dw) K^T = sqrt(R) O - B U.
    slope=np.linalg.solve(K,(root@O-before).T).T
    length=np.linalg.norm(d1[0]);phi=u@columns[0]/length
    grad=(np.einsum('c,ick->ik',u,columns[1:3])-(d1[1:3]@u)[:,None]*phi)/length
    return np.vstack((phi,L@grad)),np.vstack((value,slope)),float(max(0.,-lam[0]))


def two_direction_seeds(family,c,records):
    first=next((i for i in range(len(family.sources)) if np.array_equal(c,family.inherited(i))),None)
    if first is None or len(family.sources)!=2 or not family.variants:return [],[]
    other=1-first;d1=family.inherited(other)-c
    variants=[j for j,(i,_) in enumerate(family.variants) if i==first] or list(range(len(family.variants)))
    offers=[];reports=[]
    cases=[(j,p,sign) for j,p in ((variants[0],(.25,.5)),(variants[-1],(.55,.32))) for sign in (1.,-1.)]
    for j,priority,sign in cases:
        col=len(family.sources)+j
        d2=np.zeros(family.size);d2[:family.cut].reshape(family.count,30)[col,:10]=1.
        M=.00015*np.eye(30);rhs=np.zeros((30,2));res=[]
        for y,J,ref,g,pairs in records:
            v=J@d1;w=J@d2
            B=J[:,:,:,other*30:(other+1)*30]-J[:,:,:,first*30:(first+1)*30]
            choose=np.unique(np.r_[np.linspace(0,len(y)-1,min(25,len(y)),dtype=int),pairs.ravel()[:19]])
            for k in choose:
                L=np.linalg.inv(np.linalg.cholesky(g[k]))
                info=local(y[k],v[k],w[k],B[k],L,np.asarray(priority),sign)
                if info is None:continue
                A,b,defect=info
                weights=np.array([1.,.13,.13])/np.sqrt(len(choose)*(1.+defect))
                weights[1:]/=max(1.,np.linalg.norm(b[1:])/9.)
                estimate=weights[:,None]*A
                M+=estimate.T@estimate;rhs+=estimate.T@(weights[:,None]*b);res.append(defect)
        if not res:continue
        x=np.linalg.solve(M,rhs)
        x/=max(1.,np.max(abs(x))/2.)
        dx=np.zeros_like(c);co=dx[:family.cut].reshape(family.count,30)
        co[other]+=x[:,0];co[first]-=x[:,0];co[col]+=x[:,1]
        offers.append(('two_true_macro_differences_'+str(j)+'_'+str(sign),dx))
        reports.append(dict(source_variant=j,desired_orientation=sign,points=len(res),
            physical_normal_overflow=np.quantile(res,[0.,.5,1.]),coefficients=x,full_material_bound=False))
    return offers,reports
