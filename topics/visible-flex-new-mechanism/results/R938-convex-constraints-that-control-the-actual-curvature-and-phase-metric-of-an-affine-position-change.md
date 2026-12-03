# Convex constraints on the actual first and second forms of a finite Cartesian change

Let \(X\) be a regular \(C^2\) reference position on a material surface. On any regular chart write \(J=dX\), \(G=J^TJ\), and let \(\nabla^0\) be the Levi-Civita connection of \(G\). Consider a new position \(Y=X+V\), affine in the trial coefficients, with \(D=dV\) and
\[
 L=G+J^TD+D^TJ,\qquad P=(J+D)^T(J+D)=L+D^TD .
 \tag{1}
\]
All comparisons use the same material frames at labels being compared. At a pole use a regular disk chart and the appropriate differential of the material phase action. Assume \(L\) is positive definite, for instance by imposing \(L\succeq\delta G\) with a fixed \(\delta>0\). Then \(Y\) is an immersion. It need not be a normal graph. The following inner approximation applies directly to the [signed affine position changes in one ball](R938-signed-affine-Cartesian-variations-inside-a-single-global-ball.md).

## Metric and ordered material phases

Fix \(0<e<1\) and \(\phi\ge0\). Allow \(H\) to vary affinely among the positive common metrics under consideration, with identical values on a latitude after pullback by its material phase action. At all labels require
\[
 L_i\succeq(1-e)H,\qquad (J_i+D_i)^T(J_i+D_i)\preceq(1+e)H .
 \tag{2}
\]
At all ordered phase pairs \(i,j\) require
\[
 (J_j+D_j)^T(J_j+D_j)\preceq(1+\phi)L_i .                 \tag{3}
\]
Each upper quadratic inequality \(Z^TZ\preceq A\) here is a convex matrix constraint, equivalently
\[
                  \begin{pmatrix} A& Z^T\\ Z&I_3\end{pmatrix}\succeq0 .
\]
Thus (2)–(3) are jointly convex in the position coefficients and common metric for fixed tolerances. Equations (1)–(3) imply the **actual** bounds \((1-e)H\preceq P_i\preceq(1+e)H\) and \(P_j\preceq(1+\phi)P_i\). Applying (3) also in the opposite order bounds the inverse comparison. At \(V=0\) these tests introduce no discrepancy; the positive omitted term \(D^TD\) is quadratic and has zero first variation there. Only (2) is needed if the specification solely compares to a shared \(H\); (3) additionally controls the direct material comparison. Constraints at finite grids control precisely the tested tags, independently of where their maximizer moves within that grid.

## A curvature cone without a moving unit normal

Put \(W=\nabla^0 dY\), the Cartesian vector-valued covariant Hessian computed with the *fixed* connection. In coordinates
\[
 W_{ij}=Y_{ij}-\sum_a\Gamma^{0,a}_{ij}Y_a,\qquad
 (\Gamma^{0,a}_{ij})_a=G^{-1}J^T X_{ij}.
 \tag{4}
\]
This is a tensor on the material surface and is affine in \(Y\). For any true unit normal \(N_Y\) of the new immersion, its second form satisfies
\[
 II_Y(v,v)=N_Y\cdot W(v,v)
 \tag{5}
\]
because the terms subtracted in (4) are tangent to \(Y\). Given \(k>0\), impose for every material direction \(v\)
\[
                |W(v,v)|\le k\,v^T L v .                       \tag{6}
\]
For each fixed \(v\) this is a second-order cone in the coefficients. The intersection over all directions is convex. Equations (1), (5), and (6) imply \(|II_Y(v,v)|\le k\, v^TPv\) for every \(v\), or equivalently both true principal curvatures have magnitude at most \(k\). This conclusion allows either orientation and uses the actual finite change in the normal.

At the reference \(W^0(v,v)=II_X(v,v)N_X\), so (6) exactly tests the principal-curvature bound there. At any direction where \(II_X(v,v)\ne0\), its left side also has the correct first variation for \(|II_Y(v,v)|\). Differentiate \(N_Y\cdot Y_a=0\) to obtain \(\dot N\cdot X_a=-N_X\cdot V_a\); also \(\dot N\cdot N_X=0\). Resolving \(X_{ij}\) into \(J\Gamma^0_{ij}+II_{X,ij}N_X\) shows \(\dot {II}=N_X\cdot\nabla^0dV\). This is the derivative of \(|W|\) with the sign of the active normal curvature. At a zero normal curvature (6) may have a stronger directional derivative than \(|II_Y|\); such a direction has strict slack at the reference whenever \(k>0\). The excess for a finite change is the tangential component of \(W\) in the new tangent plane together with the positive \(D^TD\) discarded in (1). Reanchoring (4) at an accepted physical map removes both discrepancies at the new reference.

