# R2212 — The complete zero divisor and unit content of the original ordinary unary measure

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-complete-zero-divisor-and-unit-content-of-the-original-ordinary-unary-measure.md)。以下保留全部证明正文。

# The complete zero divisor and unit content of the original ordinary unary measure

Let $C$ be the real degree-$90$ theta section of $E:y^2=x^3+225$ in the additive Néron parameter on $E_1:y^2=x^3+1$. At every sufficiently large good split prime $p$ its original trivial-tame unit-ball measure has Iwasawa $\mu=0$. After an explicit automorphism of the weight group, its square has the same complete zero divisor as the primitive anticyclotomic Katz branch of $E$. The multiplier relating the two is a scalar unit times one group element. The group element works simultaneously in every tame degree divisible by six.

## The marked branches

Write $K=\mathbf Q(\sqrt{-3})$, $r=p-1$, and let $\phi$ be the arithmetic CM character of $E$ in the chosen ordinary embedding. Fix a generator $\gamma$ of the anticyclotomic $\mathbf Z_p$-extension and put
$$
 v=(\widehat\phi/\widehat{\bar\phi})^r(\gamma),\qquad
 \alpha=\frac{r\log(1+p)}{\log v}\in\mathbf Z_p^\times .
$$
The primitive parameter satisfies $v\in1+p\mathbf Z_p$ and $v_p(v-1)=1$. We work in a complete discrete valuation ring $\mathcal O$ containing the unramified Witt coefficients and the fixed algebraic markings. We omit the finitely many primes of ramification or nonunit fixed constants. Write $[a](T)=(1+T)^a-1$ for $a\in\mathbf Z_p$.

For $0\le b<r$, $6\mid b$, put $\psi_b=\phi(\phi/\bar\phi)^b$. Let $K_b(T)$ be the primitive Katz measure twisted by the ordinary avatar of $\psi_b$ and pushed to the above anticyclotomic group, in the coordinate $T=\gamma-1$. On the physical side let $\nu_C$ be the integral ordinary elliptic measure of the actual target section and put
$$
 M_b(S)=\int_{\mathbf Z_p^\times}
        x^b(1+S)^{\log\langle x\rangle/\log(1+p)}\,d\nu_C(x).
$$
In particular $M_0$ is the original bounded Mellin series, before division by any reference. The use of $x^b$ in $M_b$ retains the principal part of the weight as well as its Teichmüller part.

There exist units $c,d\in\mathcal O^\times$ determined by the chosen markings and a single $z_p\in\mathbf Z_p$ such that for all these $b$
$$
       K_b(T)=c\,d^b(1+T)^{z_p}\, M_b([\alpha](T))^2 .
                                                               \tag{1}
$$
The measure in each such degree is nonzero. In particular every geometric zero of $K_b$ on the open unit disk has even order. Its order at $t$ is twice that of $M_b$ at $[\alpha](t)$. Their Weierstrass degrees and contents satisfy
$$
     \lambda(K_b)=2\lambda(M_b),\qquad \mu(K_b)=2\mu(M_b)=0. \tag{2}
$$
Here $\lambda$ denotes the degree after removal of the content, distinct from the characteristic-zero multiplicity at the center.

## From the actual positive weights to a multiplicative identity

Write $u_n=C^{(n)}(0)$. In one marking of the ordinary CM periods let $\Omega_E$ denote the unit period of the Katz formula and $\Omega_1$ the unit period in the physical derivatives. For every positive $n=b+rh$, $h\ge0$, the marked formulas give
$$
 \begin{split}
 K_b(v^h-1)&=c\,d^n\,E_p(n)\,(\Omega_1^n u_n)^2,\\
 M_b((1+p)^{rh}-1)&=\Omega_1^n u_n+O(p^n),\qquad E_p(n)=1+O(p^n).
 \end{split}                                                     \tag{3}
