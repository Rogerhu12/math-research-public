"""Generalized metric eigenvalues on the actual moving-dwell surface and its own initial surface."""
import numpy as np

import actual_extreme_gram_response as original
import curved_dwell_sphere_torus as field
import curved_dwell_three_label_metrics as labelled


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
        cols=self.cur.derivatives()[-field.CURVE_WORDS-3:-field.CURVE_WORDS,self.ri[0],self.qi[0]]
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

class ValidationMetric(EigenMetric):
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
