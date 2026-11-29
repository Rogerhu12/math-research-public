# R903. Actual nonlinear transfer of the R899 shear across its full 21.3 shallow shoulder, a cap-independent curvature obstruction and a two-sided end-distance obstruction

At the terminal phase of R899 the genuinely nonparallel rectifying middle determines the unique physical isometric continuation on protected open parts of both shallow negative-curvature shoulders, all the way from the parabolic entry to material depth \(U=21.3\). Its angular curvature already exceeds .65 at depth 14 on a protected open ramp interval. The initial diameter exceeds 60.74, hence no exact completion retaining this middle can attain the required reach, even with both caps and the rest of both shoulders free. In addition a real constant-material-angle meridian on each side reaches signed axial height greater than 27.9 relative to the actual common cap translation. From there the remaining material length to the prescribed R899 planar rim is less than 3.269, whereas the world height difference alone exceeds 12.6. Thus those particular caps cannot be joined even when the radius condition is dropped. No solution of the remaining outer quarter is assumed in either proof.

## True negative ramp and the transported second fundamental form

Use the original single metric of R897 and the R899 final middle, including its height sign \(\sigma=\pm1\). On the upper increasing long-arm ramp of clock length 3, take the interior constant-rate part in angular arclength \(s\). The affine clock there is \(P=.5+(s-s_c)/2.94\), where \(s_c\) is the ramp midpoint. The two genuine constant-rate endpoints have clock values \(.5\pm1.44/2.94\). Write \(\bar k=.02/2.94,\ c=1.02/2.94,\ B=7\), and retain the original outward transverse arclength \(u\). On precisely this ramp the genuine initial shoulder metric and Gauss equation are
\[
 g=H(u)^2ds^2+du^2,\quad H=1+\bar k d,\quad
 k^2=HH''=H\bar k\cos\alpha\,\alpha',\quad
 \ell n-M^2=-k^2 ,
\]
where \((\ell,M,n)=(II_{ss},II_{su},II_{uu})\). The signed unit normal is chosen to have \(\ell>0\) at the mouth. It need not have the same orientation on the two examples. Put \(h=H'/H,\ b=HH'\). The only nonzero Christoffel symbols are \(\Gamma^s_{su}=\Gamma^s_{us}=h,\ \Gamma^u_{ss}=-b\), so both genuine Codazzi equations are
\[
 \ell_u-M_s=h\ell+bn,\qquad M_u-n_s=-hM.                        \tag{1}
\]
These identities use both the nonzero mixed entry of the actual new center and the real \(K=-H''/H\) of the initial shoulder.

Transport the label \(\xi\) of the actual R899 directrix by \(s=S(\xi,u)\), with \(S_u=-M/\ell\). Use the affine extension \(P(\xi)\) only for the auxiliary comparison problem below. Denote
\[
 J=S_\xi,\quad V=\ell J,\quad v=S_u,\quad w=J/V,\quad Z=v^2-k^2w^2 .
\]
While \(J,V>0\), the full equations in transported coordinates are
\[
 \begin{split}
 v_u&= (k^2/V)w_\xi-(2h+bZ)v,\\
 w_u&=v_\xi/V-(h+bZ)w,\\
 (\log(V/c))_u&=h+bZ .                                          \tag{2}
 \end{split}
\]
Indeed \(J_u=v_\xi\), and the first equation of (1) gives \(V_u=hV+bnJ\) with \(n=Z/w\). The other Codazzi equation gives the first line of (2) by expanding \(M=-\ell v,\ n=\ell v^2-k^2/\ell\). Conversely \( (wV)_u=v_\xi\), so integration of \(S_u=v\) recovers \(S_\xi=wV\) using its initial condition. Then \(\ell=1/w,\ M=-v/w,\ n=v^2/w-k^2w\) reconstruct both Codazzi equations and Gauss. In these labels the two characteristic slopes are \(d\xi/du=\pm k/V\); in material \(s\) their slopes are \(v\pm k/\ell\), exactly the null directions of this second form.

