# R2384 — The exact dimension of a torus carrying original CM torsion at many primes and arbitrary depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-dimension-of-a-torus-carrying-original-cm-torsion-at-many-primes-and-arbitrary-depths.md)。以下保留全部证明正文。

# The exact dimension of a torus carrying original CM torsion at many primes and arbitrary depths

Let $E/\mathbf Q$ be the fixed CM curve $y^2=x^3+225$, with CM field $K$, and let $P$ be a set of sufficiently large good split primes in $[X,2X]$. Choose one prime $\pi_p$ of $K$ over each $p$. For every $p$ choose a nonempty list of positive lengths $b_{p,1},\ldots,b_{p,r_p}$ and put $m_p=\max_i b_{p,i}$. A subquotient below means any quotient of any Galois-stable subgroup of the indicated finite torsion module, with its integral action.

The least dimension of a torus $S/K$ such that $S[p^{m_p}](\overline K)$ has a subquotient
$$
                    \bigoplus_{i=1}^{r_p}E[\pi_p^{\,b_{p,i}}]
$$
at every $p\in P$ is exactly
$$
                     D=\sum_{p\in P}\varphi(p-1)
                                     \sum_{i=1}^{r_p}p^{b_{p,i}-1}.      \tag{1}
$$
For a torus over $\mathbf Q$, requiring instead the full original subquotient $\bigoplus_i E[p^{b_{p,i}}]$ at every $p$ gives least dimension $2D$. The equalities allow arbitrary finite splitting fields, including nonabelian and wildly ramified fields. The upper bounds already use quotient modules. At finite Galois level in characteristic zero this is also a statement about the corresponding finite étale group schemes.

For a general finite-image rational Artin representation, the same least dimension $D$ applies to carrying the one-sided connected characters $\psi_{p,b}$ themselves in its integral reductions. This strengthens the tame, exponent-one representation bound in [R2380](../notes/2026-12-12-one-mixed-ray-unit-and-one-mixed-class-group-for-all-study-primes-with-a-sharp-obstruction-to-linear-transfer.md) to arbitrary finite image, arbitrary invariant lattice and independent copies at different depths. These are bounds on transporting the original coefficient modules. The existence of strict Selmer classes does not assert that an arbitrary detection procedure transports such modules.

## The one-element bound including elementary divisors

Let $V$ be a finite-image rational representation with invariant lattice $L$. Suppose that $L/p^{m_p}L$ has a subquotient $B_p=\bigoplus_i\mathbf Z/p^{b_{p,i}}$ with scalar Galois action by the indicated compatible character. First take the scalar to be $\psi_p$ or its inverse on one chosen side. The joint connected linear fields at these levels have the full product of unit groups over $K$: inertia at the respective study place gives the whole local unit group and acts trivially on all other factors. Thus choose a single $\sigma\in G_K$ for which every scalar value on $B_p$ has primitive reduction modulo $p$ and generates $(\mathbf Z/p^{m_p})^\times$. The same choice is possible with both CM slots assigned a common primitive value at each $p$, since inertia on the two separate sides gives the two separate unit factors. Write $g$ for the action of this one element on $V$. It has finite order.

Fix $p$, write $n=p-1$, $m=m_p$, $b_i=b_{p,i}$, and choose a positive integer $z>1$ lifting the given primitive scalar, with $v_p(z^n-1)=1$. For $m\ge2$ the latter is forced by primitivity; when $m=1$ choose the lift modulo $p^2$ accordingly. For rational cyclotomic polynomials one has
$$
       v_p(\Phi_a(z))=
           \begin{cases}1&a=n p^j,\quad j\ge0,\\0&\text{otherwise}.
           \end{cases}                                                \tag{2}
$$
Indeed a primitive $n$th root is the residual value of $z$, and the prime-to-$p$ part of $a$ must be $n$ if its cyclotomic polynomial vanishes there. At $a=n$ factor $z^n-1$ and use that the proper-divisor factors are units. At $a=np^j$, $j>0$, use the increase by exactly one in $v_p(z^{np^j}-1)$ over the preceding level and the same prime-to-$p$ separation.

Let $a_j$ be the multiplicity of $\Phi_{np^j}$ in the rational characteristic polynomial of $g$. We claim for every $k\ge0$ that
$$
                       \sum_{j\ge k}a_j\ \ge\ \sum_i(b_i-k)_+.         \tag{3}
$$
Take the full preimage $L'$ in $L$ of the subgroup mapping onto $B_p$. It is a full $g$-stable lattice and has a $g$-equivariant surjection to $B_p$. Apply the integral operator $A_k=\prod_{0\le j<k}\Phi_{np^j}(g)$ to that lattice. Its image on $B_p$ is $p^k B_p$ by (2). Its rational image on $V$ removes exactly the selected eigenparts, since a finite-order rational operator is semisimple in characteristic zero. All these assertions hold for the actual image lattice, independently of whether the original reduction is semisimple. The quotient
$$
                         A_k L'/(g-z)A_k L'
$$
surjects onto $p^kB_p$. Its $p$-length equals $v_p$ of the determinant of $g-z$ on the rational image, hence equals $\sum_{j\ge k}a_j$ by (2). This proves (3).

Set $w_j=\varphi(p^j)$, including $w_0=1$. These weights are nondecreasing. Summing (3) with first weight one and then successive differences $w_j-w_{j-1}$ gives
$$
                  \sum_{j\ge0}w_j a_j
                    \ \ge\ \sum_i\sum_{j=0}^{b_i-1}\varphi(p^j)
                    \ =\ \sum_i p^{b_i-1}.                            \tag{4}
