# R1216 — An integral coordinate formula for the original single-puncture residue

**Status: proved intermediate result.** Date: 2026-12-07 (Asia/Taipei).
Session: Astra-rank2-Sha-405cb21f-20261207.

This gives an explicit, $p$-integral functional for the actual differential of [R1214](R1214-a-single-coleman-residue-on-e289-for-the-original-whole-derivative.md). It includes all coefficients of that differential. A nonzero individual summand or a count of possible summands is not a nonvanishing theorem for their sum.

## 1. The residue on the affine dagger algebra

Let $p>3$, $p\ne17$, and put
$$
E:y^2=x^3+B,\quad B=289,\quad E^\circ=E\setminus\{O\},\quad
\omega=\frac{dx}{2y},\quad \eta=x\omega.
$$
Let $F_\eta=-1/t+O(t)$ be the zero-constant Laurent primitive of $\eta$ at $O$, with $t=-x/y$, as in R1214. For an overconvergent differential on the one-puncture curve define
$$
\mathscr R(\Omega)=-\operatorname{res}_{t=0}(F_\eta\Omega). \tag{1}
$$
Every such differential has a unique expression
$$
\Omega=\left(\sum_{n\ge0}a_nx^n+y\sum_{n\ge0}b_nx^n\right)\omega, \tag{2}
$$
with dagger coefficients: there are $\epsilon>0,C$ such that
$v_p(a_n),v_p(b_n)\ge\epsilon n-C$. This follows by reducing $y^2=x^3+B$ in a sufficiently small strict neighborhood. The invariant differential trivializes the module of differentials on the smooth affine curve.

**Theorem.** For (2),
$$
\boxed{\quad
\mathscr R(\Omega)=\sum_{m\ge0}a_{3m}w_m,\qquad
w_m=(-B)^m\frac{(1/3)_m}{(5/6)_m}.
\quad} \tag{3}
$$
For every good split prime $p=6h+1$, every $w_m$ belongs to $\mathbf Z_p$. More precisely,
$$
\boxed{\quad
v_p(w_m)=
\sum_{j\ge1}
\mathbf1_{\ (p^j-1)/3<m\bmod p^j\le5(p^j-1)/6}.
\quad} \tag{4}
$$
Only finitely many terms on the right are nonzero.

Consequently, if all omitted $a_{3m}$ in a truncation are divisible by $p^N$, the omitted residue is divisible by $p^N$. The functional causes no loss of $p$-adic precision in these coordinates. This statement does not assert that the original $\Omega$ has a uniform integral coordinate model as $p$ varies; the needed coefficient bound must be supplied for that actual $\Omega$.

## 2. Proof of the coordinate formula

On the affine elliptic curve,
$$
d(x^k y)=\big((2k+3)x^{k+2}+2kB x^{k-1}\big)\omega
\qquad(k\ge0), \tag{5}
$$
where the second term is zero at $k=0$. Thus in de Rham cohomology
$$
[x^n\omega]=-\frac{2(n-2)B}{2n-1}[x^{n-3}\omega]\quad(n\ge3),
\qquad [x^2\omega]=0. \tag{6}
$$
Induction gives
$$
[x^{3m}\omega]=(-B)^m\frac{(1/3)_m}{(5/6)_m}[\omega],\qquad
[x^{3m+1}\omega]=(-B)^m\frac{(2/3)_m}{(7/6)_m}[\eta],\qquad
[x^{3m+2}\omega]=0. \tag{7}
$$

The functional (1) sends $\omega$ to $1$, sends $\eta$ to $0$, and vanishes on exact dagger differentials. Indeed
$\operatorname{res}(F_\eta\omega)=-1$,
$F_\eta\eta=d(F_\eta^2/2)$, and integration by parts gives
$\operatorname{res}(F_\eta\,dH)=-\operatorname{res}(H\eta)=0$.
For the last equality, polynomial approximations to $H$ converge on a sufficiently outer fixed annulus. Each polynomial times $\eta$ is an algebraic differential whose only possible pole is $O$, hence has zero residue by the global residue theorem. Continuity gives the claim for $H$. This also proves directly the exactness assertion used here without choosing an arbitrary Coleman constant.

The $y$ part of (2) is exact:
$$
y\sum b_nx^n\,\omega
=d\left(\frac12\sum_{n\ge0}\frac{b_n}{n+1}x^{n+1}\right).
$$
Division by $n+1$ costs only $O(\log n)$ valuation and preserves overconvergence. Applying (7) to polynomial truncations yields (3). For general $p$, the valuations of the rational multipliers in (7) are bounded below by $-O(\log m)$, as also follows by counting the single root of each linear factor modulo $p^j$. Exponential coefficient decay therefore proves convergence and justifies passage to the residue limit.

## 3. Exact valuations and the number of unit multipliers

