# R1018. The locked outer taper forces a terminal Gram defect in the finite R1005 shoulder

Consider the Run124 right-hand upper arm on either axial side, at its macro endpoint t=.9 (tau=1). In the real finite-position model of R1005, suppose its four fixed-guide endpoint corrections have magnitude at most 1e-10 as in R1011. There is a physical material point on this arm where

    g_actual,SS / g_original,SS - 1 > .24.

This holds for every value of every current fitted shoulder coefficient. The computation below uses the actual integrated finite positions and their derivatives. It uses an interval with radial blend W identically zero, hence no assumption about the nonzero-phase cap interpolator, its 42-step material inverse or its numerical derivatives. It excludes even tolerance 1e-6 in this specified locked interpolation class. It is not a nonexistence theorem for all possible surfaces with the R945 initial metric and end data.

## 1. A material point inside the locked open interval

Use the increasing material direction on the right half of upper angular block 0, writing s=S-SE. The fixed angular position is P_f(s), its analytic angle theta(s), unit tangent T=(cos theta,sin theta) and N'=kT for its actual inward normal label N. Choose the unique s* in the far arm where the actual finite abscissa equals

    X_* = 12.755 - .015/2 = 12.7475.

The upper fixed half-arm has abscissa below 12.651 at mark 12.65: the analytic unit-arclength integral starts at abscissa zero and the R1012 position error on that arm is below 4e-10. Its terminal abscissa exceeds 12.80 minus that error by R940. Throughout this last part theta is in [0,1.385], and R1011 gives P'_{f,x} >= cos(1.385)-5.37e-10 > .184. Thus the crossing exists and is unique, and s*>12.65. This local coordinate is a definition of the witness for the actual finite initial guide. It is not a supposed maximizing mesh station. The original independent target at this point is H^2 in the S direction, H=1+k d(u), where d is the analytic prescribed radial depth. Here 0<=k<=1/1.10.

The code's outer weight O is the stopped step S5((12.755-P_fx)/.015). The central near weight is one throughout this interval, so its slowing weight chi is O. At this mark O=1/2 and

    23.0 < |O'| = (15/8) P'_{f,x}/.015 <126.

Indeed cos(1.385)>.1841, by the elementary sine bound at pi/2-1.385. The free Cartesian collar contains S5((12.740-|P_fx|)/.16), equal to zero on an OPEN neighborhood of X_*. Accordingly every correction there and both its spatial derivatives are zero for arbitrary coefficients, including unbounded ones. All three wave windows are supported near the signed original S below 6, also disjoint from this mark. The right end chamber has zero rigid translation.

Put u=U1+.054, where U1 is the true end of the first rising radial turn. This is strictly below the switch-on point U1+.055 of W and above the end U1+.045 of the slowing-clock transition. Put phi for the original stopped radial clock. The integral of the stopped S5 over a whole normalized unit interval is 1/2. Hence

    q = u-phi(u) = (1-.0005)(.054-.010-.035/2) = .02648675,
    v = u-O q,                 v_S = -q O'.

In particular both u and v are in the beginning of the second radial turn. Throughout [v,u] the true p' is cos(alpha)>=cos(.34)>.942, and |d'|<=sin(.34)<.34. On this part the radial endpoint correction has not yet started. The wider bounds from R1011 suffice: p'_f>.94, |d'_f|<.341 and |d_f(u)-d(u)|<1.024e-10. Since u<.409, 0<=d(u)<=u sin(.34)<.14, and

    1 <= H < 1+.14/1.10 < 1.128.

## 2. Differentiate both parts of the actual Cartesian position

On this outer mark the analytic marked moving angle and its normal are exactly the original ones. The moving pulses and both true angle actuators ended before 12.65. Denote by D_P(s) the moving finite angular *position*, including its central translation, minus P_f(s). Do not set this to zero just because the marked angles are now equal. In Run124 the two primitive knot lists can differ. Both end at the identical registered right position, and their position-correction windows have ended. Beyond s* both velocity interpolants approximate the same true angular velocity with error at most 3e-13 each, by R1005 on each one's true physical partition. Subdivision at extra true marks does not worsen that bound. The suffix has length less than SE<14. Integration from the identical endpoint gives

    |D_P'| <= 6e-13,                   |D_P| < 8.4e-12.

In particular there is no dependency on an uncontrolled positive-phase endpoint correction norm: the derivative is estimated past its support and the position is counted backwards from the common end.

On the open region just selected the actual shoulder is a blend of the rigid reference and the unswitched axial upper-extension P. Its Cartesian planar component and its axial coordinate, after an irrelevant constant translation, are exactly

    X_planar = P_f + d_f(u) N + O [D_P + (d_f(v)-d_f(u))N],
    Y = sigma [B+p_f(u)+O(p_f(v)-p_f(u))].

