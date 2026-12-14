# R1. A growing dilation pool, effective native tail rank, and a common determinant with positive local divisibility savings

2026-12-15. Complete intermediate theorem, not G1 or G2. This continues MixedDepth R1 (bd3b246cc89760c5f635da39185f3815b840aefd). In place of asking that every center be primitive at every selected prime (which lost a factor exponential in the number of centers), retain a growing pool and allow the primitive subset to vary with the prime. The same coefficient matrix is used throughout. We also give an effective native tail-rank estimate for the exact-total-depth linear columns, so the determinant whose local savings are proved really can be chosen nonzero in a common high-degree window.

## 1. Inputs, statement, and the finite versus infinite quantifiers

Use the actual two centered signed Robert derivatives $f_d$, $d=137,219$, of 93e06dda R32–33 on $E_1:y^2=x^3-x$. In their complex invariant coordinate $z$, the period lattice is fixed; both functions are meromorphic elliptic, vanish at zero, and their nonempty disjoint reduced polar sets consist of simple poles with nonzero residues. R36 identifies these poles as not of order two. Fix an integer $M_0$ divisible by 2 and both marking orders. Let $t=-x/y$ be the fixed algebraic local parameter at $O$. The actual ordinary comparison of R32 is the input about the two *original* usual primary groups: the integral trivial-tame unit measure has order at least 2 unconditionally, and at least 4 under infinity of that row's original usual primary group. The exact connected norm recovery in R32 commutes with the dilation operators; it recovers the full centered row, not a changed Euler factor. The correction of the primitive Finis theta-section degree in 053b R597 is not an input to this signed Robert construction.

Fix $C>18$, $1/2<\varepsilon<1$, and an integer $R\ge1$ (the applications are $R=2,4$). For large real $X$, put $N=\lfloor X\rfloor$, $y=(\log X)^C$, $k=\lfloor\log X\rfloor$. The candidate centers are the rational primes $b\in[y/2,y]$ with $b\equiv1\bmod M_0$. For a tuple of $k$ distinct such primes put
$$
 Y_{\mathbf r,d}=\prod_{i=1}^k([b_i]^*-1)^{-r_i}f_d,\qquad
 \mathbf r\in\mathbf Z_{\ge0}^k,\quad |\mathbf r|=R,
 \qquad m=2\binom{k+R-1}{R}.
$$
These are the unique centered characteristic-zero germs, with the unshifted mixed inverse series of MixedDepth R1. Every column has the same paid total depth $R$.

We prove the following three assertions.

**(A) Pool selection.** There are a constant $\delta>0$, one tuple for this whole block, and a set $\mathcal P_X$ of eligible ordinary study primes in $[X^\varepsilon,X]$ such that
$$
 \sum_{p\in\mathcal P_X}\frac{\log p}{p}\gg\log X.
$$
Every center in the tuple is non-Teichmuller modulo $p^2$, and at least $\delta k/2$ centers generate the whole $\mathbf Z_p^\times$, at each $p\in\mathcal P_X$. No all-centers-primitive condition is imposed. The primitive subsets can differ.

**(B) Effective native tail rank.** Uniformly in every such tuple, the native coefficient matrix of the $m$ exact-depth columns has rank $m$ on the rows $h+1,\ldots,N$, where one can take
$$
 h=\left\lfloor\frac{X}{A_Ry^{2R}\log y}\right\rfloor
$$
for a sufficiently large constant $A_R$ depending on the fixed rows and $R$. In particular $h$ tends to infinity. More precisely, for a polynomial $P(t)$ of degree at most $H$ and constants $u_{\mathbf r,d}$ not all zero together with $P$,
$$
 \operatorname{ord}_{t=0}\left(P(t)+\sum_{\mathbf r,d}u_{\mathbf r,d}Y_{\mathbf r,d}\right)
 \le B_R(1+m+H y^{2R})\log y.                                      \tag{1}
$$
There is no exponential loss in the number of mixed columns in the zero estimate. This is a statement about the *native* Taylor order, using the complex coordinate only in its proof.

