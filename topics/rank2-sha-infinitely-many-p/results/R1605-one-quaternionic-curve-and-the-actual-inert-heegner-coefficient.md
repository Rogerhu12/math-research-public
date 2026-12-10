# R1605 — One quaternionic curve and the actual inert Heegner coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-same-divided-heegner-coefficient-at-every-sufficiently-large-inert-prime-on-a-common-quaternionic-curve.md)。以下保留全部证明正文。

# The same divided Heegner coefficient at every sufficiently large inert prime on a common quaternionic curve

Let $C=E_{225}$ and $R=E_{5625}$, $K=\mathbf Q(\sqrt{-3})$, and use the marked complex multiplication characters $\psi_A$ and $b_A=[\psi_A^c/\psi_A\bmod p]$ for $A=C,R$. The fixed horizontal primitive $G=\sum H_n z^n$ of the [divided Heegner coefficient theorem](../notes/2026-12-10-a-fixed-horizontal-primitive-and-the-divided-heegner-coefficient-at-the-original-rank-two-curve.md) satisfies the following statement at **every sufficiently large good prime inert in $K$**:
$$
   H_{p+2}\text{ is integral},\qquad
       \overline H_{p+2}\ne0
          \quad\Longleftrightarrow\quad
       v_{\rm MW}(P_C)=1
          \quad\Longleftrightarrow\quad
       \operatorname{length}_{\mathbf Z_p}B_C=2.                    \tag{1}
$$
Here $P_C$ is the actual marked toric point for the fixed weight-two representation of $C$, and $B_C$ is the finite usual Bloch--Kato group of the marked rank-zero form $\theta(\psi_C b_C)$. The condition in (1) implies $\mathrm{Sha}(C/\mathbf Q)[p^\infty]=0$. Moreover the two old parametrizations for $C$ and $R$ may be used on a single fixed Shimura curve for the indefinite quaternion algebra
$$
         B=K+j K,\qquad j^2=10,\qquad jxj^{-1}=\bar x.               \tag{2}
$$
We give the congruence changes needed to pass from $p\equiv-1\bmod360$ to all $p\equiv5\bmod6$. In particular we do not require the individual $90$-torsion points to be rational at $K_p$.

## Conductors and tame conjugates

Set $r=p+1$. Since $6\mid r$, the condition $j=1\bmod6$ on $j\in(\mathbf Z/r)^\times$ always defines an orbit on which the argument for the two signs applies. On old units write $\psi((s))=\epsilon(s)s$, $\epsilon:\,(\mathcal O_K/90)^\times\to\mu_6$ for the original character. The finite old part of $\psi b^j$ is then $\epsilon^{1-2j}=\epsilon^{-1}$, and that of $\psi b^{-j}$ is $\epsilon^{1+2j}=\epsilon^3$. The former conductor keeps the true $2,3,5$ marking. The latter primitive conductor is $\delta(p)$, $\delta^2=-3$, with the rational Euler factors at $2,5$ restored. On the old inert uniformizers the angular character is trivial. On the ramified uniformizer at $3$ every remaining power $j-1$ is even. This gives the same full old local factors as for $j=1$. At the new inert prime the normalized Gauss sum for the projective residue character is its value on the trace-zero line, which is $-1$ since $j$ is odd. The unitary unramified character of $p$ is $-1$. Relative to $\psi^c$ this gives positive sign for $\psi b^j$; relative to $\psi^3/N$ the archimedean change from angular type three to one gives the negative sign for $\psi b^{-j}$.

For the existence of a nonzero central value and a simple derivative one uses the [shifted-prime orbit estimate](../notes/2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) exactly as in the [two signs theorem](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md) and [the opposite companion theorem](../notes/2026-12-10-the-opposite-weight-two-companion-and-the-toric-derivative-on-the-original-curve-at-split-and-inert-primes.md), with $c=6$, $g=1$ and $D=r$. Indeed Möbius inversion over primitive $j\equiv1\bmod c$ uses divisors $d\mid r$ with $(d,c)=1$ and weights $(\varphi(c)/c)(r/\varphi(r))\mu(d)/d$. The nonrational-direction congruence uses at most $6cd$ residue lines, the fixed factor six accounting for $\epsilon^{-2}$, and the scalar contribution is the same $L(1,\chi_K)$ with the Euler deletions of the respective primitive character and mollifier. All small-product and prime-shift estimates in the cited proof are uniform for fixed $c$ and increasing $r$; no modulus $360$ enters them. The Gauss and conductor checks above permit the same folding and shifted derivative subtraction. Every automorphism $\zeta_r\mapsto\zeta_r^j$ in this average fixes $K$ since $j\equiv1\bmod3$. The same critical-value equivariance and the same simple modular abelian quotient used in those proofs transfer respectively nonvanishing and analytic rank one to $j=1$. Thus $L(\psi_A b_A,1)\ne0$ and $L'(\psi_A b_A^{-1},1)\ne0$ for both curves. In particular both genuine Gross--Zagier points exist. The identity $\psi_C b_C^{-1}=\psi_R b_R^{-1}$ uses only their fixed cubic ratio, as in the opposite-companion calculation.

