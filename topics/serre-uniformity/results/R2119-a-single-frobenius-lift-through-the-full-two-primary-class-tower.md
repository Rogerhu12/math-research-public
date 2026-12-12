# All ramified Frobenius signs and one prescribed lift through the ordinary two-class group

Assume $E/\mathbf Q$ has an actual nonsplit-normalizer prime $p_*>37$, $p_*\equiv1\bmod4$, with sign $\varepsilon$ and field $K$ of discriminant $-D$. Let $\ell\equiv3\bmod4$ be any auxiliary nonsplit-normalizer prime with this same sign. Put $d=v_2(\ell+1)\ge2$. As in [the auxiliary sign refinement](R2119-common-signs-without-a-discriminant-cutoff-and-own-level-inertness.md), $\ell$ is inert in $K$ for $\ell\ge7$. We also admit $\ell=3$ when it is inert. The wild inertia conclusions in §1 separately include $\ell=3$ ramified. Only §1 is used for that case.

Write $2^{k_i}$ for the orders of the cyclic factors of $\operatorname{Cl}(K)[2^\infty]$ with $k_i\ge2$, taking one index for each such factor. For each fixed $d$ put
$$
      m_i=\min(k_i,d),\qquad h_i=2^{m_i-1},\qquad
      M=\mathbf Q(\sqrt r:r\mid D)\,\mathbf Q(\zeta_{2^{d+1}}),
$$
where $r$ runs through rational primes. Choose independent ramified ideal products $\mathfrak d_i$ representing the involutions in the indicated cyclic factors. Set $a_i=N\mathfrak d_i$. Choose integral ideals $\mathfrak b_i$ representing elements of order $2^{m_i}$ in those factors with
$$
          \mathfrak b_i^{h_i}\mathfrak d_i=(\gamma_i),\qquad
          B_i=N\mathfrak b_i,\qquad
          w_i^{h_i}=\gamma_i/\sqrt{a_i}.                              \tag{1}
$$
Choose the $\mathfrak b_i$ prime to $\ell$ by the usual ideal approximation within each class.

**Theorem (proved for inert $\ell$).** All $r\mid D$ satisfy $(r/\ell)=1$. In particular $2\mid D$ forces $\ell\equiv7\bmod8$ and $3\mid D$ forces $\ell\equiv11\bmod12$ for $\ell\ne3$. The extension $M(w_i:i)/\mathbf Q$ is Galois of degree
$$
                  2^{\omega(D)+d-\mathbf1_{2\mid D}+\sum_i(m_i-1)}.   \tag{2}
$$
Every arithmetic Frobenius above $\ell$ fixes all $\sqrt r$, raises $\zeta_{2^{d+1}}$ to the power $2^d-1$, and has the single prescribed action
$$
                  w_i\longmapsto
                      (a_i/p_*)^{\mathbf1_{m_i=d}}\,B_i/w_i.         \tag{3}
$$
These data determine a single element since $M$ and the $w_i$ generate the field. The expression $(a_i/p_*)$ is the Legendre symbol. For odd factors of $a_i$ it can equivalently be read from the residue classes modulo four in §1.

## 1. Wild places in the same sign

Use the projective rotation $\psi_\ell$ over $K$ as in [the auxiliary rotation theorem](R2119-the-only-possible-auxiliary-twist-is-at-five-and-the-common-rotation-class-test.md). For the ramified ternary case the excluded coincidence $K=\mathbf Q(\sqrt{-3})$ cannot occur here. Indeed it would make the determinant modulo squares trivial over $K$ at three, forcing the projective rotation to have order at most two, contrary to the split-normalizer exclusion in §1 there. The quadratic character of the rotation is $(\cdot/\ell)$ on determinants. Let $A$ denote its projection onto a cyclic group of order $2^d$. It has exact order $2^d$ for inert $\ell$ by the local determinant, and
$$
                         A^{2^{d-1}}=(\cdot/\ell)|_{G_K}.             \tag{4}
$$
It is unramified away from $\ell$ by the same-sign hypothesis at $p_*$. We first prove that for every ramified prime $r\ne\ell$ with prime ideal $\mathfrak r$ in $K$,
$$
            A(\mathfrak r)=(r/p_*),\qquad (r/\ell)=1,\qquad
            (r/p_*)=(-1/r)\quad\text{if }r\text{ is odd}.             \tag{5}
$$
For $\ell=3$ ramified the same proof works at $r\ne3$ with the projection to the ambient order-four group. In particular two cannot ramify in that case either.

Since $r$ ramifies in the sign it is a potentially good place and $r\ne p_*$. Let $G$ be the finite geometric inertia group and $H$ its index-two subgroup over $K$. These are common groups for the two coefficient primes by faithful good inertia on odd torsion away from $r$. The group $H$ lies in the norm-one Cartan at $p_*$ of order $p_*+1\equiv2\bmod4$. Every element of $G\setminus H$ squares to $-1$ since it is outer of determinant one. Thus a Sylow two-subgroup $S$ of $G$ is cyclic of order four with an outer generator $I$.