**(C) A single determinant and its actual divisibility.** One may further restrict $\mathcal P_X$ to $p\le h$ without losing its displayed weighted lower bound. Fix any nonzero $m$-rowed minor $\Delta_X$ given by (B), using those rows, the same tuple and all the columns; this choice is independent of the place of evaluation. Put
$$
 c_p=\left\lfloor\frac{N}{p-1}\right\rfloor,\quad L_p=c_p+2R,\quad
 D_X=\prod_{p\in\mathcal P_X}p^{L_p},\quad
 g_p=\#\{i:b_i\hbox{ generates }\mathbf Z_p^\times\},\quad
 m_p=2\binom{g_p+R-1}{R}.
$$
At the actual ordinary native place above each $p\in\mathcal P_X$, all $N$-jets of all $p^{L_p}Y_{\mathbf r,d}$ are integral, *including* the columns with some nonprimitive centers. If the original Mellin order is at least $R$ in both rows, all $m_p$ columns supported only on primitive centers are already integral, hence
$$
 v_p(D_X^m\Delta_X)\ge m_p L_p.                                    \tag{2}
$$
For $R=4$, failure of G1 gives precisely this Mellin hypothesis at every selected prime once $X$ is large, since its finite set of successful study primes is eventually below $X^\varepsilon$. For $R=2$ it holds unconditionally. In the respective cases
$$
 \sum_{p\in\mathcal P_X}v_p(D_X^m\Delta_X)\log p
 \ \ge\ (\delta/2)^R m\sum_{p\in\mathcal P_X} L_p\log p
 \ \gg_R m X\log X.                                                 \tag{3}
$$
The valuations are normalized by $v_p(p)=1$. This is a genuine divisibility statement on one nonzero fixed native minor at the chosen places. It is a *saving against the stated clearing budget*, not an estimate for the net product-formula budget.

## 2. Selecting a growing pool without exponential support loss

R32's proof, before choosing a single common primitive root, supplies the following uniform facts with the *same* candidate list $\mathcal B$ in every dyadic subblock $[U,2U]\subset[X^\varepsilon,X]$: there are $\gg U/\log U$ allowed ordinary study primes for which at least $\delta|\mathcal B|$ candidates generate $\mathbf Z_p^\times$, with $\delta>0$ independent of the block and $X$. Its equation (2), obtained by counting distinct products of small primes modulo $p^2$, bounds the proportion of candidates which are Teichmuller modulo $p^2$ by
$$
 \eta_X\le(\log X)^{1-C/2+o(1)}
$$
for every prime in these subblocks. Indeed the bound on their number is $(\log X)^{1+C/2+o(1)}$, and the size of $\mathcal B$ is $(\log X)^{C+o(1)}$. This uses the fixed ray and the actual R32 candidate set; it is not an assumption of independent primitive-root events.

Let $\mathcal P_X^0$ be the union of those good primes from disjoint dyadic subblocks. Its weighted mass is $\gg\log X$: each subblock contributes $\gg1$ and there are $\gg_\varepsilon\log X$ of them. Select uniformly a $k$-element subset of $\mathcal B$. At any fixed $p\in\mathcal P_X^0$, the chance of including any Teichmuller candidate is at most $k\eta_X=o(1)$ by the union bound. The number $G$ of primitive candidates in the subset has hypergeometric distribution with expectation at least $\delta k$ and variance at most $k$. For completeness, sampling without replacement gives negatively correlated distinct success indicators: if the population success fraction is $a$, their joint success probability is $a(a|\mathcal B|-1)/(|\mathcal B|-1)\le a^2$. Therefore the variance is at most $ka(1-a)\le k$. Chebyshev gives
$$
 \Pr(G<\delta k/2)\le 4/(\delta^2 k).
$$
The probability of failing either requirement is thus $o(1)$ uniformly at all $p\in\mathcal P_X^0$. Average the *lost weighted mass* over the finitely many tuples. Some one tuple loses only $o(1)$ times the original weighted mass. This proves (A), including the growing $k$. It differs from requiring a fixed $k$-tuple to be composed entirely of primitive roots at every prime.

## 3. Isolating each exact-depth column by an actual pole

