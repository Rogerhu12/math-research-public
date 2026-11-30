"""Select actual polar and outer Cartesian changes using the original labeled physical observations."""
from fractions import Fraction
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog

from r859_material_two_jets_with_variations import variable
from r938_two_buffered_spaces_without_the_retired_R924_reference import EXTENSION,RING_END,DEN
from r938_postregistered_cartesian_fields_on_both_complete_bridges import M,SIZE,SIX,basis,limits
from r938_invertible_polar_first_bridge_on_both_open_Enneper_collars import NCTRL
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import dataset
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack

COUNT=NCTRL+24


def outer_modes(phi):
    """Eight radial cubic elements, each with three physical Cartesian directions."""
    idx=np.arange(1,5)
    v=np.ones(9);v[1::2]=2*(1-idx/5)*np.cos(idx*phi);v[2::2]=2*(1-idx/5)*np.sin(idx*phi)
    v/=5
    return np.kron(np.kron(np.eye(8),v[:,None]),np.eye(3))


def second_coefficients(t,p,port,outer):
    s=port.clock.at(variable(np.asarray(t)[:,None],(1,0,0)))
    x=s.value[:,0]-float(RING_END);l,r=limits(1)
    active=(x>l)&(x<r);ix=np.flatnonzero(active)
    out=np.zeros((6,len(t),len(p),3,24))
    if not len(ix):return out
    m=np.broadcast_to(s.at(1,0),s.value.shape)[ix,:,None]
    mt=np.broadcast_to(s.at(2,0),s.value.shape)[ix,:,None]
    arr=[basis(x[ix],p,1,i,j) for i,j in SIX]
    arr=(arr[0],m*arr[1],arr[2],m*m*arr[3]+mt*arr[1],m*arr[4],arr[5])
    mode=outer.reshape(M,3,24)
    for k,v in enumerate(arr):out[k,ix]=np.einsum('ijb,bcn->ijcn',v,mode)
    return out


