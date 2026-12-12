# R2693 — Every split angular product from periodic directions of norm at most the square root of three halves times the prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-every-split-angular-product-from-periodic-directions-of-norm-at-most-the-square-root-of-three-halves-times-the-prime.md)。以下保留全部证明正文。

# Every split angular product from periodic directions of norm at most the square root of three halves times the prime

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, $M=720$. Keep the entire integer table $w(v,w;\pi)$ of [the split direction product](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md), using $\pi\equiv1\bmod3$ of prime norm $q$. To avoid a clash of letters write $f_\pi(D)$ for the integer attached to the quaternion matrix
$$
       D=D(v,w)=\begin{pmatrix} v&-\bar w\\ w&\bar v\end{pmatrix}
         \in\mathscr R,\qquad \operatorname{nr}(D)=N(v)+N(w).
$$
Here $\mathscr R$ consists of all these matrices and $D^\dagger$ is the adjugate. The fixed table uses only $D,\pi$ modulo $M$. For norm $q$ it reads $w_q(j)$ on the line $(1,j)$ modulo $(\pi)$. We retain the genuine raw product $Z_q=\prod_{j\in\mathbf F_q^\times}j^{w_q(j)}$ and the starred product $Z_q^*=Z_q^{a_q(A)-\delta_q-\bar\delta_q}$ of that calculation.

A direction $x=b/a\in K^\times$ is written with relatively prime $a,b\in\mathcal O$ up to common units. Its height here is $m(x)=N(a)+N(b)$. There is a finite integer function $W_x$ on the primary unit residues modulo $M m(x)\mathcal O$, specified below by matrices of norm **only** $m(x)$ and the old table. For all sufficiently large split primes $q$ one has
$$
 Z_q=\prod_{x\in\mathcal D(q,\pi)}(x\bmod\pi)^{W_x(\pi)},\qquad
              m(x)\le\sqrt{3q/2}\quad(x\in\mathcal D(q,\pi)).        \tag{1}
$$
The set $\mathcal D(q,\pi)$ contains **every** direction $m(x)<\sqrt q$. These directions are pairwise distinct after reduction and comprise
$$
             \left(\frac{\pi_{\mathbf R}^2}{9\zeta_K(2)}+o(1)\right)
                              (q-1)                                  \tag{2}
$$
of the labels, where $\pi_{\mathbf R}$ is the circle constant and $\zeta_K$ is the Dedekind zeta function. The rest are a precisely specified subset of the narrow annulus $\sqrt q<m(x)\le\sqrt{3q/2}$. In particular the entire product lifts to an element of $K^\times$ supported at prime ideals of norm at most $\sqrt{3q/2}$, using fixed periodic weights for every direction. This also holds after applying the star exponent. The only $q$-dependent selection of directions occurs in the annulus.

## Reciprocal calculation at one direction

Fix $a,b$, put $B=D(a,b)$ and $m=\operatorname{nr}(B)$. For a residue $z\bmod mM$ prime to $mM$ and primary, run through $C\in\mathscr R$ of norm $m$, retaining those for which
$$
                     B\begin{pmatrix}\bar z&0\\0&z\end{pmatrix}C
                                  \equiv0\pmod{m\mathcal O}.         \tag{3}
$$
Read $f_z$ on the matrix on the left divided by $m$, using only its reduction modulo $M$. This is well defined with any lift of $z$; in particular no inversion of $m$ at an old prime is used. This is $W_x(z)$.

To verify existence and independence, first take $z=\pi$ of sufficiently large rational prime norm $q$, so that $a,b$ are units modulo $(\pi)$. Choose a norm-$q$ matrix $D=D(v,w)$ of the prescribed image line. Such matrices give all lines by the image-ideal construction of the split direction product. Its second entry $-bv+aw$ after left multiplication by $B^\dagger$ is divisible by $\pi$. The first entry $\bar a v+\bar b w$ is divisible by $\bar\pi$: the second column of $D$ belongs to the same image line modulo $\pi$, so $a\bar v+b\bar w=0\bmod\pi$. Therefore
$$
                 C=\begin{pmatrix}1/\bar\pi&0\\0&1/\pi\end{pmatrix}
                                  B^\dagger D
