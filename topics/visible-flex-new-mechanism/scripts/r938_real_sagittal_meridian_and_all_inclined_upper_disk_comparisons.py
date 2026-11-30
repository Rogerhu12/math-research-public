"""A measured sagittal curvature-controlled guide using the original scale-four meridian arclength."""
import numpy as np
from scipy.optimize import brentq
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import field,layout,EXT
from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import whole_disk

from scipy.interpolate import BPoly
from r938_registered_meridian_projections_and_the_real_upper_pose_selection import arc_margins,support_directions

def registered_lengths(mesh,p):
    end=layout()[4]-1
    s=mesh.s[(mesh.s>=EXT)&(mesh.s<=end)]
    s=np.unique(np.r_[EXT,s,end]);d=np.diff(s);m=(s[:-1]+s[1:])/2;answers=[]
    for order in (8,16):
        nodes,weights=np.polynomial.legendre.leggauss(order);a=m[:,None]+.5*d[:,None]*nodes
        T=field(a.ravel(),np.array([p]),0.)[:,0,1];spd=np.linalg.norm(T,axis=1).reshape(len(d),order)
        answers.append(np.r_[np.cumsum(((spd@weights)*d/2)[::-1])[::-1],0.])
    return s,answers[1],float(max(abs(answers[0]-answers[1])))

def traces(mesh,Y,j):
    end=layout()[4]-1
    ix=[int(np.argmin(abs(mesh.s-end)))*mesh.na+j,int(np.argmin(abs(mesh.s-EXT)))*mesh.na+j]
    A,B=Y[ix,0];der=-Y[ix,1];speed=np.linalg.norm(der,axis=1)
    T,V=der/speed[:,None];H=Y[ix,3];H=(H-np.sum(H*np.array([T,V]),axis=1)[:,None]*np.array([T,V]))/speed[:,None]**2
    return A,B,T,V,H[0],H[1],ix

def guide(mesh,j,Y):
    if not hasattr(mesh,'length_tables'):mesh.length_tables={}
    if j not in mesh.length_tables:mesh.length_tables[j]=registered_lengths(mesh,mesh.p[j])
    s,l,err=mesh.length_tables[j];L=l[0];A,B,T,V,H,K,ix=traces(mesh,Y,j)
    # One spatial quintic with true hard endpoint normals, supplemented by a sextic zero-two-jet bubble.
    # The numerical arclength and curvature are guides; all shell observations use the actual material surface.
    chord=B-A;chord/=np.linalg.norm(chord)
    plane=np.cross(chord,T+V);axis=np.eye(3)[np.argmin(abs(chord))]
    if np.linalg.norm(plane)<.05:plane=np.cross(chord,axis)
    plane/=np.linalg.norm(plane);normal=np.cross(plane,chord)
    edges=np.linspace(0.,1.,65);g,w=np.polynomial.legendre.leggauss(6)
    x=(edges[:-1,None]+edges[1:,None]+g[None,:]/64)/2
    z=x.ravel()
    def bump(t):
        return (64*t**3*(1-t)**3,192*t**2*(1-t)**2*(1-2*t),
                384*t*(1-t)*(1-2*t)**2-384*t**2*(1-t)**2)
    b0,b1,b2=bump(z);best=None
    for h in (.58*L,.9*L,1.16*L):
        curve=BPoly.from_derivatives([0.,1.],[[A,h*T,h*h*H],[B,h*V,h*h*K]])
        first=curve.derivative()(z);second=curve.derivative(2)(z)
        for e in (normal,-normal,plane,-plane):
            def segments(c):
                v=first+c*b1[:,None]*e
                return (np.linalg.norm(v,axis=1).reshape(64,-1)@w)/128
            at0=segments(0.).sum()-L
            at1=segments(L).sum()-L
            if at0>0. or at1<0.:continue
            c=brentq(lambda u:segments(u).sum()-L,0.,L)
            vel=first+c*b1[:,None]*e;acc=second+c*b2[:,None]*e
            speed=np.linalg.norm(vel,axis=1)
            if np.min(speed)<.0001:continue
            curv=np.linalg.norm(np.cross(vel,acc),axis=1)/speed**3
            score=float(curv.max())
            if best is not None and score>=best[0]:continue
            # Only angular/source guides use this tabulated inverse; never substitute it into the actual shell.
            u=np.interp(l,np.r_[0.,np.cumsum(segments(c))],edges)
            pos=curve(u)+c*bump(u)[0][:,None]*e
            best=(score,pos,dict(registered_length=float(L),speed_min=float(speed.min()),quadrature_8_16=err,
                    max_curvature_sample=score,amplitude=float(c),endpoint_error=float(np.linalg.norm(pos[0]-B))))
    return None if best is None else (s,best[1],best[2])

