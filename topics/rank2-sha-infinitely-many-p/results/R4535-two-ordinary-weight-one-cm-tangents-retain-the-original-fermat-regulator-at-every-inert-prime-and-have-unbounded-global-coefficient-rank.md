# R4535 — Two ordinary weight-one CM tangents retain the original Fermat regulator at every inert prime and have unbounded global coefficient rank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-ordinary-weight-one-cm-tangents-retain-the-original-fermat-regulator-at-every-inert-prime-and-have-unbounded-global-coefficient-rank.md)。以下保留全部证明正文。

# Two ordinary weight-one CM tangents retain the original Fermat regulator at every inert prime and have unbounded global coefficient rank

Fix $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ and the split auxiliary prime $L=\lambda\bar\lambda$ of the [completely depleted modular realization](../notes/2026-12-14-one-fixed-weight-two-ell-adic-form-retains-the-original-fermat-supercongruences-after-complete-split-prime-depletion.md). Choose the embedding at which $\lambda$ has positive valuation. At $q=19,37$, use the specified first factor and old cubic character $\chi$ of the [original norm-one product](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md). Write $[w]$ additively for the class of $w$ in $V=K^1/\mu_6$, where $K^1$ is the norm-one group. The scalar extension to $\mathbf Z[\omega]$ allows the old cubic characters to appear in intermediate expressions. At both ends of the comparison the actual signed products have integer exponents.

We construct the complete $L$-adic weight-two source from a two-dimensional ordinary weight-one good-Hecke module for each of $C=\chi,\bar\chi$. The construction before taking logarithms gives the same formal primitives at every inert study prime. Even after any finite list of the genuine inert shell differences the global coefficients generate arbitrarily large sublattices with index prime to every prime greater than three in their saturations. Their $L$-adic logarithms also rule out an expression for the full sequence by a finite algebraic Fourier basis, with arbitrary $L$-adic scalar multipliers.

## One CM tangent and its coefficientwise global lift

For $C=\chi,\bar\chi$ write $f_C^\times$ for the normalized old weight-one theta series summing over $L\nmid Na$ with coefficient $C(a_+)$, and define
$$
 h_C^\times=\frac16\sum_{L\nmid Na} C(a_+)[a/\bar a]Q^{Na},\qquad
 f_C=\sum_{j\ge0}V_L^jf_C^\times,\qquad h_C=\sum_{j\ge0}V_L^jh_C^\times.       \tag{1}
$$
Here $V_L F(Q)=F(Q^L)$, the sum over $a$ omits zero, and $C(0)=0$. Each coefficient is a finite sum. Grouping the six generators of a principal ideal cancels the factor $1/6$. The operation $1-V_L$ recovers each fully depleted input, and $U_L f_C=f_C$, $U_L h_C=h_C$.

