# Old marked points, algebraic dilation columns and the original Kronecker poles

**已证明（中间结果）。** This gives actual algebraic finite-jet bases, the full corrected product image, and finite identities at the original poles. The remaining global nonvanishing condition is not inferred from an interchange of a completed expansion and an old-point evaluation.

Take either original row $d=137,219$. Use the full marked positive block $J=J_d(u,z)$ of R50, including the factor $1/\sqrt d$; both indices are positive multiples of four. Here $u,z$ denote invariant additive parameters, $t=-x/y$ the native parameter on $E:y^2=x^3-x$, and $z_E(t)$ its formal logarithm. When writing native jets or entire corrections we substitute $u=z_E(t_1),z=z_E(t_2)$. The global coefficient field is $K=\mathbf Q(i)$. Let $M$ be a positive multiple of 4 annihilating the entire old divisor, for example $4d$. Enlarge the fixed excluded set $S_0$ of R50 by the divisors of $M$. All comparisons called good below take place outside this fixed set.

The results below concern the exact sum and product lattices, the analytic germ itself and its actual marked poles. They do not prove infinite support of the ordinary-success ideal.

## 1. Genuine algebraic columns with matching old actions

Use $e_n(t)=t^n/(A_0^n n!_-)$, $n>0$, and $L_N=\sum_{n\le N}\mathbf Z e_n$, as in R52. Here $n!_-$ is the inert part of $n!$, and $A_0$ is fixed. Set $D_q=[q]^*-1$, where integer multiplication on the elliptic curve acts by pullback. For $s=2,3$ take the fixed pool of operators
$$
 L_\alpha=D_q^s-D_{q'}^s,\qquad
 q\ne q'\ \text{inert rational primes},\quad
 q\equiv q'\pmod M,\quad (q q',M)=1.                                  \tag{1}
$$
All admissible old classes are included. For every $N$,
$$
 \sum_\alpha L_\alpha L_N\otimes\mathbf Z[1/S_0]
   ={\cal H}_N^s\otimes\mathbf Z[1/S_0],                               \tag{2}
$$
where ${\cal H}_N^s$ is the original R52 lattice. In particular (2) commutes with truncation, independently in each coordinate of a rectangle.

For a good split $p$, all the primes occurring in (1) are $p$-units. A topological generator $g$ of $\mathbf Z_p^\times$ gives the single completed image $D_g^s L_{N,p}$ of R52. This contains both terms of each difference: approximate each unit by positive powers of $g$, using $D_{g^j}=D_g\sum_{r<j}[g^r]^*$. Integer multiplication on finite native jets is $p$-adically continuous in the integer (use the formal logarithm on the finite rational jets). The finite integral image is closed. Conversely, take an old class $a=-1\bmod M$; for each $k$, CRT and Dirichlet give distinct primes $q\equiv q'\equiv a\bmod M$ with $q\equiv g,\ q'\equiv1\bmod p^k$. They are inert since $4\mid M$. The operators tend to $D_g^s$.

For a good inert $p$, take $q=p$, and choose $q'\ne p$ prime with $q'\equiv p\bmod M,\ q'\equiv1\bmod p^k$. This progression is reduced precisely because $p\nmid M$; $q'$ is again inert. The limit $D_p^s$ on the positive jets has triangular matrix with diagonal $(p^n-1)^s$, hence is invertible. These two calculations give (2) by localizing finite integer lattices, and remain true after extension to $\mathbf Z[i]$. If an inert $p\mid M$, the step $q=p,\ q'\equiv p\bmod M$ cannot provide any such different $q'$. This is why those finitely many primes are excluded. Strict projections follow from the fixed pool and strict projections of $L_N$.

