# R1449 — 原二变量行的条件对数恒等式与不交换分布关系

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-two-conditional-logarithmic-identities-and-noncommuting-distribution-relations-for-the-original-theta-rows.md)。以下保留全部证明正文。

# The two original conditional logarithmic identities and their noncommuting ordinary distribution relations

Work on $E:y^2=x^3+1$ with $dz=dx/(2y)$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$. The three rational curves used below are $E_{-648},E_{-200},E_{225}$, where $E_d:y^2=x^3+d$. Fix a sufficiently large split rational prime $p=\pi\bar\pi$, a generator and the completion in which $v_p(\pi)=1$. All modules may be extended to the completed unramified coefficient ring or its fraction field. We use just one ordinary formal parametrization $z=\Omega_*\log(1+T)$ on $E$. Scalar multiplication by any $u\in\mathcal O_K$, in this formula, has its image in $\mathbf Z_p$ under that embedding.

If $s$ is a section in one of our even theta lines with trivial semicharacter, write $\mu_s$ for the measure with Amice transform $s(z)$. We use only integral sections or fixed scalar multiples of them. The ordinary integral sigma and the elliptic quotient by $\sigma^d x^{d/2}$ give a bounded measure in this frame, including for a reduced old theta-group translate. Indeed that translate belongs to the same linear system, and after a fixed scalar its elliptic quotient is regular and integral at the origin away from a fixed finite set. This does not split a reduced theta translation into two individually integral exponential factors. A bivariate section in a product of these lines defines a bounded measure on $\mathbf Z_p^2$ by the tensor product and linearity. The complete integral lattice and the measures on it are described in [the binary comparison](R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md) and [the split part of the fixed determinant proof](R1412-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md).

For bounded measures put
$$
 e(\mu)=\int 1\,d\mu,\qquad L(\mu)=\int l(x)\,d\mu(x),\qquad
 l(x)={\bf1}_{\mathbf Z_p^\times}(x)\log_p(x).
$$
Here the logarithm vanishes on the residue-field roots of unity. In particular $l(ux)=l(x)$ for $u\in\mu_6$. The mass $e$ in the centering constants below is the **full** mass. R1412 shows that an infinite usual primary for one of the three curves forces $L$ of its physical rank-two row to vanish. In detail the linear coefficient of its unit Mellin series in the proof there is $2(p-1)L$, with the fixed scaling in the $D=-648$ sequence contributing a multiple of its zero unit mass. The implication holds separately for each curve and uses the ordinary Selmer corank bound on the actual primitive Katz branch.

## Two complete source measures and their rank-zero centering constants

Set $R=\Omega/3\bmod\Lambda$ as in the original three-division marking. Let $U(z)=\sigma(9z)/(9S_{-R}(3z))$ in derivative normalization, and let
$$
 V_X(z)=(\mathcal T_R^2 X)(6z),\quad V_S(z)=(\mathcal T_R^2 S)(6z),
 \qquad X=\sigma^2x,\quad S=\sigma^2.
$$
Fixed nonzero scalars on these two inputs can be absorbed once for all. Thus $U(0)=0,\ U'(0)=1$, and $V_X(0),V_S(0)$ are nonzero. Write $\mu=\mu_U,\ \nu_i=\mu_{V_i}$, $i=X,S$. For a scalar $g$, $[g]_*$ denotes measure pushforward by multiplication. Up to one fixed nonzero scalar per input, the full graph measures in the old variables are
$$
 H_i=\sum_{g\in\mu_6}\sum_{j=1}^2 c_{i,j}
          [g]_*\mu\ \boxtimes\ [-\omega^j g]_*\nu_i,\qquad
 (c_{X,1},c_{X,2})=(\omega^2,-\omega),\quad
 (c_{S,1},c_{S,2})=(\omega,-\omega^2).                       \tag{1}
