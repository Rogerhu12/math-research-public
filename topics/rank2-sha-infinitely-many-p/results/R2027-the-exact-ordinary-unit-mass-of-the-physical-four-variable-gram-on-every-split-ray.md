# R2027 — The exact ordinary unit mass of the physical four-variable Gram on every split ray

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-ordinary-unit-mass-of-the-physical-four-variable-gram-on-every-split-ray.md)。以下保留全部证明正文。

# The exact ordinary unit mass of the physical four-variable Gram on every split ray

Let $l=a\pi$ split in $K=\mathbf Q(\sqrt{-3})$, with $\pi=\bar a$ the connected generator and $a$ a unit at the chosen place. We exclude the fixed old primes and finitely many initial primes. Let $V=C\otimes R$ with $C=a_{225}$ and $R=a_{22500}/a_{22500}(0)$, $F_s=\rho(s^{-1})V$, $w_s=F_s(0,0)$ for $s\in S_0$, and $G_0=\sum_s|w_s|^2$. Write $W(a)C=b_C C,\ W(a)R=b_R R$ for the actual old unary eigenvalues and $b=b_C b_R$. All three scalars are roots of unity in a fixed finite set. As above the bar on a tensor conjugates its algebraic coefficients before embedding at the same chosen place.

In the ordinary multiplicative coordinates of the two-variable formal group let $\mu_F$ be the measure with Amice transform $F(\Omega_l\log(1+T_1),\Omega_l\log(1+T_2))$ in the true reduced frame. Integral existence and the use of the same unit $\Omega_l$ in both variables follow as in the [ordinary connected trace](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) and by taking products in the fixed unary basis. Push each $\mu_{F_s}\otimes\mu_{\overline F_s}$ forward by $(x,y)\mapsto x_1y_1+x_2y_2$, and sum over $s$. The resulting bounded measure $\mu_G$ has moments $\Omega_l^{2n}\mathcal G_n$ by the binomial theorem. Its exact mass on units is
$$
 \mu_G(\mathbf Z_l^\times)
     =\left(1-\frac{b}{a^2}\right)\!
      \left(1-\frac{lb}{a^2}\right)G_0 .                               \tag{1}
$$
It is nonzero in characteristic zero on every old ray. In particular the trivial Teichmüller branch of its ordinary unit Mellin function always has order zero at the center. The factor with $l$ in the numerator is an $l$-unit. The possibly exceptional split primes where (1) is not a unit number only $O(\sqrt X)$ in each interval $[X,2X]$, with the finite exclusions understood.

## The directed masses on the ordinary projective line

Write $E(F)=F(0,0)$, $B=W(a)\otimes W(a)$ and $Z(F)=\mu_F(\mathbf Z_l^2\setminus l\mathbf Z_l^2)$. The product of the two one-coordinate connected traces, valid by linearity for every double section, gives
$$
                         Z(F)=E((1-a^{-2}B)F).
$$
For a line $L$ in $\mathbf F_l^2$ put $x_L(F)=\mu_F(\{x:\bar x\in L\setminus\{0\}\})$. Set $D=\operatorname{diag}(\pi,a)$, $u=a/\pi$, $U=\operatorname{diag}(u,1)$, $A=W(a)^{-1}\otimes1$, $C'=1\otimes W(a)$. For a norm-$l$ quaternion matrix $m$, put $G_m=mD^{-1}$; its old reduction lies in $S_0$, even when $m$ itself has a nontrivial determinant there. Write $T_m=\rho(G_m^{-1})$, $I_m=\operatorname{im}(m^t\bmod l)$, and $m^\dagger=\overline m^{\,t}$. The complete [moving sphere identity](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md), in additive arguments, has right side $a(AF)(az)+\pi(C'F)(\pi z)$. On these bounded measures $F(mz)$ pushes forward by $m^t$. This is a formal identity of Amice transforms in two variables using the same $\Omega_l$, so allows restriction to all of the indicated clopen subsets.

There is one left quaternion-unit orbit of norm-$l$ matrices for each $I_m\in\mathbf P^1(\mathbf F_l)$, by the norm-sphere count. The twelve representatives in an orbit give the same pushed measure: $G_{hm}=hG_m$ for a quaternion unit $h$, and its rigid pullback cancels the action on $mz$. The kernel of $m^t$ modulo $l$ is $I_{m^\dagger}$, because $m^\dagger m=mm^\dagger=lI$ and both reductions have rank one. Only the unit argument $az$ contributes to a nonzero line on the right. Evaluating the sphere there, with the input changed to $A^{-1}F$, gives the exact functional equation
$$
 a x_{I_m}(F)= Z(J_mF)-x_{I_{m^\dagger}}(J_mF),\qquad J_m=T_m A^{-1}.          \tag{2}
