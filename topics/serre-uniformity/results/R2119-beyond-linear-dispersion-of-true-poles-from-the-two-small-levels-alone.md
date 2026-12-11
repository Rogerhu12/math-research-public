# Beyond linear dispersion of the true poles from the two small levels alone

Let $(E,p)$ be an actual non-CM exceptional pair with $p$ sufficiently large and
$$
           J=j(E)=A/B,\quad (A,B)=1,\quad B>0,\quad H=h(J).
$$
Assume the two Legendre classes and all ternary ratio classes vanish over their respective projective division fields, as in [the split pole theorem](R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations.md). For **every** true denominator prime $q$ put $n_q=-v_q J$. Then, with absolute constants,
$$
             \boxed{\displaystyle n_q\log q\ll H/p,\qquad
                                  H\gg p^2\log p .}              \tag{1}
$$
There is a stronger main-mass estimate. For every fixed $0<\delta<1/4$ (even $0<\delta<1/3$ if $p\equiv2\bmod3$), apart from poles of **total** weight $O(H/p)$ one has
$$
                     n_q\log q\ll_\delta H/p^{1+\delta}.       \tag{2}
$$
In particular there are $\gg_\delta p^{1+\delta}$ distinct primes splitting completely in the actual binary, ternary and Cartan quadratic fields, with $q\equiv1\bmod6p$, $6p\mid n_q$, and
$$
                              H\gg_\delta p^{2+\delta}\log p .
$$
There is no extra undetected auxiliary level hypothesis. Constants are uniform in the original point.

## 1. Three fixed functions and a lower bound for H

Use the field $F=\mathbf Q(E[2],\mathbf P E[3])$ of degree at most $144$. Every pole is at $q\equiv\pm1\bmod p$ and has $p\mid n_q$ by the Tate curve argument. By the split pole theorem, their total weight is $(1-o(1))H$ and each has weight $O(Hp^{-2/3})$. Already this gives
$$
                         H\gg p^{5/3}\log p                      \tag{3}
$$
since there are $\gg p^{2/3}$ poles. In particular the branch is nonintegral.

Fix a pole and a place over it. Order the labels to have $\lambda$ near zero on the Legendre line and $X$ near infinity in the Hesse coordinate of [the ternary cross-ratio theorem](R2119-ternary-cross-ratios-detect-every-integral-original-point.md), §§1–2. Write $\omega$ for a primitive cube root of unity. Use the functions
$$
           f_i=(X-\omega^i)/(X-1)\quad(i=1,2),\qquad
           f_3=1-\lambda .
$$
All evaluate to $p$-th powers in $F$ by the cited normalization and the hypotheses. Let $\delta_i$ be the unique roots there. They have heights $O(H/p)$ and at the chosen place reduce to $p$-th roots of unity. Write the residue exponents as $\theta\in\mathbf F_p^3$ using a common generator in the algebraic closure. Put
$$
       \Lambda=\{a\in\mathbf Z^3:\theta\cdot a=0\bmod p\},\qquad
                 F_a=\prod_i\delta_i^{a_i}.
$$

We will use an independent height test at places above **all** poles. At each such pole $l$, record the rows $(v(f_i)/n_l)_{i=1}^3$ for the places of $F$ above it, with $v(l)=1$. There is an absolute $c_0>0$ such that for every real vector $v_0$ some row $w$ satisfies
$$
                         w\cdot v_0\ge c_0\|v_0\|_\infty .        \tag{4}
$$
Indeed these rows are a joint Galois orbit of cusp valuation functionals on the binary and ternary augmentation spaces, restricted to the three cusp divisors of the $f_i$, with the fixed widths two and three. At any pole the root coordinate vanishing at the selected cusp has valuation $n_l$ divided by its width, and coordinates of the other cusps are units after taking the appropriate ratios. Both actions are transitive by [the prime-level transitivity theorem](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md). Hence the projections of the full orbit span the individual dual augmentations, since all centered coordinate rows occur. These rational representations have no common simple constituent: the binary augmentation is irreducible of dimension two for $C_3$ or $S_3$. The ternary action, transitive on four letters and containing a transposition by complex conjugation, is either $S_4$ with irreducible augmentation of dimension three, or a two-group, which cannot realize the binary image. Thus the span upstairs is the direct sum. The three selected divisors are independent there. The row average is zero and there are only finitely many possible orbit patterns. This proves (4) by compactness. In particular a nonconstant exponent vector cannot give an identically trivial value at this original point.

