# R2054 — A weight-two theta series and the original tangent on its fixed zero divisor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-weight-two-theta-series-and-the-original-tangent-on-its-fixed-zero-divisor.md)。以下保留全部证明正文。

# A weight-two theta series and the original tangent on its fixed zero divisor

Let $C=a_{225}$ on $E_1:y^2=x^3+1$ in the original degree-$90$ holomorphic CM frame. Put
$$
                     D(z)=\sigma(z)^{90}x(z)^{43}y(z).
$$
Here $y=x'/2$; the pole order $89$ of $x^{43}y$ makes $D$ a global section of the same line. In the reduced frame $D=-z+(38/7)z^7+O(z^{13})$. Indeed $x=z^{-2}(1-z^6/7+\cdots)$, $y=-z^{-3}(1+2z^6/7+\cdots)$ and $\sigma^{90}=z^{90}(1+3z^6/7+\cdots)$. Under the six scalar rotations $D$ has weight one and $C$ has weight zero. Write $u_n(F)=F^{(n)}(0)$. In particular $u_1(D)=-1$.

There is a fixed weight-two cusp form $F_1$, with the complete old coefficients described below. For every sufficiently large inert $p$ we construct a holomorphic integral form of weight $p+1$
$$
                      G_p=(F_p-AF_1)/p,\qquad
              A(\tau)=E_{p-1}(3d\tau-1/2),\quad d=90.                 \tag{1}
$$
At the original CM mark its value is zero and its ordinary first derivative in the fixed Néron deformation parameter has valuation exactly $v_p(u_{p+1}(C))-1$. The restriction of (1) to the fixed zero divisor of $F_1$ is independent of the choice of integral Hasse lift. The construction also gives its exact twofold $U_p$ return and the infinitesimal Hecke character on its $p$-unit Fourier part.

## The symmetrization and its two precise orientations

Retain $\Lambda=\omega_0\mathcal O_K$, its area $\mathscr A$, $c=\pi d/\mathscr A$, $\kappa=-\pi\omega_0/\mathscr A$, $\kappa'=+\pi\bar\omega_0/\mathscr A$ and the frequency convention of [the harmonic lift](../notes/2026-12-11-a-harmonic-lift-of-the-original-unary-to-one-weight-seven-cm-form-and-its-norm-twists.md). Put $h_0=\langle C,C\rangle>0$ and define
$$
 h(a)=\langle T_{\omega_0 a/d}C,D\rangle,\quad
 H(a)=\frac{h(a)+h(\bar a)}{h_0},\qquad
 F_s(\tau)=\sum_{a\in\mathcal O_K}a^sH(a)q^{Na}\quad(s>0).
$$
The second summand conjugates the lattice argument only. The resulting $H$ is periodic modulo $180$ with the original dyadic Weyl sign. Its entries have fixed algebraic denominators: use the common invariant algebraic Hermitian form of the finite theta representation and divide by $\langle C,C\rangle$. The positive harmonic degree gives holomorphic cusp forms on a fixed tame level. Splitting into old gcd strata and finite characters expresses $F_1$ in fixed weight-two dihedral packets, with their old degeneracies. A single eigenpacket is unnecessary here, and no norm-only invariance of this cross coefficient is assumed.