A Frobenius lift over $K$ at $\mathfrak r$ has residue degree one. After multiplying by an element of $H$ we may assume it normalizes $S$. Indeed all Sylow two-subgroups are conjugate under $H$, since $G=HS$. Write $F$ for the resulting lift. It commutes or anticommutes with $I$, with the same sign at both coefficient primes. At either level it lies in the corresponding Cartan and $I$ acts there by field conjugation. Thus the commuting case is scalar and the anticommuting case is trace zero. At $p_*$ these cases have determinant respectively square and nonsquare, so the projective value is the sign $(r/p_*)$. At $\ell$ the projective value is the same sign but either determinant is a square since $-1$ is nonsquare. This proves the first two assertions in (5), including the wild places. For odd $r$ the tame quotient of $G$ contains $S$ injectively and Frobenius acts there by the $r$-th power. Thus $FIF^{-1}=I^r$, proving the last assertion.

If $\ell=3$ ramifies, the projective rotation is unramified above three by the auxiliary rotation theorem. In this case $2\nmid D$ by (5). Writing $\mathfrak r$ for the unique prime above each $r\mid D$, their product is $(\sqrt{-D})$. The rotation character is unramified at every finite place, so its value at $\mathfrak 3$ is
$$
               \prod_{\substack{r\mid D\\r\ne3}}(r/p_*)
                 =(-1/(D/3))=1
$$
since $D\equiv3\bmod4$. For a square relation $\mathfrak b^2\mathfrak d=(\gamma)$ in this case with $\mathfrak b$ prime to three, the explicit necessary test is $(N\mathfrak b/3)=\prod_{\mathfrak r\mid\mathfrak d,\,r\ne3}(r/p_*)$, by (4) for the ambient quartic character. This handles the ramified ternary case separately.

## 2. The angular character at the inert prime

Take $\ell$ inert from now on. For $\alpha\in K^\times$ a unit at $\ell$ and $x=\alpha\bmod\ell\in\mathbf F_{\ell^2}^\times$, the principal-ideal character is
$$
                    A((\alpha))=(x/\bar x)_2^{\,\pm1},             \tag{6}
$$
where the subscript takes the two-primary projection and we identify the rotation group with the norm-one group by an eigenvalue ratio. A fixed inversion is harmless in all the tests. At $\ell=3$ this follows directly from full tame order four on the residue quotient, which is itself cyclic of order four.

Here are the details at $\ell>3$. At $\ell$ the original sign is unramified, hence good reduction is attainable over a tame extension of index dividing six. Indeed the reduction is potentially good since the auxiliary inertia in the Cartan has a nonsquare determinant and so no rational eigenline, ruling out potentially multiplicative and potentially ordinary reduction. The good index cannot be four since the order-four automorphism would be outer at $p_*$. By a local quadratic twist, preserving all projective characters, we may take the index odd. In the short-equation notation of the auxiliary sign refinement a twist by $\ell$ shifts $v_\ell(\Delta_{\min})$ by six modulo twelve, replacing indices two and six by one and three.

Over this good extension the nonzero formal parameters of $\ell$-torsion all have valuation $1/(\ell^2-1)$, normalized by $v(\ell)=1$. Indeed the maximal valuation subgroup would otherwise give an inertia-stable line and the valuations sum to one. Taking the leading residue of the parameter divided by $\ell^{1/(\ell^2-1)}$ embeds the additive torsion group in the residue algebraic closure. Additivity follows from the formal group law and injectivity from equality of all nonzero valuations. On inertia of the good extension the action on this line of residues is through the level-two fundamental character. Its restriction still has order at least $(\ell^2-1)/3>\ell-1$, so the two eigencharacters are this character and its $\ell$-th power. Consequent equality of the two-primary parts of the eigenvalue ratios holds on the full inertia since the good index is odd. Local reciprocity for the unramified quadratic field identifies the fundamental character on units with the residue map up to inversion and Frobenius, giving (6) by global reciprocity. This is the tame case of the principal-ideal comparison of R2118.

## 3. One Frobenius lift

An order-two ordinary class has a representative supported on ramified ideals. For a representative $\mathfrak a$, the quotient $\bar{\mathfrak a}/\mathfrak a$ has a generator of norm one. Hilbert 90 then permits rescaling to a conjugation-stable representative. Removing rational factors leaves a product of distinct ramified ideals. This proves the availability of the $\mathfrak d_i$ in (1). The rational squareclasses $a_i$ are independent modulo the span of $D$. Indeed a product equal to a square gives a principal class, and a product in the class of $D$ does too by using $(\sqrt{-D})$ and rational factors. Either would contradict independence of the chosen involutions.

Fix $i$ and write $m=m_i$, $h=h_i$, $a=a_i$, $B=B_i$, $\gamma=\gamma_i$, $w=w_i$. The relations give $N\gamma=a B^h$. By (5), $a$ is a square modulo $\ell$. Choose either root and put
$$
                 y=\frac{\gamma}{\sqrt a\, B^{h/2}}
                             \bmod\ell\ \in\mathbf F_{\ell^2}^\times .
