"""Generalized metric eigenvalues on the actual moving-dwell surface and its own initial surface."""
import numpy as np

import actual_extreme_gram_response as original
import strong_end_affine_shoulder_torus as field
import strong_end_actual_three_label_metrics as labelled


class Selected(original.Selected):
    def tiles(self):
        if self.cur is not None:
            return
        self.cur=field.Tile(self.w,self.side,self.angles,self.lengths,self.t,None)
        self.base=self.cur if self.t==0 else field.Tile(self.w,self.side,self.angles,self.lengths,0.,None)
        self.cur.words(self.z)
        if self.base is not self.cur:
            self.base.words(self.z)

    def two_word_response(self):
        self.tiles()
        cols=self.cur.derivatives()[-field.CURVE_WORDS-field.EXTRA-3:-field.CURVE_WORDS-field.EXTRA,self.ri[0],self.qi[0]]
        Fl,Fq=self.j[0,1:3]
        value_lq=cols[:,1]@Fq+cols[:,2]@Fl
        slope_lq=cols[:,0]@Fl
        value_qq=2*cols[:,2]@Fq
        slope_qq=2*cols[:,0]@Fq
        jac=np.stack((np.r_[value_lq,slope_lq],np.r_[value_qq,slope_qq]))
        return dict(physical_lq_qq_by_word1_word4_value_then_slope=jac[:,[0,1,3,4]].tolist(),
                    all_three_values_then_slopes=jac.tolist(),
                    optional_lengths_and_roll_raw_value_columns=cols[:,0].tolist(),
                    singular_values=np.linalg.svd(jac,compute_uv=False).tolist(),
                    slope_only_singular_values=np.linalg.svd(jac[:,3:],compute_uv=False).tolist(),
                    scope="Physical material components at the selected site, per unit raw word value or first angular derivative, with old coefficients fixed. Word order is optional1, optional4, common roll. All vanish on phase zero. The optional derivatives also vanish at the real zero raw value.")


class EigenMetric(original.ValidationMetric):
    def __init__(self,w,sp):
        super().__init__(w,sp)
        self.addresses=sp["additional_actual_material_sites"]
        self.times=np.unique(np.r_[self.times,[r["phase"] for r in self.addresses]])
        self.q=np.unique(np.r_[self.q,[r["psi"] for r in self.addresses]])
        for side in (0,1):
            sites=[r["upper_to_lower_arclength"] for r in self.addresses if r["side"]==side]
            self.l[side]=np.unique(np.r_[self.l[side],sites])

    def jets(self,side,t,z):
        shell=field.Shell(self.w,side,float(t))
        word=field.Words(self.w,self.q,t).values(z)
        model=field.Model(self.w,side,shell.collar,self.q,word,t)
        return shell.physical(self.l[side],self.q,model=model)

    def prepare(self,z):
        self.groups=[]
        self.rows=[]
        parts=[]
        for side in range(2):
            zero=self.jets(side,0.,z[side])
            old_target=(original.ORIGINAL_LENGTH[side],original.ORIGINAL_ANGLE)
            extras=[]
            for row in self.addresses:
                marked=(row["upper_to_lower_arclength"],row["psi"])
                if row["side"]==side and marked!=old_target and marked not in extras:
                    extras.append(marked)
            for t in self.times:
                j=zero if t==0 else self.jets(side,t,z[side])
                vals=original.eigen(j,zero)
                if not np.all(np.isfinite(vals)):
                    raise ArithmeticError("nonfinite metric eigenvalue in complete actual moving-dwell search")
                i,k,b=np.unravel_index(np.argmax(abs(vals)),vals.shape)
                site=(float(self.l[side][i]),float(self.q[k]))
                previous=self.anchors.get((side,float(t)),site)
                sites=[site,old_target,previous,*extras]
                ls=[np.searchsorted(self.l[side],x[0]) for x in sites]
                qs=[np.searchsorted(self.q,x[1]) for x in sites]
                current=Selected(self.w,side,float(t),sites,z[side],self.weight,j[ls,qs],zero[ls,qs])
                parts.append(current.r.ravel())
                self.groups.append((side,current))
                self.rows.append(dict(side=side,phase=float(t),full_central_sites=int(vals.shape[0]*vals.shape[1]),
                    physical_l=site[0],psi=site[1],signed_branch=float(vals[i,k,b]),both_signed=vals[i,k].tolist(),
                    original_material_site_signed=(current.mu[1]-1.).tolist(),
                    previous_accepted_site=list(previous),previous_accepted_site_signed=(current.mu[2]-1.).tolist(),
                    historic_material_sites=extras,historic_material_sites_signed=(current.mu[3:]-1.).tolist(),
                    eigen_gap=float(vals[i,k,1]-vals[i,k,0])))
        return np.concatenate(parts)

    def facts(self):
        info=super().facts()
        responses=[]
        for side in range(2):
            i=max((i for i,r in enumerate(self.rows) if r["side"]==side),key=lambda i:abs(self.rows[i]["signed_branch"]))
            row=self.rows[i]
            result={key:row[key] for key in ("side","phase","physical_l","psi","signed_branch")}
            try:
                result.update(self.groups[i][1].two_word_response())
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                result["error"]=dict(type=type(err).__name__,message=str(err))
            responses.append(result)
        info["two_word_response_at_each_lip_true_validation_extreme"]=responses
        info["R971_common_roll_and_optional_word_columns_in_true_extrema"]=True
        return info

