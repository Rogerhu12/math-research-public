# R1355 · A regular polar cap joined in \(C^2\) to an outward developable cone

The public R1350 field a3fb3ac7 gives an embedded Cartesian chart from the marked pole through the whole material interval \(0\le r\le R+1\), with relative spectral Gram defect at most \(5.71925449688\,10^{-7}\). Here \(R\) is the binary number stored in the original raw data, approximately .295. The metric through \(R\) is the same marked radial metric as in R1350. Beyond \(R\) it is \(S^2dr^2+r^2d\theta^2\), where \(S=\sqrt{1+W^2}\) uses the same stored \(W\). The continuation is an exact isometry for \(r\ge R+1/8192\). Its ruling stays embedded for arbitrarily large \(r\). A compact shoulder closing this body and the requested material displacement and reach are still open.

| Field | Switched polar disk Gram | Joined cone Gram | Whole projection \(DP-I\) | \(J\) on width 1 | \(J\), all outward radii | Pure cone curvature bound |
|---|---:|---:|---:|---:|---:|---:|
| Public a3fb3ac7 | \(3.70745445454\,10^{-7}\) | \(5.71925449688\,10^{-7}\) | <.097564 | >.595412 | >.476059 | <.366573 |
| Local 9e4fd8b8 | \(4.71640317519\,10^{-7}\) | \(4.31758522629\,10^{-7}\) | <.091182 | >.732944 | >.654162 | <.323662 |

## A common physical circle