$$

The return coefficient in (2) is independent of the edge and retains the old phase:
$$
                          J_{m^\dagger}J_m=B.                                    \tag{3}
$$
Indeed the pullback order is $\rho(s_1)\rho(s_2)=\rho(s_2s_1)$, and the [oriented torus transform, (4)](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md) gives
$$
 A^{-1}\rho(k)A=\rho(U^{-1}kU)
$$
on $S_0$. This equality includes the scalar through the coprime-index intertwining; the matrix $U$ need not belong to $S_0$. Therefore the two special-unitary factors in the product on the left of (3) combine to the old reduction of
$$
            U^{-1}G_m^{-1}U G_{m^\dagger}^{-1}
                  =\operatorname{diag}(u^{-1},u),
$$
since $UD=aI$. For $u=a/\bar a$ its residue at $\delta\mid3$ is one. The exact split diagonal formula in the same torus transform identifies $\rho(\operatorname{diag}(u^{-1},u))$ with $W(a)^{-1}\otimes W(a)$ with the positive old sign. Multiplication by $(A^{-1})^2=W(a)^2\otimes1$ proves (3). Also $B$ commutes with every $T_m$ and $A$ by the simultaneous unary action. Solving (2) with the inverse edge is now exact:
$$
                    x_{I_m}(F)=a^{-1}E(J_mF)-a^{-2}E(BF).                       \tag{4}
$$
For example substitution of (4) in (2) gives it immediately using (3), and $a^2-B$ is invertible since $|a^2|_\infty=l$ and $B$ has finite order; hence the solution is unique.

In the coefficient-conjugate sphere at the *same* completion the matrices are $\bar m$, the unit argument still uses $a$, and its operator before conjugation is $C'$. Thus use $\widetilde J_m=T_m(C')^{-1}=J_mB^{-1}$. The reverse product before conjugation is $B^{-1}$. This also follows directly from the opposite one-coordinate connected trace and $W(\bar a)=W(a)^{-1}$, which is the reciprocal unitary rotation with its marked scalar. The nonzero line is $\operatorname{im}(\overline m^{\,t})=\ker m=I_m^\perp$; in particular the cross term now deleted in the dot-product measure is indexed by the **same** quaternion, with exactly the opposite line.

For $F=F_s$ in (4) the two corresponding masses are
$$
\begin{split}
 x_{I_m}(F_s)&=a^{-1} b_C w_{s_m}-b a^{-2}w_s,\\
 x_{I_m^\perp}(\overline F_s)&=a^{-1} b_R\overline w_{s_m}
                                                   -b a^{-2}\overline w_s,\qquad
 s_m=G_m U^{-1}sU.
\end{split}                                                                       \tag{5}
$$
Indeed $J_mF_s=b_C F_{s_m}$ by the conjugation formula, while $\widetilde J_mF_s=b_R^{-1}F_{s_m}$ and $\overline{b_R^{-1}}=b_R$. For each $m$, $s\mapsto s_m$ permutes $S_0$. The total primitive masses in the two factors are $(1-b/a^2)w_s$ and $(1-b/a^2)\bar w_s$, respectively. These formulas involve no replacement of the reference by a formal unit frame.

Taking the sphere at zero on $A^{-1}F_s$ gives
$\sum_m b_C w_{s_m}=(a+\pi b)w_s$, where $m$ runs over one representative per left-unit orbit. Conjugation and multiplication by $b$ give $\sum_m b_R\overline w_{s_m}=(a+\pi b)\overline w_s$. On primitive pairs the dot product vanishes modulo $l$ precisely on a line paired with its perpendicular. Subtracting these $l+1$ terms using (5) therefore gives (1). Explicitly the part subtracted is
$$
 \left(\frac{b(l+1)}{a^2}
  -\frac{2b(a+\pi b)}{a^3}+\frac{b^2(l+1)}{a^4}\right)G_0 .
$$

## The two exact Euler factors at every weight

For $n\geq0$ put $v=a^{-n-1}$, $t_n=b\, l^n/a^{2n+2}$, and let $D_n(F)=\int x^{\otimes n}\,d\mu_F(x)$ in the symmetric tensor space of the two coordinates. Denote by $Z_n$ its restriction to primitive vectors and by $x^{(n)}_{I_m}$ its restriction to a nonzero line modulo $l$. A simultaneous connected trace in both coordinates gives
$$
 Z_n(F)=D_n(F)-v^2l^nD_n(BF).
