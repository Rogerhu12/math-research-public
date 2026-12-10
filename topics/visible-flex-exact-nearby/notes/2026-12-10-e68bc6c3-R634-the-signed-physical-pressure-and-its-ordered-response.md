# The physical zero-order pressure in every original optical channel

Fix the R607 material metric and scalar field. In the type-fixed negative-band equation write the physical zero-order potential as
\[
 V_A=-2qW^{-3/2}+3w^2F W^{-5/2},\qquad q=-w^2K,\quad z=\sqrt q .
\]
The original unsheared equations, their two true turns and their physical conormal convention are used throughout. The reflected actual space inherits the following bounds by isometric restriction. They first hold on the larger space containing both temporal signs and both signed angular groups, with each of the two temporal means counted once.

* The complete signed first insertion of \(-V_A\), with its exterior Wronskian half weights restored, is bounded below by \(0.00004420 I\). Its restriction to orders \(|j|\ge355\) is bounded below by \(0.101599 I\), and to \(|j|\ge65536\) by \(0.119162 I\).
* On the full material-time Galerkin evolution retaining \(|j|\ge L\), Table 1 gives the lower bound for the negative relative Cayley form when the physical pressure is turned on from zero to \(V_A\). Both evolutions use the same actual principal coefficients, free dictionary, root changes and full pure third-derivative term. The resulting estimate includes every intermediate order admitted by this compression.
* At the actual field itself, Table 2 gives the negative logarithmic derivative under this pressure scaling on high external data, including **all** intermediate orders down to the two temporal means. Its proof uses a single genuine physical-root estimate and the complete unconstrained evolution. No sign or inversion condition on an unprojected relative Cayley denominator is used here.

The parameter multiplying \(V_A\) is an auxiliary comparison at fixed field and metric. The three original control columns, polar boundary operators, gauges, phase and the exterior Schur inverse have their original definitions. Converting this signed component into the complete finite boundary inverse requires the complementary endpoint operator and its two mixed arms. The finite dimension established previously remains 61,386.

## Pressure and angular normalization

Use \(X=3\theta\) of period \(2\pi\) with normalized circle measure. If \(Y\) is physical height and \(H\) is its optical counterpart, then
\[
 H=\sqrt{m}\,Y,\quad m=z/(wW),\quad
 Q=w(-C)/\sqrt W,\quad ds\,dx=zQr_+r_-\,d\tau\,dX .
\]
At root-normalized optical height, the signed quadratic density \(-V_A |Y|^2d\tau\,dX\) consequently has curvature part
\[
       {2\over(-C)r_+r_-}\ |H(s,x)|^2 ds\,dx .                    \tag{1}
\]
This agrees independently with the pressure conversion \(r_+r_-\,\delta U=(a/q)\delta V,\ a=W^{3/2}/(-C)\). In particular no angular derivative or flat-time endpoint slope remains in (1). The true inequalities \(-C<7.526\) and \(r_\pm<1.216867\) give the uniform lower coefficient \(c=2/(7.526\,1.216867^2)>.1794649\). The Gauss-residual part may have either sign. Its positive majorant in physical time for an optical height test is \(3w^3|F|/(zW^{3/2})\,|H|^2\,d\tau\,dX\). [Physical canonical impulse and pressure conversion](2026-12-10-e68bc6c3-R634-the-full-physical-pressure-perturbation-and-its-boundary-schur-form.md) · [Actual material-time dictionary](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md)

In the coefficient space put \(D=\operatorname{diag}(W_j)\), using the positive R630 Wronskians (in particular \(W_0=1/S\)); \(W\) without a subscript denotes the physical scalar. For data \(v=(v_{j,\rho})\) with the two exterior \(D^{1/2}\) factors restored, the free height is
\[
 {\cal H}(s,x)v=\sum_{j,\rho} v_{j,\rho}e^{ijx+i\rho |3j|s}a_{j,\rho}(s).
\]
The exact finite strip is \(0<s<S=(1114-3\sqrt3)\pi/(3\cdot1693)\). A sum on each material leaf, including varying \(s=f(\tau,x)\), has four-group norm at most \(2B\) in \(dx/(2\pi)\), where \(B=1.433928\) is valid for all orders, \(B=1.260\) when \(|j|\ge355\). The individual Abel estimate applies to each sign group; Cauchy–Schwarz over the four disjoint input groups gives \(2B\). Also \(dx/dX=Q(r_++r_-)/2\), \(Q^{-1}<1.977,\ r_\pm>.7369748\). [True Euler amplitudes and leaf synthesis](2026-12-09-e68bc6c3-R617-equal-foot-jost-dictionary.md) · [Mean and original Wronskians](../results/R630-a-two-temporal-buffer-for-the-complete-physical-negative-wave.md)

