# R2167 — The sharp global test lattice and the linear threshold for successive denominator jumps

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-sharp-global-test-lattice-and-the-linear-threshold-for-successive-denominator-jumps.md)。以下保留全部证明正文。

# The sharp global test lattice and the linear threshold for successive denominator jumps

For $A:y^2=x^3+225$ use the rational degree-$90$ section $C=s_{225}$ on $E_1$ in the [degree-fourteen polynomial normalization](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). Put
$$
 h_j=(6j)![z^{6j}]C(z),\qquad
 \mathcal L\Big(\sum_{j=1}^D c_j T^j\Big)=\sum_{j=1}^D c_j h_j .
$$
Thus $C(0)=0$ and $h_1=35\cdot6!$. We construct nested full lattices of rational tests of these **unshifted** derivatives. Their definition uses the formal group of $E_1$ and the ordinary Euler factors, independently of the values of the original derivative at the center. The [earlier second-difference lattice](../notes/2026-12-10-the-exact-second-difference-lattice-and-its-factorial-index-for-the-original-ordinary-jets.md) already computes the local cyclic lengths and their sum. Here the Mahler proof of the local result serves to descend the optimal tests to one nested rational basis, determine its actual simultaneous evaluation denominators, and obtain the adjacent-jump threshold. The following denominator statement holds for any triangular integral basis of that lattice.

Fix the cofinite subset $\mathcal S$ of split primes of $K=\mathbf Q(\sqrt{-3})$ left after the fixed good-prime exclusions of the [ordinary comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) and of the local constructions below. For $p\in\mathcal S$ put
$$
 N_p=(p-1)/6,\qquad m_p(D)=\lfloor D/N_p\rfloor,\qquad
 w_p(D)=m_p(D)+v_p(m_p(D)!),\qquad t_p=v_p(A_p).
$$
Here $A_p$ is the [physical logarithmic moment](../notes/2026-12-11-the-ordinary-brandt-measure-of-the-repeated-shell-and-the-physical-norm-logarithm-of-the-marked-weight-two-form.md) with $\log(1+p)$ in the denominator. We take $v_p(0)=\infty$. Let $P_1,\ldots,P_D$ be the first $D$ basis elements, of degrees $1,\ldots,D$. Write $B_D$ for the least common denominator of $\mathcal L(P_i)$, $1\le i\le D$, retaining only primes in $\mathcal S$. The omitted factors can instead all be eliminated by one fixed scaling of the variable and a fixed scalar as detailed below. Then $B_0=1$ and
$$
 B_D=\prod_{p\in\mathcal S}p^{(w_p(D)-t_p)_+}.                        \tag{1}
$$
In particular with ordinary integer division $J_D=B_D/B_{D-1}$ we have
$$
 \sup_{D\ge1}\frac{J_D}{D}=\infty
 \quad\Longleftrightarrow\quad
 \#\{p\in\mathcal S:\#\Sha(A/\mathbf Q)[p^\infty]<\infty\}=\infty .       \tag{2}
$$
This uses the size of just one adjacent jump, with no factorization or removal of primorials from $J_D$. The exponent one in the threshold cannot be decreased even with just one finite primary. The test space also has an exact local optimality property for arbitrary bounded integral measures with the two prescribed vanishing moments.

## The two polynomial lattices

At a fixed $p\in\mathcal S$ let $I$ be the completed maximal unramified valuation ring of $\mathbf Q_p$, $F$ its fraction field. Take the ordinary multiplicative parametrization with unit period $\Omega$. Write $q=\pi/\bar\pi$ with $\pi$ connected. Let $e$ be the normalized old trace eigenvalue on $C$. By the [connected trace formula](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) and the [ordinary curvature and integral measure calculation](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md), the pushforward $\mu$ of the unit restriction under $x\mapsto Y=x^6$ is integral on
$$
 G=(\mathbf Z_p^\times)^6=\mu_N(1+p\mathbf Z_p),\qquad N=N_p,
$$
and satisfies
$$
 \int 1\,d\mu=0,\qquad
 \int Y^j\,d\mu=(1-e q^{6j})\Omega^{6j} h_j\quad(j\ge1),\qquad
 \int\log Y\,d\mu=\frac{6\log(1+p)}{p-1} A_p=:H .
$$
In particular $v_p H=1+t_p$. All positive-index Euler factors here are units. A fixed rational nonzero scalar in an equivalent section normalization only changes a finite set of exclusions. As usual $\Omega$ can be changed by a factor in $\mathbf Z_p^\times$.

Use the following diagonal change on polynomials without constant term:
$$
 f_P(Y)=\sum_{j=1}^D\frac{c_j}{(1-e q^{6j})\Omega^{6j}}Y^j .
$$
Then $\int f_P\,d\mu=\mathcal L(P)$. In $F^D$ let $M_D^0$ consist of the $P$ for which $f_P-a$ takes values in $I$ on $G$ for some $a\in F$. Define $M_D^1$ by allowing $f_P-a-b\log Y$ with $a,b\in F$. These modules are exactly the tests integral against **all** integral measures of mass zero, respectively all integral measures of mass and logarithmic moment zero, after the indicated diagonal change. Necessity for the first follows by subtracting the point mass at $1$ from every point mass. For the second use, at every $y\in G$,
$$
 \delta_y-\delta_1-
 \frac{\log y}{\log(1+p)}(\delta_{1+p}-\delta_1).
