# A rectangular torsion determinant for every marked small quadratic direction

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$, $p$ an odd prime and $\gamma\in\operatorname{GL}(E[p])$ nonscalar. Let $1\le m\le p^2/2^{16}$. We give a uniform bound for simultaneous lift depths of graphs of degree $m$. In the application the Galois orbit of $\gamma$ is contained in $\{\gamma,-\gamma\}$.

For any finite set of rational primes $q$ of potentially good reduction, suppose that after a finite local extension of absolute ramification index $e_q$ with good reduction and rational $p$-torsion, there is an endomorphism of the good elliptic scheme over $\mathcal O/(\varpi^{a_q})$ of degree $m$ taking each section $P\in E[p]$ to the section $\gamma P$ modulo $\varpi^{a_q}$. The condition uses a chosen embedding at $q$. If $\gamma$ has orbit contained in $\{\gamma,-\gamma\}$, then
$$
       \boxed{\displaystyle
       \sum_q \frac{a_q}{e_q}\log q
                  \ll \frac{\sqrt m}{p}\big(h(J)+\log p\big).}        \tag{1}
$$
This includes $q=p$ **if the section condition holds**. There is no need for an endomorphism of the curve over the valuation ring. For a general $\gamma$, weight each summand by the fraction of its Galois conjugates satisfying this condition in place of $\gamma$ (allowing an individual endomorphism and further extension for each, at the indicated normalized depth).

In particular for each $m$ with $-m$ a nonsquare modulo $p$, at an actual exceptional point take either trace-zero element in the marked Cartan with square $-m$. At all $q\ne p$ one can count the full depth over which a primitive pure direction of norm $m$ on the marked reduction lifts, provided it acts in the Cartan on the special $p$-torsion. Indeed the two choices differ by sign and prime-to-$q$ torsion is étale. Even different optimal orders or different specializations can use the same single determinant.