## Both temporal columns on the same horizontal interval

For \(L\ge1\), use the subinterval \(\Omega s\in[\pi/d,\pi-\pi/d]\), \(\Omega=\pi/S<4.59\), \(\Delta=S(1-2/d)\). On a given spatial frequency the two plane columns have minimum integrated Gram eigenvalue \(\Delta-|\sin(3|j|\Delta)|/(3|j|)\). The full circle integral of the squared height sums these two-column forms over \(j\). Both true amplitude errors are bounded by \(e_L=.157/[(1+3L/4.59)\sin(\pi/d)]\) on the entire interval. Thus a common lower bound for the true curvature form on this group is
\[
 m_L=c\big(\sqrt{\Delta-h_L}-\sqrt{2\Delta}\,e_L\big)^2,\qquad
 h_L=(3L)^{-1}.
 \tag{2}
\]
This formula is used only after verifying that the expression being squared is positive. At \(L=1,d=4\) instead take \(h_1=\max\{\sin(3\Delta)/3,1/6\}\), separating exactly \(|j|=1\). For \(L=355\) take \(d=12\), and for \(L=65536\) take \(d=64\). The Gram of the curvature term can have angular off-diagonals. Its pointwise lower bound (1), followed by horizontal Parseval, gives **one common diagonal-order majorant from below** on all the listed spaces and on the direct sum of mean and nonmean when their test intervals differ: integrate the positive constant (1) on the whole cylinder, use Parseval there, then discard time outside the chosen interval separately for each Fourier order. This order of operations preserves all interference in the original form.

The mean heights are \(a(s),\overline{a(s)}\). In the positive-carrier convention,
\[
 a(s)= {\bf E}\left[{2\over 1+v+i(1-v)\cot(\Omega s)}\right]^{1/6},
 \qquad v\sim{\rm Beta}(1/6,5/6).
\]
On \(\Omega s\in[\pi/6,\pi/4]\) the magnitude inside this power is at least one: the squared denominator is convex in \(v\in[0,1]\) and its values at both endpoints are at most four. The arguments of all integrands lie between \(-\pi/12\) and zero. Markov's inequality and \({\bf E}v=1/6\) give \(\Pr(v\le1/2)\ge2/3\). On this subevent the absolute argument before applying the power is at least \(\arctan(1/3)>.321\). Hence on the whole chosen interval \(-\Im a>.035,\ \Re a>\cos(\pi/12)>.96\). On its reflected northern interval \(a(S-s)=\overline{a(s)}\). Pairing the two integrals cancels the cross term between the symmetric and antisymmetric combinations of the two original coefficients. Since their total interval length is \(S/6\), the mean curvature lower bound is \(m_0=cS(.035)^2/3>.0000502598\). This uses both distinct Frobenius solutions at \(j=0\).

## The measured perturbation and its cross terms

The accompanying reader intersects the original 4119 material coefficient rows, the 12877 negative Gauss rows and the 3483 true optical-clock cells. It reads 13403 disjoint intersections spanning the full two-turn interval, enlarged to the stored endpoint brackets. On each interval it takes the smaller of the original complete material \(F\) envelope and the negative Gauss difference plus the separate \(1.8850001\,10^{-9}\) reference term. It uses each original \(W\) lower bound intersected with the global .6299 and each original \(w\) upper bound intersected with 1.726. A positive clock \(q_{\rm lo}\) gives \(\Delta t/\sqrt{q_{\rm lo}}\). Where an intersection lies inside either .0008 turning collar the independent positive bound \(2\sqrt{\Delta t/\mu_e}\) is also valid, using \(\mu_S=20.35,\ \mu_N=2.1964\). The latter estimate integrates the one-sided square-root singularity for any allowed root inside or beyond that interval. The tester rejects any uncovered zero. The nonnegative sums have a relative rounding reserve \(10^{-7}\) beyond the 13403 positive binary64 products and sums; time differences of nearby stored endpoints are exact by Sterbenz's lemma.

