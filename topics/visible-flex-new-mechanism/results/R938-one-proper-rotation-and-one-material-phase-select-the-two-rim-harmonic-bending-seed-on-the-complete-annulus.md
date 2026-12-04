# One proper rotation and one material phase select the minimum harmonic bending cost between the whole rims

**Proved.** For a fixed rotational material annulus, a finite set of complete Fourier modes gives a lower bound on the bending energy required by two hard rims. The minimum over all three translations, all three proper spatial rotations and one material phase reduces to singular values of one real $3\times3$ matrix depending on that phase. The same data give a Cartesian position on the annulus with both rims' complete second jets, including the signed transverse tangent. This supplies an actual starting position on a newly selected metric. Its embedding, the induced metric and the global tube must still be checked on the assembled sphere.

## Eliminating the seven registration variables

Use $g=P(y)^2(dy^2+du^2)$, $0\le y\le T$, where $dy=ds/P$ and $s$ increases from the fixed rim to the movable rim. Denote the normalized angular Fourier coefficients of their positions by $X_{L,k},X_{R,k}$ and of their derivatives in this common direction by $V_{L,k},V_{R,k}$. In particular $X_y=P X_s$ at each end. The outward *boundary* conormal has the opposite sign on the left. Move the entire right donor by a proper rotation $O$ and a translation $t$ and replace its material argument by $u+\omega$. Each of its nonconstant coefficients is multiplied by $e^{ik\omega}$ and acted on by $O$.

Write $\phi_L,\phi_R$ for the scalar solutions of $\phi''-k^2\phi=0$ with endpoint values $(1,0),(0,1)$, and $Q_{ij}=\int_0^T P^2\phi_i\phi_j\,dy$. Each $Q$ is positive definite. If $H_k$ is the harmonic interpolant of the two moved position coefficients, then the two boundary observations are
$$
 b_L=H_k'(0)-V_{L,k},\qquad b_R=(Oe^{ik\omega}V_{R,k})-H_k'(T).
$$
For any position realizing these traces the mode of $f=\Delta_g X$ has $\int P^2\phi_i f_k=b_i$. Its least possible squared norm in the mass $P^2dy$ is $b^*Q^{-1}b$ summed over the three Cartesian components. Let $\mathcal E_N$ be the sum through frequency $N$, weighted by $2\pi$ for $k=0$ and $4\pi$ for $k>0$. Any exact thick isometric realization with $|\kappa_i|\le B$ necessarily satisfies
$$
 \mathcal E_N\le 2\pi\int_0^T (B+K/B)^2P^2\,dy .
 \tag{1}
$$
Indeed its $f=(\kappa_1+\kappa_2)N_{\rm surf}$ and $|\kappa_1+\kappa_2|\le B+K/B$. The two green identities, their finite-metric-error variant and the stable radial harmonic kernels are already available. [Clamped harmonic moments](R937-clamped-harmonic-moments-and-a-global-bending-budget.md) · [Two-rim Fourier reconstruction](../scripts/r937_clamped_two_rim_fourier_bending_directions_on_the_actual_material.py)

For $k>0$, put $d=k\coth(kT)$ and $a=k/\sinh(kT)$. Write two pairs of spatial vectors
$$
 U=(-dX_{L,k}-V_{L,k},\ aX_{L,k}),\qquad
 W=(aX_{R,k},\ V_{R,k}-dX_{R,k}).
$$
Then $b=U+Oe^{ik\omega}W$. All self-products in the energy are independent of both $O$ and $\omega$. Its cross-term is $2\operatorname{Re}\sum_{ij}(Q^{-1})_{ij}e^{ik\omega}\overline U_i\cdot O W_j$ times the Fourier weight.

For $k=0$ let $A=V_{L,0}$, $D=OV_{R,0}$ and $S=(O X_{R,0}+t-X_{L,0})/T$. The pair $(S-A,D-S)$ can realize every split of $D-A$. With $\mathbf1=(1,1)^t$, its optimal split is $b=Q\mathbf1(D-A)/(\mathbf1^tQ\mathbf1)$, and the minimized zero-frequency cost is $2\pi|D-A|^2/\int P^2dy$. The translation achieving it is
$$
 t=X_{L,0}-O X_{R,0}+
 T\left[A+\frac{(Q\mathbf1)_L}{\mathbf1^tQ\mathbf1}(D-A)\right].
 \tag{2}
$$
If an allowed translation region is imposed *for a given $O,\omega$*, the zero-mode cost is an isotropic quadratic in $t$. A closest allowed point to (2) minimizes it on that region. Restricting translations can change the optimal orientation.

One can instead require a designated point $p_c$ of the true core, such as its pole, to land at a prescribed physical point $C$. Put $t=C-O p_c$. Then $S=(C-X_{L,0})/T+O(X_{R,0}-p_c)/T$. Both entries of $b=(S-A,D-S)$ again split into a fixed left vector plus $O$ times a fixed right vector. The same proper-rotation minimization below applies with this additional zero-mode cross term and the corresponding constant. A prescribed physical polar height and axis can thus be imposed before selecting the orientation; varying the landing point over an allowed set is a separate finite-dimensional search.