The idea of applying a determinant on a torsion graph and using powers of its ideal over a truncated base is due to Lucas Hamada, [*ABC implies Serre's uniformity conjecture*](https://hexagonmath.org/pdf/2612.00794v1), 2026, §§3–6. We give the argument needed here independently. We allow arbitrary nonscalar slopes and arbitrary small endomorphism degrees, change the aspect ratio by a factor of order $m$, and use translates of a single section to avoid a source determinant formula. No ABC estimate is assumed.

## 1. A rectangular zero estimate

Set $L=\mathcal O_E([0])\otimes\omega$, with $\omega$ the constant cotangent line at the origin. This symmetric bundle has a canonical rigidification at zero. Put
$$
   d_1=\left\lfloor\sqrt{p\sqrt m/2}\right\rfloor^2,\qquad
   d_2=\left\lfloor\sqrt{p/(2\sqrt m)}\right\rfloor^2,\quad
   N=d_1d_2,\quad D=d_1+m d_2 .
$$
Then $p^2/64\le N\le p^2/4$, $D\le p\sqrt m$, $d_2<p$ and $d_1<p^2$. Evaluation on $\Gamma=\{(P,\gamma P)\}$ of sections of $M=L^{d_1}\boxtimes L^{d_2}$, a space of dimension $N$, is injective in characteristic zero.

Otherwise translate the divisor of a nonzero section vanishing on $\Gamma$ by all elements of $\Gamma$. Their common divisorial part $B$ (minimum multiplicities) is invariant under $\Gamma$ and descends under the finite étale quotient. Its symmetric integral matrix in $\operatorname{NS}(E^2)$ has entries divisible by $p$, since the homomorphism to the dual kills $\Gamma$ and $1,\gamma$ are linearly independent modulo $p$. Here the matrix description follows from $\operatorname{End}(E)=\mathbf Z$ and the product polarization, with the diagonal and addition pullbacks realizing all symmetric matrices. In particular the degree of $B$ on a general vertical fibre is a multiple of $p$ at most $d_2$. It is zero. Thus $B$ consists of vertical fibres, whose orbits have size $p^2>d_1$, so $B=0$.

For each irreducible component $C$ of the original divisor, choose a translate not containing $C$. It contains every point of $\Gamma$, hence the number of points of $\Gamma$ on $C$ is at most $C\cdot M$. Summing gives $p^2\le M^2=2N$, a contradiction.

## 2. Truncated graphs

At a counted place let $R$ be the local discrete valuation ring, $\varpi$ a uniformizer, $a$ the required precision and $\mathcal X$ the square of the good model. Let $I$ be the ideal in $\mathcal X$ of the endomorphism graph over $R/\varpi^a$. Its fibre $Z$ is a smooth elliptic subgroup and $I$ has local form $(w,\varpi^a)$ along $Z$, where $w$ lifts a relative transverse parameter. Let $M$ also denote its natural extension. On the special fibre $M\cdot Z=D$, $Z^2=0$. For $0\le b\le N/(2D)$ the symmetric bundle $M_s(-bZ)$ is ample with $N-bD$ sections and zero higher cohomology. Indeed its square is $2(N-bD)>0$, and its intersection with $M_s$ is positive. Every irreducible curve on an abelian surface has nonnegative square by translation, so the Hodge index theorem and the positive cone give ampleness. Higher vanishing follows by pullback under large prime-to-characteristic multiplications, trace splitting and Serre vanishing. Riemann–Roch gives the dimension.

We explain why $H^0(\mathcal X,I^b M)$ maps onto these sections. For $j\ge0$ take the ideals $I^b:\varpi^j$. Their images modulo $\varpi$ are the ideal sheaves of
$$
                         \max(0,b-\lfloor j/a\rfloor) Z
$$
by the local description. The kernel of reduction on each ideal equals $\varpi$ times the next ideal. For $j\ge ab$ the ideal is the unit ideal, whose twist by $M$ has zero $H^1$ by special-fibre vanishing and properness over $R$ (use Nakayama). Descending through the resulting exact sequences gives zero $H^1$ at every step and the asserted surjection at $j=0$.

Set $b=\lfloor N/(2D)\rfloor\ge p/(256\sqrt m)$. At least $N/2$ independent reduced sections therefore lift to sections whose evaluations are all divisible by $\varpi^{ab}$, since every marked section lies on the graph modulo $\varpi^a$. Complete the lifts of a basis of this subspace to an integral basis. Every $N$-row evaluation minor on **any** integral columns is divisible by at least $\varpi^{ab\lceil N/2\rceil}$. This argument needs no distinctness of the sections in the special fibre.

## 3. Integral columns with small norms

We supply the normalization and product estimate. Enlarge the number field so the relevant torsion is rational, all finite reductions are good or split multiplicative, and there is an invariant differential $\alpha$ with $\alpha^{12}$ equal to the modular discriminant section of $\omega^{12}$. Write $s$ for the canonical zero-divisor section tensored with $\alpha$. At every good place $\alpha$ generates the integral differential line. For $d=n^2$ use the $d$ sections
$$
            P\longmapsto s(nP+T),\qquad T\in E[n].
$$
These are columns in $L^d$ with constant line factors $L_T$. Indeed the theorem of the square gives the rigidified isomorphism
$$
                   (nP+T)^*L\simeq L^d\otimes L_T
$$
as bundles in $P$, since the degree-zero translation difference is killed by pullback under $[n]$. They form a basis after trivializing the constant factors. To see this, push forward $\mathcal O$ by $[n]$ in characteristic zero. Its character lines for the translation kernel are the $n^2$ degree-zero bundles trivialized by $[n]^*$, each once: each character occurs once on a fibre and the kernel of pullback on the dual is the full $n$-torsion. The lines $t_T^*L\otimes L^{-1}$ run over this set. The projection formula gives one section in each summand, precisely the indicated pullbacks up to nonzero constant factors.

Give $L$ the metric at good finite places defined by the good rigidified model. All rigidified multiplication isomorphisms $[l]^*L\simeq L^{l^2}$ are integral there by the theorem of the cube, or by extending over the smooth model and using the rigidification to rule out a multiple of the irreducible special fibre. At a Tate or complex place take a multiplicative coordinate $x$ with period $Q$, choosing the fundamental domain at infinity, and put $t=-\log|Q|$, $r=-\log|x|/t$. In the frame with section law $f(Qx)=-x^{-1}f(x)$ use the norm
$$
                        |f(x)|\exp(t(r-r^2)/2).
$$
Here the frame is rigidified at $1$. These formulas can be checked from the Tate product or the classical elliptic theta product. Explicitly the coefficient for the section with differential $dx/x$ is
$$
   -(1-x)\prod_{l\ge1}\frac{(1-Q^l x)(1-Q^l/x)}{(1-Q^l)^2}.
$$
It has the stated law, the correct divisor and derivative one at $1$. The multiplication isomorphism sends a coefficient $f$ to $x^{l(l-1)/2}f(x^l)$ for multiplication by $l$, as is seen from the law and the value of the frame at $1$. Substitution in the norm gives an isometry. The translation isomorphism above is also an isometry: raise it to the $n^2$ power, identify the left side by multiplication with the line at $n^2P$, and use the same multiplication identifications on the right, including $nT=0$. The two isomorphisms agree by rigidification at $P=0$. In particular the columns are integral in good model lattices after choosing integral generators for the constant lines, even when $q\mid n$. For every torsion point $U$ the line $L_U$ has normalized arithmetic degree zero because a power is isometric to the rigidified trivial line by multiplication.

At a good finite place $\|s\|\le1$. On choosing $0\le r<1$ the product for $dx/x$ is bounded by $1$ at a Tate place and by an absolute constant at infinity, since $|Q|\le e^{-\pi\sqrt3}$ there. The discriminant relative to $dx/x$ is $Q\prod_{l\ge1}(1-Q^l)^{24}$ in the Tate and complex parametrizations. Consequently
$$
                      \log\|s\|\le t/24 + O(1)_{\infty}
$$
since $(r-r^2)/2\le1/8$. Here the constant occurs only at infinity. At Tate places $t=\log|J|$, and at infinity $t\le\log^+|J|+O(1)$ by the expansion of $j$ and compactness away from the cusp. These are the usual Tate uniformization and discriminant product formulas, e.g. J. H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, 1994, Chapter V, and J.-P. Serre, *A Course in Arithmetic*, 1973, Chapter VII.

## 4. The determinant

Take the exterior product of the two bases in the sense of forming all $N$ products of one column on each factor. Select $N$ rows of the graph giving a nonzero determinant by §1. This determinant is a vector in the tensor product of its row fibre lines and the constant column lines, all of degree zero since every point used is torsion. Thus its normalized sum of log norms is zero. At good places it is integral. At each counted place §2 gives a log norm at most
$$
                    -\frac{a_q}{e_q}\, b\,\lceil N/2\rceil\log q .
$$
At all multiplicative and infinite places combined, the bound on $s$ and the determinant expansion give an upper bound $N h(J)/12+O(N)+\log(N!)$ for the normalized sum. At finite places use the ultrametric inequality with no factorial.

For the local conditions we may pass to composita at individual places since normalized valuations are unchanged. Averaging over embeddings of a Galois field of definition counts the fraction of conjugate slopes specified in the statement, exactly as changing the embedding transports the labels on $E[p]$. In the two-sign case both signs work by negating the endomorphism, so the weight is one. Combining the estimates and using $b\ge p/(256\sqrt m)$ proves (1).
