# R2258 — The sharp cubic bound for how many cyclic fields kill one usual class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-sharp-cubic-bound-for-how-many-cyclic-fields-kill-one-usual-class.md)。以下保留全部证明正文。

# The sharp cubic bound for how many cyclic fields kill one usual class

Fix $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and a sufficiently large $p$ split in $F$ and the CM field. Let
$$
 T=\Sha(E/\mathbf Q)[p^\infty],\quad
 \delta=\operatorname{corank}T>0,\quad r=1+\delta,\quad
 w=\tfrac12\ell(T/T_{\rm div}).
$$
For $b\ge1$ take **any** $z\in T_{\rm div}$ of order $p^b$ and put $B=b+w$. Use the full-spectrum fields $D/F$ of group $C_{p^B}^2$ with the [tridiagonal prescription](../notes/2026-12-12-a-full-bicyclic-heegner-spectrum-and-the-triangular-growth-of-the-actual-point-index.md) and with the free positive Pfaffian direction avoiding the old plane at all residual slopes, as in the [simultaneous cyclic calculation](../notes/2026-12-12-simultaneous-optimal-cyclic-point-norms-and-a-permutation-of-all-divisible-directions.md). Allow all choices of the free basis satisfying this condition.

**Theorem.** The largest number of cyclic degree-$p^B$ subfields $C/F$ in a single such $D$ with $\operatorname{res}_{C/\mathbf Q}z=0$ is
$$
 \boxed{\quad p^B \rho_3(b),\qquad
 \begin{aligned}
   \rho_3(3k)&=p^{-k},\\
   \rho_3(3k+1)&=3p^{-k-1},\\
   \rho_3(3k+2)&=(1+p^{-1})p^{-k-1}.
 \end{aligned} \quad}                                               \tag{1}
$$
This counts fields, without multiplicity from the choice of a generator. The total number available is $p^B+p^{B-1}$. Equality in (1) can be realized with **every** field being counted having $D/C$ everywhere unramified and completely split above all conductors, the bad primes and $p$. The exponent $2b/3+O(1)$ in the count after removal of $p^w$ is independent of $\delta$.

In fact in an affine chart containing all the successful residual directions, the successful inputs modulo $p^b$ are contained in the root set of a product of three monic linear polynomials modulo $p^b$. Conversely every prescribed such product can be realized with **exactly** its root set, with the point at infinity excluded. To have all the above splitting properties it suffices to take the three roots to be units in the chosen affine coordinate on disjoint axes.

## The fiber lies over a plane of projective dimension two

Write $V$ for the positive compact Selmer lattice, $W\subset V$ for the saturated old rational point plane and $Z=V/W$ for the Tate module of $T_{\rm div}$. These have ranks $r+1,2,r-1$ respectively. Take a primitive lift $z_0\in Z$ of $z$ at level $b$. Write $H(u,v)\in V[u,v]$ for the free degree-$r$ Pfaffian vector after removal of $p^w$. Its coordinates are an integral basis of binary forms of degree $r$. The cyclic calculation (5a) gives the following precise incidence criterion for the subfield with row $[u:v]$:
$$
             H(u,v)\ \in\ L+p^b V,\qquad
                L=\{x\in V:x\bmod W\in\mathbf Z_p z_0\}.             \tag{2}
$$
Indeed $H$ projects to a primitive vector in $Z$ by our choice of family, and the entire kernel on the divisible subgroup is its line at depth $b$. The lattice $L$ is a direct summand of rank three. Reduction of projective rows from level $B$ to $b$ has fibers of cardinality $p^w$. We need only count successful rows at level $b$.

Modulo $p$ at most three distinct directions can satisfy (2). Four distinct degree-$r$ Veronese values are independent for $r\ge3$: for each value take the product of linear forms vanishing at the other three, extending to degree $r$ by linear factors nonzero at that value. This proves independence without any upper bound on $r$. Thus a projective integral change can make all the successful residues finite. Work in the chart $[1:t]$. After an integral change of basis of $V$ the vector $H(1,t)$ is
$$
                             h(t)=(1,t,\ldots,t^r).
$$

## Divided differences at close rows

Choose one integral representative for each successful $t\bmod p^b$, forming a finite set $U$. If it is empty the upper bound is immediate. Choose $t_1\in U$ arbitrarily. Having chosen $t_1,\ldots,t_j$, select $t_{j+1}$ minimizing
$$
                     v_p\left(\prod_{i=1}^j(t-t_i)\right)
                         \quad(t\in U)
$$
as long as this minimum is less than $b$. If the procedure stops with $j\le3$, the monic product so far vanishes everywhere on $U$ modulo $p^b$. Extra monic linear factors may be added to reach degree three.

Suppose instead that four points have been selected. For $0\le j\le3$ take the vector Newton coefficient $h[t_1,\ldots,t_{j+1}]$. These are integral, for example by successive division of each monomial by the monic linear factors. In coordinates of degrees less than $j$ this vector is zero, and in degree $j$ it is one. They are therefore independent modulo $p$.