The actual full initial data from R899, with \(\eta(\xi)=.025\sin(\pi P(\xi))\), are
\[
 S(\xi,0)=\xi+\sigma B\eta(\xi),\quad
 v(\xi,0)=\sigma\eta(\xi),\quad w(\xi,0)=(1+\sigma B\eta'(\xi))/c,\quad V(\xi,0)=c .
\]
They follow from the real signed two-jet \(II_{ss}=c/(1+\sigma B\eta'),\ II_{su}=-\sigma\eta II_{ss},\ II_{uu}=\eta^2II_{ss}\) at \(u=0\). Thus \(V_0\) is exactly constant, although both the true curvature and shear vary across the mouth.

## Convergent nonlinear transfer with explicit width and error

On the full shallow stage \(0\le u\le U\) the actual profile is \(\alpha=.0005S_5(u/L)\), \(L=21.3+2.08\pi/2+10^{-6}\). Therefore \(1\le H<1.000073\), \(0\le h,b<3.42\,10^{-6},\quad 0\le k^2<2.62\,10^{-7}\), using \(S_5'\le1.875,\ d(u)\le .0005U\). The small quantity in this calculation is this *actual* \(HH''\); the shoulder is not replaced by a flat band.

Extend (2) periodically in the affine angle \(\theta=\pi P(\xi)\) and put \(\omega=\pi/2.94,\ G=256,\ W=w/G,\ z=\log(V/c)\). Only the smaller domains below will be transferred to the actual shoulder. For a \(2\pi\)-periodic \(f\) use \(\|f\|_r=\sum_j|\widehat f_j|e^{r|j|}\), \(D_r f=\sum_j |j||\widehat f_j|e^{r|j|}\). This norm is an algebra, and \(\|\partial_\xi f\|_r=\omega D_rf\). Use \(r(u)=2-.018u\), so \(r>1.616\). The sum \(E=\|v\|_r+\|W\|_r+\|z\|_r\) starts below .213:
\[
 E(0)=.025e^2+\frac{1+7(.025)\omega e^2}{256c}.
\]
On the bootstrap range \(E\le .22\) one has \(\|1/V\|_r\le e^{.22}/c<3.60,\ \|Z\|_r\le .22^2(1+2.62\,10^{-7}G^2)<.0493\). Differentiate the moving norm by upper right derivatives. The two terms containing a spatial derivative cost at most
\[
 \omega(3.60)\max\{1/G,\,G(2.62\,10^{-7})\}
 (D_rv+D_rW)<.0151(D_rv+D_rW).
\]
The derivative of \(r\) absorbs this, including any additional \(-.018D_rz\). The remaining terms from the three equations total at most
\[
 [2h+b(.0493)]\|v\|_r+[h+b(.0493)]\|W\|_r+h+b(.0493)
 <5.2\,10^{-6}.
\]
In particular \(E\le .213+21.3(5.2\,10^{-6})<.214<.22\). The rougher bound .22 will suffice. This estimate constructs the solution: project every right-hand side on Fourier modes \(|j|\le m\), keeping the exponent \(e^{-z}\) in the product. The projections contract all the stated norms. The finite real ODE solutions therefore extend through \(U\) by the same strict estimate. On every smaller fixed angular analyticity width, spatial derivatives are uniformly bounded at all times by the positive unused width, and all time derivatives needed in (2) are bounded by (2). Compact convergence on still smaller widths gives (2) including its initial data and the unprojected products and derivatives. Differentiation in \(u\) now gives the corresponding smooth physical fields, including at the initial degeneracy. The initial sine and constant data are real, as are the limiting real-argument fields.

The third line gives \(\|z\|_r<.000077\) at every depth, whence \(.34690<V<.34698\) on the real circle. To estimate the difference from straight transport, at fixed analytic width 1.25 use
\[
 \|w_\xi\|_{1.25}\le \frac{\omega G(.22)}{e(1.616-1.25)}<61.
\]
The first line of (2), integrated in that norm, gives
\[
 \|v-\sigma\eta\|_{1.25}
 \le21.3[2.62\,10^{-7}(3.60)(61)+(2+.0493)(3.42\,10^{-6})(.22)]<.0014 .
\]
The same Cauchy estimate from width 1.25 to the real circle gives \(|v_\xi-\sigma\eta'|\le .0014\omega/(1.25e)<.000442\). In particular
\[
 \begin{split}
 |S-\xi-\sigma(B+u)\eta(\xi)|&< .030,\\
 |J-1-\sigma(B+u)\eta'(\xi)|&<.0095,\qquad
 J>1-28.3(.02672)-.0095>.234 .
 \end{split}                                                        \tag{3}
\]
Thus this comparison really is a nonfolding transported solution throughout the shallow stage. The bounds yield \(0<\ell<1.484,\ |v|<.0264,\ 0<w<5.10,\ |n|<.00105\) there. All numbers refer to the real material second form. The Fourier extension alone has no asserted matching to the material surface beyond the protected sets.

## Realization and the true domains of uniqueness

On each simply connected protected strip undo the \(S\) map and use the ordinary Gauss–Weingarten equations with the actual \(g\) and second form just obtained. Equations (1) and Gauss are exactly the zero-curvature condition for its orthonormal-frame connection. Integration from one real mouth point, followed by integration of the closed position one-form, gives a Euclidean immersion with all the stated derivatives. The initial trace and normal and transverse frame along the interval solve the same angular ODE as R899, with the same initial data, so its position and complete two-jet agree with R899 on the true boundary. This is a physical comparison with the actual Cauchy data.

Every competing \(C^2\) exact realization with that middle has this same continuation on the following inward cones. At \(u=0\) the prescribed Gauss curvature has the form \(-u^2 A\), \(A>0\) smooth, and the angular normal curvature is nonzero. R898's local partial-Legendre proof applies with the newly constructed smooth comparison: its coefficient hypotheses refer only to this prescribed metric, the identical entry two-jets and nonzero angular curvature. The energy for the transformed difference satisfies \(E'\le(2/u+C)E\) in the transverse geodesic coordinates of that proof, with entry \(o(u^2)\). No diagonality of either mixed jet is used. Thus equality holds in a one-sided neighborhood of each compact interior mouth subinterval. At \(u>0\) there are two distinct material characteristic directions. The usual inward-cone continuation of R879/R898 applies with our actual speeds: straighten an interior cross-section, apply the ordinary strictly hyperbolic difference energy to three height functions in normal directions, and use the strict inward margins on both lateral sides. On a compact truncated radial interval a last cross-section of equality would still have a covered compact cross-section of identical two-jets, allowing a further extension. The speeds used to specify the domain are those of the known physical comparison at agreement. The competing \(C^2\) coefficients have those same speeds there and preserve the strict inward margins locally by continuity.

Specifically in \(\xi\) labels \(|k/V|<.00148\). Contract each affine-label interval below by \(.0015u\) at each end in \(\xi\)-length. All physical material points in its cone stay in the true constant-rate ramp, as follows.

* To follow a radial material meridian, start with \(P(\xi)\in[.20,.80]\) for either sign. The two endpoints have \(\eta=.025\sin(.2\pi)\). By monotonicity of \(S\) and (3), every affine material \(P(S)\) lies strictly between \(.20-[28.3(.025)\sin(.2\pi)+.030]/2.94>.047\) and its reflection \(<.953\). Both bounds are inside the actual constant-rate endpoints. The angular displacement of any label under the map is at most \((28.3(.025)+.030)/2.94<.251\). Therefore the inverse label of the fixed real material mark \(P(s)=.5\) always has \(P(\xi)\in(.249,.751)\). This mark stays in the contracted cone since \(.0015U/2.94<.011\).
* For the positive-side focusing mark use the actual entry labels \(P(\xi)\in[.80,.86]\) and \(0\le u\le14\). The image at the left endpoint stays above .79 using (3) and the sign of \(\eta\). The right endpoint lies below \(.86+[21(.025)\sin(.86\pi)+.030]/2.94<.947\). Monotonicity supplies the entire intervening interval. The mark \(P(\xi)=.83\) is strictly inside the contracted cone, since \(.0015(14)/2.94<.008\). The negative-side counterpart has \(P(\xi)\in[.14,.20]\) with center .17: reflection sends the preceding upper interval and outward shear to this lower one. Equivalently use the identical absolute-value endpoint bounds and the negative sign in (3).

The traces at \(u=U\) are justified either by continuity from below or by the bona fide strictly hyperbolic data there, since the slow clock has positive derivative even at \(U\).

## What fails before either unknown outer quarter

At \(u=14,\ P(\xi)=.83,\ \sigma=+1\) the true angular directional curvature is \(\ell/H^2=V/(JH^2)\). Equation (3) gives
\[
 J\le 1+21(.025)(\pi/2.94)\cos(.83\pi)+.0095<.527 .
\]
Consequently \(\ell/H^2>.34690/[.527(1.000073)^2]>.65\). The reflected \(\sigma=-1,\ P=.17\) has the same estimate. This is a nonzero open physical patch by strict continuity. Every compact \(C^2\) embedded completion has reach at most the reciprocal of any absolute normal curvature: an empty normal ball of radius \(r\) at such a point implies \(|II(e,e)|\le1/r\) by expansion along the unit tangent \(e\). The initial same-material aligned planar cap points on opposite sides give \(D_0\ge 2[B+p(L)]>60.74\). Thus \(.03D_0>1.8222\), requiring \(|II(e,e)|<.549\). The conflict is independent of any cap choice, its posture or the second part of either shoulder.

For the prescribed planes, along the fixed true coordinate \(P(s)=.5\), the \(u\)-curve is unit speed and geodesic on the surface since \(\Gamma^\cdot_{uu}=0\). Its world acceleration has magnitude \(|n|<.00105\). Let \(Y\) denote world axial coordinate relative to the actual three-dimensional cap midpoint translation of R899. At entry \(\sigma Y(0)\ge7-.10\) by R899's midpoint estimate; the signed outward axial velocity is at least \(1-(.0163)^2/2\) by its actual unit binormal at the labeled foot. Thus
\[
 \sigma Y(U)\ge 6.90+21.3[1-(.0163)^2/2]-.00105(21.3)^2/2>27.95 .
\]
Every point of the corresponding prescribed terminal planar cap has \(\sigma Y=7+8.30=15.30\), leaving more than 12.65 in axial distance. The remaining direct radial material curve from this point to that particular \(u=L\) rim mark has total length \(L-U=2.08\pi/2+10^{-6}<3.269\). This excludes either of these two fixed caps at exact isometry, with no normal-curvature bound on the outer continuation and no assumption that the cap stays flat if one changes its boundary data.

The forcing here uses exact Codazzi and Gauss on a specified real metric and the physical \(C^2\) Cauchy continuation. It does not establish a uniform transfer estimate for a field given only \(10^{-6}\) amplitude control of the three Gram entries. The stopped computation 106 preparation keeps its full sources and requested budget in its own record; no run, return values or finite Gram floor is asserted here. R899 retains its exact middle, whole prescribed-subset signed balls and material path bounds. Neither those bounds nor this shallow-stage solution supplies a closed thick isometry.