The residual and strict local comparisons in the same proofs apply unchanged. At tame inertia the residual characters of the rank-zero companion are the two conjugates of the fundamental character, whereas those of the opposite companion induce the residual representation of the fixed middle twist of $\eta(3z)^8$. The distinctness and absence of invariants used there require only sufficiently large $p$. The two propagated finite conditions in the self-dual residual plane agree in the rank-zero and original comparison by their equal parity, with the full strict subgroup retained. In particular $B_C[p]=\operatorname{Sel}_p(C/\mathbf Q)$ and $B_R[p]=0$. Since $B_R$ is finite and $p$-primary, it vanishes. The common rank-one factor still has locally primitive Mordell--Weil basis and zero finite quotient through the strict-group comparison with the fixed middle twist. Actual primitivity of its reference Heegner point will use the differential, as before.

## The full old orbit and the integral local length at an arbitrary inert prime

In the [individual length formula](../notes/2026-12-10-the-orders-at-all-conjugate-inert-companion-places-and-a-bound-for-their-sum.md), the old unit orbit is $\Delta_A=\ker\epsilon_A$ on the exact denominator $90$. For every good inert prime,
$$
                 \psi_A((p))=-p,\qquad
                 \epsilon_A(-p)=1,\qquad p\Delta_A=-\Delta_A .        \tag{3}
$$
The first equality follows from the supersingular Frobenius square, or from the central character on positive rational ideals. The second uses $\psi_A((-p))=\epsilon_A(-p)(-p)$. Hence the CRT integral at a marked primitive $p$-division point $P$ still has the identical numerator classes $pa+90t$ and the identical unique generator $-\psi_A(I)$ in the class $p\Delta_A$. Its oriented Fourier sum $X_A$ gives the genuine algebraic multiple of $pL(\psi_A b_A,1)/\Omega_A$ in (3) of the individual length formula, including its sign and rational smoothing. This argument uses the entire physical old orbit; no individual torsion label need be fixed by $[-p]$.

There is a second local issue. Over $\Phi=K_p$ the old ray of modulus $90$ may have an unramified completion $\Phi_f$ of degree $f>1$. This degree is bounded by the fixed ray-class number, and for all sufficiently large $p$ it is prime to $p$. The CM $p$-division extension over $\Phi$ is totally tamely ramified of degree $Q=p^2-1$. The completion of the full ray of modulus $90p$ is the compositum of this CM division field and an unramified extension of bounded degree: its relative inertia at $p$ embeds in $(\mathcal O_K/p)^\times$ by the ray exact sequence and has order at most $Q$, and it contains the division field, which attains $Q$. The remaining quotient is an unramified subquotient of the fixed old ray group. One may take the full compositum with the old unramified field, or any common unramified extension containing all old points. All local and old idempotent denominators arising here are prime to $p$.

