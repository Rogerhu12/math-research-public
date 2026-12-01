"""Joint finite Cartesian fitting on a current R940C field, with both moving endpoint packets and three image rims."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
from r940c_full_physical_two_jet_cuts_and_balanced_loads_on_both_material_endpoints import (
    spatial_columns,InitialDiameterChange)
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import FiniteCones, OrderedBallCones
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import select_frame
from r940_two_direction_material_contractions_and_both_moving_spatial_endpoints import both_directions, MaterialSupport
from r940c_true_reference_pose_and_diameter_separation_on_both_moving_spatial_endpoints import diameter_upper
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940c_distances_between_three_moving_spatial_marker_rims import compare, farthest, RADIUS
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class RimSupport:
    """Fixed upper-phase chord direction, all vertex pairs on the opposing rim and its analytic curve envelope."""
    def __init__(self, row, coeff, reverse):
        self.j,self.k = np.array(row['rims'])-1
        self.hi,self.lo = row['source'],row['target']
        if reverse:self.hi,self.lo=self.lo,self.hi
        q=np.asarray(coeff).reshape(60,3)
        Y,_,_=self.hi.read(q)
        size,i,j=farthest(Y[self.j],Y[self.k])
        if size<=0.:raise ValueError('collapsed marked chord')
        self.unit=(Y[self.j,i]-Y[self.k,j])/size
        self.base=self.unit@(self.hi.base[self.j,i]-self.hi.base[self.k,j])
        self.col=(self.hi.col[self.j,i]-self.hi.col[self.k,j])[:,None]*self.unit
        self.indices=(i,j)
        self.scale=max(RADIUS,size)
    def value(self,q):
        c=np.asarray(q).reshape(60,3)
        low=self.base+np.sum(self.col*c)
        x,_,sag=self.lo.read(c)
        val,i,j=farthest(x[self.j],x[self.k])
        if val<=0.:raise ValueError('collapsed opposing marked chord')
        u=(x[self.j,i]-x[self.k,j])/val
        jac=(self.lo.col[self.j,i]-self.lo.col[self.k,j])[:,None]*u
        # Positive slack is a deficit. The small design margin is measured relative to
        # the named curves; the independent terminal measurements use the actual zero-gap test.
        return ((val+2*sag-low)/self.scale+.0002,((jac+2*self.lo.sag_support(c)-self.col)/self.scale).ravel())


class LabelChord:
    """A balanced two-label displacement lower for every orthogonal fit, including a rigid starting packet."""
    def __init__(self, X,Y,B0,B1,i,j,back):
        A,C,JA,JC=(Y,X,B1,B0) if back else (X,Y,B0,B1)
        self.a=A[i]-A[j];self.c=C[i]-C[j]
        self.ja=JA[i]-JA[j];self.jc=JC[i]-JC[j]
        length=float(np.linalg.norm(self.c))
        if length<=0.:raise ValueError('the chosen phase chord is collapsed')
        self.unit=self.c/length
    def value(self,dq):
        q=np.asarray(dq).reshape(60,3)
        a=self.a+self.ja@q
        n=float(np.linalg.norm(a));v=a/n if n else np.zeros(3)
        lower=.5*(self.unit@(self.c+self.jc@q)-n)
        return lower,.5*(self.jc[:,None]*self.unit-self.ja[:,None]*v).ravel()

def fit_blocks(observations,D,growth):
    normal=np.eye(60)*1.e-10;right=np.zeros((60,3));cones=[]
    for y,g,ref,B,pairs in observations:
        E,k,pr,L,_=spectra(y,g)
        Z=spatial_columns(B)
        sphere=FiniteCones(y,Z,L,pr,.1*D,growth)
        partners=set((int(i),int(j)) for i,j in pairs if i!=j)
        partners|={(j,i) for i,j in list(partners)}
        contact=OrderedBallCones(y,Z,partners,D,growth)
        cones.append((sphere,contact))
        T,H,L,W,G,_,_=select_frame(y,ref,g,D)
        e=np.max(abs(E),axis=1);c=.1*D*np.max(abs(k),axis=1)
        wt=np.sqrt((.20+np.minimum(5.,e)+3*np.minimum(3.,np.maximum(c-.85,0.)))/len(y))
        for a,b,fac in ((L@B[:,1:3],T,1.),(W@(B[:,3:]-G@B[:,1:3]),H,.045*D)):
            a=(a*(fac*wt[:,None,None])).reshape(-1,60)
            b=(b*(fac*wt[:,None,None])).reshape(-1,3)
            normal+=a.T@a;right+=a.T@b
    scale=np.maximum(.016,np.sqrt(np.diag(normal)))
    factor=cho_factor(normal/scale[:,None]/scale[None,:]+.04**2*np.eye(60))
    return cones,(cho_solve(factor,right/scale[:,None])/scale[:,None]).ravel()


@measured('C_current_physical_rim_separation_and_both_material_packets_with_true_Gram_curvature_and_ordered_ball_steps')
def proposals(observations, packets, diameter_rows, D, model, q0, rim_pairs, trust=.05):
    q0=np.asarray(q0,float).reshape(60,3)
    growth=InitialDiameterChange(diameter_rows) if np.any(diameter_rows) else None
    cones,recovery=fit_blocks(observations,D,growth)
    supports=[]
    for phase,X,Y,B0,B1 in packets:
        weights,_=both_directions(X,Y,D)
        # Packet scalar rows are [material,60]. Expand positions only, avoiding six empty jet slots.
        if B0.ndim!=2 or B1.shape!=B0.shape:raise ValueError('both moving endpoint packets need the same scalar position rows')
        Ax=(B0[:,None,:,None]*np.eye(3)[None,:,None,:]).reshape(len(B0),3,180)
        Ay=(B1[:,None,:,None]*np.eye(3)[None,:,None,:]).reshape(len(B1),3,180)
        for back,w in weights:
            if np.any(w):
                m=MaterialSupport(w,back,X,Y,Ax,Ay)
                supports.append((m.value(np.zeros(180))[0],phase,m))
        for data,back in ((X,True),(Y,False)):
            size,i,j=farthest(data,data)
            if size>0.:
                m=LabelChord(X,Y,B0,B1,i,j,back)
                supports.append((m.value(np.zeros(180))[0],phase,m))
    supports.sort(key=lambda x:-x[0])
    if not supports:raise ValueError('a labelled displacement direction requires at least one actual packet')
    # Use two different physical times whenever possible, while keeping every selected
    # row a valid lower bound for its own time and for both orthogonal components.
    mate=[supports[0]]
    for item in supports[1:]:
        if item[1]!=mate[0][1]:
            mate.append(item);break
    marks=[]
    for left,right in rim_pairs:
        cmp=compare(left,right,q0)
        if not cmp['results']:continue
        def quality(row):
            n=np.linalg.norm(row['gradient'])
            return (row['raw_gap']/max(RADIUS,row['lower']),n/max(RADIUS,row['lower']))
        best=sorted(cmp['results'],key=quality,reverse=True)[:2]
        for row in best:
            for swap in (False,True):
                mark=RimSupport(row,q0,swap);marks.append((mark.value(q0)[0],mark))
    marks.sort(key=lambda x:x[0])
    if not marks:raise ValueError('the three nondegenerate upper rims must share a physical evaluation')
    choices=[('whole_Gram_and_reach',None,None),('whole_Gram_and_material',mate[0],None),
             ('whole_Gram_material_and_named_image',mate[0],marks[0][1]),
             ('opposing_image_loading',mate[-1],marks[min(1,len(marks)-1)][1])]
    names=[];offers=[('current_frame_and_second_form',recovery.reshape(60,3))]
    for name,load,mark in choices:
        def rows(dx):
            for k,b in cones:
                yield from k.maxima(dx)
                r=b.maximum(dx)
                if r is not None:yield r
            if load is not None:
                val,jac=load[2].value(dx)
                upper,du=diameter_upper(model,q0+dx.reshape(60,3),True)
                yield 3,(.3*upper-val)/D,(.3*du.ravel()-jac)/D
            if mark is not None:
                val,jac=mark.value(q0+dx.reshape(60,3))
                yield 4,val,jac
        cols=180;rows_lp=[];rhs=[]
        for i in range(cols):
            for sign in (-1.,1.):
                a=np.zeros(2*cols+5);a[i]=sign;a[cols+5+i]=-1.
                rows_lp.append(a);rhs.append(sign*np.clip(recovery[i],-trust,trust))
        obj=np.r_[np.zeros(cols),1.,5.,24.,2.2,.16,np.full(cols,.016/cols)]
        prog=np.zeros(cols);actual=[];best=None
        for turn in range(12):
            values=list(rows(prog));peak=np.array([max((v for kind,v,_ in values if k==kind),default=0.) for k in range(5)])
            loss=float(obj[cols:cols+5]@np.maximum(peak,[0.,-.025,0.,0.,0.]))
            actual.append([loss,*peak])
            if turn and (best is None or loss<best[0]):best=loss,prog.copy()
            for k,v,dv in values:
                if v<peak[k]-.026*max(.002,abs(peak[k])):continue
                a=np.zeros(2*cols+5);a[:cols]=dv;a[cols+k]=-1.
                rows_lp.append(a);rhs.append(dv@prog-v)
            res=linprog(obj,A_ub=np.stack(rows_lp),b_ub=rhs,
                bounds=[(-trust,trust)]*cols+[(0,None),(-.025,None),(0,None),(0,None),(0,None)]+[(0,None)]*cols,method='highs')
            if not res.success:break
            new=res.x[:cols]
            if np.max(abs(new-prog))<1.e-9:
                prog=new;break
            prog=new
        values=list(rows(prog))
        peak=[max((v for kind,v,_ in values if k==kind),default=0.) for k in range(5)]
        loss=float(obj[cols:cols+5]@np.maximum(peak,[0.,-.025,0.,0.,0.]))
        if best is None or loss<best[0]:best=loss,prog.copy()
        offers.append((name,best[1].reshape(60,3)))
        names.append(dict(name=name,iterations=actual,final_model_loss=best[0],
             labelled_phase=None if load is None else load[1],rims=None if mark is None else [int(mark.j+1),int(mark.k+1)],
             high_phase=None if mark is None else mark.hi.beta,upper_phase=None if mark is None else mark.lo.beta))
    return offers,names
