# R150 finite. Actual near-identity transport of the full 129-coordinate physical Cauchy datum through the degenerate root collar

Fix the true family member, the original root $a$ and body cut $b_*$, $0<b_*-a\le h=9\,10^{-6}$. Put $L=(u_{1:64},v_{1:64},z)$, where $z=\langle h_2\rangle$ is the true independent mean, and let $Y$ contain **every** pair $j\ge65$. For prescribed full Cauchy data $L(a)$, ordinary raw source, original root-even data at $65\le j\le96$, Airy incoming port for $j\ge97$, and the exact high cut coordinate $I_{\ge65}$ from the [full collar port exchange](R150-finite-actual-entire-root-collar-inverse-and-low-Cauchy-port-exchange.md), there exists a unique full coupled collar solution. Its actual transfer $P:L(a)\mapsto L(b_*)$, subtracting the other fixed affine inputs, satisfies
$$
 \|P-I_{129}\|<.005483,\qquad \|P^{-1}\|<1.00552. \tag{1}
$$
There is no shooting of an artificially truncated 129-dimensional ODE in this assertion. The entire high field is solved simultaneously with every test low trajectory. The negative-side true Cauchy output, including its independent root mean potentially determined by holonomy, is in precisely these physical coordinates. Both low components, the mean, and every high cut output are observed from that same solution on the true collar.

## The physical high solve with independent cut data

On the trigonometric high compression alone the complete nonmean collar estimate gives
$$ H_Y\ge\bigoplus_{j\ge65}\operatorname{diag}(.415M_j,\ 4.63+91M_jt)\ge4.63I,\qquad M_j=4j . $$
This is formula (3) before the mean border in the [signed complete collar proof](R150-finite-actual-all-modes-and-independent-mean-root-energy.md). Use the same $Q_Y$ and cut $I,O$ as in the full port exchange. All root-even data at $65\le j\le96$ and stable data above them retain their original physical meaning. The same Galerkin, endpoint, finite lift and strong-cutoff argument proves a genuine mixed inverse $G_Y$ for raw volume sources and these ports on the closed collar. In particular with zero port inputs and body source $F_Y$, its signed identity gives
$$
 4.63\|G_Y F_Y\|^2\le E_Y^2\le 2q\|G_Y F_Y\|\|F_Y\|,\quad q=1.000072.
 \tag{2}
$$
The high output in (2) has nonnegative root and nonpositive cut flux. Traces and their inhomogeneous generalizations follow from the earlier collar theorem applied to the compression; the arbitrary raw source does not require an angular $1/3$ derivative.

## Both off-diagonal physical maps

Write $A$ for the real full-family signed generator. Since $A_{LL}$ is a principal compression of the actual original 193-coordinate collar generator, $\|A_{LL}\|<500$. A nonmean output in $A_{YL}$ receives no cross-frequency principal term. The scalar drift on its low input costs at most $4(64)(11/500)$. On an independent mean input its drift derivative vanishes, while the separate actual mean-input rank is bounded by $2.929323$. The original local reaction and entire ordered primitive have norms below $1.232276$ and $.359852$. Consequently
$$ \|A_{YL}\|\le 4(64)(11/500)+1.232276+.359852+2.929323<10.154 . \tag{3} $$

For the other direction first project onto the **nonmean** low coordinates. Input frequencies that can reach $k\le64$ through the drift are at most $64+192=256$. Once again the principal does not cross, and the rank on a mean input is absent on $Y$. Therefore the full nonmean output obeys
$$ \|P_{1:64} A_{LY}\| \le 4(256)(11/500)+1.232276+.359852=24.120128 . $$
The remaining scalar row $A_{0Y}$ is kept as a signed functional. The [actually evaluated mean root receiver](R150-finite-actual-positive-mean-sources-and-selected-trace-weight.md) on $j\ge33$ bounds the full operator
$$
 \left\|\xi\mapsto\int_a^{25/8}\exp\!\left(-\int_a^s c_m\right)A_{0Y}(s)\xi(s)\,ds\right\|<8.062\,10^{-8}.
$$
Its sign convention is irrelevant to this norm. To remove the scalar integrating factor on $[a,r]$ for any collar point $r$, feed this very operator the test input
$\mathbf 1_{[a,r]}(s)\exp(\int_a^s c_m)\,Y(s)$, extended by zero to the entire positive side. Since $|c_m|<500$ on the true collar, its norm is at most $e^{500h}\|Y\|$. This step converts the **already paid body-to-root** row to the ordinary signed integral without using a pointwise norm of a finite-mode error, and does not use the exterior mean. Together with the actual nonmean bound it proves the vector inequality
$$
 \sup_{a\le r\le b_*}\left\|\int_a^r A_{LY}(s)Y(s)\,ds\right\|
 \le \sqrt{h(24.120128)^2+(8.062\,10^{-8}e^{500h})^2}\,\|Y\|
 <\sqrt h\,24.121\,\|Y\| . \tag{4}
$$
This remains true for fields with support through all high frequencies, since the mean receiver itself has the exact physical support through 96 and only the nonmean drift uses a finite input distance.

## The complete radial return and the low Cauchy transport

For each continuous finite raw trajectory $L(\cdot)$ on the collar let $Y=Y_0+G_Y(A_{YL}L)$. Here $Y_0$ is obtained using all original high root data, its raw ordinary source and the given exterior-side cut coordinate $I_{\ge65}$. The exact integral low equation is
$$ L(r)=L(a)+\int_a^r(f_L+A_{LY}Y_0)(s)\,ds+\mathcal T L(r),\quad
 \mathcal T L(r)=\int_a^r[A_{LL}L+A_{LY}G_Y(A_{YL}L)](s)\,ds . $$
Its output includes the independent scalar coordinate, and no root or cut trace of $Y_0$ is suppressed. Applying (2)–(4) to the second term, with $\|L\|_{L^2_r}\le\sqrt h\|L\|_\infty$, gives an actual contraction in the **original coordinates**:
$$
 \|\mathcal T\|_{\infty\to\infty}\le
 h\left(500+24.121\,{2(1.000072)\over4.63}\,10.154\right)
 <.00545226 .
$$
The affine function on the right is continuous by the raw integral equations, so the inverse is the convergent Neumann series on $C([a,b_*],\mathbb R^{129})$. Its fixed point is absolutely continuous, and the high solve and all original interface conditions hold on it. For differences with the fixed high and ordinary inputs the affine term is exactly the constant trajectory $L(a)$. Evaluation at the cut has norm one, so
$$ \|P-I_{129}\|\le .00545226/(1-.00545226)<.005483. $$
A second ordinary finite-dimensional Neumann estimate proves (1). This is an actual uniformly well-conditioned Cauchy transmission on the complete selected physical family. Its invertibility concerns the entire projection $L(b_*)$; the original body exterior, its simultaneous unknown high cut input, and all opposite-side matching conditions still remain.

For comparison one can instead take $L=(u_{1:96},v_{1:96},z)$. In this split $\|A_{YL}\|<11.5$ and $\|A_{LY}\|<27$ from the [whole collar proof](R150-finite-actual-entire-root-collar-inverse-and-low-Cauchy-port-exchange.md), while the [true high97 collar](R150-finite-actual-unbounded-high-signed-root-collar-energy.md) gives minimum $4.72$. With the same $q$, the return is at most $h(500+27\,(2q/4.72)\,11.5)<.005685$ and hence the full 193-coordinate transfer differs from identity by less than $.005718$. Each projection is a separate mixed-boundary inverse with the indicated high inputs. They are not substituted for one another in the physical Schur problem.