$$
Indeed each normalized trace contributes $a^{-1}$, and their simultaneous argument change is the scalar $\pi/a$. Now multiply (2) before the pushforward by the tensor of the integration variable. With $M_m=\operatorname{Sym}^n(m^t)$ this gives
$$
 x^{(n)}_{I_m}(F)=v M_m\bigl(Z_n(J_mF)-x^{(n)}_{I_{m^\dagger}}(J_mF)\bigr).
$$
Because $M_m M_{m^\dagger}=l^nI$, (3) implies
$$
       x^{(n)}_{I_m}(F)=vM_mD_n(J_mF)-v^2l^nD_n(BF).
$$
Substitution verifies the equation and its uniqueness uses the invertibility of $1-v^2l^nB$ (its subtracted term has complex spectral radius $l^{-1}$). For the conjugate sections use $\operatorname{Sym}^n(\bar m^t)$ and the conjugate operators of (5). Both primitive tensors on the old states are $(1-t_n)$ times the uncut tensors. Write $D_s=D_n(F_s),\ D'_s=D_n(\overline F_s)$ and let the bilinear contraction have value $(x\cdot y)^n$ on pure powers. The two tensors on the perpendicular pair of lines are then
$$
 v b_C M_m D_{s_m}-t_n D_s,\qquad
 v b_R\overline M_m D'_{s_m}-t_n D'_s .
$$
Here $\overline M_m$ conjugates the matrix entries and does not change the chosen ordinary embedding for $D'_s$. Their first summands contract with factor $v^2b l^n=t_n$, since $m\bar m^t=lI$. Their cross terms sum using the full differentiated sphere
$$
 \sum_m b_C M_m D_{s_m}=(a^{n+1}+b\pi^{n+1})D_s,\qquad
 \sum_m b_R\overline M_m D'_{s_m}=(a^{n+1}+b\pi^{n+1})D'_s .
$$
Thus the coefficient subtracted from $(1-t_n)^2$ is
$(l+1)t_n-2t_n(1+lt_n)+(l+1)t_n^2$. This proves the exact unrestricted-weight formula
$$
 \int_{\mathbf Z_l^\times} z^n\,d\mu_G(z)
              =(1-t_n)(1-lt_n)\,\Omega_l^{2n}\mathcal G_n.              \tag{6}
$$
Equivalently, the two factors are $1-\zeta_n/l$ and $1-\zeta_n$ with $\zeta_n=b(\bar a/a)^{n+1}$. At the chosen ordinary place they are both units for every $n>0$. In particular, at each weight with nonzero physical Gram the restricted moment is nonzero. This assertion uses the entire old sphere in the two tensors and their common perpendicular-line indexing.

## The factorial sequence and the exceptional split primes

The numerator of $1-b/a^2$ is nonzero since $a^2$ has complex size $l$ and $b$ has size one. The equality $a^2=lb$ would say $a/\bar a=b$, contrary to the distinct prime ideals of $a,\bar a$. Both factors of (1) are consequently nonzero. For the residual assertion fix an exponent $h$ killing all the old roots $b$. If (1) has positive valuation at any chosen place outside the fixed bad set, then $a^2\equiv b$ there. With $T=a+\bar a\in{\bf Z}$ and $|T|\le2\sqrt l$ this gives $T^{2h}\equiv1\bmod l$. For $l\in[X,2X]$ there are $O(\sqrt X)$ possible integers $T$. Each $T\ne\pm1$ contributes $O_h(1)$ such prime divisors, by the archimedean size of $T^{2h}-1$. For each of $T=\pm1$ the identity $4l=T^2+3s^2$, $s\in{\bf Z}$, also gives $O(\sqrt X)$ possibilities. This covers both orientations and the finite list of old markings. At every unexceptional split prime all the positive moments with $l-1\mid n$ are units: the unit-domain integrand then reduces to $1$, and the omitted nonunits contribute in $l^n$ times the coefficient ring.

Write $L_{C,l}=\int_{\mathbf Z_l^\times}\log\langle x\rangle\,d\mu_C(x)$, and put
$$
 Z_{\bar S}=\int_{\mathbf Z_l^\times}d\mu_{\bar S}
           =\bar S(0)-a^{-1}(W(a)\bar S)(0)