Write $s_{\mathbf r}=\prod b_i^{r_i}$. Then $(y/2)^R\le s_{\mathbf r}\le y^R$. MixedDepth R1 gives the convergent expansion
$$
 Y_{\mathbf r,d}(z)=
 \sum_{\substack{a_i\ge r_i\\r_i>0}}
 \left(\prod_{i:r_i>0}\binom{a_i-1}{r_i-1}\right)
 f_d\left(z/\prod_{i:r_i>0}b_i^{a_i}\right),
$$
with $a_i=0$ on the complementary indices. On any disk $|z|\le A y^R$, with $A$ fixed, for sufficiently large $y$ every term except $\mathbf a=\mathbf r$ has its argument in the fixed disk of holomorphy of $f_d$ at zero. Their sum is holomorphic there and uniformly $O_{R,A}(1/y)$: use $|f_d(w)|\le C_0|w|$ in that disk and sum the binomial geometric series. Specifically the resulting tail bound is
$$
 C_0 |z|\,s_{\mathbf r}^{-1}
 \left(\prod_i(1-b_i^{-1})^{-r_i}-1\right)\ll_{R,A} y^{-1}.
$$
Thus on this large disk the only possible poles of each column are those of $f_d(z/s_{\mathbf r})$, and there are $O_{R,A}(1)$ of them because $|z|/s_{\mathbf r}\le 2^R A$.

For each row choose once and for all a lift $u_d$ of a surviving simple pole, with residue $r_d\ne0$, on the lattice $M_0^{-1}\Lambda$. It is nonzero. In fixed lattice coordinates, the two integer coordinates of $u_d$ are not both divisible by any sufficiently large rational prime. Hence $u_d\notin b_i M_0^{-1}\Lambda$ for every center when $y$ is large. The point
$$
 z_{\mathbf r,d}=s_{\mathbf r}u_d
$$
is then a genuine simple pole of this column, with residue $s_{\mathbf r}r_d$. It is not a pole of any other exact-depth column. To see this, for another depth vector $\mathbf r'\ne\mathbf r$ with the same total depth, some $r'_i>r_i$. An alleged pole of $f_e(z/s_{\mathbf r'})$ at the indicated point would put $(s_{\mathbf r}/s_{\mathbf r'})u_d$ in $M_0^{-1}\Lambda$, implying both integer coordinates of $u_d$ were divisible by $b_i$. This is impossible by the choice of the lift and unique factorization of the rational primes $b_i$. With $\mathbf r'=\mathbf r$, disjoint old polar sets exclude the other row. The holomorphic tails do not change any of these residues.

Finally $z_{\mathbf r,d}$ is not a pole of $t(z)=-x(z)/y(z)$: the latter has poles only at nonzero points of order two, whereas $s_{\mathbf r}\equiv1\bmod M_0$ and $u_d$ represents the surviving original mark, not of order two. These observations isolate every indicated constant coefficient even in the presence of an arbitrary polynomial in the native coordinate. We do not need to make the poles of different columns disjoint everywhere.

## 4. Quantitative native tail rank

We now prove (1), including a bound for an arbitrary polynomial in $t$, not just a polynomial in the invariant coordinate. Fix $A$ large enough that all selected nodes of section 3 lie in $|z|< A y^R/4$. Choose an outer radius $a\in[A y^R,2A y^R]$ staying at distance at least $c/y^R$ in modulus from every pole in $|z|\le3A y^R$ of any column or $t$. This is possible because all poles in that disk belong to the fixed refined lattice $M_0^{-1}\Lambda$ and there are $O_A(y^{2R})$ such lattice points. Removing intervals of total length less than $A y^R$ proves the assertion for a sufficiently small fixed $c>0$. Take the radius within the range of the holomorphic-tail estimate with $2A$ there.

Let
$$
 F(z)=P(t(z))+\sum_{\mathbf r,d}u_{\mathbf r,d}Y_{\mathbf r,d}(z).