If $\theta_3=0$ or both first entries are zero, a corresponding individual $\delta_i-1$ has valuation at least $n_q/3$ and height $O(H/p)$, giving (1)'s first bound at once. Even their total weight is $O(H/p)$: transport the labels to each place over such a prime and sum the positive valuations of the bounded list of nonzero functions $\delta_i-1$ using the product formula. From now on assume $\theta_3\ne0$ and $(\theta_1,\theta_2)\ne(0,0)$.

## 2. The two Taylor rows and the exponent lattice

Use a local parameter $T$ with $X^{-1}=T^2$. The formulas for $J$ give
$$
  \frac1J=\frac{T^6(1-T^6)^3}{27(1+8T^6)^3}
            =\frac{\lambda^2(1-\lambda)^2}{256(1-\lambda+\lambda^2)^3},
        \qquad \lambda=bT^3+O(T^6),\quad b=\pm16/\sqrt{27}.
$$
Choose the sign for the given embedding, allowing a square root in the local algebraic closure. At the actual point $v(T)=n_q/6$. The series $\lambda/T^3$ is determined by the implicit equation with invertible derivative after inverting six. All coefficients lie in the fixed field $\mathbf Q(\omega,\sqrt3)$. At the center use
$$
                 \mathcal F_a=\prod_i f_i(T)^{a_i/p},\qquad
                 \mathcal F_a(0)=1,\qquad
                 \ell(a)=(1-\omega)a_1+(1-\omega^2)a_2 .
$$
Here $a=(a_1,a_2,a_3)$ is integral. The first terms of $\sum a_i\log f_i$ are
$$
                  \ell(a)T^2-b a_3 T^3+D(a)T^4+O(T^5),
$$
with $D$ a fixed linear form. We call the reduction of $\ell(a)$ at a chosen prime over $p$ its color. Choose a prime where the row $(1-\omega,1-\omega^2)$ is independent of $(\theta_1,\theta_2)$ over the residue field. This is possible because the two conjugate rows are independent away from three. On the plane $\theta^\perp$ the pair $(\ell,a_3)$ then has rank two.

Fix $\delta$ in the range stated, and choose the following scales, rounding down:
$$
 \begin{array}{c|c|c}
     &L&K\\ \hline
  \text{general}&p^{1/2+\delta}&L p^\delta\\
  p\equiv2\bmod3&p^{(1+\delta)/2}&L p^\delta .
 \end{array}
$$
In the second row we permit the larger range of $\delta$. In both cases $K=o(p)$ and $L=o(p)$. Put $\mathcal A=\Lambda\cap[-L,L]^3$. Pigeonholing the residues of $[0,L]^3$ and taking differences from one vector in a largest fiber gives $|\mathcal A|\gg L^3/p$. Let $m$ be its number of distinct colors.

We shall produce **a set of exponents in $\Lambda$ of norm $O(L)$** such that for $k\asymp K$ the Taylor matrix with those columns and rows
$$
                         0,2,3,\ldots,2k+1                       \tag{5}
$$
has full row rank in characteristic zero. The same assertion holds after any common translation in $\Lambda$: this multiplies all the series by one unit series without a linear term, an invertible triangular operation on (5).

## 3. Many distinct colors

If $m\gg K$, take $k$ a sufficiently small fixed multiple of $K$ with $2k+1<m$. Choose $d,e\in\mathcal A$ with $\ell(d)e_3-\ell(e)d_3\ne0$ modulo the chosen prime. Indeed placement in a single line of the reduced pair would force the vectors into a one-dimensional subspace modulo $p$ over the residue field, by the rank-two condition. This would give at most $2L+1$ integral vectors of the box, by fixing one nonzero coordinate of a generator of the line. Yet $|\mathcal A|/L\gg L^2/p\to\infty$.

