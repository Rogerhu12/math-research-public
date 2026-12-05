# Area of the outer rolling surface from its center support and the two physical cuts

Let the center surface between two constant heights $Z_0<Z_1$ have $C^2$ horizontal support $h(Z,\phi)$, horizontal normal $n=(\cos\phi,\sin\phi,0)$ and horizontal tangent $e=n'$. Write $p=h_Z$, $a=\sqrt{1+p^2}$, $m=h_{Z\phi}$, $\rho=h+h_{\phi\phi}>0$, $v=p/a$. The center immersion is $C=hn+h_\phi e+Z e_z$ and the outward normal is $N=(n-pe_z)/a$. For a fixed radius $r$, suppose the oriented outward parallel $X=C+rN$ is regular on the strip and has the original orientation. The area with multiplicity is
$$
\mathcal A_r=\int_{Z_0}^{Z_1}\!\int_0^{2\pi}
  \big(a\rho+r(1+p\arctan p)\big)\,d\phi\,dZ
-\left[\int_0^{2\pi}\big(r\rho\arctan p+r^2v\big)\,d\phi\right]_{Z_0}^{Z_1}.
$$
In particular the bulk quadrature does not require $h_{ZZ}$ or $h_{Z\phi}$. If the parallel folds, the right side still computes its oriented area and an absolute-value test is needed for physical area.

Take the shape convention $dN=dC\,S$. The two tangent columns are $p n+m e+e_z,\rho e$, the area density is $a\rho$ and the second form has diagonal entries $-h_{ZZ}/a,\rho/a$ with mixed entry zero. Consequently
$$
(\operatorname{tr}S)dA_C=\left(1+\frac{m^2-\rho h_{ZZ}}{a^2}\right)dZ\,d\phi,
\qquad K_C dA_C=-v_Z\,dZ\,d\phi .
$$
Expand $\det(I+rS)dA_C$. Integrate the $\rho(\arctan p)_Z$ term in height. For every full circle, $\int\rho_Z\arctan p=\int(p\arctan p-m^2/a^2)$ by periodic angular integration by parts. This cancels the mixed-derivative square and gives the formula. The argument first applies to smooth support. Approximation in $C^2$ on the compact strip gives the statement as written: the original area, the bulk integral and both edge integrals all depend continuously on these data. The signed identity survives a degeneracy by the same limit.

For a compactly supported variation $\delta h$ away from both planes, the actual first variation is
$$
\delta\mathcal A_r=\int\!\int a\,(\delta h+\delta h_{\phi\phi})+
\left(\frac{\rho p}{a}+r\left[\arctan p+\frac p{a^2}\right]\right)\delta h_Z\,d\phi\,dZ .
$$
A moving endpoint or an uncompensated change to an endpoint jet also differentiates the boundary terms and the moving limits. The formula is invariant under material re-registration of the same image.

For an annular bridge with the two original material mouths as boundaries, include the true donor patches between the material mouths and the two center cuts. On a negative shoulder this is the integral of its actual area element in the original meridian and angular coordinates. On a genuine spindle disk of intrinsic radius $S$, the added ring has area $S^2\int(\cos\alpha-\cos\theta_{\rm cut}(u))\,du$. Here the actual inward-center height at $\theta_{\rm cut}(u)$ is the chosen cut, and the original mouth is $\theta=\alpha$. The two hard patches and the central band then partition the same registered annulus.

If a moving annulus has $(1-\varepsilon)G_0\preceq I_\tau\preceq(1+\varepsilon)G_0$ and $G_0$ is its actual initial first form, its area ratio to the initial annulus lies in $[1-\varepsilon,1+\varepsilon]$. The conclusion permits every interior re-registration matching the two hard boundaries. If the common two-tensor is unknown, the ratio of any two such annular areas is at most $(1+\varepsilon)/(1-\varepsilon)$. The area condition is necessary. The spatial principal curvatures, local tensor error and whole normal tube remain separate requirements. [Original surface and center support at the correct offset height](../scripts/r939_transform_all_six_horizontal_support_traces_between_a_physical_surface_and_its_rolling_center_at_the_true_offset_height.py)