def guide_rows(mesh,t,Y):
    rows=[];rhs=[];meta=[]
    for p in (0.,np.pi):
        j=int(np.argmin(abs(mesh.p-p)))
        target=guide(mesh,j,Y)
        if target is None:meta.append(None);continue
        ss,pos,one=target;meta.append(one)
        for s,x in zip(ss,pos,strict=True):
            if s<=EXT+.08 or s>=layout()[3]-1/32:continue
            i=int(np.argmin(abs(mesh.s-s)))*mesh.na+j
            for axis,unit in enumerate(np.eye(3)):
                rows.append(mesh.covector(t,i,0,unit));rhs.append(float(x[axis]-Y[i,0,axis]))
    return rows,rhs,meta

def directed_rows(mesh,t,Y,r,rows=False):
    j0=int(np.argmin(abs(mesh.p)));j1=int(np.argmin(abs(mesh.p-np.pi)));js=[j0,j1]
    if not hasattr(mesh,'length_tables'):mesh.length_tables={}
    traces2=[];L=[]
    for j in js:
        if j not in mesh.length_tables:mesh.length_tables[j]=registered_lengths(mesh,mesh.p[j])
        traces2.append(traces(mesh,Y,j));L.append(mesh.length_tables[j][1][0])
    A,B,T,V,H,K,ix=map(np.asarray,zip(*traces2,strict=True))
    reads=arc_margins((B,V,A,T),np.eye(3),np.zeros(3),r,L,support_directions())
    rec=[];mat=[];rhs=[]
    for j,(deficit,e) in enumerate(reads):
        rec.append(dict(p=float(mesh.p[js[j]]),projection_deficit=deficit,direction=e.tolist(),length=float(L[j])))
        if not rows or deficit<-.004:continue
        i=int(ix[j,1]);vec=V[j];z=float(np.clip(e@vec,-1.,1.))
        # Derivative of the true outward unit speed at the upper endpoint, for the fixed tested e.
        fac=(z-1)/np.sqrt(max(1.e-14,1-z*z))
        R=mesh.covector(t,i,0,e)-r*fac*mesh.covector(t,i,1,(e-z*vec))/np.linalg.norm(Y[i,1])
        mat.append(-R);rhs.append(deficit)
    return rec,mat,rhs

def hard_disks(mesh,t,packet,tau,depth=1):
    Y,n,G,_,_,_,_,_,pos,norms=packet
    ii=np.r_[np.flatnonzero(np.repeat(mesh.s<=EXT,mesh.na)),len(Y)]
    X=pos[ii];N=norms[ii];data={}
    for sg in (-1,1):
        for name,source,delta,r in [('lower source',0,sg*tau,tau),('upper source',sg,0,tau),('opposed disks',sg,-sg*tau,2*tau)]:
            distance,lower,u,v=whole_disk(X+source*tau*N,t,delta,depth);k=np.argmin(distance)
            data[name+str(sg)]=dict(penetration=float(r-distance[k]),lower_comparison=float(r-np.min(lower)),
                upper_material=mesh.label(ii[k]),lower_material=[float(u[k]),float(v[k])])
    return data