$$
These are the two six-element graphs of the actual 3-adic projector. For the $X$ input the ratios of the two original labels are $-\omega,-\omega^2$; their inverse Weyl phases at the base are $\omega^2,-\omega$. For $S$ the high wave changes by $\epsilon(g)=g^2$, canceled in simultaneous rotation by the $g^{-2}$ of the translated degree-two line. At the two base pairs the extra second-center factor changes the coefficients to $\omega,-\omega^2$. The overall odd-projection sign is absorbed in the single scalar for $S$. These operations occur before the rational angular average; they are independent of the individual archimedean jets. This is the marked three-division substitution leading to the slopes $12,-6$ when the second input uses the degree-two coordinate. [Two graphs and their marked functions](R1405-the-positive-binary-comparison-and-the-three-complete-old-projections-for-the-two-cubic-curves.md) · [Both degree-two inputs with the corrected sixfold scaling](R1407-the-two-original-serre-classes-at-the-fixed-three-division-points.md).

Write $B=\left(\begin{smallmatrix}1&-2\\2&1\end{smallmatrix}\right)$. This is the **transpose** of the matrix acting on the two analytic arguments. Hence it acts on the measure variables by $B(x,y)=(x-2y,2x+y)$. Each $H_i$ and $B_*H_i$ is invariant under simultaneous multiplication of the two variables by $\mu_6$. For a two-variable measure let $P_1,P_2$ denote the separate averages by the six units. Simultaneous invariance gives
$$
 P_1 B_*H_i=P_2 B_*H_i=P_1P_2B_*H_i.
$$
The actual 27-point operator had weights $\tfrac16{\bf1}_{E[\delta]}-\tfrac1{18}{\bf1}_{E[\delta^3]}$, with shifts $(T,-2T)$ in the source. Its graph evaluation (1) followed by this angular average gives exactly the following two tensors:
$$
 P_1P_2 B_*H_X=k\,b\boxtimes j_0,\qquad
 P_1P_2 B_*H_S=k_1 b_0\boxtimes a+k_2 b\boxtimes a_0.          \tag{2}
$$
Here $b,a,b_0,a_0,j_0$ are measures of the actual physical functions $h_{-200}(\delta z),a_{225}(2z),h_{-20000}(\delta z),a_{22500}(2z),j_{5625}(\delta z)$, respectively. Their common output degrees are 360. The three $k$'s are fixed and nonzero. The input measure of the original $E_{-648}$ is a fixed nonzero multiple of $\sum_g[g]_*\mu$, so its bad condition gives $L(\mu)=0$. All identities in (2) are identities of bounded measures: substitution of linear arguments is pushforward on their Amice transforms, and equality of the complete transforms implies equality of measures. The source references establish $e(a)=e(b)=0$ and $e(j_0)e(b_0)e(a_0)\ne0$ in characteristic zero, hence these three denominators are units outside fixed primes in algebraic normalization. [Full two-term comparison and its four central values](R1406-the-third-fixed-rank-two-cubic-curve-and-the-two-positive-binary-axes.md).

For $s$ of nonzero mass put $m(s)=L(s)/e(s)$, and let $L_c=L-ce$. The contractions below take values in the **whole** other-variable measure space. If the usual primary of $E_{-648}$ is infinite then, for both $i$,
$$
 (L\otimes {\rm Id})H_i=0.
$$
Unconditionally $(e\otimes{\rm Id})H_i=0$ and $({\rm Id}\otimes L_{m(\nu_i)})H_i=0$. Each assertion follows term by term in (1), since the rotations of the individual unary measures have equal $L$ and equal full mass. If the usual primary of $E_{-200}$ is infinite, then
$$
 (L_{m(b_0)}\otimes{\rm Id})B_*H_i=0\quad(i=X,S),\qquad
 (L\otimes{\rm Id})B_*H_X=(e\otimes{\rm Id})B_*H_X=0.           \tag{3}
$$
The $e$-equality for $X$ is unconditional. On the other output coordinate one has
$$
 ({\rm Id}\otimes L_{m(j_0)})B_*H_X=0,\qquad
 ({\rm Id}\otimes L_{m(a_0)})B_*H_S=0
       \quad\text{if the usual primary of $E_{225}$ is infinite},       \tag{4}
