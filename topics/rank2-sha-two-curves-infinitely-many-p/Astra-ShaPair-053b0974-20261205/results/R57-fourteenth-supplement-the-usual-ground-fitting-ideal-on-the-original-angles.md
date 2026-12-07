# R57 fourteenth supplement: the usual ground Fitting ideal on the original angles

**已证明（中间进展）。** This is the actual positive element of the [eleventh supplement](R57-eleventh-supplement-the-fixed-rational-function-for-the-original-two-tame-primes.md). The equality on selected packets refers to the [tenth supplement](R57-tenth-supplement-the-mixed-tame-katz-coefficient-and-the-original-point-tests.md) and the previously registered R83/R89. No horizontal nonvanishing is asserted.

Fix $E_d:y^2=x^3-d^2x$, $d=137,219$, $K=\mathbf Q(i)$, and a sufficiently large good prime $p$. Let $S$ be a finite set of distinct good rational primes $q\equiv-1\bmod1244$, $q\ne p$, and $m_q>1$ any power of $p$ dividing $q+1$. Write $G_S=\prod_{q\in S}C_{m_q}$. Use the actual Gaussian ring-class exponent of each $(\mathcal O_K/q)^\times/\mathbf F_q^\times$. Put $W=\widehat{\mathbf Z_p^{\mathrm{nr}}}$, $R_S=W[G_S]$, and $I_S=\ker(\operatorname{aug})$.

Use the positive function $r_d\in\mathbf Q(x^2)$, the fixed old conductor multiple $f$, the finite character $\epsilon_d$ and the $E_1$ period $\Omega$ of the rational Eisenstein formula. With $n=\prod_{q\in S}q$, form the integral element
$$
 T_S=\frac{\epsilon_d(n)}{4fn}\sum_{(b_q)\in\prod(\mathcal O_K/q)^\times}
 r_d\left(\sum_{q\in S}\Omega b_q/q\right)[(\langle b_q\rangle_q)_q].
 \tag{1}
$$
The old poles have order prime to $pn$. The Chinese remainder calculation for two primes applies verbatim: writing a residue divided by $fn$ as an old component and the sum of its $q$-components introduces only rational units in the local projective labels. Thus
$$
 T_S(\chi)=\frac{\sqrt d}{\Omega}\,L(\psi_d\chi^{-1},1)
 \prod_{\chi_q=1}(1+q^{-1}).                                      \tag{2}
$$
Here $\chi$ on the right is its primitive Hecke associate. The CM field has class number one. Each $(q)$ is inert rational principal and has trivial ring-class label at all other auxiliary primes. At the empty set the convention in (1) gives zero. Integrality at every sufficiently large $p$, including an inert study prime, follows from disjoint reduction of the old poles and the prime-to-$p$ auxiliary torsion. This is the original positive rational-function element on all the punctured torsion groups.

**Ordinary statement.** Suppose $p$ splits in $K$. Write the actual rational usual dual Selmer group
$$
 X_d=\operatorname{Sel}_{p^\infty}(E_d/\mathbf Q)^\vee
 \simeq\mathbf Z_p^{\,b}\oplus\bigoplus_i\mathbf Z/p^{e_i}.
$$
Then
$$
 T_S\ \in\ I_S^b\prod_i(I_S,p^{e_i}) \qquad\text{for every }S,(m_q). \tag{3}
$$
In particular take $S=\{s,\ell\}$ and $p^a\mid\gcd(m_s,m_\ell)$. Let $t_a(s,\ell)$ be the reduction modulo $p^a$ of the mixed exponent sum in (1), retaining both $j_s,j_\ell$. Its valuation, with the zero residue assigned valuation $a$, is at least
$$
 \min\{a,\operatorname{length}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]\},
 \tag{4}
$$
with infinite length allowed. The bound is attained by the simultaneous original Mordell--Weil and donor packets of the two-ended point comparison, after fixing the two exponent generators up to units. Consequently the minimum over all such pairs is the right side of (4). The lower bound applies to arbitrary pairs without imposing either point test. A single pair giving a nonzero residue at any finite precision proves usual finiteness for this $p$.