In this compositum take the Lubin--Tate uniformizer $\pi^Q=p$ and the marked $p$-character as in the individual length calculation. The full good reduction over the unramified residue extension of degree $f$ has order $(1-(-p)^f)^2$, prime to $p$. The formal logarithm still identifies the square of the maximal ideal with itself. Upon taking the required nontrivial projective character, the finite logarithm lattice in the dual character with exponent $Q-(p-1)$ is $\pi^{Q-(p-1)}\mathcal O_{\Phi_f}$; the torsion exponent one is absent. The trace pairing from the tame field contributes the same factor $Q$ as before and the unramified different is one. The resulting singular dual-exponential lattice in the indicated character is therefore $\pi^{p-1}p^{-1}\mathcal O_{\Phi_f}$. These statements descend without a $p$-power scale: restriction--corestriction gives an integral projector since $p\nmid fQ$, and each required unramified character line after unramified coefficient extension has a unit generator in $\mathcal O_{\Phi_f}$ by the integral normal basis of an unramified extension. Equivalently a primitive normal-basis generator and its finite Fourier conjugates give the trivialization. In particular an unramified character cannot add to the valuation. The fixed old smoothing is a unit, every genuine old Euler term is retained as in (3), and the integral JLK determinant argument with its nonzero specialization applies as in the individual length theorem. Consequently
$$
              v_p(\#B_A)=v_p(X_A)-(p-1)/(p^2-1).                     \tag{4}
$$
For the same reason the integral fixed old Néron and Betti normalizations exclude only a fixed finite set. A change of $P$ by a CM unit changes $X_A$ by a root of unity, of valuation zero.

Finally, the fixed local isomorphism between $R$ and $C$ is defined over $\mathbf Q_p$ at every such prime: the unit $5$ has a cube root by Hensel's lemma since $p\equiv2\bmod3$. The normalized matrix coefficient integral at the translated spherical neighbor remains $1/p$ for both curves; it only uses $a_p=0$ and nontriviality of the character on the $p+1$ neighbors. All old height and period factors are therefore fixed in the ratio of the two Gross--Zagier formulas. The Frobenius $p$ on $\mu_{p+1}$ acts by inversion, preserving the marked prime under coefficient conjugation. Subtracting (4) for the two curves proves precisely the original relative index formula $2v_p(k_p)=v_p(\#B_C)$ on the enlarged set. The local quasi-canonical lift computation uses only inertness, the order-three restriction on the diagonal units and smooth integral old levels. Its fixed reference angular derivative is nonzero, its original angular derivative is zero, and the conjugating old Frobenius may vary in a fixed finite Galois group without changing the unit assertion. Its primitivity conclusion and the [all-orders and global Cartier formulas](../notes/2026-12-10-the-all-orders-horizontal-reduction-and-a-global-cartier-primitive-for-the-heegner-differential.md) now apply to every retained inert prime. This proves (1). If the finite $B_C$ has length two, its $p$-torsion has dimension at most two. The two independent rational points of $C$ already supply that dimension, so the usual Kummer sequence gives $\mathrm{Sha}(C/\mathbf Q)[p]=0$, hence vanishing of the whole usual primary group.

## The common curve and the differential quotient

At each $q=2,5$ the fixed curves have tame nontrivial cubic inertia in their CM characters. To check both directly, the good curve $y^2+y=x^3$ has short model with coefficient $16$, and the two cubic twisting parameters are $15/4$ and $75/4$. Their valuations at $2$ are $-2,-2$ and at $5$ are $1,2$. In the unramified quadratic field $K_q$ these valuations prime to three give nontrivial tame cubic inertia, including at $2$. The associated unitary characters $\tau$ defining the two depth-zero dihedral representations are regular on $\mathbf F_{q^2}^\times$, with residue character $\tau_0$ of order three and $\tau_0^q=\tau_0^{-1}$. In the quaternion division transfer the restriction to $K_q^\times$ consists of the two extensions of $\tau_0,\tau_0^q$ with the fixed central character. This is also immediate from the [level-zero Jacquet--Langlands parametrization of Bushnell--Henniart](https://www.sciencedirect.com/science/article/pii/S0022314X10002337): the division group modulo its principal units is generated by its residue units and a uniformizer interchanging these two characters. Since $K_q/\mathbf Q_q$ is unramified, the uniformizer of $K_q$ is rational. Its value in each extension is one by the trivial central character. The actual projective-torus weight $h_A=\psi_A/\psi_A^c$ has residue $\tau_0^2=\tau_0^{-1}$ and the same value on this uniformizer. Thus either orientation of the physical character occurs in the division transfer. The local toric dichotomy consequently requires division at both $2$ and $5$.

There is no other finite possibility except $3$, since the good local representations have spherical principal series and the transfer is on the split algebra there. The real place is split in the coherent Gross--Zagier algebra. Its ramified set has even cardinality, proving it is exactly $\{2,5\}$, for both curves. In (2) the norm criterion gives the same two places: $10$ has odd valuation at each inert $2,5$, is a square in $\mathbf Q_3$ and is positive at the real place. All other places are split by the unramified norm criterion or splitness of $K$. This verifies the presentation.

Choose one optimal maximal integral torus at the good places and a fixed common neat cover on (2) at the old places. Both differentials $\alpha_C,\alpha_R$ and both morphisms $\Phi_C,\Phi_R$ can be realized there using their respective full old character projectors. The rational fixed-level maps and the CM coefficient projections are as in the fixed differential construction. In particular the quotient of these differentials is an actual meromorphic function on this fixed curve. On the marked component where $\alpha_R(x)\ne0$, it vanishes at the CM point to order at least three, while $\alpha_C$ is not identically zero there: a vanishing on the entire framed component would kill every conductor-one projected point whose old-label changes have been included in the morphism. Indeed all the neighboring points for the chosen base have reduction in a Frobenius conjugate of that component, and are in that conjugate component on the good model. Constancy on the original component would pass to the conjugate with its transported projector and contradict the nonzero characteristic-zero Heegner period. The quotient is to be taken on components where the denominator is not identically zero. This common geometric realization retains the distinction between the rank-two differential and its reference. It establishes no infinitude assertion about unit coefficients of the former.


## 补证：The primitive seventh-power point

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-seventh-angular-differential-and-the-primitive-seventh-power-heegner-point-of-the-original-curve.md)。以下保留全部证明正文。

# The seventh angular differential and the primitive seventh-power Heegner point of the original curve

Let $C:y^2=x^3+225$, let $\psi$ be its arithmetic CM Hecke character, and use the full finite old projector on the actual rational Shimura parametrization and the canonical disk coordinate of [the progression theorem](../notes/2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md). If $J(w)=\sum_m J_mw^m$ is the primitive of the resulting holomorphic differential at the maximal-order CM point, then
$$
              J_1=\cdots=J_6=0,\qquad J_7\ne0.                      \tag{1}
$$
At all sufficiently large good inert study primes the actual Heegner projection with seventh-power old and tame characters has logarithm of valuation $7/(p+1)$, in the coefficient orientation on which the holomorphic logarithm lives. The assertion holds also when $7\mid p+1$ and the character loses a factor seven in its order. It gives a locally and globally primitive point on the corresponding marked line.

Indeed the original first differential vanishes, and the full unit and ramified-uniformizer actions require $m\equiv1\bmod6$. The two completed central factors in the weight-fourteen angular period on the weight-two representation are
$$
                         L(\psi^{13},7),\qquad L(\psi^{15},8).
$$
The first is nonzero by the absolute value formula for angular weight six: the fixed physical $225$ section $s_{225}(2z)$ has leading term $35(2z)^6$, hence its sixth derivative is nonzero. All the fixed factors in the absolute formula are nonzero. [Absolute primitive central values](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md). [Degree-ninety section](../notes/2026-12-08-actions-certificate-for-the-degree-ninety-sigma-section-and-three-physical-first-digits.md).

For the second factor the power $\psi^3$ is the type-three character of conductor $(\delta)$, $\delta^2=-3$, whose newform is $\eta(3z)^8$. The primitive character $\psi^{15}$ still has conductor $(\delta)$: its finite old unit character is the same quadratic character, and it is unramified at two and five. Its induced form has weight $16$, level $9$, and central sign $+1$. For the sign compare the unitary normalizations with those of $\psi^3$. Their quotient is $h^6$, $h=\psi/\psi^c$. At the ramified place this is trivial on units and on $\delta$ since $\delta^2$ is rational. At the other unramified finite places the standard additive character and conductor give no sign change. The angular exponents at infinity differ by twelve. The sign of $\psi^3$ is positive by its positive eta-product Mellin integral.

Here a small absolute estimate suffices. For the normalized coefficients $a_n$ in holomorphic normalization put $F(x)=e^{-x}\sum_{j=0}^7x^j/j!$. Splitting the Mellin integral at the symmetric point and applying the functional equation yields
$$
            \tfrac12 L(\psi^{15},8)
                  =\sum_{n\ge1}a_n n^{-8}F(2\pi n/3).              \tag{2}
$$
The $n=1$ term exceeds $5/6$ since $F(x)\ge1-x^8/8!$ and $2\pi/3<3$. Indices $2,5$ are inert, and $3$ ramifies in the character, so the remaining terms below seven consist only of $n=4$. Its absolute value is at most $1/2$ since the ideal $(2)$ is the only ideal of norm four. For the tail, $|a_n|/n^8\le d(n)/\sqrt n\le2$, directly from the CM ideal sum. For $n\ge7$, monotonicity and the ratios of successive terms in the truncated exponential give $F(2\pi n/3)\le2e^{-2n}(2n)^7/7!$. Consecutive upper bounds have ratio at most $e^{-2}(1+1/7)^7<1/2$. Hence the total remaining absolute contribution is at most $8e^{-14}14^7/7!<1/5$; for example $e^{14}>10^6$, $14^7<110000000$ and $7!>5000$. Thus (2) is positive.

The old vector is the full nonzero toric projection fixed in the first differential comparison. For $h^{\pm7}$ its full finite old character is unchanged. Consequently the old local matrix-coefficient factor is nonzero, by the choice of the vector. The actual spherical factors off the old places are the normalized unramified factors. At infinity take the sixth raised vector in the holomorphic discrete series; the matching character pairs with this one-dimensional compact rotation type with nonzero factor. The archimedean period at the center is a nonzero scalar times $7!J_7$, by the disk coefficient computation. The two nonzero central values and the [Cai–Shu–Tian identity (2.1)](https://arxiv.org/pdf/1408.1733#page=17) prove (1) in this direction as well.

For the finite-place assertion choose a fixed algebraic local parameter at the old point and a finite normal field of definition. Order of vanishing of the differential is independent of parameter, so its primitive has first term $c z^7$ with algebraic $c\ne0$. Outside finitely many primes this coefficient and all coordinate changes of first order used for the fixed model are units. At an inert $p$, apply Frobenius simultaneously to the old point, its parameter and the old coefficients as in [the first differential comparison](../notes/2026-12-10-the-two-fixed-waldspurger-values-in-the-first-differential-of-the-actual-heegner-parametrizations.md). The conductor-one neighbors in their common disk have first terms $\rho(t)s$ for the primitive tame character on the cotangent, with $v_p(s)=1/(p+1)$. The old primitive is a linear combination of the formal elliptic logarithms of fixed algebraic maps after subtracting their values at the center. Its truncation through degree seven gives the value modulo valuation $8/(p+1)$. To justify this assertion on the ramified disk, the maps have integral formal expansions at good primes; in an integral height-two coordinate for the elliptic target the logarithm is integral through degree $p^2-1$. In a Honda coordinate its subsequent terms have degrees $p^{2i}$ and denominators $p^i$. At valuation at least $1/(p+1)$ all such terms have valuation greater than $8/(p+1)$ for large $p$. An integral change of coordinates preserves the assertion.

Project now onto the character $\rho^7$. The constants cancel and the first surviving term is
$$
                       (p+1)(\sigma c)s^7
                                  \pmod{\mathfrak m^8}
$$
up to the fixed old mass and a unit seventh power from the tangent coordinate. Here $\mathfrak m$ is the maximal ideal of the tame ring-class completion after an unramified base extension. The old Galois coefficient also has its seventh power since its order divides six. This is the seventh power of the same genuine admissible full ray character selected by the nonzero first reference differential. That character factors through the primitive modulus $p$ in the new direction as soon as $p+1>7$, whether or not its order is the whole $p+1$. There is no loss from the stabilizer when $7\mid p+1$: the sum contains all $p+1$ neighbors, and the factor seven is a $p$-unit. A Frobenius action on the old ray may permute its labels; all labels have already been transported together, without requiring that action to be trivial. The CM coefficient line at this tame orientation has positive logarithmic valuations in $7/(p+1)+\mathbf Z_{\ge0}$ for $p+1>7$. Equivalently in the full tame Lubin–Tate extension its formal logarithm lattice is $\pi^{7(p-1)}\mathcal O$ after unramified scalar extension, $\pi^{p^2-1}=p$. The computed point generates the local line. The coefficient-conjugate period has the same divisibility at the inert marked place since the rational Frobenius $p$ acts by inversion on $\mu_{p+1}$. Thus the global point is primitive as well.

The associated global toric derivative is nonzero by the Gross–Zagier identity (2.4) for the same parametrization. Indeed the actual projected algebraic point is nontorsion by its computed logarithm, and its Hermitian height against its conjugate is positive. To distinguish the two factors, compare the weight-two characters $\psi u^7,\psi u^{-7}$ with $\psi h^7,\psi h^{-7}$ where $u=[h\bmod p]$. The two high-weight signs are positive by the two central nonvanishings just proved. The old components agree on their entire nonsplit local tori. At $p$ the new nontrivial conductor-one tame factors are trivial on rational residue units; each normalized Gauss sum is its value on the trace-zero line, which is $-1$ for the odd power seven. The unitary factor on the rational uniformizer is $-1$, so these local changes have sign $+1$. At infinity the changes from the absolute angular exponents $15$ and $13$ to $1$ have signs $-1$ and $+1$ respectively. Therefore $\psi u^7$ has a simple central zero and $\psi u^{-7}$ has nonzero central value. The residual comparison with the two fixed high-weight forms of (1) applies even if $7\mid p+1$: their residual local inertia powers remain $1\pm7(1-p)$ and their Frobenius conjugates, distinct and nontrivial away from the fixed small exceptions. The strict residual groups vanish by Kato for these two fixed forms. The residual usual groups inject into their finite local lines. The rank-one point fills the first, and the rank-zero marked group is zero by the evenness of its finite length-one alternative as in the progression theorem (the rank-zero abelian variety has finite Tate–Shafarevich group by modular rank zero). This proves the integral conclusions for the seventh power.

At primes with $(7,p+1)=1$ this is the explicit coefficient conjugate $j=7$ of the physical companion; $p\equiv1\bmod7$ and $p\equiv-1\bmod360$ are one positive-density example. In particular local primitivity here applies to the actual original parametrization, in addition to existence of a primitive abstract Mordell–Weil basis. The physical $j=1$ period on $C$ has its first differential zero and lies in a different tame eigenspace.


## 补证：The thirteenth angle and the surviving rotation types

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-thirteenth-angular-differential-of-the-original-heegner-map-and-the-two-smallest-rotation-types.md)。以下保留全部证明正文。

# The thirteenth angular differential of the original Heegner map

Let $C:y^2=x^3+225$, write $\psi$ for its arithmetic CM Hecke character and $\delta^2=-3$. Use the full finite torus projector and the horizontal disk coordinate at the maximal-order point on the Shimura curve from [the seventh angular differential](../notes/2026-12-10-the-seventh-angular-differential-and-the-primitive-seventh-power-heegner-point-of-the-original-curve.md). Denote the coefficients of the primitive of the resulting holomorphic differential by $J_m$. The two lowest nonzero rotation types are exactly
$$
                          7,\qquad 13.
$$
This identifies the first type that distinguishes points differing by a nontrivial seventh-root rotation on the tame orbit.

## The first central value

The angular period at $m=13$ has central factors $L(\psi^{25},13)$ and $L(\psi^{27},14)$. The absolute central-value formula for the first factor uses the twelfth derivative of the actual unary section $s_{225}(2z)$. By [the six-sigma expression](../notes/2026-12-08-actions-certificate-for-the-degree-ninety-sigma-section-and-three-physical-first-digits.md) the six arguments of the sigma product for $s_{225}(z)$ are
$$
   3\delta,\quad 2\delta,\quad 2\delta,\quad 5,\quad
                        2+3\omega,\quad 2+3\bar\omega .
$$
The leading coefficient is $35z^6$. For the equianharmonic lattice the expansion of the sigma function begins
$\sigma(z)=z(1-G_6 z^6/6+O(z^{12}))$ with $G_6\ne0$. Indeed $g_3=140G_6\ne0$ on the nonsingular curve with $g_2=0$. The last two arguments have trace one and norm seven. Their power sums satisfy $S_0=2$, $S_1=1$, $S_j=S_{j-1}-7S_{j-2}$, hence $S_6=-286$. The sum of the sixth powers of all six arguments is
$$
              -27(3^6+2\cdot2^6)+5^6-286=-7800.
$$
The coefficient of $z^{12}$ in $s_{225}(z)$ is consequently $35\cdot1300G_6$, which stays nonzero after the dilation by two. The [absolute primitive central-value identity](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) proves $L(\psi^{25},13)\ne0$.

## The second central value

As for the exponent fifteen, $\psi^{27}$ has the same finite conductor $(\delta)$ as $\psi^3$. The inducing finite character is quadratic, and raising it to the ninth power preserves it. At the place of $\delta$, the quotient of the unitary normalizations is $h^{12}$ with $h=\psi/\psi^c$; it is trivial on units and on a uniformizer there. The other finite factors give no change of sign. The angular exponents at infinity differ by twenty-four, so the central sign is positive. The induced form has weight $28$ and level $9$. For its holomorphic Fourier coefficients $a_n$ and $F(x)=e^{-x}\sum_{i=0}^{13}x^i/i!$, the symmetric Mellin integral is
$$
                       \tfrac12 L(\psi^{27},14)
                   =\sum_{n\ge1}a_nn^{-14}F(2\pi n/3).
$$
For $n=1$ the term exceeds $99/100$ by $F(x)\ge1-x^{14}/14!$ and $2\pi/3<3$. Below thirteen the only remaining possible indices are four and seven: rational primes two, five and eleven are inert, and three divides the conductor. The ideal $(2)$ contributes at most $1/2$ in absolute value. The two ideals of norm seven contribute together at most $1/\sqrt7$, since $F(2\pi\cdot7/3)<F(14)<1/2$. To see the latter inequality, pair the term of index $13-i$ of $e^{14}$ with that of index $14+i$ for $0\le i\le13$. The ratio of the latter to the former is
$$
                  \prod_{k=1}^i \frac{14^2}{14^2-k^2}\ge1.
$$
The remaining upper tail is strictly positive.

For $n\ge13$ the CM ideal count gives $|a_n|/n^{14}\le d(n)/\sqrt n\le2$. Monotonicity and the ratio between consecutive terms of the truncated exponential give $F(2\pi n/3)\le2 e^{-2n}(2n)^{13}/13!$. The bound from one $n$ to the next has ratio at most $e^{-2}(1+1/13)^{13}<1/2$. The absolute tail is therefore at most $8(26/e^2)^{13}/13!<1/12$. For the last inequality use $e^2>7$, $(26/7)^3<54$, $26/7<4$ and $8\cdot4\cdot54^4<13!/12$. The three possible deductions from the initial term sum to at most $1/2+1/\sqrt7+1/12<99/100$. Thus $L(\psi^{27},14)>0$.

The exponent $m=13$ has the same complete old torus character as $m=1,7$, including the ramified uniformizer action; the full finite projected test factor is unchanged. The holomorphic discrete series contains the thirteenth angular type in the matching orientation, and equivalently its twelfth raising operator computes $13!J_{13}$ up to a nonzero frame factor. The toric period formula therefore gives $J_{13}\ne0$. The original $J_1$ vanishes, $J_7\ne0$ and all allowed types satisfy $m\equiv1\bmod6$, proving the assertion. In particular the first nonzero degree outside $7\mathbf Z$ is exactly thirteen. This uses fixed central values and does not require effective bounds for the first nonzero coefficient in a varying arithmetic progression.

As in the proof for seven, at any sufficiently large good inert $p$ the actual projected Heegner point at the thirteenth tame character has logarithm of valuation $13/(p+1)$ and is primitive in that local line. The old marking is transported by Frobenius. Use the linearized tame parameter at the special fiber with character $\rho$. Terms through degree thirteen on this disk equal those of the characteristic-zero horizontal expansion after the common unramified framing and linear tangent scaling modulo terms of degree greater than thirteen; equivalently use the tame-coordinate comparison on the original curve. Orthogonality kills the degree-seven term and leaves $(p+1)(\sigma J_{13})s^{13}$ times an unramified unit. The comparison is at a fixed finite order, so the algebraic differential, coordinates, and nonzero leading coefficients are integral units outside a fixed finite set. The finite stabilizer when thirteen divides $p+1$ has order prime to $p$. In particular the thirteenth-power period gives a second control character for the actual curve. It does not give the first-power logarithm, whose first differential vanishes.

## 补证：Joint shifted angular means and true minors

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-shifted-archimedean-mean-of-the-actual-heegner-differentials-in-every-fixed-progression.md)。以下保留全部证明正文。

