# R22 — Exact translates of original mixed minors and sharp inert radii

**Status: proved intermediate result. No usual-primary infinitude or extra valuation of the containing R4 determinant follows from the embedded submatrices.**

References to R4, R5, R11 below mean this session’s original-row results; the sharper unconditional two-variable bound is cited directly from session Astra-ShaPair-371d49f5 R8.

Fix a sufficiently large inert prime $p$, either original marked curve, and the integral CM frame of R5/R11. Write $D=\mathcal D$, $\Theta=(D^p-\eta L)/p$, $q=p^2$ and $h_{a,b}=(D^bH_a)(O)$. If $a>0$ these are the actual raw entries of R4. For every pair of fixed nonnegative integers $a,b$ there is a restricted function $\Phi_{a,b}\in K\langle Z\rangle$ over the local marking field such that
$$
 \Phi_{a,b}(0)=h_{a,b},\qquad
  \eta^{-j}\frac{a!}{(a+j)!}h_{a+j,b+pj}=\Phi_{a,b}(j)\quad(j\ge0).
                                                                    \tag{1}
$$
In particular for any fixed finite sets of original rows and columns their translated rectangle, after an explicit factor on each row, tends entrywise to the original rectangle along positive integers $j\to0$ $p$-adically. This applies simultaneously to all entries, vanishing or nonvanishing. Every nonzero original square minor then recurs with its exact normalized valuation for sufficiently close such $j$, as do all its finite Smith exponents.

For the Taylor series in the two Lie variables, retain just one line $l=pk+c$ on the positive-row array, for *any* fixed even integer $c$. This individual infinite subseries has equal-radius open bidisk of convergence of exact radius
$$
                               p^{-p/(p^2-1)}.                         \tag{2}
$$
At valuations $v(u)=x,v(z)=y$ a necessary convergence condition on this subseries is the strict inequality $x+py>p/(p-1)$. The entire original kernel, its positive-row part, and each of their nonzero tame projections $l-pk\bmod(q-1)$ have the sharp equal-radius bound (2), under either possible behavior of the usual primary group. On a nonzero tame projection one also needs $px+y>p/(p-1)$. Deleting finitely many parallel lines from a nonzero tame projection preserves its sharp radius. The density of the original indices on a single parallel line is zero in large squares.

## The full rectangular translation

R11's geometric expansion of $(\eta L+p\Theta)^j$ on $D^bH_{a+j}$ gives the exact series
$$
 \Phi_{a,b}(Z)=\sum_{v\ge0}\binom Zv (p/\eta)^v
       \frac{a!}{(a+v)!}(\Theta^vD^bH_{a+v})(O).
$$
The evaluation is integral before both displayed factorial denominators. A lower bound on the Gauss valuation of the $v$th summand is
$v-v_p(v!)-v_p((a+v)!/a!)$, which tends to positive infinity for each fixed $a$ and $p>3$. Thus formal substitution at $Z=0$ gives the claimed value. At a nonnegative integer $j$ the sum terminates at $v=j$; the elementary identity comparing $\binom{a+j}{j-v}$ with $\binom jv$ in the R11 expression proves (1). No symmetry or local unit basis change is needed for (1).

There is a uniform finite-block precision. If $p^H\mid j$, then
$$
 v_p(\Phi_{a,b}(j)-h_{a,b})\ge H+
 \inf_{v\ge1}\{v-v_p(v)-v_p((a+v)!/a!)\}.                          \tag{3}
$$
In fact $\binom jv=(j/v)\binom{j-1}{v-1}$. For $0\le a\le p^2-2$ the infimum is nonnegative; for $a=p^2-1$ it is at least $-1$. To verify the first assertion for $1\le v<p$, the interval $(a,a+v]$ contains at most one multiple of $p$, of valuation at most two, and when $v=1$ its right endpoint is at most $p^2-1$. For the last row $a=p^2-1$, $v=1$ can cost two. For $v\ge p$, the valuation sum on any interval of length $v$ ending at $a+v$ is at most $v/(p-1)+\lfloor\log_p(p^2+v)\rfloor$ by counting multiples. Adding $v_p(v)\le\log_p v$ still gives at most $v$ for $v\ge p\ge7$: at $v=p$ the real upper bound $p/(p-1)+\log_p(p^2+p)+1$ is less than $p$, and its derivative for $v\ge p$ is at most $1/(p-1)+2/(p\log p)<1$. This proves the precision claim. Thus the first digit block deprived of its last row recurs modulo $p^H$ at every $p^H\mid j$ after the stated row normalization, and the full square recurs modulo $p^H$ at every $p^{H+1}\mid j$. The frequencies refer to the translating integer $j$. Different translated rectangles can overlap. This is not an assertion of a direct sum of the copies in the original R4 minor.

