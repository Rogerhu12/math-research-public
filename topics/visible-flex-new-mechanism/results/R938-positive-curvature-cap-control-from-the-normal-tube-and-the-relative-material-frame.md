# Positive-curvature cap control from the full normal tube and the relative material frame

The caps of a closed flexible surface may translate and rotate independently. The estimate below controls their remaining shape change without fixing a cap point in the ambient space. It applies to an actual common metric, including at only \(C^2\) immersion regularity. A second formula treats two actual, unequal first forms using their complete second jets. The formulas do not infer curvature or connection control by differentiating a \(C^0\) metric error.

## 1. A common metric and one relative frame

Let \(X,Y:C\to\mathbb R^3\) be \(C^2\) immersions of the same connected material cap with first form \(g\). Choose continuous unit normals so that the two second forms on a positive-curvature part are positive definite. Write \(S_X,S_Y\) for their shape operators in the convention
\[
 \mathrm{II}_X(v,w)=\langle n_X,\nabla^{\mathbb R^3}_v dX(w)\rangle
                 =g(S_Xv,w),
 \qquad dn_X(v)=-dX(S_Xv),
\]
and use the same convention for \(Y\). These choices can be made on each connected cap where \(K_g>0\). They allow either component of the ambient orthogonal group. For a continuous deformation starting from \(X\), with positive \(K_g\) throughout the cap, the sign cannot change.

There is a unique orthogonal field \(Q\) taking \(dX\) to \(dY\) and \(n_X\) to \(n_Y\). It is \(C^1\); its determinant is constant. The common-connection calculation in [the relative-rotation result](R940B-the-exact-part-of-a-rotated-material-differential-and-its-whole-sphere-error.md), or direct differentiation of these two frame identities, gives
\[
 \|dQ(v)\|_{\rm op}=|(S_Y-S_X)v|_g.                 \tag{1}
\]
To check the equality, \(Q^t dQ(v)\) has zero tangential block and normal row \(g((S_Y-S_X)v,\cdot)\). A skew matrix with this block structure has operator norm equal to the norm of that row. Thus (1) does not differentiate either second form.

Fix one root label \(o\), put \(Q_o=Q(o)\), and choose \(a=Y(o)-Q_oX(o)\). On a \(g\)-unit-speed path \(\gamma:[0,\ell]\to C\) from \(o\) to \(p\), let \(e(s)\) bound \(\|S_Y-S_X\|_{\rm op}\) at \(\gamma(s)\). Integration of (1), followed by integration of the actual position differential, yields
\[
\begin{split}
 |Y(p)-Q_oX(p)-a|
 &\le \int_0^\ell\|Q(\gamma(s))-Q_o\|_{\rm op}\,ds\\
 &\le \int_0^\ell(\ell-s)e(s)\,ds.                 \tag{2}
\end{split}
\]
The frame and translation in (2) are the same for every endpoint reached from \(o\). For a uniform bound \(e\) and paths of length at most \(L\), the entire cap therefore lies within \(eL^2/2\) of that one registered reference cap, with the same material labels. One may replace the inner accumulated frame bound by its minimum with \(2\) if that gives a smaller estimate. No minimizing-path uniqueness is required.

## 2. What positive curvature and reach supply

Suppose the image of \(Y\) is part of a closed \(C^2\) embedded surface of reach at least \(\tau>0\). Its absolute principal curvatures are at most \(\tau^{-1}\). Since the chosen \(S_Y\) is positive and \(\det S_Y=K_g>0\), it obeys the two operator inequalities
\[
                 \tau K_g I\preceq S_Y\preceq\tau^{-1}I .
\]
Consequently an explicit choice in (2) is
\[
 e(p)=\max\{\tau^{-1}-\lambda_{\min}(S_X(p)),
                \lambda_{\max}(S_X(p))-\tau K_g(p)\}.            \tag{3}
\]
If an immersion with the stated hypotheses exists, this maximum is nonnegative. Both quantities have dimensions of inverse length. The inequality follows by subtracting \(S_X\) in the Loewner order; its eigenvectors need not agree with those of \(S_Y\). A negative principal curvature of \(Y\) is not silently discarded: its sign must first be chosen consistently as in the first section. If \(K_g\) vanishes or changes sign, the positive-cap conclusion (3) is not used there.

