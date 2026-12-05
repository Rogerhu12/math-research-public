# R34. Unit-denominator reconstruction of the original Gaussian trace modulo constants

**Proved intermediate result.** This result starts with the actual two-digit criterion, the marked kernels, and the common character frame in [Astra-ShaPair-053b0974 R14](../../Astra-ShaPair-053b0974-20261205/results/R14-common-dyadic-coordinate-for-the-original-gaussian-trace.md), commit `3b12d0e4e6aa01b06fbcc6af5d3870baad79066f`. It reconstructs the required function modulo one *global* constant using only division by units. It does not establish nonvanishing of the complete trace.

## 1. The exact original objects

Fix a sufficiently large split study prime $p=\pi\bar\pi$ outside the fixed exclusions in that result. Let $\mathcal O$ be the valuation ring containing the actual étale torsion coordinates and character frame; use $\pi$ for its uniformizer. On $E_1:y^2=x^3-x$, put $H=E_1[\bar\pi]$, and let $\mathscr S=(H\setminus\{O\})/\mu_4$. Its cardinality is $n=(p-1)/4$, a unit of $\mathcal O$. Multiplication on $H$ gives a simply transitive action of
$$
G=\mathbf F_p^\times/\mu_4
$$
on $\mathscr S$. The coordinate $s=x([\rho]W)^2$, $\rho=1+i$, identifies this set with the exact nodes of the original criterion.

Keep its actual $\mathcal L$, $J_r$, $\tau$, $\kappa$, $A$, and $C$. In particular
$$
\mathcal L=(\kappa-Y/\tau)/\pi,\qquad \kappa\equiv1\pmod\pi.
$$
For a positive rational integer $b$ prime to $p$, write
$$
\sigma_b F(s)=F(\Phi_b s),\quad
a_b=\frac{\omega(b\bmod p)}b\in1+\pi\mathcal O,\quad
Z_b(s)=\frac{k_b(W)}{b\tau(W)}.
$$
Here $\Phi_b$ is multiplication by $b$ on the actual nodes and $k_b=U([b]W)-bU(W)$. The exact equation already proved in R14 is
$$
(1-a_b\sigma_b)\mathcal L
 =Z_b+(1-a_b)\kappa/\pi.                         \tag{1}
$$
All these quantities are integral. In particular, $(1-a_b)\kappa/\pi$ is an integral constant. R14 also proves that replacing $\mathcal L$ by $\mathcal L-c$, for any common $c\in\mathcal O$, preserves the original zero/nonzero decision
$$
\mathcal T(\mathcal L):=
4\sum_{s\in\mathscr S}
 \left\{A(\mathcal L^2J_0-2\mathcal LJ_1+J_2)
 +\pi C(-\mathcal L^3J_0+3\mathcal L^2J_1-3\mathcal LJ_2+J_3)\right\}
 \equiv0\pmod{\pi^2}.                            \tag{2}
$$
This is the original two-digit comparison, not an assertion that the displayed polynomials have identical coefficients under a shift.

## 2. An inverse on a cyclic augmentation summand

Let $\sigma$ be an operator of finite order $o$ with $p\nmid o$, acting on an $\mathcal O$-module. Put
$$
e_\sigma=\frac1o\sum_{j=0}^{o-1}\sigma^j,\qquad
S_o(a)=\sum_{j=0}^{o-1}a^j,
$$
and define
$$
Q_o(a,\sigma)=
 \sum_{j=1}^{o-1}(1+a+\cdots+a^{j-1})\sigma^j,\qquad
\mathcal I_{a,\sigma}=-\frac{Q_o(a,\sigma)}{S_o(a)}. \tag{3}
$$
Empty sums are zero. If $a\equiv1\pmod\pi$, then $S_o(a)\equiv o\pmod\pi$ is a unit, even when $a=1$ exactly. We have
$$
(1-a\sigma)\mathcal I_{a,\sigma}(1-e_\sigma)
 =1-e_\sigma.                                    \tag{4}
$$

To prove (4) without cancelling a possibly zero specialization, first work polynomially in $a$. On the augmentation summand,
$$
\left(\sum_{j=0}^{o-1}a^j\sigma^j\right)(1-e_\sigma)
 =(a-1)Q_o(a,\sigma)(1-e_\sigma).
