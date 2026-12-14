# R4611 — One unweighted second shell removes every genuine exterior Fermat prime at every foreign depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-unweighted-second-shell-removes-every-genuine-exterior-fermat-prime-at-every-foreign-depth.md)。以下保留全部证明正文。

# One unweighted second shell removes every genuine exterior Fermat prime at every foreign depth

Let $q=19$ or $37$, $K=\mathbf Q(\omega)$, and use the complete norm-one product $W_q(n)$ on the branch $n=1\bmod 3$. At a good split $r=\pi\bar\pi$ of nontrivial old cubic rotation $\kappa$, with $r\nmid n$, write $M_j=W_q(r^j n)$ and let $E_j$ retain exactly the original terms for which $r\nmid Na\,Nb$ in the quaternion coordinates $(a,b)$. The terms have total norm $qr^jn$. The same notation applies to the [filtered original product](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md) $V_q(r^j m)$. In this case $Qm$ is the largest quaternion norm at $j=0$, including the old $q^2$ and all marked radii. Take $r$ away from these old indices and the mark at which the product is read.

**Proved.** For every initial index prime to $r$ and every $t\ge0$, in $K^\times$ one has
$$
             M_{3t+2}=\prod_{i=0}^t E_{3i+2}E_{3i+1}.                   \tag{A}
$$
In particular the single unweighted second shell is an $r$-unit at every foreign study depth, with exact multiplier $a_{r^2}(f_0)$. For $r^2>qn$ there are the stronger simultaneous identities
$$
 M_1=E_1E_0,\qquad M_2=E_2E_1,\qquad
 v_\pi(M_{3j},M_{3j+1},M_{3j+2})=(v_\pi M_0,0,0)                    \tag{1}
$$
for $j\ge0$, with valuations taken componentwise. The same formulas hold for $V_q$ under $r^2>Qm$. At every such $r$, integers $x,y$ can be chosen so that $M_1^xM_2^y$ is an $r$-unit with **foreign Hecke multiplier exactly one**. For a fixed $r$, that Hecke multiplier continues to be one at all foreign study depths. The unit conclusion from (1) applies at depths whose largest initial norm is $<r^2$.

Simultaneously taking one such second shell at each genuine exterior prime $r\le X$ introduces only normalization primes $\le 2\sqrt{X/3}$ apart from $3$. Its exact loss at the fixed witness $11$ is asymptotic to $(11/180)\operatorname{Li}(X)$. There is a positive-density set of eligible exterior primes on which almost every prime $r$ in $[Y,2Y]$ admits $\gg_{Q,D}Y/\log^2Y$ actual prime indices $m$ with $r<Qm<2r$, $a_m(f_0)=1\bmod D$, and $v_\pi V_q(m)=\pm144$. Here $Q$ and the prescribed marked precision $D$ are fixed first. Thus all three entries in (1) can be distinguished on true products preserving any prescribed finite list of original readings. On the other hand the normalization which stays uniformly bounded and boundedly invertible on the entire tempered spherical spectrum has an explicit integer denominator. Its genuine highest shell still supplies a lower bound for the height after division by that denominator.

## The first two shells

Use the valuation variable $z$, the coefficient variable $Z$, $w=\kappa z^2$, and $P=(1-Z)(1-wZ)(1-w^{-1}Z)$ from the [one-difference calculation](../notes/2026-12-14-one-radial-difference-removes-a-true-fermat-denominator-prime-and-preserves-the-native-derivative-on-a-positive-density-set-with-multiplier-three.md). In its terminal shapes $r^\alpha Na_*+r^\beta Nb_*=qn$ the exponents cannot both be positive. For $(\alpha,0)$ the generating numerator over $P$, after removing its initial old color and $z^\alpha$, is exactly
$$
 1+Z+(w^{-1}-Z)\sum_{h=0}^{\alpha-1}w^{-h}.                             \tag{B}