For an arbitrary fixed integral square seed invertible over $K$, choose precision strictly larger than its determinant valuation. At sufficiently close translates (1) then gives integral matrices with the same valuations of all determinantal ideals: a minor divisible by the precision remains so, and a minor of smaller valuation retains its valuation. The nonzero seed supplies a determinantal divisor of smaller valuation in every size. This proves the assertion about every Smith exponent. Explicitly the row-normalized determinant differs from the translated raw one by $\eta^{-jn}\prod_a a!/(a+j)!$ for $n$ indexed rows. The row normalization generally costs powers of $p$ and the translated rows and columns need not be inside a specified fixed R4 pivot square.

## Sharp projected radii

Use the genuine inert estimate [Astra-ShaPair-371d49f5 R8, (1)](../../Astra-ShaPair-371d49f5-20261204/results/R8-two-variable-inert-divisibility-on-the-unchanged-pivot.md),
$$
 v_p(h_{k,l}/(k!l!))\ge-\lfloor p(k+l+1)/(p^2-1)\rfloor .
$$
It proves the convergent lower-radius bound (2) for every coefficient restriction of the original series. Its supplement treats the quadratic budget of the nonzero determinant.

For the other direction, choose $a\ge1$ large enough that $b=pa+c>a+1$ (and hence nonnegative). Here $a+b$ is even. The raw marked Hecke calculation of R11 (4) applies directly at these two exponents: in the R69 lattice sum substitute $z=\beta\gamma/\alpha_d$, giving the factor $\bar\gamma^{a+b+1}/N(\gamma)^{b+1}$. The paired negative and positive marks supply the original $-4$ and the odd Hecke power retains its original finite character. Apart from the nonzero marking and period factors the value is $b! L(\bar\psi_d^{a+b+1},b+1)$; its unitarized argument $(b-a+1)/2$ is greater than one. Thus $h_{a,b}\ne0$ for *this* original curve on *this* line.

Take $j=p^h$ in (1). For all sufficiently large $h$, continuity yields the exact coefficient valuation
$$
 v_p\left(\frac{h_{a+j,b+pj}}{(a+j)!(b+pj)!}\right)
     =v_p(h_{a,b}/a!)-v_p((b+pj)!).                                 \tag{4}
$$
Legendre's formula has the exact linear term $pj/(p-1)$ and a constant depending on $b$: once $p^{h+1}>b$, adding $b$ to $p^{h+1}$ gives digit sum $1+s_p(b)$. Along this sequence the valuation of the corresponding term in the two-variable series is $(x+py-p/(p-1))j$ plus a fixed constant. This stays bounded at equality and goes to minus infinity below it. Thus the terms do not tend to zero there, proving the necessary strict condition, including failure of convergence in the closed polydisk algebra at the boundary of (2). For a particular tame residue class, take any $c$ in it. Odd classes are zero by the parity of the actual kernel, whereas every even one admits infinitely many such $c$ and the nonzero base coefficients just proved. Interchanging the axes via R70 (4) multiplies even-degree raw entries by local units, so the opposite ray gives the claimed second necessary inequality for every nonempty tame component: the condition $l-pk$ changes to $-p(l-pk)\bmod(q-1)$ under interchange, a permutation of the even classes. A single affine line need not contain the opposite ray.

The same argument works after multiplying the coefficients on a specified tame component by any bounded continuous function of the two principal integer weights on $\mathbf Z_p^2$ which is nonzero at at least one surviving nonzero raw base coefficient: along its corresponding translated ray the multiplier then has eventually constant valuation. No two-variable analytic continuation along an individual rigid curve outside these polydisks is asserted, and a radius of a coefficient subseries does not determine the valuation of a determinant.

There is also a direct exterior-power consequence. Given a nonzero fixed $m$-minor on rows $A$ and columns $B$, expand the actual analytic kernel $\det[F(u_i,z_s)]_{i,s=1}^m$ in the $2m$ independent variables. Its coefficient on these powers is the determinant of the scalar Taylor coefficients. On simultaneously translated rows and columns as in (1), the exact valuation of this coefficient for $j=p^h$ and large $h$ is
$$
 v_p\det[h_{a,b}]_{a\in A,b\in B}-\sum_{a\in A}v_p(a!)
                              -\sum_{b\in B}v_p((pj+b)!).
