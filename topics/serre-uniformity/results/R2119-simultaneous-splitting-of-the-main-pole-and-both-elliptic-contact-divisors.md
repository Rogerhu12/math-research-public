# Simultaneous splitting of the main pole and both elliptic contact divisors

**Proved.** Let $(E,p)$ be an actual sufficiently large exceptional pair in the double-zero branch of
[the split pole theorem](R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations.md).
Thus the two Legendre classes and all the ternary ratio classes are trivial modulo $p$-th powers in their respective projective fields. Put
$$
 J=j(E)=A/B,\quad (A,B)=1,\quad B>0,\qquad T=A-1728B,\qquad
 H=h(J),\qquad M_d=\mathbf Q(\mathbf P E[d]).
$$
There is an absolute $c>0$ such that with $\eta=\exp(-c\sqrt{\log p/\log\log p})$, each of the three nonzero integers $A,B,T$ has logarithmic size $H+O(\eta H)$. For each integer $U$ among them one may discard primes of total weight $\sum v_q(U)\log q\ll\eta H$ so that **all remaining primes split completely in the same field $M_p$**. More precisely:

| Divisor | Remaining necessary conditions |
|---|---|
| $B$ | $q\equiv1\bmod 6p$, $6p\mid v_q(B)$, complete splitting also in $M_2 M_3$ |
| $A$ | $q\equiv1\bmod3$, $q^3\equiv1\bmod p$, $3\mid v_q(A)$ |
| $T$ | $q\equiv1\bmod12$, $q\equiv\pm1\bmod p$, $2\mid v_q(T)$ |

For $A$ the two Frobenius permutations at levels two and three are both trivial when $q=1\bmod p$ and both have order three otherwise. For $T$ they are both trivial for the plus sign; for the minus sign they are a transposition and a double transposition respectively. The minus sign for $T$ is impossible in this main set if $p\equiv3\bmod4$. For $A$ only $q=1\bmod p$ is possible if $p\equiv2\bmod3$.

There are also exact local power conditions **before** discarding any mass. At every true pole, both $2$ and $3$ belong to $\mathbf Q_q^{\times p}$. At $q\nmid6p$ dividing $A$ the base $3$ belongs to that group, and at $q\nmid6p$ dividing $T$ the base $2$ does.

## 1. A height test at a marked elliptic point

The size assertions for $A,T$ and the cost of removing any fixed finite set of primes and $p$ follow from
[the fixed CM class polynomial theorem](R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions.md)
for discriminants $-3,-4$. The assertion for $B$ follows from the matched ternary pole estimate. At the remaining good poles of the split pole theorem, Tate theory shows that projective inertia at $p$-level is trivial, and projective Frobenius is unipotent because $q=1\bmod p$. The normalizer has order prime to $p$, so Frobenius is trivial. This proves the first row.

For the other rows use the genus-zero marked curves $X(2),X(3)$. Their invariant maps have ramification index $e=3$ over $0$ and $e=2$ over $1728$, away from characteristics two and three. Suppose a fixed nonconstant product $F$ of the available units takes value one at a marked point over $j_0=0$ or $1728$, and the actual value is $W^p$ in the field of the marks. All functions used below are from fixed finite lists, with $h(W)\ll H/p+1$. At a place $w$ specializing to this point, if $\overline W=1$, then
$$
             v_w(W-1)=v_w(F-1)\ge v_q(J-j_0)/e,\qquad v_w(q)=1. \tag{1}
$$
Here and below $F$ on the right denotes its actual value. To justify nonvanishing of $F-1$, omit a fixed finite set of primes clearing the leading Taylor coefficients and denominators at all the fixed marked points. The first nonzero term dominates for positive parameter valuation. The original point is not the center because it is non-CM. Equation (1) follows from $q\ne p$ and the ramification index. Summing over the finitely many conjugate tests and normalized place weights costs $O(H/p+1)$. A bad relation at one place transports to every conjugate place, allowing the entire finite list. Thus outside this cost we may exclude any specified finite list of such residue relations.

## 2. The equianharmonic fiber

