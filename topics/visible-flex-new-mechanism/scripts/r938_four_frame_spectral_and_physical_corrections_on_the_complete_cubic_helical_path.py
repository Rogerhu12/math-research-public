"""Joint changes to several actual cubic time handles using four-frame material stresses and shape constraints."""
import numpy as np
from scipy.optimize import linprog
from r938_four_direction_two_time_and_alternating_material_stresses import witnesses,affine_packet,convex_defect
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bracket,parameter
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import weights,lookup

def coefficients(nodes,t):
    e,h=bracket(nodes,float(t))
    if t==nodes[-1]:h=1.
    if t==nodes[0]:h=0.
    out=np.zeros(3*(len(nodes)-1)+1);out[3*e:3*e+4]=weights(h)
    return out

def observe_packet(mesh,nodes,q,t,radius):
    mesh.select(float(t));c=lookup(nodes,q,float(t))
    row,pack=mesh.sample(np.stack((c,np.zeros_like(c))),1.,radius)
    Y=pack[0];T=Y[:,1:3];G=T@T.transpose(0,2,1)
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    J=np.linalg.inv(np.linalg.cholesky(G))
    H=Y[:,[3,4,4,5]].reshape(len(Y),2,2,3)
    S=np.einsum('nijd,nd->nij',H,n);k,v=np.linalg.eigh(J@S@J.transpose(0,2,1))
    return dict(Y=Y,G=G,n=n,k=k,v=J.transpose(0,2,1)@v,row=row,coefficient=c)

