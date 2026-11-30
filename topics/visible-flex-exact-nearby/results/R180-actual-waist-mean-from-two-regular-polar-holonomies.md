# R180. Actual waist mean matching follows from two regular polar holonomies

Let two true R176-type regularly completed upper and lower disks have a common rotational geodesic waist with the same radius and the same normalization of the material orthonormal frame. The metrics may be independently designed in the interiors. Use one longitude and one consistently directed global meridian frame for comparing their shape tensors, changing the sign of the lower *native* mixed component if both local meridian coordinates increase from the waist towards their own pole. Assume both waist shape tensors are sufficiently close uniformly to the same original rotational waist. If their nonconstant angular Fourier components of the azimuthal normal curvature match and their complete consistently oriented mixed normal curvatures match, then their azimuthal means also match. In the arithmetic reference with a common waist normalization this removes the last missing scalar after matching the two nonzero incoming/outgoing combinations; the mixed means of the two native problems are already zero by their backwards polar equations. This is a finite result, with no perturbation expansion.

Indeed let $s$ be signed meridian arclength, $r_*>0$ the common waist radius, and use $(e_1,e_2,n)$ with $e_1$ in the common signed meridian direction, $e_2$ along increasing longitude, $n=e_1\times e_2$. The rotational first fundamental form is $ds^2+r(s)^2d\theta^2$ and $r'(0)=0$. The angular moving-frame equations along this geodesic parallel are
$$
 \partial_\theta e_1=r_*M n,\qquad \partial_\theta e_2=r_*N n,\qquad
 \partial_\theta n=-r_*M e_1-r_*N e_2 ,
$$
where $M=\mathrm{II}(e_1,e_2)$ and $N=\mathrm{II}(e_2,e_2)$. Thus if $F$ is the matrix with columns $(e_1,e_2,n)$, then $F'=F\Omega$ with
$$
 \Omega=r_*M K+r_*N J,\qquad
 K=\begin{pmatrix}0&0&-1\\0&0&0\\1&0&0\end{pmatrix},\qquad
 J=\begin{pmatrix}0&0&0\\0&0&-1\\0&1&0\end{pmatrix}.
$$
No meridional normal curvature enters this connection. At the original waist $\Omega_*=\nu J$ is constant and $\exp(2\pi\nu J)=I$; for the embedded rotational reference $\nu=\pm1$ since the unit tangent of the planar geodesic waist turns once. A consistently reflected lower frame gives exactly the displayed coefficients after the stated comparison convention.

By the matching hypotheses the two actual coefficient matrices are $\Omega_0(\theta)$ and $\Omega_0(\theta)+cJ$, with $c=r_*(N_2-N_1)$ a constant. They both have rotation holonomy exactly $I$. In fact an actual regular disk immersion has a single-valued orthonormal frame on the punctured disk in the periodic polar material frame, and its frame at $\theta+2\pi$ agrees with that at $\theta$. Equivalently the flat connection has shrinking polar parallels tending to identity in rotation holonomy, and holonomies of all parallels are conjugate. This uses one complete physical $2\pi$ turn even when the coefficient functions have a smaller period.

For $\lambda$ between $0$ and $c$ let $U_\lambda'=U_\lambda(\Omega_0+\lambda J)$, $U_\lambda(0)=I$, and $H(\lambda)=U_\lambda(2\pi)$. Uniform closeness of *both* endpoints to $\Omega_*$ gives the same closeness for their entire affine coefficient segment, by convexity of the pointwise norm ball. All $U_\lambda(\theta)$ are in $\mathrm{SO}(3)$. Variation of constants and orthogonality give uniformly on that segment
$$
 \sup_{[0,2\pi]}\|U_\lambda(\theta)-U_*(\theta)\|
 \le C\int_0^{2\pi}\|\Omega_0(\theta)+\lambda J-\nu J\|\,d\theta ,
 \qquad U_*(\theta)=\exp(\theta\nu J).
$$
In particular $H(\lambda)$ lies in the same small matrix neighborhood of $I$ throughout. Differentiation of the ODE gives the exact formula
$$
 H'(\lambda)H(\lambda)^{-1}
   =\int_0^{2\pi} U_\lambda(\theta)J U_\lambda(\theta)^{-1}\,d\theta.
$$
For example, differentiate $(\partial_\lambda U_\lambda)U_\lambda^{-1}$ in $\theta$; the two terms involving $\Omega_0+\lambda J$ cancel. At the baseline the integral is $2\pi J$ because each $U_*$ commutes with $J$. The uniform estimate implies both the displayed integral and $H'(\lambda)$ itself are within $O(\|\Omega-\Omega_*\|_\infty)$ of $2\pi J$ uniformly in $\lambda$; here the small norm can be taken as the larger of the two endpoint coefficient deviations. Define the *fixed ambient matrix coordinate*
$$ p(\lambda)=\langle H(\lambda)-I,J\rangle_F,
 \qquad \langle A,B\rangle_F=\operatorname{tr}(A^TB).$$
For a sufficiently small waist neighborhood $p'(\lambda)\ge\pi\|J\|_F^2>0$ at every point of the whole segment. This is a derivative of a single fixed scalar coordinate, not a monotonicity assertion about a moving Lie-algebra projection. Both true endpoint holonomies are $I$, so $p(0)=p(c)=0$; integration of the strictly positive derivative implies $c=0$, including when $c<0$ by reversing the limits.

Hence the complete waist tensors agree once their stated components agree: $M,N$ are now identical, and near the rotational waist $N\ne0$ so the remaining meridional coefficient is $(K_g+M^2)/N$ on each side for the common waist Gaussian curvature. If the two interior metric designs are merely selected independently, this last statement requires the usual common waist Gaussian curvature (for instance the designs coincide near the waist); the holonomy conclusion about $N$ itself does not require that extra equality. This settles only the mean compatibility. Matching the nonconstant physical return, a genuine open static grip, and a quantified visible closed family are still separate conditions.