$$
Normalize the maximum of the absolute values of all the constant coefficients, including those of $P$, to one. Multiply by a polynomial $Q(z)$ made of factors $1-z/\rho$ for all possible column poles in $|z|<a$ and powers at most $H$ for the poles of $t$ in the same disk (take the maximum required multiplicity if poles coincide). This clears all poles of $F$ in the disk, and $Q(0)=1$. The column pole count in section 3 is $O_R(m)$; the poles of $t$ have simple order and lattice count $O_R(y^{2R})$. Thus
$$
 K:=\deg Q\le C_R(m+H y^{2R}).
$$
All included poles have a fixed positive minimum distance from zero, and two distinct poles are separated by a fixed positive constant, independent of the tuple. Each selected node is a simple zero of $Q$ and not a zero of higher multiplicity. For fixed constants, on the whole disk and at every selected node respectively,
$$
 \max_{|z|\le a}|Q(z)|\le \exp(C_R K\log y),\qquad
 |Q'(z_{\mathbf r,d})|\ge \exp(-C_R(K+1)\log y).
$$
For the first bound, bound each factor by $1+a/\min|\rho|$. For the second, the omitted factor contributes $1/|z_{\mathbf r,d}|$, and every other factor has absolute value at least the fixed minimum lattice separation divided by $a$; raise to its multiplicity. These are crude but uniform bounds.

On the outer circle, each $f_d(z/s_{\mathbf r})$ is $O_R(y^{2R})$ by the simple-pole estimate for a fixed elliptic function: distance from its poles in its own argument is at least a constant times $y^{-2R}$, and away from poles compactness on a period torus bounds the function. The tails are bounded by section 3. Likewise $|t(z)|\ll_R y^R$ on this circle. Therefore the holomorphic function $G=QF$ satisfies
$$
 \max_{|z|\le a}|G(z)|\le \exp(B),\qquad
 B=C'_R(1+m+H y^{2R})\log y,
$$
after increasing the constant to include the sum of $m$ columns and the $H+1$ polynomial terms. The maximum principle is applied after the pole clearing.

Suppose $F$ has order $n$ at zero. Since $Q(0)=1$ and $t$ is a local coordinate with nonzero linear coefficient in $z$, this is the same order for $G$ in $z$ and for $F$ in $t$. Schwarz's lemma applied to $G(z)/z^n$ gives
$$
 |G(z)|\le e^B 2^{-n}\quad (|z|\le a/2).
$$
If $F$ were identically zero, this estimate would hold for arbitrarily large $n$. Evaluate at a selected node, where all other terms are regular:
$$
 G(z_{\mathbf r,d})=
 Q'(z_{\mathbf r,d})\, u_{\mathbf r,d}\,s_{\mathbf r}r_d .
$$
The fixed nonzero residue and the derivative bound give $|u_{\mathbf r,d}|\le e^{C_R B}2^{-n}$, uniformly for all columns (constants can harmlessly be enlarged).

In a fixed small disk at zero, $t$ is biholomorphic onto a neighborhood of zero; choose a fixed circle $|t|=\rho_0>0$ whose inverse lies in that disk. Shrink the disk so that its points have modulus at most half the minimum possible pole modulus. Then $|Q|\ge2^{-K}$ there, each column is uniformly bounded, and the previous estimate for $G$ holds. It follows by subtraction of the column terms that on this fixed $t$-circle $|P|\le e^{C_R B}2^{-n}$. The coefficient bound from Cauchy's formula for a degree-$H$ polynomial adds at most $\max(1,\rho_0^{-H})$, absorbed in the same type of exponential bound. If $n$ exceeds a sufficiently large constant times $(1+m+H y^{2R})\log y$, all normalized coefficients are strictly smaller than one, a contradiction. This proves (1).

If the rows $h+1,\ldots,N$ of the native coefficient matrix failed full column rank, there would be a nontrivial constant combination of the columns whose coefficients on those rows vanish. Subtract its actual Taylor polynomial through $h$; this gives a nonzero choice of coefficients in (1) of order at least $N+1$. With $H=h$ and the specified sufficiently large $A_R$, the right side of (1) is less than $N+1$: here $m=O_R((\log X)^R)$ and $y^{2R}$ is a fixed power of $\log X$. This proves (B). Since the functions are defined by the original algebraic rows and rational formal difference equations, the native coefficients lie in a fixed number field (one may take the original marking field). The lexicographically first nonzero minor of this finite tail matrix is a well-defined choice by exact characteristic-zero arithmetic. No reduction-dependent row selection is made.

