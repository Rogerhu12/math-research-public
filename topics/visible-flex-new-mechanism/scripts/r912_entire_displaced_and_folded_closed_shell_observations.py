"""Complete five-piece R912 shell, two-sided normal-ball observations, fixed graph marks and true phase assignment."""
import numpy as np
from scipy.spatial import Delaunay
from r859_material_two_jets_with_variations import variable
from r885_whole_closed_shell_and_budget_rows import frames,extrema,dot,rot
from r912_displaced_circular_meridian_and_folded_sheet import core,disk,HARD,RIM,FRONT,H,TOP,TAU,A,R,C
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import six

BOUND=1.49;P0=1.375
MARKS=((0.,0.,1),(.012,0.,2),(0.,.012,3),(.012,.012,4))

def raised_mark(x,y,sign):
    f=np.zeros_like(x)
    for a,b,i in MARKS:
        if (i==4)!=(sign==-1):continue
        val=np.maximum(0.,1-((x-a)**2+(y-b)**2)/(.002**2))
        f=f+1e-15*val**(2+i/8)
    return f

def static_z(x,y,sign):return sign*(TOP+raised_mark(x,y,sign))

def hard_blocks(p,n,b):
    n=max(4,n)
    u,th=np.meshgrid(np.linspace(0.,FRONT,n+1),p,indexing='ij')
    front=six(core(variable(u,(1,0,0)),variable(th,(0,1,0))),u.shape)
    # The physical disk radius decreases while the material cap parameter increases.
    rho,th=np.meshgrid(np.unique(np.r_[np.linspace(HARD,RIM,n+1),.31,.53])[::-1],p,indexing='ij')
    step=variable(-rho,(1,0,0))
    end=six(disk(-step,variable(th,(0,1,0)),b),rho.shape)
    return front,end

def cloud(front,central,end,cuts=None):
    m=len(central[0])
    pieces=[front[:-1].reshape((-1,6,3)),central.reshape((-1,6,3)),end[1:].reshape((-1,6,3))]
    if cuts is not None:pieces.append(cuts.reshape((-1,6,3)))
    return np.moveaxis(np.concatenate(pieces),1,0),m

def constants(c,n,sgn,kind,orient):
    radc=A+R; o=np.array([C,0.]);zz=orient*TOP
    if kind in ('cyl','rev_cyl'):
        p=c+sgn*TAU*n if kind=='cyl' else c
        radius=radc if kind=='cyl' else radc+sgn*TAU
        d2=(np.linalg.norm(p[:,:2]-o,axis=1)-radius)**2+(p[:,2]-np.clip(p[:,2],-H,H))**2
    else:
        p=c+sgn*TAU*n if kind=='disk' else c
        z=zz if kind=='disk' else zz+orient*sgn*TAU
        d2=np.maximum(0.,np.linalg.norm(p[:,:2],axis=1)-HARD)**2+(p[:,2]-z)**2
    return 1-d2/(TAU*TAU)

def maxrows(front,central,end,points):
    F,_=cloud(front,central,end,points)
    p=F[0];n,area,k,vec=frames(F)
    v=extrema(p,n,TAU)
    tests={a:(f-1,tag) for a,(f,tag) in v.items()}
    reflected=p*np.array([1.,1.,-1.])
    for i,q in enumerate(p):
        d=reflected-q;dd=dot(d,d)
        if dd.min()<1.e-22:raise ValueError('physical reflected surfaces cross at sampled labels')
        pro=d@n[i]
        for e in (-1,1):
            z=2*e*TAU*pro/dd-1;j=int(z.argmax());name='reflected_'+str(e)
            if name not in tests or z[j]>tests[name][0]:tests[name]=(float(z[j]),['mirror',i,j,e])
    def setrow(name,values,extra):
        i=int(np.argmax(values));tests[name]=(float(values[i]),[extra[0],i,*extra[1:]])
    for e in (-1,1):
        for typ in ('cyl','rev_cyl','disk','rev_disk'):
            for g in ((1,-1) if 'disk' in typ else (1,)):
                setrow(typ+str((e,g)),constants(p,n,e,typ,g),[typ,e,g])
    i,j=np.unravel_index(np.argmax(abs(k)),k.shape)
    tests['curvature']=(float(TAU*abs(k[i,j])-1),['curvature',int(i),int(j),int(np.sign(k[i,j]))])
    setrow('diameter',np.linalg.norm(p,axis=1)/BOUND-1,['diameter'])
    setrow('witness',.900-np.linalg.norm(p+np.array([P0,0.,0.]),axis=1),['witness'])
    sep=np.hypot(np.maximum(0.,np.linalg.norm(p[:,:2],axis=1)-.020),
                  np.maximum(0.,abs(abs(p[:,2])-TOP)-1.e-14))
    setrow('marks',2*TAU-sep,['marks'])
    return dict(tests=tests,vectors=vec,curvatures=k,normals=n,area=area,
                violation=max(0.,*[float(row[0]) for row in tests.values()]),
                analytic_cylinder_and_disk_azimuth=True,continuous_corrected_geometry=False)