$$
where the first assertion is unconditional. To prove (3) and (4), contract the projected tensors in (2). In the $S$ row, $L_{m(b_0)}$ kills $b_0$ by definition and kills $b$ by the bad condition and $e(b)=0$; on the other coordinate the same argument uses $a,a_0$. Passing to the **unprojected** $B_*H_i$ in these contractions is exact because each tested functional is $\mu_6$-invariant and $P_1 B_*H_i=P_2 B_*H_i$. Thus any continuous test in the other coordinate is allowed. In particular (3) on both rows holds on the full linear span of the two true degree-two inputs. None of the rank-zero logarithmic constants is set equal to zero.

## Finite fibers and the original complementary coordinate

For example, take the $X$ row in the two equalities of (3) with $e,L$. At $n\ge1$ put $U_n(a)=\mu(a+p^n\mathbf Z_p)$, $V_n(a)=\nu_X(a+p^n\mathbf Z_p)$ and
$$
 W_n(a)=\omega^2 V_n(2\omega^{-1}a)-\omega V_n(2\omega^{-2}a).
$$
The complementary-coordinate test ${\bf1}_{p^n\mathbf Z_p}$ restricts the $j$-th graph to $y\equiv2\omega^{-j}x\bmod p^n$. Its first coordinate becomes $g(x+2\omega^j y)$, congruent to $5gx$ there, while the original second coordinate is $g(2x-\omega^j y)$. Consequently, for $n\ge1$ and $p>5$,
$$
 \sum_{a\in(\mathbf Z/p^n)^\times}U_n(a)W_n(a)=0,\qquad
 \sum_{a\in(\mathbf Z/p^n)^\times}U_n(a)W_n(a)\log_p(a)
                    \equiv0\pmod {p^n}.                              \tag{5}
$$
The second statement assumes $E_{-200}$ bad. For the first one, the unit-restricted mass of $b$ vanishes already from the ordinary primitive bound for its known rank two: at weights $n=2(p-1)p^t$ the corank at least two gives $v_p H_{-200}(n)\ge2(1+t)$; take half the valuation of the fixed algebraic square and then the limit in R1412, retaining the $p^n$-divisible nonunit contribution. Alternatively assume the bad condition for both assertions in (5), when R1412 proves zero unit mass directly. The first assertion in (5) uses this unit mass, as opposed to the full $e$-identity in (3). Apply the bounded logarithm test on the indicated fiber: $l(g(x+2\omega^j y))=\log_p(5a)\bmod p^n$ on a unit residue class. The exact first sum removes the $\log_p5$ term. Any integral lift of $a$ may be used. All six $g$'s contribute equally. The bounded measures have integral values in the chosen fixed normalization outside fixed primes. Bad $E_{-648}$ supplies the separate congruence with $W_n$ replaced by 1. At a nonzero complementary cell the two rotated variables must retain their relation in (1); (5) does not license choosing a test in the complementary slot depending freely on both coordinates.

## The theta relation for each actual coordinate and all words in the resulting operators

Here is the ordinary theta identity we need for every element of a whole linear system. Put $d=72$ or $360$ (the proof also works for any positive multiple of six). For $t\ge1$, $a=\pi^t,\ \bar a=\bar\pi^t$, assume $a\equiv\bar a\equiv1\bmod2d\mathcal O_K$. Let $\rho=\pi/\bar\pi$. Then for every section of degree $d$ in the indicated line,
$$
 \mu_s|_{p^t\mathbf Z_p}=\bar\pi^{-t}[\rho^t]_*\mu_s.             \tag{6}
