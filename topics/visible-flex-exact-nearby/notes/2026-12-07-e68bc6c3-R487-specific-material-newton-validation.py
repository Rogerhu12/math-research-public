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
def main(m,head,clock,coeff,force,fmeta,dest,cap,base,rz):
    grid=np.array(head['grid']);anchor=head['anchor'];e=m+1;j=np.arange(e);weights=np.where(j,.5,1.);omega2=1+9*j*j;T=grid[-1]
    raw=np.load(dest/('newton-m%d.npy'%m));y=raw[:-2].reshape(len(grid),e,1);eta,kappa=raw[-2]/16,raw[-1]
    left=np.load(dest/('selected-m%d.npz'%m))['left'];leftField=left[:-2].reshape(len(grid),e,2)
    # A primal correction has no point impulse at the amplitude anchor; make both
    # incident elements take exactly the same first and second endpoint values.
    sl,ss=b.slopes(y,grid,anchor)
    for v in [sl,ss]:
        c=(v[anchor-1,1]+v[anchor,0])/2;v[anchor-1,1]=c;v[anchor,0]=c
    ls,lss=b.slopes(leftField,grid,anchor)
    z=np.unique(np.concatenate([grid,clock[:,0],clock[:,1]]));L,R=z[:-1],z[1:];N=len(L)
    ie=np.searchsorted(grid,L,side='right')-1;ic=np.searchsorted(clock[:,0],L,side='right')-1
    if np.any(R>grid[ie+1]) or np.any(R>clock[ic,1]) or np.any(ic<0):raise ValueError('partition crossing')
    constant=np.zeros((N,e));variation=np.zeros_like(constant);value_err=np.zeros_like(constant)
    curr=np.zeros(e);ce=np.zeros(e);direct=np.zeros(2);direction_err=np.zeros(2);jets=np.zeros(6)
    bs0=np.array([bounds_record(r['south']) for r in base['parts']['signedForcing']['completeLowWithSignedCaps']['rows'][:e]])
    bn0=np.array([bounds_record(r['north']) for r in cap['rows'][:e]])
    for st in range(0,N,128):
        ix=slice(st,min(st+128,N));g=ic[ix];i=ie[ix];cl=clock[g];inside=cl[:,2].astype(int);h=R[ix]-L[ix]
        H=b.box(np.nextafter(h,-np.inf),np.nextafter(h,np.inf));tm=b.coordinates(L[ix],R[ix],cl[:,0],cl[:,1],False);tx=b.coordinates(L[ix],R[ix],grid[i],grid[i+1],True)
        if np.any(fmeta[inside,0]!=cl[:,0]) or np.any(fmeta[inside,1]!=cl[:,1]):raise ValueError('changed source clock')
        yy,yp,ypp=b.hfield(y,sl,ss,grid,i,tx,second=True)
        ll=b.hfield(leftField,ls,lss,grid,i,tx)[0]
        whole=coeff[inside];v=b.compose([b.plain(whole[:,:,:,k]) for k in range(3)],b.extend(tm),whole[:,:,:,3])
        c1=b.compose([b.plain(cl[:,3+k,None,None]) for k in range(3)],b.extend(tm),cl[:,6,None,None])
        gain=b.compose([b.plain(cl[:,7+k,None,None]) for k in range(3)],b.extend(tm),cl[:,10,None,None])
        D,S,G,V=[core.moment_matrix(core.cball(v,k),m,k) for k in range(4)]
        p=b.scale(b.plus(b.mm(D,yp),b.mm(S,yy)),-1);q=b.scale(b.plus(b.mm(b.transpose(S),yp),b.mm(b.plus(G,V),yy)),-1)
        rows=[core.nested(core.cball(v,k).pick((slice(None),slice(0,e)))) for k in range(4,8)]
        p=b.plus(p,b.scale(b.times(c1,rows[0]),eta))
        q=b.plus(q,b.plus(b.scale(b.plus(b.times(gain,rows[1]),b.times(c1,rows[2])),eta),b.scale(rows[3],kappa)))
        F=force[inside,:e,:]
        vol=b.compose([b.plain(F[:,:,k,None]) for k in range(7)],b.extend(tm),F[:,:,7,None])
        q=b.plus(q,vol,-1);value_err[ix]=q.e[:,:,0]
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
        # The distinct signed test measures the physical density on both actual
        # chosen continuous lifts; the previous Z residual pays for its difference
        # from the exact eliminated left test.
        val=b.inner(vol,ll);vv,ve=b.average(val)
        for k in range(2):
            t=h*vv[:,k];fee=H.e*abs(vv[:,k])+(abs(h)+H.e)*ve[:,k]
            direct[k]+=math.fsum(t);direction_err[k]+=math.fsum(fee)+FEE*(abs(direct[k])+math.fsum(abs(t)))+TINY
        wi=fmeta[inside,2];u=fmeta[inside,3];invw=np.sqrt(wi)*(1+FEE)
        ya=yy.norm()[:,:,0];pa=yp.norm()[:,:,0];qa=ypp.norm()[:,:,0]
        val=ya.sum(axis=1);th=ya@(3*j);tha=ya@(9*j*j);pt=pa@(3*j)
        jet=[val,invw*pa.sum(axis=1),invw*th,wi*(qa.sum(axis=1)+u*pa.sum(axis=1)),wi*(pt+u*th),wi*(tha+u*pa.sum(axis=1))]
        jets=np.maximum(jets,np.max(jet,axis=1)*(1+FEE)+TINY)
    aS=.225620999*(3*j*weights)*y[0,:,0]-bs0[:,0]
    aN=.143429934*(3*j*weights)*y[-1,:,0]-bn0[:,0]
    M=(curr+aS+aN)/T
    mid=(L+R)/2;h=R-L
    grad=abs(constant+mid[:,None]*M-aS)+variation+.5*h[:,None]*abs(M)+FEE*(abs(constant)+abs(T*M)+abs(aS)+variation)+TINY
    # The chosen real M only needs an explicit terminal escape if rounding
    # prevents the centered bulk primitive from agreeing with the north port.
    end=abs(curr+aS+aN-T*M)+ce+FEE*(abs(curr)+abs(aS)+abs(aN)+abs(T*M))+TINY
    sd=np.sqrt(weights*np.sqrt(omega2))
    edge=1.000008*norms(np.r_[bs0[:,1]/sd,(bn0[:,1]+end)/sd])
    extra=0
    for side,delta in [(0,.000948545),(-1,.000083153)]:
        extra+=1.000008*delta*norms(y[side,:,0]*sd)
    extra+=.000011165*abs(eta)+4.282e-8*abs(raw[-2])
    value=abs(M)[None,:]+value_err+FEE*abs(M)[None,:]+TINY
    E=(grad**2/weights+value**2/(weights*omega2)).sum(axis=1)
    bulk=math.sqrt(math.fsum(E*h))*(1+4*FEE)+TINY
    ga=(1-.43**2)*j*.43**np.maximum(0,j-1);ga[0]=0
    gauge=norms(np.array([abs(y[0,0,0]-y[-1,0,0])+4.419e-16,abs(ga@y[anchor,:,0])+8.747e-17]))
    angles=np.sqrt(weights*np.sqrt(omega2))
    deltaU=norms(np.array([bulk+edge+extra,gauge]))*(1+2*FEE)+1.e-22
    for k in range(2):
        q=leftField[0,:,k]*bs0[:,0]+leftField[-1,:,k]*bn0[:,0]
        direct[k]+=math.fsum(q)
        direction_err[k]+=math.fsum(abs(leftField[0,:,k])*bs0[:,1]+abs(leftField[-1,:,k])*bn0[:,1])+FEE*(math.fsum(abs(q))+abs(direct[k]))+TINY
        direction_err[k]+=abs(left[-2,k])*4.419e-16+abs(left[-1,k])*8.747e-17
        direction_err[k]+=(7.608e-9/(1449*3.14))*rz[k]/(.09738581 if m==3 else .09294976)
    return {"m":m,"cells":N,"physicalPrimalTrial":"C2 quintics on all original elements with common anchor derivatives",
     "signedTrueLeftPairMid":direct.tolist(),"signedTrueLeftPairRadius":(direction_err*(1+4*FEE)+1e-23).tolist(),
     "trialMaterialHessianAndSlopeSup":jets.tolist(),"weightedBulkError":bulk,"endpointUncertainty":edge,"trueCapAndMetricVariation":extra,"gaugeError":gauge,
     "fullWeakResidualUpper":deltaU,"trueH1ErrorUpper":deltaU*(4678.08 if m==3 else 3086.18)*(1+FEE),"auxiliaryCoordinates":raw[-2:].tolist()}