# The shifted archimedean mean of the actual Heegner differentials in every fixed progression

Use the fixed original angular projector for $W=E_{225}$ or $E_{5625}$ and the canonical complex disk $w$ at its maximal-order CM point. Write its projected primitive as $J_W(w)=\sum_{m\ge1}J_{W,m}w^m$. Here $w$ is the unit disk coordinate before any rescaling to an algebraic period frame. The selected orientation gives $J_{W,m}=0$ unless $m\equiv1\bmod6$. We give a sharp mean for every fixed stride and all its finitely many fixed shifts. The leading constant is independent of the stride after accounting for its density.

Let $N$ be a positive multiple of six, let $a\equiv1\bmod6$, and let $u,v$ be fixed multiples of six. Extend the coefficients by zero at nonpositive indices. There is a constant $b_W>0$, computed on the original connected Shimura component, with
$$
 \lim_{X\to\infty}{1\over X}
    \sum_{\substack{1\le m\le X\\m\equiv a\bmod N}}
       m\,J_{W,m+u}\overline{J_{W,m+v}}
          ={6 b_W\over N}\,\mathbf 1_{u=v}.                         \tag{1}
$$
In particular, let $v_1,\ldots,v_k$ be distinct fixed multiples of six. The actual translated coefficient determinants satisfy
$$
 \sum_{\substack{1\le m_1<\cdots<m_k\le X\\m_i\equiv a\bmod N}}
   (m_1\cdots m_k)
       \left|\det(J_{W,m_i+v_j})_{i,j\le k}\right|^2
                  \sim (6b_W X/N)^k .                                \tag{2}
