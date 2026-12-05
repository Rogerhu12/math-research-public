# R95 — The integral index of the joint second-difference image on the genuine physical jets

Fix the same two full negative maps on the discriminant-622 mother, algebraic coordinate $s$, and four independent Gaussian directions $\gamma_i=\alpha_i/\bar\alpha_i$ of R93. Their rational supports are pairwise distinct and satisfy the fixed congruences there. Write $\sigma_i$ for the actual local Hecke branch fixing the mother, acting in the complex uniformizing coordinate $u$ by $u\mapsto\gamma_i u$; choose the convention $\sigma_i'(0)=\gamma_i$. In the algebraic parameter $s$ each $\sigma_i$ is an algebraic power series over the fixed number field $k$. Indeed it is a germ of a finite algebraic Hecke correspondence with its fixed smooth branch in characteristic zero. On differential germs define $\delta_i=\sigma_i^*-1$. These commute; allowing $i\le j$ gives ten operators. Neither the auxiliary quintic $E$ nor any weighted linear combination of the $\delta_i$ is needed in what follows.

## The same physical lattice at the finite places

Put $V_H=\mathcal O_k[z]_{<H}\,dz$, with equality of jets modulo $z^Hdz$. If a rational operator among the ten has denominators at finitely many places, there is still a natural finite arithmetic index
$$
 B_H=[V_H:V_H\cap\textstyle\sum_{i\le j}\delta_i\delta_jV_H].
$$
The intersection and sum are inside the $k$-space of $H$-jets. Localization at any finite place gives the intersection and sum of the corresponding local lattices, since all modules here are finitely generated. The index is finite because $\delta_1^2$ is triangular with nonzero diagonal over $k$.

One can choose a single fixed algebraic parameter $z=s/a$, with $s=az$ and $a\ne0$ a fixed algebraic integer, so that
$$
                       \log B_H=O(H^{5/4}).                         \tag{1}
$$
Without rescaling the originally chosen $s$, this bound holds outside a fixed finite set of places. The assertion in (1) about all finite places uses the specified integral model. This is a lattice of ordinary differential jets in the physical algebraic chart; it is not a lattice in the Schwarz uniformizing coordinate.

For each fixed algebraic branch $\sigma_i$, the algebraic power series denominator theorem gives a fixed $A_i$ such that its degree $n$ coefficient becomes integral after multiplication by $A_i^{n+1}$. Thus outside a finite set $S$ containing the direction supports and all model exceptions, every $\sigma_i$ is integral with unit derivative. At each place of $S$ choose an index $j$ with $\gamma_j$ a unit; at most one of the four rational supports occurs there. Choose a supported integer $a$ so that $\sigma_j(az)/a$ is integral at each such place. In degrees $n\ge2$ the extra factor is $a^{n-1}$, so bounded exponential coefficient denominators are absorbed by a sufficiently large fixed local valuation; the linear coefficient was integral already. One may take a rational integer supported on the underlying finite rational primes. Enlarging $S$ to include all places above those primes changes only fixed data. A fixed scalar clears the original differential if desired. An unselected nonintegral branch does not invalidate the upper index bound furnished by the selected integral branch.

Returning to a different lattice or to fixed archimedean $s$-radii has a cost. In particular $s=az$ can contribute $O_a(H^2)$ to degrees of determinant lines. This is not included as a small archimedean term in (1).

In the basis $z^{n-1}dz$, $1\le n\le H$, the graded diagonal of $\delta_i\delta_j$ is
$$
                   (\gamma_i^n-1)(\gamma_j^n-1).
$$
At a place outside $S$, all ten operators are integral. At each $n$ pick an $i$ minimizing $v(\gamma_i^n-1)$, and use the actual image column $\delta_i^2(z^{n-1}dz)$. These $H$ physical columns form a triangular matrix in the same integral image, even when the minimizing $i$ changes. The local length of the image quotient is therefore at most
$$
                       2\sum_{n\le H}\min_i v(\gamma_i^n-1).
$$
This chooses a local minor; it neither diagonalizes the source integrally nor builds a separate Bézout inverse for every Taylor coefficient. At a fixed place in $S$, the single selected integral $\delta_j^2$ bounds the local length by
$$
                     2\sum_{n\le H}v(\gamma_j^n-1)=O_v(H).
$$
Indeed $\gamma_j$ is a local unit of infinite order. After a fixed power it is in the exponential domain, where
$v((\gamma_j^b)^h-1)=v(\gamma_j^b-1)+v(h)$; valuations outside the corresponding multiples are bounded. Summing $v(h)$ over $h\le H$ is $O_v(H)$.

