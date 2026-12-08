# R1430 — 同一完整奇邻向量的两个秩一分量与原对数总矩非零

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-nonzero-full-logarithmic-moment-on-the-odd-translate-with-both-rank-one-components.md)。以下保留全部证明正文。

# The full logarithmic moment on the odd translate with the two rank-one CM components

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $B=K+jK$, with $j^2=-1$ and $aj=j\bar a$. Take the actual spherical vector at the good places in the definite transfer of $E_{75}$, with the ordered old row $E_{225},E_{25}$. Denote this original vector by $f_0$. Put $\gamma=1+j$. Define $f_1$ by translating $f_0$ by $\gamma$ at 3 and 5 alone. Keep its dyadic vector, its trivial archimedean factor and all its good factors. The argument also works with $\gamma^{-1}$ at both places. This last convention can be used throughout when the norm-$p$ transfer is taken in the opposite direction. Multiplying $f_1$ by the scalar of a compact dyadic unit on the original vertex line multiplies every moment below by that scalar.

For every sufficiently large inert $p$ write $\mathcal C=\{t\in K_p:N(t)=-1\}$ and $\ell(t)=\log_p(t/\bar t)=2\log_p t$. Write $\mu_{\alpha,f}$ for the spherical boundary distribution at the identity away from $p$, with $\alpha^2=-p$. On the shadow of a vertex $v$ of positive depth $m$ its mass is $\alpha^{-m}(f(v)-\alpha^{-1}f(\widehat v))$. Here $f(v)$ denotes the original finite adelic evaluation, and $\widehat v$ is the predecessor. This prescription is additive by $T_pf=0$, has order at most $1/2$, and integrates locally analytic functions. Use one Haar normalization throughout, with probability idempotents for finite old-character projections. No character projector at 3 or 5 is applied in the definition of the left side below.

Let $P_+,P_-$ be the full old toric projectors with characters $\Omega_\pm=\eta_3^3\eta_5^{\pm1}$ from [the two local completions](../notes/2026-12-08-an-odd-gaussian-neighbour-with-two-rank-one-old-completions-and-its-full-tame-logarithmic-test.md), in its ideal convention or with all characters simultaneously inverted. Then
$$
 \int_{\mathcal C}\ell\,d\mu_{\alpha,f_1}
 =2\int_{\mathcal C}\ell\,d\mu_{\alpha,P_+ f_1}
 =2\int_{\mathcal C}\ell\,d\mu_{\alpha,P_- f_1}\ne0.                 \tag{1}
$$
This gives a nonzero moment on the complete changed vector for every sufficiently large inert prime. On the positive-density Gaussian ray with $\beta=a+bj$ of norm $p$, $\beta\equiv1+j$ at the indicated old depths and $\beta_2$ an order unit, this is precisely the changed vector of the norm-$p$ construction, up to its common nonzero dyadic scalar.

## The full projections selected by this test

The numerator and denominator of $t/\bar t$ are units on $\mathcal C$. Multiplication of $t$ by any norm-one root of unity leaves $\ell$ unchanged. The whole integral therefore uses the trivial study-prime tame frequency. We give the finite spectral calculation because the integral is taken on $f_1$ itself.

At 2 the original vertex is an eigenline of the full unramified field torus modulo center. In the compact-induction type its character on units is the product of the reduction sign and the determinant twist of 3. On field units the reduction is in the cyclic order-three subgroup of ${\rm GL}_2(\mathbf F_2)$, so its sign is trivial. There are no other dyadic characters in $f_1$. At 5 the actual $\gamma$-translate has precisely the two primitive weights of order six on the nonsplit torus of order six, as computed by the signed permutation representation. At 3 the translate is trivial on the deep generator $1+\delta^3\mathbf Z_3$ of the field torus in the conductor-five model. The remaining compact weights are determined on $\omega$ and on the ramified uniformizer $\delta$, modulo the center. Both finite primitive 5 weights have the needed nonzero matching 3-projection, including the prescribed $\delta$-sign, by the commutator and uniformizer calculation of the local-completions note.

For the unweighted tame projection the diagonal principal elements of the field impose the old relations at both $\omega$ and $\delta$. This can be checked directly on $\int\ell$. Move either rational quaternion from the old components to $p$; at the others away from the old primes it is a unit with spherical vector and the infinity vector is trivial. At $p$ its action rotates $t$ by $\bar\omega/\omega$ or $\bar\delta/\delta=-1$, hence preserves the test at every point. The eigenvalue of the product of its old components must consequently be one on any old projection that contributes. Once the dyadic character and one of the two 5-characters have been fixed these equations specify the 3-character uniquely, including its uniformizer after the contributions at 2 and 5. The global characters realizing the two choices are exactly the displayed $\Omega_\pm$. The class number is one, so a further everywhere-unramified finite anticyclotomic character with these fixed components does not occur. This also verifies the assertion about possible projections by decomposing the finite compact old orbit first and discarding each incompatible individual character. We obtain
$$
 \int\ell\,d\mu_{\alpha,f_1}
   =\int\ell\,d\mu_{\alpha,P_+f_1}+
     \int\ell\,d\mu_{\alpha,P_-f_1}.                                 \tag{2}