$$
The order of limits in these equations holds $N$ and the shifts fixed.

## The circle on the original component

Put $G=\mathrm{PSL}_2(\mathbf R)$ and let $\Gamma$ uniformize the chosen connected component. Choose its lift of the CM point as the origin, and put
$$
        f_W(\Gamma g)=(g^*dJ_W)_0(\partial/\partial w),\qquad
        b_W=\int_{\Gamma\backslash G}|f_W|^2\,dg ,
$$
where Haar measure has total mass one. The function is bounded and continuous, also for a cuspidal holomorphic differential at noncompact level. It has Haar mean zero since it has nontrivial weight under $K_0=\mathrm{SO}(2)$. It is nonzero on this component by the [progression theorem for the genuine angle](../notes/2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md) and the first reference differential.

Write $k_\theta w=e^{i\theta}w$ and $a_r w=(w+r)/(1+rw)$ for $0<r<1$. Then
$$
  f_W(\Gamma k_\theta a_r)=(1-r^2)\sum_{m\ge1}
                           mJ_{W,m}r^{m-1}e^{im\theta}.
$$
Let $S=k_{2\pi/N}$ and $t=N/6$. The diagonal $G$-orbit through $(\Gamma S^j)_{0\le j<t}$ is dense in $(\Gamma\backslash G)^t$. Indeed the rational-commensurator calculation at this CM point in the progression theorem gives $S^{j-i}\notin{\rm Comm}(\Gamma)$ for unequal indices in that range. The diagonal subdirect-product and lattice argument there applies on this same component.