class TripleMetric(EigenMetric):
    """Keep every eigenvalue objective and add three true Gram rows and two true slopes."""
    def __init__(self,w,sp):
        super().__init__(w,sp)
        self.q=np.unique(np.r_[self.q,[r["psi"] for r in sp["observed_three_material_labels"]]])
        self.times=np.unique(np.r_[self.times,[r["phase"] for r in sp["observed_three_material_labels"]]])
        self.five_scales=np.asarray(sp["curved_dwell_metric_weights"],float)/np.sqrt(6*7*len(self.times))
        self.material={}
        self.triples=[]
        self.triple_rows=[]

    def prepare(self,z):
        old=super().prepare(z)
        self.triples=[];self.triple_rows=[]
        parts=[old]
        for side in (0,1):
            zero=labelled.model(self.w,side,self.q,0.,z[side])
            for time in self.times:
                t=float(time)
                m=zero if t==0 else labelled.model(self.w,side,self.q,t,z[side])
                key=side,t
                # Establish physical labels on the first call at this solve's
                # actual starting coefficients. All subsequent iterates, finite
                # differences and adjoints here use those same physical labels.
                if key not in self.material:
                    self.material[key]=labelled.banks(m,self.w,side,self.q,self.sp)
                chosen=[labelled.addressed(m,zero,self.w,self.q,t,bank,self.five_scales)
                        for bank in self.material[key]]
                batch=labelled.SelectedTriples(self.w,side,self.q,t,z[side],chosen,self.five_scales)
                self.triples.append((side,batch))
                self.triple_rows.append(dict(side=side,phase=t,rows=[entry[0] for entry in chosen]))
                parts.append(batch.r.ravel())
        return np.concatenate(parts)

    def mat(self,dz):
        return np.concatenate([super().mat(dz),*[b.mat(dz[side]).ravel() for side,b in self.triples]])

    def adj(self,y,dz):
        n=sum(g.r.size for _,g in self.groups)
        super().adj(y[:n],dz)
        for side,g in self.triples:
            end=n+g.r.size
            dz[side]+=g.adj(y[n:end].reshape(g.r.shape))
            n=end
        if n!=len(y):
            raise ValueError("extra or missing R974 physical Gram observations")

    def facts(self):
        data=super().facts()
        by_side=[]
        for side in (0,1):
            rows=[r for rec in self.triple_rows if rec["side"]==side for r in rec["rows"]]
            info={}
            for row in rows:
                key=str(row["assigned_bank"])
                if key not in info or info[key]["maximum_weighted_difference"]<row["maximum_weighted_difference"]:
                    info[key]=row
            by_side.append(dict(side=side,phases=len(self.times),worst_by_bank=info,
                        examined_triples=sum(r["angles_examined"] for r in rows),
                        actual_selected_scalar_rows=15*len(rows)))
        data["curved_dwell_true_gram_and_slopes"]=by_side
        return data

    def checks(self,z):
        result=super().checks(z)
        side,g=max(self.triples,key=lambda a:np.max(abs(a[1].r)))
        result["curved_dwell_true_gram_same_label_derivatives"]=g.real_check(z[side])
        return result


