# R1647. The global bending operator of the dihedral sphere and a thick sphere with compatible modes

**Status: proved for the global operator, quantitative calibration body and stated formal continuations.** Fix the actual R1600 initial embedding. The polar-dual relation between infinitesimal metric and Gauss deformations is classical. The formulas here give a finite symmetric spherical-harmonic matrix for this mixed-curvature initial material sphere, an independent strong check on each candidate, and a finite-displacement test that requires no chosen differentiable clock.

## Global material coordinate

By the positive support of the actual initial position $F_0$, its spherical radial direction $n$ gives a diffeomorphism onto $S^2$. Use this initial direction as the fixed material coordinate at all later times. Write $F_0(n)=\rho(n)n$, $b=1/\rho$, $\gamma$ for the round unit metric and $A_f=\nabla^2_\gamma f+f\gamma$. The form $A_f$ is Codazzi on the round sphere, by the Hessian commutator. Its cofactor tensor is divergence-free because $\operatorname{cof}A_f=(\Delta f+f)\gamma^{-1}-(\nabla^2 f)^\sharp$.

Every displacement $Y$ has a unique decomposition $Y=z n+\rho V$ with $V$ tangent to the round sphere. Set $W=V-z\nabla b$ and $P(W)=\tfrac12\mathcal L_W\gamma$. Directly differentiating the Cartesian position gives
$$
 \frac{\operatorname{sym}(dF_0^\top dY)}{\rho^2}=P(W)+z A_b .       \tag{1}
$$
To check the cancellation, differentiation of a spherical tangent field in the ambient space contributes $-\langle V,dn\rangle n$ to its normal derivative. The terms linear in $d\rho$ and $V$ cancel between this normal derivative and the tangential derivative of $\rho V$. The remaining terms are $P(V)+(z/\rho)\gamma+\rho^{-2}\operatorname{sym}(d\rho\otimes dz)$, where the last symmetric product denotes the usual average. Replacing $V$ by $W+z\nabla b$ removes the first derivatives of $z$ and gives (1).

Thus an infinitesimal bending with material radial velocity $z$ exists exactly when
$$
 L_b z=\operatorname{cof}(A_b):A_z=0 .                              \tag{2}
$$
For necessity differentiate the curvature of $\gamma$ in the direction $2z A_b$. For any symmetric $T$ on the unit sphere this derivative in direction $2T$ is $\operatorname{div}\operatorname{div}T-\Delta\operatorname{tr}T-\operatorname{tr}T$. Applying this to $zA_b$ gives $-L_bz$, since the cofactor is divergence-free. The curvature derivative of $2P(W)$ is the Lie derivative of the constant curvature and hence zero.

