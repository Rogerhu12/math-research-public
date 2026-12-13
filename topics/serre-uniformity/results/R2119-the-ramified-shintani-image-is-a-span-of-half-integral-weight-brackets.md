# The ramified Shintani image is a span of half-integral weight brackets

Use $p>37$, $h=(p-1)/2$, $n=p-3$, $\chi=(-1)^h$, $p^*=\chi p$, and $K=\overline{\mathbf F}_p$. Use the weight-$p/2$ level-four plus cusp space $\mathcal B$ over $K$ of [the full plus-space test](R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction.md), and the integral odd symbol convention of [the central symbol theorem](R2119-the-odd-period-obstruction-is-a-ramified-quadratic-central-symbol.md). Set
$$
     G_j=-B_j/(2j)+\sum_{m\ge1}\sigma_{j-1}(m)q^m,\qquad
     \vartheta=\sum_{b\in\mathbf Z}q^{b^2},\qquad
     A_e=[G_{p-1-2e}(4\tau),\vartheta(\tau)]_e ,
                 \quad 1\le e\le (p-5)/2 .
$$
Here $B_j$ is a Bernoulli number. Our bracket for inputs of weights $r,s$ is
$$
 [A,B]_e=\sum_{j=0}^e (-1)^j
        \binom{r+e-1}{e-j}\binom{s+e-1}{j}
                                \Theta^j A\,\Theta^{e-j}B,
                \qquad \Theta=q\,d/dq .
$$
In particular $A_e$ is an integral-at-$p$ cusp form in the weight-$p-1/2$ plus space. This follows from the usual Rankin–Cohen formula applied on the common level, with the theta multiplier on the second factor. One can check modularity by cancellation of the inhomogeneous terms from differentiating the two slash actions. The slash identity for the bracket also gives cuspidality, since in each term at least one derivative annihilates the constant at each cusp. The support at infinity is in $0,1$ modulo four, and the weights $r=p-1-2e$ lie between $4$ and $p-3$. No regularity condition on Bernoulli numerators is needed.