$$
Indeed the terms beyond the $[0,j]^2$ square have first index $j+d$, $1\le d\le\alpha$. For each $d$ their sum is $w^{-d}\sum_{k=0}^j w^{-k}$, with generating numerator $w^{-d}(1-wZ)$. Exchange $w,w^{-1}$ for $(0,\beta)$. Crucially, these numerators have degree at most one at **every** depth. Under $r^2>qn$ each exponent is at most one and they specialize to
$$
\begin{array}{c|ccc}
(\alpha,\beta)&(0,0)&(1,0)&(0,1)\\ \hline
\text{numerator}&1+Z&1+w^{-1}&1+w .
\end{array}                                                            \tag{2}
$$
The stricter-exponent shapes have numerator $(1+Z)Y(Z)$ where $Y$ is independent of $z$. As the complete complex mass vanishes, differentiating $P M(z,Z)$ at $z=1$ leaves $(1-Z^3)\partial_z M(1,Z)$. In (B) the derivative, even after the initial factor, has zero quadratic coefficient. Thus every $v_\pi M_{3j+2}$ vanishes. In (2) the derivative of each summand including its initial factor is constant in $Z$. This gives the valuation triple in (1), after taking the difference of the two original cubic color rows.

For the remaining units apply the actual homomorphism $u\mapsto u(\pi/\bar\pi)^{-v_\pi u}$ to the whole product. The projected argument is constant on the allocations of each shape. For any unbalanced terminal shape at $j=2$, the shorter range already has three terms and zero total color. The balanced $(0,0)$ shape has the same property. It follows at once that $M_2=E_2E_1$ without a norm bound. Applying the preceding all-depth radial difference at $j=3i-1$ then gives (A). In the shapes $(1,0),(0,1)$ the total color sums at $j=1,2$ both vanish: one range has three terms. In shape $(0,0)$ the color weights at $j=0,1,2$ are $1,1,0$. The stricter-exponent shapes contribute $E_1$ at $j=1$ and $E_2E_1$ at $j=2$. The $(0,0)$ terminal shapes contribute precisely $E_0$ at $j=1$. Since the valuations at $j=1,2$ already vanish, the projected identities are identities in $K^\times$, including all roots of unity. All claims pass through the original other-place filters by applying the formula on each constituent or keeping its invariant bi-unit cuts. Under the same bound $r^2>qn$ (or $r^2>Qm$ for the filtered product), additive notation for the multiplicative group gives the following series starting at zero. Without this bound the correction on the right can also have a term of degree one.
$$
 (1-Z^3)\sum_{j\ge0}[M_j]Z^j
 =(1+Z)\sum_{j\ge0}[E_j]Z^j+[M_0/E_0].                               \tag{3}
$$
Here degrees at least three follow from the cited all-depth formula without the size restriction.

Put $a=a_r(f_0)=\pi+\bar\pi$ and $A_2=a^2-r$. These are the actual good Hecke multipliers of the two complete layers. Their gcd is one since $\pi\nmid\bar\pi$. Choose $xa+yA_2=1$. The foreign transfer for $M_1^xM_2^y$ thus has the literal unit multiplier at every marked place, with the original local constants and precision. This argument does not divide an unknown algebraic number by $a$ or $A_2$. One may take $|y|\le |a|/2+1$ and $|x|\ll r$. The elementary height bound at a single initial norm $N$ is $O_\epsilon(N^{1+\epsilon}r^{5/2+2\epsilon})$: a shell of norm $H$ has $O_\epsilon(H^{1+\epsilon})$ pairs by the binary norm divisor bound, and each argument has logarithmic height $O(\log(2H))$, absorbable by an arbitrarily small change of $\epsilon$. A fixed combination of shells costs the sum with its actual absolute multiplicities. This upper bound concerns the actual integral combination. It does not assert small height when $r$ increases with the depth.

## Almost every exterior prime in a fixed ray has prime witnesses

Fix the original mixed indices, hence $Q$, and fix $D$ supported on the marked good primes dividing $Q$. In particular $(Q,12)=(D,6)=1$, $Q=1\bmod3$, and $Q\ge19^2$. Let $H_q/K$ cut out the old rotation as in the [private-prime theorem](../notes/2026-12-14-prime-hecke-indices-preserving-the-actual-fermat-readings-with-simple-denominator-primes-in-prescribed-cubic-classes.md). Take split primes $r=1\bmod72$ of nontrivial cubic rotation. One may also request trivial rotation for the other old cubic. The extensions are independent over $K$ by their separate ramification, and adjoining $\mu_{72}$ does not constrain the cubic rotations. This set of $r$ has positive density.