After the unrestricted translation is eliminated, define the real matrix $C(\omega)$ by gathering the preceding cross-terms so that $\mathcal E_N=E_*+2\operatorname{tr}(O C(\omega))$. For example $C$ includes $-2\pi V_{R,0}A^t/\int P^2dy$ and, for each $k>0$, $4\pi\operatorname{Re}\sum_{ij}(Q^{-1})_{ij}e^{ik\omega}W_j\overline U_i^t$. If $s_1\ge s_2\ge s_3$ are its singular values, the minimum cross trace over $SO(3)$ is
$$
 -s_1-s_2+\operatorname{sgn}(\det C)s_3 .
$$
This follows by applying the proper orientation constraint after a singular value decomposition. It includes rank-deficient data. Only the periodic scalar $\omega$ remains; the method gives an actual optimal proper pose at every tested phase. A finite phase grid with fill distance $\zeta$ loses at most
$$
 8\pi\zeta\sum_{k=1}^N k\sum_{ij}|(Q^{-1})_{ij}|\,|U_i|\,|W_j|
$$
in the minimum energy, by the Lipschitz bound before minimizing over rotations. Directed data and this loss can certify an exclusion for *every* pose using (1). A minimizer of a finite lower bound is a starting pose, and may still violate a hard-rim separation, the diameter, or higher frequency observations.

## One position with all six true end jets

Fix a pose and accept the moved end jets as data. The minimum forcing $f_k^0=\sum_i\phi_i(Q^{-1}b)_i$ gives a position with the required values and first derivatives. To obtain both second radial derivatives without changing those four traces, set the required end forces to $g_i=P_i^{-2}(X_{yy,i}-k^2 X_i)$. Choose a linear function $w_k(y)$ taking values $g_i-f_k^0(i)$ at the two ends, and $\rho=(y/T)(1-y/T)$. With $Q^\rho_{ij}=\int P^2\rho\phi_i\phi_j\,dy$, replace $f_k^0$ by
$$
 f_k=f_k^0+w_k-\rho\sum_i\phi_i
 \left[(Q^\rho)^{-1}\int P^2\phi\,w_k\,dy\right]_i .
 \tag{3}
$$
The new term has zero original moments and the specified endpoint values. $Q^\rho$ is positive definite. Solve $X_k''-k^2X_k=P^2 f_k$ with the given endpoint positions by the Dirichlet Green kernel. Both $X_y$ traces follow from the unchanged moments and $X_{yy}$ follows from the differential equation. Angular differentiation supplies $X_u,X_{uy},X_{uu}$, with a single material parameter on each rim. When changing from $y$ back to a given radial parameter both orders use its true chain rule. The increase of the integrated norm of $f_k$ is exactly the squared norm of the added force since it is orthogonal to the span of $\phi_L,\phi_R$.

For smooth periodic end data all frequencies converge with their needed radial and angular derivatives. For large $k$, $\phi_L,\phi_R$ and their fixed-order derivatives localize at the two ends with width $O(1/k)$ and cost at most a fixed power of $k$. The diagonal entries of $Q$ are bounded above and below by multiples of $1/k$, and those of $Q^\rho$ by multiples of $1/k^2$, from integration on the corresponding width. The off-diagonal entries are $O(e^{-kT})$ times a bounded geometric constant. Inverting costs only a polynomial in $k$. The smooth angular boundary coefficients decay faster than every inverse power, as do the resulting coefficients after any fixed finite number of derivatives for which the radial metric has the needed regularity. Alternatively, use a finite set of modes and retain the complementary modes of a full two-jet interpolation of the same moved hard ends. This latter construction is also a single $C^2$ annulus for the analytic cores and smooth shoulders here. An implementation must separately measure truncation and any numerical mismatch with those true source rims.

For further spatial variation, every angularly varying addition to the source that vanishes at the two ends and has its two $\phi$ moments zero for each mode preserves these six end jets. At an exact realization a positive-$K$ circle whose outward second form is negative definite has $f=-aN_{\rm surf}$ with $2\sqrt K\le a\le B+K/B$. The endpoint normal data give $\angle(N_{\rm surf}(y,u),N_i(u))\le B d_i(y)$, where $d_i$ is meridian length to that endpoint. Thus one can restrict a proposed Cartesian force using the convex inequalities $|f|\le a$ and $-f\cdot N_i\ge a\cos(\min(\pi,Bd_i))$ at both hard ends' original labels. These are relaxed necessary source constraints. An arbitrary source satisfying them has yet to produce the two tangent orthogonality equations, the target first form or the full normal tube. Those must be evaluated from its single resulting position. [Complete-sphere normal force and its actual metric](R940C-a-scalar-normal-force-for-the-full-physical-position-on-the-fixed-material-sphere.md)
