# Physical metric and field feedback into the actual axial KW row

Use the whole $H^1$ direction $U$ of [R504](../results/R504-a-physical-axial-jacobi-direction-and-an-invertible-center-kw-block-at-the-unmatched-final-scalar.md), before any angular projection and at the same unmatched final state. For the two **unscaled** physical metric columns $b_\eta,b_\lambda$ and the actual R501 raw-cap operator,
$$
 \|\mathcal L_{\rm raw}^*U\|_{(H^1)^*}<.000050441,\qquad
 |\langle U,b_\eta\rangle|<.000512027,\qquad
 |\langle U,b_\lambda\rangle|<.000044018 .
$$
In particular for any solution of the linear scalar row with right hand side $f$, field increment $z$, and these three parameters,
$$
 |\delta\kappa|
 \le 8.27280\|f\|_{(H^1)^*}+.000044349\|z\|_{H^1}
 +.000450185|\delta\eta|+.000038702|\delta\lambda|.
$$
This is the $U$-tested scalar row after the actual pivot $|\langle U,b_\kappa\rangle|>1.13737218$. For example the coefficient of the normalized amplitude variable in the two-cap numerical dilation is smaller by another factor $16$. These are separate from the center and phase functionals.

## The adjoint polar terms

The original type-fixed annular differential expression is symmetric, as are the two *true* cap conormals. Including the stored frozen-KW derivative or its adjoint costs at most $2.655\,10^{-12}\|U\|$. R504 priced this symmetric scalar row on $U$ at $.000002888504$ including that cost. Each raw cap graph is $(1+m_c)\Lambda_c+n_c\partial_\theta$, where $\Lambda_c$ is the self-adjoint true-cap operator. Thus testing its adjoint on the actual $U$ adds the dual of multiplication and the angular derivative. Equivalently use its full operator norm bound on $H^{1/2}\to H^{-1/2}$,
$$
 8(\|\Lambda_c\|\|m_c\|_{1.01}+\|n_c\|_{1.01}).
$$
The south/north pairs of coefficient norms are $(.000004572,.000001531)$ and $(.000001645,.00000002122)$, with $\|\Lambda_c\|<.226,.144$. Both actual $U$ traces have $H^{1/2}$ norm less than $2.106$, since $|U|\le2.105$, $|U_\theta|\le w_{\rm cut}+2.105d$ and $d<1.576721\,10^{-8}$. Add both directed prices with the annulus trace factor $1.00001$. The adjoint estimate follows, independently of any finite angular projection. [Genuine graphs and raw conversion](2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.md)

## Physical metric variation against the transported frame

Write $\ell=\log r$, $g(t)=e^{2tm}g$, and keep $v$ fixed on the annulus. The scalar test $U=ry$ is fixed in this variation. Set $H=\delta\gamma=2m(\gamma+d\ell\otimes d\ell)$ and $T=H-\mathrm{tr}_\gamma(H)\gamma$. Pointwise in the material area coordinates,
$$
 U\,\delta(w^2\mathcal N)=-y\,\delta[(K_\gamma-1)\sqrt{\det\gamma}].
$$
In two dimensions $2\delta[(K_\gamma-1)dA_\gamma]=(\operatorname{div}\operatorname{div}T-\mathrm{tr}\,H)dA_\gamma$. This follows by differentiating Christoffel symbols in normal coordinates: the scalar-curvature variation is $\operatorname{div}\operatorname{div}H-\Delta\mathrm{tr}\,H-K_\gamma\mathrm{tr}\,H$, while the area variation is $\mathrm{tr}\,H/2$ times area. Integrating one divergence against $dy=V^\flat+e$, and the part involving $V$ once again, leaves
$$
 \int[T:(\nabla V+y\gamma)-\operatorname{div}T\cdot e]\,d\mu_\gamma
 +\int_{\partial}[y(\operatorname{div}T)(\nu)-T(V,\nu)]\,d\ell_\gamma/(2\pi)
$$
for the twice-signed pairing; $\nu$ is the unit outward conormal. Here $d\mu_\gamma=dA_\gamma/(2\pi)$. By R504 both defects on the annulus consist only of an angular one-form $d\theta$, with vector/scalar coefficient norm at most $d$. The meridional time derivative of the transported frame is zero.