## The full ideal-power count

Outside $S$ it suffices to count in $K=\mathbf Q(i)$; extension to $k$ multiplies total log norms by a fixed field degree. For a Gaussian prime $\mathfrak p$ and $j\ge1$, let $o_{\mathfrak p,j}$ be the order of the image of the four-generator group in $(\mathcal O_K/\mathfrak p^j)^\times$. Exclude $2$ and the fixed supports. At a split odd prime the image is in the cyclic group $(\mathbf Z/p^j)^\times$. At an inert prime it lies in the norm-one group of the unramified quadratic quotient. This group too is cyclic: its tame part has order $p+1$, and its principal part, under the integral $p$-adic logarithm, is the trace-zero rank-one group $p\mathbf Z_p$ modulo $p^j$, cyclic of order $p^{j-1}$. Thus exponent and order coincide, and
$$
 \min_i v_{\mathfrak p}(\gamma_i^n-1)\ge j
                 \quad\Longleftrightarrow\quad o_{\mathfrak p,j}\mid n .
$$
No higher local Wieferich depth has been excluded.

For $Y\ge2$ use the box
$$
 \Gamma_Y=\{\textstyle\prod_i\gamma_i^{b_i}:0\le b_i<L\},
 \qquad L=\lceil(2Y)^{1/4}\rceil.
$$
It has $N=L^4$ elements, with $2Y\le N\le CY$. Disjoint supports make all elements distinct. Each pair difference, put over an integral common denominator, has a nonzero Gaussian numerator of log absolute norm $O(L)$; all denominators are $S$-supported. If $o_{\mathfrak p,j}\le Y$, Cauchy–Schwarz on the residue fibers gives at least
$\tfrac12(N^2/Y-N)\ge Y$ unordered distinct colliding pairs. Sum over these $(\mathfrak p,j)$ with weight $\log N\mathfrak p$. Each numerator is counted at most its valuation at each prime, and hence contributes at most its log absolute norm. Consequently
$$
              \sum_{o_{\mathfrak p,j}\le Y}\log N\mathfrak p
                         \ll Y^{5/4}.
$$
Partial summation now gives
$$
\begin{split}
 \sum_{n\le H}\sum_{\mathfrak p\notin S}
       \min_i v_{\mathfrak p}(\gamma_i^n-1)\log N\mathfrak p
 &=\sum_{o_{\mathfrak p,j}\le H}
             \lfloor H/o_{\mathfrak p,j}\rfloor\log N\mathfrak p\\
 &\ll H^{5/4}.
\end{split}
$$
This proves (1), including the fixed exceptional places in the chosen model. The index bound is unconditional with respect to the usual Sha of either curve.

## What the same image tests at an ordinary place

Let $p$ be a sufficiently large good Gaussian-split prime. Suppose the four $\gamma_i$ topologically generate the full local unit group: their tame residues generate $\mu_{p-1}$, and at least one
$\log\langle\gamma_i\rangle/\log(1+p)$ is a unit. No Frobenius condition on a quintic coefficient field is imposed. For either original $d$, the following are equivalent:

1. Its usual positive $\Sha[p^\infty]$ is infinite.
2. Its complete negative mother differential $\Omega_d$ is a sum
   $\sum_{i\le j}\delta_i\delta_jh_{ij}$ of integral formal differential germs in the physical coordinate at this place.
3. Each finite jet of that differential belongs to the ten-map local image.

Use the actual ordinary parameter $w=1+x$ and both horizontal arrows at the fixed marked parent, with their old phases as in [R94](R94-supplement-the-original-horizontal-arrows-and-all-split-annuli.md). The original entire $\Omega=H(w)d\log w$ corresponds by Amice to an integral measure $\mu$ on $\mathbf Z_p$. On the $j$-th annulus set
$$
          \nu_j=[p^{-j}]_*(\mu|_{p^j\mathbf Z_p^\times}).
$$
Pullback by $w\mapsto w^{\gamma_i}$ acts on measures by
$\lambda\mapsto\gamma_i[\gamma_i]_*\lambda$.
After multiplying each rescaled unit measure by $y^{-1}$, this becomes $[\gamma_i]_*$ alone. Let $I$ be the ideal generated by $[\gamma_i]-1$ in the integral measure group ring of $\mathbf Z_p^\times$. On each nontrivial tame-character summand one generator is a unit. On the principal tame summand,
$I=(S)$, $S=[1+p]-1$: all generators belong to $(S)$, and one wild exponent is a $p$-adic unit. A unit-annulus measure therefore belongs to $I^2$ exactly when the principal Mellin series of $y^{-1}\nu_j$ is divisible by $S^2$.

