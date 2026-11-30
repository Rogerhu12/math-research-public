"""Use the original Gauss and next-mesh Lobatto domain when backtracking a prefix trial."""
import numpy as np
import scipy.integrate._bvp as bvp


def install(trace, max_nodes):
    base_system=bvp.prepare_sys
    def prepare(n,m,k,fun,bc,fun_jac,bc_jac,x,h):
        trace.physical_rhs=fun
        return base_system(n,m,k,fun,bc,fun_jac,bc_jac,x,h)
    bvp.prepare_sys=prepare
    original=bvp.solve_newton
    def run(n,m,h,col_fun,bc,jac,y,p,B,bvp_tol,bc_tol):
        def collocation(Y,P):
            data=col_fun(Y,P)
            if trace.phase!='line_search_trial':return data
            cr,_,f,fmid=data
            spline=bvp.create_spline(Y,f,trace.mesh,h)
            actual_rhs=trace.physical_rhs
            old=trace.phase
            try:
                trace.phase='trial_original_five_point_rms'
                rms=bvp.estimate_rms_residuals(actual_rhs,spline,trace.mesh,h,P,1.5*cr/h,fmid)
                add1,=np.nonzero((rms>bvp_tol)&(rms<100*bvp_tol))
                add2,=np.nonzero(rms>=100*bvp_tol)
                count=len(trace.mesh)+len(add1)+2*len(add2)
                if len(trace.mesh)<count<=max_nodes:
                    trace.phase='trial_original_next_mesh'
                    xx=bvp.modify_mesh(trace.mesh,add1,add2)
                    bvp.collocation_fun(actual_rhs,spline(xx),P,xx,np.diff(xx))
            finally:
                trace.phase=old
            return data
        return original(n,m,h,collocation,bc,jac,y,p,B,bvp_tol,bc_tol)
    bvp.solve_newton=run
