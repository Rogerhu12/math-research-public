"""Apply the actual two-sided material form to the selected P1 nodal directions.

The trial lift through the identical nodes is a frozen quintic reconstruction.
All cell actions below use the verified continuous Fourier-polynomial stream.
"""
import importlib.util
import json
import math
import sys
from pathlib import Path
import numpy as np

def local(suffix,key):
    p=Path(__file__).with_name(Path(__file__).name.replace("ritz-residuals.py",suffix))
    spec=importlib.util.spec_from_file_location(key,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
b=local("ritz-polynomial.py","ritz_poly");caps=local("selected-cap-prices.py","ritz_caps")

def moment_matrix(x,m,channel):
    j=np.arange(m+1);idx=j[:,None];jj=j[None,:];ab=np.abs(idx-jj);su=idx+jj
    def get(v):
        if channel==1:return -1.5*jj*(v[:,su]+np.sign(jj-idx)*v[:,ab])
        if channel==2:return 4.5*idx*jj*(v[:,ab]-v[:,su])
        return .5*(v[:,ab]+v[:,su])
    e=x.e
    if channel==1:rad=1.5*jj*(e[:,su]+e[:,ab])
    elif channel==2:rad=4.5*idx*jj*(e[:,ab]+e[:,su])
    else:rad=.5*(e[:,su]+e[:,ab])
    mag=x.norm();coef=1.5*jj if channel==1 else 4.5*idx*jj if channel==2 else .5
    return b.Ball([get(v) for v in x.c],rad+b.EPS*coef*(mag[:,su]+mag[:,ab]))
def nested(x):return b.Ball([v[:,:,None] for v in x.c],np.broadcast_to(x.e,x.c[0].shape)[:,:,None])
def cball(c,at):return b.Ball([v[:,at,:] for v in c.c],c.e[:,at,:])
def endpoint_total(a):
    return [float(np.nextafter(math.fsum(np.ravel(y)),np.inf)) for y in a.T]
def material_verify(target,m,sig,model_data,clock,head,additional_observer=None):
    grid=np.array(head["grid"]);anchor=int(head["anchor"]);e=m+1;n=grid.size
    xs=np.load(target/("selected-m%d.npz"%m));r=xs["right"];l=xs["left"];all_=np.concatenate([r,l],axis=1);border=all_[-2:]
    field=all_[:-2].reshape(n,e,4);swapped=[2,3,0,1];sig=np.array([*sig,*sig]);pars=border.copy();pars[0]/=16.;pars[:,2:]=0
    sl,ss=b.slopes(field,grid,anchor)
    z=np.unique(np.concatenate([grid,clock[:,0],clock[:,1]]));L=z[:-1];R=z[1:]
    ie=np.searchsorted(grid,L,side='right')-1;ic=np.searchsorted(clock[:,0],L,side='right')-1
    if np.any(R>grid[ie+1]) or np.any(R>clock[ic,1]) or np.any(ie<0) or np.any(ic<0):raise ValueError("uncovered Ritz interval")
    N=L.size;j=np.arange(e);nu=np.where(j,.5,1);omega2=1+9*j*j
    w=nu[:,None];w0=(nu*omega2)[:,None]
    # Store the signed primitive only locally. Proven errors are also accumulated.
    pc=np.zeros((9,N,e,10));pe=np.zeros((N,e,10));running=np.zeros((e,10));runerr=np.zeros((e,10))
    param=np.zeros((2,4));parerr=np.zeros((2,4))
    anchorc=(1-.43**2)*j*.43**np.maximum(0,j-1)
    # The j=0 coefficient of the Mobius anchor vanishes.
    anchorc[0]=0.
    qtol=0.;prad=0.;FEE=5e-13
    for st in range(0,N,192):
        ix=slice(st,min(N,st+192));i=ie[ix];g=ic[ix];cl=clock[g]
        tm=b.coordinates(L[ix],R[ix],cl[:,0],cl[:,1],False);tx=b.coordinates(L[ix],R[ix],grid[i],grid[i+1],True)
        yy,yp,lin,lp=b.hfield(field,sl,ss,grid,i,tx)
        whole=model_data[cl[:,2].astype(int)];v=b.compose([b.plain(whole[:,:,:,k]) for k in range(3)],b.extend(tm),whole[:,:,:,3])
        c1=b.compose([b.plain(cl[:,3+k,None,None]) for k in range(3)],b.extend(tm),cl[:,6,None,None])
        gain=b.compose([b.plain(cl[:,7+k,None,None]) for k in range(3)],b.extend(tm),cl[:,10,None,None])
        D,S,G,V=[moment_matrix(cball(v,k),m,k) for k in range(4)]
        Sm=b.transpose(S);v0=b.plus(G,V)
        # D,S,G below have their raw signs. Weak volume is minus the full gradient form.
        p=b.scale(b.plus(b.mm(D,yp),b.mm(S,yy)),-1)
        q=b.scale(b.plus(b.mm(Sm,yp),b.mm(v0,yy)),-1)
        rows=[nested(cball(v,k).pick((slice(None),slice(0,e)))) for k in range(4,8)]
        geta=b.times(c1,rows[0]);feta=b.plus(b.times(gain,rows[1]),b.times(c1,rows[2]));kw=rows[3]
        p=b.plus(p,b.scale(geta,pars[0]));q=b.plus(q,b.plus(b.scale(feta,pars[0]),b.scale(kw,pars[1])))
        fe=b.plus(b.inner(geta,yp),b.inner(feta,yy));fk=b.inner(kw,yy)
        h=R[ix]-L[ix];H=b.box(np.nextafter(h,-np.inf),np.nextafter(h,np.inf))
        for row,vv in enumerate([b.scale(fe,1/16.),fk]):
            avg,err=b.average(vv);hs=H.c[0][:,None];he=H.e[:,None]
            terms=avg*hs;ee=np.abs(avg)*he+err*(np.abs(hs)+he)+FEE*(np.abs(terms)+1e-300)
            for d in range(4):
                part=math.fsum(terms[:,d]);ab=math.fsum(np.abs(terms[:,d]));er=math.fsum(ee[:,d])
                parerr[row,d]=b.upper(parerr[row,d]+er+FEE*(ab+abs(param[row,d])+abs(part))+1e-270);param[row,d]+=part
        # The target is the nodal H1 Riesz functional on free P1 tests.
        # Its extension here uses the same P1 representative; its separate Z norm is paid below.
        rawp,rawq=p,q
        p=b.plus(p,b.scale(lp.pick((slice(None),slice(None),swapped)),w*sig),-1)
        q=b.plus(q,b.scale(lin.pick((slice(None),slice(None),swapped)),w0*sig),-1)
        def cat(vs):
            n=max(len(x.c) for x in vs)
            C=[np.concatenate([x.c[k] if k<len(x.c) else np.zeros_like(x.c[0]) for x in vs],axis=2) for k in range(n)]
            return b.Ball(C,np.concatenate([np.broadcast_to(x.e,x.c[0].shape) for x in vs],axis=2))
        p=cat([p,rawp,b.scale(geta,1/16.),b.scale(kw,0)])
        q=cat([q,rawq,b.scale(feta,1/16.),kw])
        hi=b.extend(b.scale(H,.5));prim=b.primitive_from_left(q,hi);res=b.plus(p,prim,-1)
        avg,er=b.average(q);inc=avg*h[:,None,None]
        incerr=(H.e[:,None,None]*np.abs(avg)+er*(np.abs(h)[:,None,None]+H.e[:,None,None])+FEE*(np.abs(inc)+1e-270))*(1+FEE)
        for k in range(ix.stop-st):
            t=st+k
            if L[t]==grid[anchor]:
                d=np.zeros((e,10));d[:,2:4]=anchorc[:,None]*border[1,2:]
                runerr=b.upper(runerr+FEE*(np.abs(d)+np.abs(running)+np.abs(d)+1e-270));running+=d
            pc[0,t]=res.c[0][k]-running;pe[t]=b.upper(res.e[k]+runerr+FEE*(np.abs(res.c[0][k])+np.abs(running))+1e-270)
            for a in range(1,len(res.c)):
                if a>=pc.shape[0]:raise ValueError("unexpected Ritz polynomial degree")
                pc[a,t]=res.c[a][k]
            runerr=b.upper(runerr+incerr[k]+FEE*(np.abs(running)+np.abs(inc[k]))+1e-270);running+=inc[k]
        qtol=max(qtol,float(np.max(q.e)));prad=max(prad,float(np.max(pe[ix])))
    widths=R-L
    # These constants are arbitrary frozen choices (the error price is evaluated against them).
    av=pc[0].copy()
    for k in range(2,pc.shape[0],2):av+=pc[k]/(k+1)
    offset=np.sum(av*widths[:,None,None],axis=0)/grid[-1]
    local_=np.zeros((n-1,e,10));np.add.at(local_,ie,av*widths[:,None,None]);local_/=np.diff(grid)[:,None,None]
    pvar=np.sum(np.abs(pc[1:]),axis=0)
    def integral_price(c):
        mode=abs(pc[0]-c)+pvar+pe+FEE*(abs(pc[0])+abs(c)+pvar+pe+1e-270)
        row=np.sum(mode**2/nu[None,:,None],axis=1)*widths[:,None]
        return np.sqrt(np.array(endpoint_total(row)))*(1+FEE)+1e-250
    if additional_observer is not None:
        return additional_observer(pc,pe,ie,L,R,grid,offset,local_,nu)
    bulk=integral_price(offset)[:4];allZero=integral_price(local_[ie]);zero=allZero[4:8]
    running=running[:,:4];runerr=runerr[:,:4];offset=offset[:,:4]
    brS=.225620999*(3*j*nu)[:,None]*field[0];brN=.143429934*(3*j*nu)[:,None]*field[-1]
    brS[0,2:]+=border[0,2:];brN[0,2:]-=border[0,2:]
    bd=np.sqrt(np.sum((np.abs(brS-offset)+FEE*(np.abs(brS)+abs(offset)+1))**2/(nu*np.sqrt(omega2))[:,None],axis=0))
    be=np.sqrt(np.sum((np.abs(brN+running+offset)+runerr+FEE*(np.abs(brN)+abs(running)+abs(offset)+1))**2/(nu*np.sqrt(omega2))[:,None],axis=0))
    edge=np.hypot(bd,be)*1.000008+1e-15
    cap=np.asarray([caps.one_pair(xs[key],grid,m,key)["individual"] for key in ("right","left")],dtype=object).ravel()
    actual_boundary=np.array([v["trueRawActionMinusPrincipalUpper"] for v in cap])
    gram=[caps.one_pair(xs[key],grid,m,key)["gramOpDeviationFromIdentityUpper"] for key in ("right","left")]
    # Target-mass value contribution on a zero-nodal test:
    # ||z|| <= h/pi ||z'|| on each segment of the original P1 grid.
    eY=sig*np.max(np.diff(grid))*np.sqrt(omega2[-1])/3.14159*np.sqrt(1+max(gram))
    line=np.zeros((2,4));line[0,:2]=field[0,0,:2]-field[-1,0,:2];line[1,:2]=anchorc@field[anchor,:,:2];line[:,2:]=param[:,2:]
    line-=sig*border[:,swapped]
    lineErr=np.zeros((2,4));lineErr[:,:2]=FEE*(1+np.sum(np.abs(field[anchor,:,:2]),axis=0));lineErr[:,2:]=parerr[:,2:]
    # North amplitude adjustment for the true raw cap source; left field norm <= sqrt(1+gram).
    lineErr[0,2:]+=.000011165/16*np.sqrt(1+max(gram))
    # Upper bounds for the lifted scalar's coupling to a free nodal field. The two
    # paid ENVELOPE bubble maxima and derivative coercivity come from the original true form.
    radialmax=.065167 if m==3 else .085861
    factor=np.sqrt(radialmax/.01348)*(1+FEE)
    # Two further whole-mode source columns were integrated above. Their Z derivative
    # norm uses a separate free primitive constant on every FE cell and no cap trace.
    pb=np.linalg.norm(allZero[8:])*(1+FEE)/.01348
    sf=bulk+edge+actual_boundary+factor*zero
    qd=np.linalg.norm(np.abs(line)+lineErr+FEE,axis=0)
    qd[2:]+=pb*zero[2:]
    total=np.hypot(sf,qd)*(1+2*FEE)+1e-14
    eps=np.hypot(total[:2],total[2:])/np.sqrt(2-max(gram)*2)
    return dict(m=m,sig=sig[:2].tolist(),physicalBulkUpper=bulk.tolist(),twoPrincipalEndpointResidualUpper=edge.tolist(),additionalTruePolarUpper=actual_boundary.tolist(),
      zeroNodalDerivativeDualUpper=zero.tolist(),completeZeroNodalParameterSourceUpper=allZero[8:].tolist(),nominalScalarRows=line.tolist(),scalarRowsError=lineErr.tolist(),
      fieldBubbleFactor=factor,leftParameterBubbleFactor=pb,closedFieldUpper=sf.tolist(),completeRightAndLeftUpper=total.tolist(),
      normalizedDilationResidualUpper=eps.tolist(),gramDeviation=gram,maximumStrongValueError=qtol,maximumCumulativePrimitiveError=prad,
      trial="exact dyadic P1 nodal frames, quintic meridional extension, both actual raw polar graphs")
def main():
    target=Path(sys.argv[1]);head=json.loads((target/'directional-head.json').read_text());clock=np.array(json.loads((target/'ritz-clock.json').read_text()));model_data=np.memmap(target/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(clock),8,15,4)
    for m,sig in [(3,[.000426481091,.002684648048]),(7,[.000710757332,.001449766121])]:
        answer=material_verify(target,m,sig,model_data,clock,head)
        print("RITZ_PHYSICAL_TWO_DIRECTION_RESIDUALS "+json.dumps(answer,separators=(",",":")),flush=True)
if __name__=='__main__':main()
