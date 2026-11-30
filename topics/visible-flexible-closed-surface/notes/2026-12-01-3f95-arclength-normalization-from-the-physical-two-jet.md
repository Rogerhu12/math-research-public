# A complete parallel can be assigned its fixed metric coefficient using only the physical two-jet

Let \(X(s,\xi)\) be a regular \(C^2\) periodic space curve varying with a material parameter \(s\). Write
\[
U=X_\xi,\quad V=X_s,\quad B=X_{s\xi},\quad A=X_{ss},\quad C=X_{\xi\xi},
\qquad w=|U|>0,\quad T=U/w .
\]
For a fixed angular origin, let \(I(s,x)=\int_0^x w(s,\xi)\,d\xi\). Its material derivatives at fixed \(x\) are
\[
 I_s=\int_0^x T\cdot B\,d\xi,\qquad
 I_{ss}=[T\cdot A]_0^x+
 \int_0^x \frac{|B-T(T\cdot B)|^2-A\cdot[C-T(T\cdot C)]}{w}\,d\xi.
\]
Indeed \(T_s=(B-T(T\cdot B))/w\), and integration by parts transfers the angular derivative in \(T\cdot\partial_\xi A\) to \(T_\xi\). Smooth convolution on a slightly larger local parameter chart, periodic in angle, converges in \(C^2\). The positive lower speed persists on the compact interval, and the displayed right side converges uniformly. This proves the identity at the stated regularity. The endpoint term cancels for a complete period. The remaining partial derivatives are \(I_x=w,\ I_{sx}=T\cdot B,\ I_{xx}=T\cdot C\).

For an angle-independent prescribed coefficient \(g(s)>0\), put \(W(s)=I(s,2\pi)/(2\pi)\) and \(\sigma=\sqrt g/W\). Around any chosen \(C^2\) center \(O(s)\), form
\[
 Y(s,u)=O(s)+\sigma(s)[X(s,x(s,u))-O(s)],\qquad I(s,x)=uW(s).
\]
The real lift has \(x(s,u+2\pi)=x(s,u)+2\pi\) and \(x_u=W/w>0\). Hence \(|Y_u|^2=g\) at every angle. With \(P=I-uW\),
\[
 x_s=-P_s/P_x,\quad x_{ss}=-(P_{ss}+2I_{sx}x_s+I_{xx}x_s^2)/w,\quad
 x_{su}=(W'-I_{sx}x_u-I_{xx}x_s x_u)/w,\quad x_{uu}=-I_{xx}x_u^2/w .
\]
These formulas and the ordinary product and chain rules give the physical six-jet of \(Y\). For a nonconstant angular target, replace \(uW\) by \(I_\mathrm{tar}(s,u)/\sigma\), taking \(I_\mathrm{tar}=\int_0^u \sqrt{g(s,v)}\,dv\) and \(\sigma=I_\mathrm{tar}(s,2\pi)/I(s,2\pi)\). This last extension requires the target arc primitive and period to possess the stated radial derivatives. Preserving a pre-existing marked patch or seam requires agreement of the transforms there through the two-jet. A new physical image requires its own diameter, normal tube and endpoint tests.

The R395 application uses the original fixed metric, the center on the rotation axis at height \(z\), and unchanged marked neighborhoods. Its concrete evaluation is in `3f95_short_waist_exact_parallel_metric.py`, `3f95_short_waist_sixfold_parallel_refinement.py`, and the separate complete threefold-field cover. The integration by parts permits a future complete six-jet input to use the same construction without a third material derivative.