def direction(meshes,nodes,q,times,rad,trust,visit,eta):
    all_clock={t:coefficients(nodes,t) for t in times}
    allweights=np.stack(list(all_clock.values()))
    handles=np.flatnonzero(abs(allweights).max(axis=0)>1.e-6)
    handles=handles[handles!=0]
    if not len(handles):raise ArithmeticError('no movable physical cubic handle')
    timevec=lambda t:all_clock[t][handles]
    rows=[];strength=np.zeros(meshes[0].parent_n);seen=[]
    for m in meshes:
        rs={t:observe_packet(m,nodes,q,t,rad) for t in times}
        marks=witnesses(times,[rs[t]['Y'][:,1:3] for t in times],m.W,m.labels,maximum=5)
        hot=np.unique([a['site'] for a in marks])
        for r in rs.values():
            T=m.W@r['Y'][:,1:3];ev=np.linalg.eigvalsh(T@T.transpose(0,2,1))
            hot=np.unique(np.r_[hot,np.argsort(-ev[:,1])[:6],np.argsort(ev[:,0])[:4],np.argsort(-abs(r['k']).max(axis=1))[:6]])
        strength+=np.linalg.norm((m.W[hot]@m.b[hot,1:3,:m.parent_n]),axis=(0,1))
        rows.append((m,rs,marks));seen.append(marks)
    multi=meshes[0].old_spatial_count
    remaining=np.arange(multi,meshes[0].parent_n)
    space=np.unique(np.r_[np.argsort(-strength[:multi])[:10],np.roll(np.arange(multi),-7*visit)[:5],
                          remaining[np.argsort(-strength[remaining])[:10]]])
    H=len(handles);M=len(space);N=3*H*M;ns=4
    cuts=[];rights=[];dedup=set();signed=[];spectra=[];stress=[];support=[]
    def cut(g,f,kind,X):
        a=np.zeros(N+ns+1);a[:N]=g.ravel();a[N+kind]=-1.
        rhs=np.sum(g*X)-f
        key=a.tobytes()+np.float64(rhs).tobytes()
        if key not in dedup:cuts.append(a);rights.append(float(rhs));dedup.add(key)
    for m,rs,marks in rows:
        stress.extend(affine_packet(r,rs,m.b,space,timevec) for r in marks)
        lookup_id={tuple(v):j for j,v in enumerate(m.labels)}
        for t,r in rs.items():
            Y=r['Y'];T=m.W@Y[:,1:3];ev=np.linalg.eigvalsh(T@T.transpose(0,2,1))
            sites=np.unique(np.r_[np.argsort(-ev[:,1])[:9],np.argsort(ev[:,0])[:6],[rec['site'] for rec in marks]])
            spectra.append((T[sites],(m.W[sites]@m.b[sites,1:3])[:,:,space],timevec(t)))
            for i in np.argsort(-abs(r['k']).max(axis=1))[:7]:
                tangent=Y[i,1:3];gamma=Y[i,3:]@np.linalg.solve(r['G'][i],tangent).T
                b=m.b[i][:,space]; cov=b[3:]-gamma@b[1:3]
                for j in range(2):
                    v=r['v'][i,:,j];v2=np.array((v[0]**2,2*v[0]*v[1],v[1]**2))
                    k=r['k'][i,j]
                    derivative=(v2@cov)[:,None]*r['n'][i]-2*k*(v@b[1:3])[:,None]*(v@tangent)
                    for sign in (-1,1):signed.append((2,sign*rad*k-1,sign*rad*timevec(t)[:,None,None]*derivative))
            _,p1,p2,_=r['row']['balls'];src=lookup_id[tuple(p1)];tar=lookup_id[tuple(p2)]
            for i,j in ((src,tar),(tar,src)):
                d=Y[j,0]-Y[i,0];sq=d@d;tangent=Y[i,1:3];n=r['n'][i]
                if (i,j) in m.short.same:continue
                if (i,j) in m.short.index:
                    label,branch=m.short.index[i,j];tab=m.short.tables[-1]
                    progress=parameter(t)
                    moment=(1-progress)*tab.start[label]+progress*tab.end[label]+tab.B[label]@r['coefficient'][:-6]
                    u,v=moment[0],moment[branch];den=u@u
                    if den<=0:continue
                    adj=np.linalg.solve(r['G'][i],tangent@v)
                    der=tab.B[label,branch,space]-adj@m.b[i,1:3][:,space]
                    for sign in (-1,1):
                        f=sign*2*rad*(n@v)/den
                        slope=(sign*2*rad*der[:,None]*n-2*f*tab.B[label,0,space,None]*u)/den
                        signed.append((3,f-1.,timevec(t)[:,None,None]*slope))
                elif sq>0:
                    v=np.linalg.solve(r['G'][i],tangent@d)
                    b=m.b[j,0,space]-m.b[i,0,space];res=b-v@m.b[i,1:3][:,space]
                    for sign in (-1,1):
                        f=sign*2*rad*(n@d)/sq
                        der=(sign*2*rad*res[:,None]*n-2*f*b[:,None]*d)/sq
                        signed.append((3,f-1.,timevec(t)[:,None,None]*der))
            if t==1.:
                rec=r['row']['chord_record'];i,j=rec['indices']
                dp=Y[j,0]-Y[i,0];op=m.f[j,0]-m.f[i,0]
                v=np.linalg.norm(dp);old=np.linalg.norm(op)
                if v>0 and v!=old:
                    g=.5*np.sign(v-old)*(m.b[j,0,space]-m.b[i,0,space])[:,None]*(dp/v)
                    support.append((.5*abs(v-old),timevec(t)[:,None,None]*g))
    obj=np.r_[np.zeros(N),[2.,1.2,1.,1.],.025/trust]
    bounds=[(-trust,trust)]*N+[(0.,None)]*ns+[(0.,trust)]
    eye=np.eye(N);absrows=np.zeros((2*N,N+ns+1))
    absrows[:N,:N]=eye;absrows[N:,:N]=-eye;absrows[:,-1]=-1.
    cuts.extend(absrows);rights.extend([0.]*(2*N))
    x=np.zeros(N+ns+1);gaps=[]
    for it in range(11):
        Z=x[:N].reshape(H,M,3);gap=0.
        def add(f,g,j):
            nonlocal gap
            defect=f-x[N+j];gap=max(gap,defect)
            if it==0 or defect>1.e-6:cut(g,f,j,Z)
        for A,B,w in spectra:
            now=A+B@np.einsum('h,hmd->md',w,Z)
            G=now@now.transpose(0,2,1);Lo=A@now.transpose(0,2,1)+now@A.transpose(0,2,1)-A@A.transpose(0,2,1)
            for high,S in ((True,G),(False,Lo)):
                val,vec=np.linalg.eigh(S)
                for i in range(len(S)):
                    j=1 if high else 0;v=vec[i,:,j];h=v@B[i]
                    if high:f=val[i,j]-(1+eta);slope=2*h[:,None]*(v@now[i])
                    else:f=(1-eta)-val[i,j];slope=-2*h[:,None]*(v@A[i])
                    add(f,w[:,None,None]*slope,0)
        for packet in stress:
            f,g=convex_defect(packet,Z,.5*eta);add(f,g,1)
        for j,f,g in signed:add(f+np.sum(g*Z),g,j)
        if not it:
            for old,g in support:
                a=np.zeros(N+ns+1);a[:N]=-g.ravel()
                # Keep the active chord close enough to its current lower value to make a useful proposal.
                # The original all-label, both-parity target decides the actual endpoint.
                cuts.append(a);rights.append(max(.00020,old-.28200))
        gaps.append(float(gap))
        if it and gap<2.e-6:break
        ans=linprog(obj,A_ub=np.asarray(cuts),b_ub=np.asarray(rights),bounds=bounds,method='highs')
        if not ans.success:raise ArithmeticError(ans.message)
        x=ans.x
    result=np.zeros_like(q);result[handles[:,None],space[None,:],:]=x[:N].reshape(H,M,3)
    return result,dict(times=times,handles=handles.tolist(),spatial_columns=space.tolist(),four_direction_witnesses=seen,
        common_metric_trial_tolerance=.5*eta,fixed_original_metric_tolerance=eta,
        limits=x[N:N+ns].tolist(),outer_plane_residuals=gaps,physical_newton_geometry_rows=len(signed),finite_only=True)