$$
These are integral measures and determine a single pair $a,b$ for the entire test. The reverse implications follow by integration.

## Exact approximation, including arbitrarily high factorial valuations

The leading coefficient ideal in degree $D$ of $M_D^0$ is $p^{-w_p(D)}I$. Indeed order the points of $G$ as
$$
 y_{iN+r}=\zeta^r(1+p)^i,\qquad 0\le r<N,\quad i\ge0
$$
with $\zeta$ primitive of order $N$. For each $D=mN+r$ the polynomial $\prod_{j<D}(Y-y_j)$ has minimum valuation $m+v_p(m!)$ on $G$, attained at $y_D$. In a residue class with $k$ previous indices the product of the nonunit differences has valuation $k+v_p(u(u-1)\cdots(u-k+1))$ for the coordinate $(1+p)^u$, $u\in\mathbf Z_p$. Use the integrality of $\binom uk$ and $k\ge m$. Successive interpolation at the ordered points now gives a basis of integral-valued polynomials by dividing these products by their values at $y_D$. Removing constants and applying the diagonal units proves the claim.

We compute the extra quotient. For $g(u)=\log(1+pu)$ let $\beta_k=\Delta^k g(0)$, with $\Delta$ the forward difference. For every $k\ge1$,
$$
 v_p(\beta_k)= k+v_p((k-1)!).                                        \tag{3}
$$
Indeed, writing $S(n,k)$ for a Stirling number of the second kind, the term of degree $k+j$ in the logarithm contributes
$$
 (-1)^{k+j-1}p^{k+j}\frac{k!}{k+j}S(k+j,k).
$$
For $j=0$ this gives the asserted valuation. For $j\ge1$ the ratio to that term, up to sign, is
$$
 p^j\frac{k}{k+j}S(k+j,k)
 =p^j(k+1)\cdots(k+j-1)[x^j]\left(\frac{e^x-1}{x}\right)^k .
$$
The empty product is one. Since $v_p((a+1)!)\le a/(p-1)$, this ratio has valuation at least $j-j/(p-1)>0$. This works even if $k+j$ is a very high power of $p$.

Thus the best uniform error valuation for approximating $g$ on $\mathbf Z_p$ by degree at most $m$ over $F$ is exactly
$$
                      m+1+v_p(m!) .
$$
The upper bound follows by applying $\Delta^{m+1}$, and equality by truncating $\sum_{k\ge1}\beta_k\binom uk$. The latter converges uniformly by (3) and equals $g$ on the dense set of nonnegative integers by binomial inversion.

On $G$ average an approximation to $\log Y$ under $Y\mapsto\zeta^r Y$. This preserves the target and can only improve the error. The averaged polynomial is a polynomial of degree at most $m=\lfloor D/N\rfloor$ in $Y^N$. The map $u=(Y^N-1)/p$ is onto $\mathbf Z_p$ and $\log Y=g(u)/N$. The same exact optimum therefore holds. In particular, sending $P$ to its admissible coefficient $b$ gives
$$
 M_D^1/M_D^0 \simeq p^{-1-w_p(D)} I/p^{-1} I.                        \tag{4}
$$
Indeed two choices differ by an element of $p^{-1}I$ by evaluation at $1,1+p$. Every indicated coefficient is realized by the truncated expansion with its polynomial constant removed. Formula (4) proves boundedness of $M_D^1$ and identifies it as a full lattice since $M_D^0$ is one. The maps in (4) for successive $D$ are compatible. The extra leading denominator exponent in degree $D$ is consequently
$$
 w_p(D)-w_p(D-1)=\begin{cases}
 1+v_p D & N\mid D,\\
 0 & N\nmid D .
 \end{cases}                                                         \tag{5}
$$
To see this, project the two lattices to the degree-$D$ coefficient. The kernel of each projection is exactly its preceding lattice, so subtract the two lengths in (4).

For the **actual** measure the map $P\mapsto\mathcal L(P)\bmod I$ on $M_D^1$ is just $b\mapsto bH\bmod I$. Its image has length $(w_p(D)-t_p)_+$. More precisely a test mapping to a generator in (4), when the image length is positive, attains the exact negative valuation $t_p-w_p(D)$.

## Rational descent and simultaneous denominators

Write $\varphi$ for unramified Frobenius on $I$. Then $\varphi(\Omega)/\Omega=u\in\mathbf Z_p^\times$, as two formal multiplicative isomorphisms over the same ring differ by an automorphism of the formal multiplicative group. Equivalently the latter acts by a unit on its rank-one Tate module, which determines the map by restriction to the finite flat kernels of all $p^n$. Frobenius on the Amice transform of the rational $C$ therefore sends its measure to its pushforward by $u$. This commutes with unit restriction. Comparing the sixth moments, using $h_1\ne0$ and $q\in\mathbf Q_p$, shows $\varphi(e)=e$. Hence coefficientwise Frobenius on $P$ transforms the conditions on $f_P$ by a unit rotation $Y\mapsto u^{\pm6}Y$ of $G$ as well as Frobenius on values. Such a rotation changes the logarithm by a constant and preserves both conditions.