**First digit at both study splitting types.** For arbitrary $s,\ell$ as above, $t_1(s,\ell)\ne0$ implies $\Sha(E_d/\mathbf Q)[p^\infty]=0$, also when $p$ is inert. This assertion uses the central factors of a degree-$p$ mixed augmentation and applies without a nonzero negative-companion toric point.

## The finite ordinary Fitting ideal

Take the product $L/K$ of the ring-class quotients in (1). Each nontrivial subextension of the single-$q$ cyclic field is ramified at $q$, and unramified there in the compositum of all other factors. This gives the indicated full product. We apply Kataoka, *Fitting Ideals in Two-variable Equivariant Iwasawa Theory and an Application to CM Elliptic Curves*, Tokyo J. Math. 45 (2022), Theorem 1.4 and Definitions 2.6, 2.14, 6.5, to this abelian extension of $K$. The finite Selmer comparison is the one used on the different, cyclotomic fields in R2 and its cited original R37.

Choose $\mathfrak p\mid p$, and the set of relaxed places consisting of $\mathfrak p$, the conductor of $E_d$ and the places over $S$. Add $\bar{\mathfrak p}$ to form the full set $\Sigma$. The residual CM character at Frobenius of $\bar{\mathfrak p}$ is the unit root $\alpha\bmod p=a_p(E_d)\bmod p$, up to inversion according to convention. For large $p$ this is different from 1: the Hasse bound gives $|a_p|<p-1$, and $a_p$ is even by rational two-torsion. On adjoining the CM division field to $L$, the prime-to-$p$ part of this decomposition group still has that nontrivial character. Projection to the corresponding residual summand before twisting annihilates both the induced permutation module at $\bar{\mathfrak p}$ and its trivial augmentation target. Thus Kataoka's shifted factor on that component is the unit ideal, so it is the projected analytic generator that belongs to the Fitting ideal of the relaxed dual.

Usual rational Selmer classes map injectively to that relaxed Selmer group. Over $K$, decompose the usual Selmer group by $p=\mathfrak p\bar{\mathfrak p}$; conjugation identifies the rational classes with the chosen CM component by restriction and projection (degree two is invertible). At $\bar{\mathfrak p}$ the $\mathfrak p$-primary Kummer image with divisible coefficients is zero, since the formal $\mathfrak p$-action is invertible and the residue group is finite. At non-$p$ places the usual divisible-coefficient Kummer image is zero. Restriction to $L$ is injective since $E_d[\mathfrak p](L)=0$, by the same nontrivial residual character and the $p$-degree of $L/K$. Therefore the relaxed dual surjects onto $X_d$ with trivial $G_S$-action. A presentation of a trivial free summand gives ideal $I_S$; one of a trivial $\mathbf Z/p^e$ gives $(I_S,p^e)$. Functoriality under quotients gives the right hand side of (3) for the analytic generator.

In Definition 2.14 take the Hecke character $\varepsilon=\psi_d\chi$ of infinity type $(1,0)$, with simultaneous inversion of all labels if using the inverse Artin map. Its inverse is $\bar\psi_d\chi^{-1}/\mathbf N$; conjugation of ideals gives the same central factor as (2), up to this one inversion. The $p$-component of the conductor is trivial, so the local Gauss factor is one by de Shalit, *Iwasawa Theory of Elliptic Curves with Complex Multiplication* (1987), II.4.11, formula (30) and Remark (i), p. 75, which explicitly treats the unramified case. This includes conductor exponent zero; no positive-conductor Gauss factor is being discarded. The fixed ordinary period and normalization comparing $\sqrt d/\Omega$ are units after unramified scalar extension for large $p$. Both Euler factors at $p$ are units in $R_S$: their augmentations are $1-\alpha^{-1}$ up to units. Their varying labels are the true Artin classes of the places over $p$. Dividing out this common group-ring unit is legitimate. Simultaneous inversion preserves the right side of (3), and the old conductor places are genuinely ramified. Call the resulting generator $J_S$, with label convention chosen as in (2).

