# An embedded annular bridge in the coordinates of the thickness flow

Let $A=\operatorname{diag}(1,1,\lambda)$ with $\lambda>0$. Away from the vertical axis use cylindrical radius $R$, azimuth $\phi$, and axial coordinate $Z$. The two invariants of the flow $e^{sA}$ are $\phi$ and $\eta=Z/R^\lambda$. Set $\rho=\log R$. A single position field on an annulus in these invariant coordinates is
$$
 X(\eta,\phi)=R e_r(\phi)+\eta R^\lambda e_z,\qquad R=e^{\rho(\eta,\phi)}. \tag{1}
$$
Here $\lambda=.23$ is available for the wide-waist problem. The two material rims can have different azimuth clocks and nonconstant $\eta$.

## Shape, full first form and principal curvatures

Consider a closed annular parameter region $\eta_L(\phi)\le\eta\le\eta_R(\phi)$ with periodic $C^2$ bounds and strict separation. Every $C^2$ periodic $\rho$ gives an embedded regular annulus. Indeed $(\eta,\phi)$ of its image recover its input. In the cylindrical frame $(e_r,e_\phi,e_z)$ the outward normal is $N=B/|B|$, where
$$
 B=(1+\lambda\eta\rho_\eta,\ -\rho_\phi,\ -R^{1-\lambda}\rho_\eta).
$$
Directly $X_\phi\times X_\eta=R^{1+\lambda}B$ and $B\cdot AX=R$. Conversely any annulus that projects diffeomorphically by its two flow invariants onto this domain has exactly one representation (1). In particular the axial equivariance and the two vertical mirror symmetries can all be imposed by the usual parity conditions on the scalar functions and on the azimuth lift.

For $r>0$, full transversality at every signed offset in $[-r,r]$ is equivalent pointwise to
$$
 R|B|>r\,B\cdot AB . \tag{2}
$$
This follows by minimizing $N\cdot A(X+sN)$ over that interval. The complete first form is
$$
 I=R^2(d\rho^2+d\phi^2)+R^{2\lambda}(d\eta+\lambda\eta\,d\rho)^2. \tag{3}
$$
In the independent coordinates $(\eta,\phi)$, take $II_{ij}=N\cdot X_{ij}$. Write $\odot$ for the symmetric tensor product, with $a\odot b=(a\otimes b+b\otimes a)/2$. Then
$$
 \begin{split}
 \frac{|B|}{R}\,II={}&D^2\rho+
 [1+\lambda(1-\lambda)\eta\rho_\eta]\,d\rho^2
 -(1+\lambda\eta\rho_\eta)\,d\phi^2\\
 &-2\rho_\phi\,d\rho\odot d\phi
 -2\lambda\rho_\eta\,d\rho\odot d\eta . \tag{4}
 \end{split}
$$
Indeed in $X_{ij}$ the $D^2\rho$ coefficient is $AX$, since differentiation at fixed $(\eta,\phi)$ of the ambient expression with respect to $\rho$ gives $AX$. The horizontal components of the remaining expression divided by $R$ are $\rho_i\rho_j-\phi_i\phi_j$ and $\rho_i\phi_j+\phi_i\rho_j$. The vertical component divided by $R^\lambda$ is $\lambda(\eta_i\rho_j+\eta_j\rho_i)+\lambda^2\eta\rho_i\rho_j$. Contraction with $B$ gives (4). Consequently, for fixed first jets, the exact principal-curvature tests $-K I\preceq II\preceq K I$ are affine matrix inequalities in $D^2\rho$. Both $I$ and $II$ pull back as bilinear forms under a regular change of the two material coordinates. This separates a spatial Hessian from the two free material clocks without discarding either principal ray.

## Both Cartesian two-jets at the rims

