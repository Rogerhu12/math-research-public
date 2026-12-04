"""True geodesic and Jacobi Cauchy fields of one measured physical annulus."""
import numpy as np


def interpolate(V,x,p):
    a=np.clip(x,0.,1.)*(V.shape[0]-1)
    i=np.minimum(a.astype(int),V.shape[0]-2);s=a-i
    b=(p%(2*np.pi))*(V.shape[1]/(2*np.pi))
    j=np.floor(b).astype(int);q=b-j
    j%=V.shape[1];h=(j+1)%V.shape[1]
    tail=(1,)*(V.ndim-2)
    s=s.reshape(s.shape+tail);q=q.reshape(q.shape+tail)
    return (1-s)*((1-q)*V[i,j]+q*V[i,h])+s*((1-q)*V[i+1,j]+q*V[i+1,h])


def trace(r,g,n,count,length,phase=0.,details=False):
    u=2*np.pi*(np.arange(n)+phase)/n
    S=np.stack([r.vz(u)*0,r.angles(u),r.vz(u),r.vp(u),
                np.full(n,float(r.source['P'])),np.full(n,float(r.source['v']))],axis=-1)
    src=np.concatenate([g['G'],g['K'][:,:,None]],axis=-1)
    ts=np.linspace(0.,length,count+1);h=length/count
    hit=np.zeros(n,int);arr=np.full(n,np.nan);turn=np.full(n,np.nan)
    hid=np.arange(n);rows=[S.copy()]; alive=[np.ones(n,bool)]
    drift=0.
    def rhs(s):
        v,w=s[:,2],s[:,3]
        c=interpolate(src,s[:,0],s[:,1])
        return np.stack([v,w,-(c[:,0]*v**2+2*c[:,2]*v*w+c[:,4]*w**2),
                         -(c[:,1]*v**2+2*c[:,3]*v*w+c[:,5]*w**2),
                         s[:,5],-c[:,6]*s[:,4]],axis=-1)
    for it in range(count):
        ind=hid[hit==0]
        if len(ind):
            old=S[ind]
            k1=rhs(old);k2=rhs(old+.5*h*k1);k3=rhs(old+.5*h*k2);k4=rhs(old+h*k3)
            new=old+h*(k1+2*k2+2*k3+k4)/6
            bad=(np.max(abs(new),axis=1)>1e3)|~np.all(np.isfinite(new),axis=1)
            new[bad]=old[bad]
            # Clip the step at the FIRST event, including a caustic before
            # the target rim. Terminal continuation is never counted as live.
            fr=np.ones(len(old));codes=np.zeros(len(old),int)
            for j,edge,direction,code in [(0,1.,1,1),(0,0.,-1,-1),(4,0.,-1,-2)]:
                change=new[:,j]-old[:,j]
                good=(direction*change>0)&(direction*(new[:,j]-edge)>=0)
                f=np.divide(edge-old[:,j],change,out=np.full(len(old),2.),where=good)
                select=good&(f>=0)&(f<=fr)
                fr[select]=f[select];codes[select]=code
            codes[bad]=-3
            new=old+fr[:,None]*(new-old)
            q0,q1,v,w=new[:,:4].T
            speed=np.sqrt(np.maximum(1e-14,interpolate(g['A'],q0,q1)*v*v+
                    2*interpolate(g['B'],q0,q1)*v*w+interpolate(g['C'],q0,q1)*w*w))
            drift=max(drift,float(np.max(abs(speed-1))))
            new[:,2:4]/=speed[:,None]
            S[ind]=new;hit[ind]=codes
            arr[ind[codes==1]]=ts[it]+h*fr[codes==1]
            t=(old[:,2]>0)&(new[:,2]<=0)&np.isnan(turn[ind])
            turn[ind[t]]=ts[it]+h*fr[t]
        rows.append(S.copy());alive.append(hit==0)
    hist=np.asarray(rows);live=np.asarray(alive)
    target=r.angles(u+np.pi/2)-np.pi/2
    vs=S[:,2,None]*interpolate(g['Xx'],S[:,0],S[:,1])+S[:,3,None]*interpolate(g['Xu'],S[:,0],S[:,1])
    aim=-r.tfun(u+np.pi/2)[:,[1,0,2]]*np.array([1.,-1.,-1.])
    de=np.arctan2(np.sin(S[:,1]-target),np.cos(S[:,1]-target))
    ve=np.linalg.norm(vs-aim,axis=1)
    good=hit==1
    result=dict(rays=n,step=float(h),reached=int(sum(good)),cached_alive=int(sum(hit==0)),
          exit_upper=int(sum(hit==-1)),caustic=int(sum(hit==-2)),numeric_failure=int(sum(hit==-3)),
          reached_lengths=[float(min(arr[good])),float(max(arr[good]))] if any(good) else None,
          reached_max_azimuth=float(np.max(abs(de[good]))) if any(good) else None,
          reached_tangent_difference=float(max(ve[good])) if any(good) else None,
          turn_count=int(sum(np.isfinite(turn))),max_relative_step_speed_drift=drift,
          complete_stations=[])
    err=[]
    for a in [.12,.32,.54,.78,1.02,1.26]:
        j=min(count,round(a/h));f=hist[j,:,4]
        if np.all(live[j]) and min(f)>0:
            emin=(max(f)**2-min(f)**2)/(max(f)**2+min(f)**2)
            result['complete_stations'].append([float(ts[j]),float(min(f)),float(max(f)),float(emin)])
        # A stopped ray carries a separate progress penalty. Its stored
        # Jacobi field does not enter a purported common latitude.
        den=max(.35,float(np.mean(f[live[j]])) if np.any(live[j]) else .35)
        err.extend(np.where(live[j],f/den-1,0))
    eq=np.r_[np.asarray(err),2*(1-S[:,0]),np.where(good,np.cos(de)-1,0),
             np.where(good,np.sin(de),0),np.where(good,ve,0),
             np.where(good,np.nan_to_num(arr)-(np.mean(arr[good]) if any(good) else 0),0)]
    data=dict(u=u,t=ts,state=hist,live=live,event=hit,arrival=arr,turn=turn,
              phi_res=de,v_res=ve) if details else None
    return result,eq,data