Write
$$
w_m=(-2B)^m\prod_{i=0}^{m-1}\frac{3i+1}{6i+5}. \tag{8}
$$
At $p=6h+1$, the first solution of $3i+1\equiv0\bmod p^j$ is
$a_j=(p^j-1)/3$, whereas the first solution of
$6i+5\equiv0\bmod p^j$ is $b_j=5(p^j-1)/6$.
For $m=u p^j+r$, $0\le r<p^j$, the two numbers of factors divisible by $p^j$ are
$u+\mathbf1_{r>a_j}$ and $u+\mathbf1_{r>b_j}$.
Their difference is precisely the indicator in (4). Since $p\nmid2B$, summing over $j$ proves (4), including nonnegativity.

There is an exact count:
$$
\#\{0\le m<p^k:v_p(w_m)=0\}=\left(\frac{p+1}{2}\right)^k. \tag{9}
$$
To prove it, suppose an allowed residue $r\bmod P$ has been chosen, where $P=p^k$ and $t=(P-1)/6$. Its last condition says that
$r\in[0,2t]\cup[5t+1,6t]$. The lifts are $aP+r$ for $0\le a<p$.
The new allowed intervals have endpoints
$2hP+2t$ and $5hP+5t$.
Every digit $a<2h$ or $a>5h$ is allowed. In addition, exactly one of the two digits $2h,5h$ is allowed: the former if $r\le2t$, the latter if $r>5t$. There are $3h+1=(p+1)/2$ lifts in either case. Starting from the unique residue modulo $1$ proves (9).

This count concerns the weights, not the coefficients $a_{3m}$ or their weighted sum.

## 4. A finite recursive reader modulo p

The same calculation gives an exact recursion for $\overline{w_m}\in\mathbf F_p$. Let
$H=\binom{3h}{2h}B^h\in\mathbf F_p^\times$ and write $m=pu+r$, $0\le r<p$. Then
$$
\overline{w_{pu+r}}=
\begin{cases}
\displaystyle B^r\,\frac{\binom{3h}{2h-r}}{\binom{3h}{2h}}\,
 \overline{w_u},&0\le r\le2h,\\[6pt]
0,&2h<r\le5h,\\[4pt]
\displaystyle B^{r-p}\,
\frac{\binom{3h}{p+2h-r}}{\binom{3h}{2h}}\,
 \overline{w_{u+1}},&5h<r<p .
\end{cases} \tag{10}
$$
All denominators displayed in $\mathbf F_p$ are units, and the indices on the right are smaller than $m$ except for the initial $m=0$, where $w_0=1$. Thus (10) is a finite computation for each coefficient.

Here is a proof that does not assume an unverified integral cohomology comparison. In one complete block of $p$ factors of (8), the nonzero residues of the numerator and denominator each run through $\mathbf F_p^\times$, so their products agree by Wilson's identity. The factors divisible by $p$ occur at
$i=2h+jp$ and $i=5h+jp$; after deleting one factor $p$ they become $3j+1$ and $6j+5$.

If $r\le2h$, this leaves exactly the product defining $w_u$, and the remaining unit factor is
$$
(-B)^r\frac{(1/3)_r}{(5/6)_r}
=B^r\frac{(2h)!\,h!}{(2h-r)!\,(h+r)!}
\pmod p.
$$
This is the first case of (10). The middle case follows at once from (4).
If $r>5h$, both deleted-factor products have length $u+1$. Put $k=p-r$; then $1\le k\le h$. Taking the complementary $k$ factors in a complete block gives the remaining unit
$$
(-1)^kB^{-k}\frac{(1/6)_k}{(2/3)_k}
=B^{-k}\frac{h!\,(2h)!}{(h-k)!\,(2h+k)!}
\pmod p,
$$
which is the third case of (10). These calculations also apply when $w_u$ or $w_{u+1}$ is divisible by $p$: the cancelled products are exact rational identities before reduction, and (4) establishes integrality of the residual multiplier.

The formula is compatible with the characteristic-$p$ Cartier expansion
$y^{p-1}=(x^3+B)^{3h}$, but this compatibility is not needed as an extra hypothesis.

## 5. Application to the actual original differential

For the $\Omega_p$ constructed in R1214, (3) is exactly its original residue. Combining the formulas, with all the original normalizations retained, gives
$$
\sum_{m\ge0}a_{3m,p}w_m
=12\alpha^3(\alpha^b-1)(1-\beta/\alpha)
(\alpha^{m_0}-1)\frac{\deg\phi}{c}
G_H(0)G'_S(0), \tag{11}
$$
where $m_0$ is R1214's fixed supersingular-marking exponent, not the summation index. The fixed proper realization in R1215 is available if one wishes to remove the moving isogeny and the factor $\alpha^{m_0}-1$ before choosing a representative.

The remaining research task is to compute or constrain the **actual** $a_{3m,p}$ sufficiently to prove that (11) is nonzero for infinitely many $p$. The integral weights, their nonzero support and a nonzero truncation without a tail bound do not prove that statement. The only arithmetic implication used is the sufficient direction of R295: a nonzero original derivative gives finite entire usual $\Sha[p^\infty]$.
