# The mixed angular test on every supersingular lift modulo the square of the prime

Use the notation of [the two digits theorem for the mixed angular test](R2119-two-digits-of-the-short-equation-suffice-for-the-mixed-angular-test.md). Allow a short equation $E/W$, $W=W(k)$, $k=\mathbf F_{p^2}$, whose reduction has $q$-Frobenius $[-p]$, and write $\varphi$ for the Witt Frobenius. All the input functions are products with integer exponents of the rational-multiple functions $f_m$ on the given lift. Use the same source Lubin–Tate coordinate, primitive parameter $\pi$, and primitive root of unity for every lift.

**Theorem (proved).** For $\alpha$ Teichmüller of nonrational residue, the expression
$$
      \mathcal A_f(E,\alpha)=
          \frac{ S_E(f,f;\alpha)+S_{E^\varphi}(f,f;\alpha)}
                                  {2p\beta_E}\pmod p             \tag{1}
$$
is well defined and depends only on the isomorphism class of $E$ modulo $p^2$ with the stated special-fibre condition. Here $\beta_E\in\mathbf F_p^\times$ is the Cartier coefficient denoted by $\beta_0$ in the two digits theorem. Here $p>37$ and each $m(m^2-1)$ is a $p$-adic unit as before. For a rational equation the expression is exactly $S_E(f,f;\alpha)/(p\beta_E)$.

## 1. Conjugation and constants

The common law is defined over $\mathbf Z_p$, and the strict maps to the elliptic laws are defined over $W$ by the $q$-Frobenius assumption and Lubin–Tate theory. The involution of $K_0(\pi)$ inducing $\varphi$ and fixing $\pi$ carries the strict labels on $E$ to their conjugates on $E^\varphi$. It acts on the root of unity by inversion. Indeed it has order two, and on the first-level root the leading coefficient in $\lambda=[p]\pi$ has $p$th power its negative. Thus
$$
      S_{E^\varphi}(f,f;\alpha)=-S_E(f,f;\alpha^p) .
$$
In particular any term independent of $\alpha$ and compatible with conjugation disappears from the sum in (1). The same holds for a pair of possibly different input equations on simultaneously conjugating them.

Modulo $p$, each weighted sum reduces by distribution and the Hilbert norm formula to the pairing on the two first-level labels $1,\alpha$ for the original functions. Consequently the numerator in (1) vanishes modulo $p$ by [the all-transverse vanishing theorem, §1 and §4–5](R2119-automatic-isotropy-of-all-transverse-normalized-coordinate-differences.md), which gives this Frobenius sum at first level on every such lift. The scalar $\beta_E$ is fixed by Frobenius, by §1 of [the supersingular CM vector theorem](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md).

For precision, first note that either input may be divided by its leading constant in the full sum. For a constant second input the sum of the weights is zero modulo $p^2$ since it equals $q-p\sum_c\lambda(c)$ there, with $\sum_c\lambda(c)=0$. Inversion of the labels, (1) of the two digits theorem, handles a constant first input. To apply the mixed-order formula, normalize the first input initially and use the original second function for the exact distribution. The unweighted part becomes the pairing of the normalized first input with the original second one at $\alpha[p]P$. Removing the second leading constant here adds a term independent of $\alpha$, which cancels with its Frobenius conjugate by the first paragraph. The first moment already kills a constant second input by $\sum_c\lambda(c)=0$. Thus for simultaneous Frobenius sums we may use [the divided derivatives formula](R2119-two-divided-derivatives-for-the-first-full-precision-angular-test.md) exactly with the normalized input series. This reasoning works also when the two curves differ.

In that formula replace the corrected logarithm of a normalized series by
$$
           C_G=p^{-1}\log(G(T)^p/G^\varphi(T^p)).
$$
All substitutions of the Teichmüller $\alpha$ agree with this convention. The moment uses the same $B_j$ with the actual coefficients of $G$. In its proof the Frobenius-substituted logarithmic or derivative term still vanishes since the weights are Frobenius fixed and the leading degrees are unchanged. These are all the changes needed for the formula.

