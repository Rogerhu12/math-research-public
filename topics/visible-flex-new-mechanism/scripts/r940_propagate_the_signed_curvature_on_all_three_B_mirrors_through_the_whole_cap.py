"""Screen actual interior B marks after locking signed curvature on the three planar mirrors."""
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from r940_continue_the_true_adjacent_B_endpoint_with_an_off_waist_material_label import coefficients, jets, restore
from r940_screen_real_B_cap_orbits_by_graph_paths_on_both_complete_physical_poses import R, SCALE, projections, edges_for_poses, DLOW
import coupled as src


def prefix(x):
    return np.r_[0.,np.cumsum(x)]


def trig_extrema(l,u,shift):
    l,u=l+shift,u+shift
    a,b=np.sin(l),np.sin(u)
    low=np.minimum(a,b);high=np.maximum(a,b)
    tl=1.5*np.pi+2*np.pi*np.ceil((l-1.5*np.pi)/(2*np.pi))
    th=.5*np.pi+2*np.pi*np.ceil((l-.5*np.pi)/(2*np.pi))
    return np.where(tl<=u,-1.,low),np.where(th<=u,1.,high)


def trace(Y,axis,dr,sgn):
    comp=0 if axis==0 else 1
    P=Y[0,:,comp];Z=Y[0,:,2]
    v=Y[1][:,[comp,2]];a=Y[3][:,[comp,2]]
    L2=np.sum(v*v,axis=1);L=np.sqrt(L2)
    K1=sgn*(v[:,1]*a[:,0]-v[:,0]*a[:,1])/(L*L2)
    A=Y[5][:,[comp,2]]
    K2=sgn*(v[:,1]*A[:,0]-v[:,0]*A[:,1])/(L*np.sum(Y[2]**2,axis=1))
    return np.stack((L*dr,K1,K1*K2,P,Z))


def ranges(A,K,ds,start,end,positive=False):
    # Finite samples are a diagnostic; an interval proof needs sign and
    # arclength ranges on every entire original cell including polar limits.
    valid=(np.abs(K)>2.e-5)&np.isfinite(K)
    mi=np.minimum(np.abs(K)*R,1/R);hi=1/R
    lower=np.where(valid&(A>0),mi,-hi);upper=np.where(valid&(A<0),-mi,hi)
    if positive:
        lower=np.where(valid,mi,0.);upper=np.ones(len(K))/R
    L=prefix(lower*ds);U=prefix(upper*ds)
    al=np.maximum(start+L,end-(U[-1]-U));au=np.minimum(start+U,end-(L[-1]-L))
    if (al-au).max()>.0001:raise ValueError('angle orientation or arclength failed')
    gap=ds/(2*R)+2e-6
    return np.maximum(al[:-1],al[1:])-2*gap,np.minimum(au[:-1],au[1:])+2*gap


def waist(raw,spec):
    edges=np.linspace(0.,np.pi/2,4097);phi=(edges[:-1]+edges[1:])/2
    y=jets(coefficients(0.,0,np.array([0.]),raw,spec),phi)
    tangent=y[2,:,:2];acc=y[5,:,:2];ar=y[3,:,:2]
    speed=np.linalg.norm(tangent,axis=1)
    cross=lambda u,v:u[:,0]*v[:,1]-u[:,1]*v[:,0]
    K=cross(tangent,acc)*cross(tangent,ar)/(speed**4*y[1,:,2]**2)
    ds=np.diff(edges)*speed
    al,au=ranges(np.ones(len(ds)),K,ds,0.,np.pi/2,True)
    lx,hx=trig_extrema(al,au,0.)
    ly,hy=trig_extrema(al,au,np.pi/2)
    lx=prefix(lx*ds);hx=prefix(hx*ds);ly=prefix(ly*ds);hy=prefix(hy*ds)
    xylo=np.stack((lx[-1]-lx,ly),axis=1);xyhi=np.stack((hx[-1]-hx,hy),axis=1)
    return edges,xylo,xyhi


