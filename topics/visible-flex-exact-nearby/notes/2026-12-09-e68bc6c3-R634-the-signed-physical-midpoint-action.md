# True material midpoint rows and their ordered forward and transpose actions

Fix the R607 lock, normalized angular measure and the increasing physical
momentum on both halves of the negative band. The common section is
\(m=5.45176731631273\) as an exact decimal. The [midpoint
identity](2026-12-09-e68bc6c3-R634-two-strong-midpoint-and-flat-histories.md)
expresses the **complete** negative Green operator as \(Z_t^*JZ_s\), \(s<t\).
Here are its signed low-middle rows, computed on both physical halves from
both canonical seeds at every real material order through 32. The first
and last coordinates of the input/output remain distinguished in time.

Let \(e_j\) be the normalized material cosines through 32 and the normalized
sines 1 through 32. The mean has norm one. For each of the 65 functions solve
from \(m\) with data \((e_j,0)\) and \((0,e_j)\). Write \(A(t),B(t)\) for
their respective **height** columns. For an input in physical momentum and
a physical angular observation the middle projection gives exactly
\[
 B(t)A(s)^*-A(t)B(s)^*, \qquad s<t.                         \tag{1}
\]
This follows by testing the Wronskian at \(m\). For the free evolution
\(y'=p,\ p'=0\), the right side is \((t-s)I\). In a flat optical read one
composes (1) with the true \({\cal C}_t\) and \({\cal C}_s^*\) of the
midpoint identity. The mean material seed is part of both frames. A flat
mean pressure input has its actual variable factor \(f x_\theta\).

## The four true coefficients and the signed rows

The [source](r508_physical_material_integral/r634_physical_midpoint_seeds.py)
uses the original 24 signed cubic banks, material orders \(0,\ldots,708\),
on all 3930 native intervals between the inner true root brackets. The
principal reference entries are \(C_bJ_b,-M_bJ_b,X_bJ_b\) and the reference
mass is \(2w_b^2K_b J_b\). The new seed trials have 257 Fourier coefficients
per real parity and both physical slots. The odd branch synthesizes with
\(-i\) on positive frequencies and analyzes with \(+i\); its derivative is
\(+3j\cos 3j\theta\). The odd pressure, transport, and conormal therefore
have their actual relative signs. Both angular signs and both temporal slots
remain in the exact operator tested by the residual.