$$
Then $y\bar y=1$ and $\gamma/\bar\gamma=y^2$ in this residue field. Applying $A$ to (1) and raising to $2^{d-m}$ gives
$$
               A((\gamma))^{2^{d-m}}
                   =(B/\ell)(a/p_*)^{\mathbf1_{m=d}} .
$$
The left side is $y^{(\ell+1)/h}$. Indeed (6) first gives $(y_2)^{\pm 2^{d-m+1}}$, which is a sign by the right side, so inversion and then the odd power $(\ell+1)/2^d$ preserve it. The latter power kills the odd part of $y$. Thus
$$
             \frac{w^{\ell+1}}{B}
              \ \equiv\ y^{(\ell+1)/h} B^{(\ell-1)/2}
              \ =\ (a/p_*)^{\mathbf1_{m=d}}
                                                   \pmod{\mathfrak L} \tag{7}
$$
at any prime $\mathfrak L$ above $\ell$ in the field in (2). Here and below the exponents on residue elements are interpreted in the relevant finite field.

This extension is unramified at $\ell$ since $\ell$ is prime to the $B_i$ and $D$ and all root degrees are powers of two. Any arithmetic Frobenius fixes $\sqrt a$ and conjugates $K$. It therefore sends $w$ to $B/w$ times an $h$-th root of unity. Since reduction is injective on those roots, (7) proves (3). The action on $M$ follows from (5) and $\ell\equiv2^d-1\bmod 2^{d+1}$.

For example the quartic part of the calculation has an elementary form. For any ramified product $\mathfrak d$ and $\mathfrak b^2\mathfrak d=(\gamma)$, put $a=N\mathfrak d$, $B=N\mathfrak b$ prime to $\ell$. Then
$$
       \left(\frac{\,2 B+\operatorname{Tr}(\gamma)/\sqrt a\,}{\ell}\right)
                       =(a/p_*)^{\mathbf1_{d=2}}.                    \tag{8}
$$
Choose either square root modulo $\ell$ giving a nonzero numerator. To see this take $m=2$, $y=\gamma/(\sqrt a B)$ in the previous proof. The numerator is $B N(1+y)$. For $y\ne-1$ the Legendre symbol of $N(1+y)$ equals $y^{(\ell+1)/2}$ since $(1+y)^{\ell-1}=y^{-1}$. This yields (8) even when the ambiguous ideal has no distinguished generator among the basis choices.

## 4. Independence

The field $M$ is abelian over $\mathbf Q$ and contains $K$ and $\mu_{2^{d+1}}$. Its degree is $2^{\omega(D)+d-\mathbf1_{2\mid D}}$, because the only possible nontrivial intersection of the real multiquadratic field with this cyclotomic field is $\mathbf Q(\sqrt2)$, occurring precisely for even $D$.

We prove the classes $\gamma_i/\sqrt{a_i}$ are independent modulo squares of $M$. Suppose a nonempty product $\gamma/\sqrt a$ is a square there, taking $\gamma=\prod\gamma_i$, $a=\prod a_i$, and $R=\prod B_i^{h_i/2}$. Thus $N\gamma=aR^2$. By the independence of $a_i$ modulo $D$, the squareclasses of $a$ and $D/a$ are independent. Write $\gamma=(T+U\sqrt{-D})/2$, with $T,U\in\mathbf Q$. Neither $T$ nor $U$ is zero since otherwise $a$ would have squareclass $D$ or $1$. Now
$$
    V=2R+T/\sqrt a=\frac{\gamma}{\sqrt a}
                         \left(1+\frac{R\sqrt a}{\gamma}\right)^2,
    \qquad V V'=D U^2/a,\quad V'=2R-T/\sqrt a .
$$
Thus $V$ is a square in $M$, say $z^2=V$. Choose automorphisms $\sigma,\tau$ of $M$ changing respectively the first and second of $\sqrt a,\sqrt{D/a}$ and fixing the other. Then $\tau(z)=\pm z$ and $\sigma(z)=\pm U\sqrt{D/a}/z$. It follows that $\sigma\tau(z)=-\tau\sigma(z)$, impossible for an abelian extension. This proves independence.

Kummer theory now gives the full relative degree $\prod_i h_i$. Explicitly the relative Galois group embeds in $\prod_i\mu_{h_i}$ by action on the roots. A proper subgroup in this finite abelian two-group would be killed by a nontrivial quadratic character of the product. Such a character would give a square relation among the $\gamma_i/\sqrt{a_i}$ by multiplying the corresponding $w_i^{h_i/2}$. The extension is Galois over $\mathbf Q$, since the conjugates of $\gamma_i/\sqrt{a_i}$ are this element or $B_i^{h_i}$ divided by it, in each case up to sign. The roots of $-1$ of the required orders already lie in $M$. This proves (2).
