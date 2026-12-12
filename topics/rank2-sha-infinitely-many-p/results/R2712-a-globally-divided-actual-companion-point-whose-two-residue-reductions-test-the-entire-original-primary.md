# R2712 — A globally divided actual companion point whose two residue reductions test the entire original primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-globally-divided-actual-companion-point-whose-two-residue-reductions-test-the-entire-original-primary.md)。以下保留全部证明正文。

# A globally divided actual companion point whose two residue reductions test the entire original primary

Use the fixed curves $A,B,C$ with coefficients $225,2025,25$, the old point $Q=(-9,36)$ on $B$, the original numerator $U_q$ and exchanged reference $U'_q$ of [the two-source construction](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md). Let $p$ be sufficiently large, split or inert in $K=\mathbf Q(\sqrt{-3})$, $h\ge1$, and $m=p^h$. At a good rational split prime $q$ choose the nontrivial cubic action $\delta$ and require
$$
                 \pi_B(q)\equiv1+p^h\bmod p^{h+1}\mathcal O_K .          \tag{1}
$$
Choose either place above $q$ for this scalar congruence. Require that $Q$ generate the two residue $p$-primary groups over $\mathcal O=\mathcal O_K\otimes\mathbf Z_p$. Such primes have positive density at every $p,h$ under consideration. Each residue group is $\mathcal O/m$, the two presentations using the marked CM action and $Q\mapsto1$. Condition (1) gives $v_p(q-1)=h$. The original $A$ and $C$ are regular at $q$, since the nontrivial cubic twists have nontrivial Frobenius on every slot.

Write $L_q/K$ for the degree-$m$ ring class field quotient, $H=\langle\sigma\rangle$ for its Galois group, and
$$
                         D=\sum_{i=0}^{m-1}i\sigma^i .
$$
There is a unique $p$-integral rationalized point
$$
                         Y_q=\frac1m D U_q\quad\in B(L_q)\otimes\mathbf Z_p.
                                                                            \tag{2}
$$
After the same fixed denominators as in the original toric maps are cleared this is division *in the global point group*, up to the harmless fixed marking: no further denominator at a moving prime is needed. Reduce at the two totally ramified places over $q$, take the difference in the two copies of $\mathcal O/m$ marked by $Q$, and denote the result by $y_q$. The split coefficient valuations of $y_q$ are equal after truncation; denote its valuation, truncated at $h$, by $d_q$. Put $b_q$ for a discrete logarithm modulo $p^h$ of the [fixed cubic Brandt product](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md) on the angular quotient.

**Theorem.** At every $q$ with these conditions,
$$
                     \min(h,2d_q)=\min(h,2v_p(b_q)).                      \tag{3}
$$
Consequently
$$
 \Sha(A/\mathbf Q)[p^\infty]\text{ finite}
    \quad\Longleftrightarrow\quad
     2d_q<h\text{ for at least one such }h,q .                            \tag{4}
$$
If the finite order is $p^{t_p}$, then for every $h>t_p$ the equality $d_q=t_p/2$ occurs on a positive-density set of these $q$, even with any compatible prescribed unit Kummer marking of $Q$. If the primary is infinite, $y_q$ is always divisible by $p^{\lceil h/2\rceil}$. In particular at $h=1$ a nonzero residue difference forces $\Sha(A/\mathbf Q)[p^\infty]=0$. The constructed extensions also have $\Sha(B/L_q)[p^\infty]=0$ without assuming the original primary is finite.

## Division before reduction

The [full exceptional-inertia theorem](../notes/2026-12-12-unbounded-exceptional-inertia-with-full-companion-sha-vanishing-and-exact-denominator-at-every-depth.md) applies with old field $K$, old numerator zero and old reference $Q$. With $x=\sigma-1$, $N=\sum_{i=0}^{m-1}\sigma^i$, $R=\mathcal O[H]$, and $\mathcal B=R/(N)$, it gives
$$
 B(L_q)\otimes\mathbf Z_p=\mathcal OQ\oplus\mathcal B Z',
 \qquad Z'=U'_q-u_A Q,\qquad u_A=(a_q(A)+1)/m\in\mathbf Z_p^\times .
$$
The genuinely new numerator has the form $U_q=\Phi Z'$, with $\Phi\in\mathcal B$ and $\Phi\bmod x=0$ since the old numerator vanishes. There is a unique $\Psi\in\mathcal B$ with $\Phi=x\Psi$: multiplication by $x$ is injective since over characteristic zero $\mathcal B$ has exactly the nontrivial characters and it is torsion-free over $\mathbf Z_p$. As $xD=m-N$ and $NZ'=0$, (2) now reads
$$
                             Y_q=\Psi Z'.                                 \tag{5}