Use the ray class at $m$ of a primary generator congruent to $-\omega\bmod D$ and $1\bmod 3$. Impose the additional condition on its norm $Qm=13\bmod72$. These conditions are compatible. At $2$ the local unramified quadratic norm is surjective on units. At $3$ the norms of $1+3z$ modulo $9$ run over all residues $1\bmod3$ by the trace modulo $3$. Fix a compatible residue of the generator modulo $72D$ and its conjugacy class in the ray class field over $\mathbf Q$. This gives genuine primes with $a_m=1\bmod D$. Their absolute old Hecke multiplier is $a_m$.

Apply [D. M. Kane, *An asymptotic for the number of solutions to linear equations in prime numbers from specified Chebotarev classes* (2013), Theorem 2, two-prime assertion](https://cseweb.ucsd.edu/~dakane/chebGold.pdf) to
$$
                    Qm-12b=r.                                           \tag{4}
$$
Use the above class at $m$ and the nontrivial three-cycle at $b$ in $H_q/\mathbf Q$. The only abelian restriction for the latter is $b=1\bmod3$. At the fixed conductor take the required norm residue at $m$ and solve for $b$. At $2,3$, the congruence $Qm-r=12\bmod72$ gives $b=1\bmod6$, and lifts to higher powers by first lifting the allowed norm residue at $m$. At every other conductor prime, which divides $Q$, the condition $12b=-r$ modulo that prime makes $b$ a unit. Thus the exceptional local mass in Kane's formula has a positive lower bound on the prescribed classes of $r$. Outside the conductors and $12Q$ the factors are at least $1-1/(t-1)^2$ for primes $t$. At the remaining fixed primes dividing $Q$ the congruence leaves $m$ a unit at will.

For $Y\le r\le1.1Y$, subtract the two estimates with common upper cutoffs $Y/16$ and $Y/32$ on both prime variables. For $b\le Y/16$ equation (4) already gives $m<Y/32$, by $Q\ge19^2$. The difference therefore selects $Y/32<b\le Y/16$ and has real density $\gg_QY$. The finite factors in the two estimates agree. With all fields and $Q,D$ fixed, for all but $O_{A,Q,D}(Y/\log^A Y)$ integer targets there are $\gg_{Q,D}Y/\log^2Y$ prime pairs. This remains an exceptional set of arbitrarily small relative density on the prescribed prime targets. Finitely many intervals cover a dyadic interval. For each pair, $r<Qm=r+12b<2r$. The highest-shell orbit of the cited theorem gives $v_\pi V_q(m)=\pm144$ and all smaller shells are $r$-units. In fact its contribution $V_q(m)/E_0$ is exactly $(\Gamma_\tau^{\pm1}/\Gamma_\pi)^{\pm144}$, where $\tau\bar\tau=b$ and $\Gamma_u=u/\bar u$. The two choices of the first sign select the surviving oriented second coordinate, and the second sign is its original old coefficient. Indeed the second coordinate is $2\sqrt{-3}\,\tau$ or its conjugate choice, and the extra sign in its angle disappears upon taking the $144$th power. This quotient has logarithmic height $O(\log(Qm))$. The transfer retaining the native reading in (1) uses the two complete shells.

For clarity the shift spectrum at such a *given* $r$ can be detected on the complete coefficient series. Put $c(n)=v_\pi V_q(n)$ and $(U_rc)(n)=c(rn)$. Then $U_r^3c=c$ at all indices by the all-depth calculation, taking the $r$-power out of $n$ first. For every $\xi^3=1$ the idempotent $(1+\xi^{-1}U_r+\xi^{-2}U_r^2)/3$ has value $\pm48$ at each of the above prime witnesses. This assertion concerns the full arithmetic series at its own valuation prime. Finite-range interpolation by the split-place theta series away from their bad levels does not identify that series with a classical form on which $r$ acts spherically.

## One level for every possible exterior prime up to a cutoff

Write $\pi=x+y\omega$. The CM normalization and the norm form give
$$
 a_{r^2}=a_r^2-r=3x(x-y),\qquad
 |x|,\ |x-y|\le2\sqrt{r/3}.                                             \tag{4a}
$$
Both integers are nonzero, since $r$ is prime and split. Let $S_X$ contain all good split primes $r\le X$ away from the fixed old and marked conductors with $\kappa_r\ne1$. Set $B_X=\prod_{r\in S_X}r^2$ and $A_X=\prod_{r\in S_X}a_{r^2}$. For any initial marked product with index prime to $B_X$, the **single original index** multiplied by $B_X$ is a unit at every $r\in S_X$, by (A) with all the other primes in the initial index. All good split primes of trivial cubic rotation are already units by the original rotation cancellation. At any foreign mark the exact comparison factor is $A_X$; every prime $p>3$ with $p>2\sqrt{X/3}$ is a unit on this whole factor. In applications with a split study prime in $S_X$, reserve its own slot and use (A) at that slot, of exponent $3t+2$. The difference of two successive such slots is $E_{3t+2}E_{3t+1}$ for $t\ge1$, with the same two-end local study comparison as in the original split formula. Its foreign multiplier omits that study prime. Thus the bound on *foreign* losses also applies in this convention.

Here is the exact leading growth at any fixed marked $p>3$ prime to $q$. Put $\chi=\chi_K(p)$. Then
$$
 v_p(A_X)=\left(\frac{2p}{3(p-1)(p-\chi)}+o_{q,p}(1)\right)
                  \operatorname{Li}(X),\qquad
 \log B_X=(2/3+o(1))X.                                                  \tag{4b}
$$
Indeed the nontrivial old rotation has density $2/3$ among split primes, by the ray class theorem. Independently, among the invertible residues of primary $\pi$ modulo $p^h$, the condition $p^h\mid x(x-y)$ consists of two disjoint lines of $\varphi(p^h)$ residues each. They are exchanged by conjugation. The total number of units is $\varphi(p^h)(p-\chi)p^{h-1}$. The lines are disjoint even modulo $p$ on units, so there is no additional contribution with the valuation shared by the two factors. For each fixed $h$ the rational prime density is therefore $2/[3(p-\chi)p^{h-1}]$. Summing gives the indicated constant. For the tail split at $p^h=(\log X)^2$. Up to this threshold the abelian ray Brun–Titchmarsh estimate of Thorner and Zaman (Theorem 1.1 and (1.10), in the [single-difference paper](../notes/2026-12-14-one-radial-difference-removes-a-true-fermat-denominator-prime-and-preserves-the-native-derivative-on-a-positive-density-set-with-multiplier-three.md)) gives $O_{q,p}(X/(p^h\log X))$ after summing over the $O_q(p^h)$ permitted ray classes. Its polynomial threshold holds uniformly on this polylogarithmic range, with norm of the finite conductor $O_q(p^{2h})$. Beyond it, count integer pairs in the norm ellipse with $x$ or $x-y$ a nonzero multiple of $p^h$. There are $O(X/p^h)$ such pairs as long as $p^h\le 2\sqrt{X/3}$, and none later. This second tail is $O(X/\log^2X)$. The density calculation can thus be summed with the required error. The log-level estimate follows by partial summation. Every fixed omitted old or marked prime changes only a bounded term.

In particular the loss at $11$ is $(11/180+o(1))\operatorname{Li}(X)$. In the actual inert comparison the input of study exponent $2t$ has error $11^{2t}$ and its previous leading valuation increases by $v_{11}(A_X)$. Choosing $t>v_{11}(A_X)$ plus the fixed old loss retains the nonzero witness. The extra study factor has log norm $O(X/\log X)$. This leaves the leading $(2/3)X$ in the log norm of the complete level. New exterior primes can occur above $X$.

## Spherical normalization and the actual denominator at the highest shell

Let $S$ be finite and consist of good split primes of nontrivial rotation away from $Q$. Write $R=\prod_{r\in S}r^{k_r}$, $k_r\ge3$. On sequences the arithmetic spherical operator has the coefficient formula $(T_rc)(n)=c(rn)+r c(n/r)$, with the last summand zero when necessary. Apply it using additive notation on $K^\times$. Set
$$
 J_r(X)=X^3-3rX-(r^3+1),\quad
 D_S=\prod_{r\in S}|J_r(a_r)|,\quad Q_* =QR\prod_{r\in S}r^3 .
$$
At index $r^k u$ with $(r,u)=1$, $k\ge3$, the output is
$$
 (J_r(T_r)c)(r^ku)=
 \{c(r^{k+3}u)-c(r^ku)\}-r^3\{c(r^ku)-c(r^{k-3}u)\}.                 \tag{5}
$$
Every bracket on the right is the difference of two original layers. At the marked denominator prime it is an actual unit by the all-depth identity. At every other marked place its net action on the local $f_0$ shell functional is $J_r(a_r)$ times its original value. Operators at distinct places commute, and each $r$-unit assertion survives taking the other differences. Thus the product of the actual operators, normalized by $\prod J_r(a_r)$, retains the foreign readings in the rational tensor of $K^\times$. For an integral product the denominator $D_S$ must be restored; at finite precision division costs $v_p(D_S)$ unless more input precision is supplied.

On any weight-two trivial-character tempered spherical constituent $T_r$ has parameter $2\sqrt r\cos\theta$, whence
$$
 -J_r(2\sqrt r\cos\theta)=|1-r^{3/2}e^{3i\theta}|^2 .
$$
The same formula at $\pi+\bar\pi$ gives $|J_r(a_r)|=N(1-\pi^3)$. All normalized eigenvalues are positive. The norms of the product and its inverse on the joint tempered spectrum are each bounded by the absolute constant $\prod_{r\ {\rm prime}}((1+r^{-3/2})/(1-r^{-3/2}))^2$. In particular $D_S\asymp\prod_{r\in S}r^3$ with absolute implied constants. This spectral calculation does not bound the height of a product of algebraic angles.

Indeed let $P_S(m)$ be the integral filtered product obtained by applying the $J_r(T_r)$ to $V_q$ and evaluating at $Rm$, for $(m,Q R)=1$, $m=1\bmod3$. Its unique largest norm is $Q_*m$, with coefficient $+1$. Every other shell has norm at most $Q_*m/2$. Keeping both prime classes at $\ell,b$ fixed solely by the old cubic, apply the two-cutoff estimate from the private-prime theorem to the targets $\ell+12b=Q_*m$. The two coefficients of this equation are now always $1,12$, independent of $Q_*$. For all sufficiently large $Y$ and $Y\le m\le2Y$, outside
$$
 O_{A,q}\!\left(\frac{Q_*Y}{\log^A(2Q_*Y)}\right)
$$
integer $m$, the top shell has $\gg_q Q_*Y/\log^2(2Q_*Y)$ different $\ell>Q_*m/2$ with $v_\ell P_S(m)=\pm144$ at an oriented place. To see the uniformity, apply Kane on a fixed number of intervals of scale $Q_*Y$, before passing from integer targets to their subprogression. The abelian conductors at $\ell,b$ are fixed, and for every odd $Q_*m=1\bmod3$ their local product has the same uniform positive lower bound proved in the private-prime theorem. In its difference of ranges one can keep $\ell$ in $[0.6Q_*Y,0.8Q_*Y]$ on a subinterval $Y\le m\le1.1Y$, so $b\gg Q_*Y$. Both prime coordinates are then coprime to $Q_*m$ and every fixed and moving mask, apart from possible equal primes which are discarded. The interval statement follows by a bounded subdivision. Dividing the height by $D_S$ therefore leaves
$$
 h\!\left(P_S(m)\otimes (\textstyle\prod J_r(a_r))^{-1}\right)
       \gg_q \frac{QR Y}{\log(2Q_*Y)}.                                 \tag{6}
$$
Height on the rational tensor is the homogeneous extension of logarithmic Weil height. The estimate remains nonvacuous uniformly for $Q_*\le(\log Y)^B$ with $B$ fixed, including restriction of $m$ to a fixed positive-density CM ray away from the moving primes (the exceptional estimate itself is for all eligible $m$). For a single fixed index as $Q_*$ grows, (6) gives no conclusion. Consequently the integral-shell construction and the tempered conditioning have different quantitative implications for the original exterior denominator. No upper bound for the original usual primary part follows from either one alone.
