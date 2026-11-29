# R817. A complete angular-spectrum obstruction and a quantitative first-harmonic requirement for a tilted inner cap

**Attribution and scope (2026-11-29).** Hu, [*Smooth isometric bending of a closed sphere*](https://hexagonmath.org/pdf/2611.00534v1), Proposition A.1, pp. 108–110, already proves radiality for a finite squared-height spectrum with an open radial subannulus. That includes the open-collar finite-height case here. The present one-end two-trace argument, quantitative transfer estimate and specified warped-sector extension retain their stated hypotheses. Hu's Proposition 4.2 and Theorem 10.3 concern his even construction; they do not supply the required inverse for this prescribed thick mixed j=2,3 material or a macroscopic angle.

Take the annulus \(a\le r\le b\), \(0\le\phi\le2\pi\), with \(a>0\), and fix one \(C^1\) radial metric
\[
g=E(r)\,dr^2+r^2\,d\phi^2,\qquad 0<E_-\le E\le E_+.
\]
An outer horizontal flat circular rim has constant height and radial height derivative zero. The connector in R816 has this complete world rim, even though its rigid outer cap farther away is eccentric. Suppose a real height \(u\) is \(C^2\) up to both rims. Set \(p=u_r,q=u_\phi,P=u_{rr},Q=u_{r\phi},S=u_{\phi\phi}\). Every exact Cartesian isometric graph development in R816 satisfies
\[
 {\cal D}[u]=PS-(Q-q/r)^2+rpP/E
             -\frac{E'}{2E}(r+pS-q^2/r)=0.                         \tag{1}
\]
This equation also follows directly from the height Hessian Gauss identity, so the obstruction below needs neither positive horizontal chart margin nor any hypothesis of a pre-existing embedding. End-to-end development and such a margin can subsequently be used to construct an immersion.

**Theorem.** If \(u(r,\cdot)\) has a common finite physical Fourier degree on the complete annulus, satisfies (1) everywhere, has constant outer-rim height and \(\partial_r u(b,\cdot)\) constant, then \(u\) is radial. The two constants can be arbitrary. Consequently an exact finite-tilt solution from the outer horizontal rim to a rigid inner disk of nonzero tilt requires an unbounded physical angular spectrum. This holds for every positive \(C^1\) radial inverse design, including ones whose slopes vanish and oscillate infinitely often at either cap.

## The highest physical coefficient

Write \(u=\sum_{j=-n}^n f_j(r)e^{ij\phi}\), with the usual complex coefficients, and \(f=f_n,\ n\ge1\). The index \(2n\) in any quadratic product has a unique ordered index pair \((n,n)\). The constant term \(-rE'/(2E)\) has zero \(2n\)-coefficient. The coefficient of (1) is therefore
\[
 B_n[f]= (r f'/E-n^2 f) f''
       +n^2(f'-f/r)^2
       +\frac{n^2 E'}{2E}\,f(f'-f/r).                              \tag{2}
\]
All squares here are complex algebraic squares. The argument below uses absolute values only after obtaining (2). There is no presupposition of a reflection plane or of a real mode amplitude.

Use the dimensionless coordinate \(x=\log(r/a)\), \(0\le x\le L=\log(b/a)\), and put \(h=f/r,\ v=\dot h,\ k=n^2E-1\). A dot always means \(d/dx\), including in \(\dot k=n^2rE'\). Direct substitution of \(f'=h+v,\ f''=(v+\dot v)/r\) into (2) gives the exact scalar equation
\[
 (v-kh)\dot v=-(k+2)v^2+(k-\dot k/2)h v+E B_n[f].               \tag{3}
\]
The outer two traces give \(h(L)=v(L)=0\). Dividing this equation by \(v-kh\) at arbitrary points would miss a genuine singular set. The following norm estimate includes it.

## An outer-to-inner estimate without division at a zero

Choose \(K>\sup|k|\) and set \(d(x)=1-|k(x)|/K>0\). Define
\[
 Y(x)=\max\{K^2|h(x)|^2,\,|v(x)|^2\},\qquad
 C(x)=\max\left\{K,\
 \frac{|k+2|+(|k|+|\dot k|/2)/K}{d(x)}\right\}.                  \tag{4}
\]
All functions are integrable on the closed interval. The maximum of these two \(C^1\) real quantities is absolutely continuous. On the first active branch its absolute derivative is at most \(2K Y\). On the second branch with \(v\ne0\), \(|v-kh|\ge d|v|\). Equation (3) gives
\[
 \left|\frac{d}{dx}|v|^2\right|
 \le 2 C Y+2 E |B_n[f]|/d .
\]
When both entries vanish their derivatives vanish. At ties either active derivative satisfies the displayed bound, including when the direction of integration is reversed. Grönwall from the actual outer trace now yields, for every \(0\le x\le L\),
\[
 Y(x)\le 2\int_x^L
       \exp\!\left(2\int_x^y C(t)\,dt\right)
       \frac{E(y)}{d(y)}\,|B_n[f](y)|\,dy.                        \tag{5}
\]
If (1) holds for a finite degree \(n\), then \(B_n[f]\equiv0\). Thus \(f_n\equiv0\). Reality eliminates \(f_{-n}\). Apply the same argument to the next largest positive index of the same height. A finite descent proves the theorem. The estimate works if \(E=1\) anywhere or everywhere. It does not involve the logarithmic derivative of a cap slope.

In particular the full-tilt inner world data in the outer frame have the form
\[
 u(a,\phi)=c_0-a\sin\theta\cos(\phi-\phi_0),\qquad
 u_r(a,\phi)=-\sin\theta\cos(\phi-\phi_0)
\]
at a horizontal untipped reference rim before its rigid tilt. Either displayed angular trace obstructs a nonzero tilt for a radial height. Rotating the in-plane axes, translating a cap, or applying a global reflection cannot remove the magnitude \(|h_1(0)|=|\sin\theta|/2\).

## A quantitative requirement on any angular spectrum

For an *arbitrary* \(C^2\) height satisfying the two outer traces, take its complex first coefficient \(f_1(r)\) by integration. Let \(u_{\le1}\) consist of its material frequencies \(0,\pm1\), and let subscripts on a residual mean actual complex Fourier coefficients. At every radius put
\[
 T(r)=\big({\cal D}[u]-{\cal D}[u_{\le1}]\big)_2,\qquad
 B_1[f_1]={\cal D}[u]_2-T(r).                                    \tag{6}
\]
These integral identities require no absolute convergence of a differentiated formal Fourier series. The mean height in \(u_{\le1}\) cannot contribute to angular index \(2\). Apply (5) directly to \(f_1\). Every nonzero tilted disk of angle \(\theta\) must satisfy the explicit weighted demand
\[
 \frac{K^2\sin^2\theta}{4}
 \le 2\int_0^L e^{\,2\int_0^y C(t)dt}\frac{E(y)}{d(y)}
        \left(|{\cal D}[u]_2(y)|+|T(y)|\right)\,dy .               \tag{7}
\]
It bounds a *specific nonlinear transfer into physical angular index 2* from the higher angular spectrum. Having nonzero high harmonics by itself gives no lower bound on this transfer. In particular one can evaluate (6) by the actual height derivatives and one angular integration before examining a Cartesian shell. If \(E\) and an exact tilted shell are fixed, then the right side must meet the demand by the transfer term alone. If the transfer is small, (7) gives a lower bound on the necessary remaining Darboux residual.

A useful scale is available under directly checkable conditions on a radial design. Suppose
\[
 1\le E\le 1.55,\qquad {\rm Var}_{[a,b]}E\le 3.2,\qquad
 a=.075,\ b=.22,\quad |\sin\theta|=.22 .
\]
Take \(n=1,K=3.5,d_* =1-.55/3.5\). Then \((2.55+.55/3.5)/d_*<3.5\), so \(C\le K+|\dot E|/(2K d_*)\). Bounding the integral in (7) gives
\[
 \|{\cal D}[u]_2\|_\infty+\|T\|_\infty
 \ \ge\
 \frac{K^3 d_* (0.22/2)^2}
 {1.55\,[(.22/.075)^{2K}-1]\exp(3.2/(K d_*))}
 \ >\ 4.8\,10^{-5}.                                               \tag{8}
\]
For the final strict comparison one may use \((44/15)^7<1900\), \(\exp(3.2/(3.5d_*))<3\), \(d_*>.84\). The assumptions on \(E\) and its total variation are hypotheses of this numerical specialization. The unconditional inequality (7) applies to the actual frozen inverse-designed profile, regardless of whether those convenient bounds hold. Equation (8) concerns the second coefficient of the height equation. The user’s \(10^{-6}\) requirement is on the full relative Cartesian first fundamental form, so it still requires the physical three-Gram evaluation or quantitative development estimates.

## Consequences for the finite search

A height-only Fourier-polynomial search can converge to an exact nonradial field as its physical degree tends to infinity only if a common limit is controlled and genuinely has unbounded spectrum. Repeating fits at several unrelated radial metrics or at different phases cannot give such a limit. A finite Fourier-polynomial *approximation* may still achieve a prescribed positive Cartesian metric tolerance. The theorem imposes no tolerance-level rejection without a further numerical or analytic estimate.

Run 71 uses the actual material \(\phi\) in both cap traces and in the original two genuine infinitesimal seeds. Its interior angular corrections are analytic functions \(\cos(k(\phi+\eta\sin\phi))\) with a family-specific \(\eta\ne0\). For \(k\ge1\), these basis functions have infinitely many physical Fourier coefficients. Indeed their complex extension in \(z=e^{i\phi}\) contains \(\exp(\pm k\eta(z-z^{-1})/2)\), which cannot be a finite Laurent polynomial. Their radial correction coefficients have zero two-jet at the complete rims. The angular derivative and second derivative are computed by the ordinary chain rule in the physical coordinate, including the second derivative of the reparametrization. One frozen final height generates its complete material-rotation family. The radial metric is designed once upstream, and the final Cartesian comparison is against the actual same-material \(F_0^*e\). These features retain the actual nonlinear target under refinement. Equations (5)–(8) supply necessary conditions, while the existence of a sufficiently thick finite-tilt solution still requires solving the angular residual and the physical inequalities of the problem.

There is a second exact obstruction for this particular numerical trial space despite its infinite physical spectrum. Suppose one common \(\psi=\phi+\eta\sin\phi,\ \eta\ne0\), is used in a finite sum \(\sum_{j=-n}^n f_j(r)e^{ij\psi}\), to which any finite physical Fourier polynomial may be added. For fixed \(r\), the extension of \({\cal D}\) is a finite sum of Laurent polynomials in \(z=e^{i\phi}\) times \(\exp(\ell\eta(z-z^{-1})/2)\). Distinct integer sectors \(\ell\) are linearly independent over Laurent polynomials. To verify this, send real \(z\) to positive infinity if \(\eta>0\), or negative infinity if \(\eta<0\). The largest exponential dominates every lower one times any Laurent polynomial, and a nonzero Laurent polynomial cannot decay exponentially along this ray. Induct down the finite sectors. The identity theorem extends equality on the material circle to the punctured complex plane.

At sector \(2n\) only the highest warped coefficient \(f=f_n\) pairs with itself. After cancelling its nonzero \(z^{2n}\) factor, the coefficient of (1) is
\[
 \frac{r f'f''}{E}
 +in\psi''\left(ff''-\frac{E'}{2E}ff'\right)
 +n^2(\psi')^2\left(-ff''+(f'-f/r)^2+
                  \frac{E'}{2E}f(f'-f/r)\right).
\]
The three functions \(1,\psi'',(\psi')^2\) are linearly independent: the last one has a nonzero ordinary second harmonic, and \(\psi''=-\eta\sin\phi\). Consequently \(f'f''=0\) everywhere. Hence \((f'^2)'=0\), including complex \(f\). At the outer rim the constant height and constant radial slope imply \(f(b)=f'(b)=0\) by the same sector independence. Thus \(f=0\). Descending the warped sectors leaves an ordinary finite physical Fourier polynomial, to which the theorem applies. Run 71 is consequently a positive-tolerance search even in the warped trial basis. It measures the actual Cartesian metric, which is the relevant quantity for that search. A fixed function with infinitely many physical harmonics can still belong to a smaller algebra whose finite-sector structure rules out exact nonradial solutions. A nonlinear existence argument on a general angular function space must control the interactions in (6) directly.
