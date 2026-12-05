# R1 — Two-shell detection of the actual joint source; an exact simultaneous-support slope

**Proved intermediate result, not either requested Sha theorem.** This works on the R50 original two-variable Kronecker source, not an auxiliary curve or an ambient quotient in place of its selected source. It refines the one-shell comparison in [61cf4a92 R1](../../GPT-ShaPair-61cf4a92-20261206/results/R1-geometric-native-smith-tails.md), commit 9f940d915891b8aaf8a8377b181d02021fab5247. In particular the nonunit shell error of size O(N/p^2) at a fixed prime can contain genuine information about the simultaneous success of the two curves.

## 1. Actual local modules and statement

Use [053b R50](../../Astra-ShaPair-053b0974-20261205/results/R50-one-original-rectangular-ideal-for-all-ordinary-primes.md), its pooled positive native lattice, the actual centered extension and the actual principal Mellin coefficients from R50(4)–(6), and [f38bd204 R1](../../GPT-ShaPair-f38bd204-20261205/results/R1-all-depth-logarithmic-presentation-of-original-rectangular-ideal.md), commit b0bae3cd736f899b31bda271b15a6793027b556f. Fix an eligible ordinary place, p>=5, in the common Gaussian model and write W for the unramified complete coefficient DVR (v_p(p)=1). Put n=p-1. On the two principal axes, S and T act by the genuine differences of dilation by 1+p. By R50(C) the local pooled quotient is the actual quotient Q_N of the positive principal square N-jet by S^3 and T^2. All other tame pairs are killed. Put
$$
 A=W[S,T]/(S^3,T^2),\quad
 F_d=c_{20,d}S^2+c_{11,d}ST+c_{21,d}S^2T,\quad V_d=AF_d\subset A.
$$
Here d=137,219, the c's are the original coefficients, and we use the common Igusa frame. A unit change of normalization or translation of the unit reference point can be absorbed into F_d by an invertible principal group-ring factor; the ideal V_d is unchanged. The R50 all-shell comparison identifies the original class with F_d E_d, where E_d is the extension of the normalized tame-average point at (1,1). Write the two actual commuting strip maps as L_1(v,z)=(bar pi v,pi^{-1}z), L_2(v,z)=(pi^{-1}v,bar pi z), with pi a unit and v_p(bar pi)=1. Their common weight for row d is the actual eta_d=epsilon_d/pi. In particular on the shell with valuations (i,j) the extension of the unit reference measure is eta_d^(i+j) times its pushforward by L_1^i L_2^j, with both axes centered as in R50. This description retains both Euler factors. No comparison between distinct local frames is needed: the common Gaussian coordinates and strip maps of R50 are used throughout.

Let L=V_137 direct sum V_219, and let M_N be its image in Q_N under (v_1,v_2) -> v_1 E_137+v_2 E_219. This is exactly the previous joint source with its allowed augmentation translates; S^3=T^2=0. Define the two W-linear maps
$$
 u(v_1,v_2)=v_1+v_2,\qquad w(v_1,v_2)=\eta_{137}v_1+\eta_{219}v_2.
$$
Write h=N/(p-1), k=h/p, a=floor(h), b=floor(k). Then, uniformly in eligible p and N>=p-1,
$$
 \boxed{\operatorname{length}_W M_N=
 \operatorname{length}_W\operatorname{im}\left[L\xrightarrow{(u,w)}
                   A/p^a A\oplus A/p^b A\right]
                 +O(1+\log_p(N+1)).}                         \tag{1}
$$
All entries of this finite image matrix are the same actual coefficients and the two actual shell weights. It has at most four independent input columns over W (one may also use the six actual translated source columns of 61cf4a92 R1). No bound on their unknown valuations is asserted.

Set r=rank_W(V_137+V_219), t=rank_W(V_137 intersect V_219), and delta=1 if eta_137 differs from eta_219, 0 otherwise. At each fixed place this gives
$$
 \boxed{\operatorname{length}_W M_N=(r+\delta t/p)h+O_{p,F_1,F_2}(1+\log(N+1)).} \tag{2}
$$
In particular the O(h/p) error in the earlier one-shell approximation cannot in general be declared to be an error of smaller order at a fixed p.

## 2. Upper costs of a contracted axis

For clarity denote a one-axis Amice variable by X and the substitution X_p=(1+X)^p-1. On positive principal jets the inverse of the s-th difference, s=2 or 3, exists over Frac(W), because its horizontal weight-j eigenvalue is ((1+p)^j-1)^s. For an integral positive series H, the coefficient of degree j in the inverse is
$$
 \frac1{j!}\sum_{i=1}^j s(j,i)\frac{a_i}{((1+p)^i-1)^s},
 \qquad a_i=[((1+X)d/dX)^iH](0),
