"""True wide-shell fitting with complete II margins, incident normal pairs and real reserve loss."""
import numpy as np
import density_lip_inverse as original
import periodic_tail_lip_inverse as inherited
import wide_density_lip_controls as control
import wide_density_lip_world as field
import wide_density_lip_contacts as near
import travelling_cell_static_system as stencil

PeakMetric=original.PeakMetric


class Reserve:
    def __init__(self,b,weight):
        self.b=b
        self.weight=weight if b.reserve>0 else 0.
        self.r=self.weight*(1.-b.d.lam)

    def mat(self,z):
        b=self.b;d=b.d;v=b.angular_word(z)
        T,_,speed=b.A.forward(b.evaluate(b.rb,v),b.evaluate(b.drb,v))
        m=d.radius*speed
        I,Q=d.raw_moments(m,d.S)
        Q+=np.einsum("nq,nqi->qi",d.w*d.m0,T*d.axis,optimize=True)
        return -self.weight*d.lam*np.sum(d.dlog*(I[:,None]*d.fb-Q@d.faces.T),axis=1)

    def adj(self,y):
        b=self.b;d=b.d
        coef=-self.weight*y[:,None]*d.lam[:,None]*d.dlog
        I=coef@d.fb;Q=-coef@d.faces
        m=d.w*(I+np.einsum("nqi,qi->nq",d.S,Q,optimize=True))
        T=(d.w*d.m0)[...,None]*Q[None,:,:]*d.axis
        u,v=b.A.transpose(T,np.zeros_like(m),d.radius*m)
        return b.pull_word(b.rb,u)+b.pull_word(b.drb,v)


class Problem(original.Problem):
    def __init__(self, world, sp):
        self.w = world
        self.sp = sp
        self.cut=sp["inverse_radius"]
        self.ts = np.linspace(0., 1., sp["intervals"]+1)
        count = sp["angular_train"] + sp["exterior_angles"]
        donor = world.donor
        fixed = []
        for lo, hi in ((.027,.083),(.117,.243)):
            for offset in (0., np.pi):
                fixed.extend(donor.psi_at_longitude(np.linspace(lo, hi, 7)+offset, 0.))
        nodes = np.sort(np.r_[2*np.pi*(np.arange(count)+.233)/count, fixed, .009,
                              donor.center, donor.center+donor.shift, donor.center+np.pi,
                              donor.center+donor.shift+np.pi])
        self.q = nodes[np.r_[True, np.diff(nodes)>.00015]]
        self.v = np.unique(np.r_[np.linspace(0,control.L,sp["radial_train"]),.003,.008,.012,
                                 control.L-.012,control.L-.008,control.L-.003])
        D = (stencil.differential(self.q,1,2*np.pi),stencil.differential(self.q,2,2*np.pi),
             stencil.differential(self.v,1))
        self.tiles = []
        self.cores = []
        xx, qq = np.meshgrid(np.linspace(.02,.98,7),self.q,indexing="ij")
        for t in self.ts:
            # Every angular row is differentiated, including both sides of
            # the old static cell and the fixed-core grip longitudes.
            self.tiles.append([field.Tile(world,i,self.q,self.v,t,D) for i in range(2)])
            self.cores.append([world.chart(i,xx,qq,t) for i in (0,2)])
        self.old = world.chart(0,np.array([1.]),np.array([donor.center]),0.)[0,0]
        ri, ai, ti = np.indices(world.z.shape[1:4])
        self.pen = (1+(ri/5)**2+((ai+1)//2/7)**2+(ti/4)**2)[None,:,:,:,None]
        self.scale = 1/np.sqrt(2*len(self.ts)*len(self.q)*len(self.v))
        self.ls = dict(inverse_radius=sp["inverse_radius"],gram_weight=0.,
                 curvature_weight=sp["curvature_weight"],placement_weight=sp["placement_weight"],
                 placement_radius=sp["placement_radius"],witness_weight=sp["witness_weight"],
                 witness_distance=.94)
        if world.family == "warped-reserve":
            self.ls["curvature_weight"] *= 1.4

    def prepare(self, z, ref):
        self.z = z
        self.js = [[tile.words(z[i]) for i,tile in enumerate(pair)] for pair in self.tiles]
        self.locals = []
        self.metrics = []
        self.chords = []
        parts = []
        for k,row in enumerate(self.js):
            met = [PeakMetric(j,self.js[0][i],self.sp["gram_weight"]*self.scale,self.sp["peak_weight"],self.sp["mixed_weight"]) for i,j in enumerate(row)]
            loc = [near.Local(j,self.js[0][i],self.ls,self.scale,self.tiles[k][i].guide,self.old,
                                  float(k==len(self.ts)-1),self.sp["full_II_weight"]) for i,j in enumerate(row)]
            chord = near.Chords([*row,*self.cores[k]],self.cut,self.scale*self.sp["chord_weight"],self.scale*self.sp["incident_pair_weight"],self.tiles[k][0].b.t,self.q,self.v,self.ts[k])
            self.metrics.append(met)
            self.locals.append(loc)
            self.chords.append(chord)
            for i in range(2):
                parts.extend((met[i].r.ravel(),loc[i].r.ravel()))
            parts.append(chord.r)
        parts.extend(((self.sp["regularizer"]*self.pen*z).ravel(),self.sp["predictor"]*(z-ref).ravel()))
        base=np.concatenate(parts)
        self.base_size=len(base)
        scale=self.sp["reserve_weight"]/np.sqrt(len(self.ts)*len(self.q)*2)
        self.budgets=[[Reserve(tile.b,scale) for tile in row] for row in self.tiles]
        return np.concatenate([base,*[term.r for row in self.budgets for term in row]])



    def mat(self,d):
        base=inherited.Problem.mat(self,d);x=d.reshape(self.z.shape)
        return np.r_[base,*[term.mat(x[i]) for row in self.budgets for i,term in enumerate(row)]]

    def adj(self,y):
        x=inherited.Problem.adj(self,y[:self.base_size]).reshape(self.z.shape)
        off=self.base_size
        for row in self.budgets:
            for i,term in enumerate(row):
                n=len(term.r);x[i]+=term.adj(y[off:off+n]);off+=n
        return x.ravel()

    def optimize(self,z):
        z,report=super().optimize(z)
        report["unpaid_normal_pairs"]=[max((ch.extra.facts[k] for ch in self.chords),
                  key=lambda fact:fact["maximum_inverse_normal_chord"]) for k in range(4)]
        for i,side in enumerate(report["lips"]):
            shapes=[loc[i].shape.facts for loc in self.locals]
            side["full_second_form"]={k:np.max([s[k] for s in shapes],axis=0).tolist() for k in shapes[0]}
            side["finite_entropy_recovery_angles"]=sum(row[i].b.d.recovered_angles for row in self.tiles)
        return z,report
