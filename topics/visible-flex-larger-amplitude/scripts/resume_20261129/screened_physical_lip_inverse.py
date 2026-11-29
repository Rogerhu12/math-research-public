"""Optimize the shared physical five-arc word using both marked response matrices and the original shell costs."""
import numpy as np
import consistent_prefix_rotating_inverse as inherited
from screened_lip_energy import Grid,State,trapezoidal

rotation=inherited.rotation

class ShapeResponse:
    def __init__(self,world,sp):
        super().__init__(world,sp)
        self.physical_length=float(self.v[-1]-self.v[0])
        x=self.v/self.physical_length
        wx,wq=trapezoidal(x,self.q)
        self.energy_grid=Grid(x,self.q,wx,wq,sp["screened_radial_degree"],sp["screened_angular_degree"],
                              sp["screened_load_degree"],sp["screened_parameters"])
        self.load_weight=None;self.first_before=None

    def responses(self,jets):
        return [[State(self.energy_grid,j,self.physical_length) for j in pair] for pair in jets]

    def raw(self,states):
        return np.concatenate([self.load_weight*(h.response-states[0][side].response)
             for group in states[1:] for side,h in enumerate(group)])

    def prepare_joint(self,z,c,ref,cref):
        base=super().prepare_joint(z,c,ref,cref)
        self.physical_prefix_size=len(base)
        self.states=self.responses(self.js)
        if self.load_weight is None:
            st=self.states[0][0];w=self.sp["screened_geometry_weights"][self.w.family]
            parts=[np.full(e.size,(w[0] if mu==0 else w[1])/len(e)) for mu,_,_,e in st.packets]
            parts.append(np.full(st.mass_response.size,w[3]/len(st.mass_response)))
            self.load_weight=np.concatenate(parts+[np.array([w[2]])])/np.sqrt(2*(len(self.ts)-1))
        residual=self.raw(self.states)
        if self.first_before is None:self.first_before=float(np.linalg.norm(residual))
        return np.concatenate((base,residual))

    def shape_mat(self,dz):
        initial=[self.states[0][i].forward(self.tiles[0][i].mat(dz[i])) for i in range(2)]
        vals=[]
        for t in range(1,len(self.ts)):
            for side in range(2):
                var=self.tiles[t][side].mat(dz[side])
                vals.append(self.load_weight*(self.states[t][side].forward(var)-initial[side]))
        return np.concatenate(vals)

    def shape_adj(self,y):
        out=np.zeros_like(self.w.z);zero=[np.zeros_like(self.load_weight) for _ in range(2)]
        n=len(self.load_weight);i=0
        for t in range(1,len(self.ts)):
            for side in range(2):
                cot=y[i:i+n]*self.load_weight;i+=n;zero[side]-=cot
                out[side]+=self.tiles[t][side].adj(self.states[t][side].transpose(cot))
        for side in range(2):
            out[side]+=self.tiles[0][side].adj(self.states[0][side].transpose(zero[side]))
        return out

    def joint_mat(self,x):
        dz,_=self.split(x)
        return np.concatenate((super().joint_mat(x),self.shape_mat(dz)))

    def joint_adj(self,y):
        k=self.physical_prefix_size
        base=super().joint_adj(y[:k]);g=self.shape_adj(y[k:])
        base[:g.size]+=g.ravel()
        return base

    def optimize(self,z,c):
        z,c,report=super().optimize(z,c)
        exact=self.raw(self.states)
        dz=np.sin(.73*np.arange(z.size)+.27).reshape(z.shape);dz/=np.linalg.norm(dz)
        y=np.cos(.31*np.arange(len(exact))+.18);y/=np.linalg.norm(y)
        jv=self.shape_mat(dz);vjp=self.shape_adj(y)
        lhs=float(jv@y);rhs=float(np.sum(dz*vjp));delta=1.e-5
        secants=[];errors=[]
        try:
            for scale in (-delta,delta):
                zz=z+scale*dz
                trial=[[tile.words(zz[side]) for side,tile in enumerate(pair)] for pair in self.tiles]
                secants.append(self.raw(self.responses(trial)))
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            errors.append(dict(type=type(exc).__name__,message=str(exc)))
        finally:
            for pair in self.tiles:
                for side,tile in enumerate(pair):tile.words(z[side])
        fd=None if len(secants)!=2 else float(np.max(abs((secants[1]-secants[0])/(2*delta)-jv)))
        full=[]
        for k,t in enumerate(self.ts):
            for i,state in enumerate(self.states[k]):
                base=self.states[0][i]
                peaks={str(a[0]):float(np.linalg.norm(a[3]-b[3],2)) for a,b in zip(state.packets,base.packets)}
                full.append(dict(phase=float(t),side=i,area_ratio=float(state.area/base.area),primal_change=peaks,
                       zero_screening_derivative_change=float(np.linalg.norm(state.mass_response-base.mass_response,2))))
        report["screened_physical_shape"]=dict(before_weighted_norm=self.first_before,
                after_weighted_norm=float(np.linalg.norm(exact)),original_physical_cartesian_control_count=z.size,
                shared_zero_phase_in_all_derivatives=True,weighted_forward_contraction=lhs,
                weighted_transpose_contraction=rhs,contraction_absolute_difference=abs(lhs-rhs),
                full_word_centered_physical_JVP_maximum_difference=fd,secant_step=delta,
                secant_errors=errors,complete_training_invariants=full,
                trace_counts={str(s):len(e) for s,_,_,e in self.states[0][0].packets})
        return z,c,report

class OriginalProblem(ShapeResponse,inherited.Problem):
    pass

def Problem(world,sp):
    if sp.get("screened_physical_input")=="positive-endpoint-domain":
        import safe_moment_rotating_inverse as safe
        class PositiveProblem(ShapeResponse,safe.Problem):
            pass
        return PositiveProblem(world,sp)
    return OriginalProblem(world,sp)