def selected(front,central,end,points,base):
    F,_=cloud(front,central,end,points);p=F[0]
    n=np.cross(F[2],F[1]);n/=np.linalg.norm(n,axis=1)[:,None]
    vals=[]
    for old,tag in base['tests'].values():
        kind,i,*rest=tag
        if kind in ('cap','mirror'):
            j,e=rest
            z=p[j] if kind=='cap' else p[j]*[1.,1.,-1.]
            d=z-p[i];v=2*e*TAU*np.dot(d,n[i])/np.dot(d,d)-1
        elif kind in ('cyl','rev_cyl','disk','rev_disk'):
            e,g=rest;v=constants(p[i:i+1],n[i:i+1],e,kind,g)[0]
        elif kind=='curvature':
            j,e=rest;w=base['vectors'][i,:,j]
            t=w[0]*F[1,i]+w[1]*F[2,i]
            z=w[0]**2*F[3,i]+2*w[0]*w[1]*F[4,i]+w[1]**2*F[5,i]
            v=e*TAU*np.dot(z,n[i])/np.dot(t,t)-1
        elif kind=='diameter':v=np.linalg.norm(p[i])/BOUND-1
        elif kind=='witness':v=.900-np.linalg.norm(p[i]+[P0,0.,0.])
        elif kind=='marks':v=2*TAU-np.hypot(max(0.,np.linalg.norm(p[i,:2])-.020),max(0.,abs(abs(p[i,2])-TOP)-1.e-14))
        else:raise ValueError('unknown R912 signed normal partner')
        vals.append(v if old>0 else 0.)
    return np.asarray(vals)

def fill(phi,sign):
    ring=HARD*np.column_stack((np.cos(phi),np.sin(phi)))
    pts=[ring,np.zeros((1,2))]
    for r in (.12,.23):
        pts.append(r*np.column_stack((np.cos(phi),np.sin(phi))))
    for x,y,i in MARKS:
        if (i==4)!=(sign==-1):continue
        if x or y:pts.append(np.array([[x,y]]))
        for rad in (.001,.002,.00225):
            th=2*np.pi*np.arange(12)/12
            pts.append(np.column_stack((x+rad*np.cos(th),y+rad*np.sin(th))))
    xy=np.concatenate(pts);face=Delaunay(xy).simplices.copy()
    a,b,c=xy[face[:,0]],xy[face[:,1]],xy[face[:,2]]
    orient=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0])
    if np.any(orient==0):raise ValueError('degenerate fixed disk face')
    change=sign*orient<0;face[change]=face[change][:,[0,2,1]]
    return np.column_stack((xy,static_z(xy[:,0],xy[:,1],sign))),face

def mesh(upper,phi,phase):
    # Upper rows were evaluated at the actual original material phi-phase.
    m=len(phi);n=len(upper);p=rot(upper,phase);q=p*[1.,1.,-1.]
    body=np.concatenate((q[::-1],p)).reshape((-1,3))
    faces=[]
    for i in range(2*n-1):
        for j in range(m):
            k=(j+1)%m;a=i*m+j;b=i*m+k
            faces.extend(([a,b,b+m],[a,b+m,a+m]))
    chunks=[body];heights=[np.zeros(len(body))];fixed=[]
    for sign,edge in ((-1,0),(1,(2*n-1)*m)):
        d,f=fill(phi,sign)
        er=float(np.max(abs(body[edge:edge+m]-d[:m])))
        if er>2e-12:raise ValueError('materially fixed disk rim mismatch')
        off=sum(len(value) for value in chunks);chunks.append(d[m:]);heights.append(raised_mark(d[m:,0],d[m:,1],sign))
        index=np.r_[np.arange(edge,edge+m),np.arange(off,off+len(d)-m)]
        faces.extend(index[f].tolist());fixed.extend(index.tolist())
    P=np.concatenate(chunks);faces=np.array(faces,int);edges=np.sort(np.concatenate((faces[:,[0,1]],faces[:,[1,2]],faces[:,[2,0]])),axis=1)
    e,c=np.unique(edges,axis=0,return_counts=True)
    if (c!=2).any() or len(P)-len(e)+len(faces)!=2:raise ValueError('full closed mesh incidence failed')
    return dict(points=P,triangles=faces,marked_height_offset=np.concatenate(heights),fixed_indices=np.asarray(fixed,int),counts=[len(P),len(e),len(faces)])
