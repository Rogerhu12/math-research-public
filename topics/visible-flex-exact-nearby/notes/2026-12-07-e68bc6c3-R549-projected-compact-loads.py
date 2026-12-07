"""Material nodal dual and first adjoint pairing of the two compact metric loads."""
from pathlib import Path
from itertools import islice
import importlib.util
import hashlib
import json
import math
import sys
import numpy as np

here=Path(__file__).parent
def module(name,suffix):
    f=here/suffix
    spec=importlib.util.spec_from_file_location(name,f)
    x=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(x)
    return x

v=module('moderate_complete','2026-12-07-e68bc6c3-R540-verify-selected-columns.py')
old=module('head_select','2026-12-06-e68bc6c3-R487-low-schur-select-directions.py')
b=v.b
eps=8.e-13
tiny=1.e-248
def integrated(p,h):
    c,e=b.average(p)
    e=np.broadcast_to(e,c.shape)
    if c.shape[0]!=len(h):raise ValueError('mismatched meridional panels')
    width=h.reshape((len(h),)+(1,)*(c.ndim-1))
    value=c*width
    error=(e+eps*(abs(c)+e))*width+tiny
    if value.shape!=c.shape or error.shape!=c.shape:raise ValueError('integration changed tensor rank')
    return value,error

def exact_material_pair(grid,first,second):
    from fractions import Fraction
    unit=1<<128
    def dy(x):return Fraction.from_float(float(x))
    def floor(q):return q.numerator*unit//q.denominator
    def ceil(q):return -floor(-q)
    lo=hi=0
    for i in range(len(grid)-1):
        ell=dy(grid[i+1])-dy(grid[i])
        for j in range(4):
            a,b,c,d=[dy(x) for x in (first[4*i+j],first[4*(i+1)+j],second[4*i+j],second[4*(i+1)+j])]
            v=((b-a)*(d-c)/ell+ell*(1+9*j*j)*((2*a+b)*c+(a+2*b)*d)/6)/(2 if j else 1)
            lo+=floor(v);hi+=ceil(v)
    for a,b in zip(first[-2:],second[-2:]):
        lo+=floor(dy(a)*dy(b));hi+=ceil(dy(a)*dy(b))
    return [str(lo),str(hi)]

