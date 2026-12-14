# R3498 — A prime-to-p cover of the rank-two twist and unit-intersecting cusp loops in its old Jacobian factor in every prescribed angular bin

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-prime-to-p-cover-of-the-rank-two-twist-and-unit-intersecting-cusp-loops-in-its-old-jacobian-factor-in-every-prescribed-angular-bin.md)。以下保留全部证明正文。

# A prime-to-p cover of the rank-two twist and unit-intersecting cusp loops in its old Jacobian factor in every prescribed angular bin

Use $X=X_0(32)$ with origin $\infty$, its weight-two form $k$, and $\chi=(\,\cdot\,/41)$ with primitive twist $f=k\otimes\chi$. The elliptic quadratic twist $X^\chi$ is $2$-isogenous over $\mathbf Q$ to $E_{41}:y^2=x^3-1681x$. Let $Y=X_0(32q)$ at an odd good prime $q\ne7,41$, with degeneracies $d_1(z)=z$ and $d_2(z)=qz$. Take the integral closed loops $Z_y$ of (1) of the [genus-one construction](../notes/2026-12-14-one-integral-closed-cycle-on-the-genus-one-modular-curve-for-the-rank-two-twist-at-41-and-the-two-distinct-hecke-intersection-degrees.md) at the single old residue $1\bmod41$. In that construction $S(Y)=\sum_{v=0}^{39}(-Y)^v$, $S(Y)^3=\sum_m b_mY^m$, and $Z_y$ is the indicated sum of oriented paths with arguments $7^m u/(41q)$.

The sum map $s=d_1+d_2:Y\to X$ descends on quadratic twists to a genuine map over $\mathbf Q$
$$
                      s^\chi:Y^\chi\longrightarrow X^\chi
 \tag{1}
$$
of degree $d=2(q+1+a_q(k))$. On the branch $q$ split in $\mathbf Q(\sqrt{41})$ and split completely on $X[M]$, $M=p^a$ odd, this degree is $8\bmod M$. The map therefore preserves a split copy of the **entire** usual $p$-primary group of the rank-two twist in the twisted source Jacobian. Every finite collection of rational points of $X^\chi$ has genuine preimages simultaneously in one number field of degree prime to $p$.

There is also an independent nonzero intersection inside this very old factor. For every sufficiently large study prime $p$ split in $\mathbf Q(i)$, arbitrary depth $a$, any attainable unit two-point wedge, and any finite list of residues $e_b\in\mathbf Z/M$ with repetitions, there exist distinct positive integer representatives $u_b$, each a prime and one modulo 41, and a positive-density family of marked $q$ on the indicated branch with $j_q(u_b)=e_b$. For all these primes the individual $Z_{u_b}$, where the subscript denotes the new residue modulo $q$, have **the same fixed nonzero symmetrized integral class** $z_0= [Z_{u_b}]+c[Z_{u_b}]\in H_1(X,\mathbf Z)^+$. Here $c$ is complex conjugation. This class can be chosen independently of $p,a$ and the list. The corresponding integral lifts to $Y$, together with the actual quarter-translation, give a pair in the integral old direct factor over $\mathbf Z_p$ whose intersection is a unit. This remains true when every angular bin occurs on the list. The finite list and its representatives are chosen before $q$.

## Twisting and finite fibers

The matrix for $z\mapsto z+1/2$ normalizes both $\Gamma_0(32)$ and $\Gamma_0(32q)$. Indeed in the conjugated matrix the new top-right entry is $b+(d'-a')/2-c'/4$ for an original matrix with entries $a',b,c',d'$, and its bottom-left is unchanged. The involution is defined over $\mathbf Q$ by the $q$-expansion principle at the rational cusp $\infty$, since its action on expansions multiplies coefficient $n$ by $(-1)^n$. On the elliptic $X$ it fixes the origin and is $[-1]$: the form has no even coefficients and hence its differential changes sign. The two involutions commute with both degeneracies, since $(q-1)/2$ is an integer. Twisting by $\mathbf Q(\sqrt{41})/\mathbf Q$ thus gives both maps to $X^\chi$ and proves descent of their sum. Formula (5) of the genus-one construction computes its degree by intersection of the true Hecke correspondence with a translate of the anti-diagonal. The correspondence map from $X_0(32q)$ has generic degree one onto this correspondence: generically distinct cyclic $q$-isogenies have distinct targets, as the underlying elliptic curve has endomorphism ring $\mathbf Z$. The maps are finite and flat between smooth proper curves.

