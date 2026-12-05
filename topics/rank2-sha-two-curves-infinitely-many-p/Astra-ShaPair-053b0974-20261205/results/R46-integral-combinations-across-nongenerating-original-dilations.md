# R46. Integral linear combinations across nongenerating dilations on the original ordinary measure

Use [R45](R45-original-annular-measures-and-integral-entire-dilation-primitives.md) with the original centered measure $\mu=\mu_{d,p}$, either $d=137,219$, at a sufficiently large good split study prime. Write $A$ for any finite set of distinct positive integers $b>1$ prime to $p$, $B\subset A$ for those with $v_p(b^{p-1}-1)=1$, and $w=|A\setminus B|$. Set $M=M_d$ and $h=\operatorname{ord}_T M$. For $r=1,2$, let $Y_b=Y_{b,r,d}$. Put $m=|A|$. The unit group $G=\mathbb Z_p^\times$ has tame order $p-1$ and principal coordinate $T$. Define $\ell_b=\log\langle b\rangle/\log(1+p)$. It belongs to $\mathbb Z_p^\times$ for $b\in B$.

There is a saturated submodule of $\mathbb Z_p^A$ of codimension at most
$$
 w+r\big(\tau(p-1)-1\big)+\max(0,r-h)                                  \tag{1}
$$
whose vectors $(c_b)$ satisfy
$$
                      \sum_{b\in A}c_b Y_b(z_E(t))\in\mathbb Z_p[[t]].     \tag{2}
$$
One may replace $\tau(p-1)-1$ by the number of distinct nonempty sets
$$
                 B_n=\{b\in B:\ b^{(p-1)/n}=1\bmod p\},
                 \qquad 1<n\mid p-1 .                                    \tag{3}
$$
The lower bound for rank is understood as zero if its numeric expression is negative. The submodule has a basis extendible to $\mathrm{GL}_m(\mathbb Z_p)$. When $h\ge r$ it works simultaneously for every original row satisfying that hypothesis. The true unconditional simple zero suffices for $r=1$. For $r=2$, infinitude of the corresponding usual primary suffices. At each depth all native formal-translation columns obtained from such a combination are integral for every translation index, with the very same coefficients.

## A common tame obstruction for all characters of a given order

Set $c_b=0$ for the $w$ omitted bases. For an order $n\mid p-1$ and a tame character $\chi$ of exact order $n$, $\chi(b)=1$ precisely for $b\in B_n$, with $B_1=B$. Indeed the cyclic group $\mathbb F_p^\times$ has exactly one subgroup of index $n$. Work over $W=W(\overline{\mathbb F}_p)$. Tame idempotents split $W[[G]]$ integrally since $p-1$ is a unit. In the $\chi$ component the operator $\mathscr D_b=[b]_*-1$ acts by
$$
       d_{b,\chi}(T)=\chi(b)(1+T)^{\ell_b}-1 .
$$
Using inverse characters instead amounts only to reindexing. If $\chi(b)\ne1$ this is a unit of $W[[T]]$. If $\chi(b)=1$, its quotient by $T$ is a unit since $\ell_b$ is one. The negative Laurent coefficients for $r=1,2$ are exact:
$$
 \begin{split}
 d_{b,\chi}^{-1}&=\ell_b^{-1}T^{-1}+O(1),\\
 d_{b,\chi}^{-2}&=\ell_b^{-2}T^{-2}
                  -(\ell_b-1)\ell_b^{-2}T^{-1}+O(1),
 \end{split}                                                            \tag{4}
$$
with the remainders in $W[[T]]$. Thus for $n>1$ annihilate the one or two indicated sums over $B_n$, independent of the individual $\chi$ of order $n$. These are linear equations over $\mathbb Z_p$. For the trivial tame component multiply by $M(T)$. The assumed zero of order $h$ eliminates the last $\min(h,r)$ of the possible pole conditions: explicitly impose vanishing of the coefficients of $T^{-r},\ldots,T^{-h-1}$ in the sum in (4) if $h<r$. Taking the intersection of these kernels gives (1). It is saturated since an element whose nonzero $p$-power multiple solves the homogeneous equations itself solves them. A saturated submodule of a finite free $\mathbb Z_p$-module has free quotient and admits a basis extension.

Write $\mu_\chi$ for the actual tame component of the unit restriction of $\mu$. The product
$$
                \eta^\times_\chi=\mu_\chi\sum_{b\in B}c_b d_{b,\chi}^{-r}       \tag{5}
$$
belongs to $W[[T]]$ for every $\chi$ by these equations, including $\chi=1$ where $\mu_1=M$. Thus it defines a bounded integral measure $\eta^\times$ on $G$; no individual $Y_b$ has been assumed bounded. If $B$ is empty the asserted submodule consists of the zero vector, so suppose $B\ne\varnothing$.

## Return to the same centered entire functions

Put $\mathcal D=\prod_{b\in B}\mathscr D_b^r$ and $\mathcal C=\sum_{b\in B}c_b\prod_{b'\in B\setminus\{b\}}\mathscr D_{b'}^r$. Equation (5) says $\mathcal D\eta^\times=\mathcal C\mu^\times$. Transport $\eta^\times$ to all annuli by the original R45 law, with the same scalars $(\varepsilon_d/\bar\pi)^j$ and dilations $p^j\bar\pi^{-2j}$ as $\mu$. The uniform zero-total-mass extension through the origin is given by summing the resulting annular measures against $f-f(0)$. All the operators in $\mathcal D,\mathcal C$ commute with these dilations. Hence $\mathcal D\eta=\mathcal C\mu$ on every annulus and, since the total masses on both sides are zero, on all of $\mathbb Z_p$. For every $n>0$ the multiplier of $\mathcal D$ on moment $n$ is the nonzero rational integer $\prod_{b\in B}(b^n-1)^r$. Consequently
$$
             \int x^n\,d\eta=\Omega_p^n P_d^{(n)}(0)
                               \sum_{b\in B}\frac{c_b}{(b^n-1)^r}.
$$
This is the exact moment of the formal series in (2) in the multiplicative frame of R43; both constant coefficients vanish. The integral ordinary formal isomorphism gives (2) over $W$, and all formal coefficients lie in $\mathbb Q_p$, so they lie in $\mathbb Z_p$. Formal translation in the algebraic parameter uses its integral formal group law. Applying a divided translation coefficient to (2) therefore preserves integrality and uses the same linear combination.

For example, if a window contains $L+1$ native translation columns per base, one integral basis change repeated at all $L+1$ indices gives at most $(L+1)$ times (1) exceptional columns. This is an actual local rank bound in the original jet matrix. It holds separately at each study prime with local coordinates $(c_b)$ allowed to vary with $p$. Even with only the unconditional simple zero at depth two the bound worsens by just one linear condition. It does not assert an independent positive lower bound for the valuation of a global determinant.
