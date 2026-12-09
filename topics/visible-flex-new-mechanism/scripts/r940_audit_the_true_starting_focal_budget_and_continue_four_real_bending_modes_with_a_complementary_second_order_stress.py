"""Audit the starting diameter/focal test and continue true material mode mixtures."""
import json
from fractions import Fraction
from flint import arb,ctx
from scipy.optimize import minimize
from section_bending import *
from certify_complete_areas_and_material_motion import at,lower_initial_diameter,fr

def directed_initial(P,name):
    low=lower_initial_diameter(P,DEN);Q=P/DEN;q=points((101,111),.319)
    ks=curvature(Basis(q,*SH,2).jets(Q))[0];pick=[];out=[]
    for i in np.argsort(-np.max(abs(ks),axis=1)):
        if all(np.linalg.norm((q[i]-u+.5)%1-.5)>.025 for u in pick):pick.append(q[i])
        if len(pick)==8:break
    for uv in pick:
        def value(z):return -np.max(abs(curvature(Basis(z.reshape(1,2)%1,*SH,2).jets(Q))[0]))
        z=minimize(value,uv,method='Nelder-Mead',options={'maxiter':105,'xatol':3.e-11}).x%1
        k,v,U,_=curvature(Basis(z.reshape(1,2),*SH,2).jets(Q));j=int(np.argmax(abs(k[0])))
        a,b=[fr(Fraction(float(y))) for y in v[0,:,j]@U[0]]
        dx,dy,xx,xy,yy=[np.array(at(P,z,DEN,o),object) for o in ((1,0),(0,1),(2,0),(1,1),(0,2))]
        n=np.array([dx[(i+1)%3]*dy[(i+2)%3]-dx[(i+2)%3]*dy[(i+1)%3] for i in range(3)],object)
        det=n@n;n=n/det.sqrt();ds=dx*a+dy*b
        kn=(a*a*(n@xx)+2*a*b*(n@xy)+b*b*(n@yy))/(ds@ds)
        kg=((n@xx)*(n@yy)-(n@xy)**2)/det
        out.append(dict(uv=z.tolist(),tangent=list(map(str,[a,b])),curvature=str(kn),gauss=str(kg),
                        diameter_focal_lower=str((abs(kn)*low/10).lower()),diameter_gauss_lower=str((abs(kg)*(low/10)**2).lower())))
    site=max(out,key=lambda x:float(arb(x['diameter_focal_lower']).mid()))
    bad=bool(arb(site['diameter_focal_lower'])>1)
    print('directed starting focal',name,str(low),site['diameter_focal_lower'],site['uv'],bad,flush=True)
    return dict(name=name,raw_chord_lower=str(low),strict_failure=bad,sites=out)

def continue_four(mesh,raw,size,alpha):
    V=np.stack([Basis(mesh.q,*size,0).jets(v)[:,0] for v in raw]);B=mesh.B.b[0]
    anchors=np.stack([np.concatenate([B.T@(mesh.mu*x[:,j]) for j in range(3)]) for x in V])
    C=np.vstack((mesh.C,anchors));Y=np.vstack((np.zeros((6,4)),np.eye(4)))
    K=(mesh.L.T@mesh.L).tocsc()+alpha*mesh.stiffness()+2.e-9*mesh.M
    lib=splu(bmat([[K,csc_matrix(C.T)],[csc_matrix(C),csc_matrix((len(C),len(C)))]],format='csc'))
    nd=K.shape[0];v=lib.solve(np.vstack((np.zeros((nd,4)),Y)))[:nd].T
    if np.max(abs(C@v.T-Y))>1.e-7:raise ArithmeticError('coarse velocity moments')
    return v