Use the actual height \(z\) of the R1350 Fourier–quintic field. In the annulus define \(s=z_r,\ \tau=z_\theta/r,\ \ell=(1-\tau^2)^{1/2},\ L=r\ell,\ a=-s\tau/\ell,\ b=(E-s^2/\ell^2)^{1/2}\). The radial coefficient of the metric is \(E\). Write \(T=(\cos\phi,\sin\phi), U=(\sin\phi,-\cos\phi)\). As in R1347,
\[
 \omega=\frac{1+s z_{\theta\theta}/(r\ell^2)}
                  {\sqrt{E\ell^2-s^2}},\qquad
 c=(a\omega-b_\theta)/L,\qquad
 \phi_r=c,\quad P_r=aT+bU .
\]
Keep the Cartesian center and the inner-seeded annulus \(X_i=(P_i,z)\) of R1350. Define a second, inward-integrated chart \(X_*=(P_*,z)\) from the true endpoint \(R\). Start with
\[
 \phi_*(R,\theta)=\tfrac\pi2+\theta+
       \partial_\theta^{-1}(\omega_R-\langle\omega_R\rangle)+\phi_c,
 \qquad \partial_\theta P_*(R,\theta)=L_RT_* .
\]
The inverse derivative has zero mean. The horizontal derivative changes sign after \(\pi\), hence its primitive is exactly periodic. Choose the constant yaw \(\phi_c\) and planar translation so the two phase and position differences at \(R\) have zero mean. The genuine rim \(\gamma=(P_*(R,\cdot),z(R,\cdot))\) consequently has \(|\gamma'|=R\) at every angle. Neither a sampled rim nor a field from the pre-existing shoulder defines this circle.

For either development put \(D=P_\theta-LT\), \(\eta=\phi_\theta-\omega\). Then \(D_r=(bT-aU)\eta,\ \eta_r=c_\theta-\omega_r\). R1350 supplies the inner endpoint defect, and the signed turn on the last rational knot with the directly enclosed \(|\omega_r|\) supplies \(|\eta_*(R)|\). The last physical segment lies in the last quintic cell beyond all thirteen compact metric windows. Its smooth background slope has \(|E'|<1\) there from the explicit metric formula and \(0<W<.07\). The two \(\phi\) differ by an \(r\)-independent function. For a zero-mean periodic function \(\|f\|_\infty\le(\pi/2)\|f'\|_\infty\) by integration along the shorter arcs. Apply this at \(R\) first to the phase and then to the position. Integrate the two defect identities on the 727 directed cells and bound the position difference radially by \(\sqrt{\max E}\,|R-r|\,\|\phi_*-\phi_i\|_\infty\) plus the rim value.

On \(r\le.06\) retain \(X_i\). Between .06 and .27 take its Cartesian interpolation with \(X_*\), using weight \(10u^3-15u^4+6u^5\), \(u=(r-.06)/.21\). Outside use \(X_*\). The first two derivatives match at the cuts. For the public input the full bounds for the radial and normalized angular derivative changes are respectively \(1.22696256164\,10^{-7}\) and \(6.1097098315\,10^{-8}\). If their sum is \(d\) and the old relative Gram bound is \(\epsilon\), the new bound is \(\epsilon+2(1+\epsilon)d+d^2\). This calculation includes both the original R1350 inner-circle correction and the outward phase interpolation.

## Ruling and six joined jets

At \(R\) let \(C=\gamma'/R,\ A=X_{*,r}/S,\ n_0=C\times A,\ e=1-\langle\omega_R\rangle\). These are orthonormal directions since \(D_*(R)=0\). Using \(L_r=a_\theta+b\omega\) gives
\[
 p=\gamma''\cdot A=-R/S-R\ell b e/S,\quad p_*=-R/S,\quad n=\gamma''\cdot n_0 .
\]
The signed interval for \(n\) avoids zero on each complete angular cell. Choose \(n_t=\operatorname{sgn}(n)\sqrt{n^2+p^2-p_*^2}\), \(x=(p_*-p)/(n+n_t)\) and
\[
 A_c=A-\frac{2x^2}{1+x^2}A+\frac{2x}{1+x^2}n_0,\qquad n_c=C\times A_c .
\]
Then \(\gamma''\cdot A_c=p_*\) exactly. Set \(m=A_c'\cdot n_c,\ N=C'\cdot n_c=n_t/R,\ \beta=-m/N\). The ruled surface and its planar development are
\[
 Y=\gamma(\theta_0)+t(A_c+\beta C),\qquad
 S r e^{i\theta/S}= e^{i\theta_0/S}(SR+t(1+i\beta)).
\]
Indeed \(C'=-A_c/S+N n_c,\ A_c'=C/S+m n_c\) and \(m+\beta N=0\). Comparing the two pairs of derivatives gives identical metrics. At prescribed \(r\) use the positive quadratic root for \(t\), then \(\theta=\theta_0+S\arctan(\beta t/(SR+t))\). With \(u=R/r,\ g=1-u^2,\ B=\sqrt{1+g\beta^2}\),
\[
 J=\frac{\partial\theta}{\partial\theta_0}\bigg|_r
   =1+S\beta'\frac{g}{B(B+u)} .
\]
The nonnegative factor is \((1-u/B)/(1+\beta^2)\), increasing with \(r\) for fixed \(\beta\) and bounded by one. The angular map has degree one and positive derivative throughout. The nonzero curvature magnitude is \(|N|(1+\beta^2)/[R+t((1+\beta^2)/S+\beta')]\). The lower bound for \(\beta'\) in both runs exceeds \(-1/S\), giving the pure ruling curvature bounds in the table.

Define \(e_j=\partial_r^j(X_*-Y)(R,\theta)\) for \(j=1,2\). Differentiating the exact common position also matches the two purely angular jets. The cone radial acceleration is \(Y_{rr}=S^2m^2 n_c/n_t\) at \(R\) by the rank-one second form and the constant radial speed. Put \(h=1/8192,\ d=r-R,\ \chi(v)=1-10v^3+15v^4-6v^5\) for \(0\le v\le1\). On the joining collar take
\[
 Z=Y+\chi(d/h)(d\,e_1+\tfrac12d^2e_2).
\]
Use \(Y\) outside. At \(R\) this matches \(X_*\) through all six jets, including the mixed jet by differentiation of \(e_1\). At \(R+h\) it matches \(Y\) through order two. The sum of the two normalized first-derivative changes is bounded by
\[
 d_1=\tfrac{23}{8}\|e_1\|+\tfrac{31}{16}h\|e_2\|
       +(h\|e_1'\|+h^2\|e_2'\|/2)/R .
\]
The relative spectral defect is at most \(2d_1+d_1^2\). On a3fb the directed maxima for \(\|e_1\|,\|e_1'\|,\|e_2\|,\|e_2'\|\) are respectively \(7.43365\,10^{-13},5.19377\,10^{-13},.001208357940147236,.006743819823764769\).

For projection, the orthonormal pair at \((r,\theta)\) of the pure ruling is the initial pair \((A_c,C)\) rotated by \(\delta=\arctan(\beta t/(SR+t))\). Their material azimuths differ by \(S\delta\). Changing from the old projected radial column to \(A_c\), comparing the two planar rotations, converting back to the material radial column and adding the correction costs at most \(2(S-1)+\|e_1\|+(S-1)\pi/2+d_1\) beyond the switched-disk bound. Thus \(\|DP-I\|<1\) on the entire disk of any larger radius, including the joined collar. Integrating on each straight material chord gives global injectivity. The curvature bound in the table pertains to the pure ruling. The interpolation and polar cap require separate second-derivative bounds for a whole-body reach proof.

## Reproduction

The two source files are `199e704e_terminal_cone_field.py` and `199e704e_terminal_cone_enclosure.cjs` in `computations`. The first program uses rational arithmetic to extract the three traces \(z,z_r,z_{rr}\) at the exact binary \(R\) from the last quintic, rounding their cosine coefficients outwards with denominator \(2^{240}\). It checks the identity chain for the regular cap, direct guard, all rows, turns, and raw metric. The second differentiates the moving orthonormal frame in angular Taylor coefficients. It uses the archived `joint_positive_annulus_guard.cjs` directed arithmetic and sine/cosine enclosures, 257 nodal boxes on the first quadrant with radius \(\pi/1024\) bounded above by \(355/(113\cdot1024)\), and derivative Fourier sums to include the space between nodes. The two mirror symmetries supply the full circle. Use `N=1024` and width `1/1` as in the workflow.

The public starting artifact is **15959756718**, run **47583648821**. Its regular field is `a3fb3ac79a2e08324408ff5904f28e5aa5d34a0e69aa4e91ab097db5bc63d950`. The R1350 seam receipt used in this local replay is `5e2fdd7fdcd145336598e0e1adf430804d284c9d9feacf96186196e22a089d7c`. It binds the finite initial frame, central coefficients and original raw metric. The public-input local directed switch, trace-packet and cone receipts have SHA-256 `4da678cf1713534a99d09f579ce85982eddf327c7fa09677ac44365c2f08cd82`, `ffeb5c9e667dd88d09572d309cb2746eb037a373d81505657582c813a3c82ba1` and `52ff8f921137b6509681f24d5e3c99ca87d7cb9b02f3aa558fe726a5d87c2aee`. The independent second field is `9e4fd8b8f08cf1036e991c46edad5fcf4308a58cc015af78e11840dc250d81dc`. Its directed switch and cone receipts are `187c0e03e3495f2d1ab1f14a671fbca13ca8246ac57b9bfcd77dfa8fea6826cf` and `2a8749e8e4e3bd981d19d30536b71f1bc1a40101884523c638b59072f535e067`. This second calculation uses its own regular disk, original rows and original binary endpoint.