$$
with integral signed Stirling numbers and integral a_i, just as in R50(D). Hence its valuation is at least
$$
 -j/(p-1)-s(1+\log_p j).
$$
This bound also holds with coefficient ring W[[Y]] in the other axis, coefficientwise, and the inverse stays positive in both axes. Invariance under the full tame group commutes with inversion; all coefficients below degree p-1 on the inverse axis vanish in the positive principal block.

For every j>=1 and 0<=i<=N, the coefficient of X^i in X_p^j is divisible by
$$
 p^{\max(0,\lceil(pj-i)/(p-1)\rceil)}.
$$
Indeed X_p=X^p+p X R(X) with deg(XR)<=p-1; each time a degree-p factor is replaced by a p-divisible factor, the degree can decrease by at most p-1. The inverse difference commutes with the substitution X_p, including on finite jets, since both are horizontal dilations. For any integral positive principal input contracted by this substitution, the above inverse followed by X_p has all coefficients through N of valuation at least
$$
 -k-s(1+\log_p(N+1)).
$$
For j<=N/p use -j/(p-1)>=-k; for j>N/p add the contraction valuation to get j-N/(p-1)>=-k. Terms j>N cannot contribute. Consequently
$$
 D_0=\lceil h+3(1+\log_p(N+1))\rceil,\quad
 D_1=\lceil k+3(1+\log_p(N+1))\rceil                         \tag{3}
$$
respectively kill an arbitrary integral centered principal class and any integral centered principal class supported on pZ_p in at least one axis. For the first assertion use the uncontracted inverse; for the second pull the bounded measure back by division by p in its contracted axis (which commutes with the tame projections and preserves centering), then apply the calculation. A sum of a measure contracted in the first axis and one contracted in the second is killed by the same p^D_1.

There is also a useful exact zero range for the contracted classes. If p>=11 and N<=(p-1)(p-7), all terms in the positive principal inverse have j>=p-1>N/p. Their valuation after contraction is at least
$$
 j-N/(p-1)-s(1+\log_p j)\ge0.
$$
The right side is increasing in j>=p-1, and at j=p-1 it is at least 6-3(1+log_p(p-1))>0. Thus these classes already belong to the pooled image with no scalar denominator. This uses the actual tame projector, not a bound on the entire unprojected jet.

## 3. Lower costs from exact annihilating tests on two shells

Let phi_s(x)=1_(Z_p^times)(x) binom(ell(x),s), where ell(x)=log_p<x>/log_p(1+p) on units, and phi_s is zero on nonunits. For a,b in the rectangle 0<=a<=2, 0<=b<=1, the unit-square test phi_a(v)phi_b(z) extracts the (a,b) coefficient of u from the original two-source measure. This follows from the binomial identity for translation of ell, namely applying the difference of dilation by 1+p to binom(ell,s) gives binom(ell,s-1). The normalized reference point has ell=0, and the other shells and both axes contribute zero. The exact first contracted-shell test
$$
 \phi_a(v/\bar\pi)\phi_b(\pi z)
$$
is defined to be zero outside v in pZ_p^times and z in Z_p^times. It extracts the corresponding coefficient of w. Indeed L_1 transports the unit square to precisely this shell and has weight eta_d; pulling it back restores the same reference measure, and dilation commutes with L_1. The first test and second test are both annihilated by the adjoint third difference in the first axis and second difference in the second axis for *every* permitted unit dilation. They vanish on both axes, so the axis-centering operation does not change their values.

We give the uniform truncation bound for the second test (the first is the e=1 version of the same argument, already proved in the content theorem at commit c0cbe5b44680862a16cbb394cbdafcf7a2d0b26a). On each residue cell x=r+q y, q=p^e with e=1 for the unit test and e=2 for the contracted test, the nonzero function is binom(ell(r_0+py) + c,s), with r_0 a unit integer and c integral (a fixed unit multiplier just changes c). The original calculation of c0cbe5b4 gives its local Mahler coefficients u_j satisfying
$$
 v_p(u_j)\ge j+j/(p-1)-3-3\log_p(j+1).
$$
For completeness: the positive power coefficients of ell(r_0+py) have valuation k-1-v_p(k); multiplying at most two such series and using j! times the integer Stirling numbers to convert y^k to the Mahler basis gives the bound by Legendre's formula. The zero cell has no coefficients.

