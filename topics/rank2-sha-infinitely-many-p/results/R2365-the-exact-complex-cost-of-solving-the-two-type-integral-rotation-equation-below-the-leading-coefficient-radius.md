# R2365 — The exact complex cost of solving the two-type integral rotation equation below the leading coefficient radius

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-complex-cost-of-solving-the-two-type-integral-rotation-equation-below-the-leading-coefficient-radius.md)。以下保留全部证明正文。

# The exact complex cost of solving the two-type integral rotation equation below the leading coefficient radius

Use $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, and the actual degree-$90$ section $C=s_{225}$ in the [two-type jet lattices](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md). Fix an allowed exceptional set $S$ containing the primes through 13, permitting any further fixed finite deletions. Write $\mathcal M_{p,N}$ for the first lattice at a retained prime, extended to the integers over $p$ in $K$. It imposes the unit moment condition with the actual connected Euler correction at split primes and algebraic coefficient integrality at inert primes. We work in the positive six-divisible additive jets through $N$, with $N$ a multiple of six. A jet $A$ always means the full section in additive coordinate, so its degree-$n$ coordinate is $[z^n]A$, without a factorial. When testing its algebraic coefficients use $A/U$ in $X=w^6$.

Put
$$
 \begin{split}
 c_S&=\sum_{p\notin S,\ {\rm split}}\frac{\log p}{(p-1)^2},\\
 m_p&=\left\lfloor\frac N{p-\chi_K(p)}\right\rfloor,\qquad
 G_N=\prod_{p\notin S}p^{(m_p+v_p(m_p!)-t_p)_+}.
 \end{split}
$$
The $t_p$ are the valuations of the actual normalized principal derivatives; infinity makes the exponent zero. Thus $G_N$ is the order of the true section in the first lattice modulo the second away from $S$.

**Theorem.** One can choose a set $\mathcal R_N$ of at most $(\log N)^{O(1)}$ norm-one rotations in $K$ of multiplicative height at most $N^{O(1)}$, independently of the derivative valuations. For positive rational integers $b$, consider
$$
          b C(z)=\sum_{\xi\in\mathcal R_N}\big(A_\xi(z)-A_\xi(\xi z)\big)
                    \pmod {z^{N+1}},\qquad
              A_\xi\in\mathcal M_{p,N}\quad(p\notin S),              \tag{1}
$$
where all coefficients belong to $K$. At the omitted places one may additionally impose the fixed affine normalizations specified below. The allowed $b$ are exactly the positive multiples of $G_N$. Let $L_N(R)$ be the infimum, over these solutions and $b$, of
$$
                         \max_\xi\sup_{|z|\le R}|A_\xi(z)|,
$$
using the polynomial representatives of the jets. With the additional normalizations, for every fixed $0<R<\exp(-c_S)$ one has
$$
       (\log N)^{-O(1)}G_N\ll_R L_N(R)\ll_{R,S}(\log N)^{O(1)}G_N.
                                                                         \tag{2}
