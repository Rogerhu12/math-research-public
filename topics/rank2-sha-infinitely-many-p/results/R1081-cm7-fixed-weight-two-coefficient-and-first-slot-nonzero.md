# R1081：固定权二系数与原第一辅助首导数的非零奇异值

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明。** 对[U3 的同一个第一槽](R1081-cm7-finite-ray-determinant-and-two-first-derivatives.md)，固定 η=2+√−7 给真实 C_* 非零以及实际 j_b 的非零奇异读数。第二槽 j_v 的角色不同；本结论不推整杯非零。

Use the physical $B=X_0(49)^{(5)}$ with CM by $\mathcal O_K$, $K=\mathbf Q(\sqrt{-7})$, and the notation of (T3), (U2) and (U3). Put $h=\widetilde h_\beta$ with $h(O)=1$ and use the even Teichmüller weights $m_d=\omega(d)^{-2}$ on $d\in\mathbf F_p^\times$. Their total on the pairs $\{d,-d\}$ is zero exactly. Functions and units in multiplicative groups tensored with $\mathbf Z_p$ are written additively. A valuation, a differential, or a local Kummer value then acts linearly on the tensor.

## A single fixed CM divisor computes the correction

Take once and for all $\eta=2+\sqrt{-7}$. Its norm $n$ is $11$ and $\eta^2-n\ne0$. Fix a short Weierstrass model for $B$ and its invariant differential $\omega_B$, related to the minimal integral model by a fixed rational change of coordinates. Its period lattice is denoted $\Lambda$. In the complex coordinate $z=\int\omega_B$ use the short-model horizontal coordinate $x=\wp_\Lambda(z)$, absorbing a fixed translation and scale from any initial model. These choices are integral with unit differential away from a fixed finite set of primes. Let
$$
 \Psi_\eta(P)=\prod_{Z\in(B[\eta]\setminus\{O\})/\{\pm1\}}(x(P)-x(Z)),
 \qquad
 c_\eta=([\eta]_*h)(O).
$$
The divisor of $\Psi_\eta$ is $[\eta]^*[O]-n[O]$. Since $h(P)=\sum_{d/\pm}m_d\log(x(P)-x(dB_p))$ in the multiplicative tensor, taking its complete norm at $O$ gives the exact equality
$$
 c_\eta=\sum_{d\ne0}m_d\Psi_\eta(dB_p).                                  \tag{V1}
$$
Here $\log$ in the product description denotes the additive notation only. Each pair $\{Z,-Z\}$ gives two equal factors at the $d/\pm$ points, producing precisely the full $d\ne0$ sum. The constant sign for reversing $x(Z)-x(dB_p)$ is killed by the zero total mass, and the $Z=O$ factor is $h(O)=1$. The $\eta$-division and $\beta$-division supports never meet away from the inverted levels by good reduction. At a prime of residue characteristic $11$ in a good model, a specializing $\eta$-point and a nonzero $\beta$-point still have coprime orders; if the former reduces to $O$, $h$ takes a unit there by its normalization. Thus adjoining $11$ for this calculation creates no new nonunit in $c_\eta$.

Write $t_\eta=\omega(\eta\bmod\beta)$, using the embedding into the CM factor at the rational prime under study. For all large $p$ on the prescribed split ray, $n-t_\eta^2$ is a $p$-unit. In fact its reduction is $n-\eta^2\bmod\beta$, and the nonzero algebraic integer $n-\eta^2$ has fixed norm. Define the actual old unit tensor
$$ C_*=(n-t_\eta^2)^{-1}c_\eta .                                          \tag{V2}$$
From (U2), $c_\alpha=(q-1)C_*$ for the physical auxiliary $\alpha$ at *every* allowed $\lambda$. As the $\beta$-generator is multiplied by $d$, (V1) scales by $\omega(d)^2$. Its residual descended cohomological angle is $r_1=d_B/e_B$, without a tame quadratic twist. In particular (V2) is independent of the choice of $\lambda$ for fixed $p,B_p$.

## The invariant coefficient is algebraic and nonzero

Define the fixed complex Eisenstein value using the common analytic continuation at $s=0$
$$
 G_2^*(\Lambda)=\lim_{s\longrightarrow0}\,
     \sum_{\lambda_0\in\Lambda\setminus\{0\}}
          \lambda_0^{-2}|\lambda_0|^{-2s}.
$$
Lattice coset decomposition gives
$$
 \sum_{Z\in B[\eta]\setminus\{O\}}\wp_\Lambda(Z)
       =(\eta^2-n)G_2^*(\Lambda).                                         \tag{V3}
