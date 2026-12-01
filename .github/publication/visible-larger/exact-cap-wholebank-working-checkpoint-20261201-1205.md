# Working checkpoint: full-period conformal correction and actual Gauss-fold transmission

Date: 2026-12-01, exact_cap_closure. This is an unfinished working checkpoint, not a completed topic result, not a claim of a periodic inverse, and not a new scientific run. No scientific program or numerical probe has been executed for it.

The actual moderate input is R1267 (Git 950de801198fdf0c841ad93742b7a7a7ab647f35). The full spatial transverse closure and its actual bank are R1269, final root version 22416 bytes, Git 6b50dd4c57240865dc8c62e780f095eabf41e4c2. Those geometric and local bank conclusions do not pay the second cut. Run163 independently co-designs its entire initial Cartesian field and then freezes that actual metric; the special tube equations below must not be assigned to an arbitrary co-designed final word.

## 1. Entire circular-tube linear problem

Use a periodic Bishop tube
$$
 F(s,v)=\Gamma(s)+\rho Z(s,v),\qquad F_s=hT,\quad F_v=\rho S,
 \quad h=1-\rho\kappa(s,v),\quad
 \kappa=\kappa_1(s)\cos v+\kappa_2(s)\sin v.
$$
The variables $x,y,z$ in a physical velocity $V=xT+yS+zZ$ obey, for $\delta g=2\sigma g$,
$$
 z=\rho\sigma-y_v,\qquad
 x_s=D y+\sigma,\qquad y_s=-D x-\rho^{-1}x_v,
 \qquad D=\kappa_v-\kappa\partial_v .
$$
This is a complete physical linearization, not just its principal symbol.

On positive modes $n\ge2$, use the norm with weights $n(n^2-1)$, let $B=-i\partial_v$, $K=-iD$, and $A=K+B/\rho$. The actual operators are self-adjoint in that norm and
$$
 A\ge(\rho^{-1}-|\boldsymbol\kappa|)B>0.
$$
Elimination gives
$$
 -\partial_s(A^{-1}\partial_s y)+Ky=i\sigma_+ .
$$
Positivity of $A$ does not assert positivity, invertibility, or a kernel for this entire periodic operator.

The six real low angular components are actual Euclidean velocity fields. Write the low part as $b(s)+\Omega(s)\times F$, with $U=b+\Omega\times\Gamma$. If its two equations have right sides $f_1,f_2$, then
$$
 \Omega_s={\operatorname{mean}_v f_2\over\rho}T
       -{1\over\pi\rho}\int_0^{2\pi}f_1S\,dv,\qquad
 C:=b_s+\Omega_s\times\Gamma
   =(\operatorname{mean}_v f_1)T+{1\over\pi}\int_0^{2\pi}f_2S\,dv .
$$
The actual longitudinal closure requires
$$
 \int\Omega_s\,ds=0,\qquad
 \int(C-\Omega_s\times\Gamma)\,ds=0 .
$$
The right sides include the real low modes forced by the high solution. They are not six additional unconstrained variables.

## 2. A regular formulation across the actual Gauss folds

Suppose the center curvature is nonzero. Let $l$ denote its tangent-indicatrix arclength, $R=1/|\boldsymbol\kappa|$, and let $T,n,b$ be its spherical Frenet frame:
$$
 T_l=n,\quad n_l=-T+\tau b,\quad b_l=-\tau n.
$$
Set
$$
 N=\cos w\,n+\sin w\,b,\quad D_0=N_w,\quad
 a_0=R-\rho\cos w>0,\quad {\cal D}=\partial_l-\tau\partial_w .
$$
Here $b$ in the frame is unrelated to the low translation above. The actual map and its two derivatives are
$$
 F=\Gamma+\rho N,\qquad F_l=a_0T+\rho\tau D_0,\qquad F_w=\rho D_0.
$$
The frame identities needed below are
$$
 N_l=-\cos w\,T+\tau D_0,\quad
 (D_0)_l=\sin w\,T-\tau N,\quad (D_0)_w=-N.
$$

For a conformal velocity, write its differential in actual ambient coordinates as
$$
 dV=\sigma\,dF+Y\times dF .
$$
Every velocity with symmetric strain $\sigma g$ has a unique such rotation field $Y$ once its tangential skew and normal derivative are specified. Write
$$
 Y=aT+dD_0+cN .
$$
The full vector closure $d(dV)=0$ gives the three scalar equations
$$
 {\cal D}c+a\cos w={a_0\over\rho}\sigma_w,\qquad
 d=c_w+{\rho\over a_0}{\cal D}\sigma,
$$
$$
 \rho{\cal D}a+\rho d\sin w-\rho c\cos w
                    +a_0(d_w+c)=0 .
$$
Substitution of the middle equation cancels the two terms involving
$\rho^2\sin w\,{\cal D}\sigma/a_0$ exactly. Hence the complete forced two-field problem is
$$
 \boxed{{\cal D}c+a\cos w={a_0\over\rho}\sigma_w,}