For sufficiency first solve $P(W)^{TF}=-(z A_b)^{TF}$. On the round sphere this elliptic equation is surjective. Its adjoint kernel consists of transverse trace-free tensors, the real parts of holomorphic quadratic differentials, and the sphere has none. Equivalently expand in the electric and magnetic tensor harmonics of degrees at least two and invert the conformal Killing operator on the corresponding vector harmonics. The remaining tensor is $P(W)+zA_b=f\gamma$. Necessity applied to this tensor implies $(\Delta+2)f=0$. Such $f$ is a degree-one spherical harmonic, with $\nabla^2 f=-f\gamma$. Adding $\nabla f$ to $W$ removes $f\gamma$. The freedom remaining in $W$ consists of the spherical Killing fields and gives ambient rotations. Ordinary translations have $z=a\cdot n$ and $A_z=0$. Both the equation and the recovery respect the original material mirror symmetries. No sign condition on $\det A_b$ was used. For the classical polar-duality context, see I. Izmestiev, *Infinitesimal rigidity of smooth convex surfaces through the second derivative of the Hilbert--Einstein functional*, Dissertationes Mathematicae 492 (2013), especially Lemma 5.2.4 ([publisher](https://doi.org/10.4064/dm492-0-1)). A convex-surface rigidity conclusion is not invoked on the sign-changing R1600 sphere.

## Exact finite secant test on the same material body

If $F_0+Y$ is any second realization of the exact initial metric, including an isolated one, the right side of (1) equals $-dY^\top dY/(2\rho^2)$. The same round curvature operator, used linearly on this exact tensor identity, gives for every smooth real test $v$
$$
 2\int_{S^2} z\,L_b v\,d\omega
  =-\int_{S^2}\frac{\operatorname{cof}(A_v):(dY^\top dY)}{\rho^2}\,d\omega . \tag{3}
$$
Here self-adjointness of $L_b$ follows by one integration by parts. This identity uses just the position and first derivatives of the finite displacement on the right. It also applies to $C^2$ isometries by testing distributionally. For a twice differentiable isometric branch $F_t=F_0+tY+O(t^2)$, every true $v$ in the global kernel supplies the second-order work restriction obtained by putting $Y$ for the first field on the right of (3). A finite Galerkin near-kernel alone cannot be substituted for such $v$.

For a smooth star meridian of the initial sphere lying in any plane through the origin, (3) has a simple localized version. Use polar angle $\theta$ in that plane, let $n$ be its radial unit vector, and write $\Gamma=\rho n$. Preservation of its marked speed implies $2\Gamma'\cdot Y'+|Y'|^2=0$. Since $(\Gamma'/\rho^2)'=-(b''+b)n$, integration around the closed meridian yields $2\int (b''+b)z=-\int|Y'|^2/\rho^2$. The full two-dimensional identity (3) tests displacements beyond these material curves.

## Exact harmonic matrix and independent strong operator

For any three real fields $f,g,h$ the trilinear integral $\int h\operatorname{cof}(A_f):A_g\,d\omega$ is symmetric in all slots. Its integrand is pointwise symmetric in $f,g$ before multiplying by $h$. An integration by parts using the divergence-free cofactor interchanges $g,h$. Consequently the matrix element of (2) between $Y_i,Y_j$ is $\int b\operatorname{cof}(A_{Y_i}):A_{Y_j}\,d\omega$. No derivative of the physical reciprocal radius is needed.

Let $\lambda_i=l_i(l_i+1)$ and $\lambda_j=l_j(l_j+1)$. If $b=\sum_k b_kY_k$ in the orthonormal round harmonics, this matrix element is exactly
$$
 \sum_{l_k\le l_i+l_j} b_k\, C(\lambda_i,\lambda_j,\lambda_k)
 \int_{S^2}Y_iY_jY_k\,d\omega,\quad
 C(a,b,c)=\frac{2(ab+bc+ca)-a^2-b^2-c^2-2a-2b-2c+8}{4}.          \tag{4}
$$
Indeed $\int Y_k\nabla Y_i\cdot\nabla Y_j=(\lambda_i+\lambda_j-\lambda_k)\int Y_iY_jY_k/2$. Applying the polarized Bochner identity once gives $\int Y_k\nabla^2Y_i:\nabla^2Y_j=(\lambda_i+\lambda_j-\lambda_k)(\lambda_i+\lambda_j-\lambda_k-2)\int Y_iY_jY_k/4$. Substitute into the contraction of both $A$ tensors, using their traces. The triple harmonic product vanishes above degree $l_i+l_j$ by the finite decomposition of homogeneous harmonic polynomials on the sphere. Thus degree $L$ requires only moments of $b$ through degree $2L$. This is an exact representation of the truncated matrix, not a truncation claim about a genuine solution of (2).

An independent strong check requires no numerically differentiated polar radius. If $p=F_0\cdot N$ and $II$ is the actual initial second form, then
$$
 II=\rho p\, A_b
$$
in spherical radial coordinates. In fact $N=(\rho n-\nabla\rho)/\sqrt{\rho^2+|\nabla\rho|^2}$ and the numerator of $II$ before division by $\sqrt{\rho^2+|\nabla\rho|^2}$ is $\rho^2\gamma+2d\rho^2-\rho\nabla^2\rho=\rho^3 A_b$. In the physical material chart $d\omega=p\,dA_g/\rho^3$. These identities allow direct computation of both sides of (4) and the complete nonprojected function $L_b z$ for every finite trial. The original positive support ensures the changes of coordinates are regular. At the regular poles the expressions have their smooth limiting values. The normalized complete calculations for the actual initial sphere are recorded in [the reproduction note](../notes/2026-12-10-r1647-polar-dual-fields-on-the-actual-dihedral-sphere.md).

The field space tested here is even under each of the three fixed spatial mirrors of the initial sphere. In this space no degree-one rigid translations survive; rotations already have zero radial velocity. The prescribed clock derivative is the difference of the radial velocities at the two original horizontal axial waist directions. Full smooth nonrigid kernels without these mirror restrictions, continuous clocks with no first velocity, and limiting high modes are separate questions.

## An exact complete harmonic control with a quantitative tube

A separate calibration body admits a prescribed nonrigid mode exactly. This distinguishes loss in a numerical spectral truncation from a genuine null solution. It is not the same metric as R1600. For any even integer $m\ge8$ let $\mu=n_z$ and set
$$
 G_m(\mu)=\left(1-\frac{\mu^2}{m+1}\right)^{-(m+2)/2},\qquad
 B_m(\mu)=\frac{m+2}{m+1}
       \left(1-\frac{\mu^2}{m+1}\right)^{-(m+4)/2}.
$$
Define the even reciprocal radius $b_m$ by $b_m(0)=1$, $b_m'(0)=0$ and $b_m''=-B_m$. Then $b_m-\mu b_m'=G_m$, either by direct differentiation or integration from the equator. The parallel and meridional eigenvalues of $A_{b_m}$ are therefore $G_m$ and $k_mG_m$ with
$$
 k_m=\frac{(m+1)\mu^2-1}{m+1-\mu^2}.
$$
For $w=(1-\mu^2)^{m/2}\cos(mq)$, the sectoral harmonic of degree $m$, equation (2) reduces to $(1-\mu^2)w_{\mu\mu}-\mu(1+k_m)w_\mu+(1+k_m-k_m m^2/(1-\mu^2))w=0$, treating the angular factor separately. Substitution gives zero identically, including the smooth polar limit. The sine phase gives a second independent field. Both are nontrivial radial velocities because their harmonic degree exceeds one. The actual sphere with this reciprocal radius has a negative-curvature equatorial belt, positive polar curvature, and the whole normal tube required below.

There are no nonrigid lower angular frequencies on this calibration sphere. For angular index $j\ge1$ write the regular polar amplitude as $f_j=(1-\mu^2)^{j/2}h$. Its exact scalar equation is
$$
(1-\mu^2)h''-\mu(2j+1+k_m)h'+
 \frac{(j-1)(j-m)(1+\mu^2)}{m+1-\mu^2}\,h=0 .
$$
Multiply by a positive integrating factor so that the first two terms become $(p_jh')'$, where $p_j'/p_j=-\mu(2j+1+k_m)/(1-\mu^2)$. The potential term then carries weight $p_j/(1-\mu^2)$. At either pole $p_j$ is a bounded positive factor times $(1-\mu^2)^{j+1}$; smooth regular fields have zero boundary flux. Multiplication by $h$ and integration now excludes every $2\le j<m$, since its potential is strictly negative. For $j=m$ and $j=1$ it leaves precisely constant $h$, giving the two sectoral modes and the two horizontal translations respectively. For $j=0$ the vertical translation $f=\mu$ is an explicit solution. The weighted Wronskian of it with a second smooth solution is constant and vanishes at the pole by the same behavior $p_0=O(1-\mu^2)$, hence there is no second regular axisymmetric field. This classification concerns smooth fields and leaves open additional frequencies above $m$.

The functions $B_m(t)$ and $G_m(t)$ decrease with $m$ for fixed $0\le t\le1$. For example, put $r=t^2/(m+1)$ and differentiate $(m+4)[-\log(1-r)]$ in $m$, using $-\log(1-r)\le r/(1-r)$. The prefactor in $B_m$ also decreases. Thus $G_m\le(9/8)^5<1.803$ and $B_m\le(10/9)(9/8)^6<2.26$. A more precise integral bound at $m=8$ follows from the positive binomial series for $(1-t^2/9)^{-6}$:
$$
 \int_0^1(1-t)B_8(t)\,dt
 \le\frac{10}{9}\left[
 \frac12+\frac{6}{9\cdot12}+\frac{21}{81\cdot30}
 +\frac{(9/8)^6-1-6/9-21/81}{56}\right]<.631.
$$
The denominator $56$ bounds all integrated terms of order at least six. Consequently $1\ge b_m(\mu)>.369$ and the physical star $F_m=n/b_m$ is regular, closed and embedded. Its diameter is at most $2/.369$. Its signed support is $p=(b_m^2+(1-\mu^2)(b_m')^2)^{-1/2}$. The bound $|b_m'|\le2.26|\mu|$ implies $p\ge(1+2.26^2/4)^{-1/2}>.66$. Since $|k_m|\le1$, the radial formula $II=\rho p A_{b_m}$ and $I\ge\rho^2\gamma$ imply $|\kappa_i|\le G_m<1.803$. Hence both signed offsets through $.55$ have positive support and regular derivative. Their radial directions are global sphere diffeomorphisms, and their radii strictly increase with offset along every fixed ray. This yields $\operatorname{reach}(F_m)\ge .55>.1\,\operatorname{diam} F_m$ for every mode in the family.

Thus the same explicit closed analytic sphere has both the stated nonrigid harmonic kernel and the quantitative initial thickness. These controls alone establish neither a finite integrated bending nor a macroscopic marked stroke. They provide complete modal calibration for the global operator.


## Genuine quadratic continuation on the thick calibration body

The sectoral bending has an actual smooth second-order Cartesian correction on this same sphere. This can be proved across the full hemisphere, including the change of sign of Gaussian curvature. Work in the subspace even under the material equatorial reflection $\mu\mapsto-\mu$. Choose one real sectoral phase at frequency $m$. By rotation-equivariance of (1) the recovered Cartesian vector field has this single frequency in a moving meridian frame, and the invariant quadratic tensor $dY^\top dY$ has only angular frequencies $0$ and $2m$ in a rotating round frame. The global smooth tensor has even reflection parity, including the tensorial transformation of each index.

For the angular Sturm equation above one can take
$$
 p_j=(1-\mu^2)^{j+1}G_m,\quad
 \omega_j=p_j/(1-\mu^2),\quad
 V_j=\frac{(j-1)(j-m)(1+\mu^2)}{m+1-\mu^2}.
$$
In the even subspace every $m<j\le 2m$ has invertible scalar equation. Indeed on $L^2(\omega_j\,d\mu)$ the even self-adjoint realization of $-\omega_j^{-1}(p_jh')'-V_jh$ has strictly negative lowest eigenvalue, by testing the constant. For the operator without the potential the second even eigenvalue is at least $(4j+6)/(9/8)^5$. To see this use min-max with $1\le G_m\le(9/8)^5$. For the unweighted Gegenbauer problem with density $(1-\mu^2)^j$, the polynomial eigenfunctions of orders $n=0,1,\ldots$ have eigenvalues $n(n+2j+1)$, as follows by applying the differential operator to polynomials and using orthogonality and polynomial density. Therefore the first nonconstant even eigenvalue is $4j+6$. The form norms are equivalent because of the bounds on $G_m$; compact resolvent and min-max pass to the perturbed problem. Since $0<V_j\le 2(j-1)(j-m)/m\le2(j-1)$, the second even eigenvalue even after subtracting the potential is strictly positive. Hence zero cannot be any even eigenvalue, in particular at $j=2m$. The axisymmetric sector also has no even kernel, by the vertical-translation Wronskian above.

For smooth invariant tensor data $T$, denote by $D T=\operatorname{div}\operatorname{div}T-\Delta\operatorname{tr}T-\operatorname{tr}T$ the curvature derivative used in (1). Solve $L_b z=-D T$ with $T=-dY^\top dY/(2\rho^2)$. Only the invertible even indices $0,2m$ occur. In each fixed angular index the ordinary equation is regular in the interior. At a pole its principal part is the smooth round-polar elliptic operator with positive meridional and parallel coefficients, since $k_m(\pm1)=1$ and $G_m>0$. The finite-energy solution has the regular spherical branch: the singular branch has power $(1-\mu^2)^{-j/2}$ for $j>0$ or a logarithm for $j=0$, and is excluded by its energy. Equivalently near the pole apply interior elliptic regularity to the corresponding angular Fourier function on the round disk. Smooth tensor data thus give smooth scalar solutions at both poles. At $j=0$ the same compact-resolvent argument applies directly to the original untransformed equation, with bounded potential $1+k_m$, and the Wronskian proves invertibility on the even subspace.

Recover $W$ from $P(W)+zA_b=T$ by the same trace-free and trace recovery as in (1), now using $D(T-zA_b)=0$. Let $Z$ be the resulting global Cartesian field. Then
$$
 (F_0+tY+t^2Z)^*\delta=g_0+O_{C^k}(t^3)
$$
for every fixed finite $k$, by exact polynomial expansion of the first fundamental form. Smoothness and compactness give uniform constants for the fixed $m$. The correction uses the full smooth angular and meridional fields in its two forced sectors. It demonstrates actual quadratic compatibility; a finite nonzero exact isometric motion still requires all higher compatibility and convergence.


The character separation in fact extends through $j=4m$ for even equatorial parity. Set $H=\int h^2\omega_j$, $M=\int\mu^2h^2\omega_j$ and $E=\int (h')^2p_j$. Integration by parts in $(\mu p_j)'$ gives
$$
 (2j+3)M
 =H+\int \mu(1-\mu^2)(G_m'/G_m)h^2\omega_j
       +2\int\mu hh'p_j .
$$
Since $\mu(1-\mu^2)G_m'/G_m\le(5/4)\mu^2$ and the last term is at most $jM+E/j$, this gives $M\le(H+E/j)/(j+1)$. For the unperturbed $-\omega_j^{-1}(p_jh')'$ its first nonconstant even eigenvalue is at least $4j+4-2/(m+1)$. Indeed the derivative of a nonconstant even eigenfunction is odd, and its differentiated equation is the odd operator with index $j+1$ plus the potential $2j+1+k_m+\mu k_m'$. This potential is at least $2j+1-1/(m+1)$. The odd operator at $j+1$ on $0<\mu<1$ with zero equatorial value has lower bound $2j+3-1/(m+1)$: use the positive supersolution $\mu$, whose operator quotient equals $2j+3+k_m$. The ground-state identity follows by integrating the square of $(h/\mu)'$ against $p_{j+1}\mu^2$; regularity at the pole and the equatorial zero remove the boundary terms. For $m<j\le4m$ the potential form is bounded by $3(j-1)(H+M)$. Min-max, using these two bounds on $M$ and the second even eigenvalue, gives a strictly positive lower bound for the *second* eigenvalue after subtracting $V_j$. Indeed it suffices that $(4j+3)(j-2)>3(j-1)(j+2)$, which reduces to $j(j-8)>0$. The negative lowest eigenvalue still follows by testing $1$.

This allows exact continuation through degree four with **one varying static meridian parameter**. Write $b_s=b_m+s$ and $\rho_s=1/b_s$. Search for the second realization of the metric of $F_{0,s}=\rho_sn$ using the unknown $z,W$ from (1), now depending smoothly on $s$; recover the actual displacement as $Y_s(z,W)=zn+\rho_s(W+z\nabla b_s)$. In these variables the exact metric equation is
$$
 P(W)+z A_{b_s}=-\frac{dY_s(z,W)^\top dY_s(z,W)}{2\rho_s^2}.
$$
Restrict to the same real cosine sector, its reflection symmetry and even equatorial parity. For the first null field $z_1=w$, the second-order solve just proved has only angular orders $0,2m$. At cubic order choose $s=c t^2$. The right side of the preceding equation uses the previously determined first and second fields, and therefore only angular orders $m,3m$ occur. Dependence on $s$ in that quadratic right side starts at order four. The additional third-order term on the left is $c\,w\gamma$. Taking its round curvature derivative yields $-c(\Delta+2)w$. The sole cokernel condition at frequency $m$ thus has nonzero coefficient $(m(m+1)-2)\int w^2$ in $c$; reflection excludes the sine phase. Choose the unique $c$ that makes this scalar pairing vanish. The even sector at $3m$ is invertible as above, and all remaining modes of the $m$ sector can be solved orthogonally to $w$. Fourth-order forcing has only orders $0,2m,4m$, all invertible. In each case (1) recovers a global smooth Cartesian correction. This produces a real family of pairs on the static reference metrics $g_{c t^2}$ whose Cartesian Gram difference is $O_{C^k}(t^5)$ for each fixed $k$. The value of $c$ need not be zero. This statement does not hold the initial metric fixed while varying $t$ and does not supply an exact finite solution at fixed $t$.


## A perturbed thick input with every formal coefficient solvable

There is a single analytic rotational mother arbitrarily close to the explicit $b_m$ on which the one-sector construction extends **to every formal order**, with the static reference scalar allowed to vary. This is a qualitative existence statement about Taylor coefficients. Its argument identifies the potential small denominators.

Restrict functions to the finite symmetry consisting of $2\pi/m$ rotations, reflection in the first meridian and reflection in the equator. Its scalar frequencies are $j=0,m,2m,\ldots$ with even polar parity and one cosine phase. For any fixed $j$ at the mother the smooth-pole even Sturm problem has at most a simple null eigenvalue: the regular solution space at the north pole is one-dimensional and evenness imposes the equator derivative. An even real analytic variation $\delta b(\mu)$ has first-order kernel pairing
$$
 \int z_j\, L_{\delta b} z_j\,d\omega
 =\int \delta b\,\operatorname{cof}(A_{z_j}):A_{z_j}\,d\omega
 =:\ell_j(\delta b).
$$
If both $j>m$ and $m$ are null, these even functionals on meridian perturbations are linearly independent. In normal coordinates $(x,y)$ at the north pole their nonzero regular modes start with $c_j\Re(x+i y)^j$. The coefficient $c_j\ne0$ follows from the regular singular equation; both poles are elliptic. In particular the averaged determinant of $A_{z_j}$ starts with a strictly negative multiple of $r^{2j-4}$: the Euclidean Hessian of $\Re(x+i y)^j$ is trace-free with determinant $-j^2(j-1)^2r^{2j-4}$. Metric and lower terms affect higher powers. The orders differ from that for $m$; both angular averages are even in $\mu$. This proves independence. For the primary sector $\ell_m(1)=(2-m(m+1))\int w^2\ne0$.

Take $\psi(\mu)=\exp(\xi\mu^2)$ with a single real parameter $\xi$. For every secondary sector null at the explicit mother, the analytic function $\ell_j(\psi)-\ell_j(1)\ell_m(\psi)/\ell_m(1)$ is not identically zero: otherwise its moment expansion and density of polynomials in $\mu^2$ would imply the prohibited dependence. Choose one $\xi$ off the resulting countable union of discrete exceptional sets. Vary $b_m+\tau\psi+s$ and solve the simple primary equation for $s=s(\tau)$ using $\ell_m(1)\ne0$. The scalar characteristic function for each fixed $j$ is analytic in these two real parameters on one common sufficiently small parameter disk where $b>0$ and the coefficient $b-\mu b'$ stays positive. For instance normalize the analytic regular Frobenius solution at the north pole by its coefficient of $(1-\mu^2)^{j/2}$, and evaluate its derivative at $\mu=0$; the indicial regular recursion has nonzero denominators past its leading coefficient. On the primary curve, each formerly resonant secondary has nonzero derivative by the pairing above. All others start nonzero. Their zero sets are thus at most countable. Choose arbitrarily small $\tau$ avoiding the union and retaining $\ell_m(1)\ne0$ for the continued primary field. The strict quantitative reach margin persists under this analytic perturbation: the strict curvature, positive support of both signed offsets, and diameter bounds on the explicit reference all persist. Denote the resulting single frozen analytic input by $\tilde b$.

At successive formal orders allow $s(t)$ starting at $t^2$ as an additional additive constant in the reference $\tilde b+s(t)$. At order $N\ge3$ the unknown coefficient of $t^{N-1}$ in this parameter enters only through its multiple of $w\gamma$ coupled to the order-one field. Its scalar kernel pairing is still nonzero. Frequencies produced by lower-order products are finite multiples of $m$, and all except the primary are invertible on the chosen subspace. Thus choose this one parameter coefficient to remove the primary obstruction whenever present, with coefficient zero otherwise. Solve each regular forced Sturm problem, then recover the Cartesian vector field by (1), normalizing out the primary homogeneous component and rotations. At second order there is no primary term. Induction determines smooth fields at every order, using just one fixed meridian and its additive-constant reference family. The resulting series has not been bounded in any common analytic or smooth norm. In particular the argument gives neither convergence at a finite parameter nor a positive lower bound on the resolvents of all higher sectors.
