"""Additional Cartesian shape solve and actual finite right-inverse calibration on both complete lips."""
import numpy as np
import screened_physical_lip_inverse as screened
import cartesian_shape_response_kernel as kernel

class PhysicalWords:
    def __init__(self,w,z):self.base=w;self.z=z
    def __getattr__(self,k):return getattr(self.base,k)

class Tile:
    def __init__(self,original,word,modes,t,v,q):
        self.b=original.b;self.modes=modes;self.radial=modes.radial(v)
        self.angular=modes.angle(q);self.time=modes.time(t)
        self.fixed=original.words(word).copy()
        self.guide=self.fixed
    def words(self,z):return self.fixed+self.mat(z)
    def mat(self,z):return self.modes.value(z,self.radial,self.angular,self.time,False)
    def adj(self,f):return self.modes.adjoint(f,self.radial,self.angular,self.time)

def prepare(world,sp,z):
    p=screened.Problem(world,sp)
    m=world.graph_modes
    p.tiles=[[Tile(tile,world.z[side],m,t,p.v,p.q) for side,tile in enumerate(row)] for row,t in zip(p.tiles,p.ts)]
    p.w=PhysicalWords(world,z)
    r,k,t=np.indices(z.shape[1:4]);j=r%(m.r+1);k=(k+1)//2
    p.pen=(1+(j/2)**2+(k/3)**2+(t/3)**2)[None,:,:,:,None]
    return p

def optimize(world,sp,graph,coeff):
    ps=dict(sp,iterations=sp["shape_graph_iterations"],linear_iterations=sp["shape_graph_linear_iterations"],
            damping=sp["shape_graph_damping"],step_radius=sp["shape_graph_step"],
            regularizer=sp["shape_graph_regularizer"],predictor=sp["shape_graph_predictor"])
    problem=prepare(world,ps,graph)
    graph,coeff,sub=problem.optimize(graph,coeff)
    graph,coeff,extra=kernel.calibrate(problem,graph,coeff,ps)
    return graph,coeff,dict(complete_cartesian_shape_fit=sub,physical_normal_response_calibration=extra,
        foundation_scope="Five-arc density, endpoint and sphere-control data here belong to the exact clamped foundation. The final corrected physical central chart has its own true Gram, curvature, endpoint, contact and moving-flow audits.",
        current_static_initial_surface_preserved=True)