For a weight-$p-1$ odd modular symbol $\lambda$, write $\mathcal R\lambda$ for its $p^*$-th Shintani lift with the common nonzero scalar suppressed, in the cycle-integral convention (9) of [D. Casazza and C. de Vera-Piquero, *p-adic families of d-th Shintani liftings* (2019 preprint), §2.2](https://personal.unizar.es/devera/research/papers/CdVP-padicfamilies.pdf#page=8). In other words the coefficient at $d>0$, $\chi d\equiv0,1\bmod4$, is the sum over all proper classes of integral binary quadratic forms $Q$ of discriminant $pd$ of the odd symbol applied to the oriented path of $Q$ and $Q^{h-1}$, with the genus weight $\omega_{p^*}(Q)$. The path is specified below in the nonsquare case. In the square case one uses the oriented path between the rational roots. The lift is integral and reduces to a map into $\mathcal B$ by the mixed pairing of [the integral central theorem](R2119-a-second-order-obstruction-from-the-integral-ramified-central-symbol.md). Equivalently these statements follow from the adjunction and (9)–(11) in that reference at level one, using that reflection reverses the oriented path and preserves the genus weight. The odd symbol lattice reduces onto the full odd period space by the complementary period criterion.

**Theorem (proved).** Over $K$ one has
$$
                    \boxed{\quad
       \operatorname{im}\mathcal R=\sum_{e=1}^{(p-5)/2}K\,U_p A_e .
                            \quad}                               \tag{1}
$$
Thus this bracket span is Hecke stable. It fills the whole plus space on a residual system if and only if the central symbol generates the dual odd period module on that system, equivalently if and only if the complementary first brackets fill the corresponding system of weight $p+3$ after the square twist. This criterion is valid with generalized eigenspaces. The statement does not assume that these spans are always full.

## 1. A finite formula from oriented Farey edges

Let $\Delta=pd$ be nonsquare, and define
$$
        M_d=\sum_{\substack{a,c>0,\ b\in\mathbf Z\\ b^2+4ac=pd}}
              \omega_{p^*}([a,b,-c])\,(aX^2+bXY-cY^2)^{h-1}.
                                                                    \tag{2}
$$
This is an even period polynomial. To see this write it as the sum over all forms $Q$ of the given discriminant, before quotienting by proper equivalence, of
$$
    \frac{\operatorname{sgn}Q(1,0)-\operatorname{sgn}Q(0,1)}4
                                      \ \omega_{p^*}(Q) Q^{h-1}.
$$
The two opposite crossing directions contribute equally by $Q\mapsto -Q$ since $\omega_{p^*}(-Q)=(-1)^h\omega_{p^*}(Q)$. Only finitely many summands are nonzero. The order-two substitution exchanges the two cusps, and the order-three substitutions telescope their difference over the three cusps in a triangle. Indeed after reindexing by $Q|\gamma$ the signs are evaluated on the inverse images under $\gamma$ of $\infty,0$. This gives both period relations. Evenness follows from $b\mapsto-b$.

Write $\mu=\lambda\{0,\infty\}$, $T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ and let substitutions act on the right. Then
$$
                    3[q^d]\mathcal R\lambda
                              =\mu\big(M_d|(T-T^{-1})\big).         \tag{3}
$$
A global reversal of the cycle convention would reverse the displayed sign only. We give the path argument, so the occurrence of a period pairing in place of direct evaluation is explicit.

For a fixed proper class choose $Q=[a,b,-c]$ with $a,c>0$ by using one of the Farey edges met by its geodesic. Orient the geodesic from $\alpha=(-b-\sqrt\Delta)/(2a)$ to $\beta=(-b+\sqrt\Delta)/(2a)$, and let $\gamma$ generate its stabilizer modulo the center in the direction with attracting endpoint $\beta$. This is the generator with $r-t\alpha>1$ in the notation $\gamma=\left(\begin{smallmatrix}r&s\\t&u\end{smallmatrix}\right)$, since $r-t\alpha=t\beta+u$. The symbol in the cycle formula is $\lambda\{\gamma\infty,\infty\}(Q^{h-1})$.

Index in succession by $i\in\mathbf Z$ the Farey edges crossed. Irrational endpoints ensure the geodesic is not an edge and it meets the edges transversally, one at a time. The stabilizer translates this list with a finite positive period $N$ since the segment from a point to its translate is compact. For each edge there is a unique $g_i\in\mathrm{PSL}_2(\mathbf Z)$ carrying the edge $0,\infty$ to it so that $Q|g_i$ has positive leading coefficient and negative constant coefficient. In fact the values at the two endpoints have opposite signs and the two choices of orientation exchange them. We have $g_{i+N}=\gamma g_i$. The forms $Q|g_i$ for $i$ modulo $N$ give each crossing representative in (2) from this class exactly once, since equality is precisely up to the stabilizer. In the $g_i^{-1}$ coordinate the geodesic runs from a negative to a positive root and crosses the imaginary axis to the right.

Let $m_i$ be the average of the two cusp endpoints of edge $i$ as a formal degree-one divisor, and $v_i$ the vertex shared by edges $i,i+1$. The triangle just entered has third vertex $g_i(1)$ and the one just left has third vertex $g_i(-1)$. Thus
$$
             g_i(1)=2m_{i+1}-v_i,\qquad
             g_i(-1)=2m_{i-1}-v_{i-1}.
$$
The term of the right side of (3) for this edge, omitting the common genus weight, is precisely $\lambda\{g_i(1),g_i(-1)\}(Q^{h-1})$ by path additivity and equivariance. Write $L(z)=\lambda\{z,\infty\}(Q^{h-1})$, extended linearly to formal cusp divisors. On any degree-one divisor $z$ the difference $L(\gamma z)-L(z)$ is the fixed cycle value $L(\gamma\infty)$ by equivariance. On summing the two vertex identities over one period, the terms with $m_i$ therefore give four times this value and those with $v_i$ subtract one copy. This proves (3) by summing all classes with their weights.

## 2. Reduction of the crossing polynomial

For even $i=2e$, $2\le i\le p-5$, one has in $K$
$$
       [X^{n-i}Y^i]M_d
        =\frac{\binom{p-3}{2e}}{4^e\binom{p-5/2}{e}}
                                [q^d]U_p A_e .                     \tag{4}
$$
Indeed if $p\mid b$, then $p\mid ac$ and the reduction of $Q$ is a pure square monomial or zero, contributing nothing to these coefficients. Otherwise $p\nmid ac$ and
$$
       \omega_{p^*}(Q)\,Q^{h-1}
                     =a^{-1}\left(X+\frac b{2a}Y\right)^n
                         \quad\text{modulo }p.
$$
Here the genus weight is $(a/p)$ because the form represents $a$ prime to $p$. For a fixed $b$ put $u=(pd-b^2)/4>0$ integral. The coefficient in question is thus
$$
                    2^{-i}\binom ni
                  \sum_b b^i \sigma_{p-2-i}(u)
$$
by summing over $a\mid u$. In the bracket at $q^{pd}$ each derivative on the first input contributes $4u\equiv-b^2$, cancelling its sign, and each derivative on the second contributes $b^2$. The remaining binomial sum is
$$
     \sum_{j=0}^e \binom{p-2-e}{e-j}\binom{e-1/2}{j}
                                  =\binom{p-5/2}{e}.
$$
This is a unit since $p-5/2\equiv(p-5)/2\bmod p$ and $e\le(p-5)/2$. The first input's constant term cannot occur for nonsquare $pd$. This gives (4).

The omitted endpoints of $M_d$ are opposite by its order-two relation. They give a multiple of the period boundary $X^n-Y^n$. The functional on the right in (3) vanishes on this boundary. More precisely as $\mu$ ranges over odd symbols the functionals in (3) span the full dual of the even period space modulo boundary, by the perfect Haberland pairing of [the complementary period criterion, §2](R2119-the-entire-complementary-bracket-span-and-one-odd-period-functional.md). Indeed if $P$ is the odd polynomial of $\lambda$, then $\mu(F)=\langle P,F\rangle$ for the invariant binomial pairing there, directly by the definition of $P$. Thus every functional in (3) is a linear combination of the internal coefficient evaluations in (4), and each such evaluation is a linear combination of the functionals in (3).

Finally both sides of (1) lie in $\mathcal B$ by (6) of the full plus-space test. Their series are determined by $1\le d<p$, even by the ordinary level-four valence bound in weight $p/2$. For all those indices $pd$ is nonsquare and disallowed indices vanish on both sides. Equations (3)–(4) therefore prove equality of the spaces, without any prescription at the square discriminants in (2).

## 3. The integral and residual comparisons

Use the notation of the integral central theorem. Work on a fixed local factor and choose an identification $W^\vee\simeq\mathbb T$, giving the symmetric pairing $B_I$ of that theorem, with $B_I(b_p,b_p)=Z$. Up to a fixed unit, the dual map of the integral Shintani lift is
$$
                            I\longrightarrow\mathbb T,\qquad
                            i\longmapsto B_I(i,b_p)
$$
by its construction via the adjoint lift. On the characteristic-zero geometric eigenlines $I$ has rank one. Consequently over the whole integral algebra one has
$$
                       B_I(i,b_p)^2=B_I(i,i)\,Z .
$$
This equality follows after splitting in characteristic zero and descends by torsion-freeness. If the image of the Shintani lift is full after reduction, its dual is an isomorphism there by equality of dimensions. Some $B_I(i,b_p)$ is a unit and hence $Z$ is a unit. Conversely if $Z$ is a unit the dual is already onto and hence an isomorphism. This proves the first equivalence following (1).

The central symbol modulo $p$ is $2(-1)^{h-1}L\circ T_p$ by the central symbol theorem, where $T_p$ is invertible. A nonunit $Z$ is equivalent to a nonzero joint eigenvector on which the symbol vanishes, since the odd period module is free of rank one over the Gorenstein algebra. By the complementary period criterion this is exactly failure of the first brackets to fill the corresponding system of weight $p+3$ after twisting the good eigenvalues by the square. This finishes the proof.