Write $\tau(t)=i(1+ct)/(2d\sqrt3(1-ct))$. For all $s>0$,
$$
\begin{split}
 h_0\,\kappa^s(1-ct)^{-s-1}F_s(\tau(t))
  ={}&\sum_{n\ge0}u_n(C)\overline{u_{n+s}(D)}\,t^n/n!\\
    &+\left(\frac{\kappa}{\kappa'}\right)^s
      \sum_{n\ge0}u_{n+s}(C)\overline{u_n(D)}\,t^n/n!.               \tag{2}
\end{split}
$$
In the Fourier series of $e^{-c|z|^2}C(z)\overline{D(z)}$ apply respectively $\partial_{\bar z}^s$ and $\partial_z^s$. The frequency multipliers are $\kappa^s a^s$ and $(\kappa')^s\bar a^s$. On integrating by parts in the Gaussian the first leaves $z^s$ and the second leaves $\bar z^s$, giving the two orientations and the single denominator $n!$ as in the harmonic lift. Replacing $a$ by $\bar a$ in the second Fourier sum proves (2). The ratio $\kappa/\kappa'=-\omega_0/\bar\omega_0$ is a sixth root of unity.

For $s\equiv1\bmod6$ only the first sum survives, with $n\equiv0\bmod6$. Its constant is zero. For $s=1$ the sixth term is nonzero because $u_6(C)=35\cdot6!$ and $u_7(D)=38\cdot6!$. Thus $F_1$ has precise order six at the characteristic-zero CM point. For $s\equiv-1\bmod6$ only the second sum survives, with $n\equiv1\bmod6$. In particular its linear coefficient at $s=p$ is $(\kappa/\kappa')^p u_{p+1}(C)\overline{u_1(D)}$.

## The fixed divisor and its marked first jet

Normalize $F_s$ on the same fine tame curve and in the $\sigma=3d\tau-1/2$ family $E_v:y^2=x_E^3+v x_E+1$ used in [the integral Rankin–Cohen comparison](../notes/2026-12-11-an-integral-rankin-cohen-form-returning-the-original-divided-digit-at-the-supersingular-cm-point.md). The inert congruence $a^p\equiv\bar a\bmod p$ and the identity $H(\bar a)=H(a)$ give $F_p\equiv F_1$ on the whole Fourier expansion. As $A\equiv1\bmod p$ on this expansion, the integral tame Fourier expansion principle gives (1) on the entire connected geometric component. In fact the congruence of Fourier expansions, and hence the integrality of the same construction, holds for good split primes as well, because $a^p\equiv a$ at a split place. The following marked jet comparison uses inertness.

Write $\phi_s(v)$ for the algebraic evaluation of the pullback of $F_s$ on the Néron differential of this family. If $N_s^\circ(t)$ denotes the full right side of (2), the first period $A_{\rm per}$ and second solution $K$ from the mixed numerator give
$$
 t=\alpha K/A_{\rm per}=\alpha v+O(v^4),\qquad
 \frac{N_s^\circ(t)}{A_{\rm per}^{s+1}}=b_0 a_0^s\phi_s(v),\quad
 b_0=\frac{h_0\omega_0}{2\pi i},\quad
 a_0=-\frac{\omega_0^2}{2i\mathscr A}.
$$
These are exactly the calibrations of the Rankin–Cohen comparison: $a_0\in K^\times$ and $b_0$ is fixed algebraic and nonzero by applying the self-pairing there at $s=0$. Thus $b_0 a_0^s$ is a unit for all $s$ away from fixed primes. The chosen Hasse lift vanishes exactly at $v=0$ in characteristic zero because it is evaluated at $\sigma=(-1+i\sqrt3)/2$ and $p-1\equiv4\bmod6$. Since $\phi_1$ has order six, the correction $A\phi_1$ has order at least seven. Formula (2) now gives the exact local identities
$$
   G_p(0)=0,\qquad
   \left.\frac{d G_p}{dv}\right|_0
      =\frac{\alpha}{b_0 a_0^p}
        \left(\frac{\kappa}{\kappa'}\right)^p
               \frac{u_{p+1}(C)\overline{u_1(D)}}p .                  \tag{3}
$$
All forms on the left are evaluated in the specified algebraic frame. Because $G_p(0)=0$, a change of integral generating differential multiplies its first jet by a unit. Thus a nonzero reduction in (3) suffices for finiteness of the usual primary group; an infinite primary group forces its vanishing. Comparing only with the first divided digit permits additional vanishings when that group is finite.

More globally let $Z$ be the zero divisor of the **fixed** section $F_1$ on the fixed proper tame curve in characteristic zero. After excluding fixed primes its closure is a finite flat Cartier divisor. Indeed $F_1$ is nonzero, no vertical component occurs after removing primes dividing a nonzero Fourier coefficient, and the proper flat curve is smooth. At a bad remaining fiber of this finite model one may enlarge the finite exceptional set. The marked length-six subscheme at $v=0$ is retained, since the first nonzero Taylor coefficient of $F_1$ is a unit for sufficiently large $p$. On $Z$ the section (1) is intrinsically $F_p|_Z/p$: it is integral by the modular congruence and it is unique because $Z$ is flat at $p$. Replacing $A$ by a different integral lift congruent to it on the special fiber changes $G_p$ by a multiple of $F_1$, leaving this entire restriction unchanged. In particular (3) belongs to a specified first jet on a fixed finite scheme. The Hodge power in which it lies still varies with $p$.

## The unramified Frobenius correction and the actual $U_p$ return

Set $P=(A-1)/p$ on Fourier expansions, write $H_p(a)=H(pa)$, and add a subscript $H_p$ to a form when this replacement is used. On the original coefficients define
$$
                \delta_p(a)=(a^p-\bar a)/p\in\mathcal O_K .
$$
For an inert study prime this is integral also when $p\mid a$. The complete Fourier identity is
$$
               G_p=\sum_a\delta_p(a)H(a)q^{Na}-PF_1.                  \tag{4}
$$
There is no inverse Euler derivative in this formula. As in the Rankin–Cohen comparison,
$P\equiv-2\sum_{n\ge1}\sum_{k\mid n,\ p\nmid k}k^{-1}(-q^{3d})^n\bmod p$.

The nonunit term in (4) must be retained. In fact
$\delta_p(pa)=p^{p-1}a^p-\bar a$, whence
$$
 G_p\equiv\sum_{p\nmid a}\delta_p(a)H(a)q^{Na}
              -V_{p^2} F_{1,H_p}-PF_1\pmod p .                       \tag{5}
$$
Exactly on Fourier series, inertness gives $U_p F_{s,H}=p^s V_p F_{s,H_p}$ by writing each element of norm divisible by $p$ as $pa$. Thus at **all** coefficients and before reduction,
$$
\begin{split}
 U_pG_p&=p^{p-1}V_pF_{p,H_p}-V_pF_{1,H_p}-U_p(PF_1),\\
 U_p^2G_p&=p^{p-1}F_{p,H_p}-F_{1,H_p}-U_p^2(PF_1).
\end{split}                                                           \tag{6}
$$
The last terms are the Hasse correction at the same tame level. Dropping them would incorrectly identify the return with a fixed holomorphic weight-two component alone.

There is also a precise Hecke interpretation of the first term of (5). On $p$-units,
$$
 \delta_p(ab)\equiv\bar a\,\delta_p(b)+\bar b\,\delta_p(a)\pmod p,
 \qquad \delta_p(ea)=\bar e\,\delta_p(a)\quad(e\in\mu_6).
$$
Therefore $\bar a+\varepsilon\delta_p(a)$ is a multiplicative character into the dual numbers over the residue field, with $\varepsilon^2=0$. After separating old gcd strata as in the harmonic lift, multiply by each actual old finite character. The surviving characters on the unit stratum have the unit behavior that cancels $\bar e$, so the products descend from generators to ideals. On a stratum with generator $\Delta$, the complete prefactor includes also the derivative of $\bar\Delta+\varepsilon\delta_p(\Delta)$ and the original dilation $N\Delta$. This realizes the $p$-unit sum in (5) as a finite old linear combination of the first-order coefficients of $p$-depleted Hecke theta series over the dual numbers. The residual weight-two forms include all the actual finite characters. For example at an unramified split prime $\ell=\lambda\bar\lambda$ and on a single surviving character $\chi$, the split Euler trace has first coefficient $\chi(\lambda)\delta_p(\lambda)+\chi(\bar\lambda)\delta_p(\bar\lambda)$. Equation (6) separately treats the nonunit part and the correction from $A$.

For comparison, [the three backtracking multiplicities](R1984-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md) concern the original **four-variable** norm $NQ=N\alpha+N\beta$ and the angular logarithm of $\alpha\beta/\overline{\alpha\beta}$. [The uniform overconvergence theorem](R1987-uniform-overconvergence-and-the-unprojected-supersingular-class-of-the-entire-original-angular-differential.md) determines the full cohomological functional of that differential. [The affine coefficient-144 trace](R1993-the-entire-original-angular-class-on-the-affine-curve-of-coefficient-144-and-the-sharp-elliptic-denominator.md) uses the specific reference $R_*$, the old quaternion weights and an additional Hecke projection to $E_{144}$. Formulas (1)–(6) use the binary norm, the fixed odd section $D$ and a first jet of the zero divisor of $F_1$. The common arithmetic target follows here directly from (3); no identification with those unprojected differentials or with their individual coefficient-144 carrier is needed.
