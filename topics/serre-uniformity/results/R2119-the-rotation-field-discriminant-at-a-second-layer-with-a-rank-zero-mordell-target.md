# The size of the actual quadratic Cartan field if a rank-zero Mordell target still permits a second layer

Let $p>37$ be an attained nonsplit-normalizer prime on a non-CM $E/\mathbf Q$, $K=K_p$ its actual quadratic quotient, and let a specified rational Mordell target in the table at $p$ have rational rank zero. Put $J=j(E)$, $k$ the sign field of $E[2]$, $D=|\operatorname{disc}k|$ with $D=1$ for trivial sign, and $D_K=|\operatorname{disc}K|$. If the **same** prime attains depth at least two, then for every $\epsilon>0$ and $p$ sufficiently large,

$$
 \begin{cases}
 k=\mathbf Q &\text{is impossible},\\
 D_K\gg_\epsilon p^{\,24/5-14/(15\sqrt2)-\epsilon},
                                      & k\ne \mathbf Q,\ k\ne K,\\
 D_K\gg \frac{p^{\,4-1/(2\sqrt2)}}{(\log p)^5},
                                      & k=K.
 \end{cases}                                                       \tag{1}

$$
The first exponent is greater than $4.14$ and the second greater than $3.64$. Consequently for **each fixed** $K$, a rank-zero target forces attained depth exactly one for sufficiently large $p$, for all original invariants, including integral ones and good or quadratically good reduction at $p$. The different-field bounds use ineffective residue estimates. The displayed common-field bound is effective; §4 invokes the already proved effective first-escape theorem to retain this distinction. The quadratic field in (1) may also vary with $p$; the original assertion in that case is the stated growth of its actual discriminant.

## 1. Two supports at an attained second layer

Assume $p^2$ is attained. A nonintegral original $J$ is excluded already by the [finite rank-zero criterion](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md). Thus $J$ is an integer. Write $H=h(J)$,

$$
 U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q,\qquad
 V=\prod_{\substack{q\ge5,\ v_q(J-1728)>0,\ 2\nmid v_q(J-1728)\\
                                q\text{ unramified in }K}}q .

$$
The [quarter-leading full-height estimate](R2119-the-quarter-leading-height-bound-for-a-specified-rank-zero-mordell-target.md) gives $H\le\tfrac14p^2\log p+O(p^2)$. For large $p$, the same theorem excludes own-prime positive nontriple contact and defect four at a second layer. The minimal discriminant valuation at $p$ is then 0 or 6 by the prime-$p$ potential good reduction classification: at 2,4,8,10 one has positive nontriple $v_pJ$, while 3 and 9 are defect four. Consequently $p\nmid U V$ and $p\nmid D$. Indeed $J-1728=c_6^2/\Delta$ has even valuation at $p$. The Cartan field itself is unramified there.

At $N=p^2$ use the two inequalities (1) of the [positive-contact mass theorem](R2119-positive-contact-masses-and-uniformity-for-power-free-original-numerators.md). Its single sign group gives

$$
       G X\le3C(H,d),\qquad G Y_{\rm lin}\le2C(H,d),\qquad
       G=\frac{p^2}{4\sqrt2}+O(1),\quad
       C(H,d)=H/12+O(\log(p+H+20)).

$$
Here $X$ and $Y_{\rm lin}$ count the full valuations at the indicated contacts outside $6p$; they dominate $\log U,\log V$ since $p\nmid UV$. Thus

$$
            U\ll p^{u},\quad V\ll p^{v},\qquad
             u=\frac1{2\sqrt2},\quad v=\frac1{3\sqrt2}.          \tag{2}

$$
These constants are effective; the additive $O(p^2)$ in the height has become an absolute additive constant in each logarithm. For integral $J$, every odd $q\ge5$ ramified in $k$ has odd valuation of $J-1728$. Such $q$ is counted either in $V$ or in $D_K$. The fundamental discriminants have bounded exponents at 2,3. We obtain

$$
                              D\ll D_K V.                         \tag{3}

$$
This comparison does not put a bound on the number of primes in the ramified part of $D_K$.

## 2. Different quadratic characters and trivial two-division sign

For $k\ne\mathbf Q$ and $K\ne k$, [R1325, §3, (VL.5)](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) supplies a prime $q>3$ at which the actual two-division Frobenius is a three-cycle and the actual $K$-character is negative, with the unconditional upper bound

$$
                           q\ll_\epsilon D^{5/6+\epsilon}
                                                U^{1+\epsilon}.