$$

## The normalizing rational quaternion

Set $u=\delta j$. It normalizes $K$ by conjugation. Since $j\delta=-\delta j$, direct multiplication with $1+j$ and its inverse gives $\gamma^{-1}u\gamma=-\delta$ and $\gamma u\gamma^{-1}=\delta$, or equivalently the same $\delta$ in the projective group. Thus on each changed factor at 3 and 5 the $u$-eigenvalue is the original $\delta$-eigenvalue. The central character is trivial. At 2 the original vertex line is unchanged. The element $j$ is an order unit, with determinant one. Its reduction in ${\rm GL}_2(\mathbf F_2)$ is not the identity since $N(j-1)=2$, whereas divisibility of the entire matrix $j-1$ by 2 would make its determinant divisible by 4. Its square reduces to the identity. Its reduction is therefore a transposition and acts by $-1$ through the sign. Its determinant twist is one. Consequently $u_2$ acts by the original $\delta_2$-eigenvalue times $-1$. At every good place away from $p$, $u$ is an order unit. The product of the original old $\delta$-eigenvalues is one by the principal idele relation, including the actual component at 3. The infinity factor is trivial. With $u^{(p)}$ denoting the tuple away from $p$, we have proved
$$
                    R(u^{(p)}) f_1=-f_1 .
$$
Under conjugation by $u$, $P_+$ goes to $P_-$. Indeed the two full characters are inverse because $\eta_3^3$ is quadratic. The same normalized compact Haar measure defines both idempotents. In particular
$$
                    P_- f_1=-R(u^{(p)})P_+ f_1 .                    \tag{3}
$$

At $p$, $u$ fixes the spherical vertex. In the slope coordinate the actions of $\delta,j$ are $t\mapsto-t$ and $t\mapsto-1/t$, respectively; their product sends $t\mapsto1/t$. Use left invariance by the rational $u$ on every finite vertex evaluation. This identifies the boundary distribution of $R(u^{(p)})v$ with the image of the boundary distribution of $v$ under this involution. This computation applies to the predecessor as well, with the identical stabilization factor, since $u_p$ fixes the root. The inverse slope action is again the same involution. As $\ell(1/t)=-\ell(t)$, (3) proves the equality of the two moments in (2), including their sign. The calculation is $p$-adically linear. It does not apply complex conjugation to a chosen coefficient embedding.

Finally choose a norm-minus-one Teichmüller slope as the origin and a norm-one principal generator $\gamma_0$. On each tame cell $t=\lambda\gamma_0^s$ one has $\ell(t)=2s\log_p\gamma_0$. Each of the two projected vectors is supported on the odd norm genus, as in [the primitive augmentation theorem](../notes/2026-12-08-nonzero-primitive-inert-augmentations-for-the-two-rank-one-completions-of-the-original-gaussian-neighbour.md). Consequently its raw distributions for $\alpha$ and $-\alpha$ are negatives: at an odd depth the predecessor vanishes and at an even depth the vertex term vanishes. By [Burungale–He–Kobayashi–Ota (2025 version), Definition 4.6 and Proposition 4.7](https://arxiv.org/pdf/2408.13932) their signed decomposition is $\Theta_\alpha=\alpha\log_p^-(1+T)\Theta^+$, with $\log_p^-(1)=1/p$. The signed series has zero augmentation. Thus with $X^s=(1+T)^s$ the logarithmic moment is $2(\log_p\gamma_0)(\alpha/p)(\Theta^+/T)(0)$, up to the same nonzero finite torus normalization in both members. Inverting the Artin generator changes the two linear readings together. Moving the chosen angular origin only adds a multiple of the total mass, zero on these two projections. The primitive augmentation theorem gives nonvanishing in each case and proves (1).

The pullback from the even base vertex in the norm-$p$ comparison uses the entire piecewise weighted test $\ell(R_\beta(t))$, with the exceptional disk having the other power of $\alpha$. Formula (1) identifies a nonzero complete integral for $\ell(t)$ on this same vector. Comparison of the two different tests on that distribution remains necessary for the original rank-two derivative.

