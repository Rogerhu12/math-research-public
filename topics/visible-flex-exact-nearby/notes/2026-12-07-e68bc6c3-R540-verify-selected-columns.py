"""A posteriori weak cost of the particular Newton field, with true signed directions."""
import importlib.util
import json
import math
import sys
from pathlib import Path
import numpy as np

here=Path(__file__).parent
def module(suffix,name):
    f=here/("2026-12-06-e68bc6c3-R487-low-schur-"+suffix+".py")
    s=importlib.util.spec_from_file_location(name,f);v=importlib.util.module_from_spec(s);s.loader.exec_module(v);return v
core=module("ritz-residuals","specific_ritz")
b=core.b
FEE=8e-13
TINY=1e-250
def bounds_record(q):
    lo,hi=(int(q[s])/2**128 for s in ['loQ128','hiQ128'])
    c=(lo+hi)/2
    return c,np.nextafter(max(c-lo,hi-c)+FEE*(abs(lo)+abs(hi))+TINY,np.inf)
def norms(a,axis=None):return np.sqrt(np.sum(a*a,axis=axis))*(1+FEE)+TINY
from scipy.sparse.linalg import splu
from hashlib import sha256
def load_module(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    impl=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(impl)
    return impl

def select(path):
    here=Path(__file__).parent
    system=load_module(here/'2026-12-06-e68bc6c3-R487-low-schur-select-directions.py').system
    profiles=load_module(here/'r508_physical_material_integral'/'moderate_profiles.py').profiles
    header=json.loads((path/'directional-head.json').read_text())
    grid=np.array(header['grid'])
    raw=np.memmap(path/'directional-head.bin',dtype='<f8',mode='r',shape=(len(grid)-1,3,9,15))
    samples=np.fromfile(path/'moderate-samples.bin',dtype='<f8').reshape(-1,40)
    times=samples[:,0]
    jets=np.array([profiles(t,6.230920331077978,2) for t in times])
    cell=samples[:,1].astype(int)
    xi=samples[:,2]
    weight=samples[:,3]
    for m in [3,7]:
        jac,riesz,gauges,cols,sources,_=system(header,raw,m)
        lu=splu(jac,permc_spec='COLAMD')
        moments=samples[:,4:16] if m==3 else samples[:,16:40]
        moments=moments.reshape(-1,3,m+1)
        for control in (0,1):
            f=np.einsum('ab,abc->ac',jets[:,control,::-1],moments)
            b=np.zeros((len(grid),m+1))
            np.add.at(b,cell,(weight*(1-xi))[:,None]*f)
            np.add.at(b,cell+1,(weight*xi)[:,None]*f)
            rhs=np.r_[b.ravel(),0.,0.]
            x=lu.solve(-rhs)
            yield m,control,x

def check(path,head,clock,coeff,src,geom,m,col,raw):
    grid=np.array(head['grid']);anchor=head['anchor'];e=m+1;j=np.arange(e)
    weights=np.where(j,.5,1.);omega2=1+9*j*j;T=grid[-1]
    y=raw[:-2].reshape(len(grid),e,1);eta,kappa=raw[-2]/16,raw[-1]
    sl,ss=b.slopes(y,grid,anchor)
    for v in [sl,ss]:
        c=(v[anchor-1,1]+v[anchor,0])/2;v[anchor-1,1]=c;v[anchor,0]=c
    se=src['edges']
    edges=np.unique(np.concatenate([grid,clock[:,0],clock[:,1],se,geom[:,0],geom[:,1]]))
    L,R=edges[:-1],edges[1:];N=len(L)
    ie=np.searchsorted(grid,L,side='right')-1;ic=np.searchsorted(clock[:,0],L,side='right')-1
    ig=np.searchsorted(geom[:,0],L,side='right')-1
    if np.any(R>grid[ie+1]) or np.any(R>clock[ic,1]) or np.any(R>geom[ig,1]) or min(ic)<0:raise ValueError('partition crossing')
    srcarray=src['m%d'%m]
    source=np.zeros((len(se)+1,2,e,3))
    source[1:-1]=srcarray[:,col,:,:,:]
    srcEd=np.r_[0.,se,T]
    iss=np.searchsorted(srcEd,L,side='right')-1
    if np.any(R>srcEd[iss+1]):raise ValueError('source crossing')
    constant=np.zeros((N,e));variation=np.zeros_like(constant);value_err=np.zeros_like(constant)
    curr=np.zeros(e);ce=np.zeros(e);jets=np.zeros((3,6));field_energy=[]
    for st in range(0,N,128):
        ix=slice(st,min(st+128,N));g=ic[ix];i=ie[ix];cl=clock[g];inside=cl[:,2].astype(int);h=R[ix]-L[ix]
        H=b.box(np.nextafter(h,-np.inf),np.nextafter(h,np.inf));tm=b.coordinates(L[ix],R[ix],cl[:,0],cl[:,1],False)
        tx=b.coordinates(L[ix],R[ix],grid[i],grid[i+1],True)
        yy,yp,ypp=b.hfield(y,sl,ss,grid,i,tx,second=True)
        whole=coeff[inside];v=b.compose([b.plain(whole[:,:,:,k]) for k in range(3)],b.extend(tm),whole[:,:,:,3])
        c1=b.compose([b.plain(cl[:,3+k,None,None]) for k in range(3)],b.extend(tm),cl[:,6,None,None])
        gain=b.compose([b.plain(cl[:,7+k,None,None]) for k in range(3)],b.extend(tm),cl[:,10,None,None])
        D,S,G,V=[core.moment_matrix(core.cball(v,k),m,k) for k in range(4)]
        p=b.scale(b.plus(b.mm(D,yp),b.mm(S,yy)),-1);q=b.scale(b.plus(b.mm(b.transpose(S),yp),b.mm(b.plus(G,V),yy)),-1)
        rows=[core.nested(core.cball(v,k).pick((slice(None),slice(0,e)))) for k in range(4,8)]
        p=b.plus(p,b.scale(b.times(c1,rows[0]),eta))
        q=b.plus(q,b.plus(b.scale(b.plus(b.times(gain,rows[1]),b.times(c1,rows[2])),eta),b.scale(rows[3],kappa)))
        si=iss[ix];ts=b.extend(b.coordinates(L[ix],R[ix],srcEd[si],srcEd[si+1],False))
        v=source[si]
        def load(row):
            d=v[:,row,:,:]
            return b.compose([b.plain(d[:,:,k,None]) for k in range(2)],ts,d[:,:,2,None])
        p=b.plus(p,load(0));q=b.plus(q,load(1))
        value_err[ix]=q.e[:,:,0]
        # Only the chosen polynomial centers are integrated cumulatively.
        # All uncoupled value errors are paid locally in the H1 value norm.
        qc=b.Ball(q.c);prim=b.primitive_from_left(qc,b.extend(b.scale(H,.5)))
        pp=b.plus(p,prim,-1);av,aver=b.average(qc);av=av[:,:,0];aver=aver[:,:,0]
        inc=av*h[:,None]
        err=H.e[:,None]*abs(av)+aver*(abs(h[:,None])+H.e[:,None])+FEE*abs(inc)+TINY
        var=np.sum([abs(x[:,:,0]) for x in pp.c[1:]],axis=0)
        for a in range(len(h)):
            constant[st+a]=pp.c[0][a,:,0]-curr
            variation[st+a]=var[a]+pp.e[a,:,0]+ce+FEE*(abs(curr)+abs(pp.c[0][a,:,0])+var[a])+TINY
            ce=b.upper(ce+err[a]+FEE*(abs(curr)+abs(inc[a]))+TINY);curr+=inc[a]
        ya=yy.norm()[:,:,0];pa=yp.norm()[:,:,0];qa=ypp.norm()[:,:,0]
        field_energy.extend((h*(pa**2*weights+ya**2*(weights*omega2)).sum(axis=1)*(1+5*FEE)).tolist())
        wmin=geom[ig[ix],2];uabs=geom[ig[ix],3];wi=(1+FEE)/wmin;wi2=wi**2
        z=ya.sum(axis=1);pt=pa.sum(axis=1);za=ya@(3*j);paa=pa@(3*j);zaa=ya@(9*j*j)
        val=np.stack([z,wi*pt,wi*za,wi2*(qa.sum(axis=1)+uabs*pt),wi2*(paa+uabs*za),wi2*(zaa+uabs*pt)],axis=1)
        regions=[np.ones(len(h),bool),(R[ix]>se[0])&(L[ix]<se[-1]),wmin<.3]
        for k,where in enumerate(regions):
            if any(where):jets[k]=np.maximum(jets[k],val[where].max(axis=0)*(1+5*FEE)+TINY)
    aS=.225620999*(3*j*weights)*y[0,:,0]
    aN=.143429934*(3*j*weights)*y[-1,:,0]
    M=(curr+aS+aN)/T
    mid=(L+R)/2;h=R-L
    grad=abs(constant+mid[:,None]*M-aS)+variation+.5*h[:,None]*abs(M)+FEE*(abs(constant)+abs(T*M)+abs(aS)+variation)+TINY
    # The chosen real M only needs an explicit terminal escape if rounding
    # prevents the centered bulk primitive from agreeing with the north port.
    end=abs(curr+aS+aN-T*M)+ce+FEE*(abs(curr)+abs(aS)+abs(aN)+abs(T*M))+TINY
    sd=np.sqrt(weights*np.sqrt(omega2))
    edge=1.000008*norms(end/sd)
    extra=0
    for side,delta in [(0,.000948545),(-1,.000083153)]:
        extra+=1.000008*delta*norms(y[side,:,0]*sd)
    extra+=.000011165*abs(eta)+4.282e-8*abs(raw[-2])
    value=abs(M)[None,:]+value_err+FEE*abs(M)[None,:]+TINY
    E=(grad**2/weights+value**2/(weights*omega2)).sum(axis=1)
    bulk=math.sqrt(math.fsum(E*h))*(1+4*FEE)+TINY
    ga=(1-.43**2)*j*.43**np.maximum(0,j-1);ga[0]=0
    gauge=norms(np.array([abs(y[0,0,0]-y[-1,0,0])+FEE*(abs(y[0,0,0])+abs(y[-1,0,0]))+TINY,abs(ga@y[anchor,:,0])+FEE*(abs(ga)@abs(y[anchor,:,0]))+TINY]))
    angles=np.sqrt(weights*np.sqrt(omega2))
    deltaU=norms(np.array([bulk+edge+extra,gauge]))*(1+2*FEE)+1.e-22
    energy=math.sqrt(math.fsum(field_energy)+raw[-2]**2+raw[-1]**2)*(1+6*FEE)+TINY
    return dict(m=m,control=col+1,vectorHash=sha256(raw.astype('<f8').tobytes()).hexdigest(),
      exactTrialH1Upper=energy,completeHessianTrial=jets.tolist(),eta=eta,aux=kappa,
      weights='normalized material H1 plus 16 eta and aux; exterior raw cap action',
      weakOnFrozenOperator=deltaU,body=bulk,capAndPhysicalColumn=extra,gauge=gauge,endpoint=end.tolist(),cells=N)

def run(path):
    head=json.loads((path/'directional-head.json').read_text())
    clock=np.array(json.loads((path/'ritz-clock.json').read_text()))
    model=np.memmap(path/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(clock),8,15,4)
    src=np.load(path/'moderate-certified-load.npz')
    geom=np.array(json.loads((path/'physical-radius-blocks.json').read_text()))
    rows=[]
    for m,col,raw in select(path):
        row=check(path,head,clock,model,src,geom,m,col,raw);rows.append(row)
        print('FULL_NEW_SELECTED_MODERATE_RESPONSE '+json.dumps(row,separators=(',',':')),flush=True)
    out=dict(base=head['state'],clock=head['clock'],cache=head['cache'],assemblyHash=head['coefficientHash'],
      status='signed actual shell weak increments, old full R512 normalized radial operator on the dyadic trial; the R539 true node transfer is applied separately',
      results=rows)
    (path/'moderate-verified-responses.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':run(Path(sys.argv[1]))
