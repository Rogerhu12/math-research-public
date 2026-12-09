"""Full annular Gauss--Codazzi collocation with the actual end traces at both boundaries."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix, csr_matrix, bmat, block_diag, diags, eye, hstack, kron, vstack
from scipy.sparse.linalg import lsmr
from scipy.linalg import circulant
from r940_match_one_actual_darboux_disk_at_finite_amplitude_to_the_entire_preserved_circular_seat_shoulder import shoulder,Meridian,Problem,actual_world


def derivative(n, high=False):
    if high:
        freq=1j*np.fft.rfftfreq(n,1/n);freq[-1]=0
        return csr_matrix(np.fft.irfft(freq[:,None]*np.fft.rfft(np.eye(n),axis=0),n=n,axis=0))
    v=np.zeros(n);v[1],v[2],v[3]=-.75,.15,-1/60
    v[-1],v[-2],v[-3]=.75,-.15,1/60
    return csr_matrix(circulant(v)*n/(2*np.pi))


class AnnularProblem:
    def __init__(self,pb):
        self.pb=pb
        # In the boundary-value calculation use the actual Darboux rim Hessian
        # at all sampled angles. Only the adjustable polar heights are bandlimited.
        self.pb.polar.truncate=lambda data: data
        self.D=derivative(pb.N);self.high=derivative(pb.N,True)
        self.I=eye(pb.N,format='csr');self.N=pb.N
        self.ind=pb.ii;self.b=pb.mat;self.r=pb.rad
        self.Nt=len(pb.mer.table(np.zeros(pb.nr),pb.steps)[0][::2])
        self.nt=2*pb.N*(self.Nt-2)
        self.nv=pb.dm+pb.nr
        self.polar_cache=None

    def ends(self,x,der=False):
        pp=self.pb;p=pp.polar;t=x[0];h=x[1:pp.dm]
        key=(float(t),h.tobytes(),der)
        if self.polar_cache is not None and self.polar_cache[0]==key:return self.polar_cache[1]
        km=p.initial(t,h,der)
        if der:
            eps=1e-6;dt=(p.initial(t+eps,h,False)-p.initial(t-eps,h,False))/(2*eps)
            p.initial(t,h,False)
            se=np.zeros((2*self.N,self.nv))
            se[:self.N,:pp.dm]=np.c_[dt[:,0],km[:,2:pp.dm+1]]
            se[self.N:,:pp.dm]=np.c_[dt[:,1],km[:,pp.dm+1:]]
        else:se=None
        ret=km[:,:2].copy(),np.stack([pp.k,pp.m],axis=1),se
        self.polar_cache=(key,ret)
        return ret

    def start(self,x):
        top,bot,_=self.ends(x)
        depth,ff,W,H,K,_,_,_,ww=self.pb.mer.table(x[self.pb.dm:],self.pb.steps)
        q=depth[::2]/depth[-1];base=(1/(ff*ww))[::2]
        a=(1-q[:,None])*np.log(top[None,:,0]/base[0])+q[:,None]*np.log(bot[None,:,0]/base[-1])
        k=base[:,None]*np.exp(a);m=(1-q[:,None])*top[None,:,1]+q[:,None]*bot[None,:,1]
        return np.r_[np.stack([np.log(k[1:-1]),m[1:-1]],axis=1).ravel(),x]

    def evaluate(self,u,der=False,independent=False,world=False):
        p=self.pb;x=u[self.nt:];v=x[p.dm:]
        depth,f,W,H,K,dW,dH,dK,w=p.mer.table(v,p.steps)
        top,bot,se=self.ends(x,der)
        interior=u[:self.nt].reshape(self.Nt-2,2,self.N)
        k=np.vstack([top[:,0],np.exp(interior[:,0,:]),bot[:,0]])
        m=np.vstack([top[:,1],interior[:,1,:],bot[:,1]])
        if k.min()<.00015 or k.max()>2.5 or abs(m).max()>2.5:raise ArithmeticError('positive principal-entry chart left')
        D=self.high if independent else self.D
        dt=np.diff(depth[::2]);n=(K[::2,None]+m*m)/k
        def rhs(k,m,i):
            nn=(K[i]+m*m)/k
            return np.array([W[i]*(D@m)+H[i]*(nn-k),W[i]*(D@nn)-2*H[i]*m])
        # Midpoint rule in the actual physical k,m variables. High-order
        # validation independently uses every spectral Fourier derivative.
        state=np.stack([k,m],axis=1)
        km=(k[1:]+k[:-1])/2;mm=(m[1:]+m[:-1])/2;nm=(K[1::2,None]+mm*mm)/km
        slopes=np.stack([W[1::2,None]*(D@mm.T).T+H[1::2,None]*(nm-km),
                         W[1::2,None]*(D@nm.T).T-2*H[1::2,None]*mm],axis=1)
        dif=(state[1:]-state[:-1])/dt[:,None,None]-slopes
        # Use the complete symmetric eigenvalue excess in both signs.
        delta=np.hypot(k-n,2*m)
        lens=np.sqrt(dt/depth[-1]/self.N)
        reg=self.r*(np.abs(k+n)+delta)/2
        wcur=.3/np.sqrt(k.size)
        vals=np.r_[(lens[:,None,None]*dif).ravel(),wcur*np.maximum(reg-.9998,0).ravel()]
        info=dict(max_codazzi=np.abs(dif).max(axis=(0,2)).tolist(),weighted_norm=float(np.linalg.norm(vals)),
                  endpoint_k_range=[float(k[-1].min()),float(k[-1].max())],endpoint_m_peak=float(abs(m[-1]).max()),
                  focal=float(reg.max()),polar_MA=float(self.pb.polar.ma),min_k=float(k.min()),
                  derivative='whole spectral' if independent else 'periodic sixth-order',
                  controls=x.tolist(),radial_nodes=len(k),angular_nodes=self.N)
        if world:
            stages=[]
            for j in range(len(dt)):
                mid=np.c_[km[j],mm[j]]
                stages.append([state[j].T,mid,mid,state[j+1].T])
            return (depth,f,W,H,K,w,stages,state[-1].T),info
        if not der:return vals,info
        blocks=[];outer=np.zeros((dif.size+reg.size,self.nv))
        row=[];col=[];data=[]
        def insert(sp,rr,cc):
            b=sp.tocoo()
            row.extend(rr+b.row);col.extend(cc+b.col);data.extend(b.data)
        for j in range(len(dt)):
            i=2*j+1;z=km[j];m0=mm[j];nn=nm[j];Z=-nn/z;M=2*m0/z
            BV=bmat([[diags(H[i]*(Z-1)),W[i]*D+diags(H[i]*M)],
                     [W[i]*D@diags(Z),W[i]*D@diags(M)-2*H[i]*self.I]],format='csr')
            ll=lens[j];r0=2*self.N*j
            for sgn,nd in [(-1,j),(1,j+1)]:
                b=ll*(sgn/dt[j]*eye(2*self.N,format='csr')-.5*BV)
                if nd==0:outer[r0:r0+2*self.N]+=b@se
                elif nd<self.Nt-1:insert(b@diags(np.r_[k[nd],np.ones(self.N)]),r0,2*self.N*(nd-1))
            dn=dK[i][None,:]/z[:,None]
            outer[r0:r0+self.N,p.dm:]-=ll*((D@m0)[:,None]*dW[i]+(nn-z)[:,None]*dH[i]+H[i]*dn)
            outer[r0+self.N:r0+2*self.N,p.dm:]-=ll*((D@nn)[:,None]*dW[i]+W[i]*(D@dn)-2*m0[:,None]*dH[i])
        for j in range(self.Nt):
            a=dif.size+j*self.N;k0=k[j];m0=m[j];nn=n[j];gap=np.maximum(delta[j],1e-14)
            sign=np.sign(k0+nn);active=self.r*wcur/2*(reg[j]>.9998)
            gk=active*(sign+(k0-nn)/gap);gn=active*(sign-(k0-nn)/gap)
            gm=active*4*m0/gap
            dk=gk-gn*nn/k0;dm=gm+gn*2*m0/k0
            b=hstack([diags(dk),diags(dm)],format='csr')
            if j==0:outer[a:a+self.N]+=b@se
            elif j<self.Nt-1:insert(b@diags(np.r_[k0,np.ones(self.N)]),a,2*self.N*(j-1))
            outer[a:a+self.N,p.dm:]+=gn[:,None]/k0[:,None]*dK[2*j]
        sparse=coo_matrix((data,(row,col)),shape=(len(vals),self.nt)).tocsr()
        return vals,hstack([sparse,csr_matrix(outer)],format='csr'),info

class BudgetMeridian(Meridian):
    """One free radial law with the true polar and genuine shoulder end jets."""
    def __init__(self,mat,description,knots):
        from scipy.interpolate import BSpline,make_interp_spline
        a,R,D=(float(x) for x in description)
        self.a=a;self.R=R;self.B=2*a*(1-a*a)/R;self.D=D;self.V=D
        h0=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
        h1=mat['fd']/np.sqrt(1-mat['fd']**2)
        K0=self.B**2/(1-a*a)**4
        fpp0=-K0*R*(1+h0*h0)**2;fpp1=-mat['K']*mat['f']*(1+h1*h1)**2
        pp=np.zeros(6);pp[:3]=[R,D*h0,.5*D*D*fpp0]
        X=mat['f']-pp.sum();Y=D*h1-pp[1]-2*pp[2];Z=D*D*fpp1-2*pp[2]
        pp[3:]=[10*X-4*Y+.5*Z,-15*X+7*Y-Z,6*X-3*Y+.5*Z]
        s=np.linspace(0,1,knots)
        fit=make_interp_spline(s,np.polynomial.polynomial.polyval(s,pp),k=5,
              bc_type=([(1,D*h0),(2,D*D*fpp0)],[(1,D*h1),(2,D*D*fpp1)]))
        self.spline=fit;self.count=len(fit.c)-6
        self.basis=BSpline(fit.t,np.eye(len(fit.c))[:,3:-3],5,axis=0)


def heat_correction(pb,fields,x):
    from scipy.interpolate import BPoly,PchipInterpolator
    from scipy.signal import resample
    p=pb.polar;mer=pb.mer;ll=fields['knots'];pos=fields['world_position']
    vel=fields['world_velocity'];acc=fields['world_acceleration']
    N=len(pb.mat['X']);M=2*N;f0=pb.mat['f']
    to=lambda a,n:resample(a,n,axis=-2)
    a=pb.mat['X']-to(pos[-1],N)
    b=to(vel[-1],N)-pb.mat['V']
    c=-pb.mat['n'][:,None]*pb.mat['N']-to(acc[-1],N)
    data=[np.fft.rfft(to(v,M),axis=0) for v in (a,b,c)]
    ax,bx,cx=data;freq=np.arange(M//2+1)[:,None];xi=freq/f0
    def transform(v,order=0):
        xx=v*(1j*freq)**order
        if order%2:xx[-1]=0
        return np.fft.irfft(xx,n=M,axis=0)
    cross_spline=BPoly.from_derivatives(ll,[[u,v,w] for u,v,w in zip(pos,vel,acc)])
    nodes=mer.table(x[pb.dm:],pb.steps)
    dd=nodes[0][::2];start=len(ll)-len(dd);la=ll[start]
    inverse=PchipInterpolator(ll[start:],dd)
    results={}
    maxnorm=lambda v:float(np.linalg.norm(v,axis=-1).max())
    for width in np.unique(np.minimum(np.array([.32,.64,1.05]),ll[-1]-la)):
        dt=ll[-1]-ll;grid=np.unique(np.r_[ll,(ll[1:]+ll[:-1])/2,ll[-1]-np.geomspace(.00005,width,54),ll[-1]-width])
        top=0.;peak=0.;rank=np.inf;extent=0.;worst=None
        for station in grid[(grid>0)&(grid<=ll[-1])]:
            y=ll[-1]-station
            if station<=la:
                rr=mer.a*station/la
                for j in range(5):rr-=(2/mer.B*(rr-rr**3/3)-station)/(2/mer.B*(1-rr**2))
                f=2/mer.B*(1-rr**2)*rr
            else:
                xx=inverse(station)/mer.D
                f=mer.spline(xx)+mer.basis(xx)@x[pb.dm:]
            raw=[np.fft.rfft(to(cross_spline(station,i),M),axis=0) for i in range(3)]
            if y<=width:
                v=y/width;ch=1-10*v**3+15*v**4-6*v**5
                cp=(-30*v**2+60*v**3-30*v**4)/width
                cpp=(-60*v+180*v**2-120*v**3)/width**2
                g=np.exp(-.5*(xi*y)**2);gp=-y*xi**2*g;gpp=(y*y*xi**4-xi**2)*g
                e2=cx+xi**2*ax;s0=ax+y*bx+.5*y*y*e2;s1=bx+y*e2
                g0=g*s0;g1=gp*s0+g*s1;g2=gpp*s0+2*gp*s1+g*e2
                raw[0]+=ch*g0;raw[1]-=cp*g0+ch*g1;raw[2]+=cpp*g0+2*cp*g1+ch*g2
            Y=transform(raw[0]);Yt=transform(raw[0],1)/f;Yu=transform(raw[1])
            nn=np.cross(Yt,Yu);area=np.linalg.norm(nn,axis=1);nn/=np.maximum(area[:,None],1e-80)
            dot=lambda a,b:np.einsum('ni,ni->n',a,b)
            g=np.stack([dot(Yt,Yt),dot(Yt,Yu),dot(Yt,Yu),dot(Yu,Yu)],axis=-1).reshape(M,2,2)
            mix=dot(nn,transform(raw[1],1)/f)
            ii=np.stack([dot(nn,transform(raw[0],2)/f**2),mix,mix,dot(nn,transform(raw[2]))],axis=-1).reshape(M,2,2)
            iv=np.linalg.inv(np.linalg.cholesky(g));kk=np.linalg.eigvalsh(iv@ii@iv.transpose(0,2,1))
            em=abs(np.linalg.eigvalsh(g)-1).max()
            if em>top:top=float(em);worst=float(station)
            peak=max(peak,float(abs(kk).max()));rank=min(rank,float(area.min()));extent=max(extent,2*maxnorm(Y))
        A=maxnorm(a)/width**2+maxnorm(transform(ax,1)/f0)/width+maxnorm(transform(ax,2)/f0**2)
        A+=maxnorm(b)/width+maxnorm(transform(bx,1)/f0)+maxnorm(c)
        results[str(width)]=dict(angular_samples=M,radial_samples=len(grid)-1,gram=top,worst_intrinsic_radius=worst,
                                 focal=pb.rad*peak,minimum_rank=rank,centered_diameter_upper_sample=extent,
                                 continuous_bound_input_sample=A)
    return results


def refined(ap,u):
    from scipy.interpolate import CubicSpline
    from scipy.signal import resample
    pb=ap.pb;x=u[ap.nt:];top,bot,_=ap.ends(x)
    mid=u[:ap.nt].reshape(ap.Nt-2,2,ap.N)
    logk=np.vstack([np.log(top[:,0]),mid[:,0],np.log(bot[:,0])]);m=np.vstack([top[:,1],mid[:,1],bot[:,1]])
    d=pb.mer.table(x[pb.dm:],pb.steps)[0][::2]
    sf=CubicSpline(d,np.stack([logk,m],axis=1),axis=0)
    t=(d[:-1,None]+np.diff(d)[:,None]*np.array([.2113248654,.5,.7886751346])).ravel()
    upd=resample(sf(t),2*ap.N,axis=2);updt=resample(sf(t,1),2*ap.N,axis=2)
    k=np.exp(upd[:,0]);m=upd[:,1];kd=updt[:,0]*k;md=updt[:,1]
    mer=pb.mer;xf=t/mer.D;v=x[pb.dm:]
    f,h,fpp=[(mer.spline(xf,nu=j)+mer.basis(xf,nu=j)@v)/mer.D**j for j in range(3)]
    w=np.hypot(1,h);K=-fpp/(f*w**4)
    G=derivative(2*ap.N,True);n=(K[:,None]+m*m)/k
    e=kd-(w/f)[:,None]*(G@m.T).T-(h/f)[:,None]*(n-k)
    e2=md-(w/f)[:,None]*(G@n.T).T+2*(h/f)[:,None]*m
    peak=ap.r*(abs(k+n)+np.hypot(k-n,2*m))/2
    return dict(radial_gauss_stations=len(t),angular_nodes=2*ap.N,min_k=float(k.min()),
                true_spline_codazzi=[float(abs(y).max()) for y in (e,e2)],
                true_spline_rms=[float(np.sqrt(np.mean(y*y))) for y in (e,e2)],max_focal=float(peak.max()))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('cfg');parser.add_argument('parent');parser.add_argument('out',type=Path);parser.add_argument('case',type=int)
    arg=parser.parse_args();cfg=json.loads(Path(arg.cfg).read_text());case=cfg['cases'][arg.case]
    arg.out.mkdir(parents=True,exist_ok=True);saved=Path(arg.parent)/f'case-{arg.case}'/'summary.json'
    yy=json.loads(saved.read_text()) if saved.is_file() else []
    if not any('parameters' in z for z in yy) and not cfg.get('allow_missing_scientific_initializer',False):
        raise RuntimeError('fixed predecessor absent; check whether it completed its actual IVP')
    ft=np.load(cfg['shoulders'][-1]);mat=shoulder(ft,cfg['depth']);mer=(BudgetMeridian(mat,case['budget_meridian'],case['knots']) if 'budget_meridian' in case else Meridian(cfg,mat,case['length'],case['knots']))
    history=[];last=None
    for level,(N,mode,order,steps,iters) in enumerate(case['collocation_grids']):
        pb=Problem(mer,mat,N,mode,order,steps,cfg['r']);ap=AnnularProblem(pb)
        x=np.zeros(ap.nv);x[0]=case['start']
        if last is None:
            zz=[y for y in yy if 'parameters' in y]
            if zz:
                item=zz[-1];params=np.asarray(item['parameters']);od=len(params)-pb.nr
                x[:min(od,pb.dm)]=params[:min(od,pb.dm)]
                if 'budget_meridian' not in case:
                    x[-pb.nr:]=params[-pb.nr:]
            u=ap.start(x)
        else:
            old,z=last;op=old.pb;px=z[old.nt:]
            x[:min(op.dm,pb.dm)]=px[:min(op.dm,pb.dm)];x[pb.dm:]=px[op.dm:]
            vt,ve,_=old.ends(px);rot=z[:old.nt].reshape(old.Nt-2,2,old.N)
            node=np.concatenate([np.stack([np.log(vt[:,0]),vt[:,1]])[None],rot,np.stack([np.log(ve[:,0]),ve[:,1]])[None]])
            from scipy.signal import resample
            from scipy.interpolate import CubicSpline
            d0=op.mer.table(px[op.dm:],op.steps)[0][::2];d=mer.table(x[pb.dm:],pb.steps)[0][::2]
            newer=resample(CubicSpline(d0,node,axis=0)(d[1:-1]),N,axis=2)
            u=np.r_[newer.ravel(),x]
        freqs=np.fft.rfft(np.stack([mat['k'],mat['m']]),axis=1)
        freqs[:,:mode+1]=0
        tail=np.fft.irfft(freqs,n=len(mat['k']),axis=1)
        print('UNAVOIDABLE_BANDLIMITED_IVP_RMS',mode,np.sqrt(np.mean(tail**2,axis=1)).tolist(),flush=True)
        def write(it,u,info):
            item=dict(level=level,it=it,**info);history.append(item)
            (arg.out/'summary.json').write_text(json.dumps(history,indent=2))
            np.savez_compressed(arg.out/f'two-boundary-Codazzi-state-{level}.npz',unknowns=u,
                                angle_nodes=N,radial_nodes=ap.Nt,control_count=ap.nv,target_k=mat['k'],target_m=mat['m'],
                                physical_depth=mer.table(u[ap.nt+pb.dm:],pb.steps)[0][::2])
            print('BOTH_TRUE_BOUNDARIES_PAID',json.dumps(item),flush=True)
        vals,jac,info=ap.evaluate(u,der=True)
        rng=np.random.default_rng(419+level)
        direction=rng.normal(size=len(u));direction[:ap.nt]*=.18;direction[ap.nt:]*=.006
        lin=jac@direction;errors=[]
        for ep in [2e-5,6e-6]:
            vp,_=ap.evaluate(u+ep*direction);vm,_=ap.evaluate(u-ep*direction)
            actual=(vp-vm)/(2*ep);errors.append(float(np.linalg.norm(actual-lin)/max(1.,np.linalg.norm(actual))))
        info['joint_FD']=errors;write('initial',u,info)
        if min(errors)>.002:raise ArithmeticError('complete two-ended Jacobian audit')
        for it in range(iters):
            vals,J,info=ap.evaluate(u,der=True)
            sc=np.maximum(np.sqrt(np.asarray(J.power(2).sum(axis=0)).ravel()),1e-6)
            Z=J@diags(1/sc)
            result=lsmr(Z,-vals,damp=.0025,atol=2e-6,btol=2e-6,maxiter=450)
            du=result[0]/sc
            xx=du[:ap.nt].reshape(ap.Nt-2,2,N)
            bound=max(1.,abs(xx[:,0]).max()/.75,abs(xx[:,1]).max()/.15,abs(du[ap.nt])/.06,
                      abs(du[ap.nt+1:ap.nt+pb.dm]).max()/.035,abs(du[ap.nt+pb.dm:]).max()/.13)
            du/=bound;accepted=False
            for fac in [1,.5,.25,.125,.0625,.03125,.015625]:
                us=u+fac*du
                try:new,ii=ap.evaluate(us)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                if np.linalg.norm(new)<np.linalg.norm(vals)*(1-2e-7):
                    u=us;ii['factor']=fac;ii['lsmr']=[int(result[1]),int(result[2])]
                    write(it,u,ii);accepted=True;break
            if not accepted:break
        jj,info=ap.evaluate(u,independent=True)
        rec,oldinfo=ap.evaluate(u,independent=True,world=True)
        report,fields=actual_world(pb,u[ap.nt:],rec)
        info.update(world=report,refined=refined(ap,u),full_angular_heat_splice=heat_correction(pb,fields,u[ap.nt:]))
        write('world',u,info)
        np.savez_compressed(arg.out/f'complete-two-boundary-physical-disk-{level}.npz',**fields)
        last=ap,u


if __name__=='__main__':main()
