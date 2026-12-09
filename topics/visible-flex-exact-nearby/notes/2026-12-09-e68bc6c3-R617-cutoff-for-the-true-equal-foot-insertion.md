# The measured finite equal-foot action and a cutoff for its true Jost correction

At the explicit R607 lock, on either true characteristic foot, the replacement of the regular first insertion by its signed plane value costs less than .255361 at all \(|j|\ge 2^{37}\), .080449 at \(2^{42}\), and .020136 at \(2^{48}\). These are operator bounds including both original endpoint Gamma maps and both exterior square-root weights. At \(170000\) the same estimate is 37.459690. The estimate uses the signed primitives in the actual characteristic coordinate. The separate finite calculation below constructs the genuine Jost amplitude in both directions and measures the part of its uncertainty coming from the physical coefficients.

## The two roots in the true optical coordinate

Use the notation and actual Jost sign of the [equal-foot dictionary](2026-12-09-e68bc6c3-R617-equal-foot-jost-dictionary.md). Fix a characteristic foot \(\sigma\). On a constant optical time slice the angle \(u=x+3\sigma s\) is a translation and the temporal sign is \(\rho=\sigma\,\mathrm{sgn}(j)\). Write \(A_s\) for the diagonal multiplier with the corresponding true amplitudes \(a_{j,\rho}(s)\) on these positive and negative spatial modes. In the fixed coordinate \(u\) the paired insertion is \(\int A_s^* M_{U(s,u-3\sigma s)} A_s\,ds\), where \(M\) denotes multiplication. The plane value replaces both amplitudes by the identity. Both input and output are restricted to \(|j|\ge L\). Inside this single insertion the angular multiplier acts on the whole circle.

