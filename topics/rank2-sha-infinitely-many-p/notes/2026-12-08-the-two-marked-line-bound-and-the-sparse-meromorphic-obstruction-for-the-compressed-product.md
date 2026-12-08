# The two marked split lines and the meromorphic radii of the compressed Hamilton product

## A square-root bound from the two marked lines at every split prime away from the shell norm

Use the original Hurwitz shell $\mathcal P(N)$ and the $K^1$-valued product $U_N$ for $E_{225}$, with $N$ prime to $30$. For each split good prime $\ell=\lambda\bar\lambda$ outside the fixed old level with $\ell\nmid N$,
$$
 |v_\lambda U_N|\ll_f \sqrt N\,\tau(N)\prod_{r\mid N,\ r\ {\rm prime}}(1+r^{-1})\left(1+\frac{\log(2N)}{\log\ell}\right).
 \tag{1}
$$
The bound concerns the valuation at a split place of the original algebraic product. At $N=p^{2m}$ the inert study prime $p$ is distinct from every place in (1).

Let $H$ be the fixed finite group of old maximal-order units modulo a sufficiently small normal subgroup on which the class table is constant. Quotient out scalars on which the weight and central character are trivial. Write $w(s)$ for the integer coordinate of the fixed form at the old tuple $s$, so that the summand at $q$ has coefficient $W(q)=w(q_{\rm old}^{-1})$. Keep the fixed group $\Gamma=\mathcal H^\times$ of 24 Hurwitz units in averages, including its two central elements. At the split place choose the ordinary integral basis giving the matrix
$$
 q=x+by\ \longmapsto\
 \begin{pmatrix}x_+&-2y_-\\y_+&x_-\end{pmatrix},\qquad
  x_+=x_\lambda,\quad x_-=x_{\bar\lambda},
 \tag{2}
$$
and similarly for $y$. Since $\ell\nmid N$, this matrix is an integral unit. For $u=[a:b]$ in $\mathbf P^1(\mathbf Q_\ell)$ set $s_\ell(u)=v_\ell(a)-v_\ell(b)$ wherever both entries are nonzero. The two columns of (2) give
$$
 s_\ell(q\infty)+s_\ell(q0)=v_\lambda x-v_{\bar\lambda}x-v_\lambda y+v_{\bar\lambda}y .
 \tag{3}
$$
If $x$ or $y$ vanishes, the summand has weight zero in the original table. For the other terms each column is primitive over $\mathbf Z_\ell$. Its positive contribution at depth $h$ is the indicator of reduction to zero modulo $\ell^h$, and its negative contribution is the indicator of reduction to infinity modulo $\ell^h$. Only $O(1+\log(2N)/\log\ell)$ depths enter because the positive integral norms of $\delta x,\delta y$ are at most $3N$.

Put $P_h=\mathbf P^1(\mathbf Z/\ell^h)$ and $J_h=|P_h|=(\ell+1)\ell^{h-1}$. Use probability measure on the finite class set
$$
 X_h=(H\times P_h)/\Gamma,\qquad
 (s,t)\longmapsto(s\gamma^{-1},\gamma t)\quad(\gamma\in\Gamma).
$$
Its measure is the pushforward of normalized counting measure. One may work with the finite scalar quotient of $H$ already chosen. The definite double-coset description follows from class number one for the maximal order. At $\ell$ a depth-$h$ line has the inverse image of its stabilizer modulo $\ell^h$ as level; all other good levels are spherical. To check the orientation, representing an adelic class by old components $s$ and a good marked line $t$ in the inverse-coordinate model sends a diagonal rational unit to $(s\gamma^{-1},\gamma t)$. For $(N,30\ell)=1$ the cyclic Hecke operators therefore act by
$$
 T_N u(s,t)=\frac1{24}\sum_{q\in\mathcal P(N)}
                u(sq_{\rm old}^{-1},q_\ell t).
 \tag{4}
$$
Equivalently a right ideal of norm $N$ is principal, and changing its generator on the relevant unit side enumerates the entire set of 24. With (4) one may use left ideals or take conjugate generators to express the right-ideal convention. The sum of all primitive elements agrees. Central normalizations of the local Hecke operator use trivial character.

