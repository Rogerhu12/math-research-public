# Boundary energy with freely re-registered circular hard rims

Let two actual annuli have metrics $I_0,I_1$. The same two marked material boundaries are required to map to the indicated geometric boundary circles. Choose their angular coordinates with period $2\pi$; each pair of corresponding circles has the same constant arclength density in these coordinates. Allow an orientation-preserving re-registration on each circle. This includes every re-registration connected to the original marking by a continuous family through such boundary maps. If orientation reversal is permitted, first compose with the appropriate fixed angular reflection.

Suppose the registration $F$ satisfies $m I_0\le F^* I_1\le M I_0$. Set $K=\sqrt{M/m}$ and let $k\ge\max(\sqrt M,1/\sqrt m)$. The two-dimensional Dirichlet integral changes by factors between $1/K$ and $K$. Along each boundary the angular lift obeys $1/k\le\psi'\le k$. The [circle registration and collar energy estimate](R939-a-near-isometric-circle-registration-is-uniformly-close-to-a-phase-with-an-explicit-true-collar-energy-error.md) supplies one phase per rim, shared by all boundary traces, with
$$
 \|\psi-u-\delta\|_\infty\le D=\pi(k-1)/(k+1).
$$

Let $H_i(f)$ denote the infimum of Dirichlet energy over the physical annulus with those two boundary values. For a pair of boundary functions $p$, define $p_\delta(u)=p(u-\delta)$ separately on each circle. Suppose the difference $p_\delta\circ F-p$ on the original rims has an extension into the initial annulus of energy at most $\eta(p)^2$. The triangle inequality for the boundary energy seminorm and change of variables then give
$$
 K^{-1}(\sqrt{H_0(p)}-\eta(p))_+^2\le H_1(p_\delta)
 \le K(\sqrt{H_0(p)}+\eta(p))^2 .                 \tag{1}
$$
For primal upper energies $U_i$ and feasible flux lower energies $L_i$, this entails, for every trace,
$$
 \sqrt{L_1(p_\delta)}\le\sqrt K(\sqrt{U_0(p)}+\eta(p)),\qquad
 (\sqrt{L_0(p)}-\eta(p))_+\le\sqrt{K U_1(p_\delta)} .
$$
If $I_0$ is the reference, take $m=1-\epsilon,M=1+\epsilon$. If both surfaces approximate some common metric, take $m=(1-\epsilon)/(1+\epsilon),M=1/m$.

### Bounds using collars of the actual initial annulus

