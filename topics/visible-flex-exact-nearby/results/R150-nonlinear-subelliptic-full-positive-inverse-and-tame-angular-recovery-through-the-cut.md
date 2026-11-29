# R150. Physical subelliptic gain at the genuine turning circle, weak full positive inversion and tame angular recovery through the cut

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** Throughout the actual nonlinear-background domain of [UP](R150-nonlinear-uniform-full-positive-inverse-and-both-root-charts-on-a-true-neighbourhood.md), the entire positive operator with homogeneous mixed ports at fixed height has a full volume inverse for
$$
       f_1\in L^2_rH^{-1/6}_\phi,\qquad f_2\in L^2_rH^{-1/2}_\phi .
$$
It gives the unweighted gains $u\in L^2_rH^{1/2}$ and $v\in L^2_rH^{1/6}$ all the way to $r_*$, together with $\sqrt{r-r_*}\,P_{\ge65}v\in L^2_rH^{1/2}$. Both contributions of the mean and both endpoints are included. This differs from the earlier $tM|v|^2$ weighted gain which degenerates at the true root. The explicit ordinary estimate below is large. For any closed subinterval from the root through a prescribed interior cut $d<R$, the same operator has angular Sobolev estimates tame in the nonlinear coefficient with one higher coefficient derivative. These are estimates for actual solutions and actual norms, without assuming a loss-free Banach inverse for the nonlinear problem.

## A dyadic bound in the original moving coordinate

Use $a=r_*$, $t=r-a$, $M=4j$ for positive quarter frequency, and $Y=P_{\ge65}h$ for the two nonmean components. Write $X=\|h\|_{L^2_rL^2_\phi}$ and
$$
 E^2=\int_a^R\sum_{j\ge65}
   [.31050 M|u_j|^2+.00272(1+Mt)|v_j|^2]\,dr .
$$
For this section take smooth data and no jumps. Independent jumps and nonzero admissible ports can be separated by the original strong lifts before estimating the rough forcing. The radial/angular norms below have normalized angular measure. The symbol $\langle k\rangle=(1+k^2)^{1/2}$ uses the physical Fourier integer $k$.

Let $\Lambda=2^n\ge1024$ and use the even scalar multiplier $P_\Lambda$ equal to one on $[\Lambda,2\Lambda]$ in $|k|$, zero off $[\Lambda/2,4\Lambda]$, linearly interpolated on each complementary side. Its derivative as a function of $|k|$ is bounded by $2/\Lambda$. For the actual scalar drift $d_T$,
$$
 \|[P_\Lambda,d_T]\partial_\phi v\|_2
                    \le16\|(d_T)_\phi\|_{A^0}\|v\|_2 .
$$
Indeed for input $|k|\le8\Lambda$ use the Lipschitz bound, and for $|k|>8\Lambda$ a nonzero symbol difference requires $|k-l|\ge |k|/2$ for the output $l$. Apply convolution Young. The full new-background bounds of UP give $\|(d_T)_\phi\|_{A^0}<295$, $|\eta_T|<98.01$ and $\|B_T\|<1099$. The true even equation therefore transports $P_\Lambda v$ by $d_T\partial_\phi$ with inhomogeneity of $L^2_\phi$ size at most
$$
             G_\Lambda=393\Lambda\|P_\Lambda u\|_2+
                                5820\|h\|_2+\|P_\Lambda f_2\|_2 .        \tag{1}
$$
The principal $u$ derivative commutes with $P_\Lambda$ because the mean speed is radial. The independent evolving mean remains in $B_T h$. In either radial direction the scalar transport changes its norm at rate at most $147.5$ times that norm, in addition to (1), by integration by parts with its real drift.

Put $\ell=\Lambda^{-2/3}/16$. For $0\le t\le\ell$, compare to any time $s\in[\ell,2\ell]$ by this true transport. Squaring, integrating in $t$ and averaging in $s$ gives
$$
 \int_0^\ell\|P_\Lambda v\|^2
 \le 3\int_\ell^{2\ell}\|P_\Lambda v\|^2+
                      6\ell^2\int_0^{2\ell}G_\Lambda^2 .
$$
Here $2e^{4(147.5)\ell}<3$ already at $\Lambda=1024$. On $t\ge\ell$ one has $\Lambda^{1/3}\le16\Lambda t$. Hence, on the entire interval,
$$
 \Lambda^{1/3}\int\|P_\Lambda v\|^2
      \le64\int\Lambda t\|P_\Lambda v\|^2
                              +(6/256)\Lambda^{-1}\int G_\Lambda^2 .     \tag{2}