At level three send a cusp to infinity and the other three to $d_a,d_b,d_c$, the cube roots of unity. The remaining fixed point of the three-cycle on these three cusps is $X=0$. These four choices give all the marked points above $j=0$ by the Hesse map. At the actual point consider
$$
          F_c=\frac{(X-d_a)(X-d_b)}{(X-d_c)^2},\qquad
                       W_c^p=F_c .
$$
These are products of normalized cusp ratios with unique roots, as in the split pole theorem. The three functions obtained by varying $c$ have product one. They all equal one at $X=0$. In particular the three residue exponents $\overline W_c=\zeta^{b_c}$ in a common primitive $p$-th root notation sum to zero. Apply (1) to each $F_c$ and each $F_c/F_b$ with $b\ne c$. They are nonconstant by their divisors. Outside the stated cost the three exponents are nonzero and pairwise distinct.

At the center the distinguished cusp is intrinsic: the automorphism group of order three fixes exactly one of the four lines on three-torsion. It specializes compatibly with the marked reduction. The decomposition group therefore preserves the other three labels. Their functions are normalized by their divisors and value one at the distinguished cusp, so Galois permutes the $W_c$ with those labels. Inertia fixes their residues, hence acts trivially. Frobenius permutes the exponents by multiplication by $q$. A transposition would force its fixed exponent to be zero, since a nontrivial transposition requires $q=-1\bmod p$. The possibilities are the identity with $q=1\bmod p$ and a three-cycle with $q$ of order three modulo $p$. Both permutations are even, giving $q=1\bmod3$ by the determinant on the three-lines.

On the binary line put $\lambda_0^2-\lambda_0+1=0$ at the chosen center. The values $\lambda_0,1-\lambda_0$ are sixth roots of unity. The functions $\lambda/\lambda_0$ and $(1-\lambda)/(1-\lambda_0)$ are normalized to one there, with $p$-th roots over $M_2M_3$ since $p$ is prime to six. The center is rational over the local base now that $q=1\bmod3$. Its anharmonic stabilizer is cyclic of order three. On the pair of residue exponents its generator acts by
$$
                         (x,y)\longmapsto(-y,x-y)
$$
using $\lambda\mapsto1/(1-\lambda)$. This matrix has no fixed nonzero vector. By (1) the vector is nonzero outside the stated cost. Thus inertia on the binary lines is trivial, and binary Frobenius has exactly the same order as the ternary one.

## 3. The lemniscatic fiber

At level three label the lines so the order-four automorphism $i$ on the special curve induces the involution $(12)(34)$ projectively. The involution is fixed by the decomposition group, since the two generators of the order-four group have the same projective action. The two ratios
$$
                 F_1=u_3(E,C_1)/u_3(E,C_2),\qquad
                 F_2=u_3(E,C_3)/u_3(E,C_4)
$$
are one at the center by invariance under the automorphism. They have $p$-th roots in $M_3$: on $X_0(3)$ the discriminant unit is a constant times the square of a cusp parameter or its inverse. The functions $F_1,F_2,F_1 F_2,F_1/F_2$ are nonconstant by their cusp divisors. Applying (1), the two residue exponents satisfy
$$
                           x y\ne0,\qquad x\ne\pm y .
$$

The centralizer of $(12)(34)$ in $S_4$ acts as the eight signed permutations on these coordinates. No nonidentity element fixes the vector, so inertia is trivial. Frobenius acts by multiplication by $q$. Reflections have eigenvectors only on the excluded axes or diagonals. The remaining matrices are the identity, minus identity and the two rotations of order four. This cyclic subgroup of order four is precisely the image of the linear centralizer of $i$ on three-torsion: its square involution is the simultaneous sign change, and there are just two order-four signed permutations. In particular Frobenius commutes with $i$ **linearly** on three-torsion, since adjoining scalars does not enlarge that linear centralizer.

In the potentially good special model the conjugation action of a Frobenius lift on this order-four automorphism is $i\mapsto i^q$. This follows also on the tangent line, which distinguishes $i$ and $-i$. Their actions are distinct linearly on three-torsion. Hence $q=1\bmod4$.