As $r\uparrow1$, the law of
$$
     \big(\theta,\,(\Gamma S^j k_\theta a_r)_{0\le j<t}\big)
$$
for uniform $\theta$ tends to the product of uniform circle measure and Haar probability on the full product quotient. For the unweighted circle this is [Shah, Corollary 1.2](https://arxiv.org/pdf/math/0002184#page=4), applied after inversion with the simple diagonal $G$, its connected maximal compact symmetric subgroup and the escaping geodesic. The compact orbit is closed; the density hypothesis is exactly the diagonal density just proved, since the geodesic escapes modulo the compact and $G$ is simple. For the additional circle coordinate the same proof applies to uniform measure restricted to each sufficiently small arc: this is the measure on the set $\Psi$ in the proof of that corollary, equations (12)–(13) and Claim 6.3. Subdivision proves convergence on every arc, and approximation by step functions gives any continuous weight of $\theta$. This justifies keeping the Fourier phase in the shifted comparison. [Arc version in the proof](https://arxiv.org/pdf/math/0002184#page=15).

## Shifted Fourier coefficients

Projection of the displayed angular Fourier series to $m\equiv c\bmod N$ uses the $N$ rotations. If $c\equiv1\bmod6$, the six rotations in each class modulo $t$ contribute identically, using the actual order-two action of $\delta$ as well as the unit rotations. Hence the projected function is
$$
             B_c(\theta,r)=t^{-1}\sum_{j<t}
                  e^{-2\pi i cj/N} f_W(\Gamma S^j k_\theta a_r).
$$
For distinct limiting coordinates the Haar integral of $f_W\overline{f_W}$ factors and is zero. On one coordinate it equals $b_W$. For finitely many distinct shifts $v_j$, take the squared norm on the circle of $\sum_j z_j e^{-iv_j\theta} B_{a+v_j}(\theta,r)$, with arbitrary complex $z_j$. In the limiting law the phase integral kills every off-diagonal shift, including shifts differing by a multiple of $N$. The limit is $b_W t^{-1}\sum_j|z_j|^2$. Multiplying any summand by $r^{-v_j}$ does not change its limit. Parseval now gives
$$
  (1-r^2)^2\sum_{m\equiv a(N)}
  \left|\sum_j z_j(m+v_j)J_{W,m+v_j}\right|^2 r^{2m-2}
                  \longrightarrow b_Wt^{-1}\sum_j|z_j|^2.
$$
The finitely many terms with $m\le0$ disappear in this normalization. Apply the Hardy–Littlewood–Karamata Tauberian theorem to this nonnegative series with $r^2=e^{-s}$. Its partial sum up to $X$ is asymptotic to $X^2 b_W\sum|z_j|^2/(2t)$ for a nonzero coefficient vector. Partial summation with $1/m$ gives leading term $X b_W\sum|z_j|^2/t$. For each fixed $v$, the one-shift bound in particular gives $\sum_{m\le X,\ m\equiv a(N)}m|J_{W,m+v}|^2=O_{v,N}(X)$. Thus the factors $(m+v_j)/m$ may now be replaced by one at cost $o(X)$, by splitting at a fixed large index and using Cauchy–Schwarz. Polarization gives (1). Cauchy–Binet on the matrix with rows $\sqrt m(J_{W,m+v_j})_j$ gives (2).

For the two curves independently, (1) implies that every fixed interval $[\lambda X,X]$, $0<\lambda<1$, eventually contains a member of the progression with $J_{R,m}\ne0$ and
$$
                     |J_{C,m}/J_{R,m}|^2\le 2b_C/b_R .
$$
Otherwise the two separate square means on that interval contradict each other. The bound is independent of $a,N,\lambda$; the threshold for $X$ may depend on them. Via the [real square comparison](../notes/2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md), this bounds the physical Hermite ratio at those indices whenever its reference coefficient is nonzero, after converting the two complex disk normalizations by their fixed nonzero period factors. In fact $J_{R,m}\ne0$ guarantees both reference central factors are nonzero, hence also its physical coefficient. The target coefficient is permitted to vanish.

The sharp archimedean means above estimate the differentials and their translated determinants. Bounds for denominators of ratios of physical coefficients, or for the valuation of a specified coefficient at the prime varying with it, require additional arithmetic information.