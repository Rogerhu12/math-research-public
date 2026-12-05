"""Direction scaling and invariant length rows for the complete fixed-reference shoulder cone."""
import numpy as np
from scipy import sparse
from c9e73f4a_core_conic import program,tensor_norm
from c9e73f4a_physical_hierarchy import hierarchy,length_rows

class WideGuard:
    """Pull back each real physical geometry row to the fine and coarse control variables."""
    def __init__(self,guard,M):
        self.base,self.M,self.D=guard,M,guard.D
        self.native=guard.n;self.n=self.native+M.shape[1]
        self.rows=[];self.rhs=[];self.count=0
        extra=abs(guard.dB.mat@M).max(axis=0).toarray().ravel()
        self.scale=np.r_[guard.sensitivity(),extra]
    def sensitivity(self):
        return self.scale
    def require(self,row,rhs):
        self.rows.append(np.r_[row,row@self.M,0.,np.zeros(13)])
        self.rhs.append(rhs)
    def actual(self,x):
        return x[:self.native]+self.M@x[self.native:self.n]
    def separate(self,x):
        added=self.base.separate(np.r_[self.actual(x),x[self.n:]])
        for row,rhs in zip(self.base.rows[self.count:],self.base.rhs[self.count:]):
            self.rows.append(np.r_[row[:self.native],row[:self.native]@self.M,row[self.native:]])
            self.rhs.append(rhs)
        self.count=len(self.base.rows)
        return added

class Strategy:
    def __init__(self,order=5,modes=5):
        self.order,self.modes=order,modes
        self.signature=None

    def __call__(self,g,ch,c,retry,r,J,guard,trust,**kwargs):
        from c9e73f4a_boundary_tractions import witness_rows
        from c9e73f4a_conformal_exchange import emit
        key=(g.z.tobytes(),c.tobytes())
        if self.signature!=key:
            self.M=hierarchy(g)
            self.length,self.dlength=length_rows(g,ch,c)
            self.energy,self.denergy,meta,_,_=witness_rows(g,ch,c,self.order,self.modes)
            emit('actual_fixed_boundary_and_lengths',meridians=self.length,boundary=meta)
            self.signature=key
        M=self.M;n=g.dim;p=M.shape[1]
        # Each trial potential has exactly the original waist/rim data. With
        # frozen images of the trial fields, energy and flux give lower-wall tests.
        # The last retry drops all optional integral-progress requirements.
        expanded=WideGuard(guard,M)
        desired=(.76,.94,None)[retry]
        if desired is not None:
            for offset,row in zip(self.length,self.dlength):
                gate=max(1e-6,.18*max(abs(self.length)),desired*abs(offset))
                for sign in (-1,1):expanded.require(sign*row,gate-sign*offset)
            for offset,row in zip(self.energy,self.denergy):
                gate=max(1e-6,.20*max(self.energy),desired*max(offset,0.))
                expanded.require(row,gate-offset)
        mats=[]
        for a in J:
            aa=a[:,:n]
            mats.append(sparse.hstack((aa,aa@M,a[:,n:]),format='csr'))
        weight=min(3.,max(1.,.88*tensor_norm(r).max()/max(1.e-12,abs(self.length).max())))
        rows=weight*sparse.hstack((self.dlength,self.dlength@M,sparse.csr_matrix((2,J[0].shape[1]-n))),format='csr')
        zero=sparse.csr_matrix(rows.shape)
        mats=[sparse.vstack((a,zero if i==1 else rows),format='csr') for i,a in enumerate(mats)]
        residual=np.column_stack((r,weight*np.stack((self.length,np.zeros(2),self.length))))
        full,info=program(residual,mats,expanded,np.r_[trust,np.full(p,.004*trust[0]/.0025)],**kwargs)
        info.update(native_shape=n,coarse_shape=p,integral_progress_factor=desired,length_weight=weight,
                    coarse_curvature_sensitivities=[expanded.scale[-p:].min(),expanded.scale[-p:].max()])
        if full is None:return None,info
        fine=expanded.actual(full)
        info.update(meridian_predicted=self.length+self.dlength@fine,
                    boundary_predicted=self.energy+self.denergy@fine,coarse_step_sup=max(abs(full[n:expanded.n])))
        return np.r_[fine,full[expanded.n:]],info

def knot_geometry(g,geo):
    """Resolve competitive angle maxima on every genuine radial seam of this world."""
    from bbc97128_radial_extrema import measures
    knots=np.unique(np.r_[g.sp.t,g.base.ends,g.base.cuts,g.conformal_breaks,g.release.breaks,
        np.arange(g.j+1)/g.j,1-g.endcap.width/g.l,1-g.endcap.width/(4*g.l),1-g.rho/(8*g.l)])
    knots=knots[(knots>=0)&(knots<=1)]
    u=np.linspace(0.,np.pi/2,257);h=u[1]-u[0];best=np.array(geo['adaptive_maxima'],dtype=float)
    wall=np.array([.985*geo['D_sample']/2,*([.975*geo['kD']/geo['D_sample']]*2)])
    points=[];cap=np.pi/2
    for i in range(0,len(knots),2):
        block=knots[i:i+2];initial=measures(g,block,u)
        for k,t in enumerate(block):
            branches=[];positions=[]
            for branch,row in enumerate(initial[:,k]):
                # Each seam is screened independently; no nearby radial knot can suppress it.
                peaks=np.r_[True,(row[1:-1]>=row[:-2])&(row[1:-1]>=row[2:]),True]&(row>=wall[branch])
                ids=np.flatnonzero(peaks)
                branches.extend([branch]*len(ids));positions.extend(u[ids])
            if not branches:continue
            b=np.asarray(branches);v=np.asarray(positions);step=h
            for _ in range(6):
                probes=np.clip(v[:,None]+step*np.linspace(-1,1,7),0.,cap)
                ang,ix=np.unique(probes,return_inverse=True);ix=ix.reshape(probes.shape)
                m=measures(g,np.array([t]),ang)[:,0];values=m[b[:,None],ix]
                j=np.arange(len(b));w=values.argmax(1);v=probes[j,w];peak=values[j,w];step/=3.
            for branch,angle,val in zip(b,v,peak):
                points.append((float(t),float(angle)))
                if val>best[branch,2]:best[branch]=[t,angle,val]
    if points:g.active_extrema=np.unique(np.vstack((g.active_extrema,points)),axis=0)
    old=geo['D_sample'];D=max(old,2*best[0,2])
    geo.update(D_sample=D,kD=D*max(geo['kD']/old,*best[1:,2]),adaptive_maxima=best.tolist(),
               delta_over_D=geo['material_lower']/D,support_over_D=geo['support_over_D']*old/D,
               active_station_count=len(g.active_extrema),individually_screened_radial_knots=len(knots),
               knot_angle_candidates=len(points))
    return geo

def full_knot_geometry(g):
    from c9e73f4a_conformal_exchange import geometry
    from c9e73f4a_core_geometry import screen
    geo=knot_geometry(g,geometry(g));geo.update(screen(g,geo['D_sample']))
    return geo