## 2. Variations and the trace convention

[The three digits theorem](R2119-three-lifting-digits-suffice-for-the-mixed-angular-test.md) for the curve applies to this Frobenius sum. In its proof, integrality and variation of the strict maps use $[p]_E(t)\equiv-t^q$ and the invariant differential, both unchanged over $W$. The coefficient $h$ there may lie in $k$. In that proof's (5) the coefficient at $pi$ of $L_F$ becomes the $p$th power of the coefficient at $i$ modulo $p$, which still kills the coefficients at $2q$ and $2pq$. Its variation of $M_\alpha$ becomes $-p u_G^\varphi(V^p)$, using the notation there. All its residue vanishings therefore still hold.

Now use the two digits theorem's variation $p^2z\partial$ with $z\in W$, and its extra scaling $1+p^2v$ with $v\in W$. The formulas (2), (4), (5) there, including the scaling term $v g_i$, hold over $W$. For (2) the substitution of $-T^q$ in the difference of the strict maps does not change coefficients. Also $-cT^{pq}$ is still an endomorphism of the reduced common law, since multiplication by every $c\in k$ is linear there. The congruences in (3) now read
$$
      [T^{pi}]L_F\equiv([T^i]L_F)^\varphi\pmod p,\qquad
      [T^{2p^j}]L_F\equiv0\pmod{p^j}.
$$
For the second assertion use successively the ghost congruence with $\varphi$ on the lower index. It follows by factoring into $1-a_nT^n$ with $a_n\in W$ and using $a_n^p\equiv a_n^\varphi\bmod p$ followed by successive $p$th powers.

Multiply the sum of the two second-input variations by $d/(p\gamma)$, leaving $c$ inside the traces. For a term with coefficient $a\in k$ and angular monomial $\alpha^j$ after this normalization, the trace convention for the sum is
$$
       \operatorname{tr}(a\alpha^j)+\operatorname{tr}(a^p\alpha^j)
                    =\operatorname{tr}(a)\operatorname{tr}(\alpha^j).
                                                                    \tag{2}
$$
Here any factor $d$ is expanded in angular monomials, and the denominator coefficient $\gamma$ is the same for both curves. In particular one may move a Frobenius power on the angular exponents through the trace independently of the coefficients. We record every coefficient change in the formulas of the rational calculation below. The use of (2) is justified termwise because after removing $\gamma$ all coefficients used in these formulas are equivariant under simultaneous conjugation. In (6) there the undetermined coefficient multiplies a zero by (3).

## 3. The changed coefficients

Retain the notation $g_i$ on one curve. The following descriptions give the coefficients inside the angular trace as in (2), including $c$.

* In (8) of the two digits theorem the coefficient multiplying $d\alpha^{p-1}$ is
$$
             c g_0(g_{q+1}+g_{q+2p-1}^p+2g_{3q-1}).
$$
In fact contraction by $p$ in (7) uses $L_F^\varphi$ in place of $L_F$. Its two indicated indices $p(q+1)$ and $q+2p-1$ give the first two coefficients here. The last one uses the uncontracted series.
* In (9) the coefficient becomes $c g_i g_{q+1-i}$, as contraction by $q$ leaves coefficients unchanged.
* In (10) it becomes $c^p g_t^p g_{q-1+p(2-t)}$ with the same outside minus sign. Indeed $B_*^\varphi(V^p)$ introduces the first two Frobenius powers while (7) and the remaining index divisible by $p$ together give a $q$th power. By (2) this coefficient is equivalent to $c g_t g_{q-1+p(2-t)}^p$.
* In (11) the coefficient with the outside minus sign is $([T^t]C)^p g_{p+1-t}^p$, since the complementary index is $pq(p+1-t)$. This is equivalent to $([T^t]C)g_{p+1-t}$ by (2). In particular its $t=p+1$ edge still vanishes since $\operatorname{tr}(d N)=0$.
* In (14) the initial term acquires a factor $c$. The product inside the sum becomes $c g_t^p g_{2p-t}^p$, from $n=pt$ and remaining index $p(2p-t)$.
* In (15) the two products become respectively
$$
          c g_t g_{q-1+p(2-t)}^p,\qquad
          c g_{p(t+1)-1}^p g_{p+1-t}.