$$
Multiplication by $1-a\sigma$ gives $1-a^o=-(a-1)S_o(a)$ on that summand. Cancel $a-1$ as a polynomial, then specialize. Division only by the unit $S_o(a)$ proves (4). All the operators commute, so the same identity holds with $\mathcal I$ on the other side.

Apply this with $o_b=\operatorname{ord}_G(b)$ and $e_b=e_{\sigma_b}$. The constant in (1) is killed by $1-e_b$, giving the exact identity
$$
(1-e_b)\mathcal L
 =\mathcal I_{a_b,\sigma_b}(1-e_b)Z_b.             \tag{5}
$$
There is no division by $1-a_b^{o_b}$ and no assumption on the Fermat quotient of $b$.

## 3. Several generators remove every orbitwise ambiguity

Let $b_1,\ldots,b_t$ have images generating $G$. All averaging operators commute, and
$$
\prod_{j=1}^t e_{b_j}=e_G:=
 \frac1{|G|}\sum_{g\in G}g.                       \tag{6}
$$
Indeed the map from the product of the cyclic subgroups $\langle b_j\rangle$ to $G$ is surjective and all its fibres have equal cardinality. Expanding the product of averages proves (6), with denominators prime to $p$.

The elementary telescoping identity
$$
1-\prod_{j=1}^t e_{b_j}
 =\sum_{j=1}^t\left(\prod_{i<j}e_{b_i}\right)(1-e_{b_j})
$$
and (5) now give
$$
\boxed{\quad
\mathcal L-e_G\mathcal L
 =\sum_{j=1}^t
   \left(\prod_{i<j}e_{b_i}\right)
   \mathcal I_{a_{b_j},\sigma_{b_j}}(1-e_{b_j})Z_{b_j}.
\quad}                                           \tag{7}
$$
Since $G$ acts transitively, $e_G\mathcal L=n^{-1}\sum_s\mathcal L(s)$ is a single integral constant, not a collection of independently adjustable orbit constants. Thus (7) determines exactly the class permitted by (2).

Every operator on the right of (7) has coefficients in $\mathcal O$. For each $r\ge1$, the values of the $Z_{b_j}$ modulo $\pi^r$ determine $\mathcal L-e_G\mathcal L$ modulo $\pi^r$. In particular (2) is decided from the sources modulo $\pi^2$, the actual $J_0,J_1,J_2$ modulo $\pi^2$, and $J_3$ modulo $\pi$. All fixed coefficients retain their original precision. Computing $a_b$ and the chosen frame $\tau$ to the required precision causes no loss: the Teichmüller equations and $\tau^{p-1}=\bar\pi$ have unit derivatives at their specified unit residues. This uses the given torsion nodes at the same precision.

For clarity, reconstructing (7) does not generate independent equations by varying its constant. The global constant is exactly the freedom already paid in the original period substitution.

## 4. Unconditional short generators

