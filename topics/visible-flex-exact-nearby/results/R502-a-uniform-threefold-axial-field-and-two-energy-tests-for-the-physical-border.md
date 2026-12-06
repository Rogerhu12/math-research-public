# R502. A uniform threefold axial field and two energy tests for the physical border

**Correction to the northern first integral.** The previous version used $Y(s)$ to propagate the physical radius. For $Y(s)=.4175+.5825\cosh s+.75\sinh s$, the actual equation gives $w\sqrt{Y(2s)}=\mathrm{constant}$. The earlier numbers $.58962774$, $1.41390130$ and $.81381$ came from the incorrect northern integrand. The recalculated values and the updated receipts below use the corrected first integral; the earlier sources and receipts remain in the Git history.

Let $(S^2,\bar g)$ be a regular oriented sphere with an orientation-preserving isometry of order three fixing its two marked poles. Suppose $.999799\le K_{\bar g}\le1.000201$. Use its genuine two-pole conformal coordinate $H+i\phi$ of [R483](R483-a-scalar-border-that-vanishes-by-the-axial-kazdan-warner-identity.md), where $\phi$ has period $2\pi$. Put $X=\partial_H$ and $\bar g=e^{2f}(dH^2+d\phi^2)$. The additive constant of $H$ is free. Then
$$
 \sup_{S^2}|X|_{\bar g}<1.000376 .
$$
There is an $H_c$ for which, putting $Y=\tanh(H-H_c)$ and $g_R=\operatorname{sech}^2(H-H_c)(dH^2+d\phi^2)$,
$$
 \bar g=e^{2d}g_R,\qquad \|d\|_\infty<.000657,\qquad
 \|\operatorname{div}_{\bar g}X+2Y\|_\infty<.00153 .
$$
Here $g_R$ is a unit round metric on the same marked sphere, with its same order-three rotation. These estimates apply to every actual closed root of the second [R501](R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) augmented equation in its real $10^{-5}$ neighborhood with $|\kappa|\le10^{-4}$. In fact at such a root $K_{\bar g}=1+\kappa e^jZ$, $|j|\le13.7\,10^{-5}$, $|Z|<2$. Two sufficient tests below use respectively a Green flux error and purely material moments of the frozen profile.

## A bound on the circle Green kernel

In a uniformizing coordinate $\zeta$ taking the poles to zero and infinity the rotation acts as $\zeta\mapsto e^{\pm2\pi i/3}\zeta$: a conformal automorphism fixing zero and infinity is a multiplication, and its order is exactly three. Thus in $H=\log|\zeta|,\phi=\arg\zeta$ the conformal factor and curvature are $2\pi/3$-periodic in $\phi$. The vector $X$ is the real dilation generator. Its expression at infinity in the inverse coordinate has the opposite sign and extends with a zero, as it does at zero. At the two regular ends $f=\pm H+\text{constant}+o(1)$, $f_H\longrightarrow\pm1$ and $f_\phi\longrightarrow0$ with the southern positive sign. In particular $A=\sup e^f$ is finite.

Write $G=K_{\bar g}e^{2f}$, $\langle\cdot\rangle$ for $d\phi/(2\pi)$ average, $m=\langle f\rangle$, $g=f-m$. The conformal curvature equation is $-\Delta f=G$. The total source with measure $ds\,d\psi/(2\pi)$ equals $2$, either by integrating $-m''$ at the ends or by Gauss–Bonnet. Jensen gives $m''\le-k e^{2m}$, $k=.999799$. Thus $m$ is strictly concave with one critical point $H_c$. On the rising half differentiate $m'^2+k e^{2m}$ to get a nonpositive derivative, on the falling half a nonnegative derivative. The two endpoint values equal one. In particular $e^m\le1/\sqrt k$.

For each nonconstant Fourier mode $n=3j$ the bounded solution of $-f_n''+n^2 f_n=G_n$ is the convolution with $e^{-|n||s|}/(2|n|)$. Pairing $j,-j$ and summing the logarithm gives
$$
 g(H,\phi)={1\over3}\int
 -\log\left|1-e^{-3|H-s|+3i(\phi-\psi)}\right|
 \,G(s,\psi)\,{ds\,d\psi\over2\pi}.