$$
$$
 \boxed{\rho{\cal D}a+a_0c_{ww}+\rho\sin w\,c_w
       +(R-2\rho\cos w)c=-\rho\,\partial_w{\cal D}\sigma.}
$$
All its coefficients are smooth through $\cos w=0$. In particular its true fold condition there is
$$
 {\cal D}c={R\over\rho}\sigma_w .
$$
Dividing the first equation by $\cos w$ before imposing this condition would lose physical transmission data.

As an additional algebra check,
$$
 dY\cdot N={a_0\over\rho}\sigma_w\,dl
       -{\rho\over a_0}{\cal D}\sigma\,(dw+\tau\,dl).
$$
It is $-*d\sigma$ when the Hodge star is defined with the coordinate orientation $dl\wedge dw$. This orientation is opposite to the parametrization's outward $N$ orientation since $F_l\times F_w=-\rho a_0N$.

For $\sigma=0$ the principal characteristic slopes in the actual negative-curvature region $\cos w>0$ are
$$
 {dw\over dl}=-\tau\ \mathord\pm
       \sqrt{(R/\rho-\cos w)\cos w}.
$$
This is the actual folded surface operator. No periodic solution or continuation across all its glancing points has yet been supplied.

Even periodic $a,c$ only make the actual vector-valued one-form
$\sigma dF+Y\times dF$ closed. A displacement on the entire material torus additionally requires its integral over each of the two material generators to vanish, three real components each. These are genuine world periods.

## 3. Why one simple analytic pole does not pay that period

This is a narrow checked diagnostic, not a general rigidity statement. Let
$\kappa=c_1(s)z+\overline{c_1(s)}z^{-1}$, $z=e^{iv}$, with $c_1\ne0$, and suppose that the positive high angular components of a homogeneous bending have the form
$$
 x_+=U(s)f_{\alpha(s)}(z),\qquad
 y_+=V(s)f_{\alpha(s)}(z),\qquad
 f_\alpha(z)={z^2\over1-\alpha z},\quad |\alpha|<1.
$$
Here $U,V,\alpha$ are complex, smooth and genuinely periodic (a finite regular permutation of distinct pole branches has the same conclusion below). These are entire infinite angular series, not finite Fourier truncations.

Direct differentiation, with the real low mode removed, gives
$$
 P_{\ge2}D f_\alpha=-i\{4\bar c_1\alpha f_\alpha+
                 (c_1+\bar c_1\alpha^2)\partial_\alpha f_\alpha\},\qquad
 Bf_\alpha=2f_\alpha+\alpha\partial_\alpha f_\alpha .
$$
Put $d_1=c_1+\bar c_1\alpha^2$. It is nonzero for $|\alpha|<1$ and $c_1\ne0$. The two full high equations yield
$$
 U'=-4iV\bar c_1\alpha,\quad U\alpha'=-iVd_1,
$$
$$
 V'=-iU(2/\rho-4\bar c_1\alpha),\quad
 V\alpha'=-iU(\alpha/\rho-d_1).
$$
A nontrivial regular branch cannot have $U=0$: the first location equation would force $V=0$, and uniqueness of the linear amplitude equations then gives the zero branch. Thus $r=V/U$ is defined and
$$
 (1+r^2)d_1={\alpha\over\rho},\qquad
 r'=-{2i\over\rho}+4i\bar c_1\alpha(1+r^2).
$$
Let $t=|\alpha|^2$, $S=1+r^2$. If $S\ne0$, the first relation and its conjugate give
$$
 \bar c_1\alpha S={t\over\rho(1-t^2)}
                         \left({S\over\bar S}-t\right).
$$
Consequently
$$
 \operatorname{Im}r'
 \le -{2\over\rho}+{4t(1-t)\over\rho(1-t^2)}
 =-{2\over\rho}{1-t\over1+t}<0.
$$
If $S=0$, the constraint forces $\alpha=0$, and the original expression gives
$r'=-2i/\rho$ directly. A periodic branch is therefore impossible. For finitely many mutually distinct regular simple-pole branches, the sum of their imaginary ratios is strictly decreasing and cannot return even after a permutation.

Nothing in this calculation treats coincident higher poles, infinitely many poles, a general holomorphic function, or boundary singularities $|\alpha|=1$. In the boundary case $r$ may be real and the strict decrease disappears: the pole-location relation becomes the real asymptotic characteristic equation. Thus this test must not be used to reject the full low-regularity or infinite-spectrum bank. Run163's actual finite C2 spline words are not this rational ansatz.

## 4. Current division of work and exact scope

- exact_cap_closure: the full periodic conformal/fold operator, not an asserted inverse.
- math_resume: actual nonplanar Frenet high-frequency quarter transfer and its remaining full bank.
- capacity_finish: temporarily on the real Run160 unit2 administrative continuation; it has no extra unpublished whole-bank solution.
- Root: ordinary publication and all actual public execution. Run163 original full science and its fixed-input refinement are independent of this working checkpoint.

The sole purpose of this checkpoint is to preserve exact equations, signs, world-period obligations, and a failed narrow ansatz across a runtime reset. The common metric, whole finite-amplitude return, and full topic end point are not proved here.
