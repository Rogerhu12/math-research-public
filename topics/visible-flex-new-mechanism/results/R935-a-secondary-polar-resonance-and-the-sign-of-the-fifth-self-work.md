# A simple secondary polar resonance and the sign of the fifth self-work

This is a conditional criterion for selecting a different static metric. The [reduced fifth work](R935-the-fifth-compatibility-work-from-spatial-fields-through-order-three.md) makes the residue computable from a third-order forcing. A meridian pencil with a second nonrigid zero, a transverse crossing on the primary-compatible curve, a nonzero coupling, and the required thickness have not been certified for the previously selected sextic.

## 1. Two locally independent static shape controls

Let $\rho(z)>0$ be an even smooth profile on $0\le z<1$ with $\rho=\sqrt{1-z^2}\,R(z)$, $R(1)>0$, and set $h=\rho''/\rho$. Work in the parity energy space with the Dirichlet pole and natural Neumann condition at zero. Consider simple isolated positive eigenvalues $\mu_i$ of the generalized problem $\int h u v=\mu_i\int u'v'$ with real eigenfunctions normalized by $\int (u_i')^2=1$. These are the positive thresholds for the circular strain equation when $(k^2-1)\mu_i=1$. A patch of positive $h$ supplies arbitrarily many positive test subspaces, by taking smooth functions supported inside that patch.

Take real $\varphi\in C^\infty_c(0,1)$, extend it evenly, and change the **static** profile to $\rho_\epsilon=\rho e^{\epsilon\varphi}$. The first variation is $\delta h=\varphi''+2(\rho'/\rho)\varphi'$. Differentiating a simple normalized eigenpair cancels the two terms from the eigenfunction, giving $\delta\mu_i=\int u_i^2\delta h$. For two different such eigenvalues the real linear functionals on $\varphi$ are independent. Indeed, for any linear relation put $f=c_1u_1^2+c_2u_2^2$; testing all compactly supported $\varphi$ gives
$$
 (f'-2(\rho'/\rho)f)'=0,\qquad
 f/\rho^2=A+B\int^z \rho(t)^{-2}\,dt.
$$
Each positive eigenfunction is in $H^1$ with $u_i(1)=0$; even without a Frobenius expansion,
$$
 u_i(z)^2/(1-z)\le\int_z^1 |u_i'|^2\longrightarrow0.
$$
Since $\rho^2$ vanishes linearly and $\int^1\rho^{-2}=\infty$, this forces $B=A=0$. Distinct nonzero eigenfunctions cannot have proportional squares: on any interval where one is nonzero the ratio would be constant, and subtracting the two differential equations would force $h=0$ there. An eigenfunction has isolated interior zeros, whereas a positive eigenvalue requires $h>0$ somewhere. This proves independence, including the case when one coefficient of the relation vanishes. Two actual compactly supported directions therefore give an invertible Jacobian. The implicit function theorem supplies a local static curve with the primary eigenvalue fixed and the secondary eigenvalue moving transversely. The relative spectral location, elliptic coefficient, and thickness must still be attained on the same material. Any previously strict geometric inequality persists only where its established continuity or a new directed estimate applies.

## 2. A secondary odd channel that is forced at order three

Let a smooth family of static profiles and positive ellipses maintain the primary even meridional $m=3$ ground and all cubic compatibility conditions for its two-dimensional angular family. Select a real axial self-pairing. Assume that the second-order coefficients $W$ are regular with bounded derivatives near one specific shape, that the frequency $k>1$, $k$ odd, is among the third forcing channels, and that the self-adjoint meridian operator
$$
 {\cal H}_k=-\partial_z^2-(k^2-1)h
$$
has a single simple radial eigenvalue $\lambda$ crossing zero there. Use full $L^2(-1,1)$ normalization of the real meridional eigenfunction $u$, with the required parity. Other third radial inverse channels are assumed uniformly bounded after their known gauge removals. At the crossing use one copy of $u$ in each forced angular quadrature. The following leading-order formula uses the usual regular-singular boundary inverse: after extracting the eigenprojection, the remaining solutions and the first spatial derivatives needed in the reduced pairing remain bounded. For perturbations analytic in the parameter and supported in a fixed compact subinterval away from the poles, with a uniform spectral remainder and smooth compatible pole data, this also follows by the interior ODE and the regular cap estimates. It suffices for the argument to assume this bounded complement in the indicated norms.

Write $K_k(M)=c_k\langle\Sigma_k,M\rangle$ for the meridian work using the standard angular real Fourier coefficient and $c_k=-k^2/[2(k^2-1)]$, in the circular auxiliary variables. Equivalently, for tensor coefficients $E,D,G$ in the selected real quadrature it is the radial integral of
$$
 -k^2u E/(2\rho)+k(u'/\rho-u\rho'/\rho^2)D-k^2u hG/(2\rho).
$$
For a fixed elliptic map the auxiliary contraction has $P=L^{-1}L^{-T}$ between the two spatial differentials. Let $J_\nu$ be $K_k(\mathcal L_V W)$ at the crossing for each real forced quadrature $\nu$, with this physical contraction. The third equation has sources $E,D,G$ equal to the **negative** of these known Gram cross terms. Its shifted radial unknown $w_k=f+G/[2\rho(k-1)]$ satisfies $-{\cal H}_k w_k=f_{\rm rhs}$, where
$$
 f_{\rm rhs}=\frac{k}{k-1}A''+k h A-(kD'+k^2 E/2)/\rho,\qquad A=G/(2\rho).
$$
Twice integrating the first term against $u$, and once the $D'$ term, gives $K_k(E,D,G)-\lambda\, k\int u A/(k-1)$. The regular pole powers remove the endpoint terms (or subtract regular cap particular fields first); the even center terms cancel in the full interval. It follows that $\langle u,f_{\rm rhs}\rangle=-J_\nu+O(\lambda)$ along a transverse smooth curve. Hence the third physical field has leading part $\lambda^{-1}\sum_\nu J_\nu\Psi_\nu$ where $\Psi_\nu$ is the regular bending at the newly resonant frequency with radial component $u$. Reconstructing the azimuthal and vertical components preserves this leading bending, since the direct terms from $A,D$ stay bounded.

The order-two stress $S_2$ in the Darboux formula is affine in the third field. Its singular coefficient comes solely from the derivative of $3U$ in the self direction. At the limiting bend $\Psi_\nu$ this gives exactly $3\Sigma(\Psi_\nu)$, with the same common elliptic determinant normalization as the primary stress. The term involving $S_1$ is bounded. Thus the normalized self-work at the primary frequency has
$$
 K_m^{(5)}=\frac{3c_m}{c_k}\,
             \frac{\sum_\nu J_\nu^2}{\lambda}+O(1).
$$
Here $c_m/c_k>0$. A change of sign of an eigenfunction also changes the corresponding $J_\nu$, leaving the residue invariant. In a reflection-invariant axis often only one real quadrature contributes. Other normalizations must include the squared radial norm in the denominator.

A nonzero $J_\nu$ produces a simple pole with the displayed one-sided signs. The pole is not itself a compatible third-order solution. A zero of the fifth work follows by continuity only from opposite signs **within the same regular component**, for example a verified negative value and a positive divergent limit approached without another kernel. A genuine all-phase fifth obstruction, a compatible fifth-order material, a finite large-amplitude path, and a whole-time reach bound are distinct conclusions.

