# R1489 — closed inverse-angle spheres, an exact rank-one metric remainder and uniform normal tubes

**Status.** The inverse-turning-angle construction below gives actual closed analytic positions, not only a formally compatible metric. Its exact Gram excess is \(H^{-2}d\eta\otimes d\eta\). On the SAME certified R1484 mother, pure mode 2 for \(|e|\leq1/25\), and the fixed mixture \(B_2-(49/500)B_6\) for \(|e|\leq1/32\), have reach at least \(193/250=.772>.1D_0\) throughout the amplitude interval. The initial diameter satisfies \(D_0<7.72\). These are small-amplitude geometric families; they do not yet supply the required fixed-g macroscopic movie.

## 1. Exact positions in one material chart

Let \(x\in[-1,1]\), \(q\in\mathbb R/(2\pi\mathbb Z)\), \(\rho=\sqrt{1-x^2}\), and \(r=\rho U(x^2)\), with \(U>0\) analytic. For finitely many distinct integers \(k\geq2\), assume real even modes
\[
B_k''+(k^2-1){r''\over r}B_k=0,\qquad
B_k=\rho^{k+1}\times\text{an analytic function of }\rho^2
\]
at both poles. Real weights are absorbed into the \(B_k\). Each mode has any fixed phase \(\phi_k\). Put \(L_k=k^2-1\), \(n_\theta=(\cos\theta,\sin\theta)\), \(t_\theta=(-\sin\theta,\cos\theta)\), and
\[
z={1\over r}\sum_kL_kB_k\sin(k\theta+\phi_k),\qquad
q=Q(x,\theta)=\theta+ez.
\]
Assume \(Q_\theta>0\) everywhere, including its polar limit, and use its degree-one inverse \(\theta=\Theta(x,q)\). Define
\[
P=r n_\theta+e\sum_kB_k[-k\cos(k\theta+\phi_k)n_\theta
+k^2\sin(k\theta+\phi_k)t_\theta].
\]
Direct differentiation gives \(P_\theta=rQ_\theta t_\theta\), hence \(P_q=rt_\theta\) at fixed material \(x\). The latitude closes and has positive curvature \(1/(rQ_\theta)\) with tangent turning once; thus it is a strictly convex planar curve. Odd modes need no half-turn symmetry.

