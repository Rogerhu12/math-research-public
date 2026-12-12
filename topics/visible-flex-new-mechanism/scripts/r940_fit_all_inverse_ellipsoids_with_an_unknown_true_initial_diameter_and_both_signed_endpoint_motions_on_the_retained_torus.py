"""Fit both physical endpoint matrices and an entire rolling inverse-matrix path on a single fixed torus metric."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import homogeneous_physical_chart as direct
import inverse_diameter_tube as proof
import released_ellipsoid_matrices as physical
from actual_homogeneous_ellipsoid_input import MATRIX_RUN,MATRIX_ZIP

OUT='joint_inverse_matrices_true_diameter_and_two_signed_motions_on_the_returned_rolling_torus.json'
PAR='joint_inverse_matrix_physical_movie_with_its_own_initial_diameter_and_final_shape.npz'
UNIT=1<<21

def fractions(M,unit):
    return np.array([[F(int(v),unit) for v in row] for row in M],dtype=object)

def flatten(M):
    return np.array([M[i,j] for i,j in physical.IJ])
def dual(M):
    return np.array([(1 if i==j else 2)*M[i,j] for i,j in physical.IJ],float)
def square_root(M):
    val,V=np.linalg.eigh(M)
    if val.min()<=0:raise ValueError('nonpositive reference shape')
    return (V*np.sqrt(val))@V.T
def signs(M):
    val,V=np.linalg.eigh(M)
    return (V*np.maximum(val,0))@V.T,(V*np.maximum(-val,0))@V.T

class Problem:
    def __init__(self,n,tolerance,oldcap):
        self.n=n;self.e=tolerance;self.c=oldcap;self.rows=[];self.cols=[];self.val=[];self.rhs=[]
    def line(self,pieces,s,epigraph,b):
        i=len(self.rhs)
        for j,v in pieces:
            for k in np.flatnonzero(v):
                self.rows.append(i);self.cols.append(8*j+k);self.val.append(float(v[k]))
        if s:self.rows.append(i);self.cols.append(8*self.n);self.val.append(float(s))
        if epigraph:self.rows.append(i);self.cols.append(8*self.n+1);self.val.append(-1.)
        self.rhs.append(float(b))
    def metric(self,tm,T,q,x,nodes,fixed,price,limit):
        weights=physical.weights(nodes,4*tm)
        A=sum(w*physical.unflatten(x[j,:6]) for j,w in weights)
        A0=sum(w*physical.unflatten(fixed[j,:6]) for j,w in weights)
        Q=np.linalg.inv(A);Q0=np.linalg.inv(A0)
        G=T@Q@T.swapaxes(1,2);ev,V=np.linalg.eigh(G)
        ix=int(np.argmin(ev[:,0]));iy=int(np.argmax(ev[:,1]))
        direct.append(price,(ev[ix,0],ev[iy,1],[tm,q[ix].tolist()],[tm,q[iy].tolist()]))
        # Upper Gram: U=(1+e)I. Inspect the actual worst eigenvectors of the 3x3 PSD window.
        Tt=T.swapaxes(1,2);H=Tt@T/(1+self.e)-A;lam,V=np.linalg.eigh(H)
        for m in np.argsort(-lam[:,-1])[:limit]:
            v=V[m,:,-1];vec=np.r_[-physical.quadratic_rows(v),0.,0.]
            self.line([(j,w*vec) for j,w in weights],0,True,-float((T[m]@v)@(T[m]@v))/(1+self.e))
        # Freeze only the two normal components of the right inverse using the reference path.
        Z=Q0@Tt@np.linalg.inv(T@Q0@Tt)
        lo=Z.swapaxes(1,2)@A@Z
        vals,V=np.linalg.eigh(lo)
        for m in np.argsort(-vals[:,-1])[:limit]:
            v=Z[m]@V[m,:,-1];vec=np.r_[physical.quadratic_rows(v),0.,0.]
            self.line([(j,w*vec) for j,w in weights],0,True,1/(1-self.e))
    def geometry(self,x,s,initial_chords):
        gap=0.
        for j,row in enumerate(x):
            A=physical.unflatten(row[:6]);a,h=row[6:8];vals,V=np.linalg.eigh(A)
            self.line([(j,np.r_[-physical.quadratic_rows(V[:,0]),1.,0.])],0,False,0.)
            self.line([(j,np.r_[physical.quadratic_rows(V[:,-1]),0.,-1.])],0,False,0.)
            v,R=np.linalg.eigh(np.array([[self.c**2*a,h],[h,s]]));p,q=R[:,0]
            self.line([(j,np.r_[np.zeros(6),-self.c**2*p*p,-2*p*q])],-q*q,False,0.)
            gap=max(gap,a-vals[0],vals[-1]-h,-v[0])
        A=physical.unflatten(x[0,:6])
        S=s*initial_chords[:,:,None]*initial_chords[:,None,:]-A
        vals,V=np.linalg.eigh(S)
        for i in np.argsort(-vals[:,-1])[:12]:
            y=V[i,:,-1];self.line([(0,np.r_[-physical.quadratic_rows(y),0.,0.])],(initial_chords[i]@y)**2,False,0.)
        return max(gap,float(vals[:,-1].max()))
    def solve(self,box):
        M=sparse.csr_matrix((self.val,(self.rows,self.cols)),shape=(len(self.rhs),8*self.n+2))
        fit=linprog(np.r_[np.zeros(8*self.n+1),1.],A_ub=M,b_ub=self.rhs,bounds=box+[(-.15,2.)],method='highs')
        return (fit.x[:-2].reshape(self.n,8),float(fit.x[-2])) if fit.success else None

def marker_windows(data,Astar):
    ref=[np.linalg.inv(A) for A in Astar];root=[square_root(Q) for Q in ref]
    windows=[]
    for C,sg in zip(data[0],(1,-1)):
        X,Y,H=[np.asarray(v,float) for v in C]
        u,sv,_=np.linalg.svd(root[1]@H@root[0])
        S=(u*(sv+1.e-13))@u.T;R=np.linalg.inv(root[1]);U=R@S@R;V=H.T@np.linalg.solve(U,H)
        correction=4*sv[-1] if sg*proof.signs.determinant(C[2])<0 else 0.
        windows.append(([signs(X-V),signs(Y-U)],correction,H))
    def add(cuts,x,s):
        actual=[physical.unflatten(x[j,:6]) for j in (0,len(x)-1)]
        for Ws,corr,H in windows:
            bound=0.;grad=[]
            # The reflected-sign correction uses a 6x6 affine block with both lower
            # matrix tangents. Its hypograph is convex, and the bound agrees at the anchor.
            zgrad=[np.zeros((3,3)),np.zeros((3,3))]
            if corr>0:
                lower=[2*ref[k]-ref[k]@actual[k]@ref[k] for k in range(2)]
                positive=True
                for k,L in enumerate(lower):
                    ev,E=np.linalg.eigh(L);e=E[:,0]
                    if ev[0]<=1.e-9:
                        v=ref[k]@e;row=physical.quadratic_rows(v)
                        cuts.line([((0,len(x)-1)[k],np.r_[row,0.,0.])],0.,False,2*e@ref[k]@e-1.e-9)
                        positive=False
                if not positive:continue
                R0,R1=[square_root(L) for L in lower]
                left,sv,right=np.linalg.svd(R1@H@R0);small=sv[-1];bound+=4*small
                for k,v in enumerate((right[-1],left[:,-1])):
                    y=ref[k]@np.linalg.solve((R0,R1)[k],v)
                    zgrad[k]=-2*small*np.outer(y,y)
            for k in (0,1):
                Q=np.linalg.inv(actual[k]);pos,neg=Ws[k];Qs=ref[k]
                bound+=np.trace((2*Qs-Qs@actual[k]@Qs)@pos)-np.trace(Q@neg)
                g=-Qs@pos@Qs+Q@neg@Q+zgrad[k]
                grad.append(-dual(g))
            value=.09/s-bound;ds=-.09/s**2
            pieces=[(j,np.r_[grad[k],0.,0.]) for k,j in enumerate((0,len(x)-1))]
            rhs=ds*s+sum(grad[k]@x[j,:6] for k,j in enumerate((0,len(x)-1)))-value
            cuts.line(pieces,ds,False,rhs-1.e-10)
        z=np.asarray(data[1],float);y=ref[1]@z;lower=2*z@y-y@actual[1]@y;row=physical.quadratic_rows(y)
        ds=-1/s**2;value=1/s-lower
        cuts.line([(len(x)-1,np.r_[row,0.,0.])],ds,False,row@x[-1,:6]+ds*s-value-1.e-10)
    return add

def exact_matrices(x,anisotropy):
    A=[]
    for j,row in enumerate(x):
        M=physical.unflatten(row[:6])
        if j==0:
            # Preserve an exactly priced rational similarity when the all-space affine transfer
            # bound cannot certify a new anisotropic initial wave.
            length=F(max(1,round(UNIT/np.sqrt(np.linalg.eigvalsh(M).mean()))),UNIT)
            scalar=proof.eye()/length**2
            M=fractions(np.rint(M*UNIT).astype(np.int64),UNIT)
            M=(1-anisotropy)*scalar+anisotropy*M
        else:
            M=fractions(np.rint(M*UNIT).astype(np.int64),UNIT)
        proof.inverse(M);A.append(M)
    return A

def actual_price(frames,q,As,nodes):
    numeric=[np.asarray(A,float) for A in As];out=direct.blank()
    for t,T in frames:
        A=sum(w*numeric[j] for j,w in physical.weights(nodes,4*t));G=T@np.linalg.inv(A)@T.swapaxes(1,2);ev=np.linalg.eigvalsh(G)
        i=int(np.argmin(ev[:,0]));j=int(np.argmax(ev[:,1]));direct.append(out,(ev[i,0],ev[j,1],[t,q[i].tolist()],[t,q[j].tolist()]))
    return out

def metadata(A):
    return [[str(x) for x in flatten(M)] for M in A]

def main():
    ctx.prec=220;proof.check_signed();p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,d,tau,field,sha,oldnodes,B,ep,kind,W,chart,mat=direct.endpoints_and_source(p)
    nodes,base=direct.make_nodes(oldnodes,B);I=proof.eye();original=[]
    for row in base:
        P=I+physical.unflatten(np.array([F(int(v),direct.BASE) for v in row[:6]],dtype=object));original.append(proof.inverse(P))
    x=[]
    for A in original:
        a,h=proof.spectra(A);x.append(np.r_[np.asarray(flatten(A),float),float(a),float(h)])
    x=np.asarray(x);parent=json.loads((p/direct.REPORT).read_text());raw=parent['trials'][parent['selected']];cap=F(*raw['endpoint']['D_rational'])
    cert=physical.law.parent.certified;cert.DEN=d;physical.law.DEN=d
    old_metadata=json.loads((p/physical.law.parent.OUT).read_text())
    _,witness=physical.small_witnesses(K,cap,old_metadata);data=proof.signs.marked_endpoint_data(cert,K[0],K[-1],witness)
    _,feet=cert.diameter_lower(K[0]);proof.prepare_diameter()
    q0=physical.law.grid((83,89),.173);pts=physical.law.Basis(q0,*physical.law.SH,0).jets(K[0]/d)[:,0]
    from scipy.spatial import ConvexHull,distance
    ids=ConvexHull(pts).vertices;v=pts[ids];D=distance.cdist(v,v);nlong=min(600,D.size);rr,cc=np.unravel_index(np.argpartition(D.ravel(),-nlong)[-nlong:],D.shape)
    chords=np.vstack([v[rr]-v[cc],np.asarray(cert.exact_point(K[0],feet[0]),float)-np.asarray(cert.exact_point(K[0],feet[1]),float)])
    q=np.vstack([physical.EARLY,physical.law.grid((37,41),.313),physical.law.grid((31,37),.547)])
    qcheck=np.vstack([q,physical.law.grid((53,59),.719),physical.law.grid((41,43),.113)])
    times=np.unique(np.r_[nodes/4,np.arange(0,436.,6),np.arange(.25,435.,13),.9998779296875])
    gt=np.unique(np.r_[times,np.arange(0,436.,3),np.arange(.5,435.,9)])
    T=list(physical.build_frames(K,d,field,q,W(q),times));C=list(physical.build_frames(K,d,field,qcheck,W(qcheck),gt))
    rawprice=actual_price(C,qcheck,original,nodes)
    # Also compare the genuine original arithmetic covariance path on exactly the same sites.
    native=[proof.inverse(A) for A in original]
    def arithmetic(frames,sites):
        out=direct.blank();forms=[np.asarray(P,float) for P in native]
        for t,Z in frames:
            P=sum(w*forms[j] for j,w in physical.weights(nodes,4*t));ev=np.linalg.eigvalsh(Z@P@Z.swapaxes(1,2))
            i=ev[:,0].argmin();j=ev[:,1].argmax();direct.append(out,(ev[i,0],ev[j,1],[t,sites[i].tolist()],[t,sites[j].tolist()]))
        return out
    arithmetic_price=arithmetic(C,qcheck);cur=min(rawprice['peak'],arithmetic_price['peak']);s0=1/float(cap)**2
    report=dict(finished=False,source=MATRIX_RUN,archive=MATRIX_ZIP,kind=kind,base_world_sha=sha,base=arithmetic_price,
        harmonic_interpolation=rawprice,candidates=[],accepted=[],selected=None)
    dest=o/OUT
    def save():dest.write_text(json.dumps(report))
    save();bank=[]
    for trust,decrement in ((.012,.002),(.025,.004),(.04,.008),(.033,.005),(.06,.007)):
        cuts=Problem(len(nodes),max(.001,cur-decrement),float(cap));add_marks=marker_windows(data,[physical.unflatten(x[j,:6]) for j in (0,len(x)-1)])
        def initial_price():return direct.blank()
        for t,Z in T:cuts.metric(t,Z,q,x,nodes,x,initial_price(),2)
        for t,Z in C:cuts.metric(t,Z,qcheck,x,nodes,x,initial_price(),1)
        cuts.geometry(x,s0,chords);add_marks(cuts,x,s0);box=[]
        for row in x:
            box.extend([(v-trust,v+trust) for v in row[:6]])
            box.extend([(max(.35,row[6]-2*trust),row[6]+2*trust),(max(.35,row[7]-2*trust),row[7]+2*trust)])
        box.append((max(.09,s0-.025),min(.28,s0+.025)));proposal=None
        for turn in range(10):
            ans=cuts.solve(box)
            if ans is None:break
            trial,ds=ans;proposal=trial;gap=cuts.geometry(trial,ds,chords);add_marks(cuts,trial,ds)
            ex=initial_price()
            for t,Z in T:cuts.metric(t,Z,q,trial,nodes,x,ex,1)
            if gap<1.e-9 and ex['peak']<cur-1.e-8:break
        if proposal is None:continue
        best=None
        for gain in (1.,.5,.25):
            y=(1-gain)*x+gain*proposal
            for axial in (F(1),F(1,4),F(0)):
                A=exact_matrices(y,axial);Q0=proof.inverse(A[0]);lo,hi=proof.spectra(A[0])
                preliminary=actual_price(C,qcheck,A,nodes)
                newcap,Dproof=proof.diameter(K[0],d,cap,Q0,feet,cert,48)
                chosen,factors=proof.correct_nodes(A,newcap,cap)
                row=dict(gain=gain,initial_anisotropy=str(axial),initial_matrix=metadata([A[0]])[0],new_diameter=str(newcap),diameter_proof=Dproof,preliminary=preliminary,raw_inverse_matrices=metadata(A),initial_transfer=bool(chosen is not None))
                report['candidates'].append(row);ic=len(report['candidates'])-1
                if chosen is None:
                    row['unadjusted_endpoint']=proof.endpoint(data,Q0,proof.inverse(A[-1]),newcap)
                    save();continue
                exact=proof.endpoint(data,proof.inverse(chosen[0]),proof.inverse(chosen[-1]),newcap)
                row.update(endpoint=exact,interior_inverse_multipliers=factors)
                if not exact['valid']:save();continue
                value=actual_price(C,qcheck,chosen,nodes);row['price']=value;save()
                if value['peak']<cur-1.e-9 and (best is None or value['peak']<best[0]):best=(value['peak'],chosen,ic,newcap,value)
        save()
        if best is None:continue
        cur,A,ic,newcap,value=best;s0=1/float(newcap)**2
        for j,M in enumerate(A):
            a,h=proof.spectra(M);x[j]=np.r_[np.asarray(flatten(M),float),float(a),float(h)]
        bank.append((ic,A,newcap));report['accepted'].append(ic);print('actual two-end inverse movie, exact both macros and full affine rolling transfer',ic,cur,flush=True)
    # If the conservative affine transfer failed only at the initial matrix, first
    # try a stronger *actual old surface* radius on just the initial physical interval.
    # All later inverse matrices can already be certified at the ordinary radius.
    import os,time
    import physical_bottleneck as geometry
    candidates=[]
    for ic,row in enumerate(report['candidates']):
        if row['initial_transfer']:continue
        A=[physical.unflatten(np.array([F(v) for v in a],dtype=object)) for a in row['raw_inverse_matrices']]
        newcap=F(row['new_diameter'])
        true,factors=proof.correct_nodes(A,newcap,cap,release_initial=True)
        exact=proof.endpoint(data,proof.inverse(true[0]),proof.inverse(true[-1]),newcap)
        row['adjusted_terminal_endpoint']=exact
        if not exact['valid']:continue
        value=actual_price(C,qcheck,true,nodes);row['interior_corrected_score']=value
        if value['peak']>=min(rawprice['peak'],arithmetic_price['peak'])-1.e-9:continue
        lower,upper=proof.spectra(true[0]);needed=proof.sqrt_up(newcap**2*upper**2/lower,10**9)
        if needed<=cap:raise ArithmeticError('wrong initial transfer classification')
        row['needed_ordinary_cap_on_first_matrix_edge']=str(needed)
        candidates.append((value['peak'],needed,ic,true,factors,newcap,value))
    save()
    if candidates:
        cover=physical.law.parent.cover;cover.DEN=d;cert.DEN=d;physical.law.DEN=d;cert.prepare()
        early=list(range((int(nodes[1])+3)//4));omitted={k:0 for k in range(435) if k not in early}
        proven=cap;attempted=set();stop=int(os.environ['BOUR_SCIENCE_START'])+297*60
        report['early_stronger_old_radii']=[]
        for _,needed,ic,A,factors,newcap,value in sorted(candidates,key=lambda item:item[0]):
            row=report['candidates'][ic]
            if needed>proven and needed not in attempted and time.time()+120<stop:
                if max(needed.numerator,needed.denominator)>=1<<53:raise ArithmeticError('old radius exceeds directed argument range')
                attempted.add(needed)
                record=dict(requested=early,diameter_proxy=str(needed));report['early_stronger_old_radii'].append(record)
                state={}
                def write():
                    fresh=state.get('new',{});record.update(positive=fresh.get('certified_slabs',[]),remaining=fresh.get('remaining_box_counts'));save()
                valid=geometry.geometry(cover,K,dict(D_rational=[needed.numerator,needed.denominator]),omitted,early,
                    stop,state,write,'stronger-initial-raw-radius-'+str(ic))
                write()
                if valid:
                    if set(record['positive'])!=set(early) or record['remaining']!=[0,0]:raise ArithmeticError('actual tighter first interval was not fully covered')
                    proven=needed;print('proved stronger radius on the old initial surface intervals',early,str(needed),flush=True)
            if needed>proven:continue
            row['interior_inverse_multipliers']=factors;row['endpoint']=row['adjusted_terminal_endpoint']
            row['extra_initial_raw_cap_used']=str(proven);row['all_435_rolling_slabs']=True;row['price']=value
            bank.append((ic,A,newcap));report['accepted'].append(ic)
        save()
    del T,C
    if bank:
        fine=np.vstack([qcheck,physical.law.grid((67,71),.109),physical.law.grid((47,53),.889)])
        actual=np.unique(np.r_[gt,np.arange(0,435.01,.5),np.arange(.25,435.,1.)])
        frames=lambda:physical.build_frames(K,d,field,fine,W(fine),actual)
        donor=arithmetic(frames(),fine);report['fine_donor']=donor
        values=[actual_price(frames(),fine,A,nodes) for _,A,_ in bank]
        # Pick a single rational common similarity per candidate that also keeps the already
        # certified curvature of the same held material metric at the candidate's radius.
        limit=F(258686377,100000000);gains=[]
        for (ic,A,upper),v in zip(bank,values):
            desired=min(float(limit/upper),float(np.sqrt(2/(v['lower']+v['upper']))));alpha=F(max(1,int(desired*(1<<28))),1<<28)
            while alpha*upper>limit:alpha-=F(1,1<<28)
            a=float(alpha**2);v['positive_common_scale']=str(alpha);v['scaled_peak']=max(1-a*v['lower'],a*v['upper']-1)
            report['candidates'][ic]['independent']=v;gains.append(alpha)
        oldbest=(donor['upper']-donor['lower'])/(donor['upper']+donor['lower']);report['best_common_donor_on_fine_grid']=oldbest
        donor_scale=min(float(limit/cap),float(np.sqrt(2/(donor['lower']+donor['upper']))))
        feasible=max(1-donor_scale**2*donor['lower'],donor_scale**2*donor['upper']-1)
        report['best_common_donor_with_target_curvature']=feasible
        j=min(range(len(values)),key=lambda i:values[i]['scaled_peak'])
        if values[j]['scaled_peak']<max(feasible,donor['peak'])-1.e-9:
            ic,A,upper=bank[j];alpha=gains[j];report['selected']=ic
            ep=report['candidates'][ic]['endpoint'];image=F(*ep['image_lower'])*alpha
            report['selected_geometry']=dict(diameter_upper=str(upper*alpha),reach_lower=str(upper*alpha/10),
                signed=ep['signed'],unnormalized_image_lower=str(image),beats_feasible_common=bool(values[j]['scaled_peak']<feasible-1.e-9),
                beats_all_common_on_fine=bool(values[j]['scaled_peak']<oldbest-1.e-9))
            numer=np.array([[str(t.numerator) for t in flatten(Q)] for Q in A])
            denom=np.array([[str(t.denominator) for t in flatten(Q)] for Q in A])
            np.savez_compressed(o/PAR,spatial_inverse_numerators=numer,spatial_inverse_denominators=denom,nodes_in_quarters=nodes,
                base_sha=sha,choice=ic,alpha=[str(alpha.numerator),str(alpha.denominator)],clock=tau,material_field=field,
                diameter=[str((alpha*upper).numerator),str((alpha*upper).denominator)])
    report['finished']=True;save();print('retained full inverse path and both independent shape changes',report['selected'],report.get('best_common_donor_on_fine_grid'),flush=True)
if __name__=='__main__':main()