At $q$ with $\chi_q\ne1$, the character is ramified and there is no correction. At a missing $q$, $\varepsilon((q))=-q$ and $\mathbf N(q)=q^2$. The partial complex value deletes the factor $d_q=1+1/q$; the additional ratio in Definition 2.14 is $(1-\varepsilon((q))/q^2)/(1-\varepsilon((q)))=1/q$. In the interpolation of $J_S$ the missing-prime factor is thus $k_q=d_q/q$. In particular the two different factors cannot be identified by simply assuming the piecewise ratio to be an integral unit.

To compare the elements integrally put $N_q=\sum_{g\in C_{m_q}}g$. In the direct-factor inclusions one has
$$
 J_S=\sum_{B\subset S}\left(\prod_{q\in B}
      N_q\,\frac{k_q-d_q}{m_q}\right)\iota_{S\setminus B}^S T_{S\setminus B}.
 \tag{5}
$$
Indeed $(k_q-d_q)/m_q=-(q+1)(q-1)/(m_q q^2)$ is integral. On a character the norm is zero at a ramified coordinate and equals $m_q$ at a missing one; expansion of the product proves (5) by character separation. The trivial-action presentation shows that the inclusion of each lower Fitting ideal lands in the higher one. Induction on $|S|$ in (5) proves (3). For a pair, both axis restrictions of $T_S$ vanish by the negative signs at one ramified inert prime and $L(E_d,1)=0$ at the center. At a pair one can also identify $J_S=T_S$ directly on characters.

The coefficient of $XY$ under $u\mapsto1+X,\ v\mapsto1+Y$ in $(W/p^a)[X,Y]/(X^2,Y^2)$ is the exponent sum $t_a$. These substitutions respect the two orders. If $b>2$ the entire Fitting ideal maps to zero. If $b=2$, its $XY$ coefficient lies in $p^{\sum e_i}W/p^a$. The known ground rank is two, so $b>2$ is exactly the infinite-primary case, and when $b=2$ the sum is the finite usual length by the usual Kummer sequence. Formula (4) follows. For the attained minimum use the preceding genuine two-ended point comparison, its Frobenius-row basis at both original curves, and R83/R89. On those pairs the valuation of the positive mixed coefficient is the truncation of $2v_p(\Gamma_p)$, which equals the finite usual length by R89; the infinite case already gives zero everywhere from (3).

## An order-$p$ augmentation at an inert study prime

Reduce the two true cyclic angles to order $p$. Because the two axes vanish, division by $(u-1)(v-1)$ gives $H$ in the quotient by the two norm polynomials. This follows from the integral tensor product of the two cyclic augmentation ideals, each generated by the corresponding difference with annihilator its norm. Its augmentation mod $p$ is exactly $t_1$. If the latter is nonzero, the image of $H$ is a unit at every pair $(\zeta^j,\zeta^{hj})$ for $h,j\in\mathbf F_p^\times$, since both variables reduce to 1. Here $\zeta$ is a primitive $p$-th root; use the unramified coefficient extension at the chosen $p$-adic place. At every such character, (2) without missing factors has exact normalized valuation $2/(p-1)$.

