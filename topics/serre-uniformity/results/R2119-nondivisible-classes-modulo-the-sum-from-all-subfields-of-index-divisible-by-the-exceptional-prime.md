# Nondivisible classes modulo the sum from all subfields of index divisible by the exceptional prime

Use the good-reduction-up-to-twist hypotheses and the same relative density-one set of fixed receivers $t$ as in [the lower-limit calculation](R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case.md). Put
$$
    \Gamma_m=\operatorname{Gal}(K_m/K_1),\quad a_m=|\Gamma_m|,\qquad
    \mathcal Q_m=\left(\Sha(K_m,J_t)[p]/p\Sha(K_m,J_t)[p^2]\right)_{\mathfrak m_t}
$$
and use its subspace $Q_{t,m}$ of images of the additive finite classes split above $t$. For any family $\mathscr F$ of subfields of $K_m$ set
$$
    d_m(\mathscr F)=
      \dim_{\mathbf F_p}\frac{Q_{t,m}}
      {Q_{t,m}\cap\sum_{F\in\mathscr F}
                   \mathcal Q_m^{\operatorname{Gal}(K_m/F)}} .
$$
The definition uses all fixed classes, so it also bounds from below the dimension retained after removing the sum of the restriction images from the corresponding groups over the subfields. Indeed restriction on Tate–Shafarevich groups respects $p$-divisibility from height two and has invariant image.

**Theorem.** Write $\mathscr F_m$ for all subfields $F$ of $K_m$ with $p\mid[K_m:F]$, including every proper intermediate field over $K_1$. Then
$$
                   \liminf_{m\to\infty}\frac{d_m(\mathscr F_m)}{a_m}
                       \ \ge\ \frac{1-p^{-2}}6-\frac4p .                   \tag{1}
$$
For the family $\mathscr F_{m,2}$ of all subfields whose fixing group contains an elementary abelian subgroup of rank two at $p$ we have
$$
                   \liminf_{m\to\infty}\frac{d_m(\mathscr F_{m,2})}{a_m}
                       \ \ge\ 1-\frac{\binom{p+2}3}{p^3}-\frac4p .         \tag{2}
$$
Finally let $\mathscr L_m$ consist of all the individual fields over $K_{m-1}$ of a cyclic subgroup of order $p^m$ of the original curve, and all their subfields. Then
$$
                   \liminf_{m\to\infty}\frac{d_m(\mathscr L_m)}{a_m}
                         \ \ge\ 1-\frac{(p+1)(3p-1)}{4p^3}-\frac4p .        \tag{3}
$$
The estimates are for simultaneous removal of the whole indicated sum in each case. We will also give a general bound for arbitrary families via their intersections with the last congruence group.

## 1. Testing the classes by a regular module

Set $k_0=\mathbf F_{p^2}$ and $R_m^+=k_0[\Gamma_m]$. The proof of §5 of the lower-limit calculation gives more than the scalar dimension estimate. There is a $\Gamma_m$-equivariant map
$$
                  f_m:k_0\otimes Q_{t,m}\longrightarrow R_m^+
$$
of image dimension at least $(1-4/p-o(1))a_m$. Indeed test the first input of the obstruction $B_{t,m}$ against all left translates of the second row in that proof. These values define a functional on the regular source, identified with $R_m^+$ by the permutation pairing. This map on additive finite split classes factors through $Q_{t,m}$ since any class with image in $p\Sha[p^2]$ lifts at height two, as in §1 of [the splitting calculation](R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs.md). Equivariance is the invariance of the obstruction, and the stated image bound holds already on the first row and its translates by the multiplication rank in that proof. The map **to** the regular module lets us bound all simultaneous annihilators without assuming that passing to a quotient preserves such bounds.

