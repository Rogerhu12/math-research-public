"""Audit the selected C4 true quintic coefficient movie at moving material feet and on entire time slabs."""
import ast
import json
import math
import os
import subprocess
import time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree

SHAPE=(97,101)
DEN=2**32
JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
SOURCE=48911034280
ZIP='ff7ccf9f9c5cfda6904c601168f22bb888e651fbc6329c026ac55ba90441f5bd'
INPUT='attained_exact_dyadic_world_coefficients_after_coupled_contact_projection.npz'
REPORT='corrected_dyadic_worlds_from_the_true_focal_and_metric_rows_of_the_second_torus.json'
OUT=Path('world')
RESULT='continuous_focal_and_double_normal_audit_of_the_attained_second_torus.json'


def coefficients(degree,index):
    # Taylor coefficients of the cardinal basis on a single unit cell, evaluated exactly here.
    return [Fraction(math.comb(degree,i)*sum((-1)**k*math.comb(6,k)*(5-index-k)**(degree-i)
                    for k in range(6-index)), math.factorial(degree)) for i in range(degree+1)]


POLY={(der,j):coefficients(5-der,j) for der in range(3) for j in range(6)}
FLOAT={k:np.array(v,dtype=float) for k,v in POLY.items()}


def axis(points,n,der,exact=False):
    x=points*n
    if exact:
        loc=math.floor(x);u=x-loc
        weights=[sum(c*u**i for i,c in enumerate(POLY[der,j]))*n**der for j in range(6)]
        return [(loc+j-2)%n for j in range(6)],weights
    loc=np.floor(x).astype(int);u=x-loc
    return (loc[...,None]+np.arange(-2,4))%n,np.stack(
        [np.polynomial.polynomial.polyval(u,FLOAT[der,j])*n**der for j in range(6)],axis=-1)


class Grid:
    def __init__(self,n,m,shift):
        q0=(np.arange(n)+shift[0])/n;q1=(np.arange(m)+shift[1])/m
        self.q=np.stack(np.meshgrid(q0,q1,indexing='ij'),axis=-1).reshape(-1,2)
        self.ops=[]
        for x,s in zip((q0,q1),SHAPE):
            ops=[]
            for d in range(3):
                ind,w=axis(x,s,d)
                ops.append(csr_matrix((w.ravel(),ind.ravel(),np.arange(len(x)+1)*6),shape=(len(x),s)))
            self.ops.append(ops)
        self.dims=n,m

    def jets(self,K):
        n,m=self.dims;a,b=self.ops
        first=[(u@K.reshape(SHAPE[0],-1)).reshape(n,SHAPE[1],3) for u in a]
        return np.stack([(b[j]@first[i].transpose(1,0,2).reshape(SHAPE[1],-1)).reshape(m,n,3).transpose(1,0,2).reshape(-1,3)
                         for i,j in JETS],axis=1)


def sites(K,q):
    q=np.asarray(q,dtype=float).reshape(-1,2)
    ix,wx=zip(*(axis(q[:,0],SHAPE[0],d) for d in range(3)))
    iy,wy=zip(*(axis(q[:,1],SHAPE[1],d) for d in range(3)))
    patch=K[ix[0][:,:,None],iy[0][:,None,:]]
    return np.stack([np.einsum('ni,nj,nijc->nc',wx[i],wy[j],patch) for i,j in JETS],axis=1)


def exact_jet(K,q,i,j):
    pairs=[axis(Fraction(float(v)),n,d,True) for v,n,d in zip(q,SHAPE,(i,j))]
    (ix,wx),(iy,wy)=pairs
    return [sum(wx[a]*wy[b]*int(K[x,y,c]) for a,x in enumerate(ix) for b,y in enumerate(iy))/DEN for c in range(3)]


def shape(F):
    T=F[:,1:3];a,c=T[:,0],T[:,1]
    N=np.cross(a,c);N/=np.linalg.norm(N,axis=1)[:,None]
    # Whiten in closed triangular form once for every actual ray.
    Q=np.linalg.inv(np.linalg.cholesky(T@T.transpose(0,2,1)))
    b=np.einsum('nic,nc->ni',F[:,[3,4,4,5]],N).reshape(-1,2,2)
    e,U=np.linalg.eigh(Q@b@Q.transpose(0,2,1))
    return N,e,U.transpose(0,2,1)@Q