Project to the free quotient $V/L$. We claim each of those four images is zero modulo $p$. More precisely the $j$th projected coefficient is divisible by $p^{b-c_j}$ where
$$
                   c_j=v_p\left(\prod_{i=1}^j(t_{j+1}-t_i)\right)<b,
                   \qquad c_0=0 .
$$
For $j=0$ this is (2). In Newton's expansion at $t_{j+1}$ all previous terms project to zero modulo $p^b$: their coefficients satisfy the induction bound and their products have valuation at least the corresponding $c_i$ by the minimizing choice. The full value projects to zero modulo $p^b$ by (2). Dividing the remaining term by its product gives the claim. Now four independent reductions would belong to a space of dimension three. This proves the cubic containment even for arbitrarily close directions.

## Exact realization

Choose any split monic cubic $g(t)$ and write $G(u,v)=u^3g(v/u)$. In the coordinates of $Z$ starting with $z_0$, require the degree-$r$ image of $H$ to be the list
$$
           u^r,\qquad G(u,v)u^{r-3-i}v^i\quad(0\le i\le r-3).        \tag{3}
$$
These $r-1$ forms are independent modulo $p$. The last $r-2$ have their highest powers of $v$ in successive degrees $3,\ldots,r$ with coefficient one, and the first is $u^r$. Adjoining $u^{r-1}v,u^{r-2}v^2$ gives a basis over $\mathbf Z_p$. The list has no common residual projective zero since $G(0,1)=1$. Thus the free basis can be placed as required, up to a common unit. For integral precision use the [disjoint integral prescription](../notes/2026-12-12-integral-prescription-of-the-two-first-tame-blocks-with-disjoint-conductors.md): in the free coordinates the tridiagonal minors form a fixed integral basis, independently of all higher graph terms. This is exactly the same free change of coordinates used in [the point norm calculation](../notes/2026-12-12-how-many-cyclic-subfields-are-needed-for-the-first-two-old-point-norms.md).

In this prescription condition (2) holds precisely at finite rows where $g(t)\equiv0\bmod p^b$. At infinity modulo $p$ the last entry in (3) is a unit and excludes that disk. For three unit roots every successful row has both coefficients units; disjointness and mutual splitting then give the asserted local properties over all of these fields at once.

## Counting cubic roots

Give $\mathbf Z_p$ mass one and let $\rho_j(b)$ denote the largest measure on which a product of $j$ monic linear factors over $\mathbf Z_p$ has valuation at least $b$, setting $\rho_j(b)=1$ for $b\le0$. For $b>0$ partition the roots, with multiplicity, by their residues. In a disk containing $m$ roots the product acquires exactly $m$ fixed factors of $p$ on scaling that disk back to $\mathbf Z_p$, together with the scaled degree-$m$ product and a unit from all other roots. The different disks can be optimized independently. Thus $\rho_1(b)=p^{-b}$ and
$$
 \begin{split}
 \rho_2(b)&=\max\{p^{-1}\rho_2(b-2),\ 2p^{-b}\},\\
 \rho_3(b)&=\max\{p^{-1}\rho_3(b-3),\
                    p^{-1}\rho_2(b-2)+p^{-b},\ 3p^{-b}\}.
 \end{split}                                                        \tag{4}
$$
The quadratic values for $b=2j,2j+1$ are $p^{-j},2p^{-j-1}$. For the cubic the first three positive values are $3/p,1/p+1/p^2,1/p$. For $b\ge4$ the first term of the cubic maximum attains it. Indeed $p^{-1}\rho_2(b-2)=\rho_2(b)$ there. For $b=4,5,6$ the first term is respectively $3/p^2,(1+1/p)/p^2,1/p^2$, at least both alternatives. Increasing $b$ by three multiplies the proposed first value by $1/p$, whereas $\rho_2(b)$ decreases by a factor at least $p$ and $p^{-b}$ decreases by $p^3$. This proves (1) by induction, with the factor $p^B$ accounting for the cardinality of the finite chart through depth $B$.

To attain the values, at $b=3k$ take the triple root $1$. At $b=3k+1$ take $1,1+p^k,1+2p^k$ and at $b=3k+2$ take $1,1,1+p^k$. All are units since $p\ge5$. Repeated application of the single-disk scaling and then the indicated residual partition gives equality.

For example, if $b=3k>0$ the complete fiber can be exactly the rows $[1:t]$ with $t\equiv1\bmod p^k$. Their common intersection field is the cyclic field at depth $k$, since two such rows can differ by exactly $p^k$ times a unit. Indeed the character lines generated by those two rows intersect in the common subgroup of order $p^k$, and every other row in the disk also contains it. The class still has order $p^{3k-\max(k-w,0)}$ over that intersection field: the kernel there has order $p^{\max(k-w,0)}$ on the divisible part by (5a) and its line is the reduction of the same direction. Over each individual field it vanishes. This discrepancy can occur at arbitrary depth if the original corank is positive. Neither the count nor the attainable discrepancy by itself proves that such a corank occurs or excludes it at any given study prime.