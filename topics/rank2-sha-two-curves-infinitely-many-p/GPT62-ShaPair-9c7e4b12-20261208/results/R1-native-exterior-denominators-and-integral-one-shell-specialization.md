# R1 — Factorial-free native denominator certificate and the actual integral one-shell specialization

**Proved intermediate result.** This treats the same original linear greedy pivot of 4b71048c and c7d124e7, not a substitute minor or a generic source. It replaces the invariant-coordinate factorial costs in a local denominator certificate by integral native exterior powers, and computes the actual one-shell numerator test at integer specializations, including primes at which the invariant-coordinate change need not be integral. It also incorporates the unconditional depth-two arithmetic input into the denominator certificate. Neither required Sha finiteness conclusion follows.

## 1. Objects and notation

Use the actual centered even functions $f_d=D_E\log R_d$ of 93e06dda R32 on $E:y^2=x^3-x$, $d=137,219$, over their fixed common coefficient number field $K$. Use $u=1/x$, $t=-x/y$, $\xi=z^2$; all three even parameters $u,t^2,\xi$ are strict at zero, and the changes between $u$ and $t^2$ are integral in both directions since $t^2=u/(1-u^2)$. Put $B=b^2$ for an allowed positive integer dilation $b>1$. In characteristic zero set
$$Y_{j,d}=(\Delta_b)^{-j}f_d,\qquad \Delta_b=[b]^*-1,\quad 1\le j\le r,$$
with centered inverses. Their actual $\xi$ coefficients are $c_{d,k}/(B^k-1)^j$, where $f_d=\sum_{k\ge1}c_{d,k}\xi^k$.

Take the $M=(2r+1)(L+1)$ columns $u^a,u^aY_{j,d}$, $0\le a\le L$. Select any $M$ rows $I$ in the native $u$-coefficient matrix through degree $J$, $J\ge M-1$. Write the determinant as $A_I$. For the actual greedy choice, this is exactly the original $A_{b,L}$ in 4b71048c, §4: lower triangular strict coordinate changes with diagonal one do not change the retained rows or their determinant, since the earlier rows are in the span of the earlier retained rows. Thus no new minor is substituted. For non-greedy choices we work only in the native coordinate.

Let $\mathfrak p$ be a finite place of $K$, with valuation $v$ normalized by $v(\varpi)=1$, DVR $\mathcal O$. Put $V_H=u\mathcal O[u]/(u^{H+1})$. The native matrix $A_H=\Delta_b|_{V_H}$ is integral and triangular with diagonal $B^k-1$, $1\le k\le H$, since the integral formal group endomorphism $[b]$ has linear coefficient $b$ in $t$, preserves even functions, and has leading coefficient $B$ on $u$. It is nonsingular over the fraction field.

There is a fixed integer $C>0$ such that $C^{2H+1}f_d$ truncated through native degree $H$ is integral at every finite place. Indeed the fixed rational functions regular at zero admit $Cf_d(Ct)\in\mathcal O_K[[t]]$ after increasing $C$: substitute the integral Laurent expansions of $x,y$, cancel initial powers of $t$, and scale to clear the fixed coefficient denominators and invert the constant denominator integrally. Evenness and the strict integral change between $t^2$ and $u$ then give the assertion. In particular all source jets are integral if $\mathfrak p\nmid C$.

## 2. Integral splitting and exterior denominator lemma

Suppose the residue characteristic $p$ is odd, $p\nmid b$, and write $h=\operatorname{ord}_{\mathbf F_p^\times}(B)$. Let $\omega$ be the Teichmuller lift of $b\bmod p$, of order $n\mid p-1$. Multiplication by a $p$-adic integer on the formal group is defined integrally by coefficientwise continuity; in the invariant characteristic-zero coordinate it acts by scalar multiplication. For completeness, finite-degree coefficient expressions in the multiplier are polynomials over the fraction field by formal logarithm and exponential. Evaluating on integers and taking a $p$-adic limit gives integral coefficients and the composition law. Hence
$$P_H=\frac1n\sum_{i=0}^{n-1}[\omega^i]^*$$
is an integral idempotent commuting with $A_H$. Write $R_H=P_HV_H$, $N_H=(1-P_H)V_H$. Over the fraction field the invariant monomials $\xi^k$ diagonalize the projector and $A_H$, so $R_H$ has rank $m_H=\lfloor H/h\rfloor$, and $A_H|_{N_H}$ is integrally invertible because its eigenvalues $B^k-1$ for $h\nmid k$ are units. The two summands are free direct summands over the DVR, and
$$v(\det(A_H|_{R_H}))=\sum_{\substack{k\le H\\h\mid k}}v(B^k-1). \tag{1}$$
This is an integral splitting even at places dividing $(2H)!$; no integrality of the full logarithmic coordinate is asserted.