The direct-summand projections and divisions on these integral images preserve integral norms. Choosing an appropriate repeated-index square $\delta_i^2$ per summand already suffices. R94 gives the complete old Hecke identity
$$
       M_j(S)=\epsilon^j a_{p^j}
        (1+S)^{j\log\langle\lambda\rangle/\log(1+p)}M_0(S).
$$
Here $\epsilon$ is the actual old quartic phase. At an ordinary prime $a_{p^j}$ is a unit, since the recurrence gives $a_{p^j}\equiv a_p^j\bmod p$.
R90/R94 identify $M_0(0)=0$ and
$$
       M'_0(0)=0
       \quad\Longleftrightarrow\quad
       \text{the original usual positive primary is infinite}.
$$
This proves necessity on $j=0$ and sufficiency on every annulus.

For assembly choose uniformly integral unit-annulus preimages for each direction pair and $j$, then undo the $y^{-1}$ weighting. A uniformly integral collection $\eta_j$ assembles to a measure by evaluating continuous $f$ as
$$
              \sum_j\int(f(p^jy)-f(0))\,d\eta_j(y).
$$
The terms tend to zero by uniform continuity, so the expression is bounded. The image discrepancy is supported at zero, hence is a scalar point mass. At least one $\gamma_i$ has nontrivial tame residue, since $p>2$ and full tame generation holds. On the point mass $\delta_i^2$ acts by the unit $(\gamma_i-1)^2$, so the discrepancy is corrected integrally. Amice returns the formal preimages.

If the Igusa frame was first chosen over the completed maximal unramified coefficient ring, equality for each finite physical jet descends to the finite local integer ring $\mathcal O_v$ by faithful flatness and finite presentation. Conversely, solutions for each finite truncation over this finite local ring yield one compatible infinite integral solution: in the compact product of all coefficients of the ten preimages, the solution sets for the first $H$ equations are nested, nonempty and closed. Take their intersection, then base change this solution to the Igusa frame for necessity. Compactness is used over $\mathcal O_v$, not over the noncompact maximal unramified ring. The finitely many exceptional physical-model primes are excluded from this ordinary equivalence.

## The complex obstruction uses the same joint ideal

Take the Hilbert completion of holomorphic differentials on all finite covers commensurable with the fixed component, with normalized Petersson measure and the four commuting unitary pullbacks $g_i^*$. For each actual nonzero $\Omega_d$, or any nonzero constant combination of the two rows, [R93](R93-two-original-rows-and-a-fixed-pure-wild-anchor.md) gives a joint spectral measure with density bounded below near the identity in $(\mathbf R/2\pi\mathbf Z)^4$. The chosen four supports have the same spherical eigenvalues on both rows; the corrected old-translation $T_5$ argument proves that the combination on this component is nonzero.

If $\Omega=\sum\delta_i\delta_jh_{ij}$ with all $h_{ij}$ in this Hilbert space, project to the reducing cyclic spectral subspace of $\Omega$. In it $\Omega$ is the function $1$. Pointwise Cauchy–Schwarz forces the sum of the squared norms of the ten preimages to be at least a positive constant times
$$
       \int_{|\theta|<\varepsilon}
       \frac{d^4\theta}
       {(\sum_i|e^{i\theta_i}-1|^2)^2}.
$$
This diverges logarithmically. Thus no holomorphic tuple on a common finite cover can supply these preimages. Hilbert-space preimages are a stronger requirement than convergence on a small local complex disk.

The finite index, ordinary equivalence and Hilbert obstruction concern the same ten operators. They do not prove convergence of finite adelic solutions to Hilbert-space preimages, or any new moving-prime usual finiteness. The $O(H^{5/4})$ bound is subquadratic but permits superlinear growth; it bounds an arithmetic image index, not archimedean norms of inhomogeneous solutions.

## Review

The original manuscript b01e408f416ea615d26feb8f76bad2960529e311 was fully reviewed by the root and the independent global reviewer. Its ordinary statement was written with old complete splitting. The version above extends it using the fully proved R94 whole-disk phase formula, with the unchanged local-generation assumptions. All ten operators, both physical sources, the integral intersection lattice and the archimedean change-of-coordinate cost are retained.
