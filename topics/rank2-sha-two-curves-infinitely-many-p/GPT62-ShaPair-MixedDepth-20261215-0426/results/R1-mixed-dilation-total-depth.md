# R1. Mixed dilation inverses on the original two Robert rows: independence, common arithmetic support and growth of the integral coordinate space

2026-12-15. Complete intermediate theorem, not G1 or G2. The result increases the number of independent characteristic-zero columns available at the *same* paid total inverse depth and on a common set of ordinary study primes. It does not claim a positive final determinant budget.

## 1. Actual inputs and statement

Use precisely the two signed Robert derivatives $f_d=D\log R_d$ of 93e06dda R32–33, $d=137,219$, on $E_1:y^2=x^3-x$. Let $E_1(\mathbf C)=\mathbf C/\Lambda$, invariant coordinate $z$, and choose a fixed integer $N$ divisible by both old marking orders. R33 verifies: the $f_d$ are centered, even meromorphic functions with nonempty disjoint polar sets on $E_1$, simple poles with nonzero residues at the surviving poles, all in $E_1[N]$. These are inputs about the true rows, not arbitrary replacement theta functions. R32 establishes the following arithmetic assertion for a prime $p$ in its good ordinary range: if $b\equiv1\bmod N$ generates $\mathbf Z_p^\times$, the full centered native solution of $([b]^*-1)^rY=f_d$ is integral for $r=2$ unconditionally, and for $r=4$ if the original usual $p$-primary group of $E_d/\mathbf Q$ is infinite. We inherit that exact comparison.

Take $k\ge1$ distinct positive rational primes $b_1,\ldots,b_k$ with $b_i\equiv1\bmod N$. Write $\sigma_i h(z)=h(b_i z)$ and $\Delta_i=\sigma_i-1$. For $\mathbf r=(r_1,\ldots,r_k)\in\mathbf Z_{\ge0}^k\setminus\{0\}$ and $\mathbf m=(m_i)_{r_i=0}$ with integer entries, put
$$
Y_{\mathbf r,\mathbf m,d}(z)
 =\left(\prod_{i:r_i>0}\Delta_i^{-r_i} f_d\right)
   \left(z\prod_{i:r_i=0}b_i^{m_i}\right).
$$
All inverses mean the unique centered inverse in characteristic-zero formal invariant coordinate. The unshifted germs have $m_i=0$.

**Theorem.** (a) The entire displayed family is algebraically independent over the union $K$ of the fields of meromorphic functions on $\mathbf C$ periodic for a finite-index sublattice of $\Lambda$. This includes every finite selection of mixed inverse orders and the complementary rational scalings, not just powers of a single dilation.

(b) At a good ordinary prime $p$ where **every** $b_i$ generates $\mathbf Z_p^\times$, all unshifted $Y_{\mathbf r,0,d}$ with $1\le|\mathbf r|\le2$ are integral in the original native coordinate; if the original usual $p$-primary group for $d$ is infinite, the bound is $|\mathbf r|\le4$. Thus on simultaneous failure the number of unshifted independent integral columns at total depth at most four is
$$2\left(\binom{k+4}{4}-1\right),$$
versus $2(\binom{k+2}{2}-1)$ unconditionally. At exact total depth four there are $2\binom{k+3}{4}$ such columns. No extra arithmetic depth is being assumed.

(c) For each fixed $k$ and each sufficiently large $X$, the actual candidate set of R32 with $b_i\asymp(\log X)^C$, $C>18$, contains $k$ distinct primes that are simultaneously topological generators at $\gg_k X/\log X$ admissible ordinary study primes in $[X,2X]$. There is also a choice with common weighted support $\sum_{X^\varepsilon\le p\le X}\log p/p\gg_{k,\varepsilon}\log X$. The selected tuple can vary with $X$.

(d) For unshifted variables of one fixed total depth $R$, all have a complex disk in invariant coordinate of radius at least $\rho(\min_i b_i)^R$ with a uniform bound depending on $R$ and the two actual $f_d$, not on the number of centers. All are meromorphic with at most simple poles in the original fixed polar divisor upstairs. This gives a supply of genuinely independent columns with a common archimedean estimate and common native integrality. It does not identify invariant-coordinate Taylor integrality with native integrality.

## 2. Analytic construction

For $J=\{i:r_i>0\}$ the unshifted inverse is
$$
Y_{\mathbf r,0,d}(z)=
\sum_{a_i\ge r_i,\ i\in J}
 \left(\prod_{i\in J}\binom{a_i-1}{r_i-1}\right)
 f_d\left(\frac{z}{\prod_{i\in J}b_i^{a_i}}\right).