For every $n$ form the integer gcd
$$
 g_n=\gcd_\alpha\big((q^n-1)^s-((q')^n-1)^s\big)>0.
$$
At good primes the same approximations show $g_n$ has exactly the good part of the R52 pivot $w_n^s$: at an ordinary place every input coefficient contains $(g^n-1)^s$ and a sequence tends to precisely this number; at an inert place a sequence tends to a unit. Choose a finite integer Bézout combination of (1) realizing $g_n$ and apply it to $e_n$, obtaining a rational function $F_n\in K(E)$. It has no preceding native coefficients and diagonal $g_n$. For any $N$ the first $N$ columns $F_n$ lie in (2); their determinant has the same valuation at each good prime as that of the original lattice. Thus these columns form one compatible triangular basis over $\mathbf Z[1/S_0]$ for every native truncation, and their tensor products give bases of the product image. This is an algebraic basis, without an archimedean HNF bound on its individual coefficients.

A fixed single pair $q_0>q'_0$ in (1) has leading integer of logarithmic size at most $C n$. Beginning with this pair, one needs only $O(n)$ extra pairs for the preceding gcd, regardless of how large these primes are: each necessary new integer reduces a positive gcd by a factor at least 2. Hence one can use at most $O(n^2)$ operator labels up to degree $n$.

At each geometric $T\in E[M]$ where all its arguments are regular, $L_\alpha f(T)=0$ for any scalar function $f$ on $E$, since $[q^j]T=[(q')^j]T$ for every $j$ in the binomial expansion. This applies to $e_n$ at all actual charged marks: their odd component remains nonzero because $q,q'$ are coprime to $M$, whereas $t$ has poles only at nonzero 2-torsion. The same pointwise assertion holds for any rational input holomorphic on the required finite orbit. Likewise, at a marked $T$ fixed by $b\equiv1\bmod M$, the operator $b^h[b]^*-1$ kills the coefficient of $\zeta^{-h}$ of a meromorphic elliptic input in the invariant additive coordinate $\zeta$ at $T$, for $h\ge1$. Thus $\prod_{h=1}^R (b^h[b]^*-1)$ kills all principal parts of order at most $R$ there. Appending these factors to the operators (1), allowing all positive integers $b\equiv1\bmod M$, leaves (2) exactly unchanged for each fixed $R$: inclusion follows by commutation and integrality. At any good $p$, choose $b\equiv0\bmod p$ and $b\equiv1\bmod M$; each factor is the negative identity modulo $p$. Multiplication by $p$-nonunits here is an integral postcomposition of an existing source operator. The individual $D_q^s$ at ordinary study places continue to use exclusively $p$-unit primes.


### 1.1. A pool whose individual operators already fix every old point

There is also a simpler fixed pool
$
 \mathcal B_M=\{B=q_1q_2:\ q_1,q_2\text{ inert rational primes},
          \ (q_1q_2,M)=1,\ B\equiv1\pmod M\}.
$
Allow $q_1=q_2$, though distinct primes may always be chosen when needed. Replace (1) by the individual operators $D_B^s$, $B\in\mathcal B_M$. Their pooled finite images are again exactly (2). At a good ordinary $p$, fix $q_1$ and choose $q_2$ by Dirichlet and CRT with
$q_2\equiv q_1^{-1}\pmod M$ and $q_2\to g/q_1$ in $\mathbf Z_p^\times$. These primes are inert because $q_1^{-1}\equiv3\pmod4$. Thus $B\to g$. Every $B$ is a $p$-unit, so the opposite inclusion follows as before. At a good inert $p$, choose $q_1=p$ and any inert prime $q_2\equiv p^{-1}\pmod M$, different from $p$; then $p\mid B$, making $D_B^s$ invertible on positive integral jets.

The gcd/Bézout construction above now uses $(B^n-1)^s$ and gives genuine compatible algebraic columns as well. Each operator separately vanishes at every old $T\in E[M]$ where the input is regular, since every $B^j$ fixes that point. This individual pointwise property still does not imply that an infinite completed expansion can be continued term by term to $T$.


## 2. Full double image after the authentic correction

Under the counterhypothesis of finitely many successes for the row, take $S$ to contain them and $S_0$. Let $E_1,E_2$ be the integral entire corrections of R52 (9) in the two native scalar variables, and set $K_0=J-E_1-E_2$. Use $H',G'$ for the R52 degree-3 and degree-2 lattices saturated at $S$. Then on every finite rectangle $K_0$ belongs globally to the product $H'_N\otimes G'_P$. In particular the unique rational triangular matrix
$$
                     C=(H')^{-1}K_0 (G'{}^t)^{-1}                      \tag{3}
$$
has Gaussian integer entries and is compatible on all rectangles. This concerns $K_0$, with the actual corrections just specified.

Here are details needed beyond intersecting the two principal ideals. At a good ordinary place off $S$, R52 gives actual single-axis bounded integral preimages in each direction, using the inverse limit of the local jet lattices. This limit can first be taken over the integer ring of the finite coefficient field by compactness, before the integral Igusa substitution into the unramified completion. Write the bounded additive measure on $\mathbf Z_p^2$ in that coordinate. On each clopen shell $p^a\mathbf Z_p^\times\times p^b\mathbf Z_p^\times$, restriction commutes with pullback on transforms by a unit (pushforward by multiplication on the measure). Decompose the two finite tame groups into integral character idempotents. For a primitive unit generator $g$ each dilation difference is either a unit on the corresponding tame branch or an Iwasawa parameter times a unit. The branchwise intersection of the two single-axis images is exactly the product, by the monomial expansion in two independent principal parameters. Branchwise product quotients are all bounded by the same integral bound: each nonzero multiplier has nonzero reduction, and power series over the residue field form a domain. Equivalently, multiplication by it preserves the integral Gauss norm, including its exact power of $p$.

To glue the shell quotients use on an arbitrary continuous test $\phi$ its double-centered value $\phi(x,y)-\phi(x,0)-\phi(0,y)+\phi(0,0)$; it tends uniformly to zero if either shell tends to its axis. The shell sum converges, giving an integral bounded measure. Its double image agrees with $K_0$ on every interior shell and has zero marginals, as does $K_0$ (use the two separate image identities). A bounded measure with zero interior restrictions and zero marginals is zero: decompose each continuous test into its double-centered part and its axis terms. Finite rectangular membership in the product now descends from the unramified coefficients by faithful flatness, or by checking the integral matrix coordinates in the rational native basis. At inert good places and at $S$ the relevant two (saturated where required) images are full. Intersecting the local integer rings proves (3). If $K_{0,ij}$ denotes its coefficient matrix on $e_i e_j$, the usual row-triangular inversion bounds the coefficients by
$$
 |C_{ij}|\le2^{i+j}\max_{a\le i,b\le j}|K_{0,ab}|/(H'_{aa}G'_{bb}).
$$
Indeed after dividing each equation by its positive row diagonal, each preceding Hermite matrix entry has modulus at most 1. Apply the resulting one-variable induction successively to the independent axes. At all good primes off $S$, Section 1 therefore gives algebraic paired-difference finite-jet preimages for the corrected product kernel.

## 3. An exact crossed dilation on the marked kernel itself

Write $\Lambda=\beta\mathbf Z[i]$, $c=\pi_{\mathbf R}/\beta^2$, $\alpha=d(1-i)^3$. We use [421b R70 (1),(4),(5)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md), obtained there from the full residue definition of the original rows. For any original rotated polar lift $\widetilde T\in\mathbf C$, with image $T\in E$, put
$$
 R_T={1\over4}\sum_{\eta\in\mu_4}\eta^{-1}r_{\eta T},\qquad
 C_4(x)=\sum_{j\ge1}{x^{4j}\over(4j)!}.
$$
The exact residue in the $z$-variable of our positive block is
$$
       \operatorname{Res}_{z=\widetilde T}J(u,z)
         ={R_T\over\sqrt d}C_4(cu\overline{\widetilde T}).             \tag{4}
$$
Indeed the raw summand at $\eta\widetilde T$ has residue $r_{\eta T}\exp(c\xi u\overline{\eta\widetilde T})/\eta$ after the substitutions $u\mapsto \xi u,z\mapsto\eta z$. R70 gives this at *each lift* by its exact quasiperiod; averaging $\xi$ removes its dependence on the unit $\bar\eta$. Dropping the $u=0$ part removes the constant, while dropping the $z=0$ row adds no $z$-pole. At $\widetilde T_*=\beta/\alpha$, the numerator $\gamma=1$ belongs to one of the two classes $\pm d\bmod (1-i)^3$ for either odd $d$, is a unit at every odd marking prime, and R70's values give $r_{T_*}\ne0,\ r_{-T_*}=-r_{T_*},\ r_{\pm iT_*}=0$. Consequently $R_{T_*}=r_{T_*}/2$. All candidate polar lifts belong to $(\beta/\alpha)\mathbf Z[i]$, with the zero lift uncharged, so $\rho=|\widetilde T_*|$ is the exact nearest charged distance of the positive fourth horizontal row.

Let $b>1$ be any integer $b\equiv1\bmod M$, $U_b=[b,1]^*, V_b=[1,b]^*$. In invariant coordinates these are $u\mapsto bu,\ z\mapsto bz$, respectively. Then $A_b=bV_b-U_b$ clears every original horizontal polar component of the *actual* $J$, on the whole universal cover, since (4) for $b\widetilde T$ has $R_{bT}=R_T$, and the change of local coordinate $z\mapsto bz$ divides its residue by $b$. These poles are simple, coefficientwise and for generic $u$. The true symmetry $J(u,z)=J(\alpha z,u/\alpha)$ follows from R70 (5) on the two positive indices. Thus $A_b^\vee=bU_b-V_b$ clears the original vertical components. The commuting product
$$
 {\cal B}_b=(bV_b-U_b)(bU_b-V_b)
            =(b^2+1)U_b V_b-b(U_b^2+V_b^2)                            \tag{5}
$$
clears both systems: dilation by $b$ in the same coordinate sends each original lift to another lift over the same geometric mark, so applying the other operator cannot revive a removed component. This means absence of a pole along every such component; new inverse-image polar components can still meet it. Formula (5) multiplies the original invariant coefficient $(k,l)$ by $(b^{l+1}-b^k)(b^{k+1}-b^l)$.

On the true block the family (5), used as a postcomposition of the native sum or product images in Sections 1–2, preserves those images over $\mathbf Z[i,1/S_0]$ at each truncation. Dilation is integral and these operators commute. Conversely at each good $p$ choose by CRT positive $b\equiv1\bmod M,\ b\to-1$ in $\mathbf Z_p$. Since $[-1]t=-t$ and both native indices are divisible by four, $U_b,V_b\to1$ on the block, and ${\cal B}_b\to4$, a unit. Projectors to the two fourfold blocks are integral at these places. The statement includes inert places and concerns exactly the same lattice of rectangular output jets. It does not assert normal convergence of a series of changing algebraic correspondences. In particular a single fixed $b$ need not give a unit at all places.

## 4. Continuation of a genuine inverse and an isolated nonzero finite residue

For the fourth horizontal row take $F(z)=\partial_u^4 J(0,z)$, or, under the finite-support hypothesis of Section 2, $F(z)=\partial_u^4 K_0(0,z)$ in additive coordinates. In either case the exact first pole just exhibited has residue
$$
 u_*={r_{T_*}\over2\sqrt d}(c\overline{\widetilde T_*})^4\ne0.        \tag{6}
$$
For $K_0$ the correction is entire in both scalar native parameters, so the row subtracted is holomorphic for $|z|<\beta/2$: every pole of $t$ lies above a nonzero 2-torsion point. Since $\rho=\beta/(\sqrt8\,d)<\beta/2$, this larger disk contains the full first polar circle. The row has zero constant and is holomorphic for $|z|<\rho$.

Fix one pair $q>q'$ as in (1), and write its operator in additive coordinates as $L=\sum_{a\le A}c_a[a]^*$, $A=q^s$, $c_A=1$. Both $q'^s$ and every other appearing $a$ are strictly smaller. On positive degree $n$ its eigenvalue
$\lambda_n=(q^n-1)^s-(q'^n-1)^s>0$ obeys $\lambda_n/A^n\to1$. Thus $LY=F,\ Y(0)=0$ has one and only one holomorphic solution germ at the origin: divide $[z^n]F$ by $\lambda_n$ for $n>0$. Its disk of convergence contains $|z|<A\rho$. It extends meromorphically across that first boundary by the exact finite identity
$$
       Y(z)=F(z/A)-\sum_{a<A}c_a Y(az/A).                              \tag{7}
$$
Indeed take a slightly larger disk on which $|az/A|<A\rho$ for all $a<A$, and $F(z/A)$ is meromorphic by the preceding explicit formulas. At $z=A\widetilde T_*$ only the first summand has a pole and
$$
       \operatorname{Res}_{A\widetilde T_*}Y=A u_*,\qquad
       Y\text{ is regular at }q'^s\widetilde T_* .                    \tag{8}
$$
This also gives the exact germ radius $A\rho$. The two displayed lifts have the **same point of $E[M]$** since $q^s\equiv q'^s\bmod M$. Hence this actual inverse cannot be a single-valued meromorphic function on $E$. The statement applies to the same corrected source supplied by (3), independently of how its admissible correction was chosen. The identity $LY=F$ on the disk near $\widetilde T_*$ then gives its residue from just the pole of $Y(Az)$. This is an equality of continued functions on a genuine neighborhood, with all other terms regular, not an interchange of a formal infinite sum at an old point. The sole analytic inverse from (7) has not been shown to realize the simultaneous integral local preimages of Section 1.

There is also an explicit obstruction to termwise analytic arguments even at regular lifts. Here is what the global basis *does* allow one to evaluate absolutely. For a fixed scalar row with native jets in (2) after inverting a finite set, expand its compatible coordinates in the triangular algebraic basis $F_n$ of Section 1. This gives a formal expression $\sum_\alpha L_\alpha f_\alpha$, with at most $O(n^2)$ labels born through degree $n$. Choose the single distinguished pair $L=L_{\alpha_0}$ of (7). For each other $\alpha$, replace $f_\alpha$ by $f_\alpha+L v_\alpha$ and $f_{\alpha_0}$ by $f_{\alpha_0}-\sum_{\alpha\ne\alpha_0}L_\alpha v_\alpha$. These replacements cancel formally by commutativity and are finite in each coefficient. Starting at the birth degree, choose the Gaussian integer coefficient of $v_\alpha$ on $e_n$ by nearest integer in each real component so that the residual $n$-th coefficient of $f_\alpha$ has modulus at most $\sqrt2\lambda_n$. Higher coefficients of the triangular operator do not enter any already treated degree; choosing zero before birth preserves finite coefficient support. This works as well for initial coefficients in a finite localization; subtracting integral multiples neither assumes nor introduces other denominators.

Hence *all but the distinguished input*, together, define entire functions in the scalar $t$ with
$$
 \sum_{\alpha\ne\alpha_0}\sup_{|t|\le R}|f_\alpha(t)|
 \ \le\ C\sum_{n>0} n^2(CR)^n/(A_0^n n!_-)<\infty\quad(R<\infty).  \tag{9}
$$
Here $\log n!_-=\tfrac12 n\log n+O(n)$, or only superexponential growth is needed. This applies in particular to the fourth native row of $K_0$ by (3), up to the fixed scalar from taking the fourth additive derivative. On the finite orbit of the charged $T_*$ the native $t$-values are bounded. The binomial coefficients in each unmodified operator (1) have sum of absolute values at most $2^{s+1}$. Therefore even the individual unpaired evaluations composing all the nondistinguished terms at that finite orbit converge absolutely. Their paired sum is zero by Section 1. This estimate is at the *actual old torsion arguments* and has no factor $q^n$.

It gives no common neighborhood estimate for $f_\alpha(t([q^j]P))$: the pullbacks of poles of $t$ under unbounded isogenies can approach the origin. It also gives no continuation estimate for the single outstanding input $f_{\alpha_0}$. If a sum of genuinely elliptic inputs with bounded principal orders is postprocessed as in Section 1, and the holomorphic outputs converge normally to the original row around a circle enclosing just $\widetilde T_*$ with no interior pole of any output, integration on that circle would give zero, contradicting (6). Equations (7)–(8) show explicitly how an authentic analytic inverse retains the charge on a different lift when single-valued torus descent is absent. Section 3 instead pays for the original lift-dependent phase in a finite crossed identity. Neither the finite good-place equality (2), the shell product (3), nor the pointwise convergence (9) supplies the missing continuation/descent of the integral preimages, or a lower bound forcing infinitely many finite original primary groups.


### 4.1. A canonical single-operator inverse and its native branch points

For any $B\in\mathcal B_M$, the unique positive additive germ satisfying
$D_B^sY_B=F$ is
$$
 Y_B(z)=\sum_{k\ge s}\binom{k-1}{s-1}F(z/B^k).                 \tag{10}
$$
On $|z|<B^s\rho$ this series converges normally: $F$ has a positive initial degree, and each successively smaller argument supplies geometric decay dominating the polynomial binomial factor. The coefficient identity is
$\sum_{k\ge s}\binom{k-1}{s-1}B^{-kn}=(B^n-1)^{-s}$.
At $B^s\widetilde T_*$ the $k=s$ summand alone has a pole, so the radius is exactly $B^s\rho$ and its residue is $B^s u_*$. The shorter lift $\widetilde T_*$ is regular for $Y_B$, although the two lifts represent the same geometric old point.

For the corrected source $K_0$, at any good ordinary place outside $S$ where this fixed $B$ generates $\mathbf Z_p^\times$, the full-product assertion in §2 makes the corresponding native row inverse integral. Indeed its single-axis image is precisely $D_B^s$ and the positive rational inverse is unique. The statement requires the actual generating condition for this fixed $B$.

The native analytic obstruction can also be located exactly, without a hypothetical evaluation of the completed basis. Keep $F$ fixed, let $m>0$ be its initial nonzero additive degree, and let $B\to\infty$ through $\mathcal B_M$. From (10), uniformly with first derivatives on every fixed complex disk,
$$
                B^{sm}Y_B(z)\longrightarrow [z^m]F\;z^m.      \tag{11}
$$
This follows either by the normally convergent geometric sum or by dividing each Taylor coefficient by $(B^n-1)^s$; for $n>m$ the extra power of $B^{-s(n-m)}$ controls the tail after the disk is fixed.

For the actual native coordinate on $y^2=x^3-x$,
$$
                   z_E(t)=\int_0^t\frac{ds}{\sqrt{1+4s^4}}.
$$
The first four branch points have $t_c^4=-1/4$, hence $|t_c|=1/\sqrt2$. The logarithm extends continuously to the closed disk: its integrated binomial series is absolutely convergent on the boundary. At these points
$$
 z_c=z_E(t_c)=t_c\int_0^1(1-s^4)^{-1/2}\,ds\ne0.
$$
Near each $t_c$ it has a nonzero square-root term. Equation (11) implies $Y'_B(z_c)\ne0$ for all sufficiently large $B$. The additive convergence disk then contains the entire compact image of the closed native disk. Therefore $Y_B(z_E(t))$ is holomorphic for $|t|<1/\sqrt2$ and has a genuine nonzero square-root branch at every $t_c$; its exact native radius is $1/\sqrt2$.

Thus a large additive convergence radius of this genuine inverse does not give a large native disk on the elliptic curve. This precise branch statement is compatible with the local integrality statement above and does not by itself produce a new successful prime.

