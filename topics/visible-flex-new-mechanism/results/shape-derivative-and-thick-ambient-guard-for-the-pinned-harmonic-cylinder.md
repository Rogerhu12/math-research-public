# Shape derivative of the pinned harmonic cylinder and preservation of a thick reference

Let \(A\) be the oriented annulus obtained by cutting a smooth embedded torus along a prescribed material curve. Its two boundaries remain labelled. Let \(H\) solve \(\Delta_g H=0\) with constant values \(0,1\) on the two respective rims. In the smooth pinning theorem the complete marked Killing equation, together with the true collar and rim assumptions, is
\[
                 \log |dH|_g^2=B(H)
\]
for an unknown one-variable function \(B\). The derivatives below apply wherever \(|dH|>0\). A positive Cartesian finite-element disk chart supplies physical labels for a finite comparison of this equation. The finite comparison alone does not establish the smooth hypotheses.

## Differentiation on the whole physical annulus

Hold the parameterized rims fixed. Set \(G^{ij}=\sqrt{\det g}\,g^{ij}\). For a variation \(g_t\), \(k=\partial_t g|_0\), the marked solution \(\dot H\) has zero boundary data and satisfies
\[
 \partial_i(G^{ij}\partial_j\dot H)=-\partial_i(\dot G^{ij}\partial_j H),\qquad
 \dot G=\sqrt{\det g}\bigl(\tfrac12\operatorname{tr}(g^{-1}k)g^{-1}-g^{-1}kg^{-1}\bigr).
\]
This follows by differentiating the Dirichlet weak equation, whose homogeneous Dirichlet operator has an inverse. No commutation with a guessed longitudinal flow is used. With \(w=\nabla H\) and \(v=w/|w|\),
\[
 \partial_t(\log |dH|^2-B(H))=
 \frac{2\,d\dot H(w)}{|w|^2}-k(v,v)-B'(H)\dot H-\dot B(H).
\]
Equivalently the variation of \(\log |dH|^{-2}\) changes the signs of the first two terms.

