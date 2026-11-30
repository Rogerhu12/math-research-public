"""Evaluate two directed ball gaps by true two-jet integrals along a genuinely short moving material segment."""
from contextlib import contextmanager
from functools import lru_cache
from unittest.mock import patch
import numpy as np
from r851_native_paid_book import aid
from r895_whole_right_strip_and_two_shoulder_physical_rows import shape_columns,phase_weight
import r917_whole_four_grid_and_positive_phase_observations as observer


@lru_cache(maxsize=4)
def nodes(n):
    x,w=np.polynomial.legendre.leggauss(n);return (x+1)/2,w/2


def segment(args,t,phi,state,i,j,n,source_field):
    book,model,port,q,a,b,k,sc,unused_t,unused_p,cols,level,phase=args
    labels=state['mesh'][3]
    if labels[i]!=1 or labels[j]!=1:return None
    start=int(np.flatnonzero(labels==1)[0]);ir,ip=divmod(i-start,len(phi));jr,jp=divmod(j-start,len(phi))
    dt=float(t[jr]-t[ir]);dp=float(phi[jp]-phi[ip]);dp=float(np.arctan2(np.sin(dp),np.cos(dp))) if jp!=ip else 0.
    h=max(abs(dt),abs(dp))
    if not 0<h<=1.e-6:return None
    vr,vp=dt/h,dp/h;x,w=nodes(n);x=np.r_[0.,x]
    rr,ri=np.unique(t[ir]+dt*x,return_inverse=True);angle,pi=np.unique(np.mod(phi[ip]-phase+dp*x,2*np.pi),return_inverse=True)
    actual=source_field(book,model,port,q,a,b,k,sc,rr,angle,cols,level,phase)
    Y=actual['body'][:,ri,pi];dY=shape_columns(actual['direction'],cols,len(q)-10,phase_weight(phase))[:,ri,pi]
    c=np.cross(Y[1,0],Y[2,0]);length=np.linalg.norm(c)
    if length<=1.e-14:raise ArithmeticError('nonregular moving source on a true short segment')
    normal=c/length;ddc=np.cross(dY[1,0].T,Y[2,0]).T+np.cross(Y[1,0],dY[2,0].T).T
    dn=(ddc-normal[:,None]*(normal@ddc)[None,:])/length
    u=vr*Y[1,0]+vp*Y[2,0];du=vr*dY[1,0]+vp*dY[2,0]
    A=vr*vr*Y[3,1:]+2*vr*vp*Y[4,1:]+vp*vp*Y[5,1:]
    dA=vr*vr*dY[3,1:]+2*vr*vp*dY[4,1:]+vp*vp*dY[5,1:]
    weighted=w*(1-x[1:]);acc=weighted@A;da=np.einsum('i,icd->cd',weighted,dA)
    chord=u+h*acc;dc=du+h*da
    return dict(h=h,radial=[float(t[ir]).hex(),float(t[jr]).hex()],angle=[float(phi[ip]).hex(),float(phi[jp]).hex()],
                norm2=float(chord@chord),projection=float(normal@acc),d_norm2=2*chord@dc,d_projection=acc@dn+normal@da,
                normalized_velocity2=float(u@u),gauss_nodes=n)


@contextmanager
def stable_segments(records):
    original_field=observer.field;original_tags=observer.selected_geometry;original_rows=observer.physical_rows
    current=[None]
    def field(*args):
        out=original_field(*args);current[0]=args;return out
    def evaluate(state,t,p,i,j,n):
        if current[0] is None:return None
        return segment(current[0],t,p,state,i,j,n,original_field)
    def event(r,sg,tau):
        return dict(radial=r['radial'],angle=r['angle'],h=r['h'],order=r['gauss_nodes'],
             gap_over_h_squared=r['norm2']-2*tau*sg*r['projection'],
             squared_speed_of_integrated_chord=r['norm2'],normal_projection_over_h_squared=r['projection'],
             continuous_segment_enclosed=False)
    def tags(state,t,p,six,order):
        out=[]
        for row in original_tags(state,t,p,six,order):
            if row[0]=='signed_ball_gap':
                _,i,j,sg,scale=row
                if scale==float(state['key'][-2])**2 and state['mesh'][3][i]==state['mesh'][3][j]==1:
                    a=evaluate(state,t,p,i,j,8)
                    if a is not None:
                        b=evaluate(state,t,p,i,j,16);tau=float(state['key'][-2])
                        records.append(dict(vertices=[int(i),int(j)],sign=sg,left=event(a,sg,tau),right=event(b,sg,tau)))
                        out.append(['true_short_segment_gap',i,j,sg,max(b['normalized_velocity2'],1.e-30)]);continue
            out.append(row)
        return out
    def rows(state,t,p,six,direction,tags,order,tau):
        inherited=[v for v in tags if v[0]!='true_short_segment_gap']
        val,J=original_rows(state,t,p,six,direction,inherited,order,tau)
        for kind,i,j,sg,scale in (x for x in tags if x[0]=='true_short_segment_gap'):
            r=evaluate(state,t,p,i,j,16)
            if r is None:raise ArithmeticError('a frozen short material segment changed its registered address')
            z=(2*tau*sg*r['projection']-.985*r['norm2'])/scale
            dz=(2*tau*sg*r['d_projection']-.985*r['d_norm2'])/scale
            val=np.r_[val,np.logaddexp(0.,24*z)/24];J=np.vstack((J,dz/(1+np.exp(-np.clip(24*z,-700,700)))))
        return val,J
    with patch.object(observer,'field',field),patch.object(observer,'selected_geometry',tags),patch.object(observer,'physical_rows',rows):
        yield