The exact global Newton transform for the cell function 1_(x=r mod q) binom((x-r)/q,j) is
$$
 \frac{X^{r+qj}(1+X)^{q-r-1}}{((1+X)^q-X^q)^{j+1}},
$$
by geometric binomial summation as in c0cbe5b4. For e=1,2 and 1<=i<q, v_p(binom(q,i))=e-v_p(i)>=i/[p^{e-1}(p-1)]. Therefore every coefficient of degree t in the negative integral power of this denominator has valuation at least t/[p^{e-1}(p-1)] (expand about its constant 1). The numerator degree is qj+q-1. The cost of qj cancels the displayed local Mahler bound because q/[p^{e-1}(p-1)]=p/(p-1). It follows that the global coefficient at degree t has valuation at least
$$
 \max(0,t/[p^{e-1}(p-1)]-5-3\log_p(1+t/q)).
$$
The finite cell sum and the restriction j<=t/q do not worsen the valuation. The resulting Mahler expansion agrees on the nonnegative integers by binomial inversion, converges uniformly, and hence agrees on Z_p. The same estimates apply to unit-scaled labels. Truncation at N thus has error divisible by
$$
 E_e=\max(0,\lfloor N/[p^{e-1}(p-1)]-10-3\log_p(N+1)\rfloor).
$$
Indeed if the displayed lower bound is positive then N>8q and the real coefficient bound increases for t>=N; otherwise the integral bound suffices. Products of the truncated tests obey the worse of the two errors. All these truncations have zero constant, since the functions at zero vanish.

A truncated test is a functional on the original finite native jet (via the integral Igusa charts). Its value on the pooled image is zero modulo p^E_e: lift integral preimages to full bounded Amice series, use the exact adjoint annihilation, and use the uniform truncation error. The result depends only on the original jet. Thus if a pair in L maps to zero in Q_N, necessarily
$$
 u\in p^{E_1}A,\qquad w\in p^{E_2}A.                          \tag{4}
$$
These tests retain all coefficients, including the common top S^2T coefficient; no nonzero direction is replaced by an arbitrary test point.

## 4. Sufficient conditions and the exact two-shell formula

On the actual centered extensions we have
$$
 E_{137}-E_{219}=(\eta_{137}-\eta_{219})E'
$$
when the two weights differ. Here E' is the bounded integral centered extension with shell weight sum_(l=0)^(i+j-1) eta_137^l eta_219^(i+j-1-l) at shell (i,j) for i+j>=1, and zero weight on the unit square. This follows from the difference-of-powers identity; every summand is integral and the centered shell summation converges by uniform continuity as in R50(6). Split it into i>=1 and i=0,j>=1. Each summand is supported in pZ_p on at least the corresponding axis, including any mass on the axes introduced by centering. Thus E' is a sum of two bounded centered measures contracted on one axis. It is principal after the tame averaging. If the weights are equal the two extensions themselves are equal.

Since the image of (v_1,v_2) is u E_219+(eta_137-eta_219)v_1 E' in the unequal case, the conditions
$$
 u\in p^{D_0}A,\qquad w\in p^{D_1}A
$$
are sufficient for its vanishing in Q_N: w-eta_219 u=(eta_137-eta_219)v_1 is divisible by p^D_1, D_0>=D_1, and (3) applies to E_219 and E'. This also proves sufficiency in the equal-weight case. No division by eta_137-eta_219 is needed. Together with (4), this sandwiches the kernel between the kernels of the same two-coefficient matrix with two precisions D_0,D_1 and E_1,E_2.

For any fixed submodule of A direct sum A, increasing either precision by c changes its image length by at most 6c: this is the length of the kernel of the corresponding full reduction map on that factor. The precisions a,b lie between the indicated lower and upper ones and differ from them by O(1+log_p(N+1)). This proves (1), with an absolute error constant. If p-1>N the entire original principal quotient is zero by R50's short-axis argument; no other place enters (1).

To obtain (2), put U=V_137+V_219, I=V_137 intersect V_219. The sum map L -> U is a split surjection of finite free W-modules, with kernel identified with I by v -> (v,-v). Choose any integral W-linear splitting. The image of U modulo p^a A has length ra+O_{p,F_1,F_2}(1) by Smith form of its inclusion in A. If u lies in U intersect p^a A, its splitting is divisible by p^{a-C} in L for a fixed C (use the finite nonzero Smith exponents of U in A). For large N, a-C>=b. Thus over a zero first coordinate the second image is precisely the image of (eta_137-eta_219)I modulo p^b A. Its length is delta t b+O_{p,F_1,F_2}(1), again by Smith form. Add the two lengths and use (1) to prove (2).

## 5. Exact global slope and a simultaneous-support diagnostic