Take columns $\mathcal A+\{0,d,e\}$. For $1\le j\le k$ multiply row $2j$ by $p^j j!$ and row $2j+1$ by $p^j(j-1)!$. Expanding the exponential gives integral scaled rows at the chosen prime with reductions
$$
                            \ell(a)^j,\qquad -b a_3\ell(a)^{j-1}.
$$
All logarithm and exponential denominators through degree $2k+1$ are units at $p$, and terms using fewer than $j$ factors disappear.

A dependence would give $P(\ell(a))+a_3 Q(\ell(a))=0$ on all columns, with $\deg P\le k,\deg Q\le k-1$. If $Q=0$ there are more than $k$ distinct colors. Otherwise $R=-P/Q$ satisfies
$$
                R(x+\ell(d))=R(x)+d_3,\qquad
                R(x+\ell(e))=R(x)+e_3 .
$$
After cross multiplication the differences vanish at all the colors of $\mathcal A$ using the equations at $a,a+d,a+e$, even at zeros of $Q$. Their degrees are at most $2k$. A shift with zero color and nonzero third entry already gives a contradiction. For a nonzero shift subtract the linear function of the corresponding slope. The remaining rational function has degree at most $k<p$ and is translation-invariant, hence constant by the orbit of a generic point. This contradicts the independence of the two shifts. This proves (5) in this case.

If $p\equiv2\bmod3$, the colors on $\mathcal A$ are distinct since $1-\omega,1-\omega^2$ are independent over $\mathbf F_p$ in the quadratic residue field, and $\theta_3\ne0$ determines the last coordinate. The second scale then gives $m\gg L^3/p=K$ up to rounding, completing this case.

## 4. When colors repeat

Use the first scale. Let
$$
                     \Gamma=\{h\in\Lambda:\ell(h)=0\bmod\mathfrak p\}.
$$
Its first Euclidean minimum is $\gg\sqrt p$ by the norm
$3(h_1^2+h_1h_2+h_2^2)$ if the first two coordinates are not both zero, and by $\theta_3\ne0$ otherwise. Its reduction is contained in a line, so the first two successive minima $\lambda_1,\lambda_2$ have product $\gg p$ and the determinant is at least $p^2$. Equal-color differences from the box belong to this lattice. Consequently
$$
 \frac{L^3}{p m}\ll
       \#(\Gamma\cap[-2L,2L]^3)
     \ll 1+\frac{L}{\sqrt p}+\frac{L^2}{\lambda_1\lambda_2}
                               +\frac{L^3}{p^2}.                  \tag{6}
$$
For the upper estimate take the span of the points in the doubled box. In its dimension $j$ the lattice intersection has determinant comparable to the product of its first $j$ minima by Minkowski's second theorem. A parallelepiped of $j$ independent vectors in the box has diameter $O(L)$ and bounds the covering radius, so counting fundamental Voronoi regions gives the estimate, including dimension zero.

If any term except the third dominates, $m\gg \min(L^2/\sqrt p,p)\gg K$. Thus we may assume $m<c_1 K$ for a sufficiently small absolute $c_1$ and the third term dominates. Choose independent $h_1,h_2$ attaining the first two minima. Put $R_0=\lambda_1\lambda_2/p$. Then
$$
        1\ll R_0\ll m/L\ll p^\delta,\quad
             \lambda_2\ll\sqrt p R_0,\quad h_1\times h_2=p u,
                          \quad 0<\|u\|\ll R_0 .                 \tag{7}
$$
Here $u$ is an integral vector, a unit vector in the sense of being nonzero modulo $p$. Thus for the two-row matrix $N$ of the $h_i$, the smallest valuation of a maximal minor is one. Over the unramified coefficient DVR the Smith entries have valuations zero and one. In particular a column $v$ with $Nv=0\bmod p^2$ reduces to a multiple of $u$: in Smith coordinates its first two entries vanish modulo $p$, and $u$ spans the exact kernel over the DVR.

