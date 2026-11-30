"""Whole-time physical contact derivatives and three groups of registered half-turn chord witnesses."""
import numpy as np
from r935_independent_cap_axes_and_full_cartesian_wings import rotation
from r935_identifiable_cap_circle_distances_for_independent_axes import point,plus,mul,neg,minus,square,turn,total
from r912_entire_displaced_and_folded_closed_shell_observations import MARKS
from r912_displaced_circular_meridian_and_folded_sheet import TOP,HARD
from fractions import Fraction as Q


def endpoints(S):
    out=[]
    for i,half in enumerate(S.parent.sides):
        data=S.basis.exact_end_data(S.q[i]);w,x,y,z=map(lambda t:Q(float(t)),data[:4]);s=w*w+x*x+y*y+z*z
        R=[[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],
           [2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],
           [2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]]
        R=[[(a/s,a/s) for a in r] for r in R];t=[point(v) for v in data[4:]]
        ang=total(half.q[:half.basis.n],half.angle_end);lift=total(half.q[half.basis.n:],half.lift_end)
        h=mul(point(1 if i==0 else -1),plus(point(TOP),lift))
        mark={}
        for mx,my,num in MARKS:
            if (num==4)!=(i==1):continue
            v=turn([point(mx),point(my),h],2,ang)
            mark[num]=[]
            for k in (0,1):
                a=[neg(v[0]),neg(v[1]),v[2]] if k else v
                mark[num].append([plus(t[j],tuple(sum(b) for b in zip(*(mul(u,xx) for u,xx in zip(row,a,strict=True)),strict=True))) for j,row in enumerate(R)])
        out.append(mark)
    obs=[]
    for num,p in out[0].items():
        def diff(k):
            return tuple(sum(b) for b in zip(*(square(minus(a,z)) for a,z in zip(p[k],out[1][4][k],strict=True)),strict=True))
        a,b=minus(diff(1),diff(0));n=2**80;a=Q((a*n).__floor__(),n);b=Q((b*n).__ceil__(),n)
        obs.append(dict(upper=num,lower=4,squared_difference_at_half_turn=[str(a),str(b)],separated=a>0 or b<0))
    return dict(mark_distances=obs,positive_delta_E_if_other_regular_joins_and_embedding=any(z['separated'] for z in obs),
                exact_for='analytic poses from the actual stored finite quaternion and translation coefficients',
                absolute_image_change_upper='5/4096 + 3e-15')


def tracked(C,i,beta,part,jac):
    if not part:return C.Y[i],(C.columns([i])[0] if jac else None)
    S=C.surface;h=S.basis.side_count;s=part-1
    X=rotation(C.original[i:i+1],np.array([0.,0.,1.]),np.asarray(beta))
    y=C.field_y[i:i+1];p=C.angle[i:i+1];q=S.q[s]
    Y=S.basis.jet(X,y,p,q)[0]
    J=None
    if jac:
        J=np.zeros((2*h,6,3));J[s*h:(s+1)*h]=S.basis.jet(X,y,p,q,True)[0]
    return Y,J


def actual_witness(C,D,dD,record,jac):
    i,j,t=record['witness_at'];sg=record['sign'];tau=.1*D
    Y,J=tracked(C,i,t,record['source_group'],jac);Z,V=tracked(C,j,t,record['target_group'],jac)
    diff=Z[0]-Y[0];W=np.cross(Y[1],Y[2]);a=np.linalg.norm(W);n=W/a
    nd=n@diff;dd=diff@diff;value=2*sg*nd/tau-dd/tau**2
    if not jac:return float(value),None
    dw=np.cross(J[:,1],Y[2])+np.cross(Y[1],J[:,2]);dn=(dw-(dw@n)[:,None]*n)/a
    delta=V[:,0]-J[:,0]
    slope=2*sg*(dn@diff+delta@n)/tau-2*delta@diff/tau**2+.1*dD*(2*dd/tau**3-2*sg*nd/tau**2)
    return float(value),slope


