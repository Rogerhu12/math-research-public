# Actual spatial developments of both positive wings and signed angular jet estimates

Start at the genuine R607 polar disks and develop the weak algebraic frame along every outward meridian to the true roots. This gives two explicit spatial maps of class $C^2$, smooth on the smooth pieces of the material data. Throughout the material portions the radial derivative is *exactly* the original material unit tangent times the radius; the entire angular error is a signed vector integral with a vanishing terminal multiplier. Its normalized size is at most $E_0\,|X(t)|\,R/w(R)$ with $E_0=4.2\,10^{-9}$ and $R$ the complete meridional arclength to the root. The angular derivative of that error has the corresponding bound below with $E_1=6.8\,10^{-6}$. Thus the construction is a true spatial near-isometry starting at each actual polar patch. It has not imposed the full terminal Cauchy data of the separately exact middle.

Set $\rho=\sqrt{W_A}$, $h_A=(g-\nabla^2v_A)/\rho$, $z=(dv_A(e_1),dv_A(e_2),-\rho)$ and $S,P,Q=w(h_{11},h_{12},h_{22})$. Work with a consistent oriented polar clock and frame, reversing order and normal conventions together if passing from the original to the outward northern coordinate. Equivalently all takes may be in the original frame with signed integrals from either polar cut. In that convention the skew $SO(3)$ coefficient matrices $A_t,A_\theta$ have cross-product axes $(P,-S,0)$ and $(Q,-P,u)$ respectively. Solve $F_t=F A_t$ with columns $(U,V,N)$, starting at the actual polar cut with its genuine frame and its consistent spatial support origin. By the second-jet matching of the original polar caps the initial angular row equals $A_\theta$. The scalar Hessian identities and $d\rho=h_A(\nabla v_A,\cdot)$ give
$$
 z_t+A_tz=w e_1,\qquad z_\theta+A_\theta z=w e_2 .
$$
Hence $X=Fz$ obeys $|X|=\sqrt{2v_A}$ and $X_t=wU$ exactly, no small residual needed in that row.

Put $E=F^{-1}F_\theta-A_\theta$, and write $[b]_\times$ for cross product by $b$. With the signs of the [actual whole-meridian force estimate](R634-the-full-weak-gauss-force-has-small-primitives-on-every-meridian.md), the axis of $(A_t)_\theta-(A_\theta)_t+[A_\theta,A_t]$ is precisely $N_A z$: its entries are $-(Q_t-P_\theta-uS)$, $P_t-S_\theta+uP$, and $k-SQ+P^2$. The error equation is $E_t=[E,A_t]+[N_A z]_\times$. Thus in the fixed spatial frame, with initial time $a$ at the polar cut,
$$
 FEF^{-1}=[e]_\times,\quad e(t)=\int_a^t N_A(s)X(s)\,ds,\qquad
 D(t)=X_\theta-wV=e(t)\times X(t).
$$
An opposite scalar-force convention changes both integral signs and leaves the bounds unchanged. In particular $|e|\le E_0(|X(t)|+I)$ with $I=|\int_a^t w(s)ds|$ by signed integration by parts. For $D$ the multiplier $X(s)\times X(t)$ vanishes at $s=t$, so the bound is sharper:
$$
                 |D(t)|\le E_0\,|X(t)|\,I .
$$
No derivative of a weak curvature coefficient appears. Angular periodicity of the weak material data and of the initial polar frame gives closed angular curves, and the genuine polar patch supplies the regular pole.

Differentiate this same integral in the material angle. The term with $\partial_\theta N_A$ has the same vanishing terminal multiplier. In the remaining term the multiplier is $X_\theta(s)\times X(t)+X(s)\times X_\theta(t)$, again zero at the endpoint. Since $X_{t\theta}=w(uV+PN+e\times U)$ in the original orientation,
$$
 |D_\theta(t)|\le I\left[E_1|X(t)|+
 E_0\left(|X(t)|\sup_{[a,t]}(\sqrt{u^2+P^2}+|e|)+|X_\theta(t)|\right)\right].