$$
Indeed regularize the Eisenstein sums on the disjoint cosets of $\eta^{-1}\Lambda/\Lambda$. For each nonzero coset represented by $z_Z$, subtract the sum on $\Lambda\setminus\{0\}$ prior to taking $s$ to zero. The difference is absolutely and locally normally convergent near $s=0$, as its distant paired summands are $O(|\lambda_0|^{-3-2\Re s})$ on a fixed compact neighborhood. In the limit the difference is exactly $\wp_\Lambda(z_Z)$. The left side of the full, unsubtracted sum before taking the difference is $\eta^2|\eta|^{2s}G_{2,s}(\Lambda)$, whereas the $n$ subtracted copies give $nG_{2,s}(\Lambda)$. This proves (V3), including its sign. The left side is a finite Galois-stable sum of algebraic short-model coordinates over $K$. Thus $G_2^*(\Lambda)$ lies in $K$ in the chosen algebraic differential, and its integrality outside a fixed finite set follows immediately from (V3).

To show it is nonzero, class number one gives $\Lambda=\Omega\mathcal O_K$ for some nonzero fixed period. Define the unitary unramified Hecke character $\rho((a))=(a/|a|)^{-2}$; this is well defined since the only units are $\pm1$. The regularized series for the unit lattice satisfies $G_{2,s}(\mathcal O_K)=2L(1+s,\rho)$. The nontrivial infinity types of $\rho$ and $\rho^2$ give holomorphy of these Hecke $L$-functions at one. For real $t>1$ the Euler products and $3+4\cos(x)+\cos(2x)=2(1+\cos(x))^2\ge0$ give
$$
 \zeta_K(t)^3\,|L(t,\rho)|^4\,|L(t,\rho^2)|\ge1 .
$$
If $L(1,\rho)$ vanished, the left side would tend to zero because $\zeta_K$ has only a simple pole there. Hence $G_2^*(\Lambda)=2\Omega^{-2}L(1,\rho)\ne0$. Together with (V3) this excludes only finitely many primes dividing its numerator or denominator. No numerical approximation or assertion about reductions of a varying period is needed.

At the physical place $\beta$, choose an integral parameter $s$ with differential $\omega_B$ at $O$, linearizing the Teichmüller action. One can average a parameter with differential $\omega_B$ against $\omega^{-1}$ under the $p-1$ Teichmüller endomorphisms of the formal group; the result still has derivative one and is an integral coordinate. Its logarithm with the chosen differential is $z=s+O(s^p)$ by Teichmüller equivariance, as a formal characteristic-zero identity. Only the coefficients through degree three are used. The equality is not being evaluated by substituting the torsion point into the untruncated elliptic logarithm. The Laurent expansion in that parameter gives
$$
  \log(s^{n-1}\Psi_\eta(s))
     =-\tfrac12\sum_{Z\ne O,\,\eta Z=O}x(Z)\,s^2+O(s^3)
     =\tfrac{n-\eta^2}{2}G_2^*(\Lambda)s^2+O(s^3).                       \tag{V4}
$$
Use $\wp(z)=z^{-2}+O(z^2)$ in the fixed short model and sum over unordered pairs for the sign and the factor $1/2$. The expression $s^{n-1}\Psi_\eta(s)$ itself is an integral unit power series at these good primes, with leading constant one. Thus (V4) can be read in the ring of truncated principal units modulo $s^3$ using only the integral coefficients $1$ and $1/2$ of the logarithm. A free rescaling of the original differential would multiply its graded value by a fixed unit square.

The primitive point $B_p\in B[\beta]$ belongs to the connected height-one kernel at this place. Put $s_1=s(B_p)$, a local uniformizer after the prime-to-$p$ unramified frame extension, of absolute valuation $1/(p-1)$. The physical labels have $s(dB_p)=\omega(d)s_1$. The leading polar factors of $\Psi_\eta(dB_p)$ therefore cancel in (V1) by zero total mass and prime-to-$p$ Teichmüller roots. Summing the quadratic coefficient (V4) with $m_d$, then applying (V2), gives
$$
 \operatorname{gr}_{s_1}^2 C_*=\frac{p-1}{2}
    \frac{n-\eta^2}{n-t_\eta^2}G_2^*(\Lambda)
    \equiv\frac{p-1}{2}G_2^*(\Lambda)\pmod{\beta}.                        \tag{V5}