def curves():
    config=src.raw_layers(0.,False);inputs=src.load_inputs()
    data=[[],[]];rad=[]
    for side in (0,1):
        tables=[src.shape(side,*e) for e in config]
        spec=src.spectral_position(side,0.,inputs)
        if not side:wa=waist(tables,spec)
        K=src.yk if side else src.xk
        knots=np.unique(np.r_[K,*[list(map(float,t[0])) for t in tables]])
        rs=np.r_[np.concatenate([a+(b-a)*np.arange(4)/4 for a,b in zip(knots[:-1],knots[1:])]),knots[-1]]
        if side:rs=rs[::-1]
        rad.append(rs)
        r=(rs[:-1]+rs[1:])/2
        co=coefficients(0.,side,r,tables,spec)
        for i,angle in enumerate((0.,np.pi/2)):
            Y=jets(co,np.array([angle]))
            data[i].append(trace(Y,i,np.abs(np.diff(rs)),1-2*side))
    vals=[];caps=[]
    for i in range(2):
        ds,a,K,x,z=np.concatenate(data[i],axis=1)
        al,au=ranges(a,K,ds,0.,-np.pi/2)
        sx,tx=trig_extrema(al,au,0.);sz,tz=trig_extrema(al,au,np.pi/2)
        lx=prefix(sx*ds);ux=prefix(tx*ds);lz=prefix(sz*ds);uz=prefix(tz*ds)
        w0=wa[1][0 if i==0 else -1,i];w1=wa[2][0 if i==0 else -1,i]
        xlo=np.maximum.reduce([lx+w0,ux-ux[-1],np.zeros(len(lx))])
        xhi=np.minimum(ux+w1,lx-lx[-1])
        vals.append([xlo,xhi,lz,uz])
        caps.append([lz[-1],uz[-1]])
        print('MATERIAL_MERIDIAN',i,len(ds),qstats(a),qstats(K),[w0,w1],caps[-1],flush=True)
    pol=(max(c[0] for c in caps),min(c[1] for c in caps))
    for i in range(2):
        xl,xh,zl,zh=vals[i]
        vals[i]=[xl,xh,np.maximum(zl,pol[0]-(zh[-1]-zh)),np.minimum(zh,pol[1]-(zl[-1]-zl))]
    return wa,rad,vals


def qstats(k):
    return [float(np.min(k)),float(np.max(k))]


def screen(H,Y,ma,wa,rad,curves):
    P=np.abs(H[0]);T=np.abs(Y[0]);n=len(P)
    lo,hi=projections(ma,[P,T]);L=np.stack([lo[1<<j] for j in range(3)],axis=1)
    U=np.stack([hi[1<<j] for j in range(3)],axis=1)
    a,b,d=edges_for_poses([P,T])
    G=coo_matrix((np.r_[d,d],(np.r_[a,b],np.r_[b,a])),shape=(n,n)).tocsr()
    anchor=[]
    for i,(xl,xh,zl,zh) in enumerate(curves):
        pos=0
        for s,rs in enumerate(rad):
            ind=np.flatnonzero((ma[:,0]==s)&(abs(ma[:,2]-i*np.pi/2)<2e-14))
            j=1 if not s else -1
            for k,v in zip((i,i,2,2),(xl,xh,zl,zh)):
                x=np.interp(ma[ind,1],rs[::j],v[pos:pos+len(rs)][::j])
                if v is xl or v is zl:L[ind,k]=np.maximum(L[ind,k],x-1.e-5)
                else:U[ind,k]=np.minimum(U[ind,k],x+1.e-5)
            anchor.extend(ind[::max(1,len(ind)//30)])
            pos+=len(rs)-1
    ind=np.flatnonzero((ma[:,0]==0)&(ma[:,1]==0))
    for k in (0,1):
        L[ind,k]=np.maximum(L[ind,k],np.interp(ma[ind,2],wa[0],wa[1][:,k])-1e-5)
        U[ind,k]=np.minimum(U[ind,k],np.interp(ma[ind,2],wa[0],wa[2][:,k])+1e-5)
    anchor.extend(ind[::max(1,len(ind)//36)])
    idx=np.unique(anchor)
    dis=dijkstra(G,directed=False,indices=idx)
    def report(tag):
        bound=np.sqrt((np.maximum((L-P)**2,(U-P)**2)).sum(axis=1))
        witness=np.argmax(bound);real=np.linalg.norm(T-P,axis=1)
        can=bound>=.3*DLOW
        mb=np.argmax(np.where(can,real,-1.))
        print(tag,'potential_marks',int(can.sum()),'max_box',bound[witness],ma[witness].tolist(),
              'largest_old_witness',real[mb],ma[mb].tolist(),'old',P[mb].tolist(),'end',T[mb].tolist(),
              'box',L[mb].tolist(),U[mb].tolist(),flush=True)
    report('MIRRORS')
    for it in range(3):
        for q,dist in zip(idx,dis):
            gap=np.maximum(0.,np.maximum(L-U[q],L[q]-U))
            # Use two other coordinates to reduce the allowed length of the
            # third projection of the true world chord.
            for k in range(3):
                m=np.sqrt(np.maximum(0.,dist*dist-np.sum(np.delete(gap,k,axis=1)**2,axis=1)))
                L[:,k]=np.maximum(L[:,k],L[q,k]-m);U[:,k]=np.minimum(U[:,k],U[q,k]+m)
        assert np.max(L-U)<.0002
        report('ALL_CAP_'+str(it))


if __name__=='__main__':
    wa,rad,vals=curves()
    for i,(H,Y,ma) in enumerate(restore()):
        print('GRID',i,flush=True)
        screen(H,Y,ma,wa,rad,vals)
