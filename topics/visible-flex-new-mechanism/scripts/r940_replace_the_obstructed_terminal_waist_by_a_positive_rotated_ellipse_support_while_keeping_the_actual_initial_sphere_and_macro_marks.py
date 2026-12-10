"""A fixed-perimeter terminal support, and its installed complete equal-speed waist movie."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.special import ellipe,ellipeinc
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from r940_build_a_complete_embedded_cartesian_macro_movie_from_the_attained_convex_waist_and_the_true_final_marked_waist import MarkedWaist,TAU,support_modes
from r940_compare_every_waist_marked_terminal_turning_distance_with_short_chord_paths_on_the_same_actual_initial_sphere import lower,common_center_and_normal,R
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import geometry
from r940_measure_the_actual_two_second_forms_and_move_a_whole_cartesian_material_disk_on_the_selected_cap_pair import FinalPair

class Ellipses:
    def __init__(self,p,parameters):
        if isinstance(parameters,dict):
            radius=parameters['radius'];delta=parameters['delta'];self.radius=radius;self.delta=delta;self.e=1-delta**2
            theta=np.asarray(parameters['axes']);w=np.asarray(parameters['fractions'])
            if np.any(w<0) or min(w.shape)==0 or w.sum()<=0 or not 0<delta<1 or radius<=0:raise ValueError('invalid generators')
            w=w/w.sum()*(p.waist.per-TAU*radius)/(4*ellipe(self.e))
            self.angles=np.r_[theta,-theta];self.weights=np.r_[w,w]/2
            return
        radius,delta,tilt,halfwidth=parameters
        self.radius=radius;self.delta=delta;self.angles=np.array([0.,np.pi/2+tilt,np.pi/2-tilt])
        self.e=1-delta**2
        total=(p.waist.per-TAU*radius)/(4*ellipe(self.e))
        narrow=(halfwidth/p.scale[0]-radius-total*delta)/(np.hypot(np.cos(tilt),delta*np.sin(tilt))-delta)
        self.weights=np.array([total-narrow,narrow/2,narrow/2])
        if np.min(self.weights)<=0 or radius<=0 or not 0<delta<1:raise ValueError('invalid convex ellipse combination')
    def evaluate(self,theta,only_arc=False):
        d=self.delta;ang=np.asarray(theta);u=ang[:,None]-self.angles
        c,s=np.cos(u),np.sin(u);v=np.hypot(c,d*s);n=np.exp(1j*ang)
        a=-self.angles
        off=ellipeinc(a,self.e)-self.e*np.sin(a)*np.cos(a)/np.hypot(np.cos(a),d*np.sin(a))
        arc=self.radius*ang+(ellipeinc(u,self.e)-self.e*s*c/v-off)@self.weights
        if only_arc:return arc
        h=self.radius+v@self.weights;hp=-self.e*(s*c/v)@self.weights
        rho=self.radius+d**2*(1/v**3)@self.weights
        return arc,(h+1j*hp)*n,rho
    def material(self,p,u):
        arc=p.waist.S0(u%TAU);lo=np.zeros(len(u));hi=np.full(len(u),TAU)
        for _ in range(52):
            th=(lo+hi)/2;a=self.evaluate(th,True);hi=np.where(a>=arc,th,hi);lo=np.where(a<arc,th,lo)
        a,x,rho=self.evaluate(th)
        if max(abs(a-arc))>2e-10:raise ArithmeticError('arclength error')
        n=np.exp(1j*th)
        return p.scale[0]*x,n,rho

class ChangedWaist(MarkedWaist):
    """The actual acquired waist is exactly the starting waist for this new interpolation."""
    def __init__(self,W,parameters):
        self.terminal=Ellipses(W.M.S.p,parameters)
        super().__init__(W)
        self.convex_data.update(changed_final_disk_radius=float(self.terminal.radius),positive_ellipse_weights=self.terminal.weights.tolist())
    def rim(self,u,s,with_angle=False):
        p=self.p;u=np.asarray(u)%TAU
        if s==0:return super().rim(u,0.,with_angle)
        w=p.w;old=p.waist;S=old.S0(u);q=self.W.q
        modes,bias=support_modes(self.x);rb=(1-modes*modes)*bias
        def initial_arc(th):
            return (1-q)*old.r0(th)+q*old.r1(th)+np.sin(th[:,None]*modes)@(rb/modes)
        lo=np.zeros(len(u));hi=np.full(len(u),TAU)
        for _ in range(55):
            th=(lo+hi)/2
            S1=self.terminal.evaluate(th,True);a=(1-s)*initial_arc(th)+s*S1
            hi=np.where(a>=S,th,hi);lo=np.where(a<S,th,lo)
        if max(abs(a-S))>3e-10:raise ArithmeticError('unclosed changed material circumference')
        n=np.exp(1j*th);T=1j*n
        v=th+old.inv(th)
        for _ in range(3):
            n0,_,_,bd,_,_=geometry(w,v);v-=np.angle(n0/n)/bd
        n0,_,_,_,_,rh=geometry(w,v);_,l,lu,_,_,_=geometry(w,u)
        if max(abs(n0-n))>1e-12:raise ArithmeticError('normal angle inversion')
        xo,ro=old.support(th);a,x1,r1=self.terminal.evaluate(th)
        co=np.cos(th[:,None]*modes);si=np.sin(th[:,None]*modes)
        xstar=(1-q)*w.curve(v,0)+q*xo+(co@bias-1j*(si@(modes*bias)))*n
        rstar=(1-q)*rh[0]+q*ro+co@rb
        rho=(1-s)*rstar+s*r1
        if min(rho)<=0:raise ArithmeticError('nonpositive intermediate curvature radius')
        x=(1-s)*xstar+s*x1
        C=p.scale[0]*np.stack((x,l*T,lu*T-l*l*n/rho),axis=1)
        radial=np.angle(C[:,0]/n)
        if max(abs(radial))>=np.pi/2:raise ArithmeticError('support excludes the origin')
        return (C,th+radial) if with_angle else C

def independent_budget(F,aux,n=77,m=192):
    # This new source uses a different set of spatial rings and keeps the entire table for later shapes.
    u=TAU*np.arange(m)/m;rr,tt=np.meshgrid(np.linspace(1.,.00051,n),u,indexing='ij');tt[1::2]+=np.pi/m
    yy=1-rr.ravel()**2;uu=tt.ravel();points=[]
    for a in range(0,len(yy),140):
        points.extend(F.jets(yy[a:a+140],uu[a:a+140],positions=True)[0][0])
    P=np.asarray(points);pairs=cKDTree(P).query_pairs(.124,output_type='ndarray')
    d=np.linalg.norm(P[pairs[:,0]]-P[pairs[:,1]],axis=1);w=2*R*np.arcsin(d/(2*R))
    A=coo_matrix((np.r_[w,w],(np.r_[pairs[:,0],pairs[:,1]],np.r_[pairs[:,1],pairs[:,0]])),shape=(len(P),len(P))).tocsr()
    dist,prev=dijkstra(A,indices=np.arange(m),return_predecessors=True,directed=False)
    tab=dist[:,:m].copy()
    f,=aux.rglob('all-waist-terminal-tangent-cones-and-actual-initial-short-chord-graph.json')
    old=json.loads(f.read_text())[-1]
    for row in old['best_eligible']:
        i,j=row['mark_indices'];tab[i,j]=tab[j,i]=min(tab[i,j],row['upper'])
    i=0;j=m//2;tab[i,j]=tab[j,i]=min(tab[i,j],old['long_axis'][1])
    return u,yy,uu,P,tab,dist,prev

def screening(F,N,i,j,angles):
    d=F[j]-F[i];length=np.linalg.norm(d,axis=1);ax=np.arctan2(d[:,1],d[:,0]);best=length.copy()
    for dt in angles:
        t=ax+dt;e=np.c_[np.cos(t),np.sin(t),np.zeros(len(t))]
        a=np.arcsin(np.clip(abs(np.sum(N[i]*e,axis=1)),0,1));b=np.arcsin(np.clip(abs(np.sum(N[j]*e,axis=1)),0,1))
        L=(d*e).sum(axis=1)+R*(a+b-np.sin(a)-np.sin(b))
        best=np.where(length>=R*(a+b),np.maximum(best,L),best)
    return best

def generators(theta,axes,d):
    """Per generator: support point and clockwise-origin arclength primitive at fixed normal."""
    H=0.j;S=0.;ec=1-d*d
    n=np.exp(1j*theta)[:,None]
    for alpha in (axes,-axes):
        v=theta[:,None]-alpha
        c=np.cos(v);s=np.sin(v);den=np.hypot(c,d*s)
        H=H+.5*n*(den-1j*ec*s*c/den)
        z=-alpha
        S=S+.5*(ellipeinc(v,ec)-ec*s*c/den-ellipeinc(z,ec)+ec*np.sin(z)*np.cos(z)/np.hypot(np.cos(z),d*np.sin(z)))
    return H,S

def release_support(seed,p,u,P,tab):
    R0,d,tilt,B=seed['params'];base=Ellipses(p,seed['params'])
    axis=np.unique(np.r_[np.linspace(0,np.pi/2,21),np.pi/2-tilt]);w=np.zeros(len(axis))
    w[0]=base.weights[0];w[np.argmin(abs(axis-(np.pi/2-tilt)))]=2*base.weights[1];total=w.sum()
    m=len(u);ii,jj=np.triu_indices(m,1);upper=tab[ii,jj];far=np.linalg.norm(P[ii]-P[jj],axis=1)>.45
    def parameters(t):
        return dict(radius=float(R0),delta=float(d),axes=axis.tolist(),fractions=(t/t.sum()).tolist())
    def status(t):
        C=Ellipses(p,parameters(t));f,n,rho=C.material(p,u)
        F=np.c_[f.real,f.imag,np.zeros(m)];N=np.c_[n.real,n.imag,np.zeros(m)];lo,angle=lower(F,N,ii,jj)
        return float(max((lo[far]-upper[far]))),f,n,rho,lo,angle
    base,*_=status(w);p0=base
    history=[];tr=.08*total
    for _ in range(10):
        loss,f,n,rho,lo,angle=status(w)
        theta=np.angle(n)%TAU
        H,S=generators(theta,axis,d)
        # Implicit fixed-material response: dtheta=-dS/rho, dX=dh_support-rho*i*n*dS/rho.
        Dx=p.scale[0]*(H-1j*n[:,None]*S);dn=-1j*n[:,None]*S/rho[:,None]
        keep=np.flatnonzero(far&(lo-upper>loss-.055))
        if len(keep)>1300:keep=keep[np.argsort((lo-upper)[keep])[-1300:]]
        i=ii[keep];j=jj[keep];e=np.exp(1j*angle[keep])
        rows=[];bounds=[]
        # Include both directional sides at alignment to avoid a spurious derivative at the endpoint cusp.
        for shift in (0.,-.015,.015):
            q=e*np.exp(1j*shift);a=(q.conjugate()*n[i]).real;b=(q.conjugate()*n[j]).real
            la=np.arcsin(np.clip(abs(a),0.,1.));lb=np.arcsin(np.clip(abs(b),0.,1.))
            ok=abs(f[j]-f[i])>=R*(la+lb)
            dot=(q.conjugate()[:,None]*(Dx[j]-Dx[i])).real
            # For signed angle gamma to the normal, d/dtheta (asin|cos gamma|-|cos gamma|)
            # equals -sign(sin gamma*cos gamma)*(1-|sin gamma|). Both ends are tangent-linear where smooth.
            si1=(q.conjugate()*n[i]).imag;si2=(q.conjugate()*n[j]).imag
            k1=-np.sign(si1*a)*(1-abs(si1));k2=-np.sign(si2*b)*(1-abs(si2))
            slope=dot-R*(k1[:,None]*S[i]/rho[i,None]+k2[:,None]*S[j]/rho[j,None])
            value=(q.conjugate()*(f[j]-f[i])).real+R*(la+lb-abs(a)-abs(b))
            rows.extend(np.c_[slope[ok],-np.ones(ok.sum())]);bounds.extend((upper[keep]-value)[ok])
        # Preserve the strict short-axis material lower bound and a strict image diameter difference.
        short=m//4
        Bmax=np.linalg.norm(P[short]-P[3*short])/2-.3*2.06212707232-.001
        rows.extend([np.r_[Dx[short].imag,0.],np.r_[-Dx[0].real,0.]])
        bounds.extend([Bmax-f[short].imag,f[0].real-1.09])
        eq=np.r_[np.ones(len(w)),0.][None,:]
        sol=linprog(np.r_[np.zeros(len(w)),1.],A_ub=np.array(rows),b_ub=np.array(bounds),A_eq=eq,b_eq=[0.],
             bounds=[(max(-v,-tr),tr) for v in w]+[(None,None)],method='highs')
        if not sol.success:break
        best=None
        for a in (1.,.5,.25,.125):
            t=np.maximum(0.,w+a*sol.x[:-1]);t*=total/t.sum()
            z,fnew,*_=status(t)
            if fnew[short].imag<=Bmax+1e-10 and fnew[0].real>1.089999 and z<loss-2e-7 and (best is None or z<best[0]):best=z,t,a
        if best is None:tr*=.35
        else:
            loss,w,a=best;history.append([a,loss]);tr=min(.14*total,tr*1.4)
        if tr<1e-6:break
    return parameters(w),dict(initial_worst_area_length=p0,steps=history)

def endpoint_certificate(root,params):
    from flint import arb,ctx
    from r940_bound_the_true_arclength_inverse_of_the_fixed_macro_waist_on_its_entire_quadrant_and_all_material_seams import I,circle_lookup,trig,ell,cumulative,q,pi
    from r940_enclose_the_winning_off_axis_waist_pair_and_each_short_initial_world_chord_in_the_actual_fifth_cap import ar,hull,out
    ctx.prec=160
    z,=root.rglob('true-015-material-waist-angular-brackets.npz');arc=np.load(z);P=hull(ar(arc['P'][0]),ar(arc['P'][1]))
    if isinstance(params,dict):R0,d=params['radius'],params['delta']
    else:R0,d,tilt,halfwidth=params
    n=65536;tab=circle_lookup(n);ii=np.arange(n+1);h=pi/(2*n)
    co,si=trig(2*ii,n,tab);c,s=trig(2*ii[:-1]+1,n,tab);rad=(h/2).mag()
    c=c+I(-rad,rad);s=s+I(-rad,rad)
    delta=I(d);val=ell(co,si,delta,0)[0];f=ell(c,s,delta,0)[0];a=delta.square()-1
    d2=2*a*(c.square()-s.square());d1=2*a*c*s;fpp=d2/(2*f)-d1.square()/(4*f*f*f)
    eb=cumulative(val,fpp,h).at(-1);E=hull(ar(eb.l),ar(eb.h))
    d=ar(d);r=ar(R0);total=(P-2*arb.pi()*r)/(4*E);scale=2*arb.pi()/P
    if isinstance(params,dict):
        axes=[ar(k) for k in params['axes']];weights=[ar(k) for k in params['fractions']];w=[a/sum(weights)*total for a in weights]
    else:
        g=(ar(tilt).cos()**2+d*d*ar(tilt).sin()**2).sqrt()
        short=(ar(halfwidth)/scale-r-total*d)/(g-d)
        axes=[arb(0),arb.pi()/2-ar(tilt)];w=[total-short,short]
    if not total>0 or any(t<0 for t in w):raise ArithmeticError('nonpositive terminal ellipse weight')
    X=r+sum(k*(t.cos()**2+d*d*t.sin()**2).sqrt() for k,t in zip(w,axes))
    Y=r+sum(k*(t.sin()**2+d*d*t.cos()**2).sqrt() for k,t in zip(w,axes))
    D=arb(206212707232)/10**11
    short0=arb(19885446)/10**7
    mat=short0/2-scale*Y;image=scale*X-D/2
    if not (mat>3*D/10 and image>0 and scale*r>arb(206213)/10**6):raise ArithmeticError('changed waist failed a strict absolute macro or cylinder radius margin')
    return dict(positive_radius=out(scale*r),long_semiaxis=out(scale*X),short_semiaxis=out(scale*Y),
                material_lower=out(mat),image_lower=out(image),reference_diameter_upper=out(D))

def main(root,aux,out):
    out.mkdir(exist_ok=True)
    f,=root.rglob('actual-distributed-global-two-cap-fields.npz');W=FinalPair(root,f);p=W.d.p
    u,y,v,P,tab,dist,prev=independent_budget(W,aux);m=len(u);i,j=np.triu_indices(m,1)
    np.savez_compressed(out/'actual-initial-upper-paths-for-every-new-terminal-waist.npz',upper=tab,mark_to_nodes=dist,predecessors=prev,y=y,u=v)
    upper=tab[i,j];far=np.linalg.norm(P[i]-P[j],axis=1)>.45
    def evaluate(params,full):
        terminal=Ellipses(p,params);x,n,rho=terminal.material(p,u)
        F=np.c_[x.real,x.imag,np.zeros(len(u))];N=np.c_[n.real,n.imag,np.zeros(len(u))]
        L=(lower(F,N,i,j)[0] if full else screening(F,N,i,j,(-.42,-.18,0.,.18,.42)))
        di0=np.linalg.norm(P[m//4]-P[3*m//4]);di1=np.linalg.norm(F[m//4]-F[3*m//4])
        mat=(di0-di1)/2;image=(np.linalg.norm(F[0]-F[m//2])-2.06212707232)/2
        if mat<=.3*2.06212707232 or image<=0:return None
        k=int(np.argmax(L-upper));k2=int(np.argmax(np.where(far,L/upper,0.)))
        return dict(params=params if isinstance(params,dict) else list(params),weight=terminal.weights.tolist(),worst_absolute=float((L-upper)[k]),
                    worst_far_ratio=float(L[k2]/upper[k2]),worst_pair=[int(i[k]),int(j[k])],
                    margins_at_original_winning_pair=[float(L[(i==4)&(j==92)][0]),float(tab[4,92])],
                    material_macro=mat,image_macro=image,sampled_minimum_radius=float(min(rho)*p.scale[0]))
    rows=[]
    for R0 in (.209,.216,.225):
        for d in (.016,.030,.055):
            for angle in (.12,.22,.30,.42,.57):
                for B in (.354,.365,.370,.373):
                    z=evaluate((R0,d,angle,B),False)
                    if z is not None:rows.append(z)
    rows.sort(key=lambda z:(max(0,z['worst_absolute']),z['worst_far_ratio']))
    if not rows:raise ArithmeticError('no preliminary waist retained both macroscopic constraints')
    print('CHANGED TERMINAL SUPPORT FINITE SCREEN',len(rows),rows[0],flush=True)
    final=[evaluate(z['params'],True) for z in rows[:10]]
    refined,history=release_support(final[0],p,u,P,tab)
    trial=evaluate(refined,True)
    if trial is not None:trial['support_updates']=history;final.append(trial)
    for row in final:
        tx,nn,_=Ellipses(p,row['params']).material(p,u)
        X=np.c_[tx.real,tx.imag,np.zeros(m)];N=np.c_[nn.real,nn.imag,np.zeros(m)]
        sites=[]
        for ring in (3,8,17,33,64,75):
            for col in (0,m//16,m//8,m//4):
                node=ring*m+col;v0=common_center_and_normal(dist[:,node],X,N)
                sites.append([node,float(min(v0))])
        row['shared_position_and_normal_slack']=max(z[1] for z in sites);row['interior_tests']=sites
    final.sort(key=lambda z:(max(0,z['worst_absolute'],z['shared_position_and_normal_slack']),z['worst_far_ratio']))
    if not final:raise ArithmeticError('no changed waist retained its two macroscopic bounds')
    raw=out/'changed-terminal-proposals-before-directed-macro-test.json'
    raw.write_text(json.dumps(final))
    selected=None
    for candidate in final:
        try:candidate['directed_axes_macro_and_cylinder']=endpoint_certificate(root,candidate['params'])
        except ArithmeticError as err:
            candidate['directed_refusal']=str(err);raw.write_text(json.dumps(final));continue
        selected=candidate;break
    if selected is None:raise ArithmeticError('none of the retained proposals passed its actual endpoint certificate')
    (out/'changed-true-terminal-waist-on-the-same-114-initial-sphere.json').write_text(json.dumps(dict(selected=selected,full=final,comparison=len(rows))))
    print('CHANGED WHOLE TERMINAL WAIST WITH BOTH ORIGINAL MACROSCOPIC WITNESSES',json.dumps({k:v for k,v in selected.items() if k!='interior_tests'}),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