$$
The original points lie in the global rationalized point group with fixed denominators, so the numerator of (2) after those denominators are cleared lies in the finitely generated integral point lattice. Its $p$-integrality after division by $m$ proves actual divisibility there modulo torsion. The prime-to-$p$ torsion admits unique $m$-division and there is no ring class $p$-torsion for these large $p$. In particular this operation is defined before localizing at $q$.

Both reductions kill $x$ and the difference kills the old points. On $Z'$ their difference is the unit $(q-1)(\delta-\bar\delta)/m$ in the chosen markings, up to exchanging the two places, by the integral horizontal reduction theorem used in the full exceptional-inertia calculation. Therefore
$$
                    y_q=\text{unit}\cdot(\Psi\bmod x)\quad\text{in }\mathcal O/m.
                                                                            \tag{6}
$$
The compatible complex conjugation on $R$ is $\dagger$, conjugating the CM coefficients and inverting $\sigma$. The old toric map gives $\iota U_q=b\rho U_q$ with $b\in K^\times$ a fixed unit outside fixed exceptions and $\rho$ a torus translation; this is the geometric [conjugation argument for the actual point](../notes/2026-12-11-one-rational-three-torsion-reference-and-the-exact-usual-ideal-at-both-types-of-study-prime.md) in its two-source form ([the split coefficient comparison](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md)). It depends only on the cusp-normalized map and the transported split descending line. The norm-zero lattice is $\mathcal B Z'$, and conjugation preserves it; thus $\iota Z'=JZ'$ with $J\in\mathcal B^\times$. Applying $\iota$ to $U_q=x\Psi Z'$ and cancelling $x$ gives
$$
                    -\sigma^{-1}J\Psi^\dagger=b\rho\Psi .
$$
At $x=0$ this exchanges the two ordinary coefficient slots by a unit, proving the equality of truncated valuations in (6).

## The actual point norm at the exceptional conductor

There is an integral raw point quotient $\Xi\in R$ with augmentation zero and primitive components equal to $\Phi$. Explicitly take $\Xi=x\widetilde\Psi$ with any lift of $\Psi$ to $R$. It is independent of the lift by $xN=0$, and satisfies $U_q=\Xi U'_q$. Its linear coefficient modulo $m$ is $\Psi\bmod x$.

For every nontrivial character $\chi$ of $H$, the component of $U'_q$ is nonzero since $Z'$ generates the full free $\mathcal B$ summand. Consequently the two actual Yuan–Zhang–Zhang formulas give
$$
               |\Xi(\chi)|^2=D_0\,L(\psi_A\chi,1)/L(\psi_C\chi,1).
$$
Indeed at the split place $q$ the spherical ramified-character local integral is the same normalized factor $q/(q-1)^2$ for either source, independently of its residual Frobenius. The old integrals are the fixed ones, and the common derivative of the $B$ factor and the $C$ value are nonzero by the nonzero exchanged point height. This is the [two-source height comparison, §§2–3](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md), using the exceptional-inertia lattice to supply the needed nonzero reference. Its fixed constant after the two marked CM periods are inserted is a $p$-unit outside fixed exceptions.

For clarity the character identities yield an *integral ideal* equality on this single cyclic group. Use the $q$-imprimitive marked Robert arrays $Z_A,Z_C$ with both primes at $q$ omitted. At all nontrivial angular characters both conductor places are ramified, so the omission changes no primitive value. The ordinary study factors are elements of $R^\times$ by nonanomalous good reduction, including unramified $p$-power character values at the study places; the inert study factor is the fixed unit in the integral reciprocity normalization. Finite old and smoothing factors are the units of the [integral array comparison](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md). The inverted-index convention may replace all arrays by their simultaneous index inverse. The augmentation of $Z_C$ is a unit: its original normalized central value is fixed and nonzero and its missing $q$ factors have Frobenius a nontrivial cubic root modulo $p$. Thus $Z_C^{-1}\in R$ after the usual unramified coefficient extension. The two sides of the ratio comparison at the trivial character are zero by $\Xi(1)=0$ and $L(\psi_A,1)=0$. Fourier evaluation over characteristic zero on all characters therefore gives
$$
                     (\Xi\Xi^\dagger)=(Z_A)=(\Theta_q^2),
$$
after the same possible index reversal, with the last equality from the bounded-table theorem, valid when $A,C$ are regular, including the present $B$-exceptional primes. This argument requires no unit Euler factor on $B$ at $q$.