$$
This is the full zero-cell identity of [the opposite-tower Fourier comparison](../notes/2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md), (1)–(8). To see the scope in $d,t$, pull $s$ back by $\bar a$, sum its reduced translates by $E[a]$, and descend under $a$. On the full degree-$d$ space this map commutes with both theta-group generators since $a,\bar a\equiv1\bmod2d$; their primitive commutator implies a scalar. The metric gives its squared absolute value $p^t$. The connected zero-cell calculation and the two coprime-power rigidifications put that scalar in $K$, of valuation at least $t$ at $\pi$ and integral away from 2 at both places; 2 is inert and its norm fixes its valuation. Thus it is $\epsilon a$ for $\epsilon\in\mu_6$. The section $(-y\sigma^3)^{d/3}$ is invariant under $\mu_6$, equals 1 at zero, and has horizontal zeros only at the nonzero 2-division points. At a place over 3 those zeros miss all $p$-primary points on the potentially good model. Applying the same normalized multiplication formula as in that comparison makes the metrically reduced values integral at 3. Nonzero $E[a]$ points occur in free six-element orbits. Consequently the scalar is 1 modulo 3, and $a\equiv1\bmod3$ removes $\epsilon$. The equality of full analytic germs after connected Fourier inversion supplies (6), not just its zeroth derivative. This argument depends on the actual exponents $a,\bar a$ satisfying the congruence. Taking $t$ to be a multiple of the exponent of $(\mathcal O_K/2d)^\times$ achieves it at every good split $p\nmid2d$. All sections used in (1) are on the degree-72 line, including their reduced translates and integral CM rotations.

Take one $t_0$ working simultaneously for 72 and 360, for example the exponent of $(\mathcal O_K/720)^\times$. On the fixed ray where $\pi,\bar\pi\equiv1\bmod720$ one may take $t_0=1$. Put $r=\rho^{t_0}$, $D_1=\operatorname{diag}(r,1),\ D_2=\operatorname{diag}(1,r)$. For either measure $H=H_X,H_S$ there are four identities for all compact open $C\subset\mathbf Z_p^2$:
$$
 H(gC)=\bar\pi^{-t_0}H(C),\qquad
 g=D_1,D_2,B^{-1}D_1B,B^{-1}D_2B.                                \tag{7}
$$
The first two follow from (6) on each factor. For the latter pair, the entire unaveraged analytic section of $B_*H$ belongs to the fixed product line of degrees $360,360$: the old product polarizes as $72I_2$, the analytic matrix is $B^t$ with $BB^t=5I_2$, so the cross terms cancel. The multipliers are the trivial semicharacter ones. Künneth expands it into a finite sum of genuine degree-360 tensors even before angular averaging. Formula (6) is scalar on **all** factors in this expansion. At $p>5$, $B\in\mathrm{GL}_2(\mathbf Z_p)$, so it gives exactly the two image-set identities as written. In particular the latter step neither applies an Euler factor term by term to just a selected archimedean angle nor deduces invariance from the zero conditional contractions.

Since $D_1D_2=rI$, there is a canonical extension to compact opens of $\mathbf Q_p^2$ by
$$
 \widetilde H(C)=\bar\pi^{2t_0 j} H(r^j C)\qquad(r^j C\subset\mathbf Z_p^2).
$$
The preceding identity makes this independent of every sufficiently large $j$. It is finitely additive and bounded on compact opens, since $\bar\pi$ is a unit at the physical place. Let $\Gamma$ be the group generated by the four matrices in (7). Clearing denominators of the compact opens by one common central $r^j I$ proves (7) for the extension and the inverse matrices. Consequently for **each group word** in these noncommuting operators one has
$$
 \widetilde H(gC)=\bar\pi^{-v_p(\det g)}\widetilde H(C).
                                                                    \tag{8}
$$
One can now take any genuine conditional test in (3), (4) or the source identities, extended by zero outside its original box, and compose it with $g^{-1}$. It still integrates to zero for $\widetilde H$. Its support is the transported compact box. In particular the complementary one-variable test and its entire $\mu_6$-orbit are transported with the same matrix. For arbitrary split $p$ the direct radial steps in (7) have length $t_0$; the unit shell at step zero and its transports occur at those depths. This group action preserves actual measures; merely composing zero rank-one tests would not imply (8).


## The integral group, its possible axes and the ordered axis of a vanishing test

The group in (8) lies in the rational unitary group for the standard positive Hermitian form over $K$. At every finite prime outside $p$ its matrices and their inverses are integral. The one apparent exception for (7) is 5. In fact
$$
 B^{-1}D_1B=I+(r-1)B^{-1}E_{11}B,\qquad B^{-1}=B^t/5 .
$$
Both $r-1,r^{-1}-1$ are multiples of 5 in the local CM ring. This clears the single displayed denominator of each generator and each inverse at 5. The same verification holds in the second coordinate. The integral maximal lattice at 5 is therefore common to every word.

