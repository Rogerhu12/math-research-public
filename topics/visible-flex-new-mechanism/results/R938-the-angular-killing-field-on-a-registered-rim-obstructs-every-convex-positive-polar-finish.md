# The intrinsic angular rotation gives a signed boundary integral on every convex positive polar tail

Let $X$ be a regular $C^2$ isometric embedded polar disk for $ds^2+P(s)^2du^2$, where $s$ increases from the registered lower rim towards the regular pole, $P>0$ away from the pole and $u$ has period $2\pi$. Suppose the disk is contained in the boundary of a convex body with nonempty interior and this orientation is outward. Its existence for the [registered relieved rim and one locally convex polar tail](R938-the-relieved-rim-admits-a-convex-closure-and-forces-support-inequalities-on-a-positive-polar-tail.md) follows by adjoining the alternate lower convex lid. Positive Gaussian curvature on an open tail, with the consistent positive semidefinite branch on its nonnegative collars, suffices in that construction. No radial metric, receiving rim, cap scale, cap height or second fundamental form of the missing interior is needed to evaluate the boundary test. Use the original physical material label.

Write $e=X_u/P$, $T=X_s$, $N=e\times T$, $v=P_s$. Write $\ell,m,n$ for the entries of $S=dN$ in the orthonormal basis $(e,T)$. On the rim suppose the *given* frame is twice differentiable in its angular variable. This is true of the smooth registered shoulder. Define its spatial infinitesimal angular rotation
\[
 \Omega=-Pm e+P\ell T-vN
 =\tfrac12(e\times e_u+T\times T_u+N\times N_u).
\]
For every $O$ in the convex hull of the fixed rim, and indeed for every $O$ in the convex body supporting the given cap, one must have
\[
 \mathcal H(O)=\int_0^{2\pi}(X-O)\cdot(\Omega\times\Omega_u)\,du\ \le 0 .
                                                               \tag{1}
\]
The maximum over the hard convex hull is the scalar value at the world origin minus $\min_u X(u)\cdot\int\Omega\times d\Omega$. A strictly positive value excludes **all** convex polar finishes with this registered hard ring, including freely chosen positive clocks and freely placed cores. Negative values are necessary data. This is an exact isometry test; a displacement with small relative metric error need not be an infinitesimal isometry of its induced metric.

## Sign and boundary regularity

The angular frame equations are $e_u=-vT-P\ell N$, $T_u=ve-PmN$, $N_u=P(\ell e+mT)$. They give $\Omega_u=P(-m_u e+\ell_u T)$ on the known smooth rim. If stored second forms use $N\cdot d^2X$, they are the negatives of the displayed entries of $dN$. In coordinates with a different angular parameter $\theta$, divide the three-frame formula differentiated in $\theta$ by $u_\theta$, then integrate $(X-O)\cdot(\Omega\times\Omega_\theta)\,d\theta$. The two-dimensional orientation is $(u,s)$, so the outward transversal $-\partial_s$ at the lower edge makes $+\partial_u$ the positive boundary tangent.

For a proof requiring only a $C^2$ unknown interior and boundary, compare the two isometric placements $X$ and $X_h=X(s,u+h)$ for a small finite phase $h$. Both are smooth enough in regular polar coordinates at the center, including the derivative of the material rotation there. There is a unique oriented $R\in SO(3)$ pointwise taking $dX$ to $dX_h$ and $N$ to $N_h$. It is $C^1$ and tends uniformly to $I$. Write $R=(I+[q]_\times)(I-[q]_\times)^{-1}$ and put $\omega=2q$, $B=(X+X_h)/2$. Directly $d(X_h-X)=\omega\times dB$, hence $d\omega\mathbin{\times\wedge}dB=0$, by equality of mixed derivatives. In particular the cross-product two-form here vanishes in all coordinates.

Let $S_1,S_2$ be the two shape operators pulled back to the **same** material metric with the same convex orientation. Both are positive semidefinite, and their determinants coincide pointwise by Gauss. Thus $\det(S_2-S_1)\le0$. In the positive definite case conjugate by $S_1^{-1/2}$ and use that the two positive eigenvalues of the conjugated $S_2$ have product one. In the singular case a difference of two nonnegative rank-at-most-one matrices has nonpositive determinant.

