# R1181 — The original joint phase law on every square-root-length coefficient window

Use the original physical theta space, sigma frame, period lattice and normalization of [R1171](R1171-principal-gram-and-joint-frobenius-phases.md). Thus $\Lambda=\Omega\mathcal O_{\mathbf Q(\sqrt{-3})}$, $\gamma=34\pi/(2\operatorname{area}(\mathbf C/\Lambda))$, and the sections $S,H_3,H_5$ have the same automorphy factor. The argument applies to any fixed pair $F,H$ in this space. Put
$$
 h_m(F)=F^{(m)}(0),\qquad
 u_m(F)=\frac{h_m(F)}{\sqrt{(2\gamma)^m m!}},\qquad
 \operatorname{Poi}(M;m)=e^{-M}\frac{M^m}{m!}.
$$
For $|\lambda|=1$, denote the already established planar Gram mean by
$$
 \mathcal G_\lambda(F,H)=
 \lim_{R\to\infty}\frac1{\pi R^2}
 \int_{|z|\le R}e^{-2\gamma|z|^2}F(z)\overline{H(\lambda z)}\,dA(z).
$$
It is zero for noncommensurable rotations; the commensurable means are exactly the original finite theta Gram values in R1171. Then
$$
 \sum_{m\ge0}u_m(F)\overline{u_m(H)}\bar\lambda^{\,m}
                \operatorname{Poi}(M;m)
       \longrightarrow \mathcal G_\lambda(F,H).                    \tag{1}
$$
Every finite combination of rotations, every fixed arithmetic progression, and every fixed finite phase resonator may be inserted in (1). In particular, for any such fixed nonnegative energy sequence $w_m$, write $c_w$ for its Gram limit. For every fixed real $a<b$,
$$
 \frac1{\sqrt M}\sum_{M+a\sqrt M\le m\le M+b\sqrt M}w_m
                       \longrightarrow c_w(b-a).                 \tag{2}
$$
Consequently the original joint phase measures of R1171, including their distinct Poisson factors for $S,H_3,H_5$, hold on every interval of fixed positive length times $\sqrt M$, with the same normalization. The modulus of a progression is fixed before taking this limit; no estimate uniform in a growing modulus is asserted.

For example fix a compatible progression and $T>0$. The finite resonator supplied by the actual source separation in [the R1171 supplement](R1171-supplement-actual-source-separation-and-dyadic-extremes.md) can be chosen so that its $H_3$ energy mean is strictly larger than $T^2$ times its $S$ energy mean. Equation (2), applied to this one nonnegative resonator and the two sources, implies that every sufficiently large interval of length $K\sqrt M$, for any fixed $K>0$, contains a weight with nonzero $H_3$ coefficient and $|h_m(S)/h_m(H_3)|<1/T$. Where a nonzero numerator is required, intersect with the already proved nonzero-weight progression. This is a statement about the original coefficients at the same weight.

## 1. Magnetic correlations and their exact mean

Set $f(z)=e^{-\gamma|z|^2}F(z)$ and $h(z)=e^{-\gamma|z|^2}H(z)$. They are bounded, and for $a\in\Lambda$ their translation law is
$$
 f(z+a)=\epsilon_F(a)e^{2i\gamma\operatorname{Im}(z\bar a)}f(z),
 \qquad |\epsilon_F(a)|=1,
$$
with the analogous formula for $h$. Write $\mu_F$ for the normalized cell mean of $|f|^2$.

For any $w\in\mathbf C$ define
$$
 K_w^F(z)=f(z+w)\overline{f(z)}
                   e^{-2i\gamma\operatorname{Im}(w\bar z)} .
$$
The translation law proves that this is $\Lambda$-periodic. Moreover
$$
 e^{\gamma|w|^2}K_w^F(z)
 =F(z+w)\overline{F(z)}
                   e^{-2\gamma|z|^2-2\gamma w\bar z}.                \tag{3}