$$
At $R=\exp(-c_S)$ the same holds with a factor $\exp(o(N))$ on the right. In both cases the exact limit is
$$
   \lim_{N\longrightarrow\infty}\frac{\log L_N(R)}N
       =\sum_{\substack{p\notin S\\
                 \#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty}}
                  \frac{p\log p}{(p-1)(p-\chi_K(p))},                \tag{3}
$$
possibly infinite. This also holds without the affine normalizations. In particular one can approach the unit disk by taking larger fixed deletions. A strictly positive limit after every finite deletion is equivalent to the original assertion for this fixed curve.

The issue in the upper bound is that the local choices of inverse can vary from prime to prime. Choosing a single inverse and multiplying by its own global denominator can cost $\exp(\Theta(N^2\log N))$ for the very rotations used below. We give an integral simultaneous solution with the smaller cost (2).

## A uniform enlargement of a fixed square

Use the two rotations $g,h$ supported over 7 and 13 respectively as in [the last-minimum theorem](../notes/2026-12-12-subexponential-last-minima-for-the-relations-on-a-fixed-square-of-cm-rotations.md). Choose the orientation $g=\pi/\bar\pi$, $|\pi|=\sqrt7$. We need the following uniform version for a list of additional angles
$$
              u=\alpha/\bar\alpha,\qquad
               0\ne\alpha\in\mathcal O,\quad |\alpha|\le N^B
$$
with $B$ a fixed constant. Include a block of labels $(u,i,j)$ for each such angle on the list, and a base block $u=1$, with $0\le i,j\le D=\lceil C_B\log(2N)\rceil$. The corresponding values are $u g^i h^j$. For this argument repetitions can be retained as labels. For each $n\le N$ the following row has full kernel spanned over $K$ by integral vectors of Euclidean norm
$$
              O_{\epsilon,B}((1+\log N)^{O(1)}\exp(\epsilon n)):
       \qquad\big(1-u^n g^{in}h^{jn}\big)_{(u,i,j)} .                \tag{4}
$$
The exponent on the logarithm can be chosen independent of $\epsilon$. Here $C_B$ is sufficiently large, the list has at most a fixed power of $\log N$ entries, and the assertion is for $N$ sufficiently large depending on $\epsilon$. One can remove the identity and combine repetitions by adding coefficients, at a cost at most the square root of the number of labels, since the map on kernels is onto. We prove (4) next.

Let $x=(g^n,h^n)$ and $o=(1,1)$. In each square identify coefficients with a polynomial in two variables. The two conditions of zero separate evaluations within one block are $P(x)=P(o)=0$. They have short spanning vectors by the last-minimum theorem on a fixed square of side $d=d(\epsilon)$, then by monomial translation to the whole square. To justify the latter assertion in equal bidegrees, put $x,o$ at opposite corners by projective changes. The two-point ideal is spanned by all monomials except the opposite corners. In bidegrees at least two these are generated from the preceding degree by multiplication with bidegree $(1,1)$ forms. Returning to the original coordinates, monomial shifts suffice. The one-point case is identical. For bounded $n$ below the threshold of the theorem, one just uses finite integral spanning sets in the fixed square, increasing constants. We also have a short base polynomial $P$ with $P(x)=0$ and $P(o)\ne0$, because the kernel at $x$ alone has short generators.

To join the blocks we use that **any** $t\in\bar\pi^{-dn}\mathcal O$ with $|t|\le1$ can be represented as $Q(x)$ on the fixed square with integral coefficients of size $O_\epsilon(\exp(\epsilon n))$. Indeed the integral evaluation image contains $\bar\pi^{-dn}\mathcal O$ by the first and last powers of $g^n$ and coprimality of $\pi,\bar\pi$. The distance from the origin to the complex affine fiber is at most one by the constant coordinate. Round an integral solution in the short spanning vectors for the one-point kernel, using also their multiples by a cube root of unity. This is precisely the covering estimate in that theorem.

More generally, for any $L\ge1$ a target $t\in\bar\pi^{-Ln}\mathcal O$ of modulus at most one is obtainable on a square of side $L+d$ with coefficient size $O_\epsilon((L+1)\exp(\epsilon n))$. At step $k=L,L-1,\ldots,2$ write the current remainder as $a/\bar\pi^{kn}$ and choose $b\in\mathcal O$ such that
$$
                         b\pi^{(k-1)n}\equiv a\bmod\bar\pi^n,
                           \qquad |b|\le |\pi|^n .
$$
This is possible by rounding in the Eisenstein lattice. Subtract $(g^n)^{k-1}b/\bar\pi^n$, lowering the denominator depth by one. Each subtracted term is a shift of a target of the preceding paragraph. The final remainder has modulus at most $L$ and denominator dividing $\bar\pi^n$; the same covering argument with affine distance at most $L$ gives the bound.

Take $L=\lceil B\log N/\log|\pi|\rceil+1$. In the base block represent $-\alpha^n/\bar\pi^{Ln}$ by $Q_0(x)$, and in the $u$ block represent $\bar\alpha^n/\bar\pi^{Ln}$ by $Q_u(x)$. Both targets have modulus at most one. Now multiply both polynomials by the same $X_1-1$, where $X_1$ is the first variable of this square. Their values at $o$ become zero, and the two nonzero values at $x$ satisfy $Q_0(x)+u^n Q_u(x)=0$ after this multiplication. The increase of degree fits in $D$ by taking $C_B$ large. This gives one short relation for (4) per new block. Also put $P,-P$ in the base and new block to connect the values at $o$. In the quotient by the internal two-point kernels the block coordinates are precisely the two evaluations, with no relation between them. The two types of connecting vectors just constructed remove both coordinates of every additional block in any solution of (4). The remaining kernel in the base block is the equality of the two evaluations, generated modulo the internal kernel by the constant one. This proves (4).

## The scalar and extension of every partial solution

For the additional angles take the [polynomial-sized simultaneous choices](../notes/2026-12-12-polynomial-rotations-with-exact-native-gcd-and-pairwise-disjoint-quadratic-exterior-denominators.md), increasing $B$ if necessary. Use the enlarged set of distinct nonidentity angles from (4) for $\mathcal R_N$. They have polynomial height since the square has logarithmic side. At retained $p\le N+1$ all the angles are units, and at least one on the original list generates the entire local group. At $p>N+1$ there exists a member of the original list with every $1-\xi^n$, $0<n\le N$ six-divisible, a unit at the given place, or with nonunit ratio and all inverse differences integral. Indeed through $N^8$ use the generator property, and beyond use the pairwise disjoint prime sets of the cyclotomic products in that proof.

At $p\le N+1$ the image of the first lattice under a generator difference equals the second lattice $\mathcal B_{p,N}$, and every other difference maps it inside the same lattice by [the local image formula](../notes/2026-12-12-generating-the-second-jet-lattice-by-small-prime-rotations-with-subexponential-loss.md). Therefore the scalar condition is exactly $G_N\mid b$. At $p>N+1$ the first lattice is unrestricted integral additive coefficients through the window by invertibility of the factorials, frame and parameter and the unit interpolation test. Thus the equation can be solved there coordinate by coordinate.

At each place over $S$ we allow the following normalization, expressed in additive coefficients. Take the particular solution
$$
    A_g^*(z)=b\sum_{0<n\le N,\ 6\mid n}\frac{u_n}{n!(1-g^n)}z^n,\qquad
                       A_\xi^*(z)=0\quad(\xi\ne g).
$$
Require $A_\xi-A_\xi^*$ to have integral additive coefficients at the omitted places. This is a fixed choice of cosets with respect to which rounding will use ordinary integers there, even if the particular solution is nonintegral. No claim of coefficient integrality of the particular solution at those places is required.

Suppose $G_N\mid b$ and a global solution has been constructed through $n-6$ respecting all local conditions. **Every** such partial solution extends through $n$ locally. At $p\le N+1$ retained, first lift each input in its first lattice, possible by surjectivity in the two-type jet proof. The error lies in the second lattice and has zero earlier coordinates. Apply the inverse generator difference to the error. This gives a first-lattice correction with zero earlier coordinates by the diagonal action in additive degrees and the nonvanishing of each positive diagonal. At the larger primes and at $S$ the constraints are coordinatewise, so extension also holds there.

Write
$$
                    J(n)=\prod_{\substack{p\notin S\\p\ {\rm split}}}
                                      p^{e_p(n)-v_p(n!)},
     \qquad e_p(n)=\lfloor n/(p-1)\rfloor+
                             v_p(\lfloor n/(p-1)\rfloor!).
$$
By the [leading ideals, formulas (7) and (8)](../notes/2026-12-10-one-rational-polynomial-and-the-two-local-jet-lattices-with-an-exact-factorial-quotient.md), the available degree-$n$ coefficient of each input before imposing the row equation runs over one local coset of $J(n)\mathcal O_v$. Indeed the leading algebraic coordinate and the additive coefficient agree on a difference with zero earlier terms. This includes the indicated normalization at $S$, where $J(n)$ is a unit. These cosets are the full local integer rings almost everywhere. By finite CRT there is a global tuple of representatives of the cosets. Subtract it from the unknown tuple and divide by $J(n)$. The scalar equation now asks for one element in the fractional ideal of $\mathcal O$ generated by the entries of (4). Local solvability at every place gives membership in the ideal, hence an integral solution globally. The remaining freedom is exactly $J(n)$ times the integral kernel of (4).

## Simultaneous rounding on the complex disk

At each step round the difference between this global solution and the complex target $[z^n]A^*$. The difference lies in the complex kernel. By (4), choosing an independent subset and also its multiples by a primitive cube root, one obtains new global inputs satisfying
$$
          \max_\xi |[z^n](A_\xi-A_\xi^*)|
                 \ll_{\epsilon,B} (\log N)^{O(1)}J(n)\exp(\epsilon n).
                                                                        \tag{5}
$$
This changes neither the earlier terms nor any coset. The factor from using a whole parallelepiped is at most linear in the number of labels. The power of the logarithm is independent of $\epsilon$. Induct through $N$, with $b=G_N$. This argument uses only the scalar divisibility and gives the promised exact solvability in (1).

For the fixed $g$ one has $|1-g^n|^{-1}\le|\pi|^n$ by the nonzero Eisenstein integer $\bar\pi^n-\pi^n$. Thus the absolute power series for $A_g^*/b$ is bounded on each fixed closed disk independently of $N$, since $C$ is entire. The leading ideals satisfy
$$
                  \log J(n)=c_S n+O_S(\sqrt n\log(2n)).
$$
If $R<\exp(-c_S)$, choose $\epsilon$ small enough that $R\exp(c_S+\epsilon)<1$. Summing (5) on the disk gives the upper bound of (2). At the endpoint the cost is at most $\exp(\epsilon N+o_{S,\epsilon}(N))$ in addition to the fixed multiple of $G_N$. Since the direction sets do not depend on $\epsilon$, letting $\epsilon$ decrease proves the endpoint assertion about the infimum. In the other direction the first nonzero coefficient of $C$ in (1), Cauchy's estimate and $|1-\xi^n|\le2$ give $b\ll_R|\mathcal R_N|\max_\xi\|A_\xi\|_R$. This proves the lower bound even without the normalization at $S$.

Finally for each retained $p$ the contribution to $\log G_N/N$ tends to the indicated summand in (3) if $t_p<\infty$ and to zero otherwise. The summand is an upper bound at every $N$ by Legendre's formula. Finite partial sums and dominated convergence in the convergent case prove (3).

This calculation pays the cost of solving the entire integral difference equation on the stated disks. It does not give a positive lower bound in (3) after arbitrary finite deletions. In particular, the [greater-than-one radius rigidity](../notes/2026-12-11-the-unit-radius-threshold-for-short-physical-jets-and-one-fixed-connected-trace-on-algebraic-branches.md) concerns a larger disk and genuine integral algebraic coefficients at the excluded places as well. Neither condition can simply be inferred from (5).