Fix one $h$. Use the order-$p$ field $L_h/K$ of $a+hb$, a reflection $c$, and the real augmentation $A=\ker(\operatorname{Res}_{L_h^{c}/\mathbf Q}E_d\longrightarrow E_d)$ of R62. Its dimension is $e=p-1$, the two rational auxiliary primes have full inertia, and its rational $L$-series is the product of the $e$ mixed Hecke series. The integral element $\varpi=i(\sigma-\sigma^{-1})$ generates the prime of the real coefficient field at $p$ locally. The normalization by $(\Omega/\sqrt d)^e$ in the product of (2) differs from the canonical real period of $A$ by an algebraic $p$-unit, at either splitting type. Indeed in the actual trace-kernel lattice $P=\ker(\sum:\mathbf Z^p\to\mathbf Z)$ the real Betti lattice for the square CM curve is, up to fixed factors, $(\Omega/\sqrt d)(P^+\oplus iP^-)$, where the signs refer to reflection. The change from $P^+\oplus P^-$ to $P$ has 2-power index. The integral cotangent trace-kernel basis over an unramified splitting extension at $p$ is the usual product difference basis of the good elliptic schemes; unramified descent preserves its unit determinant. Real component indices are 2-powers. This verifies the asserted $p$-part of the period comparison without a rational splitting of the trace by $1/p$.

The normalized product has $p$-valuation exactly 2. As in the two-inertia calculation of R62, at each of $s,\ell$ the geometric $p$-component is diagonal $E_d[p]$ and rational Frobenius has eigenvalues $+1,-1$ there; each Tamagawa number contributes precisely one $p$. The other local and torsion factors are $p$-units: the extension is unramified elsewhere, and the finitely many old potential-good degrees and component orders are prime to $p$. The product is nonzero, and $A$ is the CM modular factor of the indicated order-$p$ characters as in R59, so the rank-zero theorem and Burungale--Flach, Corollary 8, apply to this actual abelian variety. The $p$-primary BSD formula gives $\operatorname{rank} A(\mathbf Q)=0$ and $\Sha(A/\mathbf Q)[p^\infty]=0$.

Use exactly the simultaneous-strict injection of R62. Over the splitting field the $\varpi$-kernel is diagonal $E_d[p]$: cyclic invariance follows from $\sigma^2=1$ on such coordinates and $p$ odd, and the diagonal lies in the trace kernel precisely on $E_d[p]$. Its descent is rational. Away from $s,\ell$ the usual mother classes satisfy the $\varpi$-local conditions by the R53 finite-flat and old-place comparison, also for inert $p$. At the two moving primes take zero localization. Thus the subspace of $\operatorname{Sel}_p(E_d/\mathbf Q)$ strict at both injects into $\operatorname{Sel}_\varpi(A/\mathbf Q)=0$. Each original finite local line has dimension one. Hence the ground $p$-Selmer dimension is at most two, and the known two independent rational points in the ground rank give $\Sha(E_d/\mathbf Q)[p]=0$, which forces the entire primary group to vanish.

R2 and the original R37 supply the finite ordinary Fitting method on the cyclotomic $q-1$ fields. The proof here applies it to the genuine anticyclotomic $q+1$ fields and to (1), with (5) giving their imprimitive comparison. R53 and R62 already establish the two-strict injection and the two Tamagawa terms on the order-$p$ mixed augmentation. The first-digit implication here enters those formulas through the actual positive function (1) alone. For (4) the equality on the selected pairs uses the earlier two-original-point comparison and R83/R89; the precision assertion on arbitrary pairs in this note is ordinary. Neither result supplies nonzero mixed moments at infinitely many study primes.


## Primary references checked

- T. Kataoka, *Fitting Ideals in Two-variable Equivariant Iwasawa Theory and an Application to CM Elliptic Curves*, Tokyo J. Math. 45 (2022), Theorem 1.4, Definitions 2.6, 2.14 and 6.5, and §6 control arguments: [author preprint](https://arxiv.org/pdf/2008.02967).
- E. de Shalit, the 1987 book cited above, II.4.11 (30), Remark (i): [book text](https://ru.djvu.online/file/gQB4wIcHwcVza). The same passage allows the ordinary period to be chosen as a unit.
- A. Burungale and M. Flach, *The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication*, Corollary 8 and its proof: [author preprint](https://arxiv.org/pdf/2206.09874). The actual real augmentation, its two component groups and the original strict injection are the already registered R53/R62 inputs, as identified above.