There is a larger collection of genuine operators. For any $C\in M_2(\mathcal O_K)$ with $C^\dagger C=qI$, $q$ a positive integer prime to $p$, pull back the degree-$(72,72)$ **raw** section by the analytic matrix $C$. The result belongs to the product line of degrees $72q,72q$, by the same multiplier computation. Take $t=t(C)$ divisible by $t_0$ and by the exponent of $(\mathcal O_K/144q)^\times$. The argument proving (6) at $d=72q$ gives (8) for the two additional matrices
$$
 (C^t)^{-1}\operatorname{diag}(\rho^t,1)C^t,\qquad
 (C^t)^{-1}\operatorname{diag}(1,\rho^t)C^t .                    \tag{9}
$$
This requires an adequate exponent for the larger degree, not the old bound for degree 72. The matrix $C^t$ is invertible at the selected $p$-place. For this fixed choice of $C,p$ the finite Künneth expansion may be taken over the local fraction field: (6) is linear and placing a denominator in the finite expansion never changes its equality. The local measures remain bounded and the original raw measure is unchanged on the source. Since $(C^t)^{-1}=\bar C/q$, the factors $\rho^{\pm t}-1$ cancel every denominator at $q$. In particular all these operators for varying $C$ still lie in the single group $U_2(\mathcal O_K[1/p])$, and the common extension $\widetilde H$ satisfies (8) on the group they generate.

There are many available axes. Write $v=(v_1,v_2)^t\in\mathcal O_K^2$, take $C=(v,(-\bar v_2,\bar v_1)^t)$ and $q=Nv_1+Nv_2$. The two eigenlines in (9) at the selected completion are spanned by the columns of $\bar C$; reductions at $\pi$ and $\bar\pi$ prescribe $v$ and $\bar v$ independently to any fixed depth. In particular, given any two projective lines over $\mathbf Q_p$ whose reductions are distinct at the standard vertex, choose integral primitive column approximations to the first and second line. Prescribe the entries of $\bar v$ near the first column and those of $(-v_2,v_1)^t$ near the second. Chinese remaindering in $\mathcal O_K$ provides the two elements $v_i$; their resulting determinant $q$ is a $p$-unit. The resulting elements (9) have ordered fixed endpoints arbitrarily close to the specified pair. Each is hyperbolic: its two eigenvalues are 1 and $\rho^t$ of distinct valuations.

The projective group acting on the Bruhat--Tits tree is discrete. Indeed a matrix in $U_2(\mathcal O_K[1/p])$ fixing the standard vertex projectively has local elementary divisors $(m,m)$. Multiplication by the central norm-one scalar $\rho^{-m}$ makes it integral and invertible at $\pi$, then also at $\bar\pi$ by the unitary relation. It is already integral at every place outside $p$. Its columns have squared Hermitian norm one and entries in $\mathcal O_K$, so it is a monomial matrix with entries in $\mu_6$. Thus the projective vertex stabilizer has order at most $2\cdot6=12$. A finite intersection with the compact open vertex stabilizer implies discreteness.

This also bounds the number of translates of one entire original ordered axis observable at the unchanged standard vertex. For the axes of $D_1$ or $B^{-1}D_1B$ there is a group element translating the axis by $t_0$ steps. Choose the $t_0$ vertices in a fundamental half-open segment. For any translate of the axis containing the standard vertex, after multiplication on the right by a suitable power of the axis translation its representative carries one of these vertices to the standard vertex. For each of the $t_0$ vertices there are at most 12 projective elements doing so. There are consequently at most $12t_0$ such ordered axes for either initial axis, even in the larger group generated with (9). This count concerns the orbit of the pair of endpoints of a **specified conditional test**. The density assertion for (9) concerns the axes of different operators. Their distribution identity is proved for all of them, whereas transporting a bad conditional test uses (8) with its full supporting box and both its labels. The conditional equations do not assert that its first integrand vanishes pointwise. Establishing that they force a nonzero study-prime derivative for infinitely many $p$ is still open.
