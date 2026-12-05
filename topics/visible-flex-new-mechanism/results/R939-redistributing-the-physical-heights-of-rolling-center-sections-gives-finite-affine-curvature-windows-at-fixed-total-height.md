# Redistributing the physical heights of rolling-center sections at fixed endpoint height

**已证明。** Fix a smooth family of convex horizontal sections represented by their center supports $H(Z,\phi)$. Retain each horizontal section exactly and move it to the new world height $\zeta=f(Z)$ with $l=f'>0$. Two genuine hard regions are preserved by taking $f(Z)=Z$ there. Write $p=H_Z$, $k=H_{ZZ}$, $b=H_{Z\phi}$ and $\rho=H+H_{\phi\phi}>0$. The actual new center support is $\widetilde H(\zeta,\phi)=H(f^{-1}(\zeta),\phi)$. Its height derivatives are $p/l,(kl-pl')/l^3$ and $b/l$ for $\widetilde H_\zeta,\widetilde H_{\zeta\zeta},\widetilde H_{\zeta\phi}$ respectively. The complete horizontal radius is still $\rho$. In particular center translations that were noncollinear at three true heights remain noncollinear.

For the outward shape operator sign $S_C=dN$, the condition $S_{\widetilde C}\ge-B I$, $B>0$, is equivalent at this point to
$$
 k l-p l'\ \le\
 B\left[(l^2+p^2)^{3/2}+
 \frac{b^2 l}{l/\sqrt{l^2+p^2}+B\rho}\right].                          \tag{1}
$$
This follows by substitution into the [exact center Schur bound](R939-a-sharp-one-sided-center-curvature-window-and-a-convex-finite-step-control-both-normal-ball-signs-of-a-closed-rolling-surface.md). For a selected real $y$ set
$$
 F_y(l)=(l^2+p^2)^{3/2}
    -y^2\frac{l^2}{\sqrt{l^2+p^2}}+(2by-B\rho y^2)l .
$$
The bracket in (1) is $\max_yF_y(l)$. Let $l\in[L,U]$ with $0<L<U$. If $2p^2\le L^2$ every $y$ gives convex $F_y$. When $2p^2>L^2$, convexity holds on this entire interval whenever
$$
 y^2\le\frac{3(2L^2+p^2)(L^2+p^2)^2}{p^2(2p^2-L^2)}.                  \tag{2}
$$
In fact the second derivative of $l^2/\sqrt{l^2+p^2}$ is $p^2(2p^2-l^2)/(l^2+p^2)^{5/2}$, while that of $(l^2+p^2)^{3/2}$ is $3(2l^2+p^2)/\sqrt{l^2+p^2}$. In the range $l^2<2p^2$ the bound in (2) is increasing with $l$. A uniform choice $|y|\le2L$ is also valid. For $t=p^2/L^2>1/2$ the required inequality follows from $3(2+t)(1+t)^2-4t(2t-1)=3t^3+4t^2+19t+6>0$.

Thus, at any old $l_*>0$ in the interval, the following affine inequality suffices for the full finite change in the unknown height field and its derivative:
$$
 k l-p l'\le B\big[F_y(l_*)+F'_y(l_*)(l-l_*)\big].                   \tag{3}
$$
With $y=b/(l_*/\sqrt{l_*^2+p^2}+B\rho)$ the right hand side has the exact value and first variation at $l_*$. If (2) limits this choice, clipping $y$ to its permitted interval gives a sufficient bound. Taking $y=0$ gives the stronger scalar window without a mixed-angular contribution. These are finite sufficient controls at each specified point. Verifying (1) or (3) over the whole continuous height and angle range still requires a coverage argument.

A positive B-spline for $l$ with coefficients in $[L,U]$ obeys that interval constraint globally. Its primitive, fixed at the lower end, preserves the second true height precisely when $\int(l-1)\,dZ=0$. This is a single linear equation in the coefficients. Choosing the speed equal to one on open terminal intervals retains both true collars and all their spatial derivatives. The resulting curve of center surfaces is a physical change of the shape in $\mathbb R^3$. Its outer support, outer immersion, tube, diameter and material metric follow from the new center. For $B=1/(r_0+r)$ and a height interval attached to a closed positive-flow center satisfying the same bound, (1) controls the signed tube of the outer surface $C+r_0N$ up to open radius $r$. The [registered orbit two-jet](R939-the-real-outer-surface-has-two-registered-spatial-derivatives-in-flow-coordinates-even-where-its-height-folds.md) recovers its material metric through physical height folds.
