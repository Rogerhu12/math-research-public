"""Material boundary-flux matrices and constructive relative rigid poses for two actual closed cap traces."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import (
    LENGTH,TUBE0,TUBE1,native_labels,sphere_rows,compose,unfold)
from r940c_bipolar_green_fields_and_single_pole_regular_cartesian_positions import sphere
from r940b_noncommuting_material_shears_and_full_rigid_registration_for_the_two_cap_packets import moved
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def streams(u,p,modes):
    # chi has winding one in the increasing p-coordinate. Each other potential is single-valued.
    z=np.zeros_like(u);o=np.ones_like(u)
    du=[z,o,1.-2.*u];dp=[o/(2.*np.pi),z,z]
    for k in range(1,modes+1):
        for a,da in ((1.-u,-o),(u,o),(4.*u*(1.-u),4.-8.*u)):
            co,si=np.cos(k*p),np.sin(k*p)
            du.extend((da*co,da*si));dp.extend((-k*a*si,k*a*co))
    return np.stack((np.stack(du,axis=1),np.stack(dp,axis=1)),axis=1)


def round_chart(u,p):
    width=LENGTH-1.16-.32;s=.32+width*u
    return sphere(s*np.pi/LENGTH,p,np.full_like(s,width*np.pi/LENGTH),np.zeros_like(s))


def fixed_metric(shell,S):
    names,rp=native_labels(S[:,0]);K=sphere_rows(names,*rp.T)
    X=np.empty_like(S);zero=np.zeros((shell.fields.count+4+len(shell.data['ambient_widths']),3))
    for name in np.unique(names):
        ix=np.flatnonzero(names==name);r,p=rp[ix].T
        X[ix]=shell.regular_native(name,r,p,(r==0.)&(name in ('lower-flat','upper-disk')),np.eye(3),zero)
    Y=compose(X,*unfold(S,K));T=Y[:,1:3]
    return T@T.swapaxes(1,2)


class BoundaryBudget:
    @measured('B1_two_cap_stream_test_integrals_on_the_same_true_fixed_metric_and_both_marked_spatial_traces')
    def __init__(self,shell,t,maps,read_raw,rules):
        radial,angles,harmonics,offset=rules;self.rules=rules
        ng,weights=np.polynomial.legendre.leggauss(radial);p=2.*np.pi*(np.arange(angles)+offset)/angles
        w_p=2.*np.pi/angles;lo=.32;hi=LENGTH-1.16;cuts=(np.array((lo,TUBE0,TUBE1,hi))-lo)/(hi-lo)
        G=None;area=0.
        for a,b in zip(cuts[:-1],cuts[1:],strict=True):
            ss=(a+b)/2.+(b-a)*ng/2.;u,P=np.meshgrid(ss,p,indexing='ij');u=u.ravel();P=P.ravel()
            ds=np.repeat(weights*(b-a)*.5*w_p,angles)
            S=round_chart(u,P);old=moved(S,t,maps,True) if maps else S;h=fixed_metric(shell,old)
            den=np.linalg.det(h)
            if not np.isfinite(den).all() or den.min()<=0.:raise ArithmeticError('nonpositive pulled material integration cell')
            rho=np.sqrt(den)*ds;area+=rho.sum();A=streams(u,P,harmonics);L=np.linalg.cholesky(h)
            W=np.linalg.solve(L,A);part=np.einsum('n,nik,nil->kl',rho,W,W,optimize=True)
            G=part if G is None else G+part
        self.area=float(area);G=(G+G.T)*.5
        self.factor=cho_factor(G[1:,1:],lower=True);self.h=cho_solve(self.factor,G[1:,0]);self.q=float(G[0,0]-G[0,1:]@self.h)
        if not self.q>0.:raise ArithmeticError('singular trial winding stream after periodic elimination')
        self.boundary=[];self.varea=[];self.means=[]
        for omega in (0.,1.):
            us=np.full_like(p,omega);S=round_chart(us,p);Y=read_raw(S,t);line=streams(us,p,harmonics)[:,1]
            self.varea.append(.5*w_p*np.sum(np.cross(Y[:,0],Y[:,2]),axis=0))
            J=w_p*Y[:,0].T@line;self.boundary.append(J[:,1:]);self.means.append(J[:,0]-J[:,1:]@self.h)
    def form(self,R,eta):
        s=(1.+eta)*self.area;B=R[1]@self.varea[1]-R[0]@self.varea[0]
        J=R[1]@self.boundary[1]-R[0]@self.boundary[0]
        C=J@cho_solve(self.factor,J.T)
        H=s*np.eye(3)-np.outer(B,B)/s-C
        return (H+H.T)*.5
    def candidates(self,R,pivots,marker_x,initial,D,eta):
        H=self.form(R,eta);ev,V=np.linalg.eigh(H)
        if ev[0]<0. or not np.isfinite(ev).all():return None
        mat=self.q*ev;roots=np.sqrt(mat)
        m=np.array(self.means);center=np.stack([pivots[i]+R[i]@(m[i]-pivots[i]) for i in (0,1)])
        previous=center[1]-center[0]
        b=R[1]@(marker_x[1]-m[1])-R[0]@(marker_x[0]-m[0]);z=V.T@b
        # Minimize |b+v| over the ellipsoid, including a numerically degenerate flat axis.
        live=mat>0.;v=np.zeros(3);v[live]=-z[live]
        if np.sum(v[live]**2/mat[live])>1.:
            def eq(lam):return np.sum(mat[live]*(z[live]/(lam+mat[live]))**2)-1.
            up=max(1.,np.linalg.norm(z)*roots.max())
            while eq(up)>0.:up*=2.
            lam=brentq(eq,0.,up);v[live]=-mat[live]*z[live]/(mat[live]+lam)
        directions=[('shortest',V@v)]
        # Every directional proposal lies inside the actual numerical ellipsoid. Exact
        # maximization over e is unnecessary to select a genuinely large trial.
        pts=[V[:,i]*sign for i in range(3) for sign in (-1.,1.)];norm=np.linalg.norm(b)
        if norm>0.:pts.extend((b/norm,-b/norm))
        for e in pts:
            for _ in range(6):
                den=np.sqrt(max(0.,self.q*(e@H@e)))
                if den<=1.e-15:break
                v=self.q*H@e/den;new=b+v;n=np.linalg.norm(new)
                if n<=1.e-12:break
                e=new/n
            else:directions.append(('directional_long',v))
        output=[]
        for kind,v in directions:
            dl=(v-previous)/2.
            end=b+v;chord=float(np.linalg.norm(end));lb=.5*abs(chord-initial)/D
            output.append(dict(kind=kind,shifts=np.stack((-dl,dl)),chord=chord,lower_ratio_from_chord=lb,
                center_change=float(np.linalg.norm(dl)),flux_min_eigenvalue=float(ev.min()),eta=eta))
        return output
    def short(self):return dict(rule=self.rules,area=self.area,inverse_capacity_trial=self.q,boundary_means=self.means,
                                oriented_boundary_area_vectors=self.varea,certified_integral_enclosures=False)


@measured('B1_full_relative_cap_rotations_and_center_vectors_selected_from_the_two_measured_flux_matrices')
def pick(first,second,pivots,marker_x,initial,D):
    arm=marker_x[1]-marker_x[0]
    if np.linalg.norm(arm)==0.:arm=pivots[1]-pivots[0]
    if np.linalg.norm(arm)==0.:
        return [],dict(no_distinct_measured_axis=True,first_rule=first.short(),second_rule=second.short())
    e=arm/np.linalg.norm(arm)
    t=np.eye(3)[np.argmin(abs(e))];t=t-e*(e@t);t/=np.linalg.norm(t);n=np.cross(e,t)
    choices=[];lower={}
    for eta in (.065,.19,.53,1.1):
        for j,axis in enumerate((e,t,n,(e+t)/np.sqrt(2.),(e+n)/np.sqrt(2.))):
            for angle in (0.,.36,-.52,.83,-1.05,1.4):
                for left,right in ((-.5,.5),(0.,1.)):
                    w=np.stack((left*angle*axis,right*angle*axis));R=Rotation.from_rotvec(w).as_matrix()
                    trial=first.candidates(R,pivots,marker_x,initial,D,eta)
                    if trial is None:continue
                    # Retain a second-rule residual for these very same cap poses and translations.
                    H=second.form(R,eta);mm=np.array(second.means)
                    ctr=np.stack([pivots[i]+R[i]@(mm[i]-pivots[i]) for i in (0,1)])
                    for row in trial:
                        final=ctr+row['shifts'];vv=final[1]-final[0]
                        margin=float(np.linalg.eigvalsh(H-np.outer(vv,vv)/second.q).min())
                        low=row['lower_ratio_from_chord'];move=row['center_change']/D
                        score=12.*max(0.,.305-low)+.25*move+.07*abs(angle)+.35*eta+max(0.,-margin)/second.area
                        spec=dict(row,rotvec=w,second_rule_margin=margin,rotation_axis=j,pose_score=score)
                        band=('wide' if low>=.3 else 'small',row['kind'])
                        if band not in lower or score<lower[band][0]:lower[band]=(score,spec)
                    choices.append(eta)
    return [v[1] for v in sorted(lower.values(),key=lambda v:v[0])],dict(testable_rotation_and_budget_pairs=len(choices),
            first_rule=first.short(),second_rule=second.short(),exact_continuous_attainment_certified=False)