The original geometry member has SHA256 fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec, the original compressed negative-tape member after reading the ZIP has SHA256 2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a, and the clock has SHA256 c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599. The measured outputs satisfy
\[
 \int\sup_X {3w^3|F|\over W^{3/2}z}\,d\tau <2.273284\,10^{-6},\qquad
 \int\sup_X {2 z w\over\sqrt W}\,d\tau <1.486825.                  \tag{3}
\]
With the leaf bounds above, the Gauss term in absolute value has full four-group form cost \(g<.0000501560\). On the pure two-dimensional mean subspace the pointwise height map costs at most \(\sqrt2(41/36)\), independently of \(X\). This gives \(g_0<.00000589721\). Its mean/nonmean mixed arm costs at most \(\sqrt{g_0g}\) by applying Cauchy–Schwarz with the **same positive density** for the absolute Gauss error. The curvature lower form dominates \(m_0 I\oplus m_1 I\). The two scalar diagonals \(m_0-g_0-.00004420\) and \(m_1-g-.00004420\) are positive, and their product exceeds \(g_0g\), proving the first full bound. The high-only prices follow from (2) minus \(g\). The second integral in (3), with \(B=1.260\), gives a high-block **absolute leaf-mass** \(b<25.331\) for the curvature part. With \(B=1.433928\) the full-space absolute leaf mass of curvature plus Gauss is below 33. These time integrals of pointwise operator norms can also be used on inputs depending on time.

## Full ordered high-space pressure difference

Fix an angular projection \(P\) supported on \(|j|\ge L\ge355\), with both temporal signs, and let \(U_\lambda(t,s)\) be its interaction evolution. Start at the southern root. Vary only the physical potential from zero to \(V_A\) by multiplication by \(\lambda\in[0,1]\). For each \(\lambda\), use the exact material principal coefficients and the full geometric and pure parts in their original unsheared variables. In R630's convention \(G_\lambda=i\Sigma D^{-1/2}M_\lambda D^{-1/2}\), and \(M_\lambda'\) is the signed insertion of \(V_A\), whose negative is being estimated. Reversing the global temporal orientation reverses the corresponding generator convention together with the logarithmic sign below. The actual complete \(M_1\) has mass below \(4(1.260)^2(2761.377)<17536\), including every original sleeve. The whole path \(M_\lambda\) therefore admits a nonnegative common time envelope of mass below \(17536+b+g<17562\). [Complete material-time mass](2026-12-08-e68bc6c3-R617-real-potential-mass.md)

