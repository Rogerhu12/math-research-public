"""Time-local physical Fourier shears and the two ordered moments of a short chord."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r938_three_true_principal_directions_for_the_returned_translating_sphere import dyadic_frame
from r938_local_normal_compression_of_the_translating_sphere_and_its_two_short_chord_moments import temporal

def frequency_frame(mesh,packet,row,kind,net,visit,cfg):
    Y,N,G,axes,eigen=packet[:5]
    label=(row['gram_peak'][0],row['curvature'][1],row['balls'][1])[kind]
    i=mesh.labels.index(tuple(label)); T=Y[i,1:3]
    frame=dyadic_frame(T[0],T[1],N[i])
    if kind==0:
        # Use the most distorted material direction to choose a physical shear axis.
        j=int(np.argmax(abs(eigen[i]-1.)))
        u=axes[i,:,j]@T
        u=u/np.linalg.norm(u)
        axis=(u+N[i])/np.sqrt(2.)
        v=np.cross(N[i],u)
        frame=dyadic_frame(v,np.cross(axis,v),axis)
    elif visit%4==3:
        # A tilted normal allows simultaneous first- and second-form correction.
        v=frame[0]+frame[2];v/=np.linalg.norm(v)
        frame=dyadic_frame(frame[1],np.cross(v,frame[1]),v)
    t=float(row['time'])
    if not 0.<t<=1.:return None
    width=cfg['wave_time_widths'][visit%len(cfg['wave_time_widths'])]
    if t<1.:width=min(width,.95*t,.95*(1.-t))
    else:width=min(width,.9)
    return dict(phase=t,time_radius=width,source_label=list(label),source_kind=kind,source_net=net,
        frame=frame.tolist(),center=Y[i,0].tolist(),frequencies=cfg['wave_frequencies'])

def phi(z):
    first=np.empty_like(z);second=np.empty_like(z)
    small=abs(z)<.06
    v=z[~small]
    first[~small]=np.expm1(v)/v;second[~small]=(first[~small]-1.)/v
    # Both entire functions share the same argument, with the exact limits 1 and 1/2.
    u=z[small]
    for a,offset in ((first,1),(second,2)):
        term=np.full_like(u,1. if offset==1 else .5)
        total=term.copy()
        for j in range(1,13):
            term=term*u/(j+offset);total+=term
        a[small]=total
    return first,second

def real_modes(values):
    return np.concatenate((values.real,values.imag),axis=-1)

def wave_tables(mesh,Y,moments,desc):
    frame=np.asarray(desc['frame'])
    # Integer combinations of dyadic frame rows are exactly perpendicular
    # to the stored dyadic displacement direction in the underlying real map.
    k=np.asarray(desc['frequencies'])@frame[:2]; C=np.asarray(desc['center'])
    phase=(Y[:,0]-C)@k.T;E=np.exp(1j*phase)
    X=Y[:,1:]@k.T;T=X[:,:2]
    J=np.concatenate((E[:,None],1j*E[:,None]*T,
        E[:,None]*(1j*X[:,2:]-T[:,[0,0,1]]*T[:,[0,1,1]])),axis=1)
    eps=E[mesh.short.starts];eq=E[mesh.short.ends]
    length=np.asarray([e[-1] for e in mesh.short.edges])[:,None]
    BM=[]
    for m in moments:
        U,F,B=np.moveaxis(m@k.T,1,0)
        first,second=phi(1j*length*U)
        a=eps*(1j*U)*first
        f=eps*(1j*F-U*U*second)
        b=eq*(1j*B)-eps*(U*U)*(first-second)
        BM.append(real_modes(np.stack((a,f,b),axis=1)))
    return real_modes(J),BM,frame[2]

def change(t,val,tables,desc):
    w=temporal(t,desc)
    if not w:return val
    Y,moments=val;B,BM,axis=tables;c=w*np.asarray(desc['coefficients'])
    return Y+(B@c)[...,None]*axis,[m+(b@c)[...,None]*axis for m,b in zip(moments,BM,strict=True)]

def strict_ends(parent,retained):
    # The initial endpoint is pointwise fixed. On the terminal surface each
    # Fourier mode has absolute value at most one and the dyadic axis length <1.
    e=sum((sum(abs(Fraction(float(x))) for x in z['coefficients']) for z in retained if z['phase']==1.),Fraction(0))
    D=Fraction(parent['initial_diameter_upper']);a=Fraction(parent['material_lower'])-e;b=Fraction(parent['image_lower'])-e
    return dict(terminal_displacement_upper=str(e),material_lower=str(a),image_lower=str(b),
                initial_diameter_upper=str(D),material_proved=a>=3*D/10,image_proved=b>0)

def spatial_rows(mesh,packet,moments,tables,tau,count):
    Y,n,G,direction,ev,principal,curvature,balls=packet[:8]
    B,BM,axis=tables;dual=np.linalg.solve(G,Y[:,1:3]);rows=[]
    for k in range(2):
        err=ev[:,k]-1.
        for i in np.argsort(-abs(err))[:count]:
            v=direction[i,:,k]
            grad=2.*np.sign(err[i])*((v@Y[i,1:3])@axis)*(v@B[i,1:3])
            rows.append((0,abs(err[i]),grad))
        for i in np.argsort(-abs(curvature[:,k]))[:count]:
            v=principal[i,:,k];kv=curvature[i,k]
            vv=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
            ht=vv@Y[i,3:];d2=vv@B[i,3:]-(dual[i]@ht)@B[i,1:3]
            grad=(n[i]@axis)*d2-2*kv*((v@Y[i,1:3])@axis)*(v@B[i,1:3])
            rows.append((1,tau*abs(kv),tau*np.sign(kv)*grad))
    for _,i,j,sign in balls[:count]:
        pair=mesh.short.index.get((i,j));ndi=n[i]@axis
        if pair is None:
            U=Y[j,0]-Y[i,0];U2=U@U
            if U2<=0:continue
            s=n[i]@U; gradB=B[j,0]-B[i,0]
            ds=ndi*(gradB-(dual[i]@U)@B[i,1:3])
            rows.append((2,2*tau*abs(s)/U2,(2*tau/U2)*(np.sign(s)*ds-2*abs(s)*(U@axis)*gradB/U2)))
        else:
            idx=pair[0];side=1 if int(mesh.short.starts[idx])==i else 2
            for m,bm in zip(moments,BM,strict=True):
                U,V=m[idx,0],m[idx,side];U2=U@U
                if U2<=0:continue
                s=n[i]@V
                ds=ndi*(bm[idx,side]-(dual[i]@V)@B[i,1:3])
                rows.append((2,2*tau*abs(s)/U2,(2*tau/U2)*(np.sign(s)*ds-2*abs(s)*(U@axis)*bm[idx,0]/U2)))
    return rows

def joint(rows,scales,trust,priority):
    if not rows:return None,dict(reason='no material rows in the active time interval')
    famil=np.asarray([r[0] for r in rows]);val=np.array([r[1] for r in rows])/scales[famil]
    J=np.stack([r[2] for r in rows])/scales[famil,None]
    unit=np.maximum(1.,np.max(abs(J),axis=0));J=J/unit
    m=J.shape[1];A=np.column_stack((J,-J,-np.eye(3)[famil]))
    res=linprog(np.r_[np.full(2*m,.0015),priority],A_ub=A,b_ub=-val,
        bounds=[(0.,trust)]*(2*m)+[(0.,1.3)]*3,method='highs')
    info=dict(success=bool(res.success),status=int(res.status),rows=len(rows),mode_count=m)
    if not res.success:return None,info
    d=(res.x[:m]-res.x[m:2*m])/unit
    return d,dict(info,predicted=(res.x[-3:]*scales).tolist())