Let $A_h$ be the $\Gamma$-average of the function $w(s)(1_{t=0}-1_{t=\infty})$ on $H\times P_h$. It has norm at most $\|w\|_\infty\sqrt{2/J_h}$. It is orthogonal to the one-dimensional automorphic characters: they factor through reduced norm, and at $\ell$ the stabilizer's determinants surject onto $\mathbf Z_\ell^\times$ since a diagonal matrix in a basis of the fixed line can have any such determinant. Thus these characters are independent of $t$ at a fixed old argument, and the two flags have equal mass. This argument also applies after $\Gamma$-averaging. Evaluation at any point of $X_h$ has norm at most $\sqrt{|H|J_h}$, since its orbit has at least one representative. Both constants refer to the same probability measure.

In the orthogonal complement of the characters the finite space is a direct sum of weight-two cuspidal Jacquet--Langlands transfers with the indicated old and $\ell$ levels. At all primes dividing $N$ the local representations are unramified and tempered by the weight-two Ramanujan bound. For a prime $r$ let the unnormalized Satake roots have absolute value $\sqrt r$. The sphere operator of exponent $k\ge2$ has eigenvalue $H_k-H_{k-2}$ where $H_k$ is the complete degree-$k$ polynomial in the Satake roots, and sphere one has eigenvalue $H_1$. This follows either by removing the imprimitive sublattices in the ordinary Hecke sum or by the spherical recurrence. Its norm is at most $(k+1)r^{k/2}(1+r^{-1})$. Distinct local spheres multiply; the spherical operators commute and are normal. Their operator norm on this full cuspidal complement is therefore bounded by $\sqrt N\,\tau(N)\prod_{r\mid N}(1+r^{-1})$, independently of the number of oldforms and of $h$.

For $t=0,\infty$ apply these norm estimates at $(1,t)$ to $T_N A_h$. Its value equals $1/24$ of the original weighted flag difference for that column, since replacing $q$ by $\gamma q$ permutes all the primitive elements in (4). The factors $\sqrt{J_h}$ and $1/\sqrt{J_h}$ cancel. Adding the two column estimates at each depth and then summing (3) proves (1). This level estimate does not bound the valuation at the inert prime of the full normalized logarithm.

