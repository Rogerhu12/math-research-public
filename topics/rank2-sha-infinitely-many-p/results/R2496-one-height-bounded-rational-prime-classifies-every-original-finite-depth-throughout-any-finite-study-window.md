# R2496 — One height-bounded rational prime classifies every original finite depth throughout any finite study window

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-height-bounded-rational-prime-classifies-every-original-finite-depth-throughout-any-finite-study-window.md)。以下保留全部证明正文。

# One height-bounded rational prime classifies every original finite depth throughout any finite study window

For the fixed Gaussian curves $E_1=G_{137}$, $E_2=G_{219}$ and $K=\mathbf Q(i)$, take any nonempty finite set $\mathcal P$ of sufficiently large rational primes. Write
$$
 Q=\prod_{p\in\mathcal P}p,\qquad D=\prod_{p\in\mathcal P}d(p),\qquad
 d(p)=
 \begin{cases}
 p-1& p\equiv1\bmod4,\\
 p^2-1& p\equiv3\bmod4 .
 \end{cases}
$$
There is one good rational prime $\ell\nmid Q$, split in $K$, with
$$
                             \log\ell\ll D\log(2Q),
$$
that has the following simultaneous property. For each $i\in\{1,2\}$, $p\in\mathcal P$ and integer depth $m\ge0$, let $S_{i,m}$ be the image of the usual $(p^{m+1})$-Selmer group in the usual $p$-Selmer group. Test each class in this image at *both* places of $K$ above $\ell$, asking whether a single point of $E_i(K)$ gives its two reductions modulo $p$. Then every class in this image passes if and only if
$$
               \Sha(E_i/\mathbf Q)[p^{m+1}]=\Sha(E_i/\mathbf Q)[p^m].
$$
The prime is common to both curves, all study primes and the entire infinite list of finite depths. The constant depends only on the original curves. There is no bound on the unknown finite primary exponents, and none is needed in choosing the numerical height cutoff.

The assertion is an existence theorem for one prime with all the indicated properties. Its proof specifies a class from the smallest positive member of each decreasing flag; those final members need not be given effectively. For a test at a specified depth, however, one can use every admissible rational prime up to the stated bound, letting the representing quadratic point vary from one rational prime to another. If the plateau holds, every member passes everywhere. If the plateau fails, some member fails already at the single prime of the theorem. This independent choice of point at the different rational primes is allowed in that finite verification. The earlier deterministic construction in [R2492](../notes/2026-12-12-a-deterministic-height-cutoff-for-all-original-finite-selmer-depths-from-one-gaussian-ray-character.md) required the same point on its whole determining set, and made the entire residual localization map injective.

## The fields for all primes together

The curves are quadratic twists of $G_5$ by the characters of $D_1=\mathbf Q(\sqrt{685})$ and $D_2=\mathbf Q(\sqrt{1095})$. Set $F_0=KD_1D_2$. At a split study prime select just one of the two primes of $K$ over $p$, once for both curves, and take the corresponding one-dimensional residual $G_5$ character field over $K$. At an inert study prime take the full $K(G_5[p])$. Let $F$ be the compositum of these fields with $F_0$. All constituents are abelian over $K$, and
$$
                     n=[F:\mathbf Q]\le 8D .
$$
The selected coefficient of each original becomes trivial over $F$, from the quadratic twist description. It is $\mathbf F_p$ at an ordinary study prime or a copy of $\mathbf F_{p^2}$ at an inert one; the latter may also be treated as two additive coordinates. There is no requirement that an ordinary one-coordinate field be normal over $\mathbf Q$.

The CM characters of $G_5$ have fixed conductor over $K$. Their residual character fields are contained in the ray field of a fixed modulus times $p\mathcal O_K$, by the defining principal-ideal formula. Including the two fixed quadratic fields gives a common conductor over $K$ dividing a fixed ideal times $Q\mathcal O_K$. The abelian conductor–discriminant formula therefore gives
$$
                          \log |D_F|\ll n\log(2Q).
$$
These estimates use the one-coordinate degree at every ordinary prime, even if the set contains arbitrarily many such primes.

## One non-geometric class per nonempty flag

Put $W_i=E_i(\mathbf Q)/pE_i(\mathbf Q)$. By the Kummer sequences the descending flag $S_{i,m}/W_i$ is isomorphic at stage $m$ to $p^m\Sha(E_i/\mathbf Q)[p^{m+1}]$. Its positive-dimensional stages, if any, contain a common smallest positive-dimensional subspace, by finite-dimensional nesting. For each $i,p$ for which such a stage exists, choose any $z_{i,p}$ in its inverse image but outside $W_i$. Mark also a basis for each $W_i$. No parity statement is needed for this selection.