def selected_chords(C,P,D,dD,jac):
    n=(2*C.nr-1)*C.np;N=len(C.full['caps'][0]['six'])
    sets=[np.arange(C.np),n+np.arange(C.np),n+N+np.arange(C.np)]
    rows=[]
    for i,j in ((0,1),(0,2),(1,2)):
        I,J=sets[i],sets[j];old=C.Y[I,None,0]-C.Y[J,0];new=P.Y[I,None,0]-P.Y[J,0]
        x=np.linalg.norm(old,axis=-1);y=np.linalg.norm(new,axis=-1);diff=y-x
        u,v=np.unravel_index(np.argmax(abs(diff)),diff.shape);k,l=int(I[u]),int(J[v]);h=abs(diff[u,v])/2
        record=dict(groups=[i,j],vertices=[k,l],lengths=[float(x[u,v]),float(y[u,v])],lower=float(h),lower_over_D=float(h/D))
        slope=None
        if jac:
            if min(x[u,v],y[u,v])<=0:raise ArithmeticError('coincident selected material chord labels')
            dx=C.columns([k,l])[:,:,0];dy=P.columns([k,l])[:,:,0]
            d=.5*np.sign(diff[u,v])*((dy[0]-dy[1])@(new[u,v]/y[u,v])-(dx[0]-dx[1])@(old[u,v]/x[u,v]))
            slope=-d/(.3*D)+h*dD/(.3*D**2)
        rows.append((record,slope))
    return rows


def record_axes(C):
    S=C.surface
    centers=[];axes=[]
    for i,w in enumerate(S.parent.sides):
        R,t=S.basis.end(S.q[i]);axes.append(R[:,2]);centers.append(t+R[:,2]*(1-2*i)*(TOP+w.lift_end))
    delta=centers[0]-centers[1];k=axes[0];b=float(delta@k);a=float(np.linalg.norm(delta-b*k));r=HARD
    parallel_error=float(np.linalg.norm(k-axes[1]))
    def differential():
        out=[]
        for q in S.q:
            d=S.basis;T=d.table(q);coeff=T.c[:,: ,0,:4]
            # Bernstein convex hull on each whole radial cell. Exact for the stored binary coefficients.
            lower=None
            for k in range(coeff.shape[1]):
                a=[Q(float(z)) for z in coeff[0,k]]
                for v in coeff[:,k]:
                    l=sum((Q(float(z))*b for z,b in zip(v,a,strict=True)),Q(0))
                    lower=l if lower is None else min(lower,l)
            y=C.grid.y
            A,Ay,Ayy=[T(y,nu=j)[:,0] for j in range(3)]
            from r935_right_invariant_frame_with_free_cap_displacements import pose_jet
            R,Ry,_=pose_jet(A[:,:4],Ay[:,:4],Ayy[:,:4]);rt=R.transpose(0,2,1)
            K=rt@Ry;actual=np.column_stack((K[:,2,1],K[:,0,2],K[:,1,0],np.einsum('nij,nj->ni',rt,Ay[:,4:])))
            ideal=d.values(y)@q[:d.npose].reshape(-1,6)
            if lower<=0:raise ArithmeticError('quaternion whole-cell positive chart unproved')
            out.append(dict(exact_Bernstein_quaternion_nonvanishing=True,fixed_binary_dot_lower=str(lower),
                actual_body_velocity_discrepancy=np.max(abs(ideal-actual),axis=0).tolist(),
                whole_time_error_bound=False))
        return out
    record=S.book.unit('integrated quaternion whole-cell nonvanishing and actual mesh body rates',
                       [S.tag(),C.grid.id],differential)
    return dict(frame_read=record,cap_centers=np.asarray(centers).tolist(),unit_axes=np.asarray(axes).tolist(),radius=r,
                positive_parallel_axis_residual=parallel_error,horizontal_distance_in_upper_plane=a,
                signed_height_difference=b,parallel_circle_model=(np.hypot(a+2*r,b)-np.hypot(a-2*r,b))/2,
                parallel_model_exact_only_for_same_oriented_parallel_axes=True,
                actual_phase_zero_bounds=[C.Y[:,0].min(axis=0).tolist(),C.Y[:,0].max(axis=0).tolist()],
                source='R935 exact half-turn discrepancy of two parallel cap circles')