def sample(ray,F,r):
    X=F[:,0];N,E,V=shape(F);tree=cKDTree(X);index=np.arange(len(X))
    j=np.abs(E).argmax(1);v=r*abs(E[index,j]);i=int(v.argmax())
    records=[dict(kind='focal',price=float(v[i]),q=ray.q[i].tolist(),direction=V[i,j[i]].tolist())]
    for sign in (-1,1):
        near=tree.query(X+sign*r*N,k=3)[1]
        # Inspect the two best alternatives even when the owner's site appears among the first three.
        val=np.full(len(X),-np.inf);pair=np.full(len(X),-1)
        for y in near.T:
            D=X[y]-X;D2=np.einsum('ni,ni->n',D,D)
            v=np.divide(2*r*sign*np.einsum('ni,ni->n',N,D),D2,out=np.full(len(X),-np.inf),where=D2>1e-11)
            better=v>val;pair[better]=y[better];val[better]=v[better]
        i=int(val.argmax())
        records.append(dict(kind='chord',price=float(val[i]),sign=sign,q=ray.q[i].tolist(),other=ray.q[pair[i]].tolist()))
    return records


def refine(K,j,record,r):
    data=np.array(K[j:j+2],dtype=float)/DEN
    q=np.array(record['q']);chord=record['kind']=='chord';sign=record.get('sign',1)
    pts=np.vstack([q,np.array(record['other'])]) if chord else q.reshape(1,2)
    bounds=[(0.,1.)]+[(-2.7,2.7)]*pts.size
    def actual(z,details=False):
        xx=(pts+np.array(z[1:]).reshape(-1,2)/np.array(SHAPE))%1.
        U=(1-z[0])*sites(data[0],xx)+z[0]*sites(data[1],xx)
        N,e,v=shape(U[:1])
        if chord:
            d=U[1,0]-U[0,0];d2=d@d
            score=2*r*sign*(N[0]@d)/d2 if d2>1e-11 else -1.
            extra={'other':xx[1].tolist(),'sign':sign}
        else:
            i=int(np.abs(e[0]).argmax());score=r*abs(e[0,i]);v0=v[0,i]
            extra={'direction':np.rint(v0*(2**26/np.linalg.norm(v0))).astype(int).tolist()}
        return dict(knot=j,frac=float(z[0]),q=xx[0].tolist(),price=float(score),kind=record['kind'],**extra) if details else -score
    start=np.r_[record['frac'],np.zeros(pts.size)]
    opt=minimize(actual,start,method='L-BFGS-B',bounds=bounds,options=dict(maxiter=53,ftol=4e-14,gtol=1e-7,eps=1.7e-6))
    return actual(opt.x if opt.fun<=actual(start) else start,True)


