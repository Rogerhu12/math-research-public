# One frozen scalar potential controls the true metric and the six Cartesian derivatives on a full periodic negative shoulder

Let $I=[0,T]$, $u\in\mathbb R/(2\pi\mathbb Z)$ and $g=dt^2+p(t)^2du^2$, where $p\in C^2(I)$ is positive, $p(0)=1$ and $p'(0)=0$. At $t=0$ take a closed, unit-speed, smoothly marked planar waist $\gamma$, a constant vertical unit vector $T_0$, $e_0=\gamma'$, and $N_0=T_0\times e_0$. Write $e_0'=\kappa_w N_0$. The physical height of $\gamma$ is retained. The construction below needs $\kappa_w\in C^1$ and continuous spatial derivatives of the scalar input through order three. The smooth waists in this task satisfy these hypotheses.

Choose a periodic real $F(t,u)$ with $F(0,\cdot)=0$, continuous in $C^3$ with a continuous first time derivative in $C^3$. Define, with $v=p'$,
$$
 H(t,u)=\int_0^t F(s,u)/p(s)^2\,ds,\qquad
 J(t,u)=\int_0^t v(s)F_t(s,u)/p(s)\,ds,
$$
$$
 L=\kappa_w+H_{uu}+J,\qquad m=F_u/p^2,\qquad
 \ell=L/p,\qquad n=F_t/p .
$$
Impose $F_t(0,\cdot)=0$ for mating to the actual material cylinder. The cyclic Codazzi equations are exactly
$$
 L_t=m_u+v n,\qquad (p^2m)_t=p n_u .
$$
The only intrinsic curvature residual of the orthogonal frame connection is the scalar
$$
 w=Ln-pm^2+p''=L F_t/p-F_u^2/p^3+p'' .
$$
These identities are valid at zeros of $L$ as well. Solving Gauss as an evolution equation involving division by $L$ is a separate procedure.

## The actual periodic position

For each material angle solve the radial orthogonal system
$$
 e_t=mN,\qquad T_t=nN,\qquad N_t=-m e-nT,\qquad
 X_t=T,\qquad X(0,u)=\gamma(u)
$$
with the above initial frame. The coefficients are continuous in time with continuous spatial derivatives through order two. The integral equations and their first two spatial derivatives give a unique continuous periodic frame, twice continuously differentiable in $u$ and once continuously differentiable in $t$. Consequently $X_{tt}=nN$, $X_{tu}=T_u$ and $X_{uu}$ exist and are continuous up to both ends of $I$. This produces a $C^2$ map on the true material cylinder. At the initial seam $X_t=T_0$, $X_{tu}=X_{tt}=0$ and $X_{uu}=\kappa_wN_0$ when $F_t(0)=0$, so the full second jet matches the registered straight extrusion. A radial knot at which $F$ is only $C^1$ in time does not create a crease.

With $R=[e,T,N]$ and column transport on the right, use
$$
 C=\begin{pmatrix}0&0&-m\\0&0&-n\\m&n&0\end{pmatrix},\qquad
 B=\begin{pmatrix}0&v&-L\\-v&0&-pm\\ L&pm&0\end{pmatrix}.
$$
Here $R_t=RC$. Both generators are skew, and $R$ is orthogonal with determinant $-1$ because $N=T\times e$. The proper rotational frame is $R\operatorname{diag}(1,1,-1)$. Set $D=R_u-RB$. The initial waist gives $D(0)=0$. Differentiation and the two exact Codazzi identities give
$$
 D_t=DC+R\Omega,\qquad
 \Omega=BC-CB+C_u-B_t=
 \begin{pmatrix}0&-w&0\\w&0&0\\0&0&0\end{pmatrix}.
$$
In particular $(DR^\mathsf T)_t=R\Omega R^\mathsf T$. If $[a]_\times z=a\times z$, conjugating a cross product by $R$ contributes $\det R$. Hence
$$
 DR^\mathsf T=[a]_\times,\qquad a(t,u)=-\int_0^t w(s,u)\,N(s,u)\,ds .
$$
It follows that
$$
 \Delta=X_u-pe,\qquad \Delta_t=a\times T,\qquad \Delta(0)=0 .
$$
The time integrations are along the same material label. They preserve all signs and require no estimate on derivatives of approximate position samples.

## Whole-strip metric and position curvature

For $p_{\min}>0$, set
$$
 d_*=\sup_{t,u}\frac{1}{p(t)}\int_0^t(t-s)\,|w(s,u)|\,ds .
$$
The exact identities yield $|\Delta(t,u)|/p(t)\le d_*$. In the material orthonormal basis $(\partial_t,p^{-1}\partial_u)$ the actual derivative of $X$ has columns $(T,e+\Delta/p)$. In particular $g^X_{tt}=1$ everywhere. Its normalized Gram defect is
$$
 \begin{pmatrix}0&T\cdot\Delta/p\\
 T\cdot\Delta/p&2e\cdot\Delta/p+|\Delta|^2/p^2\end{pmatrix},\qquad
 \|g^X-g\|_{g,\mathrm{op}}\le 2d_*+d_*^2 .
