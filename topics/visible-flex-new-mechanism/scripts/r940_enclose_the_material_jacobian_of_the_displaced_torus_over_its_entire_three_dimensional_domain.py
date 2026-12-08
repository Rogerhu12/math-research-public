"""Directed full domain checks for the actual five-term temporal material map,
the Gaussian ambient map, and a two-point reach lower bound after composition."""
import json,math,pathlib
import numpy as np
from flint import arb
import r940_enclose_the_actual_endpoint_bishop_frames_and_both_macroscopic_displacements_of_the_new_displaced_torus as mark
A=arb;Q=100000;prev=mark.prev;mov=mark.mov;pa=mov.pa

def polynomial(model,v,x):
    block=model.block;row=[]
    phi=4*x*(1-x);y=2*x-1
    a=3*block;extra={int(k):i for i,k in enumerate(model.extra_cols)}
    for i in range(block):
        val=mark.r(v[i])+x*mark.r(v[block+i])+phi*mark.r(v[2*block+i])
        if i in extra:
            j=extra[i];val+=phi*y*mark.r(v[a+j])+phi*(7*y**2-1)/3*mark.r(v[a+len(extra)+j])
        row.append(val*mark.r(model.sc[i]))
    return row

def magnitudes(vals):return sum(q**2 for q in vals).sqrt()
def det3(x):
    return x[0][0]*(x[1][1]*x[2][2]-x[1][2]*x[2][1])-x[0][1]*(x[1][0]*x[2][2]-x[1][2]*x[2][0])+x[0][2]*(x[1][0]*x[2][1]-x[1][1]*x[2][0])
def positive(x):
    return x[0][0]>0 and x[0][0]*x[1][1]-x[0][1]**2>0 and det3(x)>0
