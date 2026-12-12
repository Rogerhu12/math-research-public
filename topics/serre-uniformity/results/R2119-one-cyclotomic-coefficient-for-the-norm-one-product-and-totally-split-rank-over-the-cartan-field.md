# A single cyclotomic coefficient for the norm-one product over the Cartan field

Let $U_i=U_{5,i}$ be the six-factor product of [the two-coefficient theorem](R2119-the-first-two-coefficients-of-the-norm-one-free-product-recover-the-polarization.md) for profile $i$, in the actual imaginary quadratic field $K$. Let $F=K\mathbf Q(E[2])$. A rational prime splitting completely in $F$ gives two places of $K$ with opposite valuations on every $U_i$.

**Theorem (proved).** There is an absolute $C$ such that for any actual exceptional pair with
$$
                         H=h(j(E))\ge C p^2\log(2p)
$$
and any subfamily of $M\ge p^\nu$ retained profiles, $\nu>0$ fixed, the valuation matrix of the $U_i$ **over $K$**, taking one place over each $q>7$, $q\ne p$, splitting completely in $F$, has rank at least $M p^{-o(1)}$. In particular these products alone give a matching of that size. This includes integral $j$ and unrestricted pole sets. A separate lower bound on either the archimedean or the finite share of $H$ is unnecessary.

## 1. A choice with no shared odd norms

For one of the odd norms $b=B(v_i)$ in the binary superbase, the number of possible profiles is $p^{o(1)}$. Indeed $b<p$ is represented primitively. Complete the primitive vector to a basis and write the other mixed entry $c$ modulo $b$ by shearing. Then $c^2\equiv-2p\bmod b$, with $b$ odd and prime to $p$, and the determinant determines the second diagonal. There are at most $2^{\omega(b)}$ residues. Thus greedy selection gives a subfamily of $m\ge M p^{-o(1)}$ profiles with disjoint pairs of odd norms. The norms within each pair are distinct by (3) of the two-coefficient theorem and the nonvanishing of $y_1\pm y_2$. We have $m\le p$.

Fix $\zeta=\zeta_p$ and let $X_i,Y_i$ be the two signed roots in (4) there computed with $\gamma=1$. They depend just on the chosen original bases, operator normalization and profiles. At any true pole the actual pair is obtained from this list by a **common** automorphism $\sigma$ of $\mathbf Q(\zeta)$, given by the lower-left entry of the single original operator in the local Tate basis. Indeed which zeroth bit occurs for a given third bit is determined by the change from the fixed multiplicity basis to the period basis. The two angular patterns in that calculation are always $(0,0,1),(1,1,0)$ independently of the nonzero angular label $t$. The same applies at infinity in a small-nome chart. Fix the same swap-compatible labeling at all places as in the definition of the products.

For any nonzero integer vector $b=(b_i)$ with $\max|b_i|\le B$, $B\ge1$, define
$$
           c_b=\sum_i b_i(X_i-X_i^{-1}+Y_i-Y_i^{-1})
                           \in\mathbf Z[\zeta].
$$
The roots occurring here are all different by disjointness of norms. Their only possible rational relation among all $p$-th roots is a multiple of $1+\zeta+\cdots+\zeta^{p-1}=0$. The coefficient of $1$ here is zero. Consequently
$$
            c_b\ne0,\qquad 1\le |N c_b|\le(4mB)^{p-1}.             \tag{1}
$$

## 2. Simultaneous separation

Suppose in addition that
$$
                         \prod_i (X_iY_i)^{8b_i}=1.                \tag{2}
$$
Write $U(b)=\prod_i U_i^{b_i}$. We claim
$$
        H\ge C_0p^2\log(2mpB)\quad\Longrightarrow\quad
                           h(U(b))\gg H/p                          \tag{3}
$$
for a sufficiently large absolute $C_0$.

At each true pole with $d=h_q/p$ the expansion in §2 of the two-coefficient theorem gives
$$
                  U(b)=1+16T\sigma(c_b)\pmod{v_q\ge3d/2}.
$$
In fact after the two heads of the short series all further relative valuations are at least $3d/2$, and the long terms have still larger valuation. Taking integral powers, including negative ones, preserves this precision. If $U(b)=1$, then $v_q(\sigma(c_b))\ge d/2$. The norm in (1) includes that local factor, since all conjugates are integral. Thus
$$
       H_{\rm fin}=\sum_{\text{poles }q}h_q\log q
                 \le 2p\log|N c_b|\le 2p^2\log(4mB).