$$
For the second term of (13) one contracts the product of $L_F$ with $H_{p-1}^p$, obtaining the conjugate of each series in coefficients. At indices $n=pt$ and $n=p(t+1)-1$ respectively one of the two factors undergoes a further Frobenius by its index. This gives exactly the displayed products.

All contractions reach the common range of the two first inputs as in the rational proof. Inversion still acts by $\operatorname{Sym}$ there and (14) cancels by $t\mapsto 2p-t$. In (17) one now has
$$
          g_{p(t+1)-1}^p=\beta_E^{-1} I_t
                                  (\partial G_t/t+\theta G_t)
                                      \pmod p
$$
by [R1763](R1763-original-supersingular-Cartier-Kronecker-moments-and-four-marked-CM-Hasse-digits.md) (6) with its outer Frobenius. Thus the interior cancellation in (10), (11), (15) is unchanged, with the same common $c$ and with the optional scaling cancelling separately by exchange of the two indices. The four Kronecker coefficients in the interior cancellation of (9) all acquire a $p$th power on the kernels, retaining exactly the opposite factorial products. At its boundary $G_{pb}=G_b^p$ and $(a-1)!G_a=\beta_E^{a-1}G_b^p$ modulo $p$ for $a+b=p+1$ by the supersingular CM vector theorem, §2. Its mixed-digit relation for $G_{q-p+b}$ is unchanged. The product identity therefore remains exact before taking the coefficient trace. All other zero products in that proof remain zero.

At the remaining edges $g_{q-p}=g_{p-1}^p$ and $g_{p+1}=Q\beta_E$ is Frobenius fixed. Thus (18) becomes
$$
 (E_*-Z_*)\operatorname{tr}\left(
          c(g_0g_{q+1}+g_{p+1}g_{p-1}^p+2g_0g_{3q-1})\right).       \tag{3}
$$
In particular the term with $g_{q+2p-1}^p$ in (8) cancels its occurrence in (15) without any restriction on $c$.

The norm calculation (19) works unchanged over $W$ and gives $g_{3q-1}=0$. The first-level Miller assertion used in (20) is valid over $W$ as in §4 of the supersingular CM vector theorem, since the full local Cartan is integral over $K_0$. The two coefficients of the projected $p$th power at depths $2p$ and $q+1$ in (20) are $\bar c_2^p$ and $\bar c_2$. Thus
$$
          g_{q+1}=\left(\overline{[T^{2p}]L_G/(2p)}\right)^p
                     =Q\bar G_{2p}^{\,p}.
$$
Equation (21) is unchanged, since its proof is precisely $-\bar G_{2p}=\theta^p=-\beta_E\bar G_{p-1}$ over $k$. The right hand side of (3) is zero. This proves dependence on the short coefficients modulo $p^2$.

## 4. Change of frame

A prime-to-$p$ isogeny with differential multiplier $u\in W^\times$ acts on the strict parameters by $[u]$. Indeed it is a formal homomorphism with linear term $u$, uniquely determined by the characteristic-zero logarithm. In particular an isomorphism transports both labels by the same multiplier and respects the input functions exactly. Galois covariance shows that the sum of exponents in the numerator of (1) on the source equals $u u^\varphi$ times the corresponding sum on the target. The conjugate isomorphism has the same norm multiplier. Since this sum is divisible by $p$ only the residual norm matters after division in (1). The multiplier on $\beta_E$ is the same by §1 of the supersingular CM vector theorem. Any isomorphism of short equations over $W/p^2$ is a scaling since $2,3$ are units, and lifting its scalar reduces to the proved coefficientwise invariance. This proves (1), including at special curves with extra automorphisms.
