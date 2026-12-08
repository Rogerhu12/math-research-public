"""Enclosures for both physical source columns on the graded material grid."""
import bisect
import hashlib
from pathlib import Path
import numpy as np

def angular_rows(x):
    w=np.full(x.shape[-1],2.);w[0]=1.
    return np.sqrt((x*x)@w)*(1+1e-11)+1e-149

def span(rows,start):
    # rows are signed time powers; start is any fixed angular vector.
    return angular_rows(rows[0]-start)+sum(angular_rows(x) for x in rows[1:])+1e-12*(angular_rows(rows[0])+angular_rows(start))

def subset(starts,l,r):
    i=bisect.bisect_right(starts,l)-1;j=bisect.bisect_left(starts,r)
    if i<0 or i>=j:raise ValueError('incomplete physical interval')
    return range(i,j)

def field_local(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!='eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0':raise ValueError('wrong physical field')
    import json
    a=np.array([json.loads(s) for s in path.read_text().splitlines()])
    return lambda l,r:np.max(a[(a[:,0]<r)&(a[:,1]>l),2:],axis=0)

def radial_file(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!='a7f843378db8820729306d80ee6172721e1185fe3a1cc8c850d6ccdb4e250cc6':raise ValueError('wrong eliminated radial form')
    data=np.fromfile(path,dtype='<f8',offset=8).reshape(-1,23)
    if len(data)!=4119 or np.any(data[:-1,1]!=data[1:,0]):raise ValueError('incomplete radial grid')
    return data

def sources(B,l,r,table,theta=.05,details=False):
    h=(r-l)*(1+2e-12);T=h/11
    si=subset(B.starts,l,r);ci=subset(B.clock[:,0],l,r)
    c=B.clock[list(ci)]
    cbar=c[0,3];gbar=c[0,7]
    c0,g0=np.max(np.sum(abs(c[:,3:6]),axis=1)),np.max(np.sum(abs(c[:,7:10]),axis=1))
    c1,g1=np.max(c[:,6]),np.max(c[:,10])
    cr=np.max(abs(c[:,3]-cbar)+abs(c[:,4])+abs(c[:,5]))
    gr=np.max(abs(c[:,7]-gbar)+abs(c[:,8])+abs(c[:,9]))
    first=B.data(si[0])[0,4:7,:355].copy()
    present=np.zeros(3);spread=np.zeros(3);error=np.zeros(7)
    for i in si:
        row=B.data(i)[:,4:7,:355]
        present=np.maximum(present,np.sum(angular_rows(row),axis=0))
        spread=np.maximum(spread,span(row,first))
        error=np.maximum(error,B.rows[i][0][2:9])
    local=table(l,r)
    ep,eq,em=error[4:];p,q,m=present
    fd=(c0*ep+c1*(p+ep))/16+local[4]
    fv=(g0*eq+g1*(q+eq)+c0*em+c1*(m+em))/16+local[5]
    fdspan=(cr*p+abs(cbar)*spread[0])/16
    fvspan=(gr*q+abs(gbar)*spread[1]+cr*m+abs(cbar)*spread[2])/16
    # The nonzero frequency band uses weight two also at its first index.
    dz=[];dirs=[]
    for b in B.borders:
        bi=subset(b.starts,l,r);er=max(b.rows[i][2] for i in bi)
        start=b.data(bi[0])[0].copy()
        width=0.
        for i in bi:
            data=b.data(i)
            if b.first:
                # angular_rows has a unit weight on its first stored mode;
                # make that mode a physical nonzero-frequency coefficient.
                data=data.copy();data[:,0]*=1.414213562373096
                baseline=start.copy();baseline[0]*=1.414213562373096
            else:baseline=start
            width=max(width,float(span(data,baseline)))
        dz.append(er);dirs.append(width+er)
    if len(dz)!=2 or B.borders[0].first!=0 or B.borders[1].first!=97:raise ValueError('unpaid frozen row')
    fees=(local[:4]+error[:4])*(1+1e-10)+1e-143;ad,am,ag,av=fees
    mix=np.sqrt(ad/ag)
    base=np.array([ad+am*mix,ag+am/mix,av])*(1+1e-11)
    wd,wa,wv=theta*base+np.array([1e-10,1e-10,1e-9])
    weak2=h*np.array([fd*fd/wd+fv*fv/wv,dz[0]**2/wv+dz[1]**2/(wa*291**2)])*(1+2e-9)+1e-140
    # Every zero-end complementary field is orthogonal to constants in value,
    # so the fixed angular vector subtracted from each value row integrates out.
    complement2=h*np.array([(fdspan+fd+T*(fvspan+fv))**2,(T*sum(dirs))**2])*(1+2e-9)+1e-140
    result=(base+np.array([wd,wa,wv]),weak2,complement2)
    if details:return (*result,np.asarray([fd,fv,*dz])*(1+1e-10)+1e-143)
    return result

def prepare(B,local,radial):
    N=len(radial);aux=np.zeros((N,3));weak=np.zeros(2);res=np.zeros(2)
    for i,(l,r,*_) in enumerate(radial):
        aux[i],w,z=sources(B,l,r,local);weak+=w;res+=z
    return aux,weak*(1+1e-9),res*(1+1e-9)

