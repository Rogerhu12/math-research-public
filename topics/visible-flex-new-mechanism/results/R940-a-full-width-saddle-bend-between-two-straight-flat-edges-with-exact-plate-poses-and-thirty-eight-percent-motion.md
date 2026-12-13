# A full-width saddle bend between two straight flat edges with exact plate poses and thirty-eight percent motion

**Proved.** A planar bending profile can be replaced by a strictly negative Gauss curvature strip of any prescribed finite width, with one exact metric throughout the motion. Its two straight ends retain the positions, frames and entire flat plates of the planar bending model. There are also six independent small controls of the relative plate pose at fixed metric. The curvature vanishes to high order at the straight ends.

A concrete rectangular example below has
$$
    D_0<9.96,\quad {\rm reach}\ge 1,\quad
       \delta_{\rm mat}>.38D_0,\qquad \delta_{\rm E}>.19D_0 .
$$
The varying bend has strictly negative curvature at every interior point between the plates. The metric and its curvature are fixed before taking the entire motion. The result has a boundary. In particular it does not supply the other side of a closed shell. The two straight edges do not enclose a flat disk, an important distinction in view of the [obstruction for a closed convex rim](R940-a-strictly-convex-flat-tangent-loop-cannot-have-an-exterior-saddle-collar-for-any-metric.md).

## 1. Data and metric

Fix a bend length $L>0$, a finite transverse half-width $W>0$ and an integer $p\ge3$. Put $d=x(L-x)$ on $[0,L]$. The middle curve at $y=0$ is parametrized by arclength $x$. In an orthonormal frame $T,E,N$ use
$$
 X_x=T,\qquad T_x=-kN,\qquad E_x=-mN,\qquad N_x=kT+mE .
$$
At first choose
$$
                      k=d^{p-2} A_0(x,t),\qquad m=0,                       \tag{1}
$$
where $A_0$ is a compact continuous family in $C^2[0,L]$ with a positive lower bound. The time parameter is $0\le t\le1$. This describes planar arcs with possibly large changes in total turning. A simultaneous normal reversal handles all-negative profiles. The ordinary extension is the Cartesian product with the transverse interval $[-W,W]$ in direction $E$.

Take a small constant $\epsilon>0$ and replace the metric by
$$
      g=H^2 dx^2+dy^2,\qquad H=1+\tfrac12\epsilon^2 y^2 d^{2p-2}.
$$
Continue by $H=1$ on any two prescribed finite end plates $x\le0$ and $x\ge L$. This is a $C^2$ metric and
$$
                   K=-H_{yy}/H=-\epsilon^2 d^{2p-2}/H<0
                   \qquad(0<x<L).
$$
Over the entire strip one can prescribe (1) exactly on the middle curve, keeping $y$ as unit geodesic coordinate. The fields constructed below converge in position and first two derivatives to the ordinary extension as $\epsilon\downarrow0$, uniformly over the family. For every sufficiently small **fixed** $\epsilon>0$ the result is an exact motion of $g$. In particular the middle curve and the end plates need no change in the planar version (1).

## 2. The two degenerate characteristic edges

Use $k,m,n$ for the entries of $dN$ in the orthonormal frame $(T=X_x/H,E=X_y)$ in that order. The Gauss and Codazzi equations read
$$
        kn-m^2=K,\qquad
           (Hk)_y=m_x+H_y n,\qquad (H^2m)_y=H n_x .
$$
Set $\eta=\epsilon y$ and write
$$
 \begin{split}
       k&=d^{p-2}A,\qquad m=\epsilon d^{p-1} B,\qquad
                        n=\epsilon^2 d^p C,\\
       H&=1+\tfrac12\eta^2 d^{2p-2},\qquad
                        C=(B^2-H^{-1})/A .
 \end{split}