$$
The right hand side is entire in $w$. Its $w$-derivative equals its $z$-derivative, using the Wirtinger derivative in $z$. It remains periodic in $z$, including for nonlattice $w$. Integrating over a lattice parallelogram, opposite boundary terms cancel. Thus its normalized cell integral is independent of $w$, and evaluation at $w=0$ gives
$$
                   \operatorname{avg}_{\Lambda}K_w^F
                           =\mu_F e^{-\gamma|w|^2}.                 \tag{4}
$$
This establishes the precise correlation used below, with the original Gaussian scale.

The function
$$
                         G(z)=f(z)\overline{h(\lambda z)}
$$
is globally Lipschitz. For a unit real direction $v$, the covariant derivative
$(\partial_v-2i\gamma\operatorname{Im}(v\bar z))f$ has bounded modulus, because that modulus is lattice-periodic; the same holds for $h$. In the derivative of $G$ the two linear magnetic potentials cancel, since $|\lambda|=1$. Hence all directional derivatives of $G$ are uniformly bounded.

## 2. Uniform line averages

Suppose first that $\Lambda$ and $\lambda^{-1}\Lambda$ are not commensurable. Their dual lattices have no common nonzero frequency. Indeed a single nonzero common vector, for a rank-one lattice over the imaginary quadratic field, would put $\lambda$ in that field and make the lattices commensurable.

Except for a countable set of directions, the line flow
$$
                    t\longmapsto (tv,\lambda tv)
$$
is uniquely equidistributed on the product of the two real tori. To check the required uniformity directly, every nonconstant Fourier character has nonzero velocity for such a direction. Its average tends to zero uniformly in the starting point. Approximation of a continuous function by finite Fourier sums proves the same statement for continuous functions.

For each fixed real $t$, the displacement correlation of $G$ is
$$
 G(z+tv)\overline{G(z)}
        =K_{tv}^F(z)\overline{K_{\lambda tv}^H(\lambda z)}.
$$
The magnetic phases have canceled exactly. The line average of this expression therefore tends, uniformly in the starting point, to
$$
                         \mu_F\mu_H e^{-2\gamma t^2}.                \tag{5}
$$

Here is the averaging argument that converts (5) into cancellation of $G$ itself. Replace a line average of length $L$ by its average over forward shifts in $[0,A]$. The difference in these two means has absolute value at most $2A\|G\|_\infty/L$. Cauchy--Schwarz bounds the square of the shifted mean by its double displacement correlation. For fixed $A$, (5), uniformity in the starting point, and bounded convergence give
$$
 \limsup_{L\to\infty}\sup_{z_0}
 \left|\frac1L\int_0^L G(z_0+tv)\,dt\right|^2
 \le
 \frac{\mu_F\mu_H}{A^2}
       \int_0^A\int_0^A e^{-2\gamma(s-t)^2}\,ds\,dt .
$$
The last expression tends to zero as $A\to\infty$. Thus the line means tend uniformly to zero in the starting point for almost every direction.

If the two lattices are commensurable, $G$ transforms under a common sublattice by a fixed unit character, because their magnetic factors again cancel. Multiplication by one plane character makes it periodic. A finite Fourier approximation then proves, for almost every direction and uniformly in the starting point, that its line mean tends to its constant-frequency term. This is precisely $\mathcal G_\lambda(F,H)$: disk averages of each nonzero plane character tend to zero. Both cases prove
$$
 \lim_{L\to\infty}\sup_{z_0}
 \left|\frac1L\int_0^L G(z_0+tv)\,dt-\mathcal G_\lambda(F,H)\right|=0
$$
for almost every unit $v$.

## 3. From lines to the actual circle

Let
$$
                          C(r)=\frac1{2\pi}\int_0^{2\pi}
                                         G(re^{i\theta})\,d\theta .