def singular(m):
    p=[[sum(m[k][i]*m[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    def safe(q,upper):
        b=[[p[i][j]-A(int(i==j))*q**2 for j in range(3)] for i in range(3)]
        return positive([[-t for t in row] for row in b]) if upper else positive(b)
    lo=0;hi=2*Q
    while hi-lo>1:
        mid=(hi+lo)//2
        if safe(A(mid)/Q,False):lo=mid
        else:hi=mid
    lower=lo;lo=0;hi=3*Q
    if not safe(A(hi)/Q,True):raise ArithmeticError('unbounded maximum singular value')
    while hi-lo>1:
        mid=(hi+lo)//2
        if safe(A(mid)/Q,True):hi=mid
        else:lo=mid
    return A(lower)/Q,A(hi)/Q
def ambient(aa):
    m=[[A(int(i==j))+aa[3*j+i]/4 for j in range(3)] for i in range(3)]
    l,u=singular(m);k=sum(magnitudes(aa[3*j:3*j+3]) for j in range(3,13))
    sigma=A(21)/10;dv=k*(-A(1)/2).exp()/sigma;H=k/sigma**2
    low=l-dv;up=u+dv
    reach=low**2/(up/(A(19)/20)+H) if low>0 else A(0)
    return [mark.show(z) for z in (low,up,H,reach)]

def angle_bounds(cells,nx,ny):
    out=[]
    for i,j in cells:
        x=mark.bx(i,i+1,nx);y=mark.bx(j,j+1,ny)
        rr=[]
        for m,n,phase in prev.MODES:
            theta=2*mark.pi*(m*x+n*y)
            der=theta.cos() if phase else -theta.sin()
            rr.append(mark.proof.endpoints(der,Q))
        out.append(rr)
    return np.asarray(out,dtype=np.int64)
def coeff_bounds(aa,L):
    nm=len(prev.MODES);result=[]
    for i,(m,n,_) in enumerate(prev.MODES):
        a=aa[39+i];b=aa[39+nm+i]
        fs=2*mark.pi*m/L
        result.append([mark.proof.endpoints(q,Q) for q in (a*fs,a*n,b*fs,b*n)])
    return np.array(result,dtype=np.int64)
def check(c,angular):
    # Integer enclosing dot products with midpoint-radius propagation.
    sl,su=angular[:,:,0],angular[:,:,1];cl,cu=c[:,:,0],c[:,:,1]
    x,r=sl+su,su-sl;y,e=cl+cu,cu-cl
    # Max active degrees are 12,2; field coefficients are checked before int64 arithmetic.
    Amax=int(np.abs(x).max()+np.abs(r).max());Bmax=int(np.abs(y).max()+np.abs(e).max())
    assert 4*len(c)*Amax*Bmax<2**62
    mean=x@y;err=np.abs(x)@e+r@(np.abs(y)+e)
    l=(mean-err)//(4*Q);u=-(-(mean+err)//(4*Q))
    l[:,[0,3]]+=Q;u[:,[0,3]]+=Q
    def products(i,j):
        return np.vstack((l[:,i]*l[:,j],u[:,i]*l[:,j],l[:,i]*u[:,j],u[:,i]*u[:,j]))
    assert max(int(np.abs(l).max()),int(np.abs(u).max()))<2**30
    return products(0,3).min(0)-products(1,2).max(0)
def main():
    src=np.load(next(pathlib.Path('.').rglob('actual-torus-after-interior-time-and-normal-contact-exchange.npz')))
    P=pa.bsh.prep(384,12288);o=pa.RegularOracle(P,0.,0.,6);model=mov.PeriodicMovie([o],24,12,P[3]);v=src['final']
    ar=mark.proof.initial(4096)[1].sum(axis=0);L=mark.bx(*ar,mark.proof.DX)*8
    balls=[]
    for j in range(128):
        row=polynomial(model,v,mark.bx(j,j+1,128))
        balls.append(ambient(row))
    ng=8;nx=36;ny=12
    remaining={j:np.indices((nx,ny)).reshape(2,-1).T for j in range(ng)}
    records=[];leaves=[];proven=0.
    for layer in range(5):
        pool=np.unique(np.concatenate(list(remaining.values())),axis=0)
        aa=angle_bounds(pool,nx,ny);pc={tuple(v):k for k,v in enumerate(pool)};new={};passed=[]
        for j,sites in remaining.items():
            c=coeff_bounds(polynomial(model,v,mark.bx(j,j+1,ng)),L)
            rows=aa[[pc[tuple(q)] for q in sites]];D=check(c,rows)
            keep=D>0
            if keep.any():
                lower=int(D[keep].min());passed.append(lower);proven+=float(keep.sum())/(ng*nx*ny)
                leaves.append([ng,nx,ny,int(j),int(keep.sum()),lower])
            bad=sites[~keep]
            if len(bad):
                kids=np.concatenate([2*bad+[i,k] for i in (0,1) for k in (0,1)])
                new[2*j]=kids;new[2*j+1]=kids
        records.append([ng,nx,ny,sum(map(len,remaining.values())),sum(map(len,new.values()))//8,min(passed,default=None)])
        print('LAYOUT',records[-1],flush=True)
        remaining=new
        if not new:break
        ng*=2;nx*=2;ny*=2
    res=dict(determinant_scale=Q**2,scale_ambient=mark.Q,layouts=records,all_material=not bool(remaining),
             determinant_positive_lower=min((k[-1] for k in leaves),default=0),closed_leaves=leaves,
             first_remaining=[[int(j),p[:4].tolist()] for j,p in list(remaining.items())[:5]],proven_fraction=proven,
             ambient_lower=min(k[0][0] for k in balls),ambient_lip_upper=max(k[1][1] for k in balls),
             ambient_hessian_upper=max(k[2][1] for k in balls),reach_lower=min(k[3][0] for k in balls),intervals=balls)
    with open('directed-global-material-orientation-and-ambient-embedding-of-the-displaced-torus.json','w') as f:json.dump(res,f)
    print('RESULT '+json.dumps({k:a for k,a in res.items() if k not in ('closed_leaves','intervals')},separators=(',',':')))
if __name__=='__main__':main()