$$
There are at most four nonzero frequency overlaps, and $\Lambda\le2|k|$ in their support. Also $\sum_{\Lambda\ge1024}\Lambda^{-1}=1/512$. For the last term of (1) retain its localized sum:
$\sum \Lambda^{-1}\|P_\Lambda f_2\|_2^2\le17\|f_2\|_{H^{-1/2}}^2$ since $|k|\le4\Lambda$, $|k|\ge512$. Sum (2), use $(x+y+z)^2\le3(x^2+y^2+z^2)$, and then cover each $|k|\ge1024$ by a plateau with $\langle k\rangle^{1/3}\le1.27\Lambda^{1/3}$. For $|k|<1024$ the weight is $<10.1$. The resulting simultaneous estimate is
$$
 \|v\|_{L^2H^{1/6}}^2\le
 111000\int\sum_{j\ge65} M|u_j|^2+
 652\int\sum_{j\ge65}tM|v_j|^2+
 6010 X^2+2\|f_2\|_{L^2H^{-1/2}}^2.                                   \tag{3}
$$
For example the first three coefficients before upward rounding are bounded by
$1.27(18/256)393^2(8)$, $1.27(64)(8)$ and
$10.1+1.27(18/256)5820^2/512$ respectively. The estimate uses actual off-diagonal propagation. Pointwise interpolation of $tM|v|^2$ alone gives no such uniform ordinary gain.

## Full weak inverse with physical endpoints

Set $F=\|f_1\|_{L^2H^{-1/6}}+\|f_2\|_{L^2H^{-1/2}}$ and $W=605E+100X+2F$. From (3) the first two terms on its right are bounded jointly by $360000E^2$. The odd $H^{1/2}$ norm is bounded by $1.8E+16.2X$. Since
$$
 b/\sqrt t\le \sqrt t/[512(1/4096+t)]\le1/16,
$$
the $H^{1/2}$ norm of $bP_\perp v$ is bounded by $1.21E+.032X$ (the low part uses $b<1/512$). The scalar weight satisfies $q<.081$. Consequently the two dual norms required in the signed form obey
$$
  \|(S h)_1\|_{L^2H^{1/6}}+
       \|(S h)_2\|_{L^2H^{1/2}}\le W ,
$$
and likewise for the compressed state $Y$ with no mean. The first component is the Hilbert-paired nonmean even field. The second includes both the paired odd field and the original separate mean weight.

For zero independent ports in any of the three root charts and fixed independent height use the two UP energies and their actual terminal signs. Write $V=\|P_\perp h_2(R)\|$. The full weighted identity, tested against the above duality, gives
$$
 .000016 w_{\min}X^2+.24w(R)V^2\le2 w_{\max}WF,
 \qquad X^2\le3.7\,10^{17}WF,\quad V^2\le2.5\,10^{13}WF .              \tag{4}
$$
Here $w_{\min}>3.55\,10^{-13}$ and $w_{\max}<1.041$. In the separate unweighted high65 form the root flux of that projection is again nonnegative for any homogeneous chart. At $R$ decompose the *same* complete physical row into its high $v$ and complementary low $v$. The former has a negative coefficient larger than $.24$ in magnitude and the cross is at most $2(.000283)\|v_H\|\|v_L\|$. Young gives upper $10^{-6}V^2$ after dropping a negative part. The full low-to-high volume term is $<52.11X$. Thus (4) and (3) imply
$$
 E^2\le 2WF+2(9/8)(52.11)X^2+10^{-6}V^2<4.4\,10^{19}WF
$$
for nonzero data, and $W\le5\,10^{25}F$ by squaring its three defining summands, using $W\ge2F$. This yields explicitly
$$
 \|u\|_{L^2H^{1/2}}+\|v\|_{L^2H^{1/6}}
       +\|\sqrt t\,P_{\ge65}v\|_{L^2H^{1/2}}\le 6\,10^{25} F .         \tag{5}
$$
The last term costs at most $19.2E$ in addition to $W$.

To pass from smooth ordinary forcing, approximate in these two different negative norms. Equations (3)--(5) give strong convergence of all stated norms and the true terminal raw trace. The equation has a distributional radial derivative in $L^2 H^{-1}$, so the limiting endpoints agree with these traces distributionally. The root and terminal rows pass in their original homogeneous sense. For the stable frame the high-root $M^{-1/6}v$ trace is also Cauchy by keeping its nonnegative square in (4). Uniqueness in this energy realization follows from the zero-data signed cutoff argument of UP, preserving the diagonal homogeneous root constraints. No claim of an arbitrary unweighted strong high root trace is inferred by density. The selected-height return also extends on its admitted domain: on any small interval strictly inside the positive side around $c=.9$, (4)--(5) control both components in $L^2 H^{1/2}$ because $t$ is bounded below. Their radial derivatives are bounded in $L^2 H^{-1/2}$ there by the equation, both weak sources, and the $A^1$ multiplier bounds of UP. The norm-square identity on this interval gives a bounded $L^2$ interior trace. Its affine selected input can therefore be passed to the *already contracted* height equation of UP in each root chart.

## Tame angular recovery near the true root and through every fixed interior cut

We record the regularity consequence needed in nonlinear applications. For $a<d<R$ and any $s=n/6\ge1$ with integer $n$, a solution with homogeneous one of the three root conditions, no internal jumps and smooth data on the indicated windows satisfies
$$
 \|h\|_{L^2([a,d];H^{s})}
 \le C_{s,d}\big[
 \|f\|_{L^2([a,R];H^{s})}+
 (1+\sup_{[a,R]}\|T\|_{A^{s+1}})
             (\|h\|_{L^2_rL^2_\phi}+\|f\|_{L^2_rH^1_\phi})\big] .       \tag{6}
