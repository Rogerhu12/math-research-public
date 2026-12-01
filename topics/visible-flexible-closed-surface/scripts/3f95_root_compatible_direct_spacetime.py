"""Run complete Cartesian time corrections with the literal full normal inverse."""
import hashlib
import importlib.util
from pathlib import Path
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value)
    return value


def main():
    driver=module('3f95_root_compatible_rich_spacetime')
    direct=module('3f95_root_complete_spacetime_banded_normal')
    original_module=driver.module
    driver.module=lambda name:(direct if name=='3f95_root_complete_spacetime_block_preconditioner'
                               else original_module(name))
    original_points=driver.point_observations
    def points(R,s,c):
        result=original_points(R,s,c)
        for j,value,label in ((0,39/40,'39/40'),(5,1/40,'1/40')):
            x,u=np.array([value]),np.array([np.pi/14])
            radial=s.factors(j,x)
            angular=[R.B.angular(u,s.modes,k) for k in range(3)]
            _,_,kg=s.reference.geometry(j,x,u)
            phases=[]
            for h in np.linspace(0,R.END,9):
                t=s.time(np.array([h]))[0]
                y=np.asarray(s.parent.six(j,x,u,float(h))).copy()
                for k,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    y[k]+=np.einsum('t,xr,ua,trad->xud',t,radial[a],angular[b],c,optimize=True)
                _,v,w,a,b,d=y[:,0,0]
                normal=np.cross(v,w);length=float(np.linalg.norm(normal))
                ll,mm,nn=[float(normal@z) for z in (a,b,d)]
                phases.append(dict(h=float(h),L_num=ll,M_num=mm,N_num=nn,
                                   det_II_num=ll*nn-mm*mm,
                                   latitude_normal_curvature=nn/(length*float(w@w)),
                                   normal_length=length))
            result.append(dict(chart=j,x=value,x_label=label,u=float(u[0]),
                               reference_K=float(kg[0,0]),phases=phases,
                               curved_wall=True,directed=False))
        return result
    driver.point_observations=points
    direct.R.emit('literal-complete-direct-spacetime-source',
                  driver_source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  full_operator_source=hashlib.sha256(Path(direct.__file__).read_bytes()).hexdigest(),
                  all_time_angular_Cartesian_couplings=True,
                  curved_positive_K_points_monitored=True,
                  whole_positive_K_branch_certified=False)
    driver.main()


if __name__=='__main__':main()