Take the convention \(S=-D n,\ {\rm II}(X,Y)=g(SX,Y)\) and a normal velocity \(u n\). Then \(k=-2u\,{\rm II}\). In orthonormal coordinates at an interior point choose \(e_2=v\), write \(\xi=(\xi_1,\xi_2)\ne0\), and let \(J\) rotate by \(\pi/2\). Freeze smooth geometry and write \(T=S-(\operatorname{tr} S)I/2\). The order minus one principal part of \(\dot H\) on a mode with covector \(\xi\) is
\[
             \frac{2i\langle\xi,Tw\rangle}{|\xi|^2}\,u .
\]
Thus the order zero interior principal symbol of \(u\mapsto\partial_t\log|dH|^2\), also of the fixed-profile residual, is
\[
 2{\rm II}(v,v)-4\frac{\xi_2\langle \xi,Tv\rangle}{|\xi|^2}
            =\frac{2{\rm II}(J\xi,J\xi)}{|\xi|^2}.
\]
To verify the last sign, for \(S=\left(\begin{smallmatrix}a&b\\b&c\end{smallmatrix}\right)\) the numerator is \(2(c\xi_1^2-2b\xi_1\xi_2+a\xi_2^2)\). The \(B'(H)\dot H\) term has lower order. This computation treats \(B\) as an independent one-dimensional unknown. It gives ellipticity at a definite point and characteristic directions at an indefinite point. It supplies no global inverse across mixed curvature.

## Physical finite-element formula

On each oriented nondegenerate affine face with edges \(E=(x_1-x_0,x_2-x_0)\) as columns, let \(g_f=E^TE,\ a_f=|E_1\times E_2|/2\). Let \(D\) be the \(3\times2\) matrix whose rows are \((-1,-1),(1,0),(0,1)\). The local stiffness is \(a_f Dg_f^{-1}D^T\). For a fixed ambient displacement column \(U\),
\[
 k_f=E^T\dot E+\dot E^TE,\quad
 \dot K_f=a_fD\{\tfrac12\operatorname{tr}(g_f^{-1}k_f)g_f^{-1}-g_f^{-1}k_fg_f^{-1}\}D^T.
\]
Using the same input vertices on the duplicate rims, solve on free vertices \(I\)
\[
       K_{II}\dot H_I=-(\dot K H)_I,\qquad \dot H_{\partial A}=0.
\]
Let \(h=(H_1-H_0,H_2-H_0)^T,\ q=g_f^{-1}h\). For every nonzero physical face gradient, the finite Jacobian row is
\[
 \frac{2\dot h^T q-q^Tk_fq}{h^Tq}
       -B'(\bar H_f)\overline{\dot H}_f-\dot B(\bar H_f).
\]
The bars are face vertex means. The implementation verifies the fixed-profile columns by solving both perturbed Dirichlet equations before testing nonlinear changes. It recomputes face areas and refits the profile on every accepted trial. A single right-hand side for each control uses the shared Dirichlet factorization. An orientable continuous PL chart, a facewise approximate conjugate, and a smooth conformal diffeomorphism are distinct objects. In particular the conjugate fit reports all signed face orientations and the pointwise variation of the phase discrepancy at the two marked rims.

## A uniform reach guard for an ambient step

Let \(M\) be a closed embedded \(C^{1,1}\) surface of reach at least \(R>0\). Let \(\Phi_t(x)=x+tW(x), 0\le t\le1\), with global \(\|DW\|\le a<1,\ \operatorname{Lip}(DW)\le b\). Then all \(\Phi_t\) are injective, and
\[
     \operatorname{reach}\Phi_t(M)\ \ge\
     \frac{(1-ta)^2}{(1+ta)/R+tb}\ \ge\ \frac{(1-a)^2}{(1+a)/R+b}.
\]
Indeed \(|\Phi_t y-\Phi_t x|\ge(1-ta)|y-x|\). The distance of the chord to \(D\Phi_t(x)T_xM\) is at most \((1+ta)\operatorname{dist}(y-x,T_xM)+tb|y-x|^2/2\). Apply the tangent-chord characterization of reach before and after the deformation. This argument controls the underlying continuous reference surface and needs its reference \(R\). Individual PL triangles have edges and their polyhedral union need not have positive reach.

For the compact fields \(W=\sum_j z_j\psi_j n_j\), \(|n_j|=1\), \(\psi_j=(1-|x-x_j|^2/r_j^2)_+^4\),
\[
 a\le 2\sum_j|z_j|/r_j,\qquad b\le 8\sum_j|z_j|/r_j^2.
\]
Writing \(t=|x-x_j|^2/r_j^2\), the gradient norm is \(8\sqrt t(1-t)^3/r_j\). Its maximum is attained at \(t=1/7\) and is less than \(2/r_j\). The radial and tangential Hessian eigenvalues are \(-8(1-t)^2(1-7t)/r_j^2\) and \(-8(1-t)^3/r_j^2\). Their absolute values are at most \(8/r_j^2\): the positive lobe uses \(\max_{[1/7,1]} (1-t)^2(7t-1)=32/49\). The extension by zero is \(C^3\).

## Keeping the reference diameter for every intermediate time

Write \(K_o\) for the old compact half-shrink skin solid. For probabilities \(\lambda_i\) and \(\bar c=\sum\lambda_i c_i\), its defining function is
\[
 S(x)=\min_{\lambda\in\Delta}\left\{|x-\bar c|^2+
    \tfrac12\sum_i\lambda_i|c_i-\bar c|^2-\sum_i\lambda_i q_i^2\right\},
 \qquad K_o=\{S\le0\}.
\]
The weights used as regular-triangulation powers are \(2q_i^2\). Reducing some \(q_i^2\) with fixed centers increases every objective and gives the new solid \(K\subset K_o\). The singleton \(\lambda=e_i\) yields exactly \(|x-c_i|^2-q_i^2\). Thus if the old original squared weights are \(\ge q_0^2>0\), every \(\overline B(c_i,q_0)\subset K_o\). Hence
\[
      \operatorname{conv}\{c_i\}+\overline B(0,q_0)\subset\operatorname{conv}K_o .
\]
For each field choose an explicit \(y_j\in\operatorname{conv}\{c_i\}\). Suppose
\[
       \max_j \bigl\{|x_j-y_j|+r_j\bigr\}+\sum_i |z_i|< q_0 .
\]
For a moved point of \(K\), choose any contributing support \(j\). Its entire displacement segment has distance \(<q_0\) from \(y_j\); every unchanged point lies in \(K_o\). Thus \(\Phi_t(K)\subset\operatorname{conv}K_o\) and all diameters are bounded by the old one. A full-dimensional compact solid and its boundary have the same diameter, since a pair achieving positive diameter must lie on the boundary. Taking a convex hull preserves diameter. The numerical implementation constructs \(y_j\) from the original-center centroid and three original sites using stored nonnegative barycentric coefficients. The implementation measures the distance from every field center to the sampled genuine core and to the actual polygonal rim separately. For the latter it subtracts half the maximum rim edge length from the distance to the nearest rim vertex. Subtracting the support radius leaves an additional .005 neighborhood of the whole physical rim fixed. These two curves can differ.

In the present data the old exact frozen finite diameter upper endpoint is \(2.194512477457525\). The new reference after the legal continuous-label weight caps is a different finite skin. Its reach in the proposed calculation is recomputed in floating point. Applying a rigorous numerical reach conclusion to the modified reference needs an oriented bound for that reference and for the support inequalities. A finite mesh cut can differ from the true ribbon, so the certified true-ribbon registration does not automatically transfer through these finite shape updates.
