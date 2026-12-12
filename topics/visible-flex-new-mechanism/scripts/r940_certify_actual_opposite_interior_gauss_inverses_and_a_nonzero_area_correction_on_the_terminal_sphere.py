"""Directed inverse charts, interior convex-hull tetrahedra and an exact nonzero signed area load."""
from pathlib import Path
import json,sys,itertools
import numpy as np
from flint import arb,ctx
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation
import r940_locate_two_unexposed_physical_gauss_sheets_on_the_sixth_degree_sphere_and_move_them_on_the_same_linear_area_level as paired
import r940_certify_the_true_inverse_material_witnesses_and_the_physical_tube_of_the_joined_five_hersch_spheres as exact
core,joint,free,Sites,clock,surface=paired.core,paired.joint,paired.free,paired.Sites,paired.clock,paired.surface
dy=exact.dy

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def norm(v):return dot(v,v).sqrt()
def unit(v):return np.array([z/norm(v) for z in v],dtype=object)
def vec(v):return np.array([dy(float(x)) for x in v],dtype=object)
def cross(x,y):return np.array(exact.cross(x,y),dtype=object)
def frame(v):
    key=min(range(3),key=lambda j:abs(float(v[j].mid())))
    ax=np.array([arb(int(j==key)) for j in range(3)],dtype=object)
    e=unit(cross(v,ax));return np.stack((e,cross(v,e)),axis=1)

def pols(v):
    P=[arb(1),v];d=[arb(0),arb(1)];dd=[arb(0),arb(0)]
    for j in range(1,6):
        P.append(((2*j+1)*v*P[j]-j*P[j-1])/(j+1))
        d.append(((2*j+1)*(P[j]+v*d[j])-j*d[j-1])/(j+1))
        dd.append(((2*j+1)*(2*d[j]+v*dd[j])-j*dd[j-1])/(j+1))
    return P,d,dd

def make_direction(n,axes,coeff):
    u=zeta=arb(0);g=np.array([arb(0) for _ in range(3)],dtype=object);H=np.array([[arb(0)]*3 for _ in range(3)],dtype=object)
    for i,axis in enumerate(axes):
        k=int(np.sqrt(i));v=dot(axis,n);P,d,dd=pols(v);c=coeff[i];u+=c*P[k]
        a=c*d[k];zeta+=c*(P[k]-v*d[k])
        g+=np.array([a*x for x in axis],dtype=object)
        H+=np.array([[c*dd[k]*x*y for y in axis] for x in axis],dtype=object)
    return u,zeta,g,H,g+n*zeta

def position(n,axes,coeff,sc,off):
    u,_,_,_,z=make_direction(n,axes,coeff)
    return n*(sc/u)+unit(z)*off

def det3(A):return dot(A[:,0],cross(A[:,1],A[:,2]))

def chart(base,n0,T,ar,coef):
    U=frame(base);I=np.array([[arb(int(i==j)) for j in range(3)] for i in range(3)],dtype=object)
    def calc(v,box):
        v0=T.T-np.outer(v,n0)
        p=base+U@box;length=norm(p);n=np.array([x/length for x in p],dtype=object)
        u,zeta,g,H,normal=make_direction(n,ar,coef)
        proj=I-np.outer(n,n)
        deriv=proj@(H+I*zeta)@proj@U/length
        return v0@normal,v0@deriv,n,(u,zeta,g,H,normal)
    return calc

