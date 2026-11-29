# R874. Two positive-curvature strips on the actual R870 shoulder force the two end translations to coincide

The fixed closed R870 initial sphere and its moving full cap disks satisfy every cap-to-cap length comparison in that result. Its prescribed nonzero-phase end poses nevertheless have no simultaneous exact \(C^2\) extension over just one of its curved shoulders. The obstruction uses an open two-dimensional part of the middle turn. It requires no choice of the missing central or shoulder traces.

## The material rectangles and their common boundary

Use the upper planar graph of the reference section, parametrized from left to right with signed arclength \(s\in(-S,S)\), \(S=2.30\), and the positive axial shoulder. If \(\beta(s)\) denotes its tangent angle, reflection of the right graph gives
\[
 \beta(s)=\operatorname{sgn}(s)\,.04S_5(|s|/S),\qquad
 \kappa(s)=-{.04\over S}S'_5(|s|/S)<0\quad(0<|s|<S).
\]
The midpoint has \(\kappa(0)=0\). Here \(S'_5(v)=30v^2(1-v)^2\). Write \(L_1=.21\pi/2+10^{-6}\) and \(L_a=.21(1.2)+10^{-6}\). Fix the same open interval of actual meridional arclength on both sides,
\[
               J=(L_1+L_a/3,\ L_1+2L_a/3).
\]
It lies strictly in the constant-speed part of the *second* turn. There \(\alpha'=1/.21,\ \pi/2<\alpha<\pi/2+1.2<\pi\). The signed choice of orientation has no effect on the intrinsic curvature.

For \(X_0(s,u)=(q(s)+d(u)j(s), B+p(u))\) with axial coordinate written last, \(d'=\sin\alpha,\ p'=\cos\alpha\), let \(U=1-\kappa d>0\). The metric is \(U^2ds^2+du^2\). Its curvature is \(-U_{uu}/U=\kappa\alpha'\cos\alpha/U\); this follows directly from \(\Gamma^s_{su}=U_u/U,\ \Gamma^u_{ss}=-UU_u\), or from the Jacobi equation for the radial geodesics. It is strictly positive on each full rectangle
\[
                 Q_-=(-S,0)\times J,\qquad Q_+=(0,S)\times J .
\]
It vanishes on their common material limiting curve \(\{0\}\times J\). Both \(g\) and \(X_0\) are smooth on each open rectangle. The curvature need not be uniformly positive all the way to its edge.

The R870 prescribed right rigid region contains all original material with \(q_x\ge2.27\). Since \(q_x(S)\ge2.30\cos(.04)>2.298\) and \(q_x\) is strictly increasing, this region contains a nonempty *open set* of \(Q_+\). By reflection the left rigid region contains a nonempty open set of \(Q_-\). Denote their registered translations at phase \(t\) by \(T_\pm\), with \(T_+=0\). Only their differences will enter the argument.

## Why the rigidity assertion applies at the actual spatial \(C^2\) regularity

We give the regularity details so that the \(C^{2,1}\) hypothesis of the published positive-curvature continuation theorem is used with its actual meaning. The open-set version in R848 also suffices. Suppose \(X\) is a \(C^2\) exact isometric immersion of a smooth planar material chart of strictly positive intrinsic curvature. Fix a point. Locally the image is a graph \(Z=f(X_1,X_2)\) over its tangent plane. The projection from the material chart and its inverse \(r\) are \(C^2\). By the Gauss equation the graph has positive determinant of its second fundamental form. Reverse the graph height direction if necessary. On a relatively small ball \(D^2 f\) is then positive definite with both eigenvalues bounded above and bounded away from zero. The graph curvature formula gives, in these planar coordinates,
\[
      \det D^2f=A(X_1,X_2),\qquad
      A=(K_g\circ r)(1+|Df|^2)^2 .
\]
In particular \(A\) is positive and \(C^1\) there. The Gauss equation at \(C^2\) can equivalently be used weakly: for a \(C^2\) immersion its orthonormal tangent frame and normal are \(C^1\). Alternating the exterior derivatives of its moving-frame connection forms gives the curvature form and the product of its two continuous second-form columns in distributions. The connection of the given smooth metric yields its smooth curvature form, hence the continuous extrinsic and intrinsic curvatures agree pointwise.

For completeness use the planar partial Legendre coordinates \((\xi,\eta)=(f_1(X_1,X_2),X_2)\). Their inverse is \(C^1\) because \(f_{11}>0\). Put \(w=X_1\xi-f\). Direct differentiation gives
\[
 w_\xi=X_1,\quad w_\eta=-f_2,\quad w_{\xi\xi}=1/f_{11},\quad
 w_{\eta\eta}=-\det(D^2 f)/f_{11}.
\]
Thus \(w\in C^2\) and \(w_{\eta\eta}+\widetilde A w_{\xi\xi}=0\), where \(\widetilde A=A(w_\xi,\eta)\) is positive and \(C^1\). On each smaller ball this is a uniformly elliptic linear equation with Hölder coefficients. Interior Schauder regularity gives \(w\in C^{2,\gamma}\) there, for any fixed \(0<\gamma<1\). Inverting \((w_\xi,\eta)\) and using \(Df=(\xi,-w_\eta)\) gives \(f\in C^{2,\gamma}\). The original \(r\) is \(C^2\), so \(K_g\circ r\) is \(C^2\) and the expression for \(A\) now gives \(A\in C^{1,\gamma}\) locally. Its composition with \((w_\xi,\eta)\) is also \(C^{1,\gamma}\). The higher interior Schauder estimate, equivalently the difference-quotient estimate applied once to this same linear equation, gives \(w\in C^{3,\gamma}\) on a smaller ball. The same inverse formula gives \(f\in C^{3,\gamma}\).

The graph second form therefore has \(C^1\) entries. Pulling it back by the original \(C^2\) tangent-plane projection gives a \(C^1\) material second form \(b_{ij}\). The material Gauss formula
\[
                X_{ij}=\Gamma^k_{ij}X_k+b_{ij}n
\]
has \(C^1\) right-hand side: the Christoffel symbols of the given metric are smooth and \(n\in C^1\). Thus the original material immersion is locally \(C^3\), in particular locally \(C^{2,1}\). This proof is entirely interior to \(K>0\). No regularity gain at the seam or at any parabolic or hyperbolic point has been used. For the original partial-Legendre formulas and elliptic method see §2 of J. Liu, *Interior \(C^2\) estimate for Monge–Ampère equation in dimension two*, Proc. Amer. Math. Soc. 149 (2021), 2479–2486, https://doi.org/10.1090/proc/15459 . The linear interior Schauder regularity here is the classical local estimate and its first higher-order version, as in D. Gilbarg and N. Trudinger, *Elliptic Partial Differential Equations of Second Order*, Chapter 6.

If an exact immersion agrees with \(X_0+T\) on an open set of a connected positive-curvature chart, it agrees on the whole chart. Indeed on a small disk common to both at a boundary point of their open agreement set, their mean-curvature vectors have the same orientation on the disk: for positive curvature the sign of the second form relative to the material orientation cannot vanish, and they agree on the open overlap. Now apply M. Ghomi and J. Spruck, *Rigidity of nonnegatively curved surfaces relative to a curve*, Theorem 1.1, IMRN 2020, 5387–5400, to a smooth curve segment contained in this overlap. Both maps have the required \(C^{2,1}\) regularity on a smaller disk by the preceding argument. The theorem makes them agree on that disk. This proves the assertion by continuation, equivalently by applying the theorem along relatively compact disks in the chart. Their published paper explicitly gives both the orientation and regularity hypotheses on page 1. https://ghomi.math.gatech.edu/Papers/rigidity.pdf

## The seam rules out each prescribed nonzero phase

Suppose a continuous immersion \(X\), \(C^2\) and exactly isometric on the two rectangles, extends the two specified true end poses on their intersections with those rectangles. Apply the preceding result to the left and right separately. On the *entire* corresponding open rectangles it gives
\[
               X|_{Q_-}=X_0+T_-,\qquad X|_{Q_+}=X_0+T_+ .
\]
For any \(u_0\in J\), take the two one-sided limits at \(s=0\). They refer to the identical original material point and identical \(X_0(0,u_0)\). Ordinary continuity already forces \(T_-=T_+\).

In R870 their horizontal difference has magnitude
\[
           \delta=D_x(a_L)+D_x(a_R),\qquad
           D_x(a)=\int_{\text{one real port}}\bigl(1-\cos(aP(x))\bigr)\,dx .
\]
The pulse \(P\) has a plateau of positive real length, and \(0\le a\le1\). Hence \(D_x(a)>0\) whenever \(a>0\). At every \(0<t\le.45\), both amplitudes are positive, and on \([.45,.9]\) the left amplitude equals one. Thus \(\delta(t)>0\) throughout \(0<t\le.9\), contradicting the necessary equality of the two translations. This rules out even a single such exact phase with the R870 two end poses, including arbitrarily small positive phases. Isometry on the other three shoulders, cap data, the grip size and the requested thick tube play no role in this contradiction.

The positive conclusions of R870 for its actual solved subset and all cap-to-cap material pairs still hold. An estimate solely on relative Gram error does not control derivatives of the metric or supply an elliptic unique-continuation estimate with an explicit error constant. Consequently the argument gives no numerical lower bound against the tolerance \(10^{-6}\). The obstruction depends on the specific end prescriptions and the positive strips reaching their shared material limit. An altered angular or meridional metric, or a different assignment of the two physical end motions, requires a new analysis.
