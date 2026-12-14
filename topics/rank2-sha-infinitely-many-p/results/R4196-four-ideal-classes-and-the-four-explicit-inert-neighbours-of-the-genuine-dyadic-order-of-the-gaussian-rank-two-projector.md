# R4196 — Four ideal classes and the four explicit inert neighbours of the genuine dyadic order of the Gaussian rank-two projector

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-four-ideal-classes-and-the-four-explicit-inert-neighbours-of-the-genuine-dyadic-order-of-the-gaussian-rank-two-projector.md)。以下保留全部证明正文。

# Four ideal classes and the four explicit inert neighbours of the genuine dyadic order of the Gaussian rank-two projector

Let $K=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, $j^2=-1$, $ja=\bar a j$ and $t=(1+i)^3$. The positive quaternion algebra is Hamilton's algebra $B=K+Kj$. The genuine dyadic displacement $8$ of the [two-colour $E_{-39}$ test](../notes/2026-12-14-the-complete-inert-three-table-removes-the-tame-trace-and-its-odd-part-is-exactly-one-half-of-the-original-gaussian-derivative.md) and the [one-colour $E_{17}$ test](../notes/2026-12-14-the-gaussian-rank-two-quartic-block-has-a-one-sided-triple-product-and-an-exact-dyadic-eight-projective-trace.md) gives the order
$$
           R=\mathcal O+t\mathcal O j,\qquad
          \operatorname{nrd}(b+ta j)=Nb+8Na .
$$
This order is locally maximal at all odd primes. Its locally principal right ideal class set has four vertices. Explicit representatives, specified by their left multiplier at two and the identity elsewhere, are
$$
 g_0=1,\qquad g_1=1+2j,\qquad g_+=1+(1+i)j,\qquad g_-=1+(1-i)j.        \tag{1}
$$
The first two have positive genus sign and the last two negative sign. Each left order has four units. For an odd prime $\ell$ which splits in $K$, its Brandt matrix on **each** of the two same-sign blocks is
$$
          \frac{\ell+1}{2}J+a_\ell(E_1)\left(I-\frac12 J\right),
          \qquad J=\begin{pmatrix}1&1\\1&1\end{pmatrix}.                  \tag{2}
$$
The other blocks are zero. For inert $\ell$ both opposite-sign blocks equal $(\ell+1)J/2$, and the same-sign blocks are zero. In particular the coefficient at three comes from two actual arrows to each opposite vertex.

## Classes and their stabilizers