def prices(path,header,clock,full,src,raw,col,frame,rz):
    m=3;n=4;grid=np.asarray(header['grid']);anchor=header['anchor']
    j=np.arange(n);weights=np.where(j,.5,1.);om=1+9*j*j
    ys=raw[:-2].reshape(len(grid),n,1);sl,ss=b.slopes(ys,grid,anchor)
    for z in (sl,ss):
        center=(z[anchor-1,1]+z[anchor,0])/2
        z[anchor-1,1]=center;z[anchor,0]=center
    lf=frame['left'][:-2,:1].reshape(len(grid),n,1)
    ls,lss=b.slopes(lf,grid,anchor)
    se=src['edges']; srows=np.zeros((len(se)+1,2,n,3))
    srows[1:-1]=src['m3'][:,col];sed=np.r_[0,se,grid[-1]]
    edges=np.unique(np.r_[grid,clock[:,0],clock[:,1],se])
    L,R=edges[:-1],edges[1:];ne=len(grid)-1
    ie=grid.searchsorted(L,side='right')-1;ic=clock[:,0].searchsorted(L,side='right')-1
    isi=sed.searchsorted(L,side='right')-1
    if np.any(R>grid[ie+1]) or np.any(R>clock[ic,1]) or np.any(R>sed[isi+1]):raise ArithmeticError('join')
    eta,kw=raw[-2]/16,raw[-1];qsum=np.zeros(n);qerr=np.zeros(n)
    sums=np.zeros((ne,n));gerr=sums.copy();egabs=sums.copy()
    Mqe=0.;pair=0.;pairfee=0.;ds2=0.;dv2=0.
    for k in range(0,len(L),128):
        ix=slice(k,min(k+128,len(L)));i=ie[ix];cl=clock[ic[ix]];h=R[ix]-L[ix]
        H=b.box(np.nextafter(h,-np.inf),np.nextafter(h,np.inf))
        tx=b.coordinates(L[ix],R[ix],grid[i],grid[i+1],True)
        tm=b.extend(b.coordinates(L[ix],R[ix],cl[:,0],cl[:,1],False))
        yy,yp=b.hfield(ys,sl,ss,grid,i,tx)[:2];ll,lp=b.hfield(lf,ls,lss,grid,i,tx)[:2]
        stream=full[cl[:,2].astype(int)]
        vals=b.compose([b.plain(stream[:,:,:,a]) for a in range(3)],tm,stream[:,:,:,3])
        c1=b.compose([b.plain(cl[:,3+a,None,None]) for a in range(3)],tm,cl[:,6,None,None])
        gain=b.compose([b.plain(cl[:,7+a,None,None]) for a in range(3)],tm,cl[:,10,None,None])
        D,S,G,V=[v.core.moment_matrix(v.core.cball(vals,a),m,a) for a in range(4)]
        p=b.scale(b.plus(b.mm(D,yp),b.mm(S,yy)),-1)
        q=b.scale(b.plus(b.mm(b.transpose(S),yp),b.mm(b.plus(G,V),yy)),-1)
        cols=[v.core.nested(v.core.cball(vals,a).pick((slice(None),slice(0,n)))) for a in range(4,8)]
        p=b.plus(p,b.scale(b.times(c1,cols[0]),eta))
        q=b.plus(q,b.plus(b.scale(b.plus(b.times(gain,cols[1]),b.times(c1,cols[2])),eta),b.scale(cols[3],kw)))
        si=isi[ix];ts=b.extend(b.coordinates(L[ix],R[ix],sed[si],sed[si+1],False))
        def source(a):
            d=srows[si,a]
            return b.compose([b.plain(d[:,:,r,None]) for r in range(2)],ts,d[:,:,2,None])
        sp,sq=source(0),source(1)
        pv,pe=integrated(b.plus(b.inner(sp,lp),b.inner(sq,ll)),h)
        pseq=pv.ravel();pair+=math.fsum(pseq)
        pairfee+=math.fsum(pe.ravel())+eps*(abs(pair)+math.fsum(abs(pseq)))+tiny
        ds2+=math.fsum(h*(sp.norm()[:,:,0]**2/weights).sum(axis=1))
        dv2+=math.fsum(h*(sq.norm()[:,:,0]**2/weights).sum(axis=1))
        p=b.plus(p,sp);q=b.plus(q,sq)
        Mqe+=math.fsum(h*(q.e[:,:,0]**2/(weights*om)).sum(axis=1))
        qc=b.Ball(q.c);H2=b.extend(b.scale(H,.5))
        pp=b.plus(p,b.primitive_from_left(qc,H2),-1)
        vector,unc=integrated(pp,h);increments,uncq=integrated(qc,h)
        for k0,it in enumerate(i):
            x=vector[k0,:,0]-qsum*h[k0]
            xe=unc[k0,:,0]+qerr*h[k0]+eps*(abs(vector[k0,:,0])+abs(qsum)*h[k0]+abs(x))+tiny
            sums[it]+=x;gerr[it]+=xe;egabs[it]+=abs(x)
            qsum+=increments[k0,:,0]
            qerr=b.upper(qerr+uncq[k0,:,0]+eps*(abs(qsum)+abs(increments[k0,:,0]))+tiny)
    hw=np.diff(grid);center=(grid[:-1]+grid[1:])/2
    south=.225620999*(3*j*weights)*ys[0,:,0]
    north=.143429934*(3*j*weights)*ys[-1,:,0]
    M=(qsum+south+north)/grid[-1]
    grad=abs(sums/hw[:,None]+center[:,None]*M-south)+gerr/hw[:,None]+eps*(egabs/hw[:,None]+abs(south)+abs(M)*grid[-1])+tiny
    # With constant element test slope the full gradient integral is exact.
    # The value-model remainder stays local; the midpoint of t*M is exact.
    ndg=math.sqrt(math.fsum(hw*(grad**2/weights).sum(axis=1)))
    ndv=math.sqrt(Mqe)+np.sqrt(grid[-1])*np.linalg.norm(M/np.sqrt(weights*om))
    sd=np.sqrt(weights*np.sqrt(om))
    end=abs(qsum+south+north-grid[-1]*M)+qerr+eps*(abs(qsum)+abs(south)+abs(north)+abs(grid[-1]*M))+tiny
    extra=1.000008*np.linalg.norm(end/sd)
    for it,d in [(0,.000948545),(-1,.000083153)]:extra+=1.000008*d*np.linalg.norm(ys[it,:,0]*sd)
    extra+=.000011165*abs(eta)+4.282e-8*abs(raw[-2])
    ga=(1-.43**2)*j*.43**np.maximum(0,j-1);ga[0]=0
    gau=np.linalg.norm([abs(ys[0,0,0]-ys[-1,0,0])+eps*(abs(ys[0,0,0])+abs(ys[-1,0,0]))+tiny,abs(ga@ys[anchor,:,0])+eps*(abs(ga)@abs(ys[anchor,:,0]))+tiny])
    nodal=(math.hypot(math.hypot(ndg,ndv)+extra,gau))*(1+1e-9)+1e-22
    zsource=(math.sqrt(ds2)+math.sqrt(dv2)/(1449*3.14))*(1+1e-9)+tiny
    radial=zsource*rz/.09738581
    return dict(column=col+1,trialHash=hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest(),
        rightTestH1PairQ128=exact_material_pair(grid,frame['right'][:,0],raw),nodalResidual=nodal,nodeGradient=ndg,nodeValue=ndv,capCost=extra,
        signedSourceOnLeft=pair,signedRadius=pairfee*(1+1e-9)+1e-22,
        adjointBubbleRadius=radial*(1+1e-9)+1e-22,sourceZeroNodal=zsource)