For a material tangent $a$, the axial vector of $(\partial_aR)R^\top$ is
\[
 w_a=N_h\times dX_h((S_2-S_1)a).
\]
Indeed the tangential parts of the two frame connections agree since the first fundamental form agrees; the action on $N_h$ gives $dX_h((S_2-S_1)a)$. Differentiating the Cayley parameter gives $w_a=(I+[q]_\times)\,\partial_a\omega/(1+|q|^2)$. Also the oriented normal of the regular middle map $B$ is parallel to $(I-[q]_\times)N_h$. Hence $\partial_u\omega\times\partial_s\omega$ is a **nonpositive** multiple of this normal: the quarter rotation about $N_h$ on its tangent plane preserves orientation, and the linear change $(I+[q]_\times)^{-1}$ has positive determinant and sends the oriented plane normal to $(I-[q]_\times)N_h$ under the inverse-transpose rule.

Take $O$ strictly inside the convex body. All supporting tangent planes of $X$ have a fixed positive distance from $O$. For $|h|$ sufficiently small the continuous pointwise convergence of $B,dB$ to $X,dX$ on the regular compact disk shows $(B-O)\cdot N_B>0$ everywhere. By Stokes,
\[
 \oint_{\partial D}(B-O)\cdot(\omega\times d\omega)
 =2\int_D (B-O)\cdot(\omega_u\times\omega_s)\,du\,ds\le0 .
\]
The term differentiating $B$ vanishes by the preceding cross-product two-form identity. The formula is valid for $B\in C^2,\omega\in C^1$ by smooth approximation in local charts. There is no contribution at the regular material pole. On the *boundary alone*, the given angular frame is $C^2$, so $\omega/h\to\Omega$ in $C^1$. Divide by $h^2$ and take the limit. Finally approximate any boundary point or hull point of the convex body by interior points. This proves (1) without third derivatives of the missing surface at an interface where curvature can vanish.

For numerical use, independent checks are the exact identity $\int d\Omega=0$, agreement of the curvature and frame formulas on the physical rim, and quadrature of the scalar and vector fluxes on the same labels. An ordinary finite estimate does not certify the unknown error in the original smooth shoulder. Neither a strict upper-curvature bound nor the size of the finishing cap enters (1).

## Every finite phase has a boundary formula using only two registered jets

There is a stronger version. Take **any** fixed angular shift (even one which makes the relative frame a half-turn), and let subscripts 1 and 2 stand for $u$ and $u+h$. For two independently chosen centers $O_1,O_2$ in the convex hull of the hard rim, set
\[
 d\ell=\ell_2-\ell_1,\quad dm=m_2-m_1,\qquad
 V_i=P(d\ell\,T_i-dm\,e_i).
\]
Then the complete boundary data must satisfy
\[
 \int_0^{2\pi}\left[(X_2-O_2)\cdot V_2-(X_1-O_1)\cdot V_1\right]du\le0.       \tag{2}
\]
This uses the two-jet of the true hard immersion, without differentiating the curvature in angle. Once a phase is chosen, maximizing over the two centers is two independent support evaluations of their known hull. In a nonuniform auxiliary angular parameter the second physical label is located by the original arclength shift; both integrals use the common material $du$.