We use the published theorem of Paul Pollack, *Bounds for the first several prime character nonresidues*, Proceedings of the American Mathematical Society, DOI [10.1090/proc/13432](https://doi.org/10.1090/proc/13432), [arXiv:1508.05035v2](https://arxiv.org/pdf/1508.05035), Theorem 1.1. Its uniform assertion implies that, for every fixed $\beta>1/(4\sqrt e)$ and all sufficiently large primes $p$, each nontrivial character modulo $p$ is nontrivial on some prime $b\le p^\beta$.

Consequently these small primes generate $\mathbf F_p^\times$. Otherwise the proper subgroup they generate would be annihilated by a nontrivial character, contradicting the theorem. They therefore also generate $G$. Starting with the identity subgroup and adjoining a small prime only when the subgroup grows gives a generating selection satisfying
$$
t\le\lfloor\log_2 n\rfloor,\qquad b_j\le p^\beta.   \tag{8}
$$
Every strict growth has index at least two, which proves the bound. No assertion that one of the small primes is a primitive root is needed.

For a concrete choice take
$$
\beta=\frac5{32},\qquad
\frac1{4\sqrt e}<\frac5{32}<\frac16.               \tag{9}
$$
Thus (7) has at most $\log_2 n$ different short division-function sources for every sufficiently large split $p$, with no Wieferich exclusions.

## 5. What the degree and height bounds control

We retain R14's fixed rational source rows. With $w=y/x$, $t=x(W)^2$, write $k_b=wR_b(t)$. For an odd prime $b$,
$$
G_b(t)=\prod_{T\in E_1[b]\setminus\{O\}/\mu_4}
 (t-x(T)^2),\quad \deg G_b=\frac{b^2-1}{4},
$$
$$
R_b(t)=\frac{4tG_b'(t)}{bG_b(t)},\qquad
R_2(t)=\frac{3t-1}{2(t-1)}.                        \tag{10}
$$
R14 proves $G_b\in\mathbf Q[t]$ and $h(G_b)=O_E(b^2)$, for logarithmic projective coefficient height. We use these registered results directly. The original source is exactly
$$
Z_b(s)=\frac{\theta(s)}b R_b(t(s)),\qquad
\theta(s)=w(W)/\tau(W).                           \tag{11}
$$
Here $t(s)$ means the actual inverse node permutation of $s=\Phi(t)$; it is not a newly chosen rational inverse branch. The character frame in (11) is retained.

For a selection in (8), a common denominator on the fixed $t$-line before evaluation is
$$
D_p(t)=(t-1)\prod_{\substack{j\le t\\b_j\ {\rm odd}}}G_{b_j}(t).
$$
It obeys
$$
\deg D_p+h(D_p)=O_E(p^{2\beta}\log p)
              =O_E(p^{5/16}\log p).              \tag{12}
$$
To see the height claim explicitly, the height of a product is at most the sum of the coefficient heights plus the total degree times $\log 2$, by archimedean coefficient bounds and the nonarchimedean Gauss norm. Sum the bounds in (10) over at most $\log_2 n$ primes. Their row numerators after multiplication by $D_p$ have the same order of degree and height: differentiating adds $O(\log b)$, and the explicit factors $b^{-1}$ in (10) and (11) add at most $O(\sum_j\log b_j)$. A scalar $2\prod_j b_j^2$ clears these explicit rational factors; coefficient heights already include the rational coefficients of the $G_b$.

There is also a common source denominator for the whole interval $X\le p\le2X$:
$$
D_X(t)=(t-1)
 \prod_{\substack{b\le (2X)^\beta\\b\ {\rm odd\ prime}}}G_b(t),
\qquad
\deg D_X+h(D_X)=O_E(X^{3\beta})=O_E(X^{15/32}).     \tag{13}
$$
The crude bound $\sum_{b\le B}b^2\le\sum_{m\le B}m^2=O(B^3)$ suffices; no prime-number asymptotic is used. The same product-height argument controls the row numerators and explicit scalar factors. For large $X$, every $b$ in this product is less than each study prime $p$ in the interval.

These sources have unit denominators at the actual nodes. The good reduction of $E_1$ identifies the nonzero étale $p$-torsion with nonzero points of exact order $p$. Such a point cannot coincide with two-torsion or with nonzero $b$-torsion when $b<p$, $b\ne p$. The division polynomials in (10) have integral coefficients at $p$ and unit leading coefficients there, so their values, as well as $t-1$, are units.

Bounds (12) and (13) concern the rational sources before the permutations and averages in (7). They do **not** bound the degree or height of the complete reconstructed function by the same quantities. Powers of $\sigma_b$, and therefore long multiplication orbits on a moving set, still occur.

One can see the distinction directly for a single rational $b$. Along an orbit of length $o$, the natural weighted source sum before evaluation is
$$
\sum_{j=0}^{o-1}b^{-j-1}k_b([b^j]W)
 =b^{-o}k_{b^o}(W).                              \tag{14}
$$
This follows by telescoping the definition of $k_b$. The function on the right has rational quotient degree $\lfloor b^{2o}/4\rfloor$. Since $b^o\in\mu_4\bmod p$, either $b^o\equiv\pm1$ and $b^o\ge p-1$, or $p\mid b^{2o}+1$ and $b^{2o}\ge p-1$. Its degree is therefore at least $(p-1)/4$, the number of nodes. This observation does not rule out cancellation in a special projected scalar, but prevents inferring a small-degree output from short input rows alone.

## 6. Exact remaining gap

Equations (7) and (2), with the actual old kernels, compute precisely the original criterion to its required precision from short sources without losing a digit. The complete trace in (2), or the equivalent original minimal-valuation test, has not been proved nonzero for an unbounded set of study primes for either fixed curve. Nonzero source rows, nonzero Fourier modes, and invertibility on the zero-mean space do not by themselves establish that assertion.
