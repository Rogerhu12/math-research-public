# R2541 — A natural boundary at the critical radius from finite ordinary tests of increasing length

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-natural-boundary-at-the-critical-radius-from-finite-ordinary-tests-of-increasing-length.md)。以下保留全部证明正文。

# A natural boundary at the critical radius from finite ordinary tests of increasing length

Use $E_1:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, $X=w^6=x^{-3}$, $x=\wp(z)$ and $U=(\sigma/w)^{90}$ as in [the integral jet lattices](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md). Write $C=s_{225}$, the original section. For split primes outside fixed exceptions let $\mathcal M_{p,N}$ be the first lattice there, with the actual old Euler factor. Over $K$ impose this rational lattice at the two places over $p$, on the coefficients of $f$ in $A=Uf(X)$.

**Theorem.** There exist positive finite multiples $J_p$ of six, one at each such split $p$, with the following property. Suppose $f\in X\mathcal O[[X]]$, $A$ is holomorphic on the open unit disk in the additive variable $z$, and at all but finitely many split primes $f$ satisfies the first condition just through $J_p$. Then either $A\in K C$ or the circle $|z|=1$ is a natural boundary of $A$. The same lengths work for all inputs, with arbitrary further finite deletions. They can be increased separately by any amounts. The dichotomy applies also to every finite $K$-linear combination of these inputs.

In particular, no prior uniform bound for the algebraic degree or for the length of an arc of continuation is required. This strengthens the [radius strictly greater than one criterion](../notes/2026-12-11-the-unit-radius-threshold-for-short-physical-jets-and-one-fixed-connected-trace-on-algebraic-branches.md) in the infinite series setting and uses a different choice of ordinary tests.

## Passing through any single arc forces algebraicity

Suppose there is a continuation through a point of the circle. There is a simply connected bounded open set containing the unit disk strictly on which $A$ is holomorphic: take the union with a sufficiently small disk at that point. Let $\phi$ be a Riemann map of the unit disk onto this set fixing zero, with positive derivative there. Then $\phi'(0)>1$ by Schwarz's lemma on the inverse and its equality case. Shrinking the source by a factor less than one yields a holomorphic substitution $z=\beta(t)$ on a neighborhood of $|t|\le1$, $\beta(0)=0$, $\beta'(0)=R>1$, with compact image in the continuation domain.

The coefficients of $f$ in $X$ have modulus at most $\exp(O_A(i+1))$ in degree $i$. Indeed invert $w$ and divide by $U$ near zero, using the sixfold symmetry. Fix integers $B,k$ to be chosen in that order, and for large $L$ put $J=\lceil BL/k\rceil$. There is a nonzero polynomial $P\in\mathcal O[X,Y]$ of bidegree at most $(J,k)$ for which $P(X,f)$ vanishes through degree $L-1$ and
$$
                   \log\|P\|_\infty
                      \le \frac{c_A L+O_{B,k,A}(\log L)}{B-1}+O(1).             \tag{1}
$$
Here $c_A$ is independent of $B,k$. For a fixed small circle in the $X$ disk the first $L$ coefficients of each $X^j f^h$ are bounded by $\exp(c_A L+O_A(k))$ by Cauchy. Use a box of side $H$ in each of the two integral basis coordinates of every unknown. There are at least $BL$ unknowns and the $L$ outputs lie in boxes of side $O((J+1)(k+1)H\exp(c_A L+O_A(k)))$ in each coordinate. Pigeonholing and taking the difference gives (1).

Put $A_0=x\sigma^2$, so $X=\sigma^6/A_0^3$ and $U=A_0^{45}$. The function
$$
          A_0^{3J} U^k P(X,A/U)
$$
has an expansion without denominators in $A_0,\sigma,U,A$ and is holomorphic throughout the continuation domain. If the first nonzero coefficient of $P(X,f)$ has index $i\ge L$, this function after substitution has initial coefficient $a R^{6i}$ in degree $6i$, with $0\ne a\in\mathcal O$. In particular its modulus is at least $R^{6L}$. The supremum on $|t|=1$ has logarithm at most
$$
            \log\|P\|_\infty+c'_A J+O_{B,k,A}(\log L),
$$
where $c'_A$ also allows the fixed substitution and does not depend on $B,k$. Choose $B$ large and then $k$ large so the coefficient of $L$ in this upper bound is strictly smaller than $6\log R$. This contradicts Cauchy's estimate. Thus $P(X,f)=0$ as a formal series. The argument uses a leading algebraic integer in the imaginary quadratic lattice, even though the substitution need not have arithmetic coefficients.

## Choosing finite test lengths before the input

Take any enumeration of all nonzero polynomials over $K$ in two variables of positive $Y$-degree. For each split $p$ consider the first $p$ polynomials, and all their formal roots $f\in X\mathcal O[[X]]$. This is a finite set, since the equations are over $K((X))$. For each root which fails the first condition at **some** depth at either of the two places, take the first failing multiple of six. Let $J_p$ be the maximum of these finite lengths and $6p$. This is an existence prescription and does not assert an effective upper bound. The definition uses the first lattice alone, with no second conditions or usual primary orders.

An algebraic input passing the tests in the theorem therefore satisfies the full first conditions at both places of every sufficiently large split prime. Write $f=f_0+\omega f_1$ with $\mathcal O=\mathbf Z[\omega]$. At any split prime in range the two embeddings of $1,\omega$ form an invertible matrix over $\mathbf Z_p$. It follows that $f_0,f_1$ pass the full rational first conditions. Both are algebraic over $\mathbf Q(X)$, by taking the coefficient conjugate of the polynomial relation and forming the two linear combinations.

## The exact connected trace

For clarity we give the passage from algebraicity to the original line. For either nonzero $f_i$ take its absolutely irreducible equation $H$ over $\overline{\mathbf Q}(X)$ after clearing denominators and let $k_0$ be its degree in the unknown. Choose a good split $p>k_0$ satisfying all first conditions. By compactness, or by taking all moments of the fixed Amice series, the actual measure after the Euler subtraction is supported on units. More explicitly, its series agrees through each finite order with that of a unit measure by binomial interpolation and sixth-root averaging. Restriction to $p\mathbf Z_p$ is zero, since the averaging substitutions by $p$th roots converge on the connected disk and the agreement tends to infinite order. The connected trace identity of the radius criterion follows exactly. The integral series $f_i$ gives analytic roots on the connected disk for every translated argument of that identity. All satisfy the same $H$, as the unshifted series satisfies the polynomial there. Hence the identity holds for roots in a common algebraic function field, by taking their germs over the field of rational functions of $E_1$.

By the one-connected-trace argument of the radius criterion all these branches are holomorphic on unramified covers. Its hypotheses are precisely the common equation, $p>k_0$, and the identity of transported sections, which permits different branches in the different terms. Pullback to the complex uniformization gives an entire additive section with the given Taylor expansion. Now the same radius criterion at any radius greater than one, or the [integral exponential gap](../notes/2026-12-11-an-exponential-gap-for-all-integral-jets-and-the-exact-real-distance-of-every-simultaneous-character.md), forces each $f_i$ to be a rational multiple of the original polynomial. Indeed the resulting entire sections have uniformly bounded truncated norms on each fixed smaller disk, and the requisite finite split conditions can be taken outside the exceptions. This proves the dichotomy.

For a finite linear combination first clear fixed denominators and discard the finitely many exceptional primes for its summands. The lattice conditions add at the common lengths, and the proof applies unchanged. The theorem distinguishes any continuation from a natural boundary. It does not assert that the original polynomial fails a second condition at infinitely many primes.