Write
\[
t_k=B_k'+L_k(r'/r)B_k,\quad
S_1=\sum_k kB_k'\cos(k\theta+\phi_k),\quad
T_1=\sum_k t_k\sin(k\theta+\phi_k).
\]
At fixed material \(q\),
\[
P_x=(r'-eS_1)n_\theta+eT_1t_\theta.
\]
The mode equation implies \(t_k'=r'(L_kB_k/r)'\). Therefore
\(T_{1,x}|_\theta=r'z_x\) and \(r'-eS_1+eT_{1,\theta}=r'Q_\theta\).
Using \(\Theta_x=-ez_x/Q_\theta\) proves
\[
P_{xx}\cdot t_\theta=0.
\]
All derivatives here include the changing inverse angle.

## 2. A global scalar potential and the exact metric identity

Consider
\[
\omega={r'^2-|P_x|^2\over2}\,dx-(P_x\cdot P_q)\,dq.
\]
Its exterior derivative is \(-P_{xx}\cdot P_q\,dx\wedge dq=0\).
With \(J_1=\sum_k kL_kB_k\cos(k\theta+\phi_k)\), its angular coefficient in the \(\theta\) chart is \(-eT_1(r+eJ_1)\). Its integral around every latitude is zero by Fourier orthogonality; same-frequency sine and cosine have the same phase. Thus \(\omega=d\eta\) for a globally single-valued function.

One explicit normalization is
\[
\eta(x,Q)=e\sum_k{rt_k\over k}\cos(k\theta+\phi_k)
+e^2[h_0(x)+\mathcal P(-T_1J_1)],
\]
where \(\mathcal P\) is the zero-average periodic primitive, and
\[
h_0(0)=0,\qquad
h_0'=-{1\over4}\sum_k[k^2B_k'^2+t_k^2+2t_k(k^2B_k'-t_k)].
\]
For clarity, the primitive is the sum over ordered pairs \(i,j\) of
\[
{t_i\,jL_jB_j\over2}
\left[
{\cos((i+j)\theta+\phi_i+\phi_j)\over i+j}
+{\cos((i-j)\theta+\phi_i-\phi_j)\over i-j}
\right],
\]
omitting the zero-frequency second term when \(i=j\). The mean derivative follows by differentiating at fixed \(\theta\), using \(rz_{k,x}=k^2B_k'-t_k\), and averaging. The primitive need not be even in \(\theta\) for general phases. Since \(B_k,r\) are even in \(x\), \(P\) is even and \(\eta\) is odd in \(x\).

The positions are
\[
F_e(x,q)=(P(x,q),Hx+\eta(x,q)/H),\qquad H>0.
\]
Expanding their true squared differential yields, exactly,
\[
I(F_e)=g_0+H^{-2}d\eta\otimes d\eta,\qquad
g_0=(r'^2+H^2)\,dx^2+r^2\,dq^2.
\]
In particular the operator norm of the positive Gram excess is exactly
\(H^{-2}|d\eta|_{g_0}^2\), not a fitted angular average.

To include both poles, use material Cartesian coordinates
\((u,v)=\rho(\cos q,\sin q)\). Every term of \(z\) is \(\rho^k\) times a compatible degree-k angular character and an analytic radial factor. The equation
\(\delta+ez(x,q+\delta)=0\), evaluated on \(R_\delta(u,v)\), is analytic with derivative 1 in \(\delta\) at the pole. Its analytic inverse gives \(\delta=\theta-q\). Horizontal correction terms have frequencies \(k\pm1\) and radial order \(\rho^{k+1}\). The scalar terms \(rt_k\) and \(t_iB_j\) have orders \(\rho^k\) and \(\rho^{i+j}\) with matching harmonic parity; \(h_0'\) is analytic through \(x=\pm1\). Thus \(F_e\) extends analytically in the true polar charts. Since \(g_0\) is positive definite there and the remainder is nonnegative, the entire map is an immersion.

## 3. An explicit larger embedding window

Write \(P=A n_\theta+B t_\theta\), with
\(A=r-e\sum kB_k\cos(k\theta+\phi_k)\) and
\(B=e\sum k^2B_k\sin(k\theta+\phi_k)\).
If \(A>0\), the physical horizontal argument \(\varphi=\arg P\) satisfies
\(\varphi_q=rA/|P|^2>0\), with degree one. At fixed physical ray,
\[
H\,\partial_x|_\varphi F_z
=H^2+er'S_1-\tfrac12e^2S_1^2+\tfrac12e^2T_1^2
-(B/A)eT_1(r'-eS_1).
\]
If this is positive, each ray has strictly increasing height from one pole to the other. Equality of two physical points with nonzero horizontal radius then forces equality of their material positions. The poles have distinct heights. This proves global embedding.

For the native R1484 input with \(H=77/20\), the original **337×8** complete dyadic covers give:

| Fixed modes, phase zero | All amplitudes | Lower \(Q_\theta\) | Lower \(A/\rho\) | Lower \(H\partial_x|_\varphi F_z\) |
|---|---:|---:|---:|---:|
| \(B_2\) | \(|e|\leq1/4\) | .2519806872368602 | .7636794399748017 | 13.846382271456113 |
| \(B_2-(49/500)B_6\) | \(|e|\leq4/25\) | .27079633437109335 | .8472645638790319 | 14.17708164324304 |

Both had zero undecided cells. The original 337×48 return is retained in full with its original budget, but its tighter numbers are not needed here: that older code used rounded non-dyadic subcell endpoints. The strict tube proof below uses the separately corrected outward-subdivision kernel. General phases have no inherited numerical embedding or tube range.

## 4. Regular curvature and support formulas for a full tube

In this section the phases are zero, \(k=2,6\), and the mixture is exactly \(-49/500\), not the separately determined R1485 compatibility coefficient. Put
\[
w=\rho^2,\quad p=\rho r',\quad b=\rho^3r'',\quad
h_k=B_k/\rho^3,\quad d_k=B_k'/\rho,\quad
t_k^{\,r}=d_k+L_kph_k/U.
\]
All extend finitely to the poles. Define
\[
S=\sum k d_k\cos k\theta,\quad T=\sum t_k^{\,r}\sin k\theta,\quad
D=\sum kL_kh_k\cos k\theta/U,\quad
Z=\sum L_k(d_k/U-ph_k/U^2)\sin k\theta.
\]
Here \(Z=z_x|_\theta\). Further set
\[
a=p-weS,\quad Q=1+weD,\quad
L=H^2+epS+\tfrac12e^2w(T^2-S^2),\quad M=-eTa,
\]
\[
J=wL+a^2,\qquad W=\sqrt{w(L^2+M^2)+H^2a^2}.
\]
The outward unit normal is
\[
N=(\rho L n_\theta+\rho M t_\theta-Ha e_z)/W.
\]
In the regular material frame \((\rho\partial_x,\rho^{-1}\partial_q)\), let \(\nu=WII\). Direct differentiation, including \(\Theta_x=-eZ/Q\), gives
\[
\nu_{11}=b[QL+ea(Da-S)]-wUe^2Z^2J/Q,\quad
\nu_{12}=UJeZ/Q,\quad
\nu_{22}=U(eaT_\theta-L)/Q.
\]
For example \(P_{xx}=\mu n_\theta\), with
\(\mu=r''Q-re^2Z^2/Q\); this verifies the cancellations producing the finite polar expression for \(\nu_{11}\).

The actual first form is at least
\(\operatorname{diag}(p^2+H^2w,U^2)\) in this frame. Therefore positivity of both
\[
(129/100)W\operatorname{diag}(p^2+H^2w,U^2)\pm\nu
\]
proves \(|\kappa_i|<129/100\). The kernel checks both diagonals and each determinant.

Write \(F_h=\rho(\alpha n_\theta+\beta t_\theta)\), where
\(\alpha=U-ew\sum kh_k\cos k\theta\) and
\(\beta=ew\sum k^2h_k\sin k\theta\).
For \(\tau=193/250\), the strictly positive regularized expression
\[
(\alpha L+\beta M)W-\tau(L^2+M^2)
\]
is equivalent, off the poles, to
\(F_h\cdot N_h-\tau|N_h|^2>0\).
The pole heights are \(\pm(H+e^2h_0(1)/H)\). Integrating
\[
|h_0'|\leq {w\over4}\sum[k^2d_k^2+2k^2|d_kt_k^{\,r}|+(t_k^{\,r})^2]
\]
gives the uniform strict lower heights in the next table.

## 5. Complete outward-rounded native covers

The complete native artifact is **7559 bytes**, SHA256
**4a18b8a3e636d828f640d2ff6b4ed9c809a778e1230c7afe84dcc59bb42262e5**,
from R1484 run **48294081694**, artifact **16279279265**. Its ZIP digest is
**f8551091960841f47782ec8fbc000a515652b42fd99f2cd23b01f12bc538f726**.
The native reader verifies the complete input identity; no V8-fitted replacement center is used.

The 162-bit, degree-48 regular-mode enclosures cover all 337 parent cells and the full three-parameter root box of radius \(500/10^{13}\). This box encloses the unique actual simultaneous shooting zero; arbitrary other box points are auxiliary enclosures, not asserted to define closed even mode fields.

The first four original covers, run **48305951027**, job **148310283313**, all ended with zero undecided boxes. To remove any non-dyadic endpoint ambiguity, the corrected kernel encloses both ends of the radial subcell and of its local Taylor argument by outward arithmetic. All four original budgets were then completed unchanged in run **48306686917**, job **148312788964**:

| Modes | \(|e|\) bound | Subdivisions × angles; max depth | Tested / passed | Minimum diagonal / determinant | Minimum regular support | Lower pole height |
|---|---:|---|---:|---|---:|---:|
| pure 2 | 1/25 | 16×16; 5 | 86272 / 86272 | 1.0584805746888417 / 85.4647741717497 | 27.433973896416838 | 3.8494674401226416 |
| 2−49/500·6 | 1/40 | 16×16; 5 | 86272 / 86272 | 1.338413094495665 / 91.39674546737095 | 30.357052538104288 | 3.84977878215715 |
| pure 2 | 1/25 | 48×32; 6 | 517632 / 517632 | 1.063738586760843 / 87.34557220897071 | 27.4668645785493 | 3.8494691701145007 |
| 2−49/500·6 | 1/32 | 48×32; 6 | 517632 / 517632 | .8008948011904863 / 90.85678208557759 | 29.07464727716121 | 3.849655574188038 |

All four had zero undecided boxes and required no extra adaptive depth. The fine lower \(Q\) values were .8804832069291743 and .8578790345405412. The cover includes every amplitude in each interval. Reflection in \(x\), the sign symmetry of \(\sin2\theta\), and the quarter-turn equivalence of \(e\) and \(-e\) cover all material points and both amplitude signs. Square-root enclosures are checked by outward squaring.

## 6. From the support inequalities to global normal injectivity

The horizontal support expression is positive away from the poles, with a strictly positive regularized limit. At either pole \(N_z(F_z-\tau N_z)>0\), because the lower heights exceed \(\tau\). Uniform continuity gives the same vertical inequality in fixed cap neighborhoods. Compactness away from those caps then permits one sufficiently small fixed \(\delta>0\) such that
\[
N\cdot Q_*(F-\tau N)>0,\qquad Q_*=\operatorname{diag}(1,1,\delta)
\]
for every amplitude in the certified family. The horizontal inequality is nonnegative in the caps, and its positive lower bound away from them dominates any bounded vertical cost. No numerical choice of \(\delta\) is required.

Since \(\tau(129/100)=.99588<1\), every signed normal offset \(F_t=F+tN\), \(|t|\leq\tau\), is regular. The support inequality gives \(N\cdot Q_*F_t>0\). Every orbit of the positive linear flow \(e^{uQ_*}\) meets the unit sphere exactly once. Orbit projection restricted to \(F_t(S^2)\) is a local diffeomorphism by this transversality. Compactness makes it a covering of \(S^2\), hence a diffeomorphism. Thus each offset meets every orbit once.

At a fixed orbit, differentiating \(F_t(p_t)=e^{u(t)Q_*}v\) and taking its normal component gives
\(u'(t)=1/[N\cdot Q_*F_t]>0\).
Consequently different offsets are disjoint. This proves injectivity of the entire normal map, not just of each offset separately. Every point within distance \(\tau\) has a nearest footpoint on the compact surface and lies on its normal segment. That footpoint is unique. Hence reach is at least \(\tau=.772\), uniformly through the complete amplitude movie. The original R1484 bound \(D_0<7.72\) is the required initial-diameter comparison.

## 7. Actual finite returns and remaining gap

All original three resolutions \((N,Q,N_{\rm int})=(40,48,48),(80,96,80),(128,144,128)\), with modal order 72, both fixed mode choices, and amplitudes .008,.02,.04,.08,.16,.25 completed in run **48303706385**, job **148302443364**. The mixed .25 chart naturally failed its invertibility test at each resolution; those failures are retained.

At the finest grid, pure/mixed .04 operator errors were .0001039200135719412 and .00010775517069947088. Their sampled curvature times cloud diameter were 9.35169252675795 and 9.945852833832772. For mixed .16 the operator error was .0017247835970863616 and the sampled product 29.66524819954912. The implementation's maximum rank-one identity residual was \(8.711894053381464\cdot10^{-13}\). A cloud radius is not a continuous diameter upper bound, and none of these finite diagnostics certifies macroscopic amplitude or a fixed metric.

Complete pure-source/proof/terminal-return object **56cd06f6ff9a8c4eac52ce9544ed799f6a5eaf40**, **44823 bytes**, contains all 36 original cases, all original and corrected tube returns, explicit positions, the phase-capable evaluator and complete kernels. The corrected tube source is also in **2179d54bee5fb6bcd2333dc33f7dd4415f0ba868**, 12955 bytes. The native job materializes its complete source dependencies **fba218aeb7af2c2b1d28b38367624b38d7e7ce79**, **e519aaaf847ee3099ad68b170481c28d5b737b99**, and **7a28f3294e371fb2619b0bf3d475407f351740d1**, verifies their whole Git identities, and runs `node --max-old-space-size=6750 r1489_native_guarded_tube_input.js` on the original artifact.

The root session read the complete new proofs, all new kernels and the full native logs, and independently checked the polar cancellations and the global normal-flow argument. The same-input fixed-g correction, displacement \(\geq.2D_0\), positive image quotient and actual \(10^{-11}\) refinement remain unpaid.
