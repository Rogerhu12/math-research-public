"""Whole lower-boundary first-exit evaluations for the real frozen-metric hard-to-hard labels."""
import numpy as np
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import R,EXT,layout,field,profile,RAD,MAXANGLE,MUMIN,START
from r938_all_material_disk_contacts_for_the_earlier_hinge_and_transferred_mild_fold import disk_jet
from r938_an_earlier_physical_hinge_on_the_actual_initial_marked_disk import A,B,differences
from r938_registered_meridian_projections_and_the_real_upper_pose_selection import support_directions,unit

def developed(u,t,order):
    """The physical length from two disjoint true finite velocity profiles."""
    u=np.asarray(u,float);out=u.copy();nodes,w=np.polynomial.legendre.leggauss(order)
    old=profile(RAD,MAXANGLE,MUMIN)[1]
    for knots,pol,first,extend in [(differences(t)[0].x,differences(t),1.,False),
                                  (START+old[0].x,old,0.,True)]:
        lo=knots[0];hi=knots[-1];off=0. if first else START
        v,j=(p.derivative() for p in pol)
        def extra(a):return np.hypot(first+v(a-off),j(a-off))-1.
        h=np.diff(knots);m=(knots[1:]+knots[:-1])/2
        prefix=np.r_[0.,np.cumsum((extra(m[:,None]+.5*h[:,None]*nodes)@w)*h/2)]
        pos=np.clip(u,lo,hi);i=np.clip(np.searchsorted(knots,pos,side='right')-1,0,len(h)-1)
        part=(pos-knots[i])/2
        out+=prefix[i]+part*(extra(knots[i,None]+part[:,None]*(1+nodes))@w)
        if extend:out+=np.maximum(u-hi,0.)*(np.hypot(np.cos(MUMIN*MAXANGLE),np.sin(MUMIN*MAXANGLE))-1.)
    return out

def turn(a,h,r):
    z=np.minimum(h,r*a)
    return z-r*np.sin(a)+r*np.sin(a-z/r)

def exit_tables(mesh,t,count=160):
    key=(t,count)
    if not hasattr(mesh,'first_exit'):mesh.first_exit={}
    if key in mesh.first_exit:return mesh.first_exit[key]
    angles=np.arange(count)*2*np.pi/count;u=R*np.cos(angles);v=R*np.sin(angles)
    Y,N=disk_jet(u,v,t);dev=developed(u,t,16)
    D=np.stack((-N[:,2],np.zeros(count),N[:,0]),axis=1)
    # Surface normals in disk_jet point down. Away from its interior marks this recovers (cos,0,-sin).
    ids=np.unique([int(np.argmin(abs(((mesh.p-a+np.pi)%(2*np.pi))-np.pi))) for a in np.arange(12)*np.pi/6])
    p=mesh.p[ids];ub=np.cos(p);vb=np.sin(p);k0=developed(ub,t,16)
    P,Bn=disk_jet(ub,vb,t)
    end=layout()[4]-1;s=np.unique(np.r_[EXT,mesh.s[(mesh.s>EXT)&(mesh.s<end)],end]);mid=(s[1:]+s[:-1])/2;h=np.diff(s)
    lengths=[]
    for n in (8,16):
        x,w=np.polynomial.legendre.leggauss(n);xx=mid[:,None]+h[:,None]*x/2
        vel=field(xx.ravel(),p,0.)[:,:,1];m=np.linalg.norm(vel,axis=2).reshape(len(h),n,len(p))
        lengths.append(np.einsum('ikp,i,k->p',m,h/2,w))
    table=(ids,p,np.stack((dev,v),axis=1),Y,D,np.stack((k0,vb),axis=1),P,lengths[-1],
           float(max(abs(lengths[0]-lengths[1]))),float(max(abs(dev-developed(u,t,8)))))
    mesh.first_exit[key]=table;return table

def read(mesh,q,t,packet,r,rows=False,count=160):
    ids,p,xy,W,D,bxy,B,L,lerr,derr=exit_tables(mesh,t,count)
    Y,normal,G=packet[:3];end=int(np.argmin(abs(mesh.s-EXT)))*mesh.na;eye=support_directions()[::3]
    records=[];mat=[];rhs=[]
    for j,ip in enumerate(ids):
        ii=end+ip;U=Y[ii,0];N=normal[ii];diff=xy-bxy[j];S=np.linalg.norm(diff,axis=1)
        T=(diff[:,0,None]*D+diff[:,1,None]*np.array([0.,1.,0.]))/S[:,None]
        dis=U-W;d=np.linalg.norm(dis,axis=1)
        # A finite common set plus the source-to-center direction; the true infimum requires enclosure in exit angle.
        e=np.vstack((eye,unit(U-B[j]),N,-N));ac=np.clip(T@e.T,-1.,1.)
        al=np.maximum(0.,np.arccos(ac)-3.e-15*L[j]);en=e@N;be=np.arcsin(np.clip(abs(en),0.,1.))
        z=np.clip((d[:,None]+r*(al-be))/2,0,d[:,None])
        projection=dis@e.T+turn(al,z,r)+turn(be,d[:,None]-z,r)
        imax=np.argmax(projection,axis=1);ar=np.arange(len(d));vals=S+np.maximum(d,projection[ar,imax])
        i=int(np.argmin(vals));k=int(imax[i]);gap=float(vals[i]-L[j]*np.sqrt(1+1.e-6))
        records.append(dict(p=float(p[j]),exit_angle=float(i*2*np.pi/count),estimate=gap,
                            extent=float(L[j]),exit_samples=count,nested_radial_quadrature_difference=lerr,
                            developed_coordinate_quadrature_difference=derr,continuous_exit_exclusion=False))
        if not rows or gap<-.015:continue
        if d[i]>=projection[i,k]:v=unit(dis[i]);R0=mesh.covector(t,ii,0,v)
        else:
            # Differentiate the active projection with its direction and fractional allocation fixed.
            # Holding the optimizing split fraction gives a valid selected support even at a switching boundary.
            direction=e[k];frac=z[i,k]/d[i] if d[i] else .5
            a=max(0.,al[i,k]-z[i,k]/r);b=max(0.,be[k]-(d[i]-z[i,k])/r)
            gamma=frac*(1-np.cos(a))+(1-frac)*(1-np.cos(b))
            v=direction+gamma*unit(dis[i]);R0=mesh.covector(t,ii,0,v)
            dn=r*(np.cos(b)-np.cos(be[k]))*np.sign(en[k])/np.sqrt(max(1.e-12,1-en[k]**2))
            dual=np.linalg.solve(G[ii],Y[ii,1:3])
            R0-=dn*(mesh.covector(t,ii,1,N)*(dual[0]@direction)+mesh.covector(t,ii,2,N)*(dual[1]@direction))
        mat.append(-R0);rhs.append(gap)
    return records,mat,rhs