Reduce the cyclic coordinate $x=\sigma-1$ modulo $(p^h,x^3)$; it is well-defined since $p^h$ divides both $\binom m1$ and $\binom m2$. The two sides have zero constant and linear coefficients. Their quadratic coefficients generate the same ideal; on the left this is the norm of $\Psi\bmod x$ up to sign, and on the right it is the square of the first angular coefficient of the fixed Brandt table. Inversion preserves this quadratic ideal. The table reversal and its integer marking preserve the truncated valuation of that first coefficient. Equations (5)–(6) and the equality of the two ordinary-slot valuations give (3).

## Compatibility of the two independent prime markings

We check that imposing full markings of $Q$ and (1) preserves the two-point obstruction which realizes the optimal $A$ coefficient. Write $T=K(\sqrt[3]3)$ and fix the nonidentity automorphism on it that gives $\delta$. The field $K(A[p^{h+1}])$ is abelian over $K$, with full Cartan by the principal-ideal CM formula, and disjoint from $T$ over $K$ because inertia at $p$ generates the Cartan. The Frobenius prescriptions $\pi_A\equiv\delta^{-1}(1+p^h)$ and the chosen cubic action are therefore compatible and give (1). Over their compositum the translations of $Q/p^h$ fill $B[p^h]$ by [the exceptional marking theorem](../notes/2026-12-12-unbounded-exceptional-inertia-with-full-companion-sha-vanishing-and-exact-denominator-at-every-depth.md). A unit translation makes $Q$ a generator over $\mathcal O/m$ in both conjugate residue groups. Indeed (1) identifies the entire residue $p$-group with $B[m]$, and the unramified Kummer map identifies its quotient modulo $m$ with that translation; conjugation treats the other place.

Let $D_A$ contain the residual governing cocycles and their degree-two primitives on $A$, the fields of the old local Kummer prescriptions, $\mu_{p^h}$ and $K(A[p^{h+1}])$. It can be taken Galois and is a $p$-extension of $K(A[p])$ by the successive additive description of these cochains. Thus $D_A$ and $T$ are disjoint over $K$. In $D_AT$, the order-three automorphism trivial on $D_A$ centralizes the Galois group over $K(A[p^{h+1}])T$. In the $Q$-Kummer extension over this same base its conjugation on translations is multiplication by $\delta$, since $Q$ is rational and $B[p^h]$ is the cubic twist of $A[p^h]$. The operator $\delta-1$ is invertible on the whole translation module. The intersection of the two extensions over the displayed base is consequently trivial: it would give a quotient of that translation module on which the order-three element acted both trivially and by $\delta$. The choice of lift of that element in the Kummer field does not change the action since translations are abelian. Hence the prescribed $Q$-marking can be made independently of the actual $A$ governing form.

On the residual $A$ slot, $1-\delta^{-1}$ is invertible and the determinant of the prescribed Frobenius is one modulo $p$. The alternating governing matrix takes all values with equal frequency even after the higher $A$-division scalar is prescribed. Indeed fix the compatible old local Kummer Frobenius values, including those needed at an ordinary study prime. The joint evaluations on residual Selmer classes remain full over the joint higher division and local Kummer field: the scalar $-1$ fixes the latter Kummer data over $K(\mu_p)$ and centralizes the higher abelian CM division data. Conjugation by the evaluation module kills the initial cocycle values since $1-\delta^{-1}$ is invertible. Commutators of elements fixing that joint field shift every alternating entry, by [the governing distribution](../notes/2026-12-10-the-density-of-split-conductor-primes-reading-the-whole-original-selmer-dimension.md) and its [ordinary version](../notes/2026-12-10-the-ordinary-coefficient-primes-and-the-simultaneous-horizontal-readings.md). The finite local correction is constant on each fixed local Frobenius fiber. This argument allows any compatible initial value on the higher division field, rather than requiring it to be scalar $-1$. The independent $Q$-marking just proved does not restrict these increments.

If $t_p$ is finite and $h>t_p$, the linear Pfaffian at augmentation is, up to units, $p^{t_p/2}$ times the reduced alternating obstruction on the two compact rational point directions, as in [the exact frequency calculation](../notes/2026-12-12-the-exact-angular-vanishing-frequency-after-any-finite-pro-p-frobenius-test-and-an-obstruction-to-fixed-unit-symbols.md). Conditional on the prescribed compatible finite markings this entry is nonzero with probability $1-1/p$. At those $q$ (3) gives $d_q=t_p/2$. When $t_p$ is infinite the linear Pfaffian vanishes identically and (3) gives the stated lower bound on $d_q$. Conversely $2d_q<h$ forces the genuine $b_q$ to survive at precision $h$, which gives finiteness by the original angular theorem. This proves (4).