$$
The three second-jet discrepancies with the transported algebraic rows are now explicit. The $tt$ row is $w uU+w S N$ exactly; the mixed row differs from $w(uV+PN)$ by $w e\times U$; and the $\theta\theta$ row differs from $w(-uU+QN)$ by $w e\times V+D_\theta$. The denominators to compare orthonormal Hess entries are $w^2$ in these original coordinates, with the ordinary Christoffel correction also applied to the already estimated first-jet difference when covariant Hessians are used.

On the full positive cap in meridian arclength $r$ from its pole, $w''=-Kw<0$ and $w(0)=0$, including the northern overhang. Therefore $I/w(t)=(r-r_{\rm cut})/w(r)\le R/w(R)$. The [measured pole radii](R634-common-spatial-poles-for-all-reflection-meridians-of-the-two-true-fillings.md) give $R<1.81,2.74$. Even the very coarse [true rim radii](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md) $w(R)>.7042,1.4464$ give ratios below $2.58,1.90$. Using the [original R607 reference root bound](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md) $|X(R)|=|z_A(R)|<2.70$, the exact meridian speed gives $|X(t)|<4.52,5.45$. These values yield $|D|/w<4.91\,10^{-8},4.35\,10^{-8}$, respectively. The main $E_1$ part of $|D_\theta|/w^2$ is then below $.0082,.0073$ with the coarse material $w>.00972$, considerably smaller near the true rims. The lower-order terms are given by the explicit preceding formula so they may instead be evaluated on their own physical cells. In particular the small angular derivative error proves immersion and a small first-form error on the material legs, with the genuine polar disks used directly beyond the cuts. Positivity of the full spatial shape in a transition to the exact middle and equality of the curvature area form for any such revised space development are separate requirements.

For the two raw spatial metrics themselves the pointwise conformal strain $\tfrac12(D_{\rm ax}+D_{\rm ax}^{-1})-1$ is at most $2d^2/(1-d^2)$ for $d=|D|/w$, where $D_{\rm ax}$ is the ratio of derivative singular values. Indeed the material orthonormal derivative differs from the isometry $(U,V)$ by the single column $D/w$, so its singular values lie between $1-d$ and $1+d$. This estimate concerns the raw caps before their root joining and curvature-area correction.

The angular normal curvature of the spatial developments is positive on the entire material wings. Write $\widetilde N=(X_t\times X_\theta)/|X_t\times X_\theta|$ with original orientation. Then $U\cdot\widetilde N=0$ exactly, $N\cdot\widetilde N\ge1-2d^2/(1-d)^2$, and
$$
 \langle X_{\theta\theta},\widetilde N\rangle/w^2
 \ge (Q/w)(N\cdot\widetilde N)-|e|/w-|D_\theta|/w^2.
$$
The [complete original physical coefficient budget](../notes/r508_physical_material_integral/material_terminal_all_radial_recovery.py) uses $\mathrm{amin}\ge .0123/1.0000001$ for $-C_A W^{-3/2}$ and $W\ge .612/1.0000001$; hence $Q/w=(-C_A W^{-3/2})W>.007527$. Use the two separate material radius floors $.0183,.00972$ from the actual polar cuts. With $R/w(R)<2.58,1.90$ and $|X|<4.52,5.45$, the leading $E_1$ costs are below $.00434,.00725$. The same physical coefficient budget uses $|M_b|<1.475$, and the R607 mixed-entry allowance below $.000019$, giving $|P|<3.27$ with $w<1.726$ and $W>.6119$. With $|u|\le1.002$, $|X_\theta|<1.727$ and $|e|\le E_0(|X|+R)$ the remaining two subtractions total less than $.000012,.000021$. Thus the normalized positive angular numerator exceeds $.0031$ south and $.00025$ north. The truncated polar disks themselves are the original positive ones. Angular positivity by itself does not verify the sign of the full new spatial Gauss determinant.