def mixed(mesh,vs):
    gram=vs@mesh.M@vs.T;v=np.linalg.solve(np.linalg.cholesky(gram),vs)
    L=mesh.L;fix=factor((L.T@L).tocsc()+3.e-12*mesh.M,mesh.C)
    forcing=[];Z=[];res=[];ij=[];n=len(v);diag=[mesh.force(b) for b in v]
    for i in range(n):
        for j in range(i,n):
            y=diag[i] if i==j else .5*(mesh.force(v[i]+v[j])-diag[i]-diag[j])
            z=fix(-(L.T@y));ij.append((i,j));forcing.append(y);Z.append(z);res.append(y+L@z)
    forcing=np.asarray(forcing);res=np.asarray(res);Z=np.asarray(Z)
    def coeff(a):return np.array([a[i]*a[j]*(1 if i==j else 2) for i,j in ij])
    def matrix(z):
        A=np.zeros((n,n))
        for (i,j),x in zip(ij,z):A[i,j]=A[j,i]=x
        return A
    C=res@res.T;b=np.array([1./n if i==j else 0. for i,j in ij])
    for _ in range(500):
        vec=np.linalg.eigh(matrix(C@b))[1][:,0];d=coeff(vec)-b
        h=np.clip(-(d@C@b)/max(1.e-30,d@C@d),0,1);b+=h*d
        if h*np.linalg.norm(d)<1.e-13:break
    w=b@res;w/=max(1.e-30,np.linalg.norm(w))
    l=float(np.linalg.eigvalsh(matrix(forcing@w))[0]);p=L.T@w;mf=splu(mesh.M)
    eta=np.linalg.solve(mesh.C@mf.solve(mesh.C.T),mesh.C@mf.solve(p))
    adj=p-mesh.C.T@eta;leak=np.sqrt(max(0.,adj@mf.solve(adj)))
    V=(L@v.T).T;D=V@V.T
    def obj(x):
        a=x/max(np.linalg.norm(x),1.e-30);c=coeff(a)
        return a@D@a+.08*(c@C@c)
    rng=np.random.default_rng(9021);search=[*np.eye(n),*rng.normal(size=(12,n))]
    a=min((minimize(obj,x,method='BFGS',options={'maxiter':170}).x for x in search),key=obj)
    a/=np.linalg.norm(a);c=coeff(a)
    out=dict(rms_first=2*np.sqrt(max(0.,a@D@a)),rms_second=np.sqrt(max(0.,c@C@c)),
             stress_floor=l,adjoint_leak=leak,lower_for_accel_20=max(0.,l-20*leak),
             normalization_eigenvalues=np.linalg.eigvalsh(gram).tolist(),mixture=a.tolist())
    return out,a@v,c@Z

def main():
    ctx.prec=191;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda n:np.load(p/n)
    f,root,phys,_,_,_=receiver(read)
    old=read('periodic_bending_vectors_and_second_order_corrections_of_the_actual_fixed_embedded_torus_section.npz')
    prior=json.loads((p/'three_resolution_rigid_quotiented_linearized_isometry_and_quadratic_compatibility_of_the_fixed_torus_metric.json').read_text())
    q=prior['knot'];checks=[directed_initial(root[q],'h16_section_as_initial'),directed_initial(phys[0],'certified_eight_step_initial')]
    if checks[1]['strict_failure']:raise ArithmeticError('contradicts certified tube')
    use_old=not checks[0]['strict_failure'];K=root[q] if use_old else phys[0];F=K/DEN
    BA=Basis(points((83,91),.277),*SH,1);scale=np.sqrt(area_and_gradient(root[0]/DEN,BA)/area_and_gradient(F,BA))
    cap=true_cap(K);D=scale*cap[0]/cap[1]
    print('original independent complementary stress',next(x['finite_adjoint_test'] for x in prior['systems'] if x['level']==2 and x['alpha']==2.e-7 and x['mode']==0),flush=True)
    if use_old:base=old['velocity_2_1'];size=base.shape[1:3]
    else:
        size=(19,21);origin=Mesh(F,points((51,61),.39),size,scale);v,_,_=modes(origin,2.e-7)
        base=np.stack([origin.vector(z) for z in v])
    data=[];saved={}
    for lev,sz,gr in ((0,(25,27),(59,65)),(1,(33,35),(71,75))):
        work=Mesh(F,points(gr,.271),sz,scale);held=Mesh(F,points((83,91),.643),sz,scale)
        vec=continue_four(work,base,size,9.e-8);a,vel,acc=mixed(held,vec)
        x=held.field(vel);y=held.field(acc);trials=[]
        for sign in (-1.,1.):
            for h in (.015,.04,.09,.18,.3):
                amp=D*sign*h;frames=np.array([state(held,x,y,t*amp,D) for t in np.linspace(0.,1.,9)])
                trials.append([amp,max(1-frames[:,0].min(),frames[:,1].max()-1),frames[:,2].max(),*list(frames[-1,3:]/D)])
        k=min(range(len(trials)),key=lambda j:trials[j][1]+4*max(0.,trials[j][2]-1.)+3*max(0.,.3-min(trials[j][3:])))
        a.update(size=sz,source=('h16' if use_old else 'eight_step_initial'),baseline=state(held,x,y,0,D),chosen=trials[k],trials=trials)
        data.append(a);saved['velocity_'+str(lev)]=held.vector(vel);saved['acceleration_'+str(lev)]=held.vector(acc)
        print('continued four-mode strain, complete finite stress and actual path',lev,a['source'],a['rms_first'],a['rms_second'],a['stress_floor'],a['adjoint_leak'],a['chosen'],flush=True)
    np.savez_compressed(o/'four_mode_physical_spline_bending_mixtures_and_second_order_forces_on_the_tested_initial_surface.npz',**saved)
    report(o,'two_directed_initial_surface_focal_tests_and_a_two_resolution_four_mode_periodic_bending_continuation.json',dict(original_knot=q,checks=checks,use_h16=use_old,scale=scale,trials=data))
if __name__=='__main__':main()