$$
belongs to $\mathscr R$ and has norm $m$. Conversely, from any $C$ in (3) with $z=\pi$ one gets the integral norm-$q$ matrix
$$
             D=\frac1m B\begin{pmatrix}\bar\pi&0\\0&\pi\end{pmatrix}C .
                                                                    \tag{4}
$$
Modulo $\pi$ it has image in the required line and rank one since its determinant has valuation one. Thus the readout is independent of $C$. Every admissible $z$ has a prime generator $\pi$ in its residue class with arbitrarily large prime norm by the ray class theorem (take a degree-one prime ideal and adjust its generator by a unit). As the condition and the reading are both residue conditions, this proves the assertion for the whole finite table. It gives independence of primitive representatives of $x$ as well. The same proof gives
$$
              w_q(x\bmod\pi)=W_x(\pi)
                    \quad\text{if }q\nmid m,\quad \pi\nmid ab,       \tag{5}
$$
even when $x$ was chosen after $q$. In particular the identity primary residue always gives $W_x(1)=0$: use $C=B^\dagger$ and the identity old matrix, whose value is zero by the zero target center.

## The complete height window

For a label $j\in\mathbf F_q^\times$ the pairs $(a,b)$ with $b\equiv ja\bmod\pi$ form a free rank-two $\mathcal O$-lattice $\Lambda_j$ of determinant ideal $(\pi)$. Choose a nonzero shortest vector $v$ in the standard Hermitian norm, with squared length $m$. It is primitive in the lattice and can be completed to a basis $v,u$, since $\mathcal O$ is Euclidean. Replace $u$ by $u-cv$ with $c\in\mathcal O$ nearest to its projection coefficient on $v$. The Eisenstein lattice has covering radius $1/\sqrt3$, by its unit-side equilateral triangles. Since the squared Hermitian area of this basis is $q$,
$$
                   m\le\|u-cv\|^2\le m/3+q/m .
$$
This proves $m\le\sqrt{3q/2}$. In particular $m<q$ for the primes in question. Neither coordinate can be zero or a multiple of $\pi$, since otherwise both coordinates would be multiples of $\pi$. Any nonunit common factor would then be prime to $\pi$ and could be divided out while preserving the congruence, contradicting minimality. Thus the shortest vector also gives a primitive pair in the ambient $\mathcal O^2$.

Use the direction from any such shortest vector, breaking ties by a fixed ordering of $K$. Doing this once for each $j$ defines $\mathcal D(q,\pi)$. Alternatively enumerate primitive directions up to the displayed bound and keep the first in each fiber in increasing height with the same tie rule. Two different directions in one fiber have nonzero determinant divisible by $\pi$, hence the product of their heights is at least $q$ by the Hermitian determinant inequality. In particular no two directions of height below $\sqrt q$ can collide; no such direction can lose to a shorter one. Equality of a height with $\sqrt q$ is impossible. This proves the asserted selection rule. Applying (5) proves (1) term by term, including in fibers with ties.

For the asymptotic count, $\mathcal O^2$ has real covolume $3/4$ and the volume of the four-ball of squared radius $H$ is $\pi_{\mathbf R}^2 H^2/2$. The ordinary fundamental-cell comparison therefore counts its nonzero lattice vectors up to this height as $2\pi_{\mathbf R}^2H^2/3+O(H^{3/2}+1)$. To count primitive pairs use ideal Möbius inversion. The common ideal is principal, and multiplication by its generator scales height by its norm. The summed error is $O(H^{3/2})$ since $\zeta_K(3/2)<\infty$ and there are $O(H)$ ideals of norm at most $H$ by the planar lattice count. Extending the main term to the full zeta reciprocal costs $O(H)$. Divide by the six units and remove the two axis directions. This proves (2), with error $O(q^{3/4})$.

Finally each factor $x=b/a$ in the global lift has prime support of norm at most $m$. Its absolute logarithmic height is at most $\frac12\log m$ by primitivity. Thus the lift in (1) has height $O(q\log q)$ with a fixed constant, and its **support bound** is unchanged by the star exponent. This replaces the norm-$q$ search in the input by a collection of smaller periodic tests. To prove infinitude one must still force unbounded prime support for the orders of the reductions of the full starred product. The support of a lift in $K^\times$ and the prime divisors of the multiplicative order after reduction are different data.
