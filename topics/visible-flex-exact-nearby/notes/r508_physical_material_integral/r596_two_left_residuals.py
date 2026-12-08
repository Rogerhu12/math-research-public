"""Bound the physical R497 field/eta/kappa residuals of two left solve candidates.

The P1 candidate is only a test. The zero-node estimate uses its piecewise
derivative and continuous height without requiring a classical second derivative.
"""
from pathlib import Path
import json, math, sys
import numpy as np
from scipy.linalg import solve_banded
from r508_material_scalar import Ball
from material_terminal_signed_subspace import TestColumns
from material_terminal_moments import Bank, Border
from material_terminal_directed_rayleigh import wave
from r596_selected_meridian_adjoint import gauss10, dot

def block(a,s):
    return Ball(a.c[s],np.broadcast_to(a.r,a.c.shape)[s])
def cat(a,b):
    return Ball(np.concatenate((a.c,b.c),axis=1),np.concatenate((np.broadcast_to(a.r,a.c.shape),np.broadcast_to(b.r,b.c.shape)),axis=1))
def upper(a):return a.mag()*(1+3e-12)+1e-180

def riesz(grid,f,nu,om):
    h=np.diff(grid)
    if max(h)**2*max(om)>=6: raise ValueError('positive Riesz inverse required')
    out=[]
    for j,(mass,omega) in enumerate(zip(nu,om)):
        d=mass/h+mass*h*omega/3
        ab=np.zeros((3,len(grid)));ab[1,:-1]+=d;ab[1,1:]+=d
        ab[0,1:]=ab[2,:-1]=-mass/h+mass*h*omega/6
        z=solve_banded((1,1),ab,f[:,j],check_finite=False)
        dz=np.diff(z,axis=0);av=(z[1:]+z[:-1])/2
        invh=(mass/h)[:,None];ww=(mass*omega*h)[:,None]
        energy=np.sum(invh*dz**2+ww*(av**2+dz**2/12),axis=0)
        left=-invh*dz+ww*(z[:-1]/3+z[1:]/6)
        right=invh*dz+ww*(z[1:]/3+z[:-1]/6)
        err=f[:,j].copy();err[:-1]-=left;err[1:]-=right
        abserr=abs(f[:,j]).copy()
        pad=invh*(abs(z[1:])+abs(z[:-1]))+ww*(abs(z[:-1])+abs(z[1:]))
        abserr[:-1]+=pad;abserr[1:]+=pad
        small=np.linalg.norm(abs(err)+3e-14*abserr+1e-180,axis=0)/np.sqrt(mass*omega*min(h)/6)
        out.append(np.sqrt(energy)*(1+1e-10)+small*(1+1e-10)+1e-100)
    return np.linalg.norm(out,axis=0)*(1+1e-10)+1e-100