$$
We have weakened its saved exponents to simplify the numerical statement. It tests all original $J$ and arbitrary original $K$, with $\epsilon$-constants independent of both. At this prime take the integral trace $a$ of a good model over a totally ramified extension preserving the same Frobenius lift and residue field $\mathbf F_q$, as in R1325. The three-cycle makes $a$ odd. The case $q=p$ is impossible by the original potential supersingularity and $p>3$, which gives zero trace at the prime residue field. For $q\ne p$, the chosen Frobenius has image in the outer coset at the full attained $p^2$ level and hence $a\equiv0\bmod p^2$. Thus $p^4\le4q$. Substituting (2) and (3), and replacing $\epsilon$ by a sufficiently small multiple of the desired loss, gives

$$
      D_K\gg_\epsilon p^{(6/5)(4-u)-v-\epsilon}.

$$
This exponent equals $24/5-14/(15\sqrt2)$.

For trivial $k$, [R1325, §4](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) already gives $U\gg_\epsilon p^{6-\epsilon}$ using the three-cycle of the original cyclic two-division field. This contradicts (2) for large $p$. No replacement of a mod-$p$ conclusion by a presumed deeper character is needed here.

## 3. The actual first escaping dyadic layer when $k=K$

Take $k=K$ and the same integral original invariant. The [first escaping dyadic theorem, §§1 and 2.2](R2094-positive-numerator-support-and-the-first-escaping-dyadic-stratum.md) supplies an **actual** $S_4$ quotient $L/\mathbf Q$ of the representation at $2^m$, $m\in\{2,3,4\}$. It uses the first dyadic level escaping the nonsplit normalizer; it does not assume full mod-4 image. The quotient to $S_3$ is the action on the nonzero two-division points, and the sign $s$ cuts out $K=k$. The kernel contains scalars. A lift of a four-cycle has trace of exact two-adic valuation $m-1$ (equivalently the trace is $2^{m-1}\bmod 2^m$). The last assertion also follows from the outer action at level $2^{m-1}$: trace there is zero, whereas zero at level $2^m$ would force its square to be scalar by Cayley–Hamilton, contradicting a four-cycle. This applies to all lifts in the actual image.

Let $\sigma$ be the standard degree-three character of $S_4$. Use $1\oplus(\sigma s)$ and $s\oplus\sigma$ as in [R1325, §5](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md). We check both changes needed here: use of the actual possibly deeper dyadic quotient, and allowance of all primes of positive cubic activity $U$.

At $q\ge5$, integrality of $J$ means potential good reduction. The cyclic finite geometric inertia has order $1,2,3,4$ or $6$. Its scalar order-two part vanishes in $S_4$. When the order has a factor three the mod-2 action contains a three-cycle; geometrically this is precisely $q\mid U$. The quotient inertia is generated by a three-cycle, with eigenvalues $1,\omega,\omega^2$ on both $\sigma$ and $\sigma s$. At tame order four the generator squares to $-I$, and cannot be the identity modulo two since a matrix congruent to $I\bmod 2$ has square congruent to $I\bmod4$. Its image in $S_4$ has order two and projects to a transposition in $S_3$, hence is itself a transposition. These are precisely the $q\mid D$. The conductor exponents of $\sigma,\sigma s$ there are respectively 1 and 2. At 2,3 the degrees of the local normal extensions are absolutely bounded ($[L:\mathbf Q]=24$); their conductor exponents are therefore absolutely bounded. Thus the actual Artin conductors satisfy

$$
      Q(\sigma)\ll D U^2,\qquad Q(\sigma s)\ll D^2 U^2,\qquad
                   Q(s)Q(\sigma)\ll D^2 U^2 .                     \tag{4}

$$
Neither the level of first escape nor the positive primes counted in $U$ are omitted.

For completeness, the four-cycle argument from R1325 uses these conductor estimates as follows. Each of the two three-dimensional characters is induced from a nontrivial one-dimensional character of a dihedral subgroup of order eight. Their Artin functions are entire Hecke $L$-functions. The remaining non-linear irreducible of $S_4$ factors through the dihedral $S_3$ quotient, so its Artin function is also entire. The factorization of the zeta function of the actual normal field $L$, the fixed-degree normal-field Brauer–Siegel residue lower bound, and convexity at 1 for the other factors give $L(1,\sigma s)\gg_\epsilon (D U)^{-\epsilon}$ in absolute value. Indeed the conductor-discriminant relation and (4), together with the two-dimensional $S_3$ conductor $O(DU^2)$, give $|\operatorname{disc} L|\ll(DU)^{C}$ for absolute $C$. Removing the Euler factors over $6DU$ costs $(DU)^{\epsilon}$ on the half line and at the residue. On $\Re z=1/2$ both degree-four products have bound