This follows directly from Finite.references: W=0, chi=O, no wave gate, no correction from the later free collar. It applies also for the lower axial sign sigma=-1 on this same upper angular arm. Differentiate holding the original physical u fixed. Then

    |Y_S|
     = |O'| |p_f(v)-p_f(u) - O q p'_f(v)|
     >= |O'| [ .94 (u-v) + O q*.94 ]
     > 23*.94*.02648675 > .57.

Both summands are negative before taking the absolute value. A derivative that holds v fixed would lose half this lower bound. On the plane take the component along the original T at s*. Orthogonality T dot N=0 removes the derivative of d_f(v) itself from this component, while N'=kT contributes. Thus

    T dot (X_planar)_S
      = T dot P'_f + k d_f(u) + O' T dot D_P
        + O (T dot D_P' + k[d_f(v)-d_f(u)]) >= H-.0022.

For the last bound use |P'_f-T|<5.37e-10, the bound for d_f-d, 126(8.4e-12), half of 6e-13, and half of (1/1.10)*.341*q/2. Their sum is below .0022. These are genuine components of the actual *same* six-jet. The axial and T directions are perpendicular. Consequently

    |F_S|² - H² >= (H-.0022)²+.57²-H²
                       > .57²-2(1.128)(.0022) > .319,
    (|F_S|²-H²)/H² > .319/(1.128²) > .24.

The direction partial_S/H is a unit material direction for the independently prescribed initial metric. Hence the relative Gram operator has norm greater than .24. Even comparing to the actual retained initial position, the relative Gram discrepancy is bounded below by (1+.24)/(1+3.2e-7)-1, using R1005's same-label upper Gram bound. The obstruction uses no independent numerical integration of a different position in place of its derivative.

## 3. Numerical and design scopes

The strict proof is for the shared real Hermite finite model, not a claim of outward rounding of every stored array in a floating execution. The construction has a large quantitative margin. For an actual coefficient field the same proof can be repeated from enclosures of its far-arm velocity/suffix displacement and radial derivative; the immutable zero-phase parameter reports in Run124 identify the complete discrete primitives. As separate finite numerical evidence, the original 19-phase doubled audits gave whole maximum Gram defects 62.76347,70.81947,61.63509,40.87054 respectively for the standard-forward, standard-reverse, enriched-forward, enriched-reverse continuations. These are the ordinary maxima at their measured original grid points. None of these four scalars by itself identifies the material point proved above. Different continuations also had different small last-bit parameter readouts at zero and are not byte-identical replicas.

There is a direct way to remove this particular obstruction while retaining the already paid islands. Separate the wide material taper of the radial clock from the narrow rigid-end switch. Make the slowing equal to one on the true required S intervals and taper it to EXACT zero by the end of I2, well before P_fx reaches 12.740. Keep v=u near this actual end collar. With the R1014 fixed-increment arm the angular displacement also vanishes exactly there, since the right endpoint is registered and every increment is finished; thus on the witness neighborhood W=0 the actual field agrees with its own fixed initial position. Both boundary two-jets, the moving waist and the true island prefix can still be retained. This removes this explicit locked lower bound; it does not pay the remaining full metric, thickness or any incompatible fixed island-to-cap chord. In particular Run124's independently measured positive discrepancy on a different diagonal material route is addressed below by a different two-endpoint argument.

Scope identifiers. R1005 Git b19aec940ad579e4a521b559b2dfe86681b184a4; R1011 Git 87674f003a44b19116e2bade7adf656db37d9282; R1012 Git a0c6239da42804e9cced0fc10eb24a63724e0013; R1014 Git 509e273e2a74ec7395b2df8977b7c3be9fee10d6. The numerical observations use Run124 46296788551/1, source 085765f8d77792314f3c1d2e22876f8ebf14bb7e; its standard-reverse primary was 39392 bytes, SHA256 fe14ff20211fac8f585f5daecd30f7c5ee03da62e03f275e4aa272b33b8d00c6, Git 226cc2153b32b5309759a14657f949f257a249ba. Original Runs118 and124 are unaffected.


## A different obstruction with both endpoints fixed, unaffected by changing the taper

Use the actual standard-reverse level-0 doubled observation on the negative axial shoulder, physical terminal time \(t=.9\) (\(\tau=1\)). In the primary above, use \(\texttt{/scientific_documents/physical_return}\), decode its own \(\texttt{level_columns}\), \(\texttt{finite_columns}\), \(\texttt{phase_lists}\) and the \(\texttt{levels}\) row for routes/doubled. The winning address for \(\texttt{island_diagonal_excess}\) has angular direction zero and
\[
 S_0=8.2193978,\quad u_0=u_1=.3537,\qquad S_1=10.40195140625,\quad u_1^{\rm end}=L.
\]
The stored Cartesian chord is \(7.289365169148436\). The stored composite-Gauss material length is \(7.049965438014588\). Their difference is \(0.23939973113384738\). These two figures identify this one finite pair. The following upper bound on the original analytic material length does not use the quadrature sum. The subsequent lower bound on the prescribed analytical chord does not use the numerical cap interpolation or the observed norm.

Both marks lie on the first (upper) angular chart, with signed angular coordinate \(S-S_E<0\), \(S_E=13.3144978\). Their absolute arm coordinates are \(s_0=5.0951000=A_0+.2951\) and \(s_1=2.91254639375\). At the first address the upper elliptic component is taken on its closed edge; equivalently take limits from its open interior. Its translation and radial profile through \(u_1\) are prescribed. In the executable, \(O=\mathrm{near}=1\), \(v=u\), \(W=0\), the wave radial gate vanishes, and the upper crest times the radial prefix equals one. Thus the free-word multiplier vanishes there. At the second address the cap blend is one, its angular outer multiplier is one, the wave gate vanishes, and every free radial word is exactly zero on the final flat lip. Consequently both positions are prescribed for every shoulder solution, independently of all fit coefficients. The same endpoint argument can use open neighboring marks on the protected component and a continuous limit. An infinitesimal change from decimal/binary representation of a boundary label has no role in this exact argument.

**Material upper bound.** Use \(S=S_0+m(u-u_1)\), \(m=(S_1-S_0)/(L-u_1)\). The exact path length in \(g_*\) is
\[
 \int_{u_1}^L \sqrt{1+m^2 H(S,u)^2}\,du .
\]
The radial clocks give \(6.69<L-u_1<6.695\), \(.325<m<.327\). Over the angular interval of width .2951 running from \(s_0\) down to \(A_0\), the radial distance is \(<.909\). Here \(d<.121\) by the first two turns and the shallow clock (\(d(u_2)<.1195\)), and \(|k|\le1/1.18\), so \(H<1.103\). On the rest of the path the arm traverses only the original \(10^{-6} S_5\) slow angle, hence \(|k|<4.0\,10^{-7}\), \(d<1.134\), \(H<1.000001\). Positivity is part of R945. The sum is bounded above by
\[
  .909\sqrt{1+(.327\cdot1.103)^2}+(6.695-.909)\sqrt{1+(.327\cdot1.000001)^2}<7.07 .
\]
This is an upper bound on an explicitly admissible path and hence on the original intrinsic distance. For any map with relative Gram operator at most \(10^{-6}\) its endpoint distance is less than \(7.07\sqrt{1+10^{-6}}\).

**Height of the first prescribed endpoint.** Write \(d=\mathrm{shift}_x/2,\ b=b_z,\ \beta=.02\). R940's two spherical transports and R945's unchanged central angular integrations give \(3.71<d<3.75,\ .199d<b<.201d\). The tilt solve has \(d_\parallel=d\cos\beta+b\sin\beta>3.70\). Its increasing horizontal loss at \(\mu=.97\) is at most
\[
  4(1.05)\left[1.18-\frac{\sin(1.1446)}{.97}\right]
       +(.004+4.50)[1-\cos(1.1446)]<3.68 .
\]
Here the two softened ramps are counted with their true overhead, using the arclength measure \(1.05\,d\theta+\) positive mass .001 on a single turn. Thus \(.97<\mu\le1\), and \(0<h=(-d\sin\beta+b\cos\beta)/(2\sin(\mu\,1.18))<.375\). The first pulse is entirely before \(s_0\). Its \(2.25-h\) plateau exceeds 1.875. Its integrated sine contribution before composition with the slow angle is bounded below by
\[
 2(1.05)\frac{1-\cos(.97\cdot1.18)}{.97}
           +1.875\sin(.97\cdot1.18)>2.974 .
\]
Indeed sine is increasing on these angle ranges, and the smoothed ramp overhead has the same sign. The actual added sine is \(\cos\theta_0\sin(\mu w)-\sin\theta_0(1-\cos(\mu w))\). The pulse occurs within \(.02\le\theta_0\le.020001\). The second term costs less than \(.02001\,(4.731)(1-\cos 1.18)<.059\); using 4.732 instead gives the same bound. The original sine through this mark adds more than \((s_0-.068)\sin(.02)>.100\), including the initial increasing portion of the S. The remaining pulses and the two late moment controls are zero on this prefix. Reflection to the left preserves height. After the inward radial offset, whose size satisfies \(d(u_1)\le1.04(1-\cos .34)+.0001\sin .34<.060\), the first endpoint has
\[
 Z_{\rm island}>3.05+.199(3.71)+.100+.9997(2.974)-.059-.060>6.74 .
\]

**Height and axial position of the true cap endpoint.** At \(s_1\) the original angular graph uses only its short central turn and original slow arm. Before subtracting its inward radius its height lies between 3.05 and \(3.05+s_1\sin(.020002)\). Hence the true initial disk input at \(u=L\) satisfies
\[
 |X|<2.937,\quad X<-2.90,\qquad 1.916<Z<1.980,\quad |Z-2|<.085 .
\]
For example \(X=-\int_0^{s_1}\cos\theta_0\,ds-d_L\sin\theta_0(s_1)\), \(Z=3.05+\int_0^{s_1}\sin\theta_0\,ds-d_L\cos\theta_0(s_1)\). The actual cap foot \(S+(Z-2)\eta(S)=X\) has \(|S-X|<.018\), because \(|\eta|<.201\) on this pair. It lies on the final reflected piece of the left pair with \(q=-S-2.4\) strictly between zero and .556, in its first rising turn. The same bracket is exactly the one searched by the finite implementation, with the additional \(10^{-5}\) slack; 42 bisections give final half-width at most \((.201|Z-2|+10^{-5})2^{-42}\) for its own polynomial foot if the bracketed root is unique. This last statement concerns inversion of the stored polynomial, not accuracy of its interpolation of the caps.

There the directrix has position \((-a e_x+2d e_x)+\mathrm{dp}+R\gamma(q)\). In particular the axial (\(y\)) entry is \(\gamma_y(q)\): the pair translation has exactly zero axial entry. The transported tangent \(T(0)=e_x\) has \(|dT/dq|\le |\partial_r n|\,r'(q)<.97\): R940 gives \(|\delta(n_r/\tau)|<.205\,2^{-16}\), the reference rate has norm one at \(\tau=1\), and \(r'\le\cos(\arctan(.2))/1.04\). Consequently \(|\gamma_y(q)|<.97(.556)^2/2<.151\). In the constant-azimuth cap \(D+\eta T\) is its fixed ruling vector with zero axial entry. R940's \(|\delta T|<1.2\,2^{-16}\), \(|\delta\eta|<2.1\,2^{-16}\), \(|\delta n|<.016\,2^{-16}\) and \(D=n\times T\) show the change in this entry is \(<4\,2^{-16}\). Its contribution after multiplication by \(|Z-2|<.085\) is \(<.001\). Under the pair reflection the same bounds hold. Thus the signed axial separation between the negative cap and its matching negative island is larger than \(6.453-.3537-.151-.001>5.947\). The initial height \(B\) cancels. By R940's whole true cap transverse displacement estimate (the baseline monotone displacement between zero and \(b\), with excess \(<.003\)), the cap's world \(Z\) is \(<1.980+.201(3.75)+.003<2.737\). Therefore the height separation exceeds 4.003. The longitudinal component need not be estimated:
\[
 \left|F_{\rm cap}-F_{\rm island}\right|
   >\sqrt{5.947^2+4.003^2}>7.15 .
\]
The decimal bounds above may all be checked by the alternating sine and cosine series on \([0,1.18]\), through degrees 9 and 10 with their next-term bounds. They involve the same upper-left angular graph, negative axial shoulder, cap reflection and terminal phase throughout.

Together with the independent \(7.07\) upper bound this forces \(\sup\|g_*^{-1/2}(g-g_*)g_*^{-1/2}\|>(7.15/7.07)^2-1>.022\) on **any** completion retaining these particular prescribed R945 endpoints and initial metric, even when all intermediate bending fields and cutoffs are changed. This rules out tolerance \(10^{-6}\) in this input with room for simultaneous endpoint perturbations of total norm below .079. This conclusion is independent of the separate, more local narrow-taper obstruction.

For the realized Run124 data there is a second, stronger statement with its own scope. The reported Euclidean norm is evaluated by subtraction, a three-component sum of squares and square root on the actual returned binary64 Cartesian endpoint values; the world coordinates are bounded on this pair. Elementary rounding of these last operations with ordinary finite inputs changes the norm by far less than \(10^{-10}\). Thus the observed pair of stored points has chord \(>7.2893\) against the same original analytic length \(<7.07\). This uses the realized stored endpoint evaluations. It is not a uniform bound on all DOP853 trajectories, all cap-table coefficients under rounding or all alternate physical rediscretizations. An exact-real proof for the prescribed cap and island was supplied above separately. Neither the finite quadrature number nor the local bisection-width estimate is used as an error bound for a different cap. An admissible new positive-phase design must change at least one of these two physical endpoint motions, their material labels, or the actual initial intrinsic lengths; a broader angular taper and a larger shoulder space alone cannot suffice.