The definitions of the cyclic norm shell, its two marked lines and the level-one ideal classes are those of [the fixed rational Hecke source](2026-12-08-a-fixed-rational-hecke-source-for-the-hamilton-products-and-the-finite-euler-factors-of-their-split-divisors.md), sections on the old data and the Hecke action. For the spectral bound we use Jacquet and Langlands, *Automorphic forms on GL(2)*, Chapter III, §§14–16, followed by the weight-two Eichler–Shimura relation and purity for the first cohomology of a smooth projective modular curve at its good primes (Deligne, *La conjecture de Weil I*, Theorem 1.6). [Jacquet–Langlands](https://doi.org/10.1007/BFb0058988) · [Deligne](https://doi.org/10.1007/BF02684373).

## Meromorphic continuation of the compressed Euler product at split places

Use the two fixed products of [the inert-radius calculation](2026-12-08-exact-inert-radii-of-two-rational-euler-products-and-the-loss-at-split-primes.md). Thus $G=\prod_{d\ge1}(1-z^d)^{b_d}$ with $b_d=t_{dI(d)}/d^4$ away from the old primes, zero otherwise. For the Euler derivative $\Theta=z\,d/dz$ the sign convention here is
$$
 -\Theta G/G=\sum_{n\ge1}L_n z^n,\qquad L_n=\sum_{d\mid n}d b_d .
 \tag{1}
$$
At every sufficiently large good split prime $\ell$, the germ $G$ has no zeros or poles in any centered open disk of radius at most one to which it extends meromorphically. If its Taylor radius is below one, this is also its maximal centered meromorphic radius. This statement allows the possibility of radius zero, with no meromorphic extension on a positive disk.

Fix such an $\ell$. For any fixed positive integer $c$ and any split rational prime $q_0$ one has $I(d)\le I(c)$ at every $d\mid c q_0^j$. The estimate $|v_\lambda U_N|\ll_\epsilon N^{2/3+\epsilon}$ applies even if $\ell\mid N$. Hence for every $n=cq_0^j$,
$$
 v_\ell(L_n)\ge-O_{\epsilon,c,\ell}(n^{2/3+\epsilon}+\log(2n)).
 \tag{2}
$$
Indeed the same lower bound applies to every term $d b_d$: the trace-difference valuation is at least $-|v_\lambda U_{dI(d)}|$ and division by $d^4$ costs only $O(\log(2n))$. This proof does not require (2) for all $n$ with an absolute constant. In particular choose $\epsilon<1/3$.

Suppose a meromorphic extension has a zero or pole at absolute value $\rho<1$ in its open disk of definition. Choose the least such absolute value. It exists since a meromorphic function has only finitely many zeros and poles in any strictly interior closed disk and the constant term is one. List the distinct points there as $\alpha_1,\ldots,\alpha_s$, with nonzero signed integer multiplicities $m_i$ (positive for zeros). Work over $\mathbf C_\ell$. On a slightly larger closed disk of radius $r_1>\rho$ strictly inside the extension disk, with no further such points, one has
$$
 G=\prod_i(1-z/\alpha_i)^{m_i}\,V,\qquad V,\,1/V\text{ analytic on that disk}.
$$
The germ identity (1) now gives $L_n=\sum_i m_i\alpha_i^{-n}+E_n$, where $-\Theta V/V=\sum E_n z^n$ and $|E_n|_\ell=O(r_1^{-n})$. In particular $\alpha_1^n E_n\to0$.

Let $w_i=\alpha_1/\alpha_i$. These are units of $\mathbf C_\ell$. Their residues all belong to $\overline{\mathbf F}_\ell$ and have finite orders. Choose a split rational prime $q_0\ne\ell$ that is one modulo $\ell$, modulo 3, and modulo each of these orders. Dirichlet's theorem supplies it. For every fixed $c\ge1$, along the positive integers $n_j=cq_0^{\ell^j}$ one then has $w_i^{n_j}\to w_i^c$ for every $i$. For the residue-field roots this is equality at each stage. On the principal units it follows from $q_0^{\ell^j}\to1$ in $\mathbf Z_\ell$ and the continuity of integral powering of a fixed principal unit. The latter holds even for nonalgebraic arguments in $\mathbf C_\ell$: iterated $(1+x)^\ell$ with $|x|_\ell<1$ tends to one, by the binomial valuation bound, and after finitely many iterations it is in the exponential domain. Thus no field-degree hypothesis on the meromorphic extension is needed. Alternatively if it is defined over a finite extension then the finitely many points on that circle are algebraic over it by Weierstrass preparation on a slightly larger rational-radius disk.

Since $\rho<1$, (2) gives $\alpha_1^{n_j}L_{n_j}\to0$. Taking the limit in the factored logarithmic derivative gives
$$
 \sum_{i=1}^s m_i w_i^c=0\qquad(c=1,\ldots,s).
$$
The $w_i$ are distinct nonzero elements. This Vandermonde matrix is invertible, a contradiction. In particular the argument applies to signed multiplicities even if the sum of the multiplicities on the least circle is zero.

On any closed radius $r<\min(1,R_\ell(G))$ in the value group the Gauss norms of $G$ and $G^{-1}$ are therefore one. From (1), $|L_d|_\ell\le r^{-d}$, so for $\ell\nmid n$ Möbius inversion gives $|b_n|_\ell\le r^{-n}$. If $v_\ell(b_n)=-b<0$ this implies
$$
 R_\ell(G)\le \ell^{-b/n}.
 \tag{3}
$$
This inequality includes the radius-zero case. It concerns $G$ itself, independently of the radius of a possible inverse function in an algebraic coordinate.

Now use [the prime diagonal theorem](2026-12-08-a-density-one-set-of-prime-diagonals-with-many-split-prime-divisors-of-the-original-hamilton-product.md) at depth $m=1$. For a relative-density-one set of the inert primes in its fixed progression, at the compressed index $n=p$ there are $\gg p^2/(\log p)^2$ distinct good split primes $3p^2/2<\ell<3p^2$ with $v_\lambda V_{p^2}=18d_0\ne0$ at one place over $\ell$. Since $U_{p^2}=V_{p^2}^2$, these satisfy $v_\ell(b_p)=-36|d_0|$. Thus the sum of $\log^+(1/R_\ell(G))$ over the primes in this single shell is $\gg p/\log p$. More generally, for all sufficiently large real $Y$,
$$
 \sum_{\substack{\ell\le Y\\\ell\ {\rm split}}}\log^+(1/R_\ell(G))
 \gg \frac{\sqrt Y}{\log Y}.
 \tag{4}
$$
Take an admitted prime in $[X,2X]$ with $X=\sqrt{Y/12}$; it exists by the prime number theorem in the fixed progression and the exceptional-set estimate. Summing the bound (3) from that one prime proves (4), with no count of repeated divisors across different shells. These split-place estimates constrain the global radius budget while leaving the inert $p$-adic derivative undetermined.