$$
The contributing rational factors therefore occupy at least $\varphi(n)\sum_i p^{b_i-1}$ dimensions. Across different study primes the sets of degrees indexing the polynomials, namely $\{(p-1)p^j:j\ge0\}$, are disjoint. Equality involving positive powers of distinct primes would force one study prime to divide another $q-1$, impossible in the dyadic interval; the indices $p-1$ alone are distinct. These multiplicities all occur in the characteristic polynomial of the *same* finite-order element. Adding proves the lower bound (1) for the Artin representation.

## Realization by integral lattices and actual tori

For one scalar of depth $b$, form the lattice
$$
             M_{p,b}=\mathbf Z[X]\Big/\left(\prod_{j=0}^{b-1}
                                                \Phi_{(p-1)p^j}(X)\right).
$$
It is free of rank $\varphi(p-1)p^{b-1}$. Multiplication by $X$ is an automorphism of finite order dividing $(p-1)p^{b-1}$. Choose a generator $z$ of $(\mathbf Z/p^b)^\times$ as above, and let that unit group act by sending this generator to the action of $X$. Evaluation at $X=z$ modulo $p^b$ gives a well-defined surjection from the reduction of $M_{p,b}$ to the rank-one scalar module: the product evaluated at $z$ has valuation $b$ by (2). Composing the Galois character with this integral action realizes the original scalar quotient. Direct sums attain (1) for every list at once.

For a torus, $S[p^{m_p}](\overline K)=X_*(S)\otimes\mu_{p^{m_p}}$, where $X_*(S)$ is its finite-image integral cocharacter lattice with coefficients reduced to the appropriate exponent. Untwisting by the cyclotomic character changes the connected $\psi_p$ to $\bar\psi_p^{-1}$ by the Weil pairing. This is the inverse primitive character on the opposite division slot. Thus the lower bound applies. Conversely use exactly the lattices just constructed with the character $\bar\psi_p^{-1}$. Galois descent for tori realizes their direct sum as the cocharacter lattice of a torus over $K$. Tensoring the quotient with $\mu_{p^{b}}$ restores $E[\pi_p^b]$.

Over $\mathbf Q$, restrict any candidate torus to $K$. The untwisted full $E[p^b]$ has both scalar characters $\psi_p^{-1}$ and $\bar\psi_p^{-1}$. Choose the single $\sigma\in G_K$ with both taking the same primitive value at every $p$. Then (3) sees two copies of each given length, proving the lower bound $2D$. For the upper bound take restriction of scalars from $K$ of the optimal one-slot torus. Induction is exact on these finite modules. The induced connected slot is the full $E[p^b]$ over $\mathbf Q$, since restriction to $K$ splits into the two lines and complex conjugation exchanges them. This proves the two equalities.

## What wild inertia alone costs

There is also a local Artin conductor lower bound for the characteristic-zero lattice representation. State it first for the Artin version on its connected place. Write $a_\pi(V)$ for the conductor exponent and $n=p-1$. Then
$$
 a_\pi(V)\ \ge\ \varphi(n)\sum_i\left(
            p^{b_i-1}+\sum_{a=1}^{b_i-1}(p^{b_i-a}-1)\right).           \tag{5}
$$
For the one-slot torus apply (5) to its cocharacter representation at the opposite place. For a rational torus carrying a whole copy, each of the two places after restriction to $K$ has one ramified slot; the two-copy argument concerns global dimension.

Indeed for the tame conductor term choose one element of inertia with primitive full scalar. All eigenfactors counted by (4) are nontrivial, so their dimensions lie outside $V^I$. For the wild term let $a-1<u<a$ with $1\le a<m$, in the upper numbering filtration. Local reciprocity for the height-one character gives $\psi_p(I^u)=1+p^a\mathbf Z_p$ modulo $p^m$. Work in a finite local quotient containing both the representation and the level-$m$ character. Lift a primitive tame scalar to an element $\tau$ of order prime to $p$ in inertia, using a complement to wild inertia. Choose $\xi\in I^u$ whose scalar has principal part of valuation $a$. For $g=\tau\xi$ the scalar lift $z$ has primitive residual $n$th root and $v_p(z^n-1)=a$. Thus (2) changes only by giving $\Phi_n(z)$ valuation $a$ in place of one. On $V^{I^u}$ the operator $g$ is just $\tau$, so every eigenfactor $\Phi_{np^j}$ with $j>0$ is outside this invariant space. Apply the argument of (3) after killing $\Phi_n$ and the first $k$ positive-$j$ factors. The remaining multiplicities have sum at least $\sum_i(b_i-a-k)_+$. Weighting now from $j=1$ gives their total dimension at least
$$
                    \varphi(n)\sum_i(p^{(b_i-a)_+}-1).
$$
This is a lower bound on $\operatorname{codim}V^{I^u}$. Integrating over these unit intervals and adding the tame term proves (5). The displayed dimension bounds are exact. Formula (5) is a necessary conductor bound; the explicit cyclic realization has local conductor exponent $\varphi(n)\sum_i\sum_{j=0}^{b_i-1}(j+1)\varphi(p^j)$.

The mixed quadratic field of [R2380](../notes/2026-12-12-one-mixed-ray-unit-and-one-mixed-class-group-for-all-study-primes-with-a-sharp-obstruction-to-linear-transfer.md) already has a whole-primary class-group upper bound for a positive fraction of the study primes. Its norm torus and other low-dimensional tori cannot absorb the original elliptic coefficients linearly at the required depths. An arithmetic transfer through ideals, cycles or nonlinear operations would need more than such a subquotient of the torsion of a torus.