if __name__=='__main__':
    dest=Path(sys.argv[1]);head=json.loads((dest/'directional-head.json').read_text())
    clock=np.array(json.loads((dest/'ritz-clock.json').read_text()));model=np.memmap(dest/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(clock),8,15,4)
    fm=np.array(json.loads((dest/'specific-load-head.json').read_text()));force=np.memmap(dest/'specific-load.bin',dtype='<f8',mode='r').reshape(len(fm),8,8)
    cap=json.loads((dest/'refined-polar-source.json').read_text());base=json.loads((here/'2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json').read_text())
    raw_log=(dest/"newton-frame-selection.log").read_text().splitlines()
    accepted=[json.loads(x.split(' ',1)[1]) for x in raw_log if x.startswith("DIRECT_PHYSICAL_SOURCE_ON_SELECTED_FRAME ")]
    selected={a["m"]:a for a in accepted}
    if set(selected)!={3,7}:raise ValueError("missing the physical source frames")
    for m in (3,7):
        if selected[m]["oldFrameByteIdentity"]:
            rz=[.000021363,.0000338593] if m==3 else [.000063894,.000098538]
        else:
            # A different BLAS can change frozen singular vectors. Enclose these
            # exact dyadics anew before using them in a directional assertion.
            sig=[.000426481091,.002684648048] if m==3 else [.000710757332,.001449766121]
            evidence=core.material_verify(dest,m,sig,model,clock,head)
            evidence.update({"leftHash":selected[m]["newLeftHash"],"rightHash":selected[m]["newRightHash"]})
            print("NEW_PHYSICAL_RITZ_FRAME_VALIDATION "+json.dumps(evidence,separators=(',',':')),flush=True)
            rz=evidence["zeroNodalDerivativeDualUpper"][2:]
        result=main(m,head,clock,model,force,fm,dest,cap,base,rz)
        result.update({"leftHash":selected[m]["newLeftHash"],"rightHash":selected[m]["newRightHash"],"oldFrameByteIdentity":selected[m]["oldFrameByteIdentity"]})
        print("ACTUAL_PARTICULAR_NEWTON_VALIDATION "+json.dumps(result,separators=(',',':')),flush=True)