def bounds(rect,v0,n0,T,start,ar,coef,scale,off,anchors,eq,faces,physical_tets,source,sc_double):
    # The physical value at the center identifies the material branch. The proof uses only exact binary constants thereafter.
    req=unit(vec(start));C=chart(req,n0,T,ar,coef);zero=np.array([arb(0),arb(0)],dtype=object)
    _,C0,_,_=C(zero,zero);Y=np.array([[float(v.mid()) for v in row] for row in C0])
    Y=np.array([[dy(a) for a in row] for row in np.linalg.inv(Y)],dtype=object)
    B=np.array([arb(0,dy(rect)),arb(0,dy(rect))],dtype=object)
    normY=max(sum(abs(float(v.mid())) for v in row) for row in Y)
    Zradius=rect*max(2.,4.*normY*float(norm(C(zero,zero)[3][-1]).upper()))
    Z=np.array([arb(0,dy(Zradius)),arb(0,dy(Zradius))],dtype=object)
    F0=C(B,zero)[0];_,D,box,(u,zeta,g,H,A)=C(B,Z)
    K=np.array([[arb(int(i==j)) for j in range(2)] for i in range(2)],dtype=object)-Y@D
    contraction=max(float(sum(abs(v) for v in row).upper()) for row in K)
    projected=-(Y@F0)+K@Z
    if contraction>=1 or not all(abs(z)<dy(Zradius) for z in projected):raise ArithmeticError('Krawczyk')
    # Re-evaluate the physical jets on the contracted set.
    _,_,n,(u,zeta,g,H,A)=C(B,projected)
    N=unit(A);assert dot(n0,N)>0
    E=frame(n);G=E.T@g;D2=np.array([[arb(1),arb(0)],[arb(0),arb(1)]],dtype=object)*zeta+E.T@H@E
    det=D2[0,0]*D2[1,1]-D2[0,1]*D2[1,0]
    if det.contains(0):raise ArithmeticError('orientation')
    sq=dot(A,A);tau=(u/sq.sqrt())*(D2.trace()-dot(G,D2@G)/sq)
    kg=u**4*det/sq**2;disc=tau*tau-4*kg
    if not disc>0:raise ArithmeticError('distinct radii')
    ev=[(tau+disc.sqrt())/2,(tau-disc.sqrt())/2]
    if any(v.contains(0) for v in ev):raise ArithmeticError('curvature crosses zero')
    radii=[scale/v+off for v in ev];trace=sum(radii)
    X=n*(scale/u)+N*off
    # Origin is interior to the already certified positive radial sphere. The remaining tetrahedron vertices are true surface points.
    ctr=np.asarray([float(x.mid()) for x in X]);d=eq[:,:3]@ctr
    good=np.flatnonzero(d>0);tri=good[np.argmin(-eq[good,3]/d[good])]
    key=tuple(faces[tri])
    if key not in physical_tets:
        vertices=[position(unit(vec(anchors[k])),ar,coef,scale,off) for k in key]
        physical_tets[key]=np.stack(vertices,axis=1)
    mat=physical_tets[key];den=det3(mat)
    if den.contains(0):raise ArithmeticError('tetrahedron')
    bary=[]
    for i in range(3):
        rep=mat.copy();rep[:,i]=X;bary.append(det3(rep)/den)
    bary.append(1-sum(bary))
    if not all(v>0 for v in bary):raise ArithmeticError('tetrahedron interior')
    return dict(sign=1 if det>0 else -1,radii=radii,trace=trace,support=dot(X,N),bary=min(float(k.lower()) for k in bary),contraction=contraction,box=Zradius,anchors=list(map(int,key)))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda n:np.load(next(root.rglob(n)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    axes=seed['axes'];P=seed['physical'].copy();rawfield=seed['field'];mat=seed['material']
    L=int(np.sqrt(rawfield.shape[1]))-1
    def coefficients(t):
        a=(1-t)*rawfield[0]+t*rawfield[1]+t*(1-t)*np.einsum('j,jab->ab',np.cos(np.arange(len(rawfield)-2)*np.arccos(2*t-1)),rawfield[2:])
        a[:mat.shape[1]]+=np.einsum('j,jab->ab',clock(t)[1:],mat)
        return a
    def material(t,n):
        a=coefficients(t)
        H,Px,Py=core.smooth.basis(n,L);v=H@a;z=np.linalg.norm(v,axis=1);R=v/z[:,None]
        F=np.stack((Px@a,Py@a),axis=2)
        F=(F-R[:,:,None]*np.einsum('ni,nij->nj',R,F)[:,None,:])/z[:,None,None]
        return Sites(axes,R,F)
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(cfg['quad']);tab=model.tab(pts);raw=free.first.last.RawGeometry(axes,pts)
    ref=raw.B@old['coeff'][0];don=old['donor']
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,ws,0.,0.,True)
    off=float(bal['offset'])+float(saved['offset'])
    def section(c,numeric_offset=off):return free.prev.Section(model,c,numeric_offset,tab,ws,don,[M0,M0*M0-4*np.pi*A0])
    ctx.prec=192
    rec=get('actual-opposite-unexposed-gauss-sheets-and-the-linear-area-rows.npz')['domains']
    ref_table=exact.mass.build_samples(axes,np.vstack((old['coeff'][[0]],P[[1]])))
    (Aref,Mref),_,_=exact.initial.price.true_moments(ref_table[:,:,0]);(Am,Mm),_,_=exact.initial.price.true_moments(ref_table[:,:,1])
    scale=((Mref*Mref-4*arb.pi()*Aref)/(Mm*Mm-4*arb.pi()*Am)).sqrt()
    off=dy(float(bal['offset']))+dy(float(saved['offset']))+(Mref-scale*Mm)/(4*arb.pi())
    sc=section(P[1]);ar=np.asarray([vec(v) for v in axes]);coef=vec(P[1])
    hullray=joint.sphere(4)[0]@Rotation.from_rotvec([-.018,.035,-.043]).as_matrix()
    anchors=paired.jets(sc,axes,hullray)[0];hull=ConvexHull(anchors);tets={};proof=[]
    for record in rec[rec[:,0]==1]:
        n0=unit(vec(record[2:5]));T=frame(n0);target=np.array([float(x.mid()) for x in n0]);roots=[]
        for j in (5,8):
            true,_x,_r,err=paired.invert(sc,axes,target,record[j:j+3],target[None]);roots.append(true[0])
        for exponent in cfg['disk_exponents']:
            radius=2.**(-exponent)
            try:
                both=[bounds(radius,0,n0,T,start,ar,coef,scale,off,hullray,hull.equations,hull.simplices,tets,record,sc) for start in roots]
                if [q['sign'] for q in both]!=[-1,1]:continue
                w=both[1]['trace']-both[0]['trace']
                if w.contains(0):continue
                radiimin=min(abs(v).lower() for q in both for v in q['radii'])
                smin=min(q['support'].lower() for q in both)
                if not radiimin>dy(cfg['requested_radius']) or not smin>dy(cfg['requested_radius']):continue
                # f=(1-|v|^2/radius^2)_+^6 in the gnomonic coordinates. This lower bound uses |v|<=radius/2 only.
                delta=dy(radius)
                load=abs(w).lower()*arb.pi()*(delta/2)**2*(arb(3)/4)**6/((1+delta**2)**arb('1.5'))
                assert load>0
                result=dict(normal=target.tolist(),material_roots=[v.tolist() for v in roots],half_width=radius,
                            gauss_area_weight=str(w),absolute_area_load=str(load),principal_radius_lower=str(radiimin),support_lower=str(smin),
                            tetrahedron_anchors=[q['anchors'] for q in both],tetrahedron_barycentric_lower=[q['bary'] for q in both],
                            contractions=[q['contraction'] for q in both],coordinates=[q['box'] for q in both])
                proof.append(result)
                print('DIRECTED TWO SHEETS AND NONZERO EXACT AREA LOAD',json.dumps(result),flush=True)
                break
            except (ArithmeticError,AssertionError,ValueError,ZeroDivisionError) as exc:
                if exponent==cfg['disk_exponents'][-1]: print('FINAL BOX DIAGNOSTIC',repr(exc),flush=True)
                continue
    (out/'directed-interior-positive-negative-branches-and-true-area-load.json').write_text(json.dumps(proof))
    if not proof:print('NO DIRECTED PARAMETER BOX CLOSED',flush=True)
if __name__=='__main__':main()