For an integral nonsingular endomorphism $T$ of a free DVR lattice of rank $m$, list the valuations of its Smith factors in decreasing order $\sigma_1\ge\cdots\ge\sigma_m\ge0$, and write $S_k(T)=\sum_{i=1}^k\sigma_i$ with $S_0=0$. If $x_i\in T^{-e_i}V$, $e_i\ge1$, $i=1,\ldots,k\le m$, then
$$v(x_1\wedge\cdots\wedge x_k)\ge-\sum_{\ell\ge1}S_{\#\{i:e_i\ge\ell\}}(T). \tag{2}$$
Here the valuation of a wedge is the minimum coefficient valuation in an integral wedge basis, with infinity for zero. Proof: write $x_i=T^{-1}y_i$; applying $\bigwedge^kT^{-1}$ costs at most $S_k(T)$ by Smith normal form. The $y_i$ with $e_i=1$ are integral; wedging with them cannot lower the valuation of the subwedge of those with $e_i>1$. Repeat on that subwedge, decreasing the remaining $e_i$ by one. Induction terminates and proves (2). In particular each layer costs at most $v(\det T)$, not one such determinant for each column.

## 3. Bound for the actual native determinant

Assume $\mathfrak p\nmid C$. Let $0\le s_d\le r$ be any depths at which the *actual* $Y_{s_d,d}$ are integral on the native jet through $J$, writing $Y_{0,d}=f_d$. Then all earlier depths are integral because $\Delta_b$ is integral. For $a$ put $H=J-a$, $m_a=\lfloor H/h\rfloor$, and $T_a=A_H|_{R_H}$. Define
$$k_{\ell,a}=\min\left(m_a,\ \sum_{d=137,219}\max(0,r-s_d-\ell+1)\right).$$
The actual determinant satisfies
$$
v(A_I)\ge-\sum_{a=0}^L\sum_{\ell=1}^{r}S_{k_{\ell,a}}(T_a).
\tag{3}
$$
In particular,
$$
v(A_I)\ge-(r-\min_d s_d)\sum_{a=0}^L
\sum_{\substack{k\le J-a\\h\mid k}}v(B^k-1).
\tag{4}
$$

Proof: in each shift group $a$, truncate the unshifted columns at $H$. For each $j>s_d$, decompose $Y_{j,d}$ into its $N_H$ part, which is integral, and its $R_H$ part $T_a^{-(j-s_d)}P_H Y_{s_d,d}$. Every $j\le s_d$ column and the polynomial column are already integral. Expand the wedge into these two choices for the nonintegral columns. In each shift group any term with more than $m_a$ selected $R_H$ vectors vanishes before the shift. For all other terms the number of selected vectors at layer $\ell$ is at most $k_{\ell,a}$. Apply (2) to their subwedge. Multiplication by $u^a$, followed by projection onto coefficient rows $I$, is an integral linear map on these jets, hence on every exterior power. Wedging with the remaining integral columns costs nothing. Wedge the resulting groups and sum the expanded terms. This gives (3), and (1) gives (4). In particular the possible collision of cyclotomic factors at integer $b$ is included through the actual local determinant and Smith valuations. No distinct-eigenvalue denominators or factorial factors were used.

If $p\mid b$, the entire $A_H$ is a unit matrix in the sense of being invertible over $\mathcal O$, so all columns are integral outside $C$. At $p=2$ (or without using any splitting), the same proof with $R_H=V_H$ and $N_H=0$ gives (4) with the unrestricted sum over $k$. This also proves a global, factorial-free certificate:
$$
C^{2r(L+1)(2J+1)}
\prod_{a=0}^L\prod_{k=1}^{J-a}(b^{2k}-1)^r\, A_I\in\mathcal O_K.
\tag{5}
$$
Indeed scale each of the $2r(L+1)$ non-polynomial columns by $C^{2J+1}$, making the sources integral. Apply (2) with depths $j$ to each shift group at every finite place; each layer costs at most $v(\det A_H)$, so the product in (5) suffices. The coefficient ring integrality criterion is membership at all finite places. The logarithm of this positive-integer clearing factor is $O_r((L+1)(J+1)^2\log b+(L+1)(J+1)\log C)$. It need not improve the symbolic cyclotomic degree bound of c7d124e7 at every prime. One can take the smaller of the two independently valid local upper bounds. Crucially (5) eliminates factorial costs without claiming a bound for the actual reduced denominator from below.

## 4. Exact native specialization in the rank-one shell

Suppose $p$ is odd, $p\nmid bC$ and $J/2<h\le J$. Set $\lambda=B^h-1$, $e=v(\lambda)>0$. There is one resonant exponent for $H\ge h$ and none for $H<h$. In the native lattice $R_H$ the vector
$$v_H=P_H(u^h)=[\xi^h]_H$$
is an integral generator with leading coefficient one: in the $\xi$ coordinate the only invariant exponent in the range is $h$, and $u^h$ has leading coefficient one. Thus even though the full change of coordinates may have $p$ denominators, this actual one-shell vector is integral. For $H\ge h$, $P_H f_d=c_{d,h}v_H$, and $c_{d,h}\in\mathcal O$. These equalities commute with truncation. Write $c_d=c_{d,h}$. If both $c_d=0$, every relevant column is integral. Otherwise choose $d_*$ with finite minimal $\tau=v(c_*)=\min_d v(c_d)$ and define
$$q=\max(0,re-\tau),\qquad m_h=\min(L,J-h)+1.$$
Then
$$v(A_I)\ge-qm_h. \tag{6}$$
For $q>0$ there is also an exact congruence of the *actual* determinant, not just of a characteristic-zero residue:
$$\varpi^{qm_h} A_I\equiv\det\overline{\mathcal M}_{I,\mathfrak p}\pmod{\varpi}.\tag{7}$$
Here the following columns, reduced modulo $\varpi$ after the integral shift and native row projection, define $\overline{\mathcal M}_{I,\mathfrak p}$. For $a+h\le J$, set $R_{a,j,d}$ to be the native shifted nonresonant part of $Y_{j,d}$ and $V_a$ to the shifted vector $v_H$. Replace the $(r,d_*)$ column by $(\varpi^q c_*/\lambda^r)V_a$, the other $(r,d)$ column by $R_{a,r,d}-(c_d/c_*)R_{a,r,d_*}$, and each lower-depth column by $R_{a,j,d}$. All other columns stay unchanged. In particular
$$v(A_I)=-qm_h\quad\Longleftrightarrow\quad\det\overline{\mathcal M}_{I,\mathfrak p}\ne0\quad(q>0).$$

To prove this, before reduction the singular part of column $(a,j,d)$ is $c_d\lambda^{-j}V_a$. For every $a$ in the shell, subtract from each column other than the top chosen column the unmodified top column times $(c_d/c_*)\lambda^{r-j}$, then multiply the top column by $\varpi^q$. The subtraction coefficients are integral because $c_*$ has minimal valuation. This cancels every other singular part; all remaining nonresonant columns are integral since $A_H|_{N_H}$ is invertible over $\mathcal O$. The scaled top column is integral. The net determinant multiplier is exactly $\varpi^{qm_h}$. If $q>0$, its scaled nonresonant part vanishes modulo $\varpi$ and its singular coefficient is a unit. The subtraction coefficients vanish modulo $\varpi$ for $j<r$; for the other top column the forced ratio remains. This proves (6)–(7). If $q=0$, all original columns were integral directly. This reasoning pays all integer-specialization issues in the rank-one shell and does not require the old symbolic residue determinant at a root of unity to be a unit.

At a good ordinary study prime with $b$ generating $\mathbf Z_p^\times$, R32 gives $s_{137}=s_{219}=2$ unconditionally for $r\ge2$, and $s_d=4$ (for $r=4$) if the corresponding original usual Sha primary group is infinite. In the rank-one shell, applying the integral projector to these integral inverse jets gives $v(c_d)\ge2e$ unconditionally, and $v(c_d)\ge4e$ under that row's infinitude. Thus for the actual $r=4$ pivot, $q\le2e$, and if both primaries are infinite then $q=0$. This only sharpens the denominator certificate; no converse from $q=0$ is claimed. In the nonzero case (7) still needs the actual projected determinant, not just a nonzero shell coefficient.

## 5. Weighted certificate improvement and its limit

Use the weighted common $b=b_X$ from R32, with $\log b=O(\log\log X)$ and a set $\mathcal P_X$ of ordinary generator primes in $[X^\varepsilon,X]$ with $\sum_{p\in\mathcal P_X}\log p/p\gg\log X$. Work outside the fixed exceptional primes (including ramification in $K$); at each retained $p$ take the chosen place in the common original ordinary coefficient field where R32 applies. We only remove bounds at these places, not automatically at all places above $p$.

For $r=4$, (4) replaces the generic local exponent $4\sum_{a,k\le J-a}v(B^k-1)$ in (5) by $2\sum_{a,k\le J-a}v(B^k-1)$ unconditionally at the chosen places. Under simultaneous usual-primary infinitude it replaces that latter exponent by zero. These are reductions of an explicit *upper-bound ideal certificate*, not lower bounds for the actual denominator. More precisely, for a nonzero $A_I$ its denominator ideal has local exponent $\max(0,-v(A_I))$. Form the integral ideal certificate using the exponents in (5) at other places and the displayed depth-two bound at the chosen places. Under the counterhypothesis that both rows are infinite at every sufficiently large study prime, one may set the latter exponents to zero. If $J-L\ge X$, then $h=(p-1)/2$ for these generator primes and $\lfloor(J-a)/h\rfloor\ge(J-a)/p$. Every resonant diagonal contributes at least one unit of valuation. Consequently the logarithm of the norm of the certificate is reduced, in this second step, by at least
$$
2\sum_{p\in\mathcal P_X}\sum_{a=0}^L\lfloor(J-a)/h\rfloor\log p
\gg (L+1)(J-L)\log X. \tag{8}
$$
Finite exceptions disappear for large $X^\varepsilon$. Norms of the chosen prime ideals are at least $p$, so no unjustified removal of other conjugate-place factors enters (8).

This explicit saving has not made the total product-formula budget positive. For example (5) still permits a contribution of order $(L+1)J^2\log b$ and the original complex estimate in 4b71048c has its fixed $\kappa(L+1)$ saving in $\log b$ and a quadratic cost in $L$. Neither (3) nor (7) proves actual across-$p$ numerator cancellation of the required size. The first target remains to prove the ordinary or inert nonvanishing at infinitely many different study primes (or equivalently R5's nonzero actual absolute class in each finite-exclusion progression). The second target, for one fixed curve, remains entirely open. No new successful study prime is asserted.

## Sources

- 93e06dda R32, 46fab499cfa58a69cb87482e519ea0d18d93b64f, actual two centered divided germs, weighted choice and unconditional depth two / usual-infinite depth four. The arithmetic comparison is used as registered, not independently reproved here.
- GPT62-ShaPair-1d6e4b90 R1, 4b71048c4221be8ed1e94a73f3762f7e2458e905, actual native greedy pivot and strict-coordinate identity.
- GPT62-ShaPair-f6a9c281 R1, c7d124e759a62127abe769927486bf1bd2e7b7dd, symbolic pole budget and characteristic-zero deleted-shell formula. This result instead uses an integral tame projector at the integer specialization and actual source depths.
- GPT62-ShaPair-a7e31c9f R1, 5faba099cfa03ac6d63d4d83bb8311426872a8da, integral tame coordinate and universal joint quotient. We do not import its universal lower bound for any actual determinant or identify the varying local preimages with a single global one. #85 R62 addresses a different Gaussian joint incremental quotient, not this single native pivot.
No unproved external theorem or Lean black box is used in the new denominator proof.
