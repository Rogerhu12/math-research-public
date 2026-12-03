# Origin balls for the genuine protected wide shoulder and a cap clamped to its actual physical traces

Consider the fixed, physically integrated $6fd6$ position, its planar generalized cylindrical waist at heights $\pm h$, and the upper shoulder $0\le t\le A$, where $A$ denotes circle 68. Its [complete reflected normal strip](R938-the-complete-reflected-wide-waist-normal-strip-through-circle-68-has-radius-at-least-0.3005.md) is already known. This calculation concerns its spatial radius relative to the same origin and the true trace correction at a free cap seam. The position is defined by the frozen $6fd6$ coefficient field and its exact frame ODE; it is distinct from the exact Gauss–Codazzi Cauchy immersion.

In the orthonormal body frame with columns $(e,T,N_0)$ the frozen definition gives $X_t=T$, $T(0,u)=e_z$, and $T_t=R(\omega\times e_2)$ with $\omega=(F_t/p,-F_u/p^2,0)$. In particular

$$

 |X_t|=1,\qquad |X_{tt}|=|F_t|/p .

$$

Write $\gamma_h(u)$ for the horizontal waist point. For $0\le t\le A$, at the **same material angle throughout each integral**,

$$

 |X_h(t,u)|\le |\gamma_h(u)|+\int_0^A(A-s)|F_t(s,u)|/p(s)\,ds,\qquad |X_z(t,u)|\le h+A. \tag{1}

$$

Indeed $T_h(0,u)=0$, so two integrations and Fubini give the estimate with upper limit $t$; enlarging to $A$ preserves the inequality. Reflection and the waist cylinder stay in the corresponding three-dimensional ball. Here $p\ge1$ on the whole specified band, so the larger numerator-only angular majorant is also sufficient in (1). This method needs no comparison between floating reconstructed Cartesian node positions and the true physical vectors.

Now suppose a finite $C^2$ outer position $Y_N$ has clamped first three radial traces $A_j(u)=\partial_t^jY_N(A,u)$, $0\le j\le2$. Let $T_j(u)=\partial_t^jX(A,u)$ be the actual physical traces. On an adjoining width $w>0$ define $x=(t-A)/w,\delta=t-A$. The functions

$$

 H_0=(1-x)^3(1+3x+6x^2),\quad H_1=wx(1-x)^3(1+3x),\quad
 H_2=\tfrac12w^2x^2(1-x)^3

$$

match the respective three radial jets of the identity trace at the inner end and vanish through order two at the other end. The outer mathematical position

$$

 Y=Y_N+\sum_{j=0}^2 H_j(T_j-A_j)

$$

therefore clamps the true $C^2$ seam for smooth traces. Its radius admits a bound which avoids subtracting high angular derivatives of the two boundary descriptions. Let $R_N$ bound $|Y_N(t,u)|$, $R_A$ bound $|T_0|$, $V_A$ bound $|A_1|$, $B_N$ bound $\sup_{A\le s\le t}|\partial_t^2Y_N(s,u)|$, and $B_A,\bar B_A$ bound $|T_2|,|A_2|$. Then

$$

 |Y|\le(1-H_0)R_N+H_0R_A+
       H_0\delta\max(1,V_A)+\tfrac12 H_0\delta^2 B_N+H_2(B_A+\bar B_A). \tag{2}

$$

In fact, use $(1-H_0)Y_N+H_0T_0+H_0(Y_N-A_0)$ for the three zeroth-order terms. Taylor-expand the final difference as $\delta A_1+E,\ |E|\le\delta^2B_N/2$. The first-order terms then have the nonnegative coefficients $H_1$ on $T_1$ and $H_0\delta-H_1=6wx^3(1-x)^3$ on $A_1$, summing to $H_0\delta$. Finally $|T_1|=1$. All bounds may be localized in the same angular and radial box.

For a piecewise radial polynomial with trigonometric angular coefficients, bound each $R_N$ in (2) as follows. On a single radial piece write $Y_N=\sum_j B_j(u)b_j(t)$ in a Bernstein basis $b_j$. Convexity bounds its radius by the maximum over the control loops $|B_j|$. For $n$ equally spaced angles, a full control loop has the upper bound

$$

 \max_i|B_j(2\pi i/n)|+\frac{(2\pi/n)^2}{8}\sup_u|B_j''(u)|.

$$

The linear interpolation error follows by the scalar Green kernel for the Dirichlet second derivative, applied to every unit Euclidean direction. Its integral is at most $(2\pi/n)^2/8$. The absolute Fourier coefficient sum of $B_j''$ bounds the remaining supremum with both conjugate frequencies counted and the even-grid defining Nyquist cosine counted once. The same construction on the actual differentiated radial polynomials supplies $B_N,V_A,\bar B_A$. The position and all derivatives must come from the same coefficient definition. In a numerical certificate, the coefficient generation and the final upper arithmetic must be rounded outward as well.

Since the upper and lower complete bodies have $X_-(t,u+\pi)=-X_+(t,u)$, a certified whole origin radius $R$ gives the exact diameter bound $D\le2R$. Formula (2) certifies only position size. It does not control the metric or curvature of the small continuous seam correction. The mixed normal fibers of the adjoining cap require their own bounds.