$$
After cancellation the evolution is
$$
 \begin{split}
    A_\eta&=H^{-1}\big((p-1)d' B+d B_x\big)
                   +(H_\eta/H)(\epsilon^2 d^2 C-A),\\
    B_\eta&=H^{-1}\big(p d' C+d C_x\big)-2(H_\eta/H) B .                    \tag{2}
 \end{split}
$$
Choose $A=A_0$, $B=0$ initially, or take any compact continuous $C^2$ family $B_0$ for the more general middle mixed rate $m=\epsilon d^{p-1} B_0$. All coefficients in (2) are regular even for $\epsilon=0$ and at both ends in $x$. The principal matrix multiplying $(A_x,B_x)^{\mathsf T}$ is
$$
          \frac{d}{H}\begin{pmatrix}0&1\\-C/A&2B/A\end{pmatrix}.
$$
The variables $r_\pm=(B\pm H^{-1/2})/A$ give smooth local coordinates up to the edges. The row gradient of $r_+$ in $(A,B)$ is $(-r_+,1)/A$, a left eigenvector for $(d/H)r_-$. The other row gives the exchanged eigenvalue. Thus each of the two equations becomes
$$
              (r_\pm)_\eta=(d/H)r_\mp(r_\pm)_x
                            +f_\pm(x,\eta,r_+,r_-,\epsilon),
$$
with smooth sources where $r_+-r_->0$. The two characteristic speeds vanish at each edge, and no boundary data are needed.

For completeness, take a common small interval $|\eta|\le\eta_0$ and iterate the scalar transport equations, using the preceding pair in the speeds and sources, starting with the initial functions constant in $\eta$. Characteristics stay in $[0,L]$ by uniqueness and the factor $d$. Choose a common $C^2$ bound in $x$ larger than twice the initial bound plus one, and a compact range with $r_+-r_-$ bounded away from zero containing a neighborhood of the initial range. Under these bounds the speeds and sources have bounded first two $x$ derivatives. Differentiating each linear transport equation once and twice in $x$ and integrating along characteristics bounds the next $C^2$ norm by the initial one plus $O(\eta_0)$, with a constant depending on the chosen bounds. The zeroth-order variation from the initial functions is also $O(\eta_0)$ at each fixed $x$. This preserves the bounds for small $\eta_0$, independently of the parameter and $0\le\epsilon\le1$. Subtracting successive equations yields a contraction in supremum norm with factor $O(\eta_0)$ by the uniform bound on the first derivatives. The uniform second derivative bound gives convergence also of the first $x$ derivatives by interpolation, and the equations give convergence of the $\eta$ derivatives. This proves existence and continuous parameter dependence in $C^1$ uniformly on this interval.

Fix $\epsilon$ small enough that $\epsilon W<\eta_0$. On the middle curve the frame equations are exactly the displayed middle equations since $H=1$ and $H_y=0$. Integrate
$$
        T_y=-mN,\qquad E_y=-nN,\qquad N_y=mT+nE,\qquad X_y=E .
$$
The angular equations $T_x=-H_yE-HkN$, $E_x=H_yT-HmN$, $N_x=HkT+HmE$ and $X_x=HT$ follow by compatibility from (2) and the initial data. All normal rates vanish on $x=0,L$ and $H=1,H_y=0$ there. Each edge has constant frame, and every second derivative of $X$ vanishes there. Attach the flat plates with these edge frames, obtaining a $C^2$ family on the rectangle. The coefficients over the prescribed full width tend uniformly to $k=d^{p-2}A_0$, $m=n=0$ with $H\to1$ in $C^1$. The first-order frame equations and the position equations therefore give uniform $C^2$ convergence of the immersions with the same starting frame and position. If the planar family (1) is embedded on its closed rectangle, compactness and the uniform local immersion bounds preserve embedding.

## 3. Exact plate controls

For any open subinterval of $0<x<L$ the two middle rates have independent variations supported there, with six-dimensional endpoint rank. Here is a direct argument. In spatial coordinates an infinitesimal variation of $k$ or $m$ at a point produces a rotation of the rest of the curve about the line through $X$ with axis $E$ or $-T$ respectively. This follows by differentiating the middle frame equations and transporting the infinitesimal change through the remaining fixed evolution. The endpoint variations are the integrals of these rigid fields times the rate variations. If a linear functional on infinitesimal rigid fields kills the endpoint image, write it on translations and rotations using constant vectors $b,a$. At every point in the subinterval it follows that
$$
                        a+b\times X=\lambda N
$$
for some scalar $\lambda$, since the left side is perpendicular to both axes. Differentiate and dot with $T$ to get $\lambda k=0$. Thus the left side vanishes everywhere and $b\times T=0$ there. Since $k>0$, $T$ cannot stay parallel to one constant vector. Both $a$ and $b$ vanish.

More explicitly, in spatial rigid coordinates the six-vector for an axis $V$ through $X$ is $(V,-V\times X)$. Use the two columns $V=E,-T$ and a fixed smooth nonnegative cutoff positive on a smaller interval. The integral of the sum of their outer products against this cutoff is positive definite by the preceding argument. Take as six paired variations of $(k,m)$ the rows of this column matrix times the cutoff. These are admissible $C^2$ variations of the middle data after division by their nonzero weights. For fixed small $\epsilon>0$ the inverse function theorem in these six parameters realizes arbitrary sufficiently small prescribed changes of the endpoint frame and position. Along a compact family the Gram bound is uniform, the variations are continuous, and a uniform parameter neighborhood can be taken by the finite-dimensional inverse theorem and compactness. The transport proof accommodates the resulting small changes of the scaled data. The allowed pose variation may shrink with $\epsilon$. Only a small adjustment of an existing full motion is claimed.

## 4. A wide example

Take $p=3$, $L=3.2$, $W=1.2$, and equal flat plate lengths $(9.65-L)/2$. Put
$$
           f(x)=\frac{d}{d+10^{-6}},\qquad I=\int_0^L f(x)\,dx,\qquad
           k(x,t)=(.01+.99t)\frac{\pi}{I}f(x),\qquad m(x,0;t)=0
$$
on the middle curve. In the last display the first formula for $k$ also refers to $y=0$. Then $A_0$ has the required regularity and positive lower bound. Integrating just on $[.001,L-.001]$ gives $I>3.196$, since $d\ge .003199$ there. The ordinary product extension has normal curvature bounded by $1/a$ with $a=I/\pi>1.017$. Its initial diameter $D_{\rm cyl}$ is at most $\sqrt{9.65^2+2.4^2}<9.95$.

Use the two outermost axial marks at $y=0$. Their initial chord is at least $9.65\cos(\pi/200)>9.648$ by projection on the middle tangent. The final profile turns through $\pi$ with symmetric rate. On the bend the turn from the start is $\varphi(x)=\pi\int_0^x f/I$ and
$$
                 |\varphi(x)-\pi x/L|\le\pi (L-I)/I<.004.
$$
Indeed both the initial part and the remaining part of the integral lose at most $L-I$ from their lengths. In coordinates with the first plate horizontal the bend has net displacement perpendicular to this plate, of size at most $2L/\pi+.004L<2.06$. The two plate contributions cancel. Thus the chord change divided by two exceeds $3.794$, invariant under any rigid alignment.

For the product at the final time, the horizontal extent in the bending plane is at most $9.65/2$ by symmetry, and the other extent in that plane is less than $2.06$ by monotonicity there. The diameter is below
$$
                    \sqrt{(9.65/2)^2+2.06^2+2.4^2}<5.78 .
$$
For sufficiently small fixed positive $\epsilon$ the initial diameter is below $9.96$ and the final diameter below $5.8$. The marked chord test is unchanged, and half the diameter difference gives unmarked distance at least $(9.648-5.8)/2$. These yield the two claimed ratios.

## 5. Reach including the straight edges and corners

At all times the product profile is a simple planar arc turning monotonically by at most $\pi$. Simplicity follows also from strict increase of the coordinate in the initial bending normal direction on the open bend and the two straight extensions. We verify the following inequality for two distinct points of the product rectangle with spatial chord $D$ from the first to the second.
$$
                         2v\cdot D\le |D|^2/a.                              \tag{3}
$$
Here $v$ is any unit vector with nonpositive dot product against every feasible tangent at the first point. For the transverse interval the contribution to $v\cdot D$ is nonpositive by the endpoint signs. It suffices to prove (3) for the planar arc.

Travel from the first point to the second, reversing the parametrization and reflecting the picture if necessary, with starting tangent $(1,0)$ and increasing angle from zero to $\Delta\le\pi$. In these coordinates the planar chord $D'$ has the form
$$
      D'=a(\sin\Delta,1-\cos\Delta)
                         +\int_0^\Delta(\cos\theta,\sin\theta)\,d\mu(\theta)
$$
where $\mu$ is nonnegative and includes any straight portions. Indeed subtract $a$ times the angle differential from the arclength differential before taking the angular image. The chord has nonnegative second coordinate. Moreover $|D'-a(0,1)|\ge a$ since $(\sin\Delta,-\cos\Delta)$ has nonnegative dot product with every additional tangent. This proves (3) for both unit normal directions.

The only extra case is an initial endpoint, where the planar part of $v$ can have nonpositive first coordinate. If $D'_1\ge0$ the preceding estimates still suffice. Otherwise $\Delta>\pi/2$. Since
$$
                \sin\theta\ge(-\cos\theta)\frac{\sin\Delta}{-\cos\Delta}
                      \quad(0\le\theta\le\Delta),
$$
the extra tangents needed to cancel $a\sin\Delta$ force
$$
            D'_2\ge a(1-\cos\Delta)+a\frac{\sin^2\Delta}{-\cos\Delta}
                       =a(1-1/\cos\Delta)\ge2a .
$$
This gives (3) even for arbitrary unit $v$ in this last case.

Suppose the reach fails to be at least one for arbitrarily small positive $\epsilon$. Take a sequence tending to zero, with convergent times and pairs of nearest labels to centers of distance less than one. Write $v_i$ for the direction from the first point to the center and $D_i$ for the chord. Then $2v_i\cdot D_i>|D_i|^2$. The feasible tangent inequalities pass to a subsequential limit since every feasible coordinate direction at a limit label is feasible at nearby labels of the fixed rectangle. For distinct limiting labels this contradicts (3). For coincident labels use the Taylor formula in the coordinate segment between the two labels. Its first-order contribution to $v_i\cdot D_i$ is nonpositive. The product limit has unit coordinate speeds, orthogonal tangents, and only the profile second derivative, of norm at most $1/a$. Uniform $C^2$ convergence therefore gives
$$
                     \limsup_i 2v_i\cdot D_i/|D_i|^2\le1/a<1 ,
$$
again a contradiction. This proves the uniform reach including the boundary. Compactness also permits sufficiently small continuous endpoint adjustments of Section 3 with the same strict tests by first using any intermediate reach radius between one and $a$.