$$
The normalization includes both complex conjugate modes. The kernel is locally integrable and decays at both ends. The formula follows first for a radial damping of the angular Fourier series and then by local integrability (or directly by the distributional Green equation and the vanishing homogeneous modes at both ends).

The flat-cylinder measure of the set where the logarithmic kernel without its $1/3$ factor exceeds $t>0$ is at most $-\log(1-e^{-2t})/3$. Indeed under $z=e^{-3|H-s|+3i(\phi-\psi)}$ both signs of $H-s$ and three angular periods together give the image measure $dA(z)/(3\pi |z|^2)$ on the unit disk. The desired set is inside $|1-z|<e^{-t}$. Extend the integral to that entire disk for an upper bound. With $z=1+r e^{i\alpha}$, the angular mean of $1/|z|^2$ is $1/(1-r^2)$ by its geometric series. Radial integration gives the asserted logarithm.

Let $K_+=1.000201$, $t_0=.03$ and $C=-\log(1-e^{-2t_0})/(3e^{-2t_0})$. Above $t_0$, the level measure is at most $Ce^{-2t}$ by monotonicity of $-\log(1-x)/x$. The positive-part integral against $G$ costs at most $2$ at each level, and above $t_0$ it also costs at most $C K_+ A^2 e^{-2t}$. If $A\ge1.46$, the intersection level $t_1=\tfrac12\log(C K_+ A^2/2)$ exceeds $t_0$. Integrating $2$ up to $t_1$ and the exponential afterwards gives at most $\log(CK_+A^2/2)+1$. Consequently
$$
 \log A\le-\tfrac12\log k+\tfrac13[\log(CK_+A^2/2)+1],
 \qquad A\le {e C K_+\over 2 k^{3/2}}<1.369.
$$
This excludes $A\ge1.46$.

The untruncated integral over all positive levels is at most $\tfrac16\sum_{n\ge1}n^{-2}<.275$, by the same logarithmic level bound and the positive power series. Substitution into the Green representation gives $A\le k^{-1/2}\exp(K_+ A^2\,\sum n^{-2}/18)$. Five successive substitutions starting at $1.46$ give $A<1.123$. For the remaining nonmean equation subtract the radial source $e^{2m}$. Its full source has norm at most $\delta A^2+2A^2\|g\|_\infty$, $\delta=.000201$. The flat-cylinder inverse on nonconstant threefold modes costs at most $(2/9)\sum n^{-2}$ in $L^\infty$, by summing the modewise integrals $1/(3j)^2$ over $j\ne0$. The term multiplying $\|g\|$ is now less than one. Alternating the resulting bound with $A\le k^{-1/2}e^{\|g\|}$ gives $\|g\|<.000274753$ and $A<1.000375333$.

For either first derivative of $g$, Bessel's inequality on each input circle bounds the integral kernel against the Fourier coefficients of $G-e^{2m}$. Its factor, including both signs of $H-s$ and both angular signs, is
$$
 \sqrt2\int_0^\infty(e^{6s}-1)^{-1/2}\,ds={\sqrt2\,\pi\over6}<.741.
$$
Indeed each differentiated Fourier kernel has modulus $e^{-3|j||s|}/2$. The remaining source norm is $<.000751069$, so both $\|g_H\|$ and $\|g_\phi\|$ are $<.000556542$.

## Proximity in the canonical round coordinates

Set $b=\|g\|_\infty$ and $Q=-m''e^{-2m}$. Averaging $K_{\bar g} e^{2g}$, using $\langle g\rangle=0$, gives
$$
 k\le Q\le q=K_+(1+2e^{2b}b^2).
$$
Integration on both sides of the unique maximum as above gives $ke^{2m}\le1-m'^2\le qe^{2m}$. It follows that the derivative of $\operatorname{artanh}(-m')$ lies in $[k/q,q/k]$. Put $\sigma=k/q$ and $\xi=q/k-1$. With $T=H-H_c$, $m'(H_c)=0$,
$$
 |m'+\tanh T|\le \xi |T|\operatorname{sech}^2(\sigma T)
 \le \xi/(2\sigma).
$$
The last inequality uses $\cosh^2x\ge 1+x^2\ge2|x|$. Also $\int_0^\infty x\operatorname{sech}^2(\sigma x)\,dx=\log 2/\sigma^2$. At the maximum $|m(H_c)|\le\tfrac12\max(|\log k|,|\log q|)$. Integrating therefore bounds $\|f-\log\operatorname{sech}T\|$ by $b+\tfrac12\max(|\log k|,|\log q|)+\xi\log 2/\sigma^2<.000657$. Finally $\operatorname{div}_{\bar g}X=2f_H$ gives the displayed divergence error. All estimates are in the actual conformal coordinates of the metric of a putative closed root. They require no comparison of sampled angular coordinates.