To prove (2), let $\alpha$ and $\beta$ be the axial-vector one-forms of $R^{-1}dR$ and $(dR)R^{-1}$, respectively. They are defined on the whole disk and $\beta=R\alpha$. The left and right Maurer–Cartan equations are
\[
 d\alpha(\partial_u,\partial_s)=-\alpha_u\times\alpha_s,\qquad
 d\beta(\partial_u,\partial_s)=\beta_u\times\beta_s .
\]
With $\Delta S=S_2-S_1$ we have $\alpha_a=N_1\times dX_1(\Delta S\,a)$ and $\beta_a=N_2\times dX_2(\Delta S\,a)$. In particular $\alpha_u=V_1$, $\beta_u=V_2$ on the lower rim. Since $dX_2=R\,dX_1$, the mixed terms $dX_2\mathbin{\cdot\wedge}\beta$ and $dX_1\mathbin{\cdot\wedge}\alpha$ agree pointwise. Apply Stokes to their difference of primitives:
\[
 \begin{split}
 \oint_{\partial D}[(X_2-O_2)\cdot\beta-(X_1-O_1)\cdot\alpha]
  =\int_D\left[(X_2-O_2)\cdot N_2+(X_1-O_1)\cdot N_1\right]
                    \det(\Delta S)\,dA_g\le0 .
 \end{split}
\]
Both support distances are nonnegative. The Maurer–Cartan equations in this application hold weakly for $C^1$ rotations; one can smooth the map into $SO(3)$ in regular disk charts, then pass in $C^1$. Thus $C^2$ regularity of the actual unknown embedding is enough, including at the polar point. For $O_1=O_2=O$, Taylor expansion of (2) divided by $h^2$ on the smooth hard ring also returns (1): $R=I+h[\Omega]_\times+O(h^2)$, $\alpha_u/h,\beta_u/h\to\Omega_u$ and $(\beta_u-\alpha_u)/h^2\to\Omega\times\Omega_u$. The remaining integral $\oint X_u\cdot\Omega_u\,du$ vanishes since $X_u=P e$ and $\Omega_u=P(-m_u e+\ell_u T)$ on that closed circle.

Formula (2) permits a direct check on low-regularity transfer from a stored physical rim. Its operands are positions, first frames and pointwise circumferential and mixed curvatures at two shifted labels. A mathematical exclusion still needs outward control of those operands and of the angular integration. Failure of either inequality on a measured finite state rules out only that state with the specified hypotheses until such control is available.


## Compare the hard rim with the canonical rotational solution of the same unknown metric

Suppose $K=-P_{ss}/P\ge0$ through the polar disk, with the regular pole $P=0,\ P_s=-1$ at its far end and $|P_s|<1$ in its interior. These conditions hold for the single-positive-tail construction, whose initial slope is positive and below one and which is strictly positive before its regular spherical polar core. Where needed the comparison is taken first off the pole and then by limit at the regular pole. Set $v=P_s$, $b=\sqrt{1-v^2}$. The **same** polar metric has the canonical rotational isometry
\[
 X_2=P e_r(u)+z(s)e_z,\qquad z(s_L)=0,\quad z_s=b.
\]
Its outward normal and meridional tangent are $N_2=b e_r-v e_z$, $T_2=v e_r+b e_z$, and its circumferential and mixed curvatures are $b/P$ and zero. Its meridian is convex since $v_s\le0$, so every point in its lower circular rim disk belongs to the inward halfspace of every supporting tangent plane. For example $dP/dz=v/b$ is nonincreasing; the tangent-line test at $z(s)$ supports the entire profile, including its lower rim and its convex hull. The actual registered cap and the canonical one are compared as **two different isometric maps** of the material disk. The proof by the two Maurer–Cartan forms applies unchanged since only equality of their metric and positivity of their second forms were used.

Take the canonical rim center as $O_2$, let $O$ be any point in the original rim hull, and use $O_1=O$. Substituting the canonical data in (2) gives the single intrinsic-to-spatial necessary inequality
\[
 \int_0^{2\pi}\left[(b-P\ell)\{Pv-(X-O)\cdot T\}
                -Pm(X-O)\cdot e\right]du\le0 .                              \tag{3}
\]
All quantities in (3) are taken on the registered true lower rim. No layout for the missing positive interval, trial receiving cone, or angular derivative of the shape is used. For a preselected full clock the canonical pole or any other point of the canonical convex hull can also be used as $O_2$ in (2). This canonical comparison has no role as an imposed receiving world pose.

For context, doubling this cap abstractly across its lower rim produces curvature mass $-4\pi v$ on the seam. Indeed each cap has curvature integral $2\pi(1+v)$, and the doubled sphere must have total curvature $4\pi$. At the present positive rim slope the doubled metric does not meet the hypothesis of closed convex rigidity. Formula (3) retains the complete first-order frame at the lid edge and requires neither a planar seam nor a convex reflected double.