$$
This follows by factoring the row and column factorials and applying the convergence of the normalized determinant. Thus the full $2m$-variable exterior kernel has the same sharp equal-radius bound for every $m$ that admits a nonzero seed. R4 supplies one at every $m$. It follows in the Lie-coordinate setting already for exterior powers that the common-ray shift prevents a global-radius enlargement. The growing-$m$ valuation of R4's original unshifted determinant is a different quantity.

## Disjoint copies inside the original R4 pivot at the first two Smith layers

Let $A\subset[1,q-2]$, $B\subset[0,q-1]$ have the same cardinality $m$, as large as $q-2$. The seed is the genuine raw square $M=(h_{a,b})_{a\in A,b\in B}$ on positive rows. In the first-independent R4 square of order $N$ put $j_t=8qt$ for $1\le t\le (N-q)/(8pq)$. Use the blocks of rows $j_t+A$ and columns $pj_t+B$. All row blocks are disjoint and lie in the chosen rows. All column blocks are disjoint subsets of $[0,N-1]$. Omit every $t$ whose block meets one of the missing original R4 pivot columns. Its displacement bound implies $O_d(\sqrt N)$ missing columns, hence discards at most this many blocks. The number $r$ of retained blocks is $N/(8pq)+O_{p,d}(\sqrt N+1)$ at fixed $p$, with an additive constant for the endpoints. This selects an actual square submatrix of the same nonzero pivot.

From each selected column in block $s$ divide out $j_s!$. From each selected row $j_t+a$ divide out the unit $\eta^{j_t}\binom{j_t+a}{a}$. The latter is a unit by the carry-free sum $j_t+a$ at the two low $p$-digits. Then on the diagonal blocks the entries are exactly $\Phi_{a,b}(j_t)$, hence are $h_{a,b}\bmod p^2$ by (3).

Here is the off-block payment on the actual original matrix. Put $l=pj_s+b=pJ+e$ with $J=j_s+\lfloor b/p\rfloor$, $0\le e<p$. The ratio $J!/j_s!$ is a unit because $p\mid j_s$ and $\lfloor b/p\rfloor<p$. If $k<J$, the R11 expansion of $h_{k,pJ+e}/J!$ has only terms indexed by $v\ge J-k$ and has valuation at least $(1-1/(p-1))(J-k)$. For $k\ge J$ its valuation is at least
$$
 (1-1/(p-1))v_p\big(\lfloor(k-J)/p\rfloor!\big).                 \tag{5}
$$
Indeed put $u=v_p(\lfloor(k-J)/p\rfloor!)$. The $v$th geometric term of R11 has the factor $p^v/v!$ times an integral value $\Theta^v D^eH_{k-J+v}(O)$ and further integral factors. On expanding $p^v\Theta^v$ the resulting raw entries have indices $(k-J+w,e+pw)$ with $0\le w\le v$ and integral multipliers. Each raw entry has valuation at least $u$ by the actual R70 transposition and the R11 one-sided factorial; odd entries vanish. Therefore each full term has valuation at least $\max(u,v)-v_p(v!)\ge(1-1/(p-1))u$.

For $t\ne s$, $k=j_t+a$ has either $k-J\ge7q$ or $J-k\ge7q$ by the spacing. These two estimates make every off-block entry divisible by $p^2$. Thus the normalized submatrix is congruent to the block direct sum of $r$ copies of $M$ modulo $p^2$. In particular all Smith factors truncated at two (including the value two for a possible zero elementary divisor) are repeated with their original multiplicities. For $m=q-2$ the dimension of this **single square submatrix** has fixed-$p$ asymptotic proportion $(q-2)/(8pq)$ in the full matrix, of order $1/p$. The loss of the two endpoint rows, and of any complementary columns omitted from the seed, is explicit. The mod-$p^2$ statement does not silently import higher exponents of the full augmented nodal block. For any fixed depth $T$ one can similarly use translations divisible by $p^T$ and separated by at least $4q(T+1)$, so that (3) and (5) give a direct sum modulo $p^T$. For a fixed nonsingular seed of maximum Smith exponent $e$, choosing $T>e$ gives all exact Smith exponents in the resulting normalized submatrix even as the number of copies grows: factor the block-diagonal seed out over $K$; error entries have valuation at least $T-e>0$, hence the remaining factor is integrally invertible.

The other columns and rows in R4 remain outside this submatrix. Extracting a submatrix may increase the valuations of its elementary divisors. Thus the embedded copies establish precise density and simultaneous control in the submatrix, without a lower bound of order $N^2/p$ on the determinant of the containing pivot.