def run(path):
    head=json.loads((path/'directional-head.json').read_text())
    grid=head['grid'];rawhead=np.memmap(path/'directional-head.bin',dtype='<f8',mode='r',shape=(len(grid)-1,3,9,15))
    d=old.direction_receipt(head,rawhead,3,path)
    f=np.load(path/'selected-m3.npz')
    hc=d['leftCoefficientHash'];hr=d['rightCoefficientHash']
    oldid=json.loads((here/'2026-12-07-e68bc6c3-R487-specific-material-newton-receipt.json').read_text())['newFrames'][0]
    clock=np.asarray(json.loads((path/'ritz-clock.json').read_text()));model=np.memmap(path/'ritz-coefficients.bin',mode='r',dtype='<f8').reshape(len(clock),8,15,4)
    match=(hc,hr)==(oldid['leftHash'],oldid['rightHash'])
    if match:actual=oldid
    else:actual=v.core.material_verify(path,3,[.000426481091,.002684648048],model,clock,head)
    rz=actual['zeroNodalDerivativeDualUpper'][2]
    source=np.load(path/'moderate-certified-load.npz')
    oldcols=json.loads((here/'2026-12-07-e68bc6c3-R540-four-certified-material-responses-receipt.json').read_text())['frame'][:2]
    geom=np.asarray(json.loads((path/'physical-radius-blocks.json').read_text()))
    out=[]
    for m,col,raw in islice(v.select(path),2):
        z=prices(path,head,clock,model,source,raw,col,f,rz)
        r=oldcols[col]
        if z['trialHash']!=r['vectorHash']:r=v.check(path,head,clock,model,source,geom,3,col,raw)
        z['completeResidual']=r['weakOnFrozenOperator'];z['primalNorm']=r['exactTrialH1Upper']
        out.append(z)
    out={'m':3,'raw':head['cache'],'state':head['state'],'time':head['clock'],'frameSame':match,'leftHash':hc,'rightHash':hr,'ritz':{a:actual[a] for a in ['sig','physicalBulkUpper','twoPrincipalEndpointResidualUpper','additionalTruePolarUpper','zeroNodalDerivativeDualUpper','completeZeroNodalParameterSourceUpper','nominalScalarRows','scalarRowsError','gramDeviation']},'rows':out}
    (path/'moderate-nodal-source.json').write_text(json.dumps(out,indent=2)+'\n')
    print('COMPLETE_M3_COMPACT_NODAL_SOURCE '+json.dumps(out,separators=(',',':')),flush=True)