Let \(d=17562/(6L)\), and put \(v(t)=D^{-1/2}U_\lambda(t,t_S) D^{1/2}v_S\). Its transformed generator is \(i\Sigma D^{-1}M_\lambda\), so the cumulative envelope for this equation and for its reversal has mass at most \(d\). Choose a material time splitting the common envelope in half. With \(v_0\) the coefficient there and \(h=\exp(d/2)\), one has \(\|v(t)-v_0\|\le(h-1)\|v_0\|\), \(\|v_S\|\le h\|v_0\|\), \(\|v(t)\|\le h\|v_0\|\). The positive curvature space-time operator on the error \(v(t)-v_0\) has norm at most \(\sqrt b(h-1)\|v_0\|\) by its leaf mass. On the frozen input the positive curvature lower norm is at least \(\sqrt{m_L}\|v_0\|\) from (2). Charge the Gauss cost \(gh^2\|v_0\|^2\) independently. The resulting negative logarithmic derivative, weighted on both ends, satisfies
\[
 -D^{1/2}[-i\Sigma U_\lambda(T)^{-1}\partial_\lambda U_\lambda(T)]D^{1/2}
 \ \ge d_L I,\qquad
 d_L={(\sqrt{m_L}-\sqrt b(h-1))^2-gh^2\over h^2}.                 \tag{4}
\]
The numerator and the difference before squaring are both checked positive where asserted. The variation identity follows by Duhamel and \(U_\lambda^*\Sigma U_\lambda=\Sigma\), yielding the time integral of \(U_\lambda^*D^{-1/2}M_\lambda'D^{-1/2}U_\lambda\). The actual high evolution includes the full geometry, its ordering relative to pressure, and all admissible angular and temporal transitions.

For \(K_\lambda=U_0(T)^{-1}U_\lambda(T)\), the two \(D^{\pm1/2}\) similarities and the ordinary norm all give \(\|K_\lambda-I\|\le r=(b+g)e^{2d}/(6L)\) in the respective space, by Duhamel in \(\lambda\). For the reverse similarity the transformed generator is \(i\Sigma M_\lambda D^{-1}\); the same mass bound applies. The ordinary norm uses the two \(D^{-1/2}\) factors. Define \(C_\lambda=-2i\Sigma(K_\lambda-I)(K_\lambda+I)^{-1}\). The checker has \(r<1\); all three denominators exist. Differentiation and \(\Sigma\)-unitarity give exactly
\[
 (K_\lambda+I)^*\,\partial_\lambda C_\lambda\,(K_\lambda+I)
       =4[-i\Sigma K_\lambda^{-1}\partial_\lambda K_\lambda].
\]
Since \(K_0=I,\ K_\lambda^{-1}\partial_\lambda K_\lambda=U_\lambda^{-1}\partial_\lambda U_\lambda\), (4) integrates to \(-D^{1/2} C_1D^{1/2}\ge d_L(1+r/2)^{-2}I\). Bounded initial finite vectors and uniform square-root weighted form bounds give the extension to the full retained space. The rational checker takes \(d=24\) as the interval denominator in (2) for \(24576\le L<65536\) and 64 for the other rows. It evaluates the exponential with a twelve-term positive Taylor sum plus a geometric upper remainder.

| Table 1. Least retained order \(L\) | Lower bound on the full ordered negative relative Cayley form |
|---:|---:|
|24576|.0005988|
|27500|.0032684|
|32768|.0102218|
|40000|.0203939|
|65536|.0512483|
|131072|.0814990|
|524288|.1090555|
|2097152|.1166105|

## All intermediate orders at the original field

Here \(U(t,s)\) is the complete R607 evolution at \(\lambda=1\), with both means and untruncated material-time history. Put \(P=P_L,\ Q=I-P,\ E=1_{|j|\ge J}\), and let \(V_P\) be the corresponding Galerkin evolution. The one-root estimate of the [variable physical return](2026-12-10-e68bc6c3-R634-variable-physical-low-return.md) bounds \(\|D^{1/2}E U(t_S,t)Q\|\le B(J,L)\) for **every** material time \(t\), where
\[
 B(J,L)=10^{19}[100(1+J)+4\,10^6\sqrt{1+J}]\,e^{-.000135J}
 (1.24/7)e^{.00056(L-1)}[2/.63+(2/3)(1+\log L)]^{1/2}.
\]
Taking the adjoint with \(\Sigma\) gives the same upper bound for \(Q U(t,t_S) ED^{1/2}\). For \(v(t)=D^{-1/2}U(t,t_S)ED^{1/2}\), \(\widehat v(t)=D^{-1/2}V_P(t,t_S)ED^{1/2}\), integrate the exact equation for the \(P\) component. Its common initial condition cancels. The forcing is \(PGQ\,Q U(t,t_S)ED^{1/2}\). The low component uses \(W_0>.63\) and all other low weights as well. The original full \(\int\|M\|<34000\) and its high compression below 17536 consequently give
\[
 \sup_t\|v(t)-\widehat v(t)\|
 \le e_{JL}:={B(J,L)\over\sqrt{.63}}
       [\,1+e^{17536/(6L)}34000/(6L)\,].
\]
Every low excursion contributes through the full \(U\) in that forcing. Polarization of the tested pressure form costs at most \(33e_{JL}(2e^{17536/(6L)}+e_{JL})\) by (3). Deduct this from (4) (the checker conservatively starts with the smaller finite-\(\lambda\) Table 1 lower bound). This proves Table 2 on external high inputs for the true full derivative at the original field, with all intervening low returns. The physical cap graphs and the original border readouts act separately at the two ends. A fixed congruence transports a signed lower bound with the minimum singular value of the relevant incident map, so a one-sided cap norm alone supplies no uniform lower bound for the resulting full boundary Schur.

| Table 2. External order \(J\) | Auxiliary \(L\) | Full field negative logarithmic derivative above |
|---:|---:|---:|
|700000|32768|.0084007|
|900000|65536|.0512480|
|1048576|65536|.0512483|
|2097152|131072|.0814990|

The degree of the original matching matrix, the actual full exterior inverse, and the two eliminated noncoordinate directions are unchanged by this computation. In particular, Table 2 concerns an actual-field first **parameter** derivative with the whole untruncated time propagator on its legs. The finite-\(\lambda\) result of Table 1 concerns a complete relative endpoint transfer on its declared high invariant Galerkin equation. The pressure-free endpoint boundary map, its low feedback, and the true forced controls have to be supplied to reconstruct the whole boundary inverse.