For each native interval the trial is the cubic with the stored endpoint
values \(v_0,v_1\) and the two interior controls formed by the exact source
convention \(\mathrm{fl}(v_0+\mathrm{fl}(\Delta t/3)v'_0)\),
\(\mathrm{fl}(v_1-\mathrm{fl}(\Delta t/3)v'_1)\). These computed dyadics
are the literal trial data. All stored slopes are increasing-\(\tau\)
slopes. Each packet shares its endpoint value with the next. The central
original slab is split at the exact \(m\); exact rational interval ends
are used in the residual. Each strict root window has the constant extension
of the last two physical slots. There are 1668 south and 2263 north pieces
per seed. The exact pair at \(m\) is checked coordinate by coordinate.

Denote the four reference cubics by \(D_0,S_0,G_0,V_0\), \(D_0<0\), and
denote the four true signed entries by \(D_c,S_c,G_c,V_c\).
In the whole negative band
\[
 G_c=J_A(M_A^2+K_AW_A)/C_A,\qquad
 V_c=w_A^2J_A(2K_A+3F_A/W_A).
\]
For the literal trial set \(g=p+D_0 y_\tau+S_0 y_\theta\) and
\(r=p_\tau-\partial_\theta(S_0 y_\tau+G_0y_\theta)+V_0y\). With
\(\delta=D_c-D_0,\ldots\) in the respective slots choose balancing flux
\(-S_0 y_\tau-G_0y_\theta\). The exact physical defects
\((\eta_1,\eta_2+\partial_\theta\eta_3)\) are
\[
 k=g+\delta D\,y_\tau+\delta S\,y_\theta,\quad
 \eta_1=k/D_c,\quad \eta_2=r+\delta V\,y,\quad
 \eta_3=(S_c/D_c)k-\delta S\,y_\tau-\delta G\,y_\theta .       \tag{2}
\]
Thus no angular derivative of a coefficient discrepancy is needed, and
the principal typed correction and the common true zero-order Gauss term
are each included exactly once.

The true 4119-element ledger is the one used by the [original complete
meridian native reader](r508_physical_material_integral/r633_new_meridian_native_actions.py).
For each complete element its uniform \(F\) peak already includes the
R497 residual. In applying that reader's four rates here, enlarge its
stored area to at least \(2|I|\sup_I|F|\). Its P6-specific minimum then
returns the genuine uniform peak, with its original outward margin. Take
the maximum over every overlapping closed physical element and add the
original cubic compression bound, including both Fourier tails from the
[true body comparison](2026-12-08-e68bc6c3-R623-the-two-complete-physical-body-residuals-and-single-insertions.md).
The signed polynomial \(g,r\) and \(y,y_\tau,y_\theta\) use genuine time
RMS values. Their time degree is at most six, so verified seven-node Gauss
integrates their squares exactly. The original fixed-order synthesis at
2048 angular points resolves their entire product support through \(256+708\).
Its existing \(2\,10^{-11}\) absolute roundoff price multiplies the full
unsigned polynomial envelopes before taking norms. The lower degrees and
smaller grid are within the original verified butterfly bounds.

Write \(a=W^{3/2}/(-C),d=1/(QwW), z=\sqrt{-w^2K}\). For (2) combine the
three RMS costs with factors \(z/\sqrt{\inf a},\sqrt{\sup a}/2,
1/\sqrt{\inf d}\) and sum cell lengths times the joint RMS. The actual
ledger supplies \(1/a=-C J\), and
\(d^{-1}=w^2(-C J)W^2\), \(W<7.279\). Extending over the final true root
uncertainty uses balancing flux zero, the certified conormal and mass
bounds and the measured endpoint norms of \(y,p,\partial_\theta y\).
Let \(I_j(t)\) be the cumulative price from \(m\) to \(t\); every partial
cell may use its complete price. On the corresponding half the resulting
true error for this seed satisfies
\[
 \sqrt {z_t}\,\|{\cal C}_t(y_j-\widehat y_j)\|_2
 \le b_e\sqrt{1.23}\ I_j(t),\qquad b_S<6.092,\quad b_N<1.926.     \tag{3}
\]
The arbitrary-subinterval energy gain follows from the positive cumulative
Perron comparison in the [eight-group proof's audit](2026-12-09-e68bc6c3-R634-complete-eight-group-midpoint-exterior.md).
Cauchy--Schwarz over the columns gives a simultaneous Hilbert--Schmidt
bound for every linear combination, including combinations of both slots.

## A complete angular matrix on the two physical half-intervals

For a reproducible physical test, use the *same* nonnegative constant
\(\sigma_I\) on each native interval on every input and observation.
It satisfies \(\sigma_I\sqrt{\sup_Ia}\le\inf_I z\). The source obtains
a signed upper bound for \(\sup V_0\) from its exact cubic Bernstein hull,
the whole angular derivative, half a grid increment and its floating fee.
Since \(V_b=-2z_b^2 J_b,\ J_b<2.4\), the complete compression radius for
\(V_0\) gives
\(\inf z_A^2\ge[-\sup V_0-\epsilon_V]/4.8-2\,10^{-7}\) when the numerator
is nonnegative. The last constant bounds the true two metric changes in
\(w^2K\); if this test produces no positive number, put \(\sigma_I=0\).
Take \(\sigma=0\) on the tiny true root extensions. Every seed packet
checks the same complete array of integration weights by hash.

The physical pressure \(\sigma e_j\) has inward launch energy at most one
at each latitude. The same exact Wronskian proof as (3) now bounds each
weighted height-column error in unweighted material \(L^2\) by \(b_eI_j\).
This applies to arbitrary angular input, also when pricing the two
parities jointly. Write \(\widehat A,\widehat B\) for the trial height
arrays after multiplication by \(\sigma\). Per packet and cell take
\((a,b,e,f)\) to be their two uniform Frobenius norm bounds and the two
joint Hilbert--Schmidt error bounds from these actual columns. If the
previous source cell has tuple \((a',b',e',f')\), the error in (1) is
bounded by
\[
 f a'+b e'+f e'+e b'+a f'+e f'.
\]
The diagonal time cell has half its squared length. Distinct half-intervals
retain their order. The separate price for the entire omitted midpoint
Wronskian uses \(z_m<.3951,\ d_m^{-1}<49,\ a_m>.066\) and the actual
inward launch energy on both ends. Its \((e,k)\) entry costs at most
\[
 {.3951\,7\,b_e b_k\over 3(33)\sqrt{.066}}
 \int_{I_e}\int_{I_k,\ s<t}ds\,dt .                            \tag{4}
\]
The joint projected error and (4) remain separate in the receipt. No
restriction is put on the actual spatial or temporal histories inside
the true negative wave.

The actual center on the two half-intervals is the signed integral of (1),
with the source and output each running over all 65 normalized angular
functions. For arbitrary time-dependent material inputs that are constant
on the archived cells, the program supplies a forward prefix sweep and a
transpose suffix sweep in reverse physical order. The triangle *within*
every single cell is included. If \(a_i,b_i\) are cubic Bernstein controls,
the triangle contracts them with
\[
 T_{ij}={1\over32}\sum_{p=j+1}^4
 {\binom3i\binom4p\over\binom7{i+p}},\qquad 0\le i,j\le3 .
\]
It integrates \(\int_0^1 B_{3,i}(t)\int_0^t B_{3,j}(s)ds\,dt\) exactly.
Prior cells contribute the two independent prefix vectors. Reversing
the time controls and the sign yields the adjoint; the program checks
the free \(1/6\) case and the full measured forward/transpose matrices.
The signed binary64 application is enclosed by \(10^{-9}\) times its
absolute operator majorant. Each angular contraction has at most 257
terms, each local polynomial product at most 16, and each causal sum
at most 3931 time cells. The absolute matrix bounds use Frobenius norms
of the elementwise absolute control envelopes, before any cancellation.

The physical loads in this test are named explicitly. A remaining
R617 matching row uses its own physical lift
\({\cal C}_t^*M_tB_t\), its first insertion and its two true caps.
For such an input, the signed sweep and its transpose can be reused with
the input's approximation and its own residual; the two test weights
above supply no unmeasured boundary row. The finite Schur inverse and
the full nonlinear zero with both open grips remain open.

## Signed output and actual rule reads

The 130 columns jointly have (3) below **1.440779 south and .246963 north** at the true endpoints. Separately the cosine and sine Hilbert--Schmidt endpoint bounds are respectively (1.018785,.174633) and (1.018784,.174626). The two integrals of the common physical weight are .12341160698347993 and .04561711709110902 in the floating diagnostic. All arithmetic prices use cellwise directed majorants.

| Ordered material block | True projected error below | Whole discarded Wronskian below | Total full-wave error below |
|---|---:|---:|---:|
| South output, south source | .023257663 | 1.228756139 | 1.252014 |
| North output, south source | .017832365 | .775757361 | .793590 |
| North output, north source | .003073360 | .122440789 | .125515 |
| South output, north source | 0 | 0 | 0 |

The zero is from the exact time ordering. All other displayed prices are full operator bounds including the two angular parities. Combining all packet radii before comparison also covers mixed-parity errors. The full signed central matrices are in `actual-projected-even.npz` (SHA256 `dc9b1fb6103b8c4ada21f0089c0a2219aec05098b02d91a8098381abe5be221f`) and `actual-projected-odd.npz` (`63f30b4bb06159bfa140bebdf2b3b9317e64225405f580570e1e193085bafb00`). Their stored action is the central projected approximation; the two classes of true error are in the adjoining receipt. Per-cell forcing and observations have independent roles.

Source commit `e992978e41fa55b35cbda74e581bd42fb2162d31`, blob `5695b78bbdd51da94e9bbb398ba66ed75e7445af`. The [workflow](../../../.github/workflows/exact-nearby-e68-r634-physical-midpoint-seeds.yml) is fixed at `f43481f339646f9c9384c0aebe1ee01fc4a2db0d`. Input runs/artifacts are 48218474371/16244027785 (ZIP `c70c196d604d6be3ad15b8b0e8b71164a986b8ede85ec9a5ff47f1dcf251c3af`) and 48179768720/16225684784 (ZIP `07ea4a7f76edb0ab2154ac2ba458e7f3323970a2c7c6c32bb33d0658258bae2a`, member `fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec`). The original 24 bank hashes are checked individually. Run 48367914081 preserved 17 artifacts totalling 4,179,008,190 bytes. Its final joined artifact 16316870733 has ZIP SHA256 `b1f1054401c3d4623fd96cb787515268183718213a0aea251445244304d5c2bf`; it binds every signed packet to its source, geometry, original rows and exact member digests. All 17 jobs read both instructions after actually pulling and rebasing. The two rule blobs were `b9484a599d60e395cafa7258690df32bca330fc2` and `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12` throughout. The seed jobs pulled `15dcf259ddf4c75f1aed939a1f0cdfb90d649497`; the join pulled `7b9752c5ae781ac4465f23d71e4eaf67cba0f1e9`. All times below are actual UTC pulls on December 9, 2026.

| Half / packet | Job | Actual pull UTC | Artifact |
|---|---:|---|---:|
| north 0 | 148531818469 | 17:57:24.017021 | 16317360134 |
| north 1 | 148531818549 | 17:57:24.022370 | 16317435045 |
| north 2 | 148531818676 | 17:57:24.977803 | 16315409126 |
| north 3 | 148531818224 | 17:57:25.624014 | 16316921493 |
| north 4 | 148531818745 | 17:57:24.444494 | 16315399085 |
| north 5 | 148531818435 | 17:57:26.169212 | 16316876341 |
| north 6 | 148531818695 | 17:57:25.425459 | 16315269464 |
| north 7 | 148531818764 | 17:57:25.720160 | 16316230860 |
| south 0 | 148531818580 | 17:57:25.005221 | 16315364183 |
| south 1 | 148531817718 | 17:57:27.006803 | 16314404770 |
| south 2 | 148531818281 | 17:57:25.990736 | 16316945402 |
| south 3 | 148531818523 | 17:57:30.191691 | 16317030431 |
| south 4 | 148531818503 | 17:57:24.503010 | 16314379421 |
| south 5 | 148531818303 | 17:57:25.529809 | 16316580505 |
| south 6 | 148531818404 | 17:57:25.409698 | 16315443829 |
| south 7 | 148531818290 | 17:57:24.893259 | 16317420004 |
| join | 148534911041 | 18:01:44.213911 | 16316870733 |