Let $x\in[0,1]$ be an affine rescaling of a single material coordinate spanning the new bridge, and $u$ the original periodic label. Suppose the two given one-sided $C^2$ collars have positive radii. At their two rims assume their lifted azimuths $\Phi_i(x,u)$ have degree one with $\partial_u\Phi_i>0$. At fixed $\phi$ write their invariants as $\eta_i(x,\phi)$ and assume $\partial_x\eta_i>0$ at both rims. Require $\eta_L(0,\phi)<\eta_R(1,\phi)$ on the full circle. These inequalities follow from actual material traces when checked there: at a regular point
$$
 (X_u\times X_x)\cdot AX
 =R^{2+\lambda}\Phi_u\,\partial_x\eta\big|_\phi .
$$
The orientation here is $X_u\times X_x$, and both inequalities explicitly use the direction of increasing $x$.

There is an embedded $C^2$ connecting annulus with exactly the two physical two-jets, in the class (1) with a $C^2$ material labeling. To see this, extend the two source collars inward a short distance, if necessary by the one-sided reflection formula $6f(-s)-8f(-2s)+3f(-3s)$ in a coordinate based at each rim. It matches all total derivatives through order two including mixed derivatives. Use unwrapped azimuths and extend only their periodic corrections to $u$ by this rule. Strict endpoint inequalities persist on short collars. For $\Phi(x,u)$ on the entire bridge, take a smooth convex combination of the two extensions and $u$, using disjoint radial cutoffs equal to one near their respective rims. Then $\Phi_u>0$ throughout and the endpoint clocks, with all jets, match. For the height field at fixed $\phi$, choose radial cutoffs $\chi_L,\chi_R\ge0$, disjointly supported, equal to one near their rims, and $\chi_0=1-\chi_L-\chi_R\ge0$. Define the positive speed
$$
 v(x,\phi)=\chi_L\partial_x\eta_L+\chi_R\partial_x\eta_R+\chi_0\,c(\phi),\qquad
 c=\frac{\eta_R(1,\phi)-\eta_L(0,\phi)-\int_0^1(\chi_L\partial_x\eta_L+\chi_R\partial_x\eta_R)\,dx}{\int_0^1\chi_0\,dx}.
$$
Compactness, the strict gap and bounded extended derivatives give $c>0$ after shortening the collars. Set $\eta(x,\phi)=\eta_L(0,\phi)+\int_0^x v(\xi,\phi)d\xi$. This function equals the collar extensions near both ends. Its two continuous angular derivatives require only $C^2$ collar data: integrate each cutoff-weighted derivative by parts before differentiating twice in $\phi$. Thus $(x,u)\mapsto(\eta(x,\Phi(x,u)),\Phi(x,u))$ is an orientation-preserving annular $C^2$ diffeomorphism in the order $(x,u)\mapsto(\eta,\phi)$.

For any prescribed origin ball of radius $L$ containing both rim curves strictly, let $M(\eta)$ be the unique positive solution of $M^2+\eta^2 M^{2\lambda}=L^2$. It is smooth by strict positivity of the derivative with respect to $M$. Set $R=M(\eta)/(1+\exp(-z))$. On short collars $z=\log(R/(M(\eta)-R))$ is a $C^2$ field read directly from their positions. Assemble these fields in $(x,\phi)$ with a smooth partition equal to one near either rim and with any bounded periodic central field, then pass to $(\eta,\phi)$ using the inverse map just constructed. This yields (1) strictly inside the origin ball throughout, with exact Cartesian two-jets at both ends. A sufficiently small collar always exists even if its first width estimate is conservative. Smooth equivariant choices in all steps preserve the donor mirrors. Conversely, on any compact strictly interior annulus with this coordinate regularity the logit variable can represent every such radius.

This construction fixes the spatial closure and a genuine diameter budget for the annulus. Conditions (2), (4), the full time/phase metric, and interactions with any other attached pieces still refer to the chosen entire position. For example, at fixed material labels an exact axisymmetric metric in their coordinates requires $I_{xu}=0$ and $I_{xx},I_{uu}$ independent of $u$. If a material azimuth relabeling is allowed, its two intrinsic velocity equations and end phases are those of *The normal velocity and curvature of all latitudes determine a common rotational metric*. To apply the closed transverse-flow theorem all attached pieces must meet the same curvature and first-order offset inequalities.