At an eligible ordinary place, V_d=0 if and only if the usual primary group of the original curve is infinite, by R50 and the full cubic-inclusive comparison in c0cbe5b4. If the usual primary is finite, at least one quadratic coefficient is nonzero by R50; then rank V_d=2, because F_d and a nonzero multiple of S^2T generate a rank-two ideal, and multiplication by S or T gives only the top-degree direction. Thus r is 0 if neither is finite, 2 if precisely one is finite, and 2 or 3 if both are finite. In the last case t=4-r is 1 or 2, since both rank-two ideals contain nonzero multiples of the same S^2T. In all other cases t=0. The ranks are those of the actual coefficients in this W, not ranks of a generic model.

Let the global log norm L(M_N) refer to the actual R50 pooled joint source (as in 61cf4a92), including both eligible places. There is an extended-real limit
$$
 \boxed{\lim_{N\to\infty}\frac{\mathcal L(M_N)}{N}
   =\sum_{\mathfrak p\ {\rm eligible}}\frac{\log p}{p-1}
                       (r_{\mathfrak p}+\delta_{\mathfrak p}t_{\mathfrak p}/p).} \tag{5}
$$
For each place (2) proves convergence. The entire source is generated by at most four integral W-generators of L, so its length is at most 4D_0. For p<=N+1, D_0=O(N/(p-1)), since log_p(N+1)<=O(1+log_p(1+N/(p-1))) and h>=1. The source is zero if r=0. If the weighted series on the right of (5) is finite, the summable majorant given by this bound times log p/N proves dominated convergence. Otherwise finite partial prime sums and nonnegativity prove divergence to infinity. This improves the earlier O(N) global comparison to an exact leading linear slope whenever finite, not a proof of any positive lower bound independent of the unknown coefficients.

There is also an actual *local* cancellation diagnostic K_{N,p}, the image of I via v -> v(E_137-E_219) inside Q_N. This is the submodule of original combinations whose unit-shell polynomial cancels exactly. It need not be identified with a fixed characteristic-zero sublattice before localizing. For each fixed p, the same upper and lower proof with u=0 shows
$$
 \operatorname{length}_W K_{N,p}
     = \delta t\,N/[p(p-1)]+O_{p,F_1,F_2}(1+\log(N+1)).
$$
Indeed (4) and (3) sandwich its kernel using the single map v -> (eta_137-eta_219)v and the two precisions E_2,D_1. It vanishes at every N if eta_137=eta_219 or I=0; otherwise it has unbounded length. Thus in the unequal-weight ordinary places this is a diagnostic for *both* original usual primary groups being finite, even when their quadratic coefficient vectors are proportional and the unit-shell rank alone cannot distinguish them.

The contraction zero range in section 2 shows K_{N,p}=0 for p>=11 and N<=(p-1)(p-7). Its possible support at depth N is therefore p<=2 sqrt(N)+10. Its length is at most 2D_1 there, since I has rank at most two. Summing the precision error O(1+log_p(N+1)) times log p in that range gives O(sqrt(N) log(N+1))=o(N), by Chebyshev and the trivial prime count. The remaining bound 2N/[p(p-1)] is summable after weighting by log p/N. Finite-prime convergence followed by this uniform tail bound yields the unconditional exact finite limit for the sum of local lengths:
$$
 \boxed{\lim_{N\to\infty}\frac1N
       \sum_{\mathfrak p\ {\rm eligible}}\log p\,
                      \operatorname{length}_W K_{N,p}
   =\sum_{\mathfrak p\ {\rm eligible}}
       \frac{\delta_{\mathfrak p}t_{\mathfrak p}\log p}{p(p-1)}.} \tag{6}
$$
The series is always finite, even if both curves succeed at all ordinary primes. Thus a superlinear growth strategy applied to the precisely canceled unit-shell source cannot work; its residual nonunit shell has an intrinsically summable slope. The support in (6) is simultaneous ordinary success with unequal Euler weights, not a replacement for the original union support.

## 6. Remaining mathematical gap

Equations (1), (5), (6) use only the actual R50 source/strip identities and the already proved content test, with the new second-shell precision and contracted-axis upper calculation. They retain the two genuine Euler weights and the relative cancellation of the two original rows. No new theorem about the unknown horizontal nonvanishing is proved. In particular a nonzero ambient quotient does not force a nonzero original joint module, and the exact slopes are compatible with all original coefficients being zero at every sufficiently large prime. The direct R5 complete-progression nonzero C_q, or another genuinely independent lower bound on the original support, is still missing. Both requested targets remain open. No unreviewed external result or Lean claim is used.