$$
The constant is independent of the high angular norms of $T$. It may depend on $s$, the fixed distance $R-d$ and the uniform low bounds (1) of UP. These are the full genuine operators at the stated nonlinear backgrounds. Other endpoint data enter through their solution's raw norm in (6). Smooth prescribed full Dirichlet data at the root can be subtracted using a smooth radial cutoff constant at the root, adding the forcing and norms of that actual lift. Internal jumps if present require their derivative-compatible lifts as well. We prove (6) rather than assigning regularity to arbitrary jumps.

For the details use the real even multiplier
$L_N^j(k)=\min(\langle k\rangle,N)^j$ for $j\ge0$, which preserves every homogeneous root chart (the sign-paired reference is diagonal in frequency). The constant-angle principal commutes. For $T$ obeying (1) and $j\ge1$, the rest satisfies uniformly in $N$
$$
 \|[L_N^j,A_T]h\|_2\le C_j\left(\|h\|_{H^j}
             +(1+\|T\|_{A^{j+1}})\|h\|_{H^1}\right).                   \tag{7}
$$
One elementary admissible bound is $C_j=10^6\,2^{10(j+1)}$. Indeed in the drift commutator at $k+\ell$ the symbol difference times $|k|$ is bounded by
$2^{2(j+1)}(1+j)[|\ell|\langle k\rangle^j+\langle\ell\rangle^j\langle k\rangle]$, by separating $|k|\ge2|\ell|$ and its complement and using the Lipschitz truncation at $N$. For $0\le j\le1$ the second term can instead be bounded by a constant times $|\ell|\langle k\rangle^j$ for $\ell\ne0$, using $|k|\le2|\ell|$ in the complementary case. The normalized convolution estimate for the first term uses $\|d_T\|_{A^1}$, and the second uses $\|d_T\|_{A^j}$ and $\|h\|_{H^1}$. The primitive gains one angular derivative on the nonconstant output. For each remaining term of $B_T$ written in UP, bound products by $\langle k+\ell\rangle^j\le 2^{j+1}(\langle k\rangle^j+\langle\ell\rangle^j)$. Assign the highest weight to one factor, keeping the other one or two state factors in their proved uniform $A^1$ bounds. The rank term uses $\Pi h_2$ and the actual $A^{j+1}$ norm of $T$, and the primitive multiplier is bounded on each weighted $L^2$. These at most three factors, $|\gamma|\max(1,K)<14$, $|\beta|\max(1,K)<6$, and $A<7.001,D<6.001$ are covered by the indicated $C_j$. For $0\le j\le1$ the complete bound is instead $C'_j\|h\|_{H^j}$ with a uniform constant, since $\|T\|_{A^2}$ is bounded by $7.000001(385)^2+1$ from the *known* finite support of $Q_b$ and the $A^3$ input bound on $p$. This uses no finite support on $p$ or $h$.

Let $\chi$ be a smooth radial cutoff equal to one through $d_1$ and zero before $d_2>d_1$, with $|\chi'|\le2/(d_2-d_1)$. The field $\chi L_N^j h$ has the same homogeneous root constraint and zero terminal data for the fixed-height problem. Its true volume source is $\chi L_N^j f+\chi[L_N^j,A_T]h+\chi'L_N^j h$. Apply (5) and then let $N$ tend to infinity, obtaining an extra $1/6$ angular derivative on $[a,d_1]$ from the available $j$ derivatives on $[a,d_2]$. This works directly on distributional solutions by bounded angular truncation and the original graph/weak uniqueness. For an individual finite $N$ the multiplier is a constant times the identity plus a finite Fourier correction, so all the homogeneous root and weak realizations are preserved, including for the non-band-limited coefficients. Cutoff kills the terminal row even when the original solution carries an inhomogeneous height. The estimate being applied in this localization has **fixed independent zero** height.

Start with six nested steps between $R$ and $(R+d)/2$ to obtain $H^1$ uniformly there from the raw solution and $H^1$ norms of the force using the $j\le1$ bound. If necessary make the first cutoff vanish strictly before $R$. Then use at most $n$ evenly spaced steps from $(R+d)/2$ to $d$, with the already fixed $H^1$ estimate available throughout. In (7) only its first term multiplies the rising induction norm and its coefficient is independent of every high norm of $T$. The second term is additive and uses the same established low solution norm. This proves (6) with at most one factor of the largest coefficient norm. For instance in making the product of the step constants one can bound every cutoff slope in the two rounds by $8(n+6)/(R-d)$ and use the explicit (5),(7) at each step. The true root remains in the inner end of every cutoff.

This result pays a positive fractional gain and all finite-order interior angular losses. It does not control a global nonlinear iterate at the regular endpoint from an $L^2$ forcing bound alone. In particular the size of (5) cannot turn the known $7.044651\,10^{-8}$ ordinary selected forcing into entry in the small UP neighbourhood. The signed affine correction and a summable nonlinear iteration or other global construction remain to be supplied.