At sufficiently large $m$ write $G=\operatorname{Gal}(K_m/K_{m-1})$, an elementary abelian group of order $p^3$ identified with the trace-zero matrices by the last congruence digit. Write $\mathfrak a$ for its augmentation ideal over $\mathbf F_p$. For each $F$ put $P_F=G\cap\operatorname{Gal}(K_m/F)$. For any family $\mathscr F$ use the ideal
$$
             J=\bigcap_{F\in\mathscr F}
                 \ker\big(\mathbf F_p[G]\longrightarrow\mathbf F_p[G/P_F]\big).
$$
Every fixed class in the defining sum for $d_m$ is killed by $J$. Thus on tensoring with $k_0$ the intersection in the denominator maps into $R_m^+[J]$, the simultaneous annihilator. Its dimension is $a_m\operatorname{codim}(J)/p^3$ by freeness over $k_0[G]$ and the regular pairing, which identifies this annihilator in a regular block with the annihilator of the inverted ideal on the dual. This proves
$$
                  d_m(\mathscr F)\ge
                     (1-4/p-o(1))a_m-\frac{a_m}{p^3}\operatorname{codim}(J)
                                                                            \tag{4}
$$
uniformly in the family.

## 2. The terminal intersections

If $p\mid[K_m:F]$ then $P_F$ is nonzero. A subgroup of order $p$ in $\operatorname{Gal}(K_m/F)$ maps trivially to the prime-to-$p$ residual group. Every element of order $p$ in the principal group is in $G$, by the congruence power rule. Thus for (1) we may use $\mathfrak a^{2p-1}\subset J$, since the group algebra of a quotient of rank at most two has no nonzero term in these degrees. The dimension of $\mathfrak a^{2p-1}$ in the three-variable truncated polynomial ring is $\binom{p+1}3$, by complementing the exponents in the box of side $p$. This gives (1).

For (2) the same order-$p$ observation gives $\dim P_F\ge2$ everywhere, hence $\mathfrak a^p\subset J$ of codimension $\binom{p+2}3$. This proves (2). An index divisible by $p^2$ alone would allow a cyclic fixing group of order $p^2$, whose terminal intersection has rank one.


## 3. All the terminal line fields

For an individual cyclic subgroup reducing to a line $x$ modulo $p$, let $v_x$ represent $x$. The terminal stabilizer is the plane
$$
                        P_x=\ker\ell_x,\qquad
                   \ell_x(A)=\det(v_x,A v_x).
$$
Indeed a last-digit change of its generator preserves the subgroup exactly when its leading difference is proportional to the residual generator. Two such planes always have nonzero intersection, so even the composita of **two** individual line fields over $K_{m-1}$ are included in the family for (1).

For (3) the intersection ideal is exactly the kernel of the map to the direct sum of the group algebras of $G/P_x$ for all $x\in\mathbf P^1(\mathbf F_p)$. Taking subfields adds no further restriction on this ideal. Use coordinates $z_i=\log(g_i)$ for a basis of $G$, truncating the logarithm of $1+(g_i-1)$ after exponent $p-1$. These coordinates again give a truncated polynomial ring since they have invertible linear change at the augmentation ideal. In each cyclic target use the same logarithm coordinate $z$ after choosing a generator. Then $z_i$ maps to $\ell_x(g_i)z$ up to the common choice of normalization for $x$. This follows from $\log((1+T)^a)=a\log(1+T)$ through degree $p-1$, and higher terms die in the target. No logarithmic additivity in the full group algebra is needed.

Thus the rank in degree $j$ for $0\le j<p$ is exactly $\min(2j+1,p+1)$. Indeed in suitable basis the functionals $\ell_x$ have projective coordinates $(X^2,XY,Y^2)$ as $x$ ranges over $[X:Y]$. Degree-$j$ monomials restrict to span all binary forms of degree $2j$. Evaluation at the $p+1$ points has the asserted rank by the root bound below degree $p$ and interpolation by products of linear forms at and above degree $p$. All higher target degrees vanish. Summation gives
$$
                    \operatorname{codim}(J)
                         =\sum_{j=0}^{p-1}\min(2j+1,p+1)
                         =\frac{(p+1)(3p-1)}4 .
$$
Now (4) proves (3).
