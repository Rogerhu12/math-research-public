# A signed northern turning density and the finite endpoint subtraction

For the R607 regular potential on either northern foot throughout \(0<t\le .0003\),
\[
 39.4501848 <\sqrt t\,U_{\rm reg}\,\frac{ds_e}{dt}<130.6876120 .
\]
Here \(t,s_e\) are inward material and optical time at fixed foot \(u\). The root limit lies between 59.859913 and 106.252845. The equal-foot Jost-to-plane error is below .248634 at \(2^{30}\). Retaining the signed true-Jost endpoint correction gives a remaining error below .201396 at \(2^{26}\). [Q160 computation](2026-12-09-e68bc6c3-R617-signed-turning-density.mjs)

## Inputs and the signed second moment

Write \(q=t\mu,\ l=\mu'/(2\mu),\ h=\varepsilon H,\ v=l-h\) in inward material time. In the bare curvature label let \(R,b\) be the half-sum and half-difference of the foot densities, \(Y=R\sqrt\mu\) and \(s_\Phi\) optical time. Along the inward drift,
\[
 D_0s_\Phi=\sqrt t\,Y,\quad D_0Y=(v+E)Y,\quad
 |E|\le et^{3/2},\qquad |b/R|\le d_b t^{5/2}.
\]
Both initial densities equal \(1/\bar Q_e\). Take \(e=\sqrt{\mu_{\max}}\|h_\theta\|_\infty17e^{2\|h\|T}/.16^2,\ d_b=(2/5)e\,e^{3\|h\|T}\), and \(Y(t_1)/Y(t_2)\in[K^{-1},K]\) with \(K=\sqrt{\mu_{\max}/\mu_{\min}}e^{3\|h\|T}\), \(T=.0003\). Here \(.16<Q<17\) throughout. [Bare curvature transport](2026-12-07-e68bc6c3-R556-complete-riemann-kernel.md) · [R607 collar bounds](2026-12-08-e68bc6c3-R617-real-potential-mass.md)

Use the directed R549 moving-root rows with \(|\delta\eta|\le8.449\,10^{-13}\) and root shifts \(3\,10^{-13},1.9\,10^{-12}\). The cumulative hull of \(q^{(k+1)}/(k+1)!\) encloses \(\mu^{(k)}/k!\) by its integral divided-difference identity. The [signed observer](r508_physical_material_integral/r607_counter_regular_wave.py) gives the rows below. \(B\) omits the pure added third radial derivative. \(H\) retains it in \(D_0H\). The two characteristic bounds cover their average \(D_0\).

| End | \(|H|\) | \(|D_\pm H|\) | \(|H_\theta|\) | \(|B|\) | \(|D_\pm B|\) |
|---|---:|---:|---:|---:|---:|
| South | .044862 | 5.962383 | 1.028235 | 45.056664 | 708.213 |
| North | .036794 | 1.829173 | .144185 | 3.855954 | 177.271 |

[South physical receipt](https://github.com/Rogerhu12/math-research-public/actions/runs/48106058654/job/147620789946) · [North physical receipt](https://github.com/Rogerhu12/math-research-public/actions/runs/48106058654/job/147620789895)

On the drift path ending at the observation point let
\[
 d=\frac32\int_0^1\sqrt w\,Y(tw)/Y(t)\,dw-1=-\frac25t v(t)+t^2 D_2.
\]
Integrate \(D_0Y=Yv+YE\) backward and expand \(D_0(Yv)/Y=l'-D_0h+v^2+vE\). The signed weights are \(\frac32\int_0^1\sqrt w(1-w)dw=2/5\) and \(\frac34\int_0^1\sqrt w(1-w)^2dw=4/35\). Use the bracket on the whole nested collar,
\[
 D_2\in \frac4{35}[K^{-1},K]\,[\,l'-D_0h+v^2+vE\,]
       +[-(2/5)Ke\sqrt T,(2/5)Ke\sqrt T].
\]
This integral includes all seams. Subtract the bare pole using \(1-(1+d)^{-2}=2d-d^2(3+2d)/(1+d)^2\). The remaining numerator is
\[
 N=B-\frac{l'}2+\frac{l^2}4-\frac{hl}2+
 \frac5{16}\left[2D_2-(d/t)^2\frac{3+2d}{(1+d)^2}
       +\frac{(b/R)^2}{t^2(1+d)^2}\right].
\]
In the scaled density \(N/(r_\sigma\sqrt\mu)\) belongs to \((-15.286172,20.203140)\) south and \((58.891641,111.246156)\) north. The final label and cosecant contribute at most \(K_e t\) in this normalization. Indeed their previously proved material \(t^{1/2}\) majorant integrates to 21.209019 and .728640 at .0008. Multiply its coefficient by \((1+M/m)/2<1.341647\) to reach a single ray and then by \(\sqrt t\). This gives \(K_S=1886319,\ K_N=64805\), with the slightly tighter directed values used for the opening interval.

At the single endpoint put \(L=\mu'_0/\mu_0,\ C=\mu''_0/(2\mu_0)\). The two curvature feet agree there and the positive angular change of label contributes only \(O(t)\) to the scaled density. Taking the limit in the signed second moment gives \(D_2(0)=(4/35)[l'_0-D_0h(0)+(l_0-h_0)^2]\), where \(l_0=L/2,\ l'_0=C-L^2/2\). Consequently the endpoint density is exactly
\[
 \frac{B_e+(9/35)L^2-(3/7)C-(6/35)h_eL-(11/140)h_e^2-(1/14)D_0h_e}
 {r_0\sqrt{\mu_0}},\qquad r_0=r_\sigma(e)=r_{-\sigma}(e).
\]
At the north \(9L^2/35\in(113.9512071304,113.9512072439)\) and the whole numerator lies in \((109.8317116,118.0705964)\) by directed evaluation.

## Optical primitive on a fixed true foot

Take \(Z_c(u)=B_e(u)+9L^2/35\) and \(s_0=(2/3)m\sqrt{\mu_{\min}}T^{3/2}\). On \(v_e=s_e\le s_0\) define the signed reference primitive
\[
 p_0(v_e,u)=\frac{2Z_c(u)}{r_0(u)\sqrt{\mu_0}}
       \left(\frac{3v_e}{2r_0(u)\sqrt{\mu_0}}\right)^{1/3}.
\]
Extend it constantly for \(v_e>s_0\). Its derivative vanishes there. Along fixed \(u\), \(|B(t)-B_e|\le T\sup|D_\sigma B|\). At every join the R497 acceleration is quintic Hermite \(C^2\). The added finite-angular field enters through continuous radial orders at most two and their tangential derivatives. [Physical scalar representation](r508_physical_material_integral/r508_material_scalar.py)

Set \(A(t)=\int_0^t\sqrt q\), \(k_0=(2/3)r_0\sqrt{\mu_0}\). The [true foot-difference equation](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md) gives \(|r_{-\sigma}-r_\sigma|\le6(86.1)e^{T\|H\|}A(t)\). On its own characteristic \(r_\sigma/r_0\in e^{[-T\|H\|,T\|H\|]}\). Integrate \(ds_e/dt=\sqrt q\,r_{-\sigma}\) and bound \(\sqrt{\mu(t)/\mu_0}\) by the signed first metric derivative. This places \(s_e/(k_0t^{3/2})\) in \((.9881463,1.0110183)\) south and \((.9931765,1.0036725)\) north. Subtract \(Z_c\) before enclosing \(N\), using the true increment bound on \(B-B_e\). For the integral of the bare numerator subtract \(2Z_c\sqrt t/(r_0\sqrt{\mu_0})\) first and then replace \(\sqrt t\) by \((s_e/k_0)^{1/3}\). The directed bounds give
\[
 |P_e(s_e,u)-p_0(s_e,u)|
 \le 2J_e\sqrt t +\frac23 K_e t^{3/2},\quad
 J_S<4.384,\quad J_N<5.167,\qquad v_e\le s_0 .
\]
Here \(P_e\) refers to the actual regular ray primitive. The label term is already included through \(K_e\). Both face values cost less than five.

Apply the [two-sided primitive estimate](2026-12-09-e68bc6c3-R617-cutoff-for-the-true-equal-foot-insertion.md) with \(t\le T(v_e/s_0)^{2/3}\). For the direct plane comparison, substitute \(\max|N/(r_\sigma\sqrt\mu)|\) for \(J_e\). For the subtracted comparison use the displayed \(J_e\) and add five to each exterior primitive bound and ten to the whole-ray bound. The original small acceleration allowance is retained once more, conservatively. Both error columns include the exterior halfweights and Gamma maps. The second retains \(A_s^*M_{p'_0}A_s-M_{p'_0}\) on each inward end.

| Minimum absolute order | True Jost minus plane | Remaining after the signed endpoint correction |
|---:|---:|---:|
| \(2^{25}\) | 1.071662 | .372464 |
| \(2^{26}\) | .758913 | .201396 |
| \(2^{28}\) | .418493 | .065622 |
| \(2^{29}\) | .320577 | .040183 |
| \(2^{30}\) | .248634 | .025925 |
| \(2^{34}\) | .095356 | .006883 |
| \(2^{42}\) | .014947 | .001011 |
| \(2^{48}\) | .003760 | .000276 |

This comparison concerns the equal-foot regular first insertion. The finite implementation of the angular function \(B_e(u)\), interactions between feet, ordered higher insertions, and feedback in the full finite matching problem remain separate.