$$
for the same connected trace, with $S$ the old covector in the [physical quotient](../notes/2026-12-11-the-moving-split-sphere-theta-eigenvector-and-the-actual-hurwitz-quotient-for-the-marked-cm-projection.md). The marked eigenvector $C$ has $C(0)=0$, so its unit mass is zero. The unaries $W(a)\bar S$ belong to a finite old orbit up to roots of unity (the finite-level old action and its fixed unitary normalization). Since $\bar S(0)=2G_0\ne0$ and $|a|=\sqrt l$, $Z_{\bar S}$ is nonzero at all sufficiently large split primes. As $n=J!\to0$ $l$-adically, the positive weights are eventually multiples of $l-1$. On units $(x^n-1)/n$ converges uniformly to $\log\langle x\rangle$. The contribution of nonunits to the divided moment has valuation at least $n-v_l(n)$ up to the fixed norm of the measure. Applying these assertions to the two genuine unaries and (1) to their Gram gives, at every fixed eligible split prime, the limit
$$
 \lim_{J\to\infty}\frac{n+1}{n}X_n=
 \frac{D_*}{\delta}\,
 \frac{L_{C,l} Z_{\bar S}}{(1-b/a^2)(1-lb/a^2)G_0}.                   \tag{7}
$$
All formal periods cancel in the quotient before taking the limit. The old mixed covector remains in the numerator of (7).

Finally, under the hypothesis that the usual primary group is infinite at all sufficiently large study primes, the original ordinary branch condition gives $v_l(u_n(C))\ge 2(1+v_l n)$ whenever $l-1\mid n$. Outside a fixed finite set the other marked unary is integral. Thus for each unexceptional split $l\le J-1$ the **same** $X_{J!}$ has $v_l(X_{J!})\ge 2(1+v_l(J!))$. The inert factorial congruence of the preceding note yields $v_l(X_{J!})\ge1+2v_l(J!)$ for all sufficiently large inert $l\le J-1$. The dyadic exceptional count above implies $\sum_{l\ {\rm exceptional}}\log(l)/(l-1)<\infty$, so the exceptional valuations in the factorial itself cost $O(J)$ in logarithmic size, as do the fixed exclusions. Since $\log(J!)\sim J\log J$, the positive valuations from these two ranges, counted once per rational prime (or with normalized local degree weights in the fixed coefficient field), contribute at least $(2-o(1))\log(J!)$ to the logarithm of the numerator ideal norm in normalized degree. This estimates the numerator of the original, nonzero $X_{J!}$. A global comparison still requires its denominator at the remaining primes.

## The exact valuation at every small split prime

The marked absolute phases give a sharper statement than the exceptional-set count. In the notation of the [oriented torus transform, equation (6)](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md), the same character equals both $(b_C(a)\eta_{144}(a))^{-1}$ and $b_R(a)\eta_{144}(a)$. Thus $b=\eta_{144}(a)^{-2}$; here $\Pi=a\eta_{144}(a)$ is the actual Frobenius prime generator of $E_{144}$ at $(a)$. At the conjugate place $(\pi)$ we have $\Pi\equiv a_l(E_{144})\bmod\pi$, since $\bar\Pi$ generates $(\pi)$. It follows that $1-b/a^2=1-\Pi^{-2}$ is a nonunit precisely when $a_l(E_{144})\equiv\pm1\bmod l$. For $l$ sufficiently large, Hasse's bound reduces these to the two integer traces $\pm1$. The rational point $(0,12)$ of $y^2=x^3+144$ is a point of exact order three (horizontal flex). Consequently $3\mid l+1-a_l(E_{144})$. At a split $l\equiv1\bmod3$ this excludes $+1$. For trace $-1$ one has $\Pi+1=-\bar\Pi$, which has exactly valuation one; $\Pi-1$ is a unit. We have proved
$$
 v_l\bigl(\mu_G(\mathbf Z_l^\times)\bigr)
            =\mathbf1_{\{a_l(E_{144})=-1\}} .                         \tag{8}
$$
As above the fixed divisors of $G_0$ are excluded. This also gives the exceptional count directly, by $4l=1+3s^2$.

More generally assume $l(l-1)\mid n$. On the units $x^n\equiv1\bmod l^{1+v_l(n)}$. The ordinary unit measure is integral and the full nonunit moment is in $l^n\mathcal O$. Hence (8) gives the **exact** valuation of $\mathcal G_n$ for every such $l,n$. In particular, even a split prime of trace $-1$ never supplies a denominator for $X_{J!}$ among the sufficiently large primes $l\le J-1$ under the cofinite bad hypothesis. Its numerator bound there is exactly the lower bound $2(1+v_l n)-1$ obtained after allowing for this Gram factor.