$$
For fixed $L>0$, replacing the integrand by its average at the angles
$\theta+t/r$, $0\le t\le L$, does not change $C(r)$. The corresponding arc is within $t^2/(2r)$ of its tangent line:
$$
               re^{i(\theta+t/r)}
                       =re^{i\theta}+it e^{i\theta}+O(t^2/r).
$$
The global Lipschitz bound makes the change to the tangent segment
$O(L^2/r)$, uniformly in $\theta$. First let $r\to\infty$ for this fixed $L$. The remaining error is bounded by the angular integral of the supremum, over starting points, of the length-$L$ line error. Then let $L\to\infty$. The previous section and bounded convergence show that
$$
                              C(r)\longrightarrow
                                      \mathcal G_\lambda(F,H).     \tag{6}
$$
No exceptional sequence of circle centers or radii has been removed.

Expand the two entire functions on this very circle. Taylor orthogonality and
$M=2\gamma r^2$ identify its mean exactly with the sum in (1). The sums converge absolutely: Cauchy's estimate in the bounded Gaussian gauge gives
$|u_m(F)|^2=O_F(\sqrt{m+1})$, and similarly for $H$. This proves (1).

## 4. Progressions, resonators, and genuine short intervals

A fixed progression is inserted by its finite roots-of-unity Fourier sum. A fixed phase resonator is a finite linear combination of additional rotations. Thus (1) gives the same original Gram limits for all of these choices. In particular the fixed-progression normalization in R1171 is retained; it is not replaced by an error term independent of the density of that progression.

For completeness we prove the local passage in (2). Let $w_m\ge0$ be any one of the indicated fixed energy sequences, and put
$$
                         L(M)=\sum_m w_m\operatorname{Poi}(M;m)
                                      \longrightarrow c_w .
$$
If $c_w=0$, on a fixed compact standardized interval Stirling gives
$\operatorname{Poi}(M;m)\ge c_{a,b}/\sqrt M$ for large $M$. Nonnegativity then proves (2) directly.

Assume $c_w>0$. Give $X_M=(m-M)/\sqrt M$ the probability weights
$w_m\operatorname{Poi}(M;m)/L(M)$. Its moment generating function satisfies the exact identity
$$
 \mathbf E(e^{tX_M})=
 \exp\!\left(M(e^{t/\sqrt M}-1)-t\sqrt M\right)
       \frac{L(Me^{t/\sqrt M})}{L(M)} .
$$
For every fixed real $t$ it tends to $e^{t^2/2}$. The standard moment-generating-function convergence argument gives weak convergence to the standard Gaussian: exponential bounds give tightness and uniform integrability on compact intervals of the transform variable, and each subsequential limit has the Gaussian moment generating function, which determines that distribution.

Uniform Stirling asymptotics on $a\le X_M\le b$ give
$$
 \frac1{\sqrt M\,\operatorname{Poi}(M;m)}
                          \longrightarrow \sqrt{2\pi}e^{X_M^2/2}.
$$
The limit is bounded on this interval and the limiting Gaussian has no mass at its endpoints. Integrating this expression against the preceding probability measures and multiplying by $L(M)$ proves
$$
 \frac1{\sqrt M}\sum_{M+a\sqrt M\le m\le M+b\sqrt M}w_m
       \longrightarrow
 c_w\int_a^b \sqrt{2\pi}e^{x^2/2}
                    \frac{e^{-x^2/2}}{\sqrt{2\pi}}\,dx
       =c_w(b-a).
$$
Polarization gives the corresponding complex Gram limits. Applying this to all fixed Fourier tests gives the stated local joint phase law. Applying it to the nonnegative source-separating resonator gives the asserted same-weight ratio inequality: if that inequality failed at every relevant weight of the interval, the two energy sums would contradict their strict limiting inequality.

This result pays the archimedean window requirement for later local digit constraints. It does not supply an upper bound for the entire off-central denominator, nor does it place a newly detected denominator prime into its own central weight. Those are separate original arithmetic requirements.