There exists an element of $G_F$ on which the selected evaluations of every rational point basis vector vanish and those of every chosen $z_{i,p}$ are nonzero in the selected coefficient. One way to verify the assertion without any coprimality assumption on the degrees of *different* study-prime fields is to enlarge temporarily to the full rational joint division field, together with $D_1,D_2$. The full joint residual translation calculation of [R2480](../notes/2026-12-12-one-fixed-rank-one-point-tests-both-original-gaussian-curves-at-every-study-prime-in-a-finite-set-with-summable-error.md) gives arbitrary evaluations on a linearly independent list in each distinct original first Selmer space. Indeed a central $-1$ in the independent Cartan factor of the chosen study prime makes restriction injective, the two quadratic twist characters separate the two originals, and absolute irreducibility generates the full matrix algebra. Different prime characteristics separate the additive translation groups. Thus we can impose zero on each old point and choose a vector with nonzero selected projection on each $z_{i,p}$. An element over this larger field is also an element of $G_F$. Projection to just one ordinary coordinate preserves the desired nonzero evaluations by this choice. At this step we use the full translation field only to prove existence of the pattern, not to estimate the least prime.

Over $F$ the indicated evaluations are ordinary homomorphisms to additive finite groups. Every $\mathbf F_p$ coordinate of a homomorphism at $p$ factors through the ray class group of $F$ of modulus $Mp^3\mathcal O_F$ for a single fixed integer $M$ covering all bad and fixed ramified primes. At a good prime away from $p$ this follows from unramifiedness of the usual Selmer class, including after base change. At a bad place of characteristic different from $p$ any order-$p$ character kills the principal units. At $v\mid p$ the local logarithm on depth $\lfloor v(p)/(p-1)\rfloor+1$ shows that the group of units of depth $3v(p)$ consists of $p$th powers. This is the conductor argument in R2492. Consequently *all the evaluations together* factor through the same ordinary ray class group of $F$ modulo
$$
                              \mathfrak m=M Q^3\mathcal O_F.
$$
An actual class of this ray class group gives the previously chosen collection of zeros and nonzeros, by Artin reciprocity and the existence of the Galois element giving them. The joint extension of $F$ used at this point is abelian, although the analogous extension over $\mathbf Q$ generally is not.

Apply Thorner and Zaman's Theorem 3.1 to that ray class with the principal ray subgroup. It supplies a degree-one prime ideal of $F$ in the class, prime to $\mathfrak m$, of norm $\ell$ with
$$
                 \log\ell\ll\log |D_F|+\log N\mathfrak m+n\log(2n)
                              \ll D\log(2Q).
$$
Here the maximal constituent conductor and the theorem's supplementary excluded-prime factor both have norm at most $N\mathfrak m$; the degrees are large outside the fixed exceptions by the open CM image. The prime is unramified over $\mathbf Q$ and splits in $K$ since $F$ contains $K$ and the chosen place has degree one. The primary source and its modulus conventions are [Thorner and Zaman, Theorem 3.1, Algebra & Number Theory 11 (2017)](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf).

## Returning to the two true point groups

At the place of $K$ below the chosen degree-one prime of $F$, each projected rational point basis value is zero and every selected $z_{i,p}$ has nonzero projected value. The completions of $K$ and $F$ in this comparison are both $\mathbf Q_\ell$. Thus no rational point can agree with any selected $z_{i,p}$ in the original local group at $\ell$. If some $U\in E_i(K)$ agreed with $z_{i,p}$ at *both* places over $\ell$, conjugation would interchange the two equalities and the actual rational point $U+\bar U$ would agree with twice its value. Multiplying by an integer inverse to two modulo $p$ contradicts the rational-point test. This proves failure of every positive stage of the corresponding flag. At every zero stage the whole subspace is $W_i$, and rational points themselves provide all the required realizations. This proves the claimed simultaneous equivalence.

The geometric phase alone forces a height lower bound. Write $t_p=1$ at split study primes and $t_p=2$ at inert ones, and $T=\prod_{p\in\mathcal P}p^{t_p}$. Degree one over $F$ makes the chosen coefficient of $G_5[p]$ rational at $\ell$ for every $p$, and the full group is rational at each inert study prime. Therefore $T\mid\#G_5(\mathbf F_\ell)$, so Hasse's estimate gives $\ell\ge(\sqrt T-1)^2$. This lower bound concerns the stated phase. The bounded common prime ensures all genuine plateaus can be read on one geometric comparison; it does not imply that either fixed curve has a plateau for infinitely many study primes.
