# R1024. A uniform three-entry metric bound on both complete cardinal cap disks

For the bridged Run126 cap with its final fixed spacing \(h=1/1536\), the mathematical finite spline formed from exact R1019 samples satisfies
\[
       \sup_{t,\ {\rm both\ entire\ disks}}\|g_h(X,Z,t)-I_2\|_{\rm op}
             <3.5\,10^{-7}.
\]
The comparison is to the actual initial plane at the **same material coordinates** \((X,Z)\). This includes the sharply varying central ruling slope and both sides of every turn, flat bridge and outer wing. R1023 gives a longitudinal *lower* bound at one real mark and an obstruction for the earlier \(1/512\) representation. Here the new terms are the two cancellations controlling the mixed and transverse entries without any bound on the second derivative of the ruling slope. The result also gives an explicit sufficient coefficient perturbation for the floating construction. No coefficient perturbation certificate has yet been returned.

## Actual cap data and bounds used

Use the original \((X,Z)\) on each R945 disk, \(z=Z-2\), and the shortened R1019 gap \([-.5,.5]\). The exact functions \(p,T,D,\eta\) are the realized R1019 ruled path, orthonormal frame and material ruling slope. Write \(E=D+\eta T\). Then \(p'=T,\ E'=\eta'T,\ T'\cdot E=0,\ T\cdot E=\eta,\ |E|^2=1+\eta^2\). These hold on the four transported lenses, on both inserted bridges, on the middle and on the affine wings; the shared frames make the integral identities valid across their junctions. For all phases and the whole line we may use
\[
       |\eta|<.201,\qquad |\eta'|\le M=.401,\qquad |T'|\le K=.95 .
\]
Outside the central gap, \(|\eta'|<8\,2^{-16}\) by the original transported-lens bound. In the gap the exact stopped clock has \(-.4/.999\le\eta'\le0\) and \(T=e_x\). On either moving spherical leg \(|T'|\le |r'|\ |\partial_r n|\), with \(|r'|\le\cos(\arctan .2)/1.04\) except for the much slower \(2^{-18}\) plateau change. Differentiation of the actual spherical azimuth gives \(|\partial_r n|<1.001\) at all phases. Reflections and the flat bridges preserve these bounds.

At the foot \(s\) we have the single finite position \(F=Cp+zCE\), up to fixed world motions, and \(X=s+zC\eta\). The derivative distribution \(\mu\) and the value distribution \(\rho\) are those of R1023. Their common support lies within \([(i-1)h,(i+2)h]\) for \(ih\le s\le(i+1)h\), and \({\rm Var}_\mu(\xi)=h^2/3\). We distinguish the two distributions, writing
\[
 a=1+z\eta',\quad d=\mathbb E_\mu a,\quad
 V=F_X=\mathbb E_{\mu_a}T,\quad
 \mu_a=(a/d)\mu,\quad
 \bar E=\mathbb E_\rho E,\quad\bar\eta=\mathbb E_\rho\eta,\quad
 W=F_Z=\bar E-\bar\eta V .
\]

The following bound uses the actual planar disks, not a containing rectangular cylinder of artificial transverse material. Globally \(|Z|<4.05\), hence \(|z|<6.05\). If the derivative support avoids the central gap, \(1-6.05(8\,2^{-16})<a<1+6.05(8\,2^{-16})\), and \(\sup a/d<1.002\). If that support intersects the central gap then \(|s|<.5+2h\) and \(|X|<.5+2h+.201(6.05)<1.72\). The original upper and lower cap rims at these \(X\)'s are in the slow central arm part before original arm coordinate 2 in absolute value. Its \(X\) at 2 is larger than \(2\cos(.020002)>1.99\), its longitudinal projection is increasing, and its original positive inward offset adds \(d_L\sin\theta_0\). Therefore both half-heights are bounded above by \(3.05+2\sin(.020002)-1.131\cos(.020002)<1.96\); R945 gives \(d_L>1.131\). Thus \(-3.96<z<-.04\) on the actual material here. Even if adjacent cells contain pieces of two different clocks,
\[
 1-4(8\,2^{-16})<a<1+4(.401),\qquad a/d<2.61 .
\]
In both cases \(d>.9992\). This proves the same bounds on the interval of possible feet, because \(|X-s|\le .201|z|\) and any intersection with the steep central clock implies the same disk-height bound. The unique increasing scalar inverse is therefore valid throughout the two real cap domains.

## Two integral cancellations

Let \(u=1-|V|^2\). For independent \(\xi,\xi'\) with law \(\mu_a\), the two-copy variance identity gives \(u\le K^2{\rm Var}_{\mu_a}\xi\). Centering at the old \(\mu\)-mean bounds this variance by \(2.61h^2/3\). Consequently \(0\le u\le 2.61 K^2 h^2/3\).

For any \(\xi,\zeta\) in the common support,
\[
  (T(\xi)-T(\zeta))\cdot E(\zeta)
    =\int_\zeta^\xi T'(q)\cdot [E(\zeta)-E(q)]\,dq .
\]
In \(E(\zeta)-E(q)=\int_q^\zeta\eta'(r)T(r)\,dr\), replace \(T(r)\) in this dot product by \(T(r)-T(q)\). The removed term vanishes since \(T'(q)\cdot T(q)=0\). Absolute integration in either direction then gives \(MK^2|\xi-\zeta|^3/6\). Averaging with independent \(\mu_a,\rho\) shows
\[
 e=V\cdot\bar E-\bar\eta,\qquad |e|\le MK^2(3h)^3/6 .
\]

For the remaining cancellation take any two coefficient nodes \(\zeta,\zeta'\). The difference of the two squared increments of \(\eta\) and \(E\) on that interval is the double integral of
\[
 \eta'(q)\eta'(r)[1-T(q)\cdot T(r)] .
\]
The bracket is \(|T(q)-T(r)|^2/2\). Using \(\int_0^L\int_0^L(q-r)^2\,dq\,dr=L^4/6\), the absolute square-increment difference is at most \(M^2K^2|\zeta-\zeta'|^4/12\). Half the independent \(\rho\)-two-copy average therefore gives
\[
 c={\rm Var}_\rho\eta-{\rm Var}_\rho E,\qquad
 |c|\le M^2K^2(3h)^4/24.
\]
The sign of \(\eta'\) can change. Neither argument assumes that the slope is constant or monotone on the averaging support.

## Full relative Gram and the represented finite surface

The three entries are exactly
\[
  g_{XX}=1-u,\quad g_{XZ}=\bar\eta u+e,\quad
  g_{ZZ}=1+c-2\bar\eta e-\bar\eta^2u.
\]
In the last formula we used \(\mathbb E_\rho|E|^2=1+\mathbb E_\rho\eta^2\). The principal defect matrix is \(-u(1,-\bar\eta)^{\mathsf T}(1,-\bar\eta)\). The remainder has absolute operator norm bounded by \(|c|+(1+2|\bar\eta|)|e|\) via its largest absolute row sum. Thus
\[
 \|g_h-I\|_{\rm op}\le
  (1+.201^2) \frac{2.61(.95)^2}{3(1536)^2}
   +(1+2(.201))\frac{.401(.95)^2}{6}\left(\frac3{1536}\right)^3
   +\frac{(.401)^2(.95)^2}{24}\left(\frac3{1536}\right)^4
   <3.5\,10^{-7}.
\]
The cap's relative area is correspondingly in \(1\pm3.5\,10^{-7}\). The bound holds on the two closed disks, including their boundaries as seen by the cap. Initial phase is exactly affine. All four measures use one \(C^2\) physical representation and its true inverse. Smoothing the coordinates in the middle gap plays no adverse leading-order role when \(T\) is constant there. Curvature and nonlocal normal contacts require independent arguments.

## An explicit floating-coefficient tolerance and its scope

To quantify the distinction, decode the stored ideal spline coefficients into the position \(p_i\), Cartesian ruling \(E_i\), and slope \(\eta_i\). Suppose at all needed nodes the Euclidean errors in \(p_i,E_i\) and the absolute error in \(\eta_i\) are separately at most \(3\,10^{-12}\), in exact real arithmetic after this decoding. Evaluate first in exact arithmetic with those perturbed coefficients. For every \(v\), the absolute weight sum for \(C\) is one and for \(C'\) is at most \(2/h\) (the latter also follows from the positive weighted secants). The change in \(d\) is at most \(6.05(2/h)3\,10^{-12}\). At any used foot at the same \(s\), with \(|V|\le1\), the difference in the \(X\)-column is bounded by
\[
 |\Delta V|\le
  \frac{(2/h)[1+2(6.05)]\,3\,10^{-12}}
       {.9992-(2/h)(6.05)\,3\,10^{-12}}
 <1.22\,10^{-7}.
\]
The change in the other column is at most \(3\,10^{-12}(1+|V|)+(.201+3\,10^{-12})|\Delta V|<2.46\,10^{-8}\). The full two-column operator changes by less than \(1.25\,10^{-7}\). Since the entire exact-sample comparison has \(\|J\|\le\sqrt{1+3.5\,10^{-7}}\), its Gram changes by less than \(2.51\,10^{-7}\). Uniformity avoids using smoothness of the inverse *between* two different positions: one evaluates the exact comparison at the perturbed field's own \(s,z\); its corresponding ideal \(X\) differs by at most \(6.05(3\,10^{-12})\), still inside the conservative central-arm test or the unrestricted noncentral test. This proves the \(6.01\,10^{-7}\) bound for these perturbed coefficients under the stated condition. It does not certify that the numerical integrator has this forward error, or bound floating basis evaluation and inverse residuals. Run126 binds its actual arrays and pays its actual Cartesian results separately. No shoulder metric, full-sphere reach, or terminal moving-shell existence follows from this cap estimate.

The earlier exact geometry and cap parameter bounds are in R940 Git 1cebe66cd9bec5f55dc782fa488d734d35bb8272 and R1019 Git aedd4d43695db80b5d57c6d0c889887af141be8c. The marked-coordinate comparison is R1023 Git 6f9a0239906327d02dc63ab8577bd120f6baa380. The fixed 1536-cell cap implementation is 8187 B, Git 62133c010deee39f66e16c8f1ac42b8c19e188f9; the analytic estimates do not infer an executed Run126 outcome.