$$
In fact the primitive diagonal central value is $A B^n u_n^2$ for fixed algebraic $A,B\ne0$, including both weights modulo twelve. The integral ordinary interpolation multiplies this by $\Omega_E^{2n+1}N(f)^n E_p(n)/6$. Thus $c=A\Omega_E/6$, $d=BN(f)(\Omega_E/\Omega_1)^2$ in these markings. The two ordinary factors are $1-\psi_n(\mathfrak p)/p$ and $1-\psi_n^{-1}(\bar{\mathfrak p})$. Both subtracted terms have valuation $n$. The old conductor $f$ stays primitive because $6\mid n$. The second equality in (3) follows by removing the nonunit ball from the full integral moment of $x^n$. All $u_n$ used here are nonzero by the fixed $19$ calculation. Consequently $K_b$ is nonzero for each indicated $b$. See the [absolute primitive square](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md), the [ordinary formula (4)–(5)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), its [marked application to $E_{225}$](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md), the [ordinary elliptic moments](../notes/2026-12-12-one-projective-slope-for-both-reduction-types-and-simultaneous-linear-precision-at-a-fixed-step.md) and the [positive-weight witness](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md).

Choose a positive $L$ prime to $p$ killing the residue of $d^r$. Then $d^{rL}$ lies in $1+p\mathcal O$. Set
$$
 P_b(T)=K_b([L\log v/\log(1+p)](T)),\quad
 H_b(T)=M_b([rL](T))^2,\quad c_b=cd^b .
$$
Both reparametrizations are integral automorphisms. For any $k\ge0$, take $h=L(k+p^j)$ in (3) and let $j$ tend to infinity. The errors tend to zero, while the interpolation parameters approach their $k$th values. With $T_k=(1+p)^k-1$ we get
$$
            P_b(T_k)=c_b(d^{rL})^k H_b(T_k).                        \tag{4}
$$
In particular $H_b$ cannot be zero, since $P_b$ is nonzero. Clearing all factors in (4) at $k,l,k+l$ and using the identity principle successively in the two arguments gives in $\mathcal O[[T,U]]$
$$
 P_b(T\mathbin\oplus U)H_b(T)H_b(U)
      =c_b^{-1}P_b(T)P_b(U)H_b(T\mathbin\oplus U),\qquad
 T\mathbin\oplus U=T+U+TU.                                        \tag{5}
$$
This step uses the fixed positive-weight phases in (3). Equality of valuations at the positive weights would give less information.

## The quotient in the integral group algebra

For any nonzero integral series, substitution of $T\mathbin\oplus U$ preserves its content. Specialization at $U=0$ proves this after reduction modulo the uniformizer. The residue power series ring is a domain, so taking contents in (5) gives $\mu(P_b)=\mu(H_b)$. Remove these equal contents. Fix any geometric point $t$ with $|t|_p<1$ and choose $u$ in that disk for which all four values $P_b(u),H_b(u),P_b(t\mathbin\oplus u),H_b(t\mathbin\oplus u)$ are nonzero. This is possible by one-variable Weierstrass preparation. Now take orders at $T=t$ in (5) with $U=u$. We obtain equal multiplicities of $P_b$ and $H_b$. Their distinguished polynomials coincide, so $J_b=P_b/(c_b H_b)$ belongs to $\mathcal O[[T]]^\times$.

