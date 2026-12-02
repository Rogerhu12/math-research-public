# Generating a genuinely closed rotational input with an exact prescribed waist mode

The linear Sturm coordinate used below already appears in [R75, section 1](../../visible-flexible-closed-surface/results/R75-flat17-sturm-frequency-propagator.md). Its potential \(V\) has the opposite sign to \(Q\) here. [R76](../../visible-flexible-closed-surface/results/R76-flat17-internal-ordinary-source-provider.md) and [R77](../../visible-flexible-closed-surface/results/R77-actual-support-robin-bridge-port-transfer.md) treat fixed linear propagation and physical ports. Here the potential is constructed in the opposite direction. One freely chosen function produces a closed physical reference, a genuine smooth spherical pole, and the prescribed regular mode exactly. The same variables also describe finite nonlinear shapes on the resulting annulus.

## The inverse physical construction

Fix an integer \(k\ge2\). Let \(w(s)\) be a smooth real function on \([0,\infty)\) with \(|w|\le1\), identically zero near zero, and identically one beyond some finite \(S\). Oscillation and negative values on the intervening compact set are allowed. Set
\[
 q=w^2-\frac{w'}{k},\qquad
 b'=w^2-(b-w/k)^2,\quad b(0)=0,\qquad
 Y(s)=\exp\!\int_0^s(b-w/k)\,dv .
\]
All primes in this section denote \(s\)-derivatives. The vector field at \(b=0\) is \((1-k^{-2})w^2\ge0\). At \(b=1+1/k\) it is nonpositive, since \(1+(1-w)/k\ge |w|\) for \(|w|\le1\). Scalar comparison gives \(0\le b<1+1/k\) at every finite \(s\): on that compact range the field is Lipschitz in \(b\), so the positive gap from the constant upper supersolution cannot vanish in finite time. Consequently \(Y>0,\ Y(0)=1,\ Y'(0)=0,\ Y''=qY\).

On the tail \(q=1\), \(Y'/Y=b-1/k\in[-1/k,1)\). Hence
\[
 \chi=\sqrt{Y^2-Y'^2}>0
\]
is constant there. The tail solution is \(Y=C e^s+D e^{-s}\) with both \(C,D>0\). Introduce the canonical radial coordinate \(x=\chi s\), put \(y(x)=Y(s)\), \(Q(x)=q(s)/\chi^2\), and construct the true unit-speed meridian by
\[
 p(s)=Y(s)^{-1},\qquad
 \frac{dt}{ds}=\frac{\sqrt{\chi^2+Y'^2}}{Y^2},\qquad
 \frac{dz}{ds}=\frac{\chi}{Y^2},\qquad z(0)=a .
\]
Here \(a\ge0\) is the half-width of a middle cylinder of radius one. These formulas give \(p_t=-Y'/\sqrt{\chi^2+Y'^2}\), \(\sigma=z_t=\chi/\sqrt{\chi^2+Y'^2}>0\), and \(p_t^2+z_t^2=1\). On the initial zero portion \(Y=1,\ p=1\): the middle cylinder and this annulus agree on actual open flat collars. The physical arclength and height out to infinite \(s\) are finite because \(Y\) grows exponentially there.

On the tail the identity \(Y^2-Y'^2=\chi^2\) gives
\[
 R=\chi^{-1},\qquad \sin\theta=\chi/Y,\qquad
 \cos\theta=Y'/Y,\qquad \theta'=-\chi/Y .
\]
Thus \(p=R\sin\theta\), \(z=z_c+R\cos\theta\) for one constant \(z_c\), and \(t\) increases as \(\theta\) decreases to zero. The tail is an ordinary round spherical cap with a smooth pole. It need not start above its equator. The function \(z\) is strictly increasing up to its pole; each inner latitude has positive radius. Reflection, together with the intervening cylinder, gives a smooth embedded connected closed surface. Choosing a larger \(S\) on the same spherical tail changes only the location of a marked computation seam.

## Exact first bending and finite shape equations

For any such unit-speed reference let \(h=p_t,\ \sigma=\sqrt{1-h^2},\ l_0=\sigma/p,\ n_0=-p_{tt}/\sigma\). Define \(dx=\sigma\,dt/p^2\). Then \(y=1/p\) satisfies
\[
 y_x=-h/\sigma,\qquad y_{xx}=Qy,\qquad Q=p^3 n_0/\sigma^3.
\]
This \(x\) agrees with \(\chi s\) from the construction. In the usual Fourier transfer coordinates \(A=p\sigma L,\ F=kp^2 M\) for a cosine and sine pair of bending coefficients, the homogeneous equations become \(A_x=F,\ F_x=k^2 Q A\). The constructed input has the nonzero explicit solution
\[
 A(x)=\exp\!\left(-k\int_0^{x/\chi}w(v)\,dv\right),\qquad
 F(x)=-(k/\chi)w(x/\chi) A(x).
\]
It starts with the true unit waist mode \(A=1,F=0\) and on the actual sphere obeys the regular trace \(F+kRA=0\). Indeed \(\partial_x\log\tan(\theta/2)=-R\) on the sphere, so \(A\) is proportional to \(\tan^k(\theta/2)\), the genuine regular disk solution. Equivalently its Hopf differential is a constant times the Cartesian monomial \(\zeta^{k-2}\). The linear Gauss–Codazzi equations therefore integrate as in [the spatial waist-mode result](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md) to a nonrigid infinitesimal bending of the entire closed reference. The registered waist curvature harmonic has frequency \(k\ge2\) and cannot be induced by an ambient Euclidean motion. This constructs the degree-one mode for every such \(w\); it makes no assumption about other resonances, higher jets, or a finite closed flex.

For a finite shape on the annulus choose \(l>0\), \(\det II=l n-m^2=l_0n_0\) in the orthonormal frame. Set
\[
 A=p\sigma(l-l_0),\quad B=p^2m,\quad
 W=\frac{B^2+QA^2}{\sigma^2+A},\quad
 C=\frac{y y_x}{1+y_x^2}.
\]
The full nonlinear annular equations in [the finite trace result](R938-finite-angular-monodromy-removes-the-constant-polar-seam-condition.md) are equivalent to
\[
 A_x=B_u-CW,\qquad B_x=(W-QA)_u .                      \tag{1}
\]
For verification let \(E=n-n_0+n_0(l-l_0)/l_0\). The Gauss equation gives \(E=\sigma W/p^3\). Subtracting the two background Codazzi equations gives
\(A_t=\sigma B_u/p^2+\sigma h E,\ B_t=-p n_0 A_u/\sigma^2+p E_u\). Multiplication by \(p^2/\sigma\) gives (1) since \(h\sigma/p=-C\). The physical tensors recover uniquely wherever \(\sigma^2+A>0\).

In particular, if \(Q=-c^2<0\) on an actual subannulus then for either sign \(\varepsilon\in\{-1,1\}\),
\[
 A=\Phi(u+\varepsilon c(x-x_0)),\qquad B=\varepsilon c A
\]
solves (1) exactly for every smooth \(2\pi\)-periodic \(\Phi\) satisfying \(\sigma^2+A>0\). This is a finite nonlinear transfer of full second forms. It gives a spatial annular continuation when supplied with compatible inlet position/frame and identity inlet Euclidean monodromy. Gauss–Codazzi propagates that monodromy. The inverse construction can include such a layer: on a chosen short interval take \(w(s)=\gamma\tan(k\gamma(s-s_0)+\phi)\) strictly inside \((-1,1)\), and extend it smoothly to the required waist and far constants. There \(q=-\gamma^2,\ c=\gamma/\chi\). These inlet constraints do not assert that the auxiliary simple wave is the globally constructed first mode, or that its outlet can be matched to the sphere.

## Direct size and tube tests for the initial reference

The centrally symmetric initial surface has
\[
 D=2\max\sqrt{p^2+z^2}
\]
over its upper meridian including its cylinder and pole. Its curvatures on the constructed cap are
\[
 l_0=\frac{\chi Y}{\sqrt{\chi^2+Y'^2}},\qquad
 n_0=\frac{\chi qY^3}{(\chi^2+Y'^2)^{3/2}} .
\]
Let \(B_0\) be the maximum of \(1,|l_0|,|n_0|\) on the cap and belt. For every \(0<r<1/B_0\) the signed normal map is injective for \(|v|\le r\). Orient the full meridian bottom to top. Write its parallel at signed distance \(v\) as \((p_v,z_v)=(p+v\sigma,z-vh)\). For nonpole latitudes
\[
 p_v>0,\qquad (z_v)_t=\sigma(1+v n_0)>0,\qquad
 \left.\partial_v p_v\right|_{z_v}=1/\sigma>0 .
\]
At fixed height the admissible offsets form an interval, since the two pole heights are affine in \(v\). Thus two offsets with positive radii cannot meet at that height. Points on the axis are precisely the two offset poles; their strict height order follows by integrating the positive derivative along the full meridian. A single parallel is a regular embedded surface, including the spherical poles. Every nearest point at distance at most \(r\) gives a signed normal segment; uniqueness follows. In particular \(\operatorname{reach}(F_0)\ge 1/B_0\). All formulas apply without supposing \(p\) monotone. Individual choices of \(w\) still require the stated numerical diameter and thickness inequalities to be checked; no uniform normalized margin is asserted for this infinite-dimensional class.