For any rational $P_1,\ldots,P_h$ of $X^\chi$, take the product over $\mathbf Q$ of the finite scheme fibers $(s^\chi)^{-1}P_i$. Its degree is $d^h$, prime to $p$. Some closed point has residue degree prime to $p$, since the scheme degree is the sum of residue degrees weighted by positive local lengths. Its single residue field supplies all the preimages. A nontorsion $P_i$ has only noncuspidal preimages since the degeneracy images of cusps are torsion. The two degeneracies express $P_i$ as a sum of the two associated marked points over this field. On Jacobians $(s^\chi)_*(s^\chi)^*=[d]$. The same equality holds on the usual locally trivial Weil–Châtelet groups by functoriality. Since multiplication by $d$ is invertible on $p$-primary torsion, it yields a split injection from $\Sha(X^\chi/\mathbf Q)[p^\infty]$, which agrees up to the rational degree-two isogeny with that of $E_{41}$. The complementary Jacobian's nonvanishing alone says nothing about this direct factor.

## Integral lifts of each individual loop

For each $m$ set $b=7^m$, choose $u\equiv1\bmod41$, and write $bu=b+41\alpha$ with $\alpha$ read modulo $q$. Lift the base path $\gamma(b/41)=\{\infty,b/41\}$ to the sheet of the Hecke correspondence with standard representative $M_\alpha=\left(\begin{smallmatrix}1&\alpha\\0&q\end{smallmatrix}\right)$. Its first image is the indicated base path and its second is exactly $\gamma(bu/(41q))$, up to the integral translations which preserve the oriented path class. More explicitly write $M_\alpha=\gamma'\operatorname{diag}(q,1)\gamma$ in the usual double coset with $\gamma,\gamma'\in\Gamma_0(32)$ and use the lift $\gamma\{\infty,b/41\}$ to $Y$. Write $(C,D)$ for the bottom row of $\gamma$. Reduction of the kernel line of $M_\alpha$ modulo $q$ gives $D=\alpha C\bmod q$ with $C$ a unit there. The starting cusp therefore has denominator gcd $32$ with $32q$, which is a unique cusp. At the ending cusp the denominator $Cb+41D$ is odd and congruent to $Cbu\bmod q$, a unit. Its class is the unique cusp of denominator gcd one. Thus the two endpoints on $Y$ are independent of $m$ and $y$, and summation with the $b_m$ produces an **integral closed lift** $\widetilde Z_y$.

On absolute homology its first pushforward is the one integral class
$$
                       \sum_m b_m\,\gamma(7^m/41).
$$
In the old character transform at $41$ only the even $\chi$ survives, since $S$ vanishes at the other thirty-nine roots. The class is consequently invariant under $c$. Its real period is proportional to $L(f,1)=0$ by the primitive Gauss formula. Since $X$ has genus one its entire integral class is zero. We have proved for each $y$, before taking any new moment,
$$
              d_{1,*}[\widetilde Z_y]=0,\qquad
              d_{2,*}[\widetilde Z_y]=[Z_y],\qquad
              s_*[\widetilde Z_y]=[Z_y].
 \tag{2}
$$

## A fixed nonzero absolute class with freely assigned indices

First choose a sufficiently large fixed prime $q_0\equiv1\bmod 8\cdot41$ such that some $y_0$ gives a nonzero real period of $Z_{y_0}$. Here is an analytic existence argument. Let $h=S(T_7)^3 k$ with $T_7g(z)=7g(7z)$. At the physical label $1\bmod41$ and $q_0\equiv1\bmod41$, its real symbol at $u/(41q_0)$ is the evaluation at $w/q_0+1/41$, where $w\equiv41^{-1}y\bmod q_0$. Symmetrizing $w$ gives the ordinary even symbol of the fixed cusp form
$$
                     g(z)=\tfrac12(h(z+1/41)+h(z-1/41)).
$$
Its first Fourier coefficient is $\cos(2\pi/41)\ne0$ since $b_0=1$. At all sufficiently large primes $q_0$ some even nonprincipal twist of $g$ has nonzero central value. Indeed the parity-resolved first moment, formula (3) of [the complete two-prime table calculation](../notes/2026-12-14-the-actual-two-prime-cusp-table-and-its-complete-euler-primitive-have-maximal-tensor-rank-at-all-sufficiently-large-secondary-prime-conductors.md), with test integer one tends to this first coefficient. For a fixed cusp form not necessarily new, decompose it into finitely many primitive forms and their degeneracies. A degeneracy at $d>1$ contributes a factor $\psi(d)$ in the twist, whose moment at test integer one has zero limit by the same formula. The finite Fourier formula at the prime conductor now implies there is a nonzero real symbol among the $w$. At least one of the two original physical entries in its symmetrization has nonzero real period. Fix such $y_0$ and let $z_0=[Z_{y_0}]+c[Z_{y_0}]$. This nonzero integral element of a fixed real homology line has just finitely many prime divisors.

