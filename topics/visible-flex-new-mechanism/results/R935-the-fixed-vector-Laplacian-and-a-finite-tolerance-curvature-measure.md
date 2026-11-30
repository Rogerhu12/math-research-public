# A linear mean-curvature constraint on the long-shoulder spatial unknown

Let $X$ be a $C^2$ immersed surface in Euclidean three-space, with induced metric $h$. If its two principal curvatures lie in $[-k,k]$, their sum obeys
$$
|\kappa_1+\kappa_2|\le k+K_h/k.
$$
Indeed the two nonnegative products $(k-\kappa_1)(k-\kappa_2)$ and $(k+\kappa_1)(k+\kappa_2)$ give both signs after division by $k$. Reach at least $r$ gives the principal-curvature bound with $k=1/r$. Consequently an exact realization $h=g$ satisfies
$$
\|\Delta_g X\|\le r^{-1}+rK_g.
$$
Here the componentwise Laplacian is the trace of the full Euclidean second fundamental form, without a factor of one half. This bound forces a small vector Laplacian on a negatively curved region approaching $K_g=-1/r^2$.

## The registered spatial unknown on metric 65f8d585

The fixed tensor in the original coordinates is $m(y)^2dy^2+D(y)^2dp^2$. The functions $D,m$ and all their derivatives here come from the same 96-panel position table and the prescribed central and flat clocks. In this paragraph $D(y)$ denotes a latitude radius. Write $d_0$ for the initial diameter of the whole three-dimensional body. The target operator and curvature are
$$
\mathcal L X=\frac{X_{yy}}{m^2}
 +\left(\frac{D_y}{Dm^2}-\frac{m_y}{m^3}\right)X_y
 +\frac{X_{pp}}{D^2},\qquad
K_g=-\frac{D_{yy}m-D_y m_y}{Dm^3}.
$$
In the upper planar material region $m=-D_y>0$, so its intrinsic curvature is zero. The complete fixed disks and the two inward normal balls imply $3d_0^2/5+47d_0/50\ge3233/400$. At $d_0=74/25$ the left side is strictly smaller, whence $d_0>74/25$. Thus the required reach $d_0/10$ exceeds $r_*=37/125$. Every admissible surface already has $|\kappa_i|\le1/r_*$, giving the pointwise necessary cone
$$
\|\mathcal L X\|\le b(y)=1/r_*+r_*K_g(y).
$$
For the actual initial diameter one can also evaluate the stronger necessary bound with $r=d_0/10$. Fixing $r_*$ makes the cone independent of the unknown diameter. A negative $b(y)$ would itself rule out an exact immersion with the specified reach.

For a registered Cartesian step $X(q)=X_0+\sum q_j Z_j$ the left vector is exactly affine at every original material point. Its norm bound is convex in all these spatial coefficients. On an exact immersion the tangent projection of $\mathcal L X$ vanishes. Taking an old tangent frame gives two additional linear *prediction* rows, whose residuals must be measured again with the new frame. The core splines cross the internal shoulder join, fix the complete terminal wing, and share the two derivatives of the cylindrical endpoint translation. No proposed step changes the target tensor. A satisfied finite set of linear or conic rows leaves the three Gram equations, full reach tests and image separation to be measured on the updated body.

## An integral constraint at finite relative Gram error

Let $0\le\eta<1$ and assume $(1-\eta)g\le h\le(1+\eta)g$ as quadratic forms. For any nonnegative $C^1$ function $\psi$ of compact support in the active annulus, define the ambient vector
$$
V_g(\psi)=\int \langle dX,d\psi\rangle_g\,dA_g.
$$
Then the simultaneous curvature and metric requirements imply
$$
\|V_g(\psi)\|\le
 \int \psi\left(r_*^{-1}+r_*K_h\right)\,dA_h
 +(\kappa_\eta-1)\sqrt{1+\eta}\int|d\psi|_g\,dA_g,
\qquad
\kappa_\eta=\sqrt{\frac{1+\eta}{1-\eta}}.
$$
The curvature and area on the right come from the actual spatial surface. To verify the inequality, in a $g$-orthonormal frame diagonalize $h$ with eigenvalues $\lambda_1,\lambda_2$. The density-weighted inverse metric corresponding to the Dirichlet integral has relative eigenvalues $\sqrt{\lambda_2/\lambda_1}$ and its reciprocal. Their distances from one are at most $\kappa_\eta-1$. The spatial differential has operator norm at most $\sqrt{1+\eta}$ in this frame. Integration gives the displayed error between $V_g$ and $V_h$. Finally $V_h=-\int\psi\Delta_h X\,dA_h$ by integration by parts and $|\Delta_h X|\le r_*^{-1}+r_*K_h$. The proof works across $C^2$ joins. A positive-width open hard piece allows the tests to have compact support away from the fixed boundary. The choice of nonconstant angular and radial weights measures different locations even when a globally integrated Gauss curvature would be prescribed by topology.

The left vector and its registered Cartesian derivative require only first derivatives. For the right side put $W=X_y\times X_p$, $a=|W|$, and $H_{ij}=W\cdot X_{ij}$. The oriented-coordinate densities for area and Gauss curvature are $a$ and $\det(H)/a^3$. Their true directional derivatives are
$$
\delta a=W\cdot\delta W/a,\qquad
\delta(K_h\,dA_h)/(dy\,dp)=
\frac{\operatorname{cof}(H):\delta H}{a^3}
   -\frac{3\det(H)\,(W\cdot\delta W)}{a^5}.
$$
Thus the finite-tolerance integral row and all its model derivatives use the same physical position and its first two derivatives. A quadrature evaluation is a numerical observation. Applying the inequality as a rigorous exclusion to an individual computed field additionally requires integral enclosures, a genuine lower bound on reach where used, and the stated bound on the metric over the whole support.