def decomposition(jets):
    radial=jets[:,1];angular=jets[:,2]
    speed=np.linalg.norm(radial,axis=-1)
    if np.any(speed<=0):raise ArithmeticError("zero material radial tangent")
    T=radial/speed[:,None]
    h=np.sum(angular*T,axis=-1)
    v=angular-h[:,None]*T
    p=np.linalg.norm(v,axis=-1)
    if np.any(p<=0):raise ArithmeticError("rank-deficient material Gram")
    E=v/p[:,None]
    return radial,angular,speed,T,h,p,E


def outer(a,b):return a[:,:,None]*b[:,None,:]


class EndTargets:
    """Same true positions and retained material triples as the scalar objective."""
    def __init__(self,batch,rows,weight):
        self.batch=batch
        self.positions=np.array([3*j+k for j,row in enumerate(rows) if row["assigned_bank"] in (0,5)
                                 for k in range(3)],int)
        _,b,s,T,h,v,E=decomposition(batch.current_jets[self.positions])
        _,b0,s0,T0,h0,v0,E0=decomposition(batch.initial_jets[self.positions])
        eye=np.eye(3)[None,:,:]
        dt=(eye-outer(T,T))/s[:,None,None];dt0=(eye-outer(T0,T0))/s0[:,None,None]
        tangent_plane=eye-outer(T,T);e_plane=eye-outer(E,E)
        dv_da=-(outer(T,b)+h[:,None,None]*eye)@dt
        e_a=e_plane@dv_da/v[:,None,None]
        e_b=e_plane@tangent_plane/v[:,None,None]
        ratio=s/s0
        scale=v0[:,None,None]
        X=(b-(ratio*h0)[:,None]*T)/v0[:,None]
        vector=X-E
        self.r=weight*np.column_stack((ratio-1,vector))
        h0_a=np.einsum("si,sij->sj",b0,dt0)
        p0_a=-h0[:,None]*np.einsum("si,sij->sj",E0,dt0)
        current_a=-h0[:,None,None]*(outer(T,T)/s0[:,None,None]+ratio[:,None,None]*dt)/scale-e_a
        current_b=eye/scale-e_b
        base_a=((h0*ratio/s0)[:,None,None]*outer(T,T0)-ratio[:,None,None]*outer(T,h0_a)-outer(X,p0_a))/scale
        base_b=(-ratio[:,None,None]*outer(T,T0)-outer(X,E0))/scale
        none=0*T
        self.grad=[]
        for radial,ca,cb in ((T/s0[:,None],current_a,current_b),(-ratio[:,None]*T0/s0[:,None],base_a,base_b)):
            first=np.stack((radial,none),axis=1)[:,None,:,:]
            self.grad.append(weight*np.concatenate((first,np.stack((ca,cb),axis=2)),axis=1))
        self.distortion=self.r/weight
        self.shear=np.sum(vector*T,axis=-1)
        self.transverse=v/v0
        self.weight=weight
        self.sites=[dict(bank=r["assigned_bank"],lengths=r["upper_to_lower_arclength"],q=r["psi"],
                         segments=r["actual_segments"]) for r in rows if r["assigned_bank"] in (0,5)]
        self.vi=batch.vi[self.positions];self.qi=batch.qi[self.positions]

    def mat(self,dz):
        g=self.batch;g.tiles()
        a=g.cur.mat(dz);b=a if g.base is g.cur else g.base.mat(dz)
        return sum(np.einsum("skij,sij->sk",c,j[self.vi,self.qi,1:3]) for c,j in zip(self.grad,(a,b)))

    def adj(self,force):
        g=self.batch;g.tiles();out=0
        for c,tile in zip(self.grad,(g.cur,g.base)):
            f=np.zeros_like(tile.guide)
            np.add.at(f[:,:,1:3],(self.vi,self.qi),np.einsum("sk,skij->sij",force,c))
            out+=tile.adj(f)
        return out

    def facts(self,full=False):
        out=dict(material_triples=self.sites,maximum_full_relative_triangular_defect=float(np.max(np.linalg.norm(self.distortion,axis=-1))),
                 maximum_relative_radial_length_difference=float(np.max(abs(self.distortion[:,0]))),
                 maximum_relative_signed_shear_magnitude=float(np.max(abs(self.shear))),
                 minimum_perpendicular_stretch=float(np.min(self.transverse)),maximum_perpendicular_stretch=float(np.max(self.transverse)))
        if full:
            g=self.batch;g.tiles()
            includes=[]
            for j,r in enumerate(self.sites):
                rows=slice(3*j,3*j+3)
                start=0 if r["bank"]==0 else field.EXTRA//2
                C=g.cur.derivatives()[-field.EXTRA:][start:start+field.EXTRA//2,self.vi[rows],self.qi[rows]]
                pos=C[:,:,0,:].transpose(1,2,0).reshape(9,-1)
                tan=C[:,:,1,:].transpose(1,2,0).reshape(9,-1)
                U=np.linalg.svd(pos,compute_uv=False)
                V=np.linalg.svd(np.concatenate((pos,tan)),compute_uv=False)
                tolerance=64*np.finfo(float).eps
                includes.append(dict(bank=r["bank"],three_actual_position_singular_values=U.tolist(),
                    three_actual_position_and_tangent_singular_values=V.tolist(),
                    relative_threshold=tolerance,position_rank_at_threshold=int(np.sum(U>tolerance*U[0])),
                    position_and_tangent_rank_at_threshold=int(np.sum(V>tolerance*V[0]))))
            out["measured_independent_physical_end_columns"]=includes
        return out


class ValidationMetric(TripleMetric):
    def prepare(self,z):
        original=super().prepare(z)
        self.end_terms=[]
        weight=self.sp["strong_end_world_vector_weight"]/np.sqrt(12*len(self.times))
        for (side,b),labels in zip(self.triples,self.triple_rows):
            self.end_terms.append((side,EndTargets(b,labels["rows"],weight)))
        return np.concatenate([original,*[t.r.ravel() for _,t in self.end_terms]])

    def mat(self,dz):
        return np.concatenate([super().mat(dz),*[t.mat(dz[side]).ravel() for side,t in self.end_terms]])

    def adj(self,y,dz):
        n=sum(g.r.size for _,g in self.groups)+sum(b.r.size for _,b in self.triples)
        super().adj(y[:n],dz)
        for side,t in self.end_terms:
            dz[side]+=t.adj(y[n:n+t.r.size].reshape(t.r.shape));n+=t.r.size
        if n!=len(y):raise ValueError("extra or missing R991 world-vector rows")

    def facts(self):
        out=super().facts();rows=[]
        for side in (0,1):
            values=[t for i,t in self.end_terms if i==side]
            t=max(values,key=lambda a:np.linalg.norm(a.r,axis=-1).max())
            rows.append(dict(side=side,phase=t.batch.t,**t.facts(True)))
        out["strong_end_physical_vector_targets"]=rows
        return out