## Checking every tangent direction at one material point

For a specified trial, (6) is equivalent to nonnegativity of the real homogeneous binary quartic
\[
       k^2(v^T L v)^2-|W(v,v)|^2,
 \tag{7}
\]
because its unsquared right side in (6) is positive for every nonzero \(v\). For a numerical separator all angles can also be handled by a two-dimensional problem. Whiten \(L\) to the identity, transforming each component \(W^a\) by the same congruence, and set
\[
 b_0=(W_{11}+W_{22})/2,\qquad D_0=[(W_{11}-W_{22})/2,\ W_{12}] .
\]
These entries are Cartesian vectors after whitening. On the \(L\)-unit material circle, \(W(v,v)=b_0+D_0z\) with \(z=(\cos 2\theta,\sin 2\theta)\). Thus the square of its largest norm is the maximum of
\[
                  |b_0|^2+2g^Tz+z^TAz,\quad |z|=1,\qquad
                  A=D_0^TD_0,\quad g=D_0^Tb_0 .
\]
In the eigenbasis of \(A\), with eigenvalues \(a_i\), one maximizer satisfies \((sI-A)z=g\) for \(s\ge \max a_i\). For \(s>\max a_i\), solve \(\sum_i g_i^2/(s-a_i)^2=1\). In the endpoint case \(g\) vanishes on the top eigenspace and the square sum on the strictly smaller eigenspaces at \(s=\max a_i\) is at most one. Fill the remaining norm in the top eigenspace. This includes \(A\) scalar and \(g=0\). Existence follows by monotonicity of the scalar equation in the other cases. For the resulting \(z\), subtracting its objective from that of any other unit \(z'\) gives \(-(z'-z)^T(sI-A)(z'-z)\le0\), proving global maximality. Taking a half-angle gives a material direction for (6). If the norm exceeds its bound, its supporting covector is \(W(v,v)/|W(v,v)|\); this supplies an affine cut even for a prospective finite step.

## A convex sufficient condition for the finite signed support

Here \(A\) denotes a fixed symmetric positive definite Cartesian matrix, such as \(\operatorname{diag}(1,1,.23)\). Fix a desired normal-tube radius \(r>0\) and a positive margin \(\sigma\). At each point choose a number \(0\le\tau<1\), fixed in the current convex problem, and put \(\eta_N=\sqrt{2-2\sqrt{1-\tau^2}}\). It suffices to impose the two convex constraints
\[
 \begin{split}
 \|D G^{-1/2}\|_{\rm op}&\le\tau,\\
 N_X\cdot A(Y-rN_X)&\ge
 \sigma+\eta_N|A(Y-2rN_X)|+r\lambda_{\max}(A)\eta_N^2 .
 \end{split}                                                   \tag{8}
\]
The first is a spectral-norm constraint. It makes every \(J+sD\), \(0\le s\le1\), regular. For the consistent orientation on that path, the unit new normal satisfies
\[
 \|N_Y^T J G^{-1/2}\|=\|N_Y^T D G^{-1/2}\|\le\tau.
\]
The columns of \(JG^{-1/2}\) are an orthonormal tangent pair at \(X\), so the left side is the sine of the angle between the two normals. Along the entire path the angle stays below \(\pi/2\) by continuity and the same bound with \(s\tau\). Thus \(|N_Y-N_X|\le\eta_N\). For \(b=N_Y-N_X\), the exact identity is
\[
 N_Y\cdot A(Y-rN_Y)=N_X\cdot A(Y-rN_X)
           +b\cdot A(Y-2rN_X)-r\,b\cdot A b .
\]
Equation (8) therefore gives \(N_Y\cdot A(Y-rN_Y)\ge\sigma\). It is a conservative sufficient test; the independently evaluated true normal may give a larger margin. A spatially varying \(\tau\) is permitted provided it is fixed as data. A region where \(V=0\) can use \(\tau=0\).

When the closed material sphere, orientations, regular polar charts and other hypotheses of the [transverse-flow theorem](R938-a-transverse-flow-certifies-the-entire-signed-normal-tube-of-a-closed-surface.md) hold, (6) with \(k\le1/r\) and (8) on the entire material give the true two-sided tube of radius \(r\). Indeed for \(|s|<r\) the parallel map is regular and \(N_Y\cdot A(Y+sN_Y)\ge\sigma\), since its derivative in \(s\) at fixed material point is \(N_Y\cdot A N_Y>0\). The flow theorem gives a single embedded sphere at every offset and disjoint normal fibers across offsets. Combining with a continuous \(D\le10r\) provides the corresponding reach fraction. These are conditions on one full position. A finite feasible cone computation gives no continuous certificate by itself. Failure of an inner approximation leaves open maps for which the discarded terms matter.