## Flux-energy test for the actual physical equation

Use $d\mu=dA_{\bar g}/(2\pi)$, $F_0=\tanh(H_0-h_0)$ for the frozen $C^9$ profile, and $Z=-a_0\chi F_0$, $1.99947<a_0<2$. The [complete area and cutoff bounds](../notes/2026-12-06-e68bc6c3-amplitude-green-closed-area-and-killing-pairing.md) give $J=\int\chi(1-F_0^2)d\mu>.72899530$. Put $E_G=\|d(H-H_0)\|_{L^2(\bar g,d\mu)}$. Since $dH(X)=1$, $0\le\chi(1-F_0^2)\le1$ and $|X|<1.0004$, the bulk contribution to $-\int dZ(X)d\mu$ is at least $a_0(J-1.0004 E_G\sqrt J)$. For either cutoff, the exact determinant and inverse of $\bar g=r^{-2}(g-dr^2)$ give $|d\tau|_{\bar g}dA_{\bar g}\le (w/r)d\tau d\theta$. The two variations of $\chi$ have mass one each, with $w\le e^{.5005+10^{-5}}w_{\rm cut}$ and the joint-ball lower radii from the previous proof. Thus the total signed cutoff loss is less than $.044244$. On the whole closed sphere the conformal Killing identity $\int|\nabla X|^2 d\mu=\int K_{\bar g}|X|^2d\mu$ used in that proof gives
$$
 \int|\operatorname{div}X|d\mu\le\sqrt{2K_+}\,(1.0004)\,\mu(\mathbb S^2).
$$
Accordingly, replacing $Z$ by $e^jZ$ costs at most $2(e^{13.7\epsilon}-1)\sqrt{2K_+}(1.0004)\mu(\mathbb S^2)<.000776$. At $E_G\le.82711$ the bulk lower bound increases with $J$ throughout $J\ge.72899530$, and strictly exceeds both losses combined. Hence the true effective pairing is positive, forcing $\kappa=0$ by R483.

Here $E_G$ needs an energy bound on the genuine closed metric. Write $ds=d\tau/a$ and $\widetilde A$ for the determinant-one conductivity in $(s,\theta)$. A trial $H_*$ with the unit logarithmic singularities and a conjugate trial $\Phi_*=\theta+\text{periodic function}$ provide the full defect
$$
 R_*=\widetilde A\nabla H_*-((\Phi_*)_\theta,-(\Phi_*)_s).
$$
Then $\|d(H-H_*)\|_{L^2(\bar g,d\mu)}\le\|\widetilde A^{-1/2}R_*\|_{L^2(ds\,d\theta/(2\pi))}$. Indeed test the weak divergence equation by $H-H_*$ modulo its additive constant and apply Cauchy–Schwarz in the energy inner product. The unit flux of the rotated conjugate gradient cancels the two logarithmic pole masses. Finite Dirichlet energy and zero flux of the difference justify the exhaustion by finite cylinders, or equivalently the variational construction on the homogeneous energy space. The [polar energy argument](../notes/2026-12-06-e68bc6c3-R487-low-schur-true-green-polar-support.md) treats the two regular ends and the transmission with the joined trial.

For explicit annular upper bounds let $T_{\rm ann}$ be its physical conformal length, $0<a_{\min}\le a\le a_{\max}$ and $\|\widetilde A\|_{\rm op}\le L$. The inverse has the same operator bound. If $R_s,R_\theta$ bound the two defect components in sup norm and $\Delta_s,\Delta_\theta$ bound the difference between $\nabla H_*$ and $\nabla H_0$ in the **flattened** coordinates, then the annular residual built directly with $H_0$ and the same $\Phi_*$ contributes in norm at most
$$
 \sqrt{L T_{\rm ann}/a_{\min}}\,
 \big(\sqrt{R_s^2+R_\theta^2}+\sqrt{\Delta_s^2+\Delta_\theta^2}\big).