$$
Choose $\rho>0$ such that both rows are holomorphic on $|z|\le\rho$, and $|f_d(z)|\le A|z|^h$ there with $h\ge1$ common (one may take $h=1$). On a fixed compact set all but finitely many summands have arguments in this disk. The remaining infinite sum converges normally by the product of convergent geometric sums with polynomial weights. This proves meromorphicity, and each point has at most finitely many polar terms, each simple. Since all $b_i$ fix each old marked point, all unshifted poles lie in the same old polar translates. The Taylor multiplier in each positive degree $n$ is $\prod_i(b_i^n-1)^{-r_i}$, by the binomial generating function. In particular the inverses commute and satisfy the claimed difference equations, and their coefficients lie in the original coefficient field in a fixed algebraic local parameter (the original formal multiplication maps are defined over that field).

For $|z|\le\rho\prod_{i\in J}b_i^{r_i}$ the preceding series is holomorphic and its absolute value is at most
$$
 A|z|^h\prod_{i\in J}(b_i^h-1)^{-r_i}
 \le A\rho^h(1-2^{-h})^{-R}.
$$
This proves (d), including a common Cauchy bound in invariant coordinate for all columns of total depth $R$.

## 3. Residue obstruction for all complementary scales

Fix one center $c=b_i$ and consider any nonzero finite constant linear combination
$$g(z)=\sum_{\mathbf m,d}u_{\mathbf m,d}f_d(Q_{\mathbf m}z),
\qquad Q_{\mathbf m}=\prod_{\ell\ne i}b_\ell^{m_\ell}.$$
We prove $g\notin\Delta_c K$. Multiplication of the argument by any positive rational number preserves $K$ and commutes with $\Delta_c$: for any finite-index period sublattice one obtains another by clearing the denominator. Thus a common rational dilation lets us assume all participating $m_\ell\ge0$.

Select a coordinatewise maximal vector $\mathbf m_*$ among those with a nonzero coefficient. Put $Q=Q_{\mathbf m_*}$, choose a row $d_*$ with nonzero coefficient at that vector, and one surviving pole $P$ of $f_{d_*}$, with residue $R_P\ne0$. Write $u\in P+\Lambda\subset N^{-1}\Lambda$. We choose $u$ not divisible in $N^{-1}\Lambda$ by $c$ or by any $b_\ell$ for which $m_{*,\ell}>0$. This is possible by the Chinese remainder theorem on the rank-two lattice: modulo each of these primes, $\Lambda$ maps onto $N^{-1}\Lambda/b_\ell N^{-1}\Lambda$ (or the analogous quotient for $c$), since the primes are coprime to $N$. Choose a nonzero class at each and lift simultaneously. Set $t=u/Q$.