Write $z_i=(h_i)_3$ and $A_i=\ell(h_i)/p$. At least one $z_i$ is nonzero modulo $p$, since otherwise the independence of the first two rows defining $\Gamma$ on the first two coordinates would make both vectors zero modulo $p$, contrary to (7). The pair $(A_1,A_2)$ is **not** proportional to $(z_1,z_2)$ modulo the chosen prime. Otherwise a lift $\gamma$ of the proportionality constant would give
$$
                 N(1-\omega,1-\omega^2,-p\gamma)^{\rm tr}
                                                       =0\bmod p^2 .
$$
This would make $(1-\omega,1-\omega^2,0)$ proportional to $u$ on reduction. Some two-coordinate minor of these vectors is nonzero in characteristic zero by rational independence of the first two entries. Its norm is $O(R_0^2)=o(p)$, a contradiction. In contrast $(D(h_1),D(h_2))$ is proportional to $(z_1,z_2)$ on reduction because both $h_i$ reduce into one line.

Work with series truncated through $2k+1<p$ for $k\asymp K$ to be chosen. Set $\pi^2=p$, $T=\pi x$. The logarithm gives
$$
 \log\mathcal F_{h_i}(\pi x)=
       -\pi b z_i x^3+p(A_i x^2+D(h_i)x^4)+O(\pi^3)
$$
coefficientwise. For $G_i=(\mathcal F_{h_i}-\mathcal F_{-h_i})/2$ the same expansion holds, since the even powers in the exponential cancel. Thus scalar multiples of $G_i/\pi$ for a nonzero $z_i$ and of $(z_2G_1-z_1G_2)/p$ give integral series $Y,Z$ reducing respectively to $x^3,x^2$. For an arbitrary column $\mathcal F_a(\pi x)$ reduction is the truncated $\exp(\ell(a)x^2)$.

Choose one $a$ per color and put $J_0=\lceil K/m\rceil$, $k=mJ_0-1$. Then $k\asymp K$. Use the products
$$
        \mathcal F_a Z^j,\quad \mathcal F_a Y Z^j,\qquad 0\le j<J_0.
$$
All are linear combinations of the original monomials with exponent norm $O(L)$: each exponent belongs to $\Lambda$ and the cost of the shifts is $O((J_0+1)\lambda_2)=O(L)$ by (7). On the even rows of (5) the first family reduces to the coefficient matrix for $u'^j\exp(\ell(a)u')$, $u'=x^2$, in degrees $0,\ldots,k$. This matrix is invertible. Scaling rows by factorials gives the transpose of the derivative evaluation map on polynomials of degree at most $k$ at $m$ distinct nodes to orders $0,\ldots,J_0-1$. The kernel is divisible by the product of the corresponding powers of the linear factors, of degree $k+1$. On the odd rows the second family gives the same matrix missing its last row, after removing $x^3$, and the opposite parities vanish. Thus (5) has full row rank. The coefficients used in this reduction argument need no global height bound: the conclusion is the rank of the original monomial matrix in characteristic zero.

## 5. Keeping the auxiliary value nonzero

We prove (2) whenever
$$
                           K^2\log p=o(LH/p).                    \tag{7a}
$$
Choose a nonzero $h\in\mathcal A$ and multiply it by an integer so its norm is between $L$ and $2L$. Let $h'$ be the resulting vector and translate the entire constructed set of exponents by $N h'$ with $N$ a sufficiently large **absolute** integer. All exponents remain of size $O(L)$. By (4), at every true pole $l$ there is a place above it where all the translated exponents satisfy
$$
                             v(F_a)\ge L n_l/p.                  \tag{8}
$$
Indeed choose the row for $h'$ first, then absorb the unshifted $O(L)$ errors by $N$. We need just one such place for each $l$ and the choices may depend on $l$.

The translated matrix has full row rank by (5). Select a nonsingular square minor and use it to solve for coefficients $c_a$ on its columns such that
$$
                   1+\sum c_a\mathcal F_a(T)=O(T^{2k+2}).