def confirm(K,rec,cap,lower):
    # The actual affine time of this witness is a rational local coordinate, independent of a printed decimal global time.
    j=rec['knot'];w=Fraction(rec['frac']);q=rec['q']
    def jet(p,i=0,k=0):
        x=exact_jet(K[j],p,i,k);y=exact_jet(K[j+1],p,i,k)
        return [(1-w)*a+w*b for a,b in zip(x,y)]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    U,V=jet(q,1,0),jet(q,0,1)
    n=[U[(a+1)%3]*V[(a+2)%3]-U[(a+2)%3]*V[(a+1)%3] for a in range(3)]
    if rec['kind']=='focal':
        a,b=rec['direction'];t=[a*x+b*y for x,y in zip(U,V)]
        e=[a*a*x+2*a*b*y+b*b*z for x,y,z in zip(jet(q,2,0),jet(q,1,1),jet(q,0,2))]
        numerator=abs(dot(n,e));den=dot(n,n)*dot(t,t)**2
    else:
        d=[b-a for a,b in zip(jet(q),jet(rec['other']))]
        numerator=2*rec['sign']*dot(n,d);den=dot(n,n)*dot(d,d)**2
    if den<=0 or numerator<=0:return
    counts=[]
    for R in (cap,lower):
        z=numerator**2*R**2/den;counts.append(math.isqrt(z.numerator*10**20//z.denominator))
    rec.update(working_lower=counts[0],necessary_lower=counts[1],unit=10**10,cap_failure=numerator**2*cap**2>den,
               true_failure=numerator**2*lower**2>den)


def read_string(name,key):
    for node in ast.parse(Path(name+'.py').read_text()).body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id==key for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError((name,key))


def prove(K,endpoint,ordering,deadline,report,save):
    base=read_string('spline','CPP').replace('constexpr int n=81,m=73;','constexpr int n=97,m=101;')
    base=base.replace('int main(int argc,char**argv){','int old_spline_main(int argc,char**argv){')
    paths=read_string('intrinsic_path_rectangles','SOURCE').split('void halve(')[0]+'\n}\n'
    pairs=read_string('spatial_double_pairs','EXTRA').split('int main(){')[0]
    pairs=pairs.replace('void search_pair(int a,int b,int t){',read_string('complete_static_harmonic_torus_reach','SHORT')+'\nvoid search_pair(int a,int b,int t){')
    pairs=pairs.replace('if(near_pair(A,B)){near++;return;}','if(near_pair(A,B)){near++;return;} if(close_path(A,B)){bypath++;return;}')
    main=read_string('certify_dynamic_full_step','MAIN')
    main=main.replace('auto q=net(early[i],late[i]);', '''auto a=jets(early[i]),b=jets(late[i]);
            for(int k=0;k<5;k++)cover(a[k],b[k]);
            if(positive(a)){fvisit++;fastpass++;continue;}
            auto q=net(early[i],late[i]);''')
    main=main.replace('ofstream stat("world/continuous-new-full-step-slab-counts.txt")','ofstream stat("world/continuous-new-full-step-slab-counts.txt",ios::app)')
    main=main.replace('frem.open("world/remaining-full-step-focal.txt")','frem.open("world/remaining-full-step-focal.txt",ios::app)')
    main=main.replace('unresolved.open("world/remaining-full-step-doubly-normal.txt")','unresolved.open("world/remaining-full-step-doubly-normal.txt",ios::app)')
    Path('c4reach.cpp').write_text(base+paths+pairs+read_string('certify_dynamic_full_step','NET')+main)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','c4reach.cpp','-o','c4reach'],check=True)
    stat=OUT/'continuous-new-full-step-slab-counts.txt'
    controls=OUT/'world-time-spline-sites.bin'
    cap=endpoint['D_rational']
    try:
        with controls.open('wb') as output:
            for knot in K:(knot.astype('<f8')/DEN).tofile(output)
        def existing():
            return [list(map(int,line.split())) for line in stat.read_text().splitlines()] if stat.exists() else []
        done={row[0] for row in existing()}
        for j in ordering:
            if j in done:continue
            remaining=deadline-time.time()
            if remaining<100:break
            Path('chosen-full-step-slabs.txt').write_text(str(j)+' '+str(2**32)+'\n')
            try:subprocess.run(['./c4reach',*map(str,cap)],check=True,timeout=remaining-30)
            except subprocess.TimeoutExpired:break
            rows=existing();report['completed_slabs']=[v[0] for v in rows]
            report['certified_slabs']=[v[0] for v in rows if v[5]==v[-1]==0]
            report['remaining_box_counts']=[sum(v[5] for v in rows),sum(v[-1] for v in rows)]
            save()
    finally:controls.unlink(missing_ok=True)


def main():
    p=Path('previous');OUT.mkdir(exist_ok=True)
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    prior=json.loads((p/REPORT).read_text())
    if (bound['run'],bound['sha256'])!=(SOURCE,ZIP) or prior['selected']!=[0,0,4] or not prior['finished']:
        raise ValueError('wrong physical parent')
    with np.load(p/INPUT,allow_pickle=False) as z:
        K=z['controls'];tk=z['times'];sel=z['choice'].tolist()
        if int(z['source'])!=48905054328 or int(z['denominator'])!=DEN or sel!=prior['selected'] or str(z['ref'])!=prior['reference']:
            raise ValueError('wrong actual coefficient definition')
    verify(K,tk,prior['branches']['0']['endpoint'],SOURCE,ZIP,sel)


def verify(K,tk,endpoint,identifier,zip_hash,selection):
    if K.shape!=(len(tk),*SHAPE,3) or len(tk)!=382 or tk[0]!=0 or tk[-1]!=1 or not np.all(np.diff(tk)>0) or np.abs(K.astype(np.int64)).max()>=2**53:
        raise ValueError('unsupported actual time or space controls')
    cap=Fraction(*endpoint['D_rational'])/10;lower=Fraction(*endpoint['D_lower_rational'])/10
    # Verify that the exact rational lower diameter witness is attained by this same initial control array.
    a,b=[exact_jet(K[0],q,0,0) for q in endpoint['D_lower_witness']]
    if sum((x-y)**2 for x,y in zip(a,b))<(10*lower)**2:raise ArithmeticError('initial diameter witness disagrees')
    report=dict(source=identifier,zip=zip_hash,selected=selection,denominator=DEN,knots=len(tk),radius_upper=[cap.numerator,cap.denominator],
                radius_necessary=[lower.numerator,lower.denominator],completed_slabs=[],certified_slabs=[],witnesses=[])
    save=lambda:(OUT/RESULT).write_text(json.dumps(report))
    save();deadline=int(os.environ['BOUR_SCIENCE_START'])+321*60
    grid=Grid(121,127,(.279,.617))
    look=grid.jets(K[0].astype(float)/DEN);special=grid.q[[0,758,3001,-3]]
    want=sites(K[0].astype(float)/DEN,special)
    if np.max(abs(look[[0,758,3001,-3]]-want))>2e-8:raise ArithmeticError('inconsistent local and tensor basis')
    exact=np.array([[list(map(float,exact_jet(K[0],q,i,j))) for i,j in JETS] for q in special])
    if np.max(abs(exact-want))>2e-8:raise ArithmeticError('exact basis and floating point preselector disagree')
    seeds=[];r=float(cap)
    for j in range(len(K)-1):
        right=grid.jets(K[j+1].astype(float)/DEN)
        choices=[dict(v,knot=j,frac=w) for w in (0.,.5,1.) for v in sample(grid,(1-w)*look+w*right,r)]
        seeds.extend(choices);look=right
        if j%60==0:print('new moving focal and ordered chord starts',j,max(z['price'] for z in choices),flush=True)
    # Independent time regions prevent duplicated nearly stationary feet from consuming the search budget.
    for group in np.array_split(np.arange(len(K)-1),48):
        for kind,sg in (('focal',0),('chord',-1),('chord',1)):
            cand=[z for z in seeds if z['kind']==kind and z.get('sign',0)==sg and group[0]<=z['knot']<=group[-1]]
            for seed in sorted(cand,key=lambda z:-z['price'])[:2]:
                hit=refine(K,seed['knot'],seed,r)
                if hit['price']>.997:confirm(K,hit,cap,lower)
                report['witnesses'].append(hit)
        save()
    strict=[z for z in report['witnesses'] if z.get('true_failure')]
    rows=sorted(report['witnesses'],key=lambda z:-z['price'])
    report.update(strict_failures=len(strict),largest_prices=[max(z['price'] for z in rows if z['kind']==a and z.get('sign',0)==b) for a,b in (('focal',0),('chord',-1),('chord',1))])
    print('moving feet and true diameter rational comparison',report['largest_prices'],len(strict),max((z.get('necessary_lower',0) for z in strict),default=0),flush=True);save()
    if not strict:
        order=list(dict.fromkeys([z['knot'] for z in rows]+list(range(len(K)-1))))
        prove(K,endpoint,order,deadline,report,save)
    report['all_continuous']=len(report['certified_slabs'])==len(K)-1
    report['finished']=bool(strict or report['all_continuous'] or len(report['completed_slabs'])==len(K)-1);save()
    print('actual attained quintic tube verdict',report['strict_failures'],len(report['certified_slabs']),
          len(report['completed_slabs']),report.get('remaining_box_counts'),flush=True)



if __name__=='__main__':main()