Each lattice descends to $\mathbf Z_p$. For details, induct on degree. Lift the rational generator of the leading coefficient ideal to a vector in the given lattice. Its Frobenius difference belongs to the preceding lattice, which by induction has an invariant basis. Subtract a combination of that basis to kill the difference, using the surjectivity of $\varphi-1$ on $I$. This follows first over the algebraically closed residue field from $X^p-X$, then by lifting one digit at a time and completeness. Invariants have entries in $\mathbf Q_p$ by the same digit expansion. The resulting triangular invariant basis proves the descent. Since $\mathcal L$ has rational coefficients, the image length calculated over $I$ gives exactly the denominator exponent over $\mathbf Z_p$.

For $i=0,1$ let $\mathscr P_D^i$ be the rational vectors lying in the descended $M_D^i$ at every $p\in\mathcal S$ and in $\mathbf Z_l^D$ elsewhere. These are full lattices with the specified completions. Indeed all contain the standard integral lattice locally, and the local enlargements are finite and trivial for $p>6D+1$ by (4) and the leading ideals. The assertion follows by the primary decomposition of a common bounded-denominator lattice modulo $\mathbf Z^D$. The same argument shows that
$$
 \mathscr P_D^1/\mathscr P_D^0
 \quad\text{is cyclic of order}\quad \prod_{p\in\mathcal S}p^{w_p(D)}.
$$
In particular the leading coefficient ideal of $\mathscr P_D^1$ has positive generator
$$
 \prod_{p\in\mathcal S}p^{-w_p(D)-(w_p(D)-w_p(D-1))}.
$$
Lifting this generator for each $D$ gives a triangular basis, since the degree filtration is exact. If desired there is a unique choice with all lower coefficients reduced into the half-open intervals from zero to the corresponding previous positive generators, by descending elimination. Evaluating on a basis proves (1) by the exact local image lengths.

To use full denominators, the regular rational differential ring for $C$ in the [curvature calculation](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) gives integers $M,L>0$, supported on a fixed excluded set, for which $M L^j h_j\in\mathbf Z$ for all $j$. Indeed choose a finitely generated affine chart at the initial point on which the finitely many derivatives of the ring generators are regular, localizing at denominators nonzero there. Include their inverses among the generators. Clear constants in the derivation and the section and in the initial coordinates by a fixed scaling of the generators, the section and the derivation. The scaled generators then have integral initial values and the scaled derivation acts by integral polynomials. Its sixth power contributes a fixed factor per $j$. Equivalently use the model over $\mathbf Z[1/6]$ away from finitely many primes and clear these constants at the remaining primes. Discard from $\mathcal S$ any fixed exceptions so introduced. Replace the tests by $P_i(T/L)$ and the data by $M L^j h_j$ **at the split primes** via the resulting diagonal coordinate change. To make this a global integral-data construction take the new test lattice to have these transformed local completions at $\mathcal S$ and standard integral completions everywhere else. Use its own triangular basis. All its evaluations on the new data are integral off $\mathcal S$ and have exactly (1) as their full prefix denominator.

## The sharp adjacent-jump threshold

By the ordinary comparison, $t_p<\infty$ exactly when the whole usual primary is finite. Let $S_f$ consist of these primes in $\mathcal S$. A prime can occur in $J_D$ only for $p\in S_f$ with $N_p\mid D$, and (5) gives exponent at most $1+v_p D$. Thus for a finite $S_f$,
$$
                        J_D\le D\prod_{p\in S_f}p .
$$
If $S_f$ is nonempty, taking $D=N_p p^a$ at a single $p\in S_f$ and letting $a$ grow gives $J_D\ge p^{a+1}$ eventually, proving sharpness of the power.

Conversely take any nonempty finite $U\subset S_f$, choose $p_0\in U$, and put $D=p_0^a\operatorname{lcm}_{p\in U} N_p$. For sufficiently large $a$, all $p\in U$ already have $w_p(D-1)\ge t_p$, so each gives its full jump. Consequently
$$
 \frac{J_D}{D}\ \ge\
 \frac{\prod_{p\in U}p}{\operatorname{lcm}_{p\in U}N_p}
 \ \ge\ \prod_{p\in U}\frac{6p}{p-1}\ >\ 6^{|U|}.
$$
This proves (2), even for an arbitrarily thin infinite set with arbitrarily large finite valuations.

Finally the logarithm of the full test index is $3D\log D+O(D)$. For the first term of $w_p(D)$ this follows from the prime number theorem in the fixed progression $1\bmod 6$ with its classical error term and partial summation, with total floor error $O(D)$. The factorial terms contribute $O(D\sum_p(\log p)/(p-1)^2)=O(D)$. This unconditional index counts available tests. Formula (1) counts the denominators attained on the actual $C$. Establishing the unboundedness in (2) from the rational derivatives remains necessary for this approach.