$$
In particular if $H_{\rm fin}\ge H/2$ and $C_0$ is large, $U(b)\ne1$. Now $v_q(U(b)-1)\ge d$ at every such pole (over every place of $K$), giving $h(U(b))\ge H_{\rm fin}/p-\log 2$ by the height of the reciprocal difference.

If $H_\infty=\log^+|j(E)|\ge H/2$, let $L=p^{-1}\log|Q|^{-1}=(H_\infty+O(1))/p$ at an archimedean embedding. The same calculation gives
$$
                  U(b)=1+16T\sigma(c_b)+O((mB)^2 e^{-3L/2}),
                       \qquad |T|=e^{-L}.
$$
Indeed for an individual ratio the omitted terms are $O(e^{-3L/2})$ relative to the leading orbit, by the half-integer gaps there and the Gaussian tail with integral positive quadratic lengths. For instance, in each fixed $i,j$ summation slot of the theta series the short square sum is a translate of twice a square plus $i^2/2$. Its bounded number of minimal terms and all subsequent tails are uniformly summable for $L\ge1$. The remaining long sums have a gap at least $\min(n,l_1,l_2)$ outside their minimizing orbits, growing quadratically outside a fixed box, as in [the individual theta estimates](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md). For the marks having both indices different from $t$, the ratios differ from 1 by $O(e^{-3L/2})$ directly from the odd-$i$ gap of [the swapped-ratio proof](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md). Expanding the product costs the stated error since $m B e^{-L}\ll1$. The product formula in (1) gives $|\sigma(c_b)|\ge(4mB)^{-(p-2)}$. Thus for large $C_0$ the difference from 1 is nonzero and at most $\exp(-L/2)$ in absolute value. Taking its reciprocal height over the quadratic field gives (3).

## 3. Removing every prime which is not completely split

Keep for now the coordinates above $2,3,5,7$. Elsewhere the total absolute logarithmic valuation of an individual $U_i$ at primes not completely split in $F$ is
$$
                             O(\sqrt p\log(2p)).                   \tag{4}
$$
Indeed $U_i$ has norm one, so such contributions must split in $K$, excluding $p$ and all supersingular products with unequal swapped valuations by [the positive-sign exclusion](R2119-no-positive-sign-supersingular-product-supports-a-swapped-free-ratio.md). True poles are units and a free mark on an indecomposable fibre would force complete splitting. At an ordinary prime in question [the ordinary formula](R2119-exact-ordinary-swapped-valuation-away-from-complete-splitting.md) bounds the contribution by an absolute multiple of $v_q(L_0/2)\log q$ for a positive even represented integer $L_0\le2p$. The total over all $q$ is thus bounded by a constant times the sum of $\log L_0$ over the $O(\sqrt p)$ possible represented integers, by the reduced-basis count of [the full-height theorem](R2119-nearly-full-height-for-every-distinct-row-and-column-quotient-even-at-linear-height.md). This proves (4).

Take $B=\max(2,\lfloor(H/(p^2\log(2p)))^{1/3}\rfloor)$. For $C$ large the hypothesis of (3) holds, since $\log(2mpB)\ll\log(2p)+\log(2+H/(p^2\log(2p)))$. Of the digit vectors with entries in $\{0,\ldots,B\}$ at least $(B+1)^m/p$ have the same product of the heads in (2). Every nonzero difference thus satisfies (3). Their logarithmic vectors have norm bounded by $O(mBH)$ in the weighted $\ell^1$ norm by the individual height upper bounds in [the pairwise height theorem](R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md). On the discarded places each difference costs at most $O(mB\sqrt p\log(2p))$ by (4). Here one can and does take $m\ll\sqrt p\log(2p)$ by the binary class-number upper bound. To avoid a logarithmic loss at the threshold, first thin to $m\le\lfloor\sqrt p\rfloor$ if necessary, retaining $M p^{-o(1)}$ choices by the full family's size. Thus the discarded cost is an arbitrarily small fraction of $H/p$ by enlarging $C$. Archimedean logarithms vanish since the elements have norm one in an imaginary quadratic field.

In the remaining real span of dimension $k$, balls of radius a small fixed multiple of $H/p$ about the digit vectors are disjoint. Comparing volumes gives
$$
              (B+1)^m/p\le(1+C' mBp)^k,\qquad
                  k\gg m\frac{\log(B+1)}{\log(2mpB)}.
$$
Removing the bounded number of coordinates over the four small primes and retaining one of two opposite coordinates at each split prime gives the stated rank, by $m\ge M p^{-o(1)}$ and $M\ge p^\nu$. Rational and real ranks agree for the valuation matrix, since the logarithms differ from integral entries by row scalings. A nonzero determinant term in a maximal minor gives the matching.