For the desired list choose distinct rational primes
$$
 u_b\equiv1\bmod41,\qquad u_b\equiv y_0\bmod q_0,\qquad
                          u_b\equiv2\bmod p
$$
away from the finitely many old primes, by Dirichlet. Exclude $p=q_0$ and the other fixed exceptional primes. Impose on the new conductor $q$ the fixed progression
$$
             q\equiv q_0\pmod{32\cdot41\cdot7^{117}\prod_b u_b}.
 \tag{3}
$$
The integer paths for each $b,m$ at $q_0$ and $q$ have the same relative homology class on $X$. In fact keep the numerator $n=7^m u_b$ and act on $n/(41q_0)$ by $\left(\begin{smallmatrix}1&0\\c'&1\end{smallmatrix}\right)$ with $c'=41(q-q_0)/n$, an integer multiple of $32$. The correction in the path's initial endpoint gives the compact homology class of this parabolic element. It is zero because the parabolic fixes the cusp $0$ and the loop about that cusp contracts after compactification. This proves the claimed equality with $z_0$ at each physical residue. The primes $q$ may be taken larger than every chosen representative, making the labels distinct.

The cyclotomic degree of (3) is prime to every sufficiently large $p$ used in this construction, independently of the length of the list, because $p\nmid u_b-1$ for every $b$. Over $K=\mathbf Q(i)$ the $M$-division field of $E_{41}$ is disjoint from this fixed ray over $K$: it is generated by its inertia groups at the two primes over $p$, while the ray is unramified there. The extra point division over the torsion field is a $p$-group. Thus we can impose the original unit-wedge marking together with (3); the progression already splits $K$ and $\mathbf Q(\sqrt{41})$. At each $u_b$ the original torsion and point-division fields are unramified. The additional ramification in (3) has order prime to $p$, so adjoining the $M$-th root of $u_b$ still yields the full tame $M$-inertia, independently of the other radicands. With a fixed $M$-th root-of-unity marking, Chebotarev therefore realizes $j_q(u_b)=e_b$ simultaneously. This gives the asserted positive density for each finite choice.

Finally $s^!s_*/d$ is a self-adjoint integral $p$-adic projector on homology, with $s^!$ the transfer dual to pullback on cohomology. By (2) the symmetrized lifted physical loop projects to $s^!z_0/d$. The quarter-translation $z\mapsto z+1/4$ normalizes both groups: $16\mid32q$ and $a'\equiv d'\bmod4$ in the normalizer calculation. On $X$ it is multiplication by a primitive fourth root of unity, as the normalized form of the Gaussian CM curve has coefficients supported at $n\equiv1\bmod4$. On $q\equiv1\bmod4$ it commutes with both degeneracies. Hence its translate projects to $s^!([i]z_0)/d$, up to replacing $i$ by $-i$. The intersection of these two projected loops is
$$
                      \frac{z_0\cdot[i]z_0}{d}.
$$
The numerator is a nonzero fixed integer, since the real vector $z_0$ and its quarter-turn are independent on the elliptic torus. Excluding its prime divisors gives a unit intersection inside the specified old direct summand. If integer representatives are preferred, multiply both projected classes by $d$.

The $q$-Atkin–Lehner involution exchanges $d_1,d_2$, so the sum factor lies in its $+1$ part. Even after localization at the original residual system away from $32q$, no $q$-new system contributes on that sign for the primes under consideration: a weight-two $q$-new Steinberg form of trivial nebentype and sign $W_q=+1$ has $U_q=-1$ and residual trace $-(q+1)$ at $q$ upon semisimplification. The original $a_q(k)=q+1=2\bmod p$ is distinct from this for $p>2$. The other $q$-old possibilities come only from the unique form at level $32$ or its divisors. The argument with the explicit projector already proves the unit intersection without requiring this characteristic-zero separation.

The sum in the original quadratic weighting uses every physical numerator. The construction supplies unit-intersecting summand classes even in each prescribed bin; it gives no bound yet on cancellation from the remaining numerators of those bins. In particular the known nonzero intersection above is not asserted for the full angularly weighted sum.