For a genuine spherical cap of radius \(R\), \(S_X=R^{-1}I\) and \(K_g=R^{-2}\). The hypotheses force \(\tau\le R\), and
\[
 e=\frac1{\tau}-\frac1R.
\]
For a hemisphere, use its material pole as \(o\). Its radial geodesics have length at most \(\pi R/2\), so (2) becomes
\[
 \max_{p\in C}|Y(p)-Q_oX(p)-a|
       \le\frac{\pi^2R(R-\tau)}{8\tau}.                        \tag{4}
\]
For \(R=21/200\) and \(\tau=47/500\), the coefficient in (4) is \(231\pi^2/150400<2/125\), using \(\pi^2<10\). The same upper bound holds for a smaller round cap of radius between \(\tau\) and \(21/200\), with root-to-boundary distance at most its hemispherical radius. In the endpoint case \(\tau=R\), the cap is rigid relative to its root frame.

The [helical reference](R938-a-thick-helical-sphere-and-a-plane-turn-with-the-same-labelled-curvature-and-area-form.md) uses these \(R,\tau\). Formula (4) applies on its genuine spherical portions when the common metric and the stated normal tube are proved. Its narrow rounded joining pieces and its finite Cartesian primitive require their own actual first and second forms. A whole cap cannot be declared spherical merely from its radius parameter. Bound (2) can include a joining segment if a valid bound \(e(s)\) is supplied there.

Each cap has its own root frame. Thus (4) leaves the relative translations and rotations of the two caps free. It is a bound on their nonrigid remainder, not an upper bound on the displacement of the entire closed sphere. It can guide a full physical solve containing independent cap poses and free Cartesian corrections.

## 3. Two actual first forms and the complete second-jet correction

Now let \(h=Y^*e\) be any positive definite first form. Put
\[
 U=(g^{-1}h)^{1/2},
 \qquad h(v,w)=g(Uv,Uw).
\]
The positive square root is self-adjoint for \(g\), and \(C^1\) because \(X,Y\) are \(C^2\) immersions. Define the orthogonal field by
\[
       Q\,dX=dY\,U^{-1},\qquad Qn_X=n_Y .
\]
The operator \(S_Y\) is now defined using \(h\). For a material direction \(v\), set
\[
\begin{split}
 B_v w&=U\nabla^h_v(U^{-1}w)-\nabla^g_vw,\\
 D_v&=US_Yv-S_Xv .
\end{split}
\]
The first expression is tensorial in \(w\), and \(B_v\) is skew-adjoint for \(g\): both connections in that expression preserve the same transported inner product \(g\). Differentiating the defining frame relation gives a skew \(3\)-dimensional matrix with tangent block \(B_v\), normal row \(g(D_v,\cdot)\), and the opposite normal column. In two tangent dimensions its operator norm is
\[
           b(v)=\|dQ(v)\|_{\rm op}
               =\sqrt{\|B_v\|_{\rm op}^2+|D_v|_g^2}.           \tag{5}
\]
This identity uses the actual first and second derivatives of the two positions.

For clarity, every term in \(B_v\) can be obtained without taking a third spatial derivative. If \(C(v,w)=\nabla^h_vw-\nabla^g_vw\), then
\[
 B_v=-(\nabla^g_vU)U^{-1}
                 +U C(v,U^{-1}\,\cdot).
\]
The connection difference is determined by
\[
 2h(C(v,w),z)
 =(\nabla^g_vh)(w,z)+(\nabla^g_wh)(v,z)-(\nabla^g_zh)(v,w).
\]
Finally \(\nabla^g_vU\) is the unique solution of the Sylvester equation
\[
 U(\nabla^g_vU)+(\nabla^g_vU)U=\nabla^g_v(g^{-1}h).
\]
Both first forms are \(C^1\), their positive eigenvalues keep this equation nonsingular, and all entries on its right are obtained from the Cartesian two-jets.

On the same root paths as before let \(u(s)=\|U-I\|_{\rm op}\) and let \(b(s)\) be the value in (5) for their unit tangent. Since
\[
 dY(v)-Q_o dX(v)
   =(Q-Q_o)dX(v)+QdX((U-I)v),
\]
one obtains the finite-error version
\[
 |Y(p)-Q_oX(p)-a|
       \le \int_0^\ell u(s)\,ds
            +\int_0^\ell(\ell-s)b(s)\,ds .                    \tag{6}
\]
In particular, a genuine bound \((1-\eta)g\preceq h\preceq(1+\eta)g\), \(0\le\eta<1\), supplies \(u\le1-\sqrt{1-\eta}\). It supplies no bound on \(B_v\) by itself. A continuous bound in (6) needs the actual connection and shape terms, enclosed on the entire path family or otherwise integrated with justified errors. Finite second-jet samples or a finite best cap pose alone are not such an enclosure. At \(h=g\), (5) and (6) reduce exactly to (1) and (2).