Under $\log_L$, $h_C$ is the difference of the first weight derivatives of the two ordinary CM families through $f_C$. To see the exact stabilization, begin with the two completely depleted families of the modular realization, with variable $s$ measuring the increment from weight one. The positive branch restores the allowed powers of $\bar\lambda$; the conjugate infinity type restores the powers of $\lambda$. Since both generators are one at the old markings, the factor on **both** families is $(1-\langle\bar\lambda\rangle^s V_L)^{-1}$. At $s=0$ the depleted forms agree. In their derivative difference the derivative of this common factor disappears, giving precisely $\log_L h_C$. In particular the ordinary $U_L$ acts as the identity already on this tangent. The ordinary CM families are Coleman families near their ordinary weight-one point; the difference vanishes at the common specialization, so dividing their difference by the weight parameter and specializing gives an overconvergent section of weight one. One can use the ordinary Hida–Coleman comparison and the $q$-expansion principle for families in §1 of [Betina–Dimitrov, *A geometric view on Iwasawa theory*, JTNB 33 (2021)](https://doi.org/10.5802/jtnb.1176). Their calculation of the CM tangent is related; the argument here uses only the two explicit CM branches and does not use a dimension statement for the full generalized eigenspace.

For a good rational prime $s\nmid 3qL$ and nebentype $\epsilon_K C|_{\mathbf Z}$ the good-Hecke action has the triangular form
$$
 (T_s-a_s) f_C=0,\qquad
 (T_s-a_s)h_C=
 \begin{cases}
 (C(\pi_+)-C(\bar\pi_+))[\pi/\bar\pi] f_C,&s=\pi\bar\pi,\\
 0,&s\text{ inert}.
 \end{cases}                                                              \tag{2}
$$
This equality is over the global symbol module. Replace the ideal character by $C(a_+)(1+[a/\bar a])$ in the ring with square-zero ideal $\mathbf Z[\omega]\otimes V$. Its determinant on rational ideals is unchanged. At an inert prime its trace is zero, and at a split prime the first-order trace is exactly the displayed bracket. The Euler recurrence, including all prime powers, proves (2); restoring the fixed ordinary factor at $L$ commutes with these good operators. Equivalently one can expand the two Euler factors directly. After applying $\log_L$, a split ray class with distinct cubic values gives a nonzero right side, since $\pi/\bar\pi$ has unequal valuations at the primes above $s$. Thus $f_C,\log_L h_C$ span a genuine two-dimensional good-Hecke module.

Let $B,\Pi_1,U_q$ be the fixed bilinear old-level operation, residue-class projection and bad-prime extraction in the depleted modular realization. In its derivative replace the term $J_C'(0)$ by
$$
 B(f_{\bar C}^\times,h_C^\times)-B(h_{\bar C}^\times,f_C^\times).
$$
This identity follows by differentiating both factors, with the opposite infinity types on the two sides. The derivative of $\langle q\rangle^s$ multiplies zero. Apply $(72/\delta)\Pi_1(U_q+1)$ to the difference for $\chi,\bar\chi$, then $U_L^3+U_L^2$. For $(n,L)=1$ its coefficient is exactly $[A_q(n)]$, where
$$
 A_q(n)=E_q(L^3n)E_q(L^2n)
       =W_q(L^3n)W_q(L^2n)^{-3}W_q(Ln)^3/W_q(n).                       \tag{3}
$$
Indeed the additive bracket obeys the same product and two-patch identities as the logarithm; the coefficient on each physical pair is $2\phi e_q[b\bar a/(\bar ba)]$. The normalization is thus over the global group, before either local embedding. At any good inert $p$, every coefficient specializes under $\log_p$ on $V$. This specialization commutes with each *finite coefficient* operation above, including division of the $n$th coefficient by $n$ for the formal primitive $\Theta^{-1}$, $\Theta=Q\,d/dQ$. For the primitive of $(1-V_{p^2})\mathcal A_q$ with the global coefficients specialized by $\log_p$, at index $p^{2t}n_0$, $p\nmid n_0$, the primitive has integral coefficient precisely when the specialized logarithm is divisible by $p^{2t}$. The native comparison in (2) of the depleted realization, with $n_0=1$, retains the full usual-primary criterion. More generally its right side is multiplied by $a_{n_0}(f_0)$ when $(n_0,3qLp)=1$, by the norm-one Hecke formula. This construction transports individual global symbols, without any field embedding from $\mathbf Q_L$ to the study field.

## Simultaneous local divisibility on globally primitive columns

Take any finite set $\mathcal P$ of sufficiently large inert study primes and integers $t_p\ge1$. On the sequences (3) use the multiplicative version of the operator
$$
 \mathcal D=\prod_{p\in\mathcal P}(U_{p^{2t_p}}-U_{p^{2t_p-2}}),
 \qquad a_n(U_dF)=a_{dn}(F).
$$
Let $Y_q(n)$ denote the resulting norm-one product, so that $[Y_q(n)]$ is the additive coefficient. The empty product is allowed. For each fixed $q$ and all large $X$, there exist $\gg_{\mathcal P,\mathbf t,q,L} X/\log X$ distinct integers $n\in[X,2X]$ such that simultaneously
$$
 Y_q(n)\equiv1\pmod {p^{2t_p}\mathcal O_{K,p}}\quad(p\in\mathcal P)
                                                                            \tag{4}
$$
and the corresponding $[Y_q(n)]$ are independent in $V/rV$ for **every** prime $r>3$. These conclusions are unconditional for the original curves. In particular their simultaneous local divisibility does not impose global $p$-power divisibility.

Set $D=\prod p^{2t_p}$ and $H=qL^3D$. Choose split primes $s=N\pi$ such that
$$
 s+3=H n,\qquad (n,3\cdot19\cdot37\cdot L D)=1,\qquad
 v_{r_0}(n)=1,\qquad \chi(-\delta_+/\pi_+)\ne1,                         \tag{5}
$$
where $r_0>3$ is one further fixed inert prime distinct from the displayed primes. These are positive-density fixed ray conditions. At $q$ prescribe $\pi_+$ first, its second component to make its norm $-3\bmod q$, then lift to ensure the exact divisibility of $s+3$ by the indicated power of $q$. At primes dividing $LD$ prescribe the norm $-3+H\bmod l^{v_l(H)+1}$. At $r_0$ prescribe $-3+Hr_0\bmod r_0^2$. At the other old prime avoid zero for both $s$ and $n$. The unit norm map is onto in the split and unramified quadratic local algebras in use. The primary marking at $3$ gives $s\equiv1\bmod3$, hence $n\equiv1\bmod3$. CRT and the prime ideal theorem in the resulting fixed ray classes give the count in the requested interval, counting a rational prime at most twice.

The index $n$ has zero old Hecke coefficient since $r_0$ is inert and divides it exactly once. This remains true after multiplication by any combination of powers of the distinct study primes. For a fixed $p$, expand the other factors of $\mathcal D$ and apply the native congruence with these multipliers; each quotient has residue one and logarithm zero modulo $p^{2t_p}$. This proves (4).

Meanwhile the largest physical shell occurring in $Y_q(n)$ has norm $Hn=s+3$, with exponent one. All smaller shells have norm less than $s$ for large $s$. In that shell a coordinate divisible by a prime over $s$ forces the unordered norms $\{s,3\}$, and the actual valuation at $(\pi)$ is $\pm144$. This is the $B=1$ case of (7) of the [full valuation calculation](../notes/2026-12-14-the-sharp-mean-denominator-exponent-of-the-original-fermat-norm-one-products-and-their-genuine-determinantal-columns.md). Explicitly the six choices at each norm give $36$, both orderings and both split primes give the factor four, and conjugating or swapping reverses the valuation and the cubic color together. The old exponent $2\phi$ is $-1$. If the last cubic angle in (5) equals one instead, every one of these terms has color zero. For two of our indices $n'<n$ we have $Hn'<s$, hence $v_{(\pi)}Y_q(n')=0$. The valuation matrix on these columns is triangular with diagonal $\pm144$. Reduction at any $r>3$ proves the asserted independence. Equivalently its saturated lattice index is prime to every such $r$, since the displayed maximal minor is a power of $144$ up to sign.

## A quantitative obstruction to classical finite Fourier models

The same columns imply that the $\overline{\mathbf Q}$-span of the $L$-adic coefficients of $\mathcal D\mathcal A_q$ at indices up to $2X$ has dimension $\gg X/\log X$, where $\mathcal A_q$ is the form in the depleted realization. Indeed $\log_L:K^1/\mu_6\to\mathbf Q_L$ is injective: any algebraic element of $K^1$ in its kernel satisfies $w=L^j\zeta$ with $\zeta$ torsion, and the global norm forces $j=0$. The $p$-adic Baker–Brumer theorem transfers rational independence of these logarithms to independence over the embedded algebraic numbers. See [A. Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967)](https://doi.org/10.1112/S0025579300003703).

More generally take any nonzero finite algebraic linear combination of the coefficient sequences $U_d\mathcal A_q$, with $(d,3L)=1$, combining equal pairs first. Restrict to indices prime to $L$. Select a term with maximal $qd$, put $H=qL^3d$, and use $Hn=s+3$. If the other color ties at the same $qd$, prescribe angle one at its old prime and a nontrivial angle at the selected prime. Both divide $H$ in a tie, so the norm condition $s=-3$ there and these independent prescriptions are compatible. All smaller norms and all previous indices are units at $(\pi)$. Here $dn\equiv1\bmod3$ for the selected term, even if $d\equiv2\bmod3$. The valuation of the resulting formal algebraic linear combination is $\pm144$ times the selected scalar at its diagonal slot. The same triangular argument over $\overline{\mathbf Q}$ applies because Baker–Brumer makes logarithmic evaluation injective on each finite-dimensional space $\overline{\mathbf Q}\otimes V$ of symbols under consideration. Rational factors $1/n$ on the output coefficients preserve this bound for $\Theta^{-1}$.

Consequently no such full coefficient sequence belongs to the span, even with arbitrary $\mathbf C_L$ multipliers, of finitely many series with algebraic Fourier coefficients. In particular no classical finite-level cusp form realizes it. In the weight-one construction the good-Hecke orbit of each input tangent has dimension two over $\mathbf Q_L$, while its matrix entries in (2) involve logarithms of globally independent split-prime generators. Formula (4) exhibits these two features on the actual weight-two shells. It leaves open whether a further projection can preserve only the original centered tests, and whether infinitely many of those tests detect a finite usual primary.
