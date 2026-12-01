"""A single chord-axis, complete-time area-corrected physical position on the cubic helical surface."""
import numpy as np
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter,bracket,physical_time_for
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import lookup,world,weights
from r938_joint_cartesian_facet_depth_and_chord_fixed_endpoint_area_of_the_cubic_helix import ramp

class AllTimeArea:
    """The root is common to all material observers and uses one specified positive area rule."""
    def __init__(self,shell,rule,table,pair,gain):
        if not 0<=gain<=1:raise ValueError('invalid area gain')
        mesh=shell.mesh;self.shell=shell;self.q=table
        ii={tuple(z):i for i,z in enumerate(mesh.labels)}
        one,two=[ii[tuple(z)] for z in pair]
        Y=shell.end[:,0]+shell.B[:,0]@table[-1]
        self.anchor=Y[one];self.chord=Y[two]-self.anchor;norm=np.linalg.norm(self.chord)
        if norm<=0:raise ValueError('zero terminal chord')
        self.e=self.chord/norm;self.perp=np.eye(3)-np.outer(self.e,self.e)
        self.rule=rule;self.gain=float(gain);self.cache={};self.epsilon=2.**-32
        self.cubic=[]
        # Restore this exact outer control block inside the complete spatial dictionary.
        full=shell.original.copy();full[:,shell.old_n:shell.old_n+shell.B.shape[2]]=table
        for index in range(len(shell.nodes)-1):
            self.cubic.append(world(mesh,shell.nodes,full,index)[:,rule.ids,1:3].copy())

        # The prescribed finite rule is the same one used for every time, including
        # the initial posture. Use its own analytic initial area as the companion
        # target. Store the alternative cross-product evaluation as a roundoff read.
        start=np.cross(self.cubic[0][0,:,0],self.cubic[0][0,:,1])
        self.target=float(self.rule.w@np.sqrt(np.sum(start*start,axis=1)+self.epsilon**2))

    def at(self,t):
        t=float(t)
        if t in self.cache:return self.cache[t]
        edge,h=bracket(self.shell.nodes,t);T=np.einsum('h,hnij->nij',weights(h),self.cubic[edge],optimize=True)
        N=np.cross(T[:,0],T[:,1]);par=N@self.e;perp=np.cross(N,self.e)
        pp=np.einsum('ij,ij->i',perp,perp);ss=par**2
        w=self.rule.w
        def pos_area(lam):
            return float(lam*(w@np.sqrt(pp+lam*lam*ss+self.epsilon**2)))
        raw=pos_area(1.);target=self.target
        if raw<=0:raise ArithmeticError('zero entire numerical area')
        if t==0. or self.gain==0.:root=1.
        else:
            r=target/raw;lo=min(r,np.sqrt(r))*(1.-2.e-12);hi=max(r,np.sqrt(r))*(1.+2.e-12)
            if pos_area(lo)>target or pos_area(hi)<target:raise ArithmeticError('positive area root bracket failed')
            for _ in range(52):
                z=(lo+hi)/2
                if pos_area(z)<target:lo=z
                else:hi=z
            root=(lo+hi)/2
        lam=1.+self.gain*(root-1.)
        row=dict(root=root,used=lam,gain=self.gain,source_area=raw,applied_area=pos_area(lam),
                 target=target,reference_rule_difference=self.rule.area-target,regularization=self.epsilon,
                 ordinary_rule_error_upper=float(lam*self.epsilon*np.sum(w)),axis=self.e.tolist(),anchor=self.anchor.tolist(),finite_positive_rule=True)
        self.cache[t]=(lam,row);return self.cache[t]

    def coefficients(self,shell,t):
        s=parameter(t);K=(self.at(t)[0]-1.)*self.perp
        old=lookup(shell.nodes,shell.old,t);new=lookup(shell.nodes,self.q,t)
        c=np.vstack((old[:-6],new,old[-6:]))
        if np.any(c[-6:]):raise ValueError('unexpected angular slots in a Cartesian path')
        v=c[:-6].copy();k=shell.old_n
        # E=rotated + prior_B @ old[-1]. The current basis begins with F0,E-F0.
        # Thus Y_raw-a = v contracted with the complete spatial basis, at this actual time.
        v[:k]-=s*shell.old[-1,:-6]
        v[k:k+3]+=np.eye(3);v[k+3:k+6]+=s*np.eye(3);v[k+6]-=self.anchor
        c[:-6]+=v@K
        return c

    def observe(self,shell,t):
        mesh=shell.mesh;t=float(t);mesh.select(t)
        c=self.coefficients(shell,t)
        row,packet=mesh.sample(np.stack((c,np.zeros_like(c))),1.,shell.tau)
        e,h=bracket(shell.nodes,t)
        row=dict(row,geometric_time=t,physical_time=physical_time_for(shell.nodes,t),edge=e,fraction=h,
                 area_root=self.at(t)[1])
        if t==1.:row['both_parities']=mesh.parity(packet)
        return row

    def terminal(self):
        """Store the actual transformed endpoint in the outer affine layer for the directed point proof."""
        K=(self.at(1.)[0]-1.)*self.perp
        q=self.q[-1];out=q+q@K
        out[:3]+=K;out[3:6]+=K;out[6]-=self.anchor@K
        return out

    def endpoint_rule(self,shell,rule,t):
        c=self.coefficients(shell,t);s=parameter(t);M=shell.mesh
        Y=(1.-s)*M.f[rule.ids]+s*M.rotated[rule.ids]+M.b[rule.ids]@c
        A=float(rule.w@np.linalg.norm(np.cross(Y[:,1],Y[:,2]),axis=1))
        return dict(geometric_time=t,applied_area=A,reference_area=rule.area,
                    relative_area=A/rule.area,regularization=False)