Put \(T=.0008,\ m=.7369748,\ \nu=1/6,\ \Omega=\pi/S\in(4.5,4.59)\). First remove the small acceleration correction from the regular potential. The resulting retained field and its correction are the pointwise decomposition of [the real potential estimate](2026-12-08-e68bc6c3-R617-real-potential-mass.md). The correction has complete material mass \(\int \sup|\ell U_a|\,d\tau < .000012005\). Its individual ray primitive costs at most \(1.341647\) times this because \(ds/d\tau|_u=\ell/u'_\sigma\). It thus suffices to use 297.44020 and 336.35855 for the retained south and north inward prefixes on all optical slices, and 38.91836 for the whole signed integral. The northern estimate adds the full integral to the southern prefix bound. [Regular signed primitives](2026-12-09-e68bc6c3-R617-signed-primitives-and-weighted-commutators.md)

For distance \(t\le T\) inward from a true material turning point the positive integrated retained material bound is \(B_e(t/T)^{1/2}+C_e(t/T)^{3/2}\). The individual southern powers have coefficients \(B_S=7.129497,C_S=21.209019\), and the northern ones have \(B_N=23.448799,C_N=.728640\). This follows by integrating the two published nonnegative densities proportional to \(t^{-1/2}\) and \(t^{1/2}\), with their full-collar constants. Put
\[
 s_{0,e}=\frac23m\sqrt{\mu_e}\,T^{3/2},\qquad
 \mu_S=20.35,\quad\mu_N=2.1964.
\]
Since the inward true optical time \(v\) grows at least as \((2/3)m\sqrt{\mu_e}\,t^{3/2}\) on this collar, all points with \(v\le s_{0,e}\) belong to it. Their retained signed prefix satisfies
\[
 |P_e(v,u)|\le 1.341647\big[B_e(v/s_{0,e})^{1/3}+C_e\,v/s_{0,e}\big].
\]
The change from positive material mass to a single ray is applied once. Each of these inequalities holds for every \(u\) at a fixed \(v\). No angular supremum at fixed material time has been integrated as an angular supremum at fixed optical time.

## Differentiating the Jost factors

Write \(b=1+\delta,\ \delta=\nu(1-\nu)/(1+3L/4.59)\). Then \(\|A_s\|\le b\). Direct differentiation of the beta integral gives both bounds
\[
 |a_j'|\le\frac{\nu\Omega b}{\sin(\Omega s)},\qquad
 |a_j'|\le\frac{\nu 2^\nu(1-\nu)\Omega}
 {(1+3|j|/\Omega)\sin^2(\Omega s)}.
\]
For the second bound the differentiated factor is \(z^{-\nu}\) with \(z=(1+v)/2+i\rho(1-v)\cot(\Omega s)/2\), \(|z|\ge1/2\), and the beta expectation of \(1-v\) equals \((1-\nu)/(1+3|j|/\Omega)\). The derivative bound for the diagonal applies to both spatial signs at the same optical time. At \(s=S/2\) all these amplitudes are real and belong to \([1,b]\).

Split the integral at \(S/2\). Integration by parts on each half against its own inward primitive pays
\[
 2b\sum_e\int_0^{S/2}\|P_e(v)\|_\infty\,\sup_{|j|\ge L}|a'_j(v)|\,dv
 +(2\delta+\delta^2)\,38.91836.
\]
The midpoint boundary term is the difference \(A_{S/2}^*M_{P_{\rm whole}}A_{S/2}-M_{P_{\rm whole}}\). The other two boundary terms vanish by the displayed root powers. For example, the south derivative terms are \(A_s'^*M_{P_S}A_s+A_s^*M_{P_S}A_s'\). This argument first applies to finite Fourier vectors on compact interior intervals. The root powers give an integrable majorant and passage to the complete high space. It retains derivatives of both amplitudes and involves no angular derivative of the physical potential.

For \(v\le s_0\) use \(\sin(\Omega v)\ge c\Omega v,\ c=.99999995\) on both collars. With \(c_1=\nu b/c,\ c_2=\nu2^\nu(1-\nu)/[(4.5+3L)c^2]\), put \(x=c_2/(c_1s_0)\). Here \(0<x<1\) for every tabulated order. Integration of the two powers against \(\min(c_1/v,c_2/v^2)\) gives respectively
\[
 3c_1x^{1/3}+\frac{3c_2}{2s_0}(x^{-2/3}-1),\qquad
 c_1 x-\frac{c_2}{s_0}\log x .
\]
Beyond \(s_0\), integrate \(\Omega\csc^2(\Omega v)\) exactly and use \(\cot(\Omega s_0)\le1/(\Omega s_0)\).

The acceleration correction is paid directly on material leaves. For this fixed foot the variable-height Jost evaluation from both signed Fourier groups together costs at most 1.260. Indeed at every constant \(s\) the multiplier taking \(a_{j,\sigma\,\mathrm{sgn}(j)}\) on each group is a single Fourier diagonal with the same sup norm. Its derivative is another such diagonal. On a variable leaf the level-set integral and the two disjoint upper and lower supports in the dictionary proof therefore give the same 1.260. The plane evaluation squared costs at most \(1/.754\). Their sum \(1.260^2+1/.754<3\) gives the complete additional price \(3(.000012005)\). Finally the original Gamma and exterior weights cost at most \(\sqrt3(1+3L)/(6L)\) since \(W_j\ge6|j|\). The two foot blocks are orthogonal before applying those endpoint maps.

| Minimum absolute order | Complete regular equal-foot correction |
|---:|---:|
| 170000 | 37.459690 |
| \(2^{23}\) | 6.787779 |
| \(2^{28}\) | 2.052692 |
| \(2^{32}\) | .811254 |
| \(2^{34}\) | .510818 |
| \(2^{36}\) | .321742 |
| \(2^{37}\) | .255361 |
| \(2^{38}\) | .202680 |
| \(2^{42}\) | .080449 |
| \(2^{48}\) | .020136 |

[Directed Q160 arithmetic](2026-12-09-e68bc6c3-R617-cutoff-for-the-true-equal-foot-insertion.mjs)

## The measured finite operator

[Run 48224662692](https://github.com/Rogerhu12/math-research-public/actions/runs/48224662692) covered all 18,528 retained material cells in 48 blocks and 177 frequency shells. It retained 20 temporal and 12 frequency coefficients, 39 product moments on each of the two true label circles and 128 angular bins. The scalar sixth-root residual was below \(3.331\,10^{-15}\). The uniform fee for the scalar representation actually applied at orders at least 355 was below .001413. The .000417 bound in the dictionary theorem uses a separate Taylor representation.

On the original 94,546 absolute orders, including the mean and the 189,091 signed orders, the calculation assembled 55,312 polynomial segments. Its two feet contain 41,006,836 upper-triangular frequency pairs. Both original endpoint Gamma transformations were applied. The forward and reverse images on the saved probes have norms 30.67147235 and 28.30837734. Their pairing was \(28.331520374+0.000001889367\,i\), with relative transpose discrepancy below \(1.973\,10^{-15}\). The numerical operator assembly fee was below .000020242. These figures concern the signed first-insertion center. The actual coefficient uncertainty still exceeds the finite matching budget.

| Minimum absolute order | Larger of the two measured material-body correction errors | Separate bound for the two omitted .0008 cores |
|---:|---:|---:|
| 355 | 267.430503 | 265.250626 |
| 4096 | 65.284493 | 264.866372 |
| 80000 | 5.402953 | 172.506354 |
| 170000 | 2.625705 | 131.645901 |

The signed corrections here retain the angular polynomial center. The prefix bounds above compare the entire physical insertion directly to its signed plane value. They cannot be subtracted from the center's individual physical enclosures. For all four displayed positive orders the largest individual correction error was in material block 46. Opposite-foot insertions, the other time-ordered terms, all complementary frequency histories, and the coupled full meridian are separate parts of the finite problem.

The measured dictionary, angular enclosures, scalar tables and both port maps are in artifact **16248085204**, with NPZ SHA-256 **bcff625616ce2a5c2ec1bd26627cff9329b22e556b1e599309632b01c2a928dd**. The eight segment artifacts for parts zero through seven are **16245959714, 16246428047, 16247191884, 16247566907, 16245824828, 16248025289, 16247336587, 16246762565**. The joined images are artifact **16245919768**, ZIP SHA-256 **e0de65a4e6f90021a092acaf34496ecbe20c11bc52cccef882f50d2aabac120b**. The initial measurement attempt reached NumPy/Numba compilation before its array absolute-value call failed. The corrected [source](r508_physical_material_integral/r617_signed_jost_moments.py) produced the complete ten-job run. All sixteen material tapes, the correlated potential receipt and the published finite basis were read from their previous artifacts.