def proposals(port,z,source,cfg,tau):
    q,a,_=unpack(z);value=port.split(q)[-1]
    samples=[dataset(port,z,grid,arm) for grid in (0,1) for arm in (0,1)]
    worst=None
    for g in samples:
        if g['arm']!=1:continue
        err=np.linalg.eigvalsh(g['A'].transpose(0,2,1)@g['A'])-1
        ix=np.unravel_index(np.argmax(abs(err)),err.shape)
        row=int(ix[0]);p=g['p'][row%len(g['p'])]
        v=float(abs(err[ix]))
        if worst is None or v>worst[0]:worst=(v,p)
    outer=outer_modes(worst[1])
    def columns(t,p):
        return np.concatenate((port.polar_jac(t,p,a,value),second_coefficients(t,p,port,outer)),axis=-1)
    groups={key:[] for key in ('Gram','curvature','ball','rank')}
    critical={};seen=set()
    def take(kind,r,J,label):
        if not np.isfinite(r) or not np.isfinite(J).all():raise ValueError('nonfinite '+kind+' variation')
        if np.linalg.norm(J)>1.e-13:groups[kind].append((float(r),np.array(J),label))
    def curv(Y,C,label):
        _,T,V,B,U,H=Y;cross=np.cross(T,V);area=np.linalg.norm(cross)
        if area==0:raise ArithmeticError('zero tangent area at '+str(label))
        n=cross/area;dT,dV=C[1:3];dc=np.cross(dT.T,V)+np.cross(T,dV.T)
        dn=((dc-(dc@n)[:,None]*n)/area).T
        A=np.stack((T,V),axis=1);II=np.array([[n@B,n@U],[n@U,n@H]])
        ks,vec=eigh(II,A.T@A)
        for i,k in enumerate(ks):
            u,v=vec[:,i];dA=u*dT+v*dV;At=u*T+v*V
            h=u*u*B+2*u*v*U+v*v*H
            J=tau*np.sign(k)*(h@dn+n@(u*u*C[3]+2*u*v*C[4]+v*v*C[5])-2*k*(At@dA))
            take('curvature',tau*abs(k),J,label)
    for g in samples:
        arm,grid,t,p=g['arm'],g['grid'],g['t'],g['p']
        raw=port.meridians(t,p,a,value)['six']
        Y=raw.reshape(6,-1,3);A=g['A'];gram=A.transpose(0,2,1)@A
        ev,V=np.linalg.eigh(gram);eta=np.max(abs(ev-1.),axis=1)
        T,C=Y[1:3];cross=np.cross(T,C);ar=np.linalg.norm(cross,axis=1)
        if ar.min()<=0:raise ArithmeticError('zero tangent area on '+str([arm,grid]))
        nh=cross/ar[:,None];dot=lambda v,w:np.sum(v*w,axis=-1)
        l,m,h=[dot(nh,v) for v in Y[3:]];e,f,b=dot(T,T),dot(T,C),dot(C,C)
        mean=(l*b-2*m*f+h*e)/(2*ar**2);det=(l*h-m*m)/ar**2
        k=tau*(abs(mean)+np.sqrt(np.maximum(0.,mean**2-det)))
        number=cfg['active_nodes_per_tensor']
        ids=np.unique(np.r_[np.argsort(-eta)[:number],np.argsort(ev[:,0])[:number],np.argsort(-k)[:number]])
        peak=int(np.argmax(k));ir,ip=divmod(peak,len(p))
        critical[str((arm,grid))]=dict(t=float(t[ir]),phi=float(p[ip]),tau_k=float(k[peak]),
             sigma_min=float(np.sqrt(max(0.,ev[peak,0]))),peak_eta=float(eta.max()),min_area=float(ar.min()),
             worst_six=Y[:,peak].tolist())
        for i in np.unique(ids//len(p)):
            gidx=ids[ids//len(p)==i];j=gidx%len(p)
            Z=columns(t[i:i+1],p[j])[:,0]
            bounds=port.world.law.law.bound(*[Fraction.from_float(float(t[i]))]*2)
            m,D=[(v.lo+v.hi)/(2*DEN) for v in bounds]
            for loc,hidx in enumerate(gidx):
                label=[arm,grid,float(t[i]),float(p[j[loc]])];coef=Z[:,loc]
                curv(Y[:,hidx],coef,label)
                for sense in (0,1):
                    v=V[hidx,:,sense];b=A[hidx]@v
                    dB=v[0]*coef[1]/m+v[1]*coef[2]/D;grad=2*b@dB
                    ev0=ev[hidx,sense]
                    take('Gram',abs(ev0-1.),np.sign(ev0-1.)*grad,label)
                    if sense==0:
                        sigma=np.sqrt(max(ev0,1.e-30))
                        # Reciprocal stretch is dimensionless and charges approach to singularity.
                        take('rank',1/sigma,-grad/(2*sigma**3),label)
    def mark_col(mark):
        if mark['piece']!=1:return np.zeros((6,3,COUNT))
        key=(mark['material_time'],mark['material_phi'])
        if key not in mark_cache:mark_cache[key]=columns([key[0]],[key[1]])[:,0,0]
        return mark_cache[key]
    mark_cache={}
    for row in source:
        phase=row['phase'];cs,sn=np.cos(phase),np.sin(phase)
        R=np.array([[cs,-sn,0],[sn,cs,0],[0,0,1]])
        for mark in row['curvatures']:
            if mark['piece']==1:
                key=(mark['material_time'],mark['material_phi'])
                if key not in seen:curv(np.asarray(mark['raw_six']),mark_col(mark),['whole',*key]);seen.add(key)
        for rec in row['ordered_balls']:
            i,j=rec['source'],rec['target'];sg=rec['sign'];ratio=rec['ratio']
            dc=R@(mark_col(j)[0]-mark_col(i)[0])
            chord=np.asarray(j['xyz'])-np.asarray(i['xyz']);dd=chord@chord;n=np.array(i['normal'])
            if dd<=0:continue  # the original coincidence observer handles these exact material labels
            dn=np.zeros((3,COUNT))
            if i['piece']==1:
                _,T,C,*_=np.asarray(i['raw_six']);A=mark_col(i);w=np.cross(T,C);area=np.linalg.norm(w)
                nn=w/area;dw=np.cross(A[1].T,C)+np.cross(T,A[2].T)
                dn=np.sign(n@(R@nn))*R@((dw-(dw@nn)[:,None]*nn)/area).T
            grad=(2*sg*tau*(n@dc+chord@dn)-2*ratio*(chord@dc))/dd
            take('ball',ratio,grad,[i['native_address'],j['native_address']])
    sizes={name:max([r for r,_,_ in rows]+[1.]) for name,rows in groups.items()}
    axes=[];report=[]
    for weights in cfg['merit_profiles']:
        A=[];rhs=[]
        for j,(name,rows) in enumerate(groups.items()):
            weight=weights[j];ref=sizes[name]
            for r,g,_ in rows:
                A.append(np.r_[weight*g/ref,-1.]);rhs.append(-weight*r/ref)
        bounds=[(-v,v) for v in ([cfg['polar_trust']]*20+[cfg['height_trust']]*10+[cfg['height_blend_trust']]+[cfg['outer_trust']]*24)]
        blend=float(port.polar[-1]);bounds[30]=(max(bounds[30][0],-blend),min(bounds[30][1],1.-blend))
        # Eliminate arbitrary null-space motion through a secondary minimum-L1 solve on the optimal face.
        lp=linprog(np.r_[np.zeros(COUNT),1.],A_ub=A,b_ub=rhs,bounds=bounds+[(0.,None)],method='highs')
        if not lp.success:
            report.append(dict(weights=weights,issue=lp.message));continue
        Q=np.concatenate((np.asarray(A)[:,:COUNT],np.zeros((len(A),COUNT))),axis=1);I=np.eye(COUNT)
        opt=linprog(np.r_[np.zeros(COUNT),np.ones(COUNT)],A_ub=np.vstack((Q,np.c_[I,-I],np.c_[-I,-I])),
           b_ub=np.r_[np.asarray(rhs)+lp.fun+1.e-6,np.zeros(2*COUNT)],bounds=bounds+[(0.,None)]*COUNT,method='highs')
        d=(opt.x[:COUNT] if opt.success else lp.x[:COUNT]).copy()
        report.append(dict(weights=weights,linear_bound=float(lp.fun),secondary=opt.success,moved=float(abs(d).max())))
        if np.isfinite(d).all() and np.max(abs(d))>1.e-9:axes.append(dict(d=d.tolist(),weights=weights))
    return dict(axes=axes,models=report,reference=sizes,directional_counts={k:len(v) for k,v in groups.items()},
                outer_azimuth=float(worst[1]),additional_outer_coefficients=outer.tolist(),critical=critical)