Fix two disjoint parameter collars $0\le s\le w_i$ inside this annulus, starting at the respective rims. If the conductivity $\sqrt{\det I_0}I_0^{-1}$ in $(s,u)$ has operator norm at most $C_i$, a discrepancy $e(u)$ at one end extends by $e(u)(1-s/w_i)$. Its energy is at most
$$
 C_i\big(\|e\|_2^2/w_i+w_i\|e'\|_2^2/3\big).
$$
For a rotational collar in arclength $I_0=ds^2+P(s)^2du^2$, the two coefficients can instead be taken as $\int_0^{w_i} P(s)/w_i^2\,ds$ and $\int_0^{w_i}(1-s/w_i)^2/P(s)\,ds$. Add the two squared endpoint costs. For an exact smooth trace, with $M_j=\|p^{(j)}\|_\infty$, the discrepancy and its weak derivative have uniform bounds $M_1D$ and $M_1(k-1)+M_2D$.

### Interpolated boundary polygons and all real phases

If the recorded datum is the periodic linear interpolant $P_h p$ on an angular grid of spacing $h=2\pi/N$, take the moving datum $P_h(p_\delta)$. It is a linear combination of the same stored boundary traces whenever the trigonometric modes are retained. Its composition with a general angular shift need not equal the shifted piecewise linear function. The effective $N$ here is that of the original interpolating polygon, including when its edges are subdivided on a finer computation mesh. A direct, conservative pair of bounds for the discrepancy from $P_h p$ on the initial ring is
$$
 E_0=M_1D+h^2M_2/4,\qquad
 E_1=M_1(k-1)+M_2[D+(k+1)h/2].
$$
Indeed the two interpolation errors in value are each at most $h^2M_2/8$, and the derivative of the interpolant differs from the true derivative by at most $hM_2/2$ almost everywhere. Use $\|e\|_2\le\sqrt{2\pi} E_0$ and the corresponding derivative bound.

A sharper estimate retains the phase-dependent high Fourier modes. For $p=\sum_{|m|<N/2}p_m e^{imu}$, split the error into the exact rigid rotation defect and the residual variable displacement. The Fourier coefficient of the former at $l=m+jN$, $j\ne0$, is
$$
 b_l=p_m\left[\frac{N\sin(\pi m/N)}{\pi l}\right]^2(e^{ijN\delta}-1).
$$
The fundamental coefficient cancels, including the constant mode. This follows by writing the interpolant as the sum of translated triangular hat functions at the $N$ samples and integrating each hat against $e^{-ilu}$. On a collar of width $w$, extend each such mode by $\sinh(|l|(w-s))/\sinh(|l|w)$. Orthogonality and one integration by parts bound the extension energy by
$$
 2\pi C\sum_l |l|\coth(|l|w)|b_l|^2.              \tag{2}
$$
These terms vanish for a grid-aligned phase. The tail converges absolutely, bounded by the corresponding tail of $|m+jN|^{-3}$ times the squared coefficient factor, $4\coth((N-|m|)w)$, and $2\pi C$.

For the residual shift, set $v(u)=(P_h p_\delta)(u+\delta)$ and $d(u)=\psi(u)-u-\delta$. The remaining discrepancy is $v(u+d(u))-v(u)$. Its $L^2$ norm is at most $\sqrt{2\pi}M_1 D$. If $D<h/2$, its derivative has $L^2$ norm at most
$$
 \sqrt{2\pi}M_1(k-1)+hM_2\sqrt{2ND}.
$$
The two evaluated slopes of the polygon agree except within distance $D$ of one of its $N$ vertices. A jump of adjacent cell-average slopes is at most $hM_2$. Use the linear radial extension for this residual, taking width no greater than the available collar width. For each rim, add the square roots of this energy and (2), then add the two disjoint rims' squared costs. This yields one admissible $\eta(p)$ in (1).

The construction provides a necessary condition for marked annuli preserving the specified geometric rims. Its numerical use on the spindle requires enclosures for the actual trial energies and conductivity of the original inside collars, and a cover of the continuous phase parameters. The previous 64-by-64 polygon sweep alone provides none of these enclosures. The metric may admit registrations taking the original rim to an entirely different curve when such motion is allowed.

### An all-phase test by ordinary ordered eigenvalues

Use one real coefficient for the boundary constant difference, and pairs of sine and cosine coefficients on each marked circle. The unknown phases act by an orthogonal block rotation $R$. Let $D$ be any diagonal matrix with the same positive weight on the two coefficients of each sine–cosine pair. One can first restrict to any union of complete blocks. Then $DR=RD$. Suppose the collar calculation gives $\eta(Dv)\le q_D\|v\|_2$ for all coefficient vectors. By the min–max characterization of the ordered eigenvalues, for each index $i$,
$$
 \sqrt{\lambda_i(DL_1D)}\le\sqrt K\big(\sqrt{\lambda_i(DU_0D)}+q_D\big),\qquad
 \sqrt{\lambda_i(DL_0D)}\le\sqrt{K\lambda_i(DU_1D)}+q_D .
$$
Indeed apply the two primal–dual inequalities on the unit sphere of each subspace, then take the min–max. Rotation conjugacy preserves these ordinary spectra on each complete block union. This eliminates both phases at once. For an indefinite feasible lower form use $\sqrt{\max(0,\lambda_i)}$ in each individual scalar test.

For example, the contribution of a sine–cosine pair of frequency $m$ to the energy in (2), per squared coefficient norm before applying the weight, is at most
$$
 4\pi C\left(\frac{N\sin(\pi m/N)}{\pi}\right)^4
 \sum_{j\ne0}|m+jN|^{-3}\coth(|m+jN|w).
$$
Here (2) is itself an energy, or equivalently the square of the boundary energy seminorm. Distinct retained frequencies have disjoint alias sets when $|m|<N/2$. Thus use the maximum of these coefficients times their squared weights for the squared operator norm. On a single boundary with weights $d_m$, bound $M_s$ for the variable displacement correction by $(\sum m^{2s}d_m^2)^{1/2}$ times the Euclidean norm of its coefficients. These estimates directly give $q_D$. Add the two error norms within a boundary, and take the maximum of the two resulting operator norms across the disjoint collars.

### Flat strips can supply the comparison collars

There is also a comparison that needs no conductivity bound in an actual physical collar. Adjoin the same Euclidean strip $[0,w_i]\times S^1$ at each indicated boundary of both annuli. Dirichlet energy on the augmented parameter domain is the sum of the physical and strip energies. The measurable conductivity may jump at the sewn circle. The hypothetical map on the physical annulus extends on each strip by $(s,u)\mapsto(s,\psi_i(u))$. Its two-dimensional energy distortion there is at most $k$. Thus use $\max(K,k)$ for the augmented annulus. The outer circle can now carry an exact trigonometric trace, and the error bound for a nearly rigid angular re-registration uses $C_i=1$ on the known strip. All of this is a necessary consequence of a map between the original physical annuli preserving the specified seams.

An upper trial on the physical core has polygonal traces $y_i$ and core energy $U(y)$. For prescribed true Fourier values $p_i$ on the outer strip circles use the linear interpolation $(1-s/w_i)y_i+(s/w_i)p_i$. To $U(y)$ add
$$
 \sum_i\left[\frac{\|p_i-y_i\|_2^2}{w_i}
 +\frac{w_i}{3}\left(\|p'_i\|_2^2+
 \langle p'_i,y'_i\rangle+\|y'_i\|_2^2\right)\right].
$$
Minimizing over the available core trial coefficients preserves the upper bound.

For a feasible divergence-free core flux, let $j_i(u)$ be its signed outward flux density per $du$ on each seam. The strip flux $(j_i(u),0)$ in the $(s,u)$ coordinates has zero divergence and cancels the normal jump at the seam. Its energy adds $\sum_i w_i\|j_i\|_2^2$. The linear term in the dual functional on the augmented domain is $2\sum_i\int p_i j_i\,du$. Retain the period term in a stream representation of a flux on the annulus. For a finite family of fluxes with energy matrix $A$, let $J$ collect the $L^2$ seam Gram matrices weighted by $w_i$, and $B$ pair the outer test values with those fluxes. Maximizing in the available flux span gives the lower form $B(A+J)^{-1}B^T$ on its positive subspace. These formulas use already computed feasible core fields. They provide explicit finite upper and lower forms with exact Fourier boundary data for the phase-independent eigenvalue test. Outward errors in the physical core integrals and in the finite algebra must still be paid for any certified conclusion about the physical annuli.
