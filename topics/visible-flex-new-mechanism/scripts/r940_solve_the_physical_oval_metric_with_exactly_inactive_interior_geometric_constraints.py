"""Exact zero geometric penalty in the interior of every admissible inequality."""
import inspect,textwrap
import r940_analytic_pole_and_waist_derivatives_for_the_complete_physical_support_equations as st
import r940_horizontally_convex_sections_with_the_exact_same_moving_oval_waist_and_one_intrinsic_chart as body

s=textwrap.dedent(inspect.getsource(body.Body.evaluate))
s=s.replace("return eps*h*np.logaddexp(0.,z/eps),h*np.exp(-np.logaddexp(0.,-z/eps))",
"""u=np.maximum(0.,z)
            return h*np.where(u<eps,u*u/(2*eps),u-eps/2),h*np.minimum(u/eps,1.)""")
s=s.replace("cfg['bend'],.008","cfg['bend'],cfg['hinge']").replace('cfg["bend"],.008','cfg["bend"],cfg["hinge"]')
s=s.replace("else .18),.002","else .18),cfg['radial_soft']")
g=body.__dict__.copy();exec(s,g);body.Body.evaluate=g['evaluate']

s=inspect.getsource(st.residual)
s=s.replace("""sign=np.where(z.real>0,1.,-1.)
        return h*(np.where(z.real>0,z,0)+eps*np.log1p(np.exp(-sign*z/eps)))""",
"""u=np.where(z.real>0,z,0.)
        return h*np.where(u.real<eps,u*u/(2*eps),u-eps/2)""")
s=s.replace('cfg["bend"],.008','cfg["bend"],cfg["hinge"]')
s=s.replace("else .18),.002","else .18),cfg['radial_soft']")
exec(s,st.__dict__)
if __name__=="__main__":st.main()