def signed_only(path):
    head=json.loads((path/'directional-head.json').read_text())
    grid=np.asarray(head['grid'])
    rc=np.memmap(path/'directional-head.bin',mode='r',dtype='<f8',shape=(len(grid)-1,3,9,15))
    actual=old.direction_receipt(head,rc,3,path)
    wanted=json.loads((here/'2026-12-07-e68bc6c3-R487-specific-material-newton-receipt.json').read_text())['newFrames'][0]
    if (actual['leftCoefficientHash'],actual['rightCoefficientHash'])!=(wanted['leftHash'],wanted['rightHash']):
        raise ValueError('new left/right fields do not match the certified frames')
    adj=np.load(path/'selected-m3.npz')['left'][:-2,0].reshape(len(grid),4,1)
    s,s2=b.slopes(adj,grid,head['anchor'])
    source=np.load(path/'moderate-certified-load.npz')
    se=source['edges']
    union=np.unique(np.r_[se,grid[(grid>se[0])&(grid<se[-1])]])
    left,right=union[:-1],union[1:]
    i=np.searchsorted(grid,left,side='right')-1
    k=np.searchsorted(se,left,side='right')-1
    if np.any(right>grid[i+1]) or np.any(right>se[k+1]):raise ValueError('crossed interval')
    out=[]
    for col in range(2):
        centers=[];errors=[]
        for lo in range(0,len(left),64):
            ix=slice(lo,min(len(left),lo+64));ii=i[ix];kk=k[ix]
            t=b.coordinates(left[ix],right[ix],grid[ii],grid[ii+1],True)
            u=b.extend(b.coordinates(left[ix],right[ix],se[kk],se[kk+1],False))
            z,zp=b.hfield(adj,s,s2,grid,ii,t)[:2]
            def model(beta):
                d=source['m3'][kk,col,beta]
                return b.compose([b.plain(d[:,:,r,None]) for r in range(2)],u,d[:,:,2,None])
            q=b.plus(b.inner(zp,model(0)),b.inner(z,model(1)))
            h=right[ix]-left[ix]
            central,radius=integrated(q,h)
            if central.shape!=(len(ii),1) or radius.shape!=central.shape:raise ValueError('scalar weak test')
            centers.extend(central[:,0]);errors.extend(radius[:,0])
        mid=math.fsum(centers)
        rad=math.fsum(errors)+eps*(sum(abs(vv) for vv in centers)+abs(mid))+tiny
        out.append(dict(column=col+1,mid=mid,radius=(1+1.e-10)*rad+tiny,panels=len(centers)))
    result=dict(state=head['state'],clock=head['clock'],cache=head['cache'],left=actual['leftCoefficientHash'],right=actual['rightCoefficientHash'],rows=out)
    print('SIGNED_TWO_COMPACT_SOURCE_TESTS '+json.dumps(result,separators=(',',':')),flush=True)

if __name__=='__main__':
    if '--signed-only' in sys.argv:signed_only(Path(sys.argv[1]))
    else:run(Path(sys.argv[1]))