$$
There is no linear term in any column. These coefficients lie in the fixed coefficient field and satisfy
$$
                           h(1:(c_a)_a)\ll k^2\log p .           \tag{9}
$$
Here are details of the simultaneous height estimate. The fixed algebraic series $f_i-1$ have coefficients of index $j$ bounded by $C^j$ at all archimedean embeddings after increasing $C$, by convergence near zero. Denominators divide $C_1^j$ for a fixed integer $C_1$ by the algebraic power series denominator theorem, or directly by substituting the implicit variable $\lambda/T^3$ into its polynomial with nonzero derivative at the origin and rescaling variable and argument by fixed denominators. More explicitly after clearing constants write the implicit equation in the increment $y$ as $a y+\sum b_{uv}T^u y^v=0$ with integral coefficients, no further linear $y$ or constant term and $a\ne0$. Substituting $y=a z$, $T=a^2 x$ and dividing by $a^2$ gives an integral recursion. Enlarge the denominator integer to include the norms of the finitely many scaling constants. In row $j$ the binomial expansions through degree $j$ use a common denominator dividing $C_1^{O(j)}p^j j!$, by the multinomial divisibility of the factorials. After clearing it the archimedean log sizes are $O(j\log p)$ for $j>0$ since all exponents are $O(L)$ and $j<p$. Cramer's rule with the same row clearings on every replaced column, and the determinant expansion including the factorial number of terms, give (9).

At the actual point put $\alpha=1+\sum c_a F_a$. If it vanished, (8) would force at least one coefficient to have valuation $\le-L n_l/p$ at the selected place over each $l$. The compositum with the fixed coefficient field has bounded degree. Thus
$$
          h(1:(c_a)_a)\gg (L/p)\sum_l n_l\log l\gg LH/p,
$$
where the sum is over the true poles. This contradicts (7a) and (9). This nonvanishing uses the displaced valuation rows, independently of the Taylor rank calculation.

## 6. The estimate and iteration

At the originally selected place above $q$, the actual $F_a$ equal the evaluations of the centered series. Indeed both are $p$-th roots of the same product, reduce to one by membership in $\Lambda$, and $q\ne p$. The series are integral at $q$ by the displayed implicit equation and the integrality of binomial coefficients with exponents in $\mathbf Z_q$. Therefore
$$
       v(\alpha)\ \ge\ (2k+2)n_q/6-\max_a\{0,-v(c_a)\}.
$$
On the other hand
$$
                 h(\alpha)\ll k^2\log p+LH/p .
$$
For the monomials this uses the height of the entire tuple with $1$: at each place bound the maximum of their absolute log sizes by $O(L)$ times the **sum of just the three** absolute log sizes of the $\delta_i$. Thus no factor counting the columns multiplies $LH/p$. The coefficient loss is bounded after multiplication by $\log q$ by a constant times (9). Since $\alpha\ne0$, the product formula in bounded degree gives $k n_q\log q\ll LH/p$. This proves (2) under (7a), and gives $\gg_\delta p^{1+\delta}$ poles of the specified split type by the split pole theorem, subtracting all the excluded mass. Each such pole costs at least $p\log(p-1)$, proving the new height lower bound.

To start without (7a), suppose $H\gg p^{2+\delta_0}\log p$, initially with $\delta_0=-1/3$ by (3). With the first scale (7a) holds if
$$
                              3\delta<1/2+\delta_0 .
$$
With the second it holds if $(5/2)\delta<1/2+\delta_0$. In either case the established estimate supplies the same height hypothesis with $\delta_0$ replaced by $\delta$. The two affine upper endpoints have respective fixed points $1/4$ and $1/3$. Starting at $-1/3$ each first upper endpoint is positive. By a finite number of iterations with strict inequalities one reaches every exponent below the corresponding fixed point (for instance move halfway towards the current upper endpoint until the desired exponent is allowed). This proves the assertions for each fixed $\delta$ and also the absolute bounds (1) by choosing one fixed positive exponent.

The estimate is for individual primes on a single original point, together with a small total exceptional mass. It does not bound the sum of all retained depths from above by a quantity smaller than $H$.