Let $\mathcal H$ be the Hurwitz order. The Lipschitz order has index two in $\mathcal H$, and $R$ has index eight in the Lipschitz order. Thus the reduced discriminant of $R$ is $32$. At two its residue in $\mathbf F_4=\mathcal H_2/\operatorname{rad}(\mathcal H_2)$ is exactly $\mathbf F_2$. The proportions of units in these two additive lattices are respectively $1/2$ for $R_2$ and $3/4$ for $\mathcal H_2$. In particular $[\mathcal H_2^\times:R_2^\times]=24$. The Hurwitz order is norm-Euclidean, with one ideal class and twenty-four units. Comparing compact volumes shows that the mass for $R$, with weights $1/[R_I^\times:\{\pm1\}]$, is $24/12=2$. Equivalently the $24$ local unit cosets are acted on by the twelve projective Hurwitz units and orbit-stabilizer gives this mass. These class and norm conventions are also described in [Voight, *Quaternion Algebras*, Chapters 25 and 41](https://jvoight.github.io/quat-book.pdf).

A left order in this genus has no norm-one element of order three, since its reduction at two would solve $X^2+X+1=0$ in $\mathbf F_2$. Order six is excluded by squaring. If two order-four elements $u,v$ generated different axes, their product would also have order four: rational integral norm-one elements have trace in $\{-2,-1,0,1,2\}$, and $uv=\pm1$ would identify the axes. Then $u,v,uv$ have trace zero and $uv=-vu$, giving a Lipschitz suborder with reduced discriminant $4$. This cannot be a suborder of an order of reduced discriminant $32$. Thus a left order containing $i$ has exactly four units. All the left orders in (1) contain $i$. For the three choices $g=1+yj$ this follows at two from
$$
       g^{-1}ig=\frac{i(1-Ny)+2iyj}{1+Ny};
$$
$1+Ny$ is odd and $v_{1+i}(2y)\ge3$.

The genus sign is the quadratic character $\chi_{-4}$ of the reduced-norm idele. This is well-defined on ideal classes: at two the norm of an $R_2$-unit is $1\bmod4$, and at odd places the character is unramified. The signs of (1) are as asserted from their local norm units $1,5,3,3$ at two. To distinguish the vertices within a sign, a putative equivalence must be a unit of the global Hurwitz order, since the representatives have maximal unit components at every finite place. For $1$ and $1+2j$, multiplying by a Hurwitz unit of the form $\pm1,\pm i$ leaves the second coefficient of $(1+2j)$ of Gaussian valuation two, below the required three. The other integral units interchange the coefficients, and a half-integral unit has second coefficient of valuation $-1$ after multiplication. For $g_+,g_-$ test $g_+^{-1}u g_-$. With $u=\pm1,\pm i$ its second coefficient has valuation exactly two, using respectively the difference or sum of $1+i$ and $1-i$ and the odd denominator $3$. With $u=\pm j,\pm ij$ it is a unit, and with a half-integral Hurwitz unit its leading second coefficient has valuation $-1$, since all corrections contain $1+i$. This proves distinctness. The mass of the four classes already equals two.

## Good matrices and explicit arrows

Write $I_a$ for the adelic lattice determined by $g_a$. Its normalized ideal norm is one, since its only changed component has unit norm. The quadratic lattice of maps carrying $I_b$ into $I_a$ is locally a left and right translate of $R$. Its norm form at each prime is the form of $R$ scaled by a local unit. Its theta series is modular of weight two, level $32$ and trivial character: the level of the diagonal lattice with form $x^2+y^2+8z^2+8w^2$ is $32$, unchanged by local unit scaling, and its determinant is a square. See [Voight, Chapter 41, norm-form theta series and Brandt coefficients](https://jvoight.github.io/quat-book.pdf). For fixed $a$, varying $b$ within its genus sign gives locally isometric quadratic lattices. At two the multiplier ratio is $1\bmod4$, hence the norm of a Gaussian dyadic unit, which preserves $R_2$ by multiplication. All odd local orders are maximal split, with full unit norm image. The difference of the two theta series is cuspidal by the theta-series theorem for lattices in the same genus.

The space $S_2(\Gamma_0(32))$ is spanned by the normalized form of $E_1$. Each positive norm representation count is four times the corresponding Brandt entry, by the identical stabilizer sizes. The index-one Brandt matrix is the identity. Thus inside a fixed sign the difference of two columns of $B_\ell$ equals $a_\ell(E_1)$ times their difference in the identity matrix. For odd $\ell$ each row has $\ell+1$ entries with multiplicity and the sign changes by $\chi_{-4}(\ell)$. These assertions give (2) and the opposite-sign formula (also $a_\ell(E_1)=0$ for inert $\ell$). In particular the uncoloured cusp space of the four vertices consists of the two independent within-sign differences, with the same good system of Hecke eigenvalues.

For clarity the four norm-three neighbours of the original right ideal $R$ are the following actual inclusions:
$$
               \bar g_\epsilon I_\epsilon,\quad
                   i\bar g_\epsilon I_\epsilon\ \subset R,
                  \qquad \epsilon\in\{+,-\},
$$
where the bar denotes quaternion conjugation. At two $\bar g_\epsilon g_\epsilon=3$ is a unit, at three these are right subideals of norm three, and all remaining local inclusions are equalities. For fixed $\epsilon$, left multiplication by $i$ cannot stabilize the image line at three, since $X^2+1$ is irreducible over $\mathbf F_3$. Ideals with opposite labels are inequivalent by (1). Thus the four displayed arrows are distinct and exhaustive. They change the actual dyadic ideal class, which prevents replacing all four by endomorphisms of the single norm lattice $Nb+8Na$. Formula (2) describes the uncoloured Brandt action. To read an angular first derivative on an individual arrow one must still transport the split and inert residue data and the marked study variable.