## 5. Local inverse clearing on every tame block, even when centers are not primitive

Let $p\in\mathcal P_X$. For large $X$, $p>y$, $N<p(p-1)$ and $p$ is odd. Work at the actual native place over $p$ in the original unramified completed coefficient ring $\mathcal O$. Use the centered $N$-jet lattice
$$
 V=t\mathcal O[[t]]/(t^{N+1}).
$$
All the operations below preserve this lattice before inversion. In the ordinary multiplicative formal frame, $T=[1+p]^*-1$ and the Teichmuller substitutions $\sigma_\omega=[\omega]^*$ act integrally. The frame change to the fixed algebraic parameter is integral with integral inverse by the ordinary comparison in R32. Tame idempotents have integral coefficients since $p-1$ is a unit, giving a direct sum $V=\bigoplus_{a\bmod p-1}V_a$. In characteristic zero the invariant formal logarithmic coordinate diagonalizes the action: on $z^n$ it has tame weight $a=n\bmod p-1$ and the eigenvalue of $T$ is
$$
 \lambda_n=(1+p)^n-1,\quad v_p(\lambda_n)=1+v_p(n).
$$
The block $V_a$ has rank $q_a\le c_p+1$, counting the positive degrees $n\le N$ in that congruence class. At most one of its degrees is divisible by $p$, because two would differ by a positive multiple of $p(p-1)>N$. No degree is divisible by $p^2$. Write $S_a=\sum v_p(\lambda_n)\le c_p+2$, $B_a=\max v_p(\lambda_n)\le2$ for nonempty blocks.

Here is a general integral matrix lemma, so no cyclicity assumption about the nontrivial tame blocks is needed. If an integral operator $T$ on a free finite DVR module has nonzero characteristic roots $\lambda_j$ of positive integer valuations, put $S=\sum_j v_p(\lambda_j)$ and $B=\max_j v_p(\lambda_j)$. For every integer $r\ge1$,
$$
 p^{S+(r-1)B}T^{-r}
$$
is integral. Indeed write its characteristic polynomial $P(Z)=\prod(Z-\lambda_j)$. The coefficient of $Z^\ell$ in $1/P(Z)$ expanded at zero has valuation at least $-S-\ell B$, by expanding the product of the geometric series $(1-Z/\lambda_j)^{-1}$ and its constant prefactor. Truncate this inverse through degree $r-1$ to $A(Z)$. Then $Q_r(Z)=(1-A(Z)P(Z))/Z^r$ is a polynomial whose coefficients have valuations at least $-S-(r-1)B$. Cayley-Hamilton gives $T^rQ_r(T)=I$. Multiplying by the stated power of $p$ makes $Q_r(T)$ integral. This proves the lemma, including repeated eigenvalues.

For every selected center write $b_i=\omega_i(1+p)^{h_i}$ with $h_i\in\mathbf Z_p^\times$ by the non-Teichmuller requirement of (A). On $V_a$,
$$
 \Delta_i=[b_i]^*-1=\omega_i^a(1+T)^{h_i}-1.
$$
The operator power series is legitimate: the characteristic roots of $T$ are divisible by $p$, so its reduction is nilpotent by Cayley-Hamilton and $T$ is topologically nilpotent on the finite lattice. The displayed series is a unit operator if $\omega_i^a\ne1$, by its unit constant term. If $\omega_i^a=1$, it is $T$ times a unit operator, since its coefficient of $T$ is $h_i$. These assertions also follow directly by reduction modulo $p$ and the nilpotence of $T$. Hence the mixed inverse on this block is $T^{-s_a}$ times an integral unit operator for some integer $0\le s_a\le R$ (the sum of the depth entries having trivial $\omega_i^a$ on that block). The lemma gives, when $s_a>0$,
$$
 S_a+(s_a-1)B_a\le c_p+2s_a\le L_p .