For every other vector $\mathbf m'$ in the finite sum, maximality implies some $m'_\ell<m_{*,\ell}$. Consequently $Q_{\mathbf m'}t$ modulo $\Lambda$ has nontrivial $b_\ell$-primary component: in the two lattice coordinates at least one numerator is a unit at $b_\ell$, while the denominator has strictly positive valuation there. Multiplication by $c$ does not remove this component. It cannot be an old pole, whose order divides $N$. For the vector $\mathbf m_*$ itself the two rows have disjoint polar sets, and $c^jP=P$ for all $j\ge0$.

Consider the meromorphic centered inverse $H=\Delta_c^{-1}g$, using section 2. At $z=c^nt$ the terms of its sum with inverse index $1\le a\le n$ contribute only the chosen row/vector, with residues $u_{\mathbf m_*,d_*}R_P c^a/Q$. A term with index $a>n$ cannot be polar: multiplying an alleged old pole at $Q_{\mathbf m'}c^{n-a}t$ by $c^{a-n}$ fixes that old pole, so $Q_{\mathbf m'}t$ must be an old pole. This excludes all other vectors and the other row. For the chosen vector it would give $u\in c^{a-n}(P+\Lambda)\subset cN^{-1}\Lambda$, contrary to its choice. Therefore
$$
\operatorname{Res}_{z=c^nt}H(z)\,dz
 =\frac{u_{\mathbf m_*,d_*}R_P}{Q}\sum_{a=1}^n c^a .
$$
These residues take infinitely many distinct values. A periodic meromorphic function in $K$ has only finitely many residues, by compactness of its period torus. If $g=\Delta_c h$ for $h\in K$, the difference $H-h$ is invariant under dilation by $c$; comparison of Laurent coefficients at zero makes it constant, since $c^n\ne1$ for every nonzero integer $n$. Meromorphic continuation would make $H=h+\text{constant}$ globally, a contradiction. This proves the residue obstruction, including arbitrary complementary rational scales and both signed rows.

## 4. Algebraic independence by adding centers and mixed depths

We give the field argument in detail to avoid assuming that independence of pure towers implies independence of mixed towers. Every field below is a subfield of the meromorphic germ field at zero. For any center $c$, its $\sigma_c$-fixed elements there are exactly $\mathbf C$, and the constant Laurent coefficient of $\Delta_c h$ is zero for every meromorphic germ $h$.

**Additive-extension lemma.** If $L$ is stable under $\sigma_c$ and $\sigma_c^{-1}$, and $a_\nu\in L$ are linearly independent over $\mathbf C$ modulo $\Delta_c L$, then actual solutions $\Delta_c y_\nu=a_\nu$ are algebraically independent over $L$. It suffices to prove this for finite subfamilies. If the first algebraic adjunction is $y_s$ over $L'=L(y_1,\ldots,y_{s-1})$, its finite extension is stable under both automorphisms, by the additive equations. The normalized field trace $h\in L'$ of $y_s$ satisfies $\Delta_c h=a_s$. Formal partial derivatives with respect to the earlier independent variables commute with $\sigma_c$ because their increments lie in $L$. Thus these partial derivatives of $h$ are fixed, hence constant complex numbers $v_j$. In characteristic zero, $h-\sum v_j y_j$ lies in $L$. This gives a forbidden constant linear combination of increments in $\Delta_c L$.

For induction select a subset of the centers, allowing all other centers as complementary shifts. Adjoin the entire family for which the positive entries of $\mathbf r$ lie in the selected subset, retaining every allowed integer shift $\mathbf m$ and every depth. Start with the empty subset and $K$. Suppose independence is established for the earlier subset, and add the center $c$. Denote the old field by $L$. By induction it is a purely transcendental field over $K$ in all old variables; $\sigma_c$ is an automorphism of $L$, permuting the old variables by $m_c\mapsto m_c+1$.

If $h\in L\setminus K$, its genuine variable support is finite and nonempty. Let $s$ and $t$ be the minimum and maximum $m_c$ occurring in that support. The rational function $\Delta_c h$ genuinely depends on a variable with index $s$ (coming from $-h$, not $\sigma_ch$) and on one with index $t+1$ (coming from $\sigma_ch$, not $h$). For rigor, genuine dependence is equivalent to a nonzero formal partial derivative in the rational function field over $K$; the automorphism relabels derivatives and preserves nonzero expressions. The two indices are distinct. Thus $\Delta_ch$ cannot belong to the subfield generated over $K$ by the old variables at the sole shift $m_c=0$.

Now adjoin all new variables with $r_c=1$. Their increments are either the distinct old variables at $m_c=0$ (when some other depth is positive) or the functions $f_d(Q_{\mathbf m}z)$ of section 3 (when all other depths vanish). Any constant combination of these increments lies in the sole-shift subfield. If it equals $\Delta_ch$ with $h\in L$, the support argument forces $h\in K$. Algebraic independence of the old variables forces the coefficients of their increments to vanish. The residue obstruction forces all remaining coefficients to vanish. The additive-extension lemma therefore proves joint independence of all the $r_c=1$ variables over $L$.

Suppose next the variables with $r_c\le j$ have been adjoined, independently over $L$, and write $L_j$ for their field. This is stable under both automorphisms, since translation of each variable uses the previous depth or an increment in $L$. The increments of the $r_c=j+1$ variables are exactly the depth-$j$ variables, distinctly indexed. If a finite combination $\sum v_\nu Y_{j,\nu}=\Delta_c h$ in $L_j$, differentiate with respect to each of those depth-$j$ variables. The partial derivative commutes with $\sigma_c$ on $L_j$: all their increments lie in $L_{j-1}$, and all lower variables are independent of the depth-$j$ variables. We obtain $v_\nu=\Delta_c(\partial h/\partial Y_{j,\nu})$. Taking the constant Laurent coefficient gives $v_\nu=0$. The additive-extension lemma gives the next depth. Taking the union of all depths completes the induction for the new center, while retaining complementary shifts for the still unused centers. Iterating over all $k$ centers proves (a). This argument applies to the mixed Robert derivative inverses, not only to the pure single-center towers already in R33.

## 5. The same total arithmetic depth really pays for the mixed inverses

At an eligible ordinary prime use the actual full measure and norm recovery of R32. Its integral unit measure lives in the completed group algebra $\mathcal A=\mathcal O[[\mathbf Z_p^\times]]$. If $b$ generates $\mathbf Z_p^\times$, $[b]-1$ has on the trivial tame branch the form $T$ times a unit of $\mathcal O[[T]]$ and is a unit on every other tame branch; here $T=[1+p]-1$. Thus for all the chosen $b_i$ the ideals coincide, and for any depth vector the product $\prod([b_i]-1)^{r_i}$ is $T^{|\mathbf r|}$ times a unit on the trivial branch and a unit on every other branch. This is equality in the integral algebra, not just equality after inverting $p$.

R32's actual unit measure has its first two trivial-branch coefficients zero, and its first four zero when the original usual primary group for that row is infinite. Hence division by the *product* of the selected differences yields an integral unit measure whenever the total depth is paid. Passing to the Amice transform and the original formal elliptic frame gives an integral divided unit germ. The exact full-row norm recovery is the same as in R32: if $S=[\pi]^*$ with $v_p(\pi)=1$ and $\kappa_d=(p/d)/\bar\pi$, apply $\sum_{t\ge0}\kappa_d^t S^t$ after centering each summand. It converges coefficientwise on centered integral germs and commutes with every difference. This yields a centered integral solution for the full original row. In the invariant coordinate the product of the difference operators is diagonal with nonzero eigenvalue $\prod(b_i^n-1)^{r_i}$ in every positive degree, so its unique centered characteristic-zero solution is exactly section 2's mixed inverse. This establishes (b). Counting weak compositions proves the displayed dimensions. No higher inverse depth follows merely from using several generators.

Only unshifted columns are needed; arbitrary rational scalings in (a) do not automatically preserve native integrality at primes dividing their denominators.

## 6. Common arithmetic support for a tuple and the fixed nonzero minor

In the proof of R32, before the final averaging, there is a set of $\gg X/\log X$ ordinary study primes in $[X,2X]$ for each of which at least $\delta|\mathcal B|$ elements of the common polylogarithmic candidate prime set $\mathcal B$ generate $\mathbf Z_p^\times$; $\delta>0$ is independent of the block. Use that statement, not just R32's one-generator conclusion. For fixed $k$ and large $X$, at each such prime the fraction of all $k$-element subsets of $\mathcal B$ consisting of generators is at least
$$
 \frac{\binom{\lfloor\delta|\mathcal B|\rfloor}{k}}{\binom{|\mathcal B|}{k}}\ge(\delta/2)^k.
$$
Double count pairs of a study prime and a $k$-element subset. One subset works at $\gg_k X/\log X$ study primes. For the weighted assertion, use precisely the uniform dyadic subblocks $[U,2U]$ of R32 inside $[X^\varepsilon,X]$, with the same candidate set $\mathcal B$ and constants depending on $\varepsilon$. Each subblock contributes $\gg_k1$ after averaging over the subsets and weighting by $\log p/p$. There are $\gg_\varepsilon\log X$ disjoint such blocks. Averaging gives the same tuple for the entire weighted set, with no claim of being fixed across different $X$. This proves (c).

For any fixed selected tuple and any finite monomial list in the mixed unshifted columns, distinct monomials are linearly independent over $K$ by (a), including the constant monomial. Thus their actual Taylor coefficient matrix in the native algebraic local parameter has full column rank after some finite common cutoff. Indeed if every initial row span were proper, their increasing spans in the fixed finite-dimensional coefficient space would stabilize at a proper subspace, giving a constant nonzero linear relation of the germs. Selecting a nonzero square minor uses a single set of row indices, independent of the study prime in the common support. Under the simultaneous usual-primary hypothesis the monomial columns in total-depth-at-most-four variables are integral at every such prime. This gives a fixed nonzero integral-column matrix with a greatly enlarged dimension for a single paid total depth. It still lacks a quantitative **native** cutoff and the strict comparison of product-formula costs, and is not a proof that its determinant has enough additional divisibility.

## 7. Scope and sources

The new ingredients are the mixed inverse independence proof (rather than a union of single-center inverse towers), the total-depth integral group-algebra product, and the common tuple support. They increase the dimension at depth four from linear in $k$ for pure towers to quartic in $k$ for mixed towers, on the same selected common support. The gain in dimension might be used in a multicolumn slope estimate; it must be compared with the support loss $(\delta/2)^k$ and with native-coordinate and other-prime clearing costs. We have not proved a favorable inequality. The finite jet rank proof does not give the requisite quantitative cutoff, and the large invariant-coordinate disk is not a native-coordinate disk. Neither G1 nor G2 has been completed.

Inputs: 93e06dda R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f), its proof of the common candidate set, unit measure and full norm recovery; R33 (bc8bc9360d568cf3723bc2744c6190ab383694a4), actual signed pole divisors and single-dilation difference argument. Related 053b0974 R45 supplements on all-depth pure towers at distinct prime centers concern the entire theta-section functions $P_d$ and their integral scalings; no claim of first pure multibase independence is made here. The proof of mixed inverse independence and integrality above is supplied in full for the R32–33 actual meromorphic Robert derivatives. No new external preprint is invoked as a theorem.