Put $L=r^2/W$ and $B_0=9.292$. Directly $|d\ell|_\gamma^2=L-1$ and
$$
 \nabla_\gamma^2\ell=\gamma+d\ell\otimes d\ell+B/W .
$$
Indeed the graph $R=r$ in the cone of R504 has second fundamental form $\sqrt W(\nabla_\gamma^2\ell-d\ell\otimes d\ell-\gamma)$ in its base coordinates, by differentiating its two coordinate tangent vectors. As $g/r^2=\gamma+d\ell\otimes d\ell$ has maximum eigenvalue $L$ in $\gamma$, the material bound $\|B\|_g<B_0$ gives $\|\nabla^2_\gamma\ell\|\le L+B_0L^2$. Also
$$
 \|T\|\le2|m|L,\quad \|\operatorname{div}T\|
 \le 2[L|dm|_\gamma+|m|(L+B_0L^2)\sqrt{L-1}].
$$
For the second identity expand $T/(2m)=d\ell\otimes d\ell-L\gamma$. Its divergence for constant $m$ equals $(\Delta\ell)d\ell-\nabla^2\ell(\nabla\ell,\cdot)$; the cofactor of a symmetric two-by-two Hessian has the same operator norm as that Hessian.

Use $|d\theta|_\gamma\sqrt{\det\gamma}=\sqrt{\gamma_{\tau\tau}}\le w/r$ and $|dm|_\gamma\le r^2 |m'|/(w\sqrt W)$. With $L$ replaced by its full upper $2.105^2/.63157593$ in the resulting positive bound, the integral part of $|\langle U,\delta(w^2\mathcal N)\rangle|$ is at most
$$
 d\int \left[\frac{w}{r}|m|\{L+(L+B_0L^2)\sqrt{L-1}\}+L^{3/2}|m'|\right]d\tau .
$$
For the physical compact control use $|m|\le1,|m'|\le5$, both supported in length $<1.436$; it has no boundary term. For amplitude use $|m|<1.235$ on length $<11.970$, $|m'|<13.261$ on length $<2.12$. It vanishes initially and is constant at the northern cut. There $|d\ell|_\gamma<.003264/2.103$, and $|V|$ is at most the intrinsic true polar arc $.0097334/(.9997\cdot2.10317612)$ plus the R504 $\Delta<.000000050499$. The northern annular $\|B\|_g<2.2$: its true-cap $|C|$ is bracketed using $|H_0|\in(.63449,.63450)$, $\rho/(wH_0)>.99995$ and the genuine $.00030$ curvature envelope. The measured normal mismatches change $C$ by $<.0000072$ and $B_{\tau\theta}$ by $<.00000019704$. Thus $|C|>1.33$, $|B_{\tau\theta}|<.000402$ on the annular side. Use $B_{\tau\tau}=(KW+F+B_{\tau\theta}^2)/C$ with $K\le.405,W<4.43$, giving $|B_{\tau\tau}|<1.346$. Both row sums are $<2.2$. Since $d\ell_\gamma\le (w/r)d\theta$ on the cut, these estimates bound the amplitude boundary term by $.000054847$. Its separate true cap parameter source has dual norm $<.000011165$, tested against a trace of norm $<2.106$. [Amplitude and compact control bounds](../results/R490-a-uniform-optical-chart-on-the-entire-848-node-R487-scalar-annulus.md) · [Raw northern parameter row](2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.md)

Finally the R501 fixed-multiplier equation adds its type-normalizing term and the derivative of the stored nonzero frozen-KW source. The first cost is at most
$$
 \frac{r_{\max}\int\sup_\theta |F|d\tau}
       {|C|_{\min} W_{\min}^{3/2}}
 \{2 w_{\max}^2 |m|_{\max}(1+|C|_{\max})+|m'|_{\max}w_{\max}|v_\tau/w|_{\max}\}.
$$
It follows from $\delta C=-2m(C+1)+m'v_\tau/w^2$; $\chi$ never exceeds one. The KW weight contribution is at most $|\kappa|\cdot42.217\,|m|_{\max}(1+L)\,r_{\max}T$, since its density is proportional to $w^2\sqrt W$ at fixed $v$. Both estimates apply at the stated actual base. The amplitude total is $.000512027$, the compact metric total $.000044018$. [Directed source](2026-12-06-e68bc6c3-R487-low-schur-axial-border-feedback.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-axial-border-feedback-receipt.json)