There are also simultaneous numerator primes well beyond $J$. For every fixed $1<u<2$, put $X=J^u$ and fix $1-1/u<\alpha<\beta<1/2$. By the Bombieri–Vinogradov theorem, summing the prime number theorem over the progressions $1\bmod 3q$ for primes $X^\alpha<q\le X^\beta$ gives
$$
 \sum_q\#\{X<l\le2X:l\ {\rm prime},\ l\equiv1\bmod3q\}
  \sim \frac{\log(\beta/\alpha)}2\frac{X}{\log X}.
$$
The aggregate error is $O_A(X/(\log X)^A)$ after allowances for the prime-counting normalization. The reciprocal-prime sum gives the displayed constant. Each $l$ is counted at most $O_\alpha(1)$ times by the size of $l-1$. Each of $q$ and $k=(l-1)/q$ is at most $J$ for large $J$, and they are distinct since $k$ is even while $q$ is odd. Hence $l-1\mid J!$. These primes all split, and the $O(\sqrt X)$ trace-$-1$ exceptions may be discarded. All remaining ones have $\mathcal G_{J!}$ an $l$-unit already modulo $l$, and $l>J$. Under cofinite badness $v_l(X_{J!})\ge2$ at each. This strengthens the forced logarithmic numerator size of the very same nonzero individual projection to $\gg_u J^u$ for every $u<2$. Even without badness the zero mass of $C$ in the unit branch already forces one factor of $l$ here. The additional factor under the hypothesis is the one furnished by the usual Selmer condition.

For a larger range one can retain the split class in the shifted-prime theorem of Lichtman. Here is the local modification to the proof, since an unconditioned theorem about shifted primes would not select this class. Use [J. D. Lichtman, sections 1 and 3](https://arxiv.org/pdf/2211.09641), with shift $a=1$, $\theta=17/32-\epsilon$, and $\beta>(1-\theta)/\sqrt e$. In the factored auxiliary modulus $l_1\cdots l_H$ of (3.1), keep the ordered factorizations with $3\mid l_1$. This imposes $p\equiv1\bmod3$ throughout. In (3.5) the condition is inserted in the displayed divisor sum defining $\lambda_q$ with $q=l_1mp_0$; the bound on this coefficient and all three other coefficients of his arbitrary-weight estimate (1.3) persist. In the simpler total count (3.7) insert the same condition in the $l_1m$ coefficient, or group $m$ and the other factors in the same four ranges of (1.3). Its size is at most the same divisor bound. The cuts on the sizes of $m$ and $p_0$ used in the paper are unchanged. The two remaining large factors in (3.4) are symmetric. In (3.6) and (3.7) the two main terms contain the same restricted sum of $G_l/\phi(l)$ with factorization multiplicity. It stays bounded below: $G_l\gg1$ and $1/\phi(l)\ge1/l$, and the harmonic sum over the dyadic $l_1$ divisible by three is bounded below by a fixed positive constant, as are the harmonic sums over each remaining factor. The Mertens calculation in (3.6) therefore yields the same positive multiplier $1-2\log((1-\theta)/\beta)$. Removing multiplicities uses the same fixed divisor-power second moment as in the deduction of (3.3). In particular there are $\gg_\beta X/(\log X)^{C_\beta}$ split primes in $(X,2X]$ with $P^+(l-1)\le X^\beta$ for every fixed $\beta>15/(32\sqrt e)$.

For any $1<u<32\sqrt e/15$ choose such $\beta$ with $u\beta<1$ and take $X=J^u$. Every prime factor $q\mid l-1$ then satisfies $q\le J^{1-\epsilon'}$ for fixed $\epsilon'>0$, so $v_q(J!)\ge\lfloor J/q\rfloor\gg J^{\epsilon'}$ exceeds $\log_2(2J^u)$, an upper bound for $v_q(l-1)$. Thus $l-1\mid J!$. The exceptional traces number $O(\sqrt X)$, negligible also for this lower bound. If $P_J$ denotes the product of the remaining distinct primes, then $X_{J!}$ is divisible by $P_J$ away from the fixed bad set, and under cofinite badness it is divisible by $P_J^2$ at every prime above these primes. Here $\log P_J\gg_u J^u/(\log J)^{C_u}$. In particular one can replace $u<2$ by every $u<32\sqrt e/15$ in the exponent of a pure-power lower bound by first applying the estimate with a slightly larger $u$. The single native numerator factor furnished without the hypothesis must be counted when comparing this forced product with the actual external denominator.