$$
        O_\epsilon\big((1+|\Im z|)^A(D^2U^2)^{1/4+\epsilon}\big)

$$
by the functional equations and convexity for fixed-degree Hecke functions. At every conjugacy class other than a four-cycle the traces of the two sums agree on all powers: on even elements $s=1$, and on transpositions $\operatorname{tr}\sigma=1$. Thus all their local Euler polynomials agree outside the four-cycle class. Mellin inversion of one fixed smooth nonnegative cutoff on $[1/2,1]$, shifting to the half line, compares the pole of the first product to the entire second product. For $X\gg_\epsilon (D U)^{1+\epsilon}$ the pole term dominates the two $O(\sqrt X)$ errors with the above conductor factors. Equality of all Euler factors at unramified primes up to $X$ would force equality of the sums. We obtain an actual four-cycle prime

$$
                                q\ll_\epsilon (D U)^{1+\epsilon}

$$
outside $6DU$. This is R1325's monomial argument with the two true conductors in (4).

As $J$ is integral the curve is potentially good at this $q$. Choose a Frobenius preserving the residue field in a good-reduction extension, as in the different-field case. Its image in $S_4$ is still a four-cycle because the quotient is unramified at $q$. Hence the trace $a$ of the resulting elliptic curve over $\mathbf F_q$ is $2^{m-1}\bmod 2^m$. In particular it is even and nonzero. Again the coefficient prime $q=p$ is excluded by supersingularity. Its sign on $K$ is negative, so $p^2\mid a$. The even sharp Hasse comparison gives $p^4\le q$. Combining this with the four-cycle upper bound and $U\ll p^u$ gives $D=D_K\gg_\epsilon p^{4-u-\epsilon}$. Section 4 strengthens this to the effective logarithmic version in (1). This argument needs neither bounded class number nor any sign condition on an $L$-value for the original curve.


## 4. Stronger registered inputs, with their exact field conditions

Two earlier results sharpen the conclusion without a new sieve or an additional local-image assumption.

First suppose $k\ne\mathbf Q,\mathbf Q(i)$ and $K\not\subset k(i)$. The actual same-field product $\Pi_K$ of [R2090, equation (2090.1)](R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md) includes the attained $p^2$ and satisfies
$$
                 D\gg_\epsilon \Pi_K^{4-\epsilon}.
$$
This theorem keeps arbitrary rational denominators and arbitrary positive cubic support. Applying it here, and using (2)–(3), gives the stronger necessary bound
$$
       D_K\gg_\epsilon p^{\,8-1/(3\sqrt2)-\epsilon}
       \qquad\bigl(k\ne\mathbf Q,\mathbf Q(i),\quad
                        K\not\subset k(i)\bigr).                  \tag{5}
$$
Its exponent is greater than $7.76$. The fields $K$ inside the indicated biquadratic extension remain governed by the earlier applicable bounds; one must not drop this eligibility condition. The constant in (5) is ineffective, as in R2090. This is an application of the registered theorem at the new second-layer height scale, not a new fourth-power discriminant theorem.

For $k=K$, [R2095, equation (1)](R2095-an-effective-linear-conductor-bound-at-the-first-dyadic-exit.md) already proves, with an effective absolute constant,
$$
             P_k^2\ll D U V_e\log^5(3D U V_e).
$$
Here $P_k$ is the product of the actual highest depths with quotient $k$, $e=m-1$ for its actual first escaping dyadic level, and $V_e$ consists of original poles with denominator valuation of exact two-adic valuation $e$. Its hypotheses do not require small $DU$. In the present integral situation $V_e=1$, while $P_k\ge p^2$. Thus
$$
                     p^4\ll D_K p^u\log^5(3D_Kp^u).
$$
If $D_K\ge p^4$ the common-field assertion of (1) is immediate. Otherwise the logarithm is $O(\log p)$, proving effectively
$$
                    D_K\gg
                    \frac{p^{\,4-1/(2\sqrt2)}}{(\log p)^5}.         \tag{6}
$$
This supplies the claimed effective form, rather than importing the ineffective Brauer–Siegel constant from §3. The original first escaping quotient may be at $4$, $8$, or $16$ throughout. The genuine first layers, varying $D_K$, and inputs with both specified targets of positive rank remain open.