On the binary line choose the coordinate with center $\lambda=-1$. The stabilizer acts by $\lambda\mapsto1/\lambda$. The function $-\lambda$ is one at the center and its $p$-th root has nonzero residue exponent by (1). Thus binary inertia is trivial and $q=\pm1\bmod p$ according as Frobenius is trivial or a transposition. This excludes the two ternary rotations of order four. The remaining ternary actions are the identity and $(12)(34)$, respectively. They are even, giving also $q=1\bmod3$.

## 4. From CM splitting to scalar Frobenius at the original prime

At $j=0$ the projective action of geometric inertia on a potentially good model lies in the order-three special automorphism group and is faithful on the binary labels. At $1728$ it lies in the effective order-two group and is faithful on those labels. Hence in both cases projective inertia is trivial on all prime-to-$q$ torsion. Equivalently the curve has good reduction up to quadratic twist. In particular the usual invariant formula on a good model gives $3\mid v_q(J)$ or $2\mid v_q(J-1728)$ respectively.

The congruences just proved give splitting of $q$ in the corresponding CM quadratic field. Therefore an arithmetic Frobenius matrix $F$ at the original $p$-level commutes with the transported special CM generator $g$ **linearly**. Its conjugation action on the automorphism is trivial since $q=1\bmod3$ or $1\bmod4$ as appropriate. Via the smooth prime-to-$q$ torsion identification this is exactly the local position recorded in the fixed CM class polynomial theorem.

If $F$ is nonscalar and belongs to the original nonsplit Cartan, $g$ belongs to its commutative centralizer and has only two possibilities for its prescribed separable characteristic polynomial. If $F$ is outside the Cartan, it has trace zero. For fixed determinant it belongs to one Cartan conjugacy class under the full Cartan: writing it as $z$ times the quadratic involution, conjugacy varies $z$ over one norm fibre. The actual image has bounded projective index in the normalizer, since its intersection with the norm-one torus has order $\gg p$ as used in Section 2 of the fixed CM class polynomial theorem. Thus this gives $O(1)$ actual conjugacy classes up to scalars. For a fixed nonscalar $F$ its centralizer is an étale quadratic algebra and at most two elements of that algebra have the required characteristic polynomial of $g$. The determinant $q\bmod p$ ranges over at most three values in either row. Consequently the nonscalar cases put the actual transported generators in only $O(1)$ actual conjugacy classes.

By the position bound of the fixed CM class polynomial theorem their **total** weight is $O(\eta H)$. This application uses the bound for classes of $g$, without inferring such a bound for classes of $F$ alone. After removing this cost, Frobenius is scalar, giving complete splitting in $M_p$. Its determinant must be a square, excluding $-1$ for $p=3\bmod4$.

## 5. Exact rational power tests

At either auxiliary level $r=2,3$ the vanishing assumptions give equality of all the $[u_C]$ modulo local $p$-th powers over the marked field. At two this follows by the binary cusp divisors on $X(2)$, since the ratio of two pullbacks has divisor three times a cusp difference and its normalized constant is a sign. At three it follows from the ternary cusp parameter. By the product in
[the logarithmic moment identities](R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs.md)
the common value is $12[r]/(r+1)$ in additive notation.

At any true pole the Tate parameter is a $p$-th power in $\mathbf Q_q$: its Kummer action on the projective $p$-module has order prime to $p$, so it dies over the cyclotomic extension of degree prime to $p$ and descends by norm. The canonical line has unit value $r^{12}Q^{r-1}(1+O(Q))$. Since principal units are $p$-divisible at $q\ne p$, its class equals $12[r]$. Equating the two expressions and using $[M_r:\mathbf Q]$ prime to $p$ proves both rational power tests there.

At $q\nmid6p$ over $j=0$ the horizontal ramified three-kernel on the good special model has discriminant unit $(1-\omega)^{12}=3^6$. Over $1728$ the horizontal two-kernel gives $(1+i)^{12}=-2^6$. The kernels lift uniquely, and passing to a good marked field costs degree prime to $p$ (one can take a good model by the usual scaling with a twelfth root and the fixed small torsion fields). Comparing the respective classes $6[3]$ and $6[2]$ with $12[r]/(r+1)$ and descending by norm proves the last two tests.

All three divisors may still have many large completely split prime factors. The theorem controls their splitting behavior, without bounding their total allowed depth.