$$
One can instead integrate $\|\widetilde A^{-1/2}(R_*+\widetilde A\nabla(H_0-H_*))\|^2$ over the actual cells or use Parseval on the full angular modes. A physical radial derivative difference $\delta_\tau$ plus physical mean correction $m_*$ gives $\Delta_s\le a_{\max}(\delta_\tau+|m_*|)$. For nearby metrics but the same frozen coordinate scaling, if $\|\delta\widetilde A\|\le d_A$ add $d_A\|\nabla H_*\|$ to the flux defect in Euclidean norm and use $L+d_A$. These energy comparisons require neither a pointwise lower bound on the genuine $\nabla H$ nor a Fourier contraction.

On the two caps the joined trial $H_*=s+\text{constant},\,\Phi_*=\theta$ has combined unit-flux error in energy norm below $.000289$ on the trace ball specified in the polar support proof. In applying the preceding *direct* $H_0$ residual on those same caps also include the gradient difference of $H_0-H_*$. The frozen positive convolution of the extended P1 data has nonconstant angular values in short neighborhoods of the cuts. Continue this same convolution up to its actual smoothing width past the cuts, with its specified linear mean extension of the raw P1 data. Pasting in a constant boundary value before convolution would change $F_0$. The two integral energy contributions may be combined by squared disjoint-support sums. This theorem does not infer an energy price from a finite matrix residual or from a discrete harmonic trial alone.

## A second test without solving a Green equation

There is also a sufficient test using only the material scalar, metric, and the frozen $F_0$. Let
$$
 V_\gamma=\inf_{c_0\in\mathbb R}\int(F_0-c_0)^2d\mu,\qquad
 {\cal D}_\gamma=\int|dF_0|_{\bar g}^2d\mu .
$$
Then
$$
 6e^{-.001314} V_\gamma-{\cal D}_\gamma>.00008
 \quad\Longrightarrow\quad \kappa=0 .
$$
To prove this let $d\mu_R=dA_{g_R}/(2\pi)$. The Dirichlet energy is conformally invariant in dimension two, and $V_R\ge e^{-.001314}V_\gamma$. On the unit round sphere the degree-one component of a threefold function lies along $Y$, with $\int Y^2d\mu_R=2/3$; all degrees beyond one have eigenvalue at least six. Expanding $F_0$ in spherical harmonics and removing its mean gives
$$
 \left|\int F_0Y\,d\mu_R\right|^2\ge (6V_R-{\cal D}_\gamma)/6 .
$$
This is the round spectral comparison also used in the [earlier squared-border criterion](../notes/2026-12-06-e68bc6c3-R487-true-green-contraction-and-frozen-border.md). Here the actual curvature can differ from one, and the test applies to the unsquared, effective, centrally supported border.

For the comparison with that true border, $\int|Y|d\mu_R=1$. The $\bar g$ measure of the two full caps and the first and last half-unit in material time is less than $.000052+(.000208954+.000058640)/2$. Indeed each full half-unit satisfies the same $w$ bound as its taper, and the lower-radius estimate follows from the cut radius and the meridional distance $\int w\,d\tau$. The round measure of this omitted region is $<.000187$. With $b=\|f-\log\operatorname{sech}T\|$ and $h=\|\operatorname{div}_{\bar g}X+2Y\|$, integration of $\operatorname{div}X$ against $e^jZ$ gives
$$
 \left|{1\over a_0}\int e^jZ\,\operatorname{div}X\,d\mu
             -2\int F_0Y\,d\mu_R\right|
 \le2(e^{2b+13.7\epsilon}-1)
    +2\int(1-\chi)d\mu_R+h e^{13.7\epsilon}\mu(\mathbb S^2)<.0065.
$$
The displayed energy gap implies $2|\int F_0Y\,d\mu_R|>.0065$, proving the nonzero KW pairing. Every source term here is the true scalar border, including its cutoff. In original material coordinates ${\cal D}_\gamma$ is the integral of $\nabla F_0^\top A\nabla F_0$ against $d\tau d\theta/(2\pi)$, with the actual first-jet conductivity $A$. The [directed prices](../notes/2026-12-06-e68bc6c3-amplitude-d3-axial-conformal-energy.mjs) and their [receipt](../notes/2026-12-06-e68bc6c3-amplitude-d3-axial-conformal-energy-receipt.json) check the strict constants. Neither sufficient test asserts that the full augmented boundary problem has a solution.