$$
The same clearing bound is automatic if $s_a=0$ or the block is empty. Integral tame decomposition and the actual integral native input $f_d$ prove that $p^{L_p}Y_{\mathbf r,d}$ has integral $N$-jet, for every column. The finite inverse equals the truncated true inverse, since the equations preserve Taylor order and have all nonzero characteristic-zero eigenvalues on positive degrees.

For a depth vector using only primitive centers, the full-row integrality assertion is stronger. The unit measure's trivial tame factor is divisible by the paid $T^R$ under the stated order hypothesis; each primitive difference is $T$ times an integral unit on that factor and a unit on all other factors. Thus the product inverse in the integral group algebra is legitimate. Apply the exact original connected-norm recovery of R32, which commutes with all differences, and uniqueness of the centered solution. This is precisely MixedDepth R1 §5, and gives the native *full* integral germ for those columns. No assumption about integrality of an invariant-coordinate Taylor series is used.

## 6. Same high-degree determinant at all primes

We can drop $p>h$ from the set in (A). Chebyshev's bound $\sum_{p\le u}\log p=O(u)$ and partial summation give $\sum_{h<p\le X}\log p/p=O(1+\log(X/h))=O_R(\log\log X)$, negligible relative to the weighted lower bound of (A). Here $h>X^\varepsilon$ eventually. Thus for every retained prime all selected rows even lie above $p$.

Choose the nonzero minor $\Delta_X$ from (B) before doing any local evaluation. Multiplication of every column by $D_X$ makes it integral at the selected native place above $p$, by section 5. Every column supported on primitive centers has a factor $p^{L_p}$ at that place after multiplication, since its unscaled germ was integral. There are exactly $m_p=2\binom{g_p+R-1}{R}$ such columns. Multilinearity of the determinant proves (2), with no claim that the remaining columns are independent modulo $p$. Because $g_p\ge\delta k/2$,
$$
 m_p/m=\prod_{j=0}^{R-1}(g_p+j)/(k+j)\ge(\delta/2)^R.
$$
Also $c_p=\lfloor N/(p-1)\rfloor\ge N/(2p)$ for $p\le N$. Summing gives (3). Unlike an average of different small minors, the integer multipliers, tuple and row set in (2) are fixed across the entire prime support. The sum records at least the indicated actual ordinary places; it does not silently assert an identical comparison at every other embedding.

## 7. What this does and does not close

This removes two specific obstacles of MixedDepth R1: the exponential-in-$k$ common-support loss and the ineffective native cutoff for its linear exact-depth columns. The growing pool gives $\Theta(k^4)$ columns at depth four, a fixed positive fraction of which have actual integral germs at each selected prime under failure of G1. The same full-rank tail matrix has an explicit clearing and a divisibility saving of order $mX\log X$ at the selected native places. At depth two the analogous construction is unconditional; thus an argument ignoring this distinction cannot prove G1.

The savings in (3) are against the multiplier $D_X^m$, which must itself be paid in a product formula. We have not bounded the determinant at the remaining finite places or the archimedean embeddings with a strictly positive net surplus, and have not proved a matching lower bound on the *actual unscaled* denominator. In particular, the invariant-coordinate large analytic disk does not provide a large native-coordinate disk. The present linear tail-rank bound also does not quantify arbitrary monomial columns. Do not infer G1 from (3) alone. G1 and G2 both remain open.

Inputs, all used with their original rows: 93e06dda R32, commit 46fab499cfa58a69cb87482e519ea0d18d93b64f, especially equations (2), (4), (5) and the full norm recovery; R33, bc8bc9360d568cf3723bc2744c6190ab383694a4, actual poles; R36, fb875383 (pole lattice and non-two-torsion marks); MixedDepth R1, bd3b246cc89760c5f635da39185f3815b840aefd, mixed inverse formula and total-depth integral comparison. We inherit the original arithmetic comparison from these registered results rather than reprove the CM main-conjecture input. The pool selection, quantitative native tail estimate, all-tame-block inverse bound and same-minor savings are proved here. No external unproved preprint or computation is used.