$$
Here the graded coefficient is that of $s_1^2$, and the same fixed physical differential is used on both sides. The residue is nonzero outside the fixed exceptions above. The $p$th power of a local unit has, after removing its residue-field prime-to-$p$ factor, depth at least $p$ on this first layer. This proves that $C_*$ has nonzero Kummer class in the true old $r_1$ block.

## Singular value of the same quadratic tester

The frame $M$ is of degree prime to $p$ and $L'/M$ is the cyclic degree-$p$ auxiliary quotient. Take $\Sigma$ as in (U3). Keep $\sigma=g H'$ and its actual action on points. We use the Shapiro orientation in which multiplication by $\sigma-1$ corresponds to $b\mapsto\sigma b-b$. Reversing that generator reverses both first derived rows.

For $b=H(C)$ we have $N_{L'/M}b=c_\alpha=pm C_*$. Consequently $b^\circ=b-m\,\operatorname{res}C_*$ has norm zero exactly in the field tensor. Hilbert 90 there, followed by flat tensor with $\mathbf Z_p$, supplies $z$ with $b^\circ=(\sigma-1)z$. This field calculation is used only to read a localization of the existing integral $H^1$ class of (U3). To check the identification, apply twisted Shapiro to $(\sigma-1)z$ and take its image in $I/I^2$. It is $\operatorname{Kum}(N_{L'/M} z)$ after the actual prime-to-$p$ character projection. The subtracted base unit under Shapiro is a multiple of the trace element $1+\cdots+\sigma^{p-1}=(\sigma-1)^{p-1}$ modulo $p$. This term has zero first image. Projecting to $r_1$ ensures $H^0(K,r_1)=0$; the unique integral lift of (U3) and the field calculation agree by naturality and injectivity of inflation in degree one. Changing $z$ by a base field term changes its norm by a $p$th power. This procedure does not use Hilbert 90 on $S$-units and does not test an $H^2$ class after restriction to a field.

At a chosen place of $M$ above $\lambda$ the $\lambda$-division parameter $C$ specializes to $O$ on $B$, so $b\equiv h(O)^m=1$. Write $\varpi$ for a local uniformizer of $L'$ and
$$\zeta_\lambda=\overline{\sigma(\varpi)/\varpi}.$$
This is a primitive $p$th root for the actual tame orientation. The choice of $\varpi$ leaves it unchanged. Use the logarithm on the residue field of $M$ extending the chosen $\ell$ on $\mathbf F_q^\times$. This extension exists and is unique on the $p$-primary part: the residue degree is prime to $p$ and $v_p(q-1)=1$. Since $\lambda$ is totally ramified in $L'/M$, $\sigma$ acts trivially on the residue of every unit. Writing $z$ as a uniformizer power times a unit in the local field tensor yields
$$
 \operatorname{ord}_{M_\lambda}(N_{L'/M}z)
 =\operatorname{ord}_{L'_\lambda}z
 \equiv-\frac{m\,\ell(\overline{C_*})}{\ell(\zeta_\lambda)}
    \pmod p.                                                              \tag{V6}
$$
The valuation equality uses residue degree one, and the congruence uses $\sigma z-z=b^\circ$ with $\bar b=1$. The same congruence is preserved by the actual $r_1$ projection; $C_*$ is already in its physical multiplication angle. The possible overall scalar on comparing local Tate frames or the opposite auxiliary generator is a unit. Thus a place with $\ell(\overline{C_*})\ne0$ gives an actual nonzero singular component of $j_b$. It is not an assertion about a different cup in the same total angle.

Such places can be combined with the previous (T1) prescriptions. The Kummer character over the frame for $C_*$ is $d_B/e_B$; it is distinct from $(d_B/e_B)\vartheta$ for the previous $w$, from $e_B$ and $e_B\vartheta$, from $\chi^{-1}$ for the circular quadratic coordinate, and from the trivial character for $\mu_{p^2}/\mu_p$, with the same large-$p$ exceptions as before. The chosen prime-to-$p$ auxiliary Frobenius acts as $-1$ on each research axis and as $1$ on this ratio and on $\mu_p$, so a nonzero Kummer value on $C_*$ can actually be prescribed. Passing to its prime-to-$p$ residue degree scales by a unit. A nonzero independent central commutator variation remains available because its commutators map to zero in every abelian Kummer quotient over the frame. Within any trivial circular-component condition the earlier restriction $\ell(p)=0$ is kept. These arguments prescribe the value in (V6) on the whole tester of (T3), including its complete $H'$ norm. The second factor $j_v$ in (U3) has the other coefficient $e_B\vartheta$ and is unramified at $\lambda$. No nonzero value of $j_v$ or of the integral cup $j_b\cup j_v$ follows from (V6).