def run(root):
    w=np.load(next(root.rglob('left-physical-meridians.npy')))
    gauges=np.load(next(root.rglob('left-physical-borders.npy')))
    mesh=next((root/'signed').rglob('nodes.npy'));nodes=np.load(mesh)
    tests=TestColumns(np.c_[nodes[:-1],nodes[1:]],mesh.parent,[p.parent for p in root.rglob('interiors.npy')],np.zeros((len(nodes)-1,3)),1.)
    B=Bank(list((root/'bank').rglob('rows.bin')),root/'head/ritz-clock.json',root/'head/directional-head.json')
    grid=np.array(B.head['grid']);assert w.shape==(len(grid),47,2)
    paths=[]
    for f in (root/'kw-low').rglob('*.bin'):
        with f.open('rb') as fh:
            if fh.read(8)==b'KWB00001':paths.append(f)
    assert len(paths)==24
    bor=Border(paths,0,97);assert bor.rows[0][0]==grid[0] and bor.rows[-1][1]==grid[-1]
    chosen=[1,3];i=np.arange(47);j=np.arange(355)
    add=i[:,None]+j[None,:];sign=np.sign(j[None,:]-i[:,None]);dif=abs(j[None,:]-i[:,None])
    nu=np.where(i==0,1.,.5);om=1+9*i*i
    normH=np.array([8.03818555,7.82275951]);t,wq=gauss10()
    ends=np.unique(np.r_[grid,nodes,B.starts,B.clock[:,0],B.rows[-1][0][1]])
    cc=np.zeros_like(w);rr=np.zeros_like(w)
    wz=np.zeros(2);wn=np.zeros(2);eta=Ball(np.zeros(2));kw=Ball(np.zeros(2))
    ereta=np.zeros(2);tail=0.;last=-1;pending=[];old=-1
    def finish(k,p):
        # The derivative of each continuous bubble has zero cell mean.
        x=np.zeros((47,2))
        den=grid[k+1]-grid[k]
        x=sum((np.sum(a.c*np.broadcast_to(wq.c,a.c.shape),axis=0)*(float(b.c)/2) for b,a,v in p),x)/den
        a2=Ball(np.zeros(2));b2=Ball(np.zeros(2))
        for h,a,v in p:
            z=a-x;mu=1/nu[None,:,None]
            a2=a2+((z*z*wq*mu).sum(axis=0)).sum(axis=0)*h/2
            b2=b2+((v*v*wq*mu).sum(axis=0)).sum(axis=0)*h/2
        return (np.sqrt(upper(a2))+den/3.14159265358979*np.sqrt(upper(b2)))**2*(1+1e-10)
    for left,right in zip(ends[:-1],ends[1:]):
        ix=np.searchsorted(grid,left,'right')-1;wx=np.searchsorted(nodes,left,'right')-1
        bx=np.searchsorted(B.starts,left,'right')-1;gx=np.searchsorted(B.clock[:,0],left,'right')-1
        a,b,*eps=B.rows[bx][0];cl=B.clock[gx]
        assert right<=min(grid[ix+1],nodes[wx+1],b,cl[1])
        if ix!=old and pending:wz+=finish(old,pending);pending=[]
        old=ix
        if wx!=last:
            r=np.searchsorted(tests.end,wx,'right');st=0 if r==0 else tests.end[r-1]
            cf=np.concatenate((tests.val[wx:wx+2],tests.groups[r][wx-st]))[:,47:,:][:,:,chosen];last=wx
        seg=Ball(right)-left
        def local(l,h):return ((Ball(left)-l)+(Ball(right)-h)+seg*t)/(Ball(h)-l)
        def addnode(k,val):
            prev=cc[k].copy();cc[k]+=val.c
            rr[k]+=np.broadcast_to(val.r,val.c.shape)+(abs(prev)+abs(val.c)+abs(cc[k]))*2e-15+1e-190
        lh=Ball(grid[ix+1])-grid[ix];s=(local(grid[ix],grid[ix+1])+1)/2
        wp=(Ball(w[ix+1])-w[ix])/lh
        wl=Ball(w[ix])+(Ball(w[ix+1])-w[ix])*s
        wh,dh,ah=wave(Ball(cf),-Ball(cf)*(3*j[47:,None]),local(nodes[wx],nodes[wx+1]),Ball(nodes[wx+1])-nodes[wx])
        vlo=-wl;v=cat(vlo,wh);dt=cat(-wp+0*s,dh);th=cat(wl*(3*i[:,None]),ah)
        u=local(a,b);u=block(u,(slice(None),slice(None),0))
        data=B.data(bx);ab=[]
        for k in range(4):
            h=Ball(data[3,k])
            for z in (2,1,0):h=h*u+data[z,k]
            sm=Ball(h.c[:,add],h.r[:,add]);df=Ball(h.c[:,dif],h.r[:,dif])
            if k==1:df=df*sign
            ab.append(((sm+df)*.5,(sm-df)*.5))
        fr=dot(ab[0][0],dt)+dot(ab[1][0],th)
        fv=dot(ab[3][0],v)-(dot(ab[1][1],dt)-dot(ab[2][1],th))*(3*i[:,None])
        addnode(ix,((fr/lh-fv*(1-s))*wq).sum(axis=0)*seg/2)
        addnode(ix+1,((-fr/lh-fv*s)*wq).sum(axis=0)*seg/2)
        pending.append((seg,fr,fv))
        wn+=upper((((wp*wp+wl*wl*om[:,None])*nu[:,None]*wq).sum(axis=0)).sum(axis=0)*seg/2)
        bc=[]
        for k,u0 in ((4,wp+0*s),(5,wl),(6,wl)):
            h=Ball(data[3,k,:47])
            for z in (2,1,0):h=h*u+data[z,k,:47]
            bc.append(dot(Ball(h.c[:,None,:],h.r[:,None,:]),u0))
        u=local(cl[0],cl[1]);c=Ball(cl[3],cl[6])+(Ball(cl[4])+u*cl[5])*u
        g=Ball(cl[7],cl[10])+(Ball(cl[8])+u*cl[9])*u
        eta=eta+((c*(bc[0]+bc[2])+g*bc[1])*wq).sum(axis=0).at(0)*seg/32
        ereta+=float(seg.mag())*(float(np.max(c.mag()))*(eps[4]*np.sqrt(upper(((wp*wp*nu[:,None]).sum(axis=0))))+eps[6]*np.sqrt(upper(((wl*wl*nu[:,None]).sum(axis=1))).max(axis=0)))+float(np.max(g.mag()))*eps[5]*np.sqrt(upper((wl*wl*nu[:,None]).sum(axis=1))).max(axis=0))/16
        tail=max(tail,math.hypot(eps[0]+eps[1],eps[1]+eps[2]+eps[3]))
    wz+=finish(old,pending);norm=np.sqrt(wn)*(1+3e-10)+1e-145
    # Independently integrate the original low frequencies of the frozen KWB profile.
    bke=np.zeros(2)
    for k,(l,r,er,*_) in enumerate(bor.rows):
        x=l;arr=bor.data(k)[:,:47]
        while x<r:
            ix=np.searchsorted(grid,x,'right')-1;y=min(r,grid[ix+1]);seg=Ball(y)-x
            def local(a,b):return ((Ball(x)-a)+(Ball(y)-b)+seg*t)/(Ball(b)-a)
            frac=(local(grid[ix],grid[ix+1])+1)/2
            wl=Ball(w[ix])+(Ball(w[ix+1])-w[ix])*frac
            z=block(local(l,r),(slice(None),slice(None),0))
            h=Ball(arr[3])
            for p in (2,1,0):h=h*z+arr[p]
            ans=dot(Ball(h.c[:,None,:],h.r[:,None,:]),wl)
            kw=kw+(ans*wq).sum(axis=0).at(0)*seg/2
            bke+=float(seg.mag())*er*np.max(np.sqrt(upper((wl*wl*nu[:,None]).sum(axis=1))),axis=0)
            x=y
    # R497 raw polar maps, with their complete remainders and scaled north column.
    trace=np.zeros(2);sqr=np.sqrt(om)
    for k,base,fee in ((0,.225620999,.000088312),(-1,.143429934,.000016163)):
        addnode(k,-Ball(w[k])*(base*3*i*nu)[:,None])
        wt=np.sqrt(np.sum(w[k]**2*(sqr*nu)[:,None],axis=0))*(1+3e-12)
        trace+=1.000008*fee*(wt+2.2e-35)
        if k==-1:
            gn=-1.1896288443220617
            eta=eta+Ball(w[k,0])*(gn*.00000904277924989749/16)
            ereta+=wt*1.71713e-8/16
    for k,sg in ((0,-1),(-1,1)):
        z=np.zeros((47,2));z[0]=sg*gauges[0];addnode(k,Ball(z))
    gam=(1-.43**2)*i*.43**np.maximum(0,i-1)
    addnode(B.head['anchor'],-Ball(gam[:,None],1e-13*abs(gam[:,None])+1e-35)*gauges[1])
    rN=riesz(grid,cc,nu,om)+riesz(grid,rr*(1+1e-9)+1e-180,nu,om)
    rZ=np.sqrt(wz)*(1+1e-9)
    field=1.000461*rN+rZ+(tail+1.02e-8)*(normH+norm)+trace
    eref=Ball(np.array([5.487023028233088e-15,2.8824305320724457e-12]),5e-6)-eta
    kref=Ball(np.array([8.490362883701761e-15,-3.9674389431099487e-13]),3.558e-9)-kw
    etaerr=eref.mag()+ereta*(1+1e-9)+1.6032e-7*norm
    kwerr=kref.mag()+bke*(1+1e-9)
    print('R596_TWO_LEFT_RESIDUALS',json.dumps(dict(nodal=rN.tolist(),bubble=rZ.tolist(),field=field.tolist(),eta=etaerr.tolist(),kw=kwerr.tolist(),norm=norm.tolist(),cut=trace.tolist(),radii=(np.hypot(field,np.hypot(etaerr,kwerr))*(1+1e-9)).tolist())),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]))