Equation (5) gives $J_b(T\mathbin\oplus U)=J_b(T)J_b(U)$ and $J_b(0)=1$. In the measure algebra of each finite cyclic quotient this is the group-like condition. For $\sum a_i[i]$ it gives $a_i^2=a_i$, $a_ia_j=0$ for $i\ne j$, and $\sum a_i=1$. Over $\mathcal O$ exactly one coefficient is one. Compatibility of these point masses gives $J_b(T)=(1+T)^{z'_b}$ with $z'_b\in\mathbf Z_p$. By continuity, (4) gives $J_b(T_1)=d^{rL}$ even if $H_b(T_1)=0$: approach $1$ by weights avoiding the isolated zeros. Thus $(1+p)^{z'_b}=d^{rL}$ for all $b$. The exponents agree by injectivity. Undoing the unit change in $P_b$ yields (1) with $z_p=z'_b\log(1+p)/(L\log v)$. In particular this argument establishes integrality of the group exponent without assuming that an exponent in a larger Witt ring has integral binomial coefficients.

## The content of the primitive Katz branch

Apply [Hsieh, Theorem A and Proposition 4.9](https://arxiv.org/pdf/1112.1574) to the ordinary CM type over $\mathbf Q$. In Hsieh's geometric reciprocity convention the ideal character for the central interpolation at positive weight $n$ is $\psi_n^{-1}$, since its value at $s=0$ is $L_K(\bar\phi^{\,2n+1},n+1)$. The character of pure infinity type used at the base is thus the type-one self-dual elliptic character, in this convention. For the tame label $b$ add the finite-order Teichmüller part of the $b$th angular twist, with the same reciprocity convention. Its restriction to rational ideles is trivial. On the old inertia the angular character has order dividing six, hence this finite twist is trivial there. The remaining principal part of the angular twist is a character of $\Gamma^-$ with unit values in $1+p\mathbf Z_p$: on pro-$p$ local units it is the $b$th power of the quotient of the two coordinates, and the old class and unit groups have order prime to $p$. Twisting by this character changes $T$ by $T\mapsto u(1+T)-1$, $u\in1+p\mathbf Z_p$, and preserves content and nonidentity.

For clarity, the normalization here compares primitive Katz measures. In Hsieh's Proposition 4.9 take $k=1$, $\kappa=n$. The archimedean numerator is $\pi_{\mathbf R}^n n!$. Relative to the marked diagonal formula, its remaining period, polarization and conductor factors are a fixed scalar times a fixed scalar to the power $n$; the complex periods are period generators of isogenous CM curves in fixed algebraic differential frames. Their ratio is algebraic, and the ordinary differential periods are units. The factors $[{\mathcal O}_K^\times:\{\pm1\}]$, the power of two in $t_K$ and the fixed period and different ratios are units outside fixed exclusions. All primes dividing $f$ are nonsplit in $K$, and both formulas use the literal old conductor. In (4.16) of Hsieh the unramified study-prime local factor restores one of the two omitted Euler factors and introduces the dual one. The additive character has conductor the local integer ring and $2\vartheta$ is a local unit outside fixed primes. The two factors multiplying the primitive $L$-value are therefore precisely those of (3), up to the choice of the two conjugate labels. The same comparison applies to the finite tame twist followed by the indicated principal translation, since the evaluations at $n=b+rh$ then have unramified complex character $\psi_n^{-1}$. Reversing the group generator gives a unit power change of parameter. Thus the argument (3)–(5) also compares Hsieh's integral normalization with the marked one up to a unit scalar and group translation. In particular their contents agree.

The branch is nonzero by (3), hence its self-dual root number is $+1$: for root number $-1$ the anticyclotomic Katz series is identically zero, as recalled after Theorem B of Hsieh. The hypothesis $p\nmid D_{\mathbf Q}$ is automatic. Theorem A gives
$$
        \mu(K_b)=\sum_{w\mid f^-}\ \inf_{x\in K_w^\times}
                             v_p(\chi_{b,w}(x)-1).
$$
At each nonsplit old conductor place choose a unit where the ramified local character is nontrivial. Its value is a fixed root of unity different from one, independent of $b$ by the old inertia calculation. For all sufficiently large $p$ its difference from one is a $p$-unit. This proves (2), simultaneously in $b$.

## Consequences for the original measurements

On the zero-tame branch division of $M_0$ by any integral reference of unit mass preserves its content. Together with the inert calculation in the [local reference-ball theorem](../notes/2026-12-12-the-full-local-balls-of-actual-reference-changes-with-the-target-fixed-and-their-global-rational-realization.md), the actual reference image at each sufficiently large selected prime, of either reduction type, is the full ball at the stated interpolation depth once its order is sufficiently large. On the strong split ray, [the Serre–Tate comparison](../notes/2026-12-11-the-entire-ordinary-quotient-on-the-serre-tate-disk-of-two-fixed-weight-two-forms-and-its-primitive-horizontal-cm-sums.md) also transfers the unit content and the unary zero divisor to the horizontal numerator there.

For every ordinary prime under consideration, (1) gives the exact elementary-divisor ideal generated by the primitive Katz measure as the square of the physical principal ideal, after the displayed change of variable. At the center the desired finiteness criterion remains the nonvanishing of $M'_0(0)$. A zero of order two or higher for a primitive unary measure is consistent with (1)–(2), so the infinitude of primes with a simple central zero remains open.