$$
This follows by perturbing the isometric two-column map $(T,e)$ by a matrix with norm at most $d_*$. If $d_*<1$ both singular values of the true derivative are at least $1-d_*$; if $2d_*+d_*^2\le10^{-6}$ the true relative Gram target holds at every material point of the strip. A large value of this sufficient bound is inconclusive for the true map. The signed integrals above can instead be evaluated in the actual Gram matrix. When $w=0$ on the full strip the construction produces an exact isometric immersion with the given first and second forms.

There is a signed, radial method to evaluate the full physical shape as well. With zero initial values use
$$
 a_{u,t}=-w_uN-w N_u,\quad
 (\Delta_u)_t=a_u\times T+a\times T_u,\quad
 N_u=-Le-pmT+a\times N .
$$
All six Cartesian jets are then given by
$$
 X,\quad T,\quad pe+\Delta,\quad nN,\quad
 T_u=ve+pmN+a\times T,\quad
 X_{uu}=p(-vT+LN+a\times e)+\Delta_u .
$$
In particular the actual unit normal is proportional to $T\times(pe+\Delta)$. Dividing the second derivatives by the appropriate material factors and using the actual first form gives the physical principal curvatures wherever the area is positive. The prescribed matrix with entries $(\ell,m,n)$ by itself does not give these curvatures when $w\ne0$.

## Defining and enclosing a finite returned field

For the broadened waist the computation advances a finite cosine approximation in material angle. Fix one returned resolution. Store once the real coefficients of the cosine polynomials $F_j,Q_j$ on the original radial knots $t_j$. Define the continuous $F$ as their cubic Hermite interpolant in $t$, with $F(t_j)=F_j$ and $F_t(t_j)=Q_j$. Its angle derivatives through every order are continuous across knots, and its first time derivative is continuous. Include the zero inlet values and the actual $t$ knots at each piece of the material meridian. Binary coefficients can be taken as exact dyadic numbers defining this interpolation. A finer evaluation of that definition keeps those coefficients, the original smooth $\kappa_w$, the registered $\gamma$, and the intrinsic $p$ fixed. Replacing the polynomial by the result of another evolution is a distinct field at the same material input.

In this reconstruction $H,J$ are the displayed integrals of the fixed $F$. The independently evolved arrays of nodal $H,J$ supply comparisons for their quadratures. Substituting their independent interpolants would lose the two exact Codazzi identities. Likewise the radial development above defines a new continuous position. The original solver's positions and six jets remain separate and comparable.

Here is one convergent interval procedure for the sufficient bound. Split the radial grid at every Hermite and intrinsic knot, and the angular grid at the waist mollifier's transition endpoints. For each angle interval enclose $\kappa_w$ and, if the physical shape is requested, $\kappa_w'$. For the stated compact mollifier its cumulative integral is monotone on each half-transition. Ordered upper and lower sums of the smooth compact density, including its limiting zero at each endpoint, give converging enclosures there. Use interval ranges on each rectangle for the finite Hermite coefficients and their time derivatives, the cosines and sines of all involved multiples of $u$, and the prescribed $p,p',p''$. Cumulative endpoint enclosures for $H_{uu}$ and $J$ follow by integrating $F_{uu}/p^2$ and $vF_t/p$ on the radial rectangles; include the partial current rectangle before evaluating $w$. Maintaining each cosine coefficient's integral separately avoids carrying an artificially growing angular range. Bounded Riemann sums of interval evaluations converge uniformly by continuity on the compact rectangles, with precision increased to control roundoff. Sharper polynomial enclosures and interval quadrature can use the same definition.

On a time cell $[a,b]$, for any earlier entire cell $[c,d]$ use the exact nonnegative upper weight $(d-c)(b-(c+d)/2)$ against the cell maximum of $|w|$. The current cell contributes at most $(b-a)^2/2$ times its own maximum. Divide by a positive lower bound for $p$ on $[a,b]$. Take the maximum over time and angular cells. As both mesh widths and arithmetic uncertainty tend to zero these upper bounds converge to $d_*$ for this fixed field. A positive margin below the target therefore admits a finite posterior certificate. The signed system yields a second option if the absolute-value budget is too large. The two independently evolved broadened-waist fields, and any later refinements, each require their own evaluation when comparing convergence on the same physical input.

The result concerns the smooth periodic registered shoulder, including its true cylinder seam. A matching far disk and a common full-circle position and frame are still necessary for the closed sphere. Whole-surface embeddedness, its normal tube, macroscopic material displacement, and all-time image change remain separate conditions.
