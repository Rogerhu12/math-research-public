# A periodic unit angular frame gives a true position and a uniform Gram bound on the negative strip

Let $g=dt^2+p(t)^2du^2$ on a compact annulus $0\le t\le t_*$, $u\in\mathbb R/(2\pi\mathbb Z)$, with $p\in C^2$ strictly positive, $p(0)=1$. Here $t$ is material meridian arclength. A future motion parameter is separate. Use the actual centered, unit-speed near-stadium waist $\gamma(u)$ in its plane $z=.01$. Write $S=\operatorname{diag}(1,-1,1)$, $J=\operatorname{diag}(-1,-1,1)$, so $\gamma(-u)=S\gamma(u)$ and $\gamma(u+\pi)=J\gamma(u)$. These encode one vertical reflection and the half-turn; their product is the second vertical reflection. The physical Fourier data below use the angular parameter of the original waist at every radial station.

## A complete continuous position from the two unit vectors

Take a $C^2$ candidate angular vector $e$ and a $C^1$ candidate meridian vector $V$. Require $e(0,u)=\gamma'(u)$ and the parities
$$
 e(t,-u)=-S e(t,u),\quad V(t,-u)=S V(t,u),\qquad
 e(t,u+\pi)=Je(t,u),\quad V(t,u+\pi)=JV(t,u).
$$
The construction applies wherever $|e|$ and $|V-(V\cdot E)E|$ have positive lower bounds, with
$$
 E=e/|e|,\qquad T=\frac{V-(V\cdot E)E}{|V-(V\cdot E)E|}.
$$
Orthogonality of the mirror matrices shows that normalization and subtraction preserve the stated parities. The first two components of $E,T$ have zero circular mean by the half-turn. The last component of $E$ has zero mean by the first reflection. In particular $\overline E=0$ for all $t$, and $\overline T$ is vertical. A bar denotes the normalized integral around the entire period.

For any continuous periodic vector $h$, let $Ih$ be the unique zero-mean primitive of $h-\overline h$. It is convolution, for unnormalized Lebesgue measure, with the periodic sawtooth $1/2-v/(2\pi)$ on $0<v<2\pi$. Its distributional derivative is the unit point mass minus the constant $1/(2\pi)$. Its absolute integral is $\pi/2$, so $\|Ih\|_\infty\le(\pi/2)\|h\|_\infty$ in Euclidean vector norm. Define the physical position
$$
 X(t,u)=I(pE)(t,u)+\overline\gamma+\int_0^t\overline T(s)\,ds .
 \tag{1}
$$
This is a single $C^2$, periodic, registered Cartesian map. Its initial value is exactly $\gamma$, since $I\gamma'=\gamma-\overline\gamma$. The reflection rule for a primitive follows either from differentiating and matching the zero mean, or from the oddness of its convolution kernel. Consequently $X(t,-u)=SX(t,u)$ and $X(t,u+\pi)=JX(t,u)$. All meridians have the same translation in (1). If $p'(0)=0$, $e_t(0)=0$ and $V(0)=(0,0,1)$, its initial radial derivative is the actual vertical unit tangent of the attached cylinder. For a two-jet cylindrical match one additionally uses the initial second derivatives in (3), including $p''(0)=0$, $E_{tt}(0)=0$, and $\overline{T_t}(0)=0$ in the current material.

Set $W=p'E+pE_t$ and $d=X_t-T$. Then
$$
 X_u=pE,\qquad
 d=IW-T+\overline T=I(W-T_u),\qquad
 \overline d=0,\qquad
 \|d\|_\infty\le\tfrac{\pi}{2}\|W-T_u\|_\infty .
 \tag{2}
$$
In particular one can bound $d$ directly by definite integrals of $W$ and values of $T$ without differentiating the latter in angle. The two columns of $dX$ in the material orthonormal basis are $(T+d,E)$. The relative Gram difference has entries $(2T\cdot d+|d|^2,\ E\cdot d,\ 0)$ in $(tt,tu,uu)$ order. If $\delta$ bounds $|d|$ on the entire annulus, then its relative operator norm is at most $2\delta+\delta^2$: the unperturbed matrix $(T,E)$ is an isometry and the operator norm of its one-column perturbation is $|d|$. For $\delta<1$ the smallest singular value is at least $1-\delta$. A strict $10^{-6}$ upper bound follows, for example, from $\delta<10^{-6}/(1+\sqrt{1+10^{-6}})$. The identities also show that when $W=T_u$, (1) is an exact isometric immersion of this fixed strip.

The actual second derivatives required for physical curvature are
$$
 X_{uu}=pE_u,\qquad X_{tu}=p'E+pE_t,\qquad
 X_{tt}=I(p''E+2p'E_t+pE_{tt})+\overline{T_t}.
 \tag{3}
$$
For a regular point use $\nu=(X_t\times X_u)/|X_t\times X_u|$ and take the generalized eigenvalues of the two symmetric matrices $(\nu\cdot X_{ij})$ and $(X_i\cdot X_j)$. This computes the principal curvatures of (1). Normalizing the input frame does not make its prescribed shape entries equal these values. Position periodicity, immersion, embedding, a global normal reach bound, and completion of a sphere each have separate hypotheses.

## One finite definition, independent evaluation, and an all-angle test

The accompanying [position evaluator](../scripts/r938_recover_the_whole_negative_position_from_an_orthonormal_angular_frame.py) uses the saved complete physical circles, including every intervening circle in an early prefix. It stores binary64 angular sample arrays of the two-jet of $e-\gamma'$ and the one-jet of $V-(0,0,1)$ at each true $t_i$. The ordinary derivatives used at the nodes are $e_t=mN$, $e_{tt}=(n_u/p-2p'm/p)N-m(me+nT)$, and $V_t=nN$ in the frame convention of the [balanced negative development](../scripts/r938_balanced_negative_development_from_the_true_circular_sector_background.py). The chosen angular derivative of $n$ subtracts the explicit local circular-sector value $-p''/\sqrt{\kappa^2-p'^2}$ and differentiates that value analytically before recombination. These formulas choose coefficients. Relations (1)–(3) use the subsequently fixed fields whether or not those choices solve the exact Gauss–Codazzi system.

Define the angular interpolation by the real periodic trigonometric interpolant of the saved arrays (cosine Nyquist convention), projected onto the indicated mirror parities. Use the quintic endpoint Hermite interpolant of the three ordinary radial data for $e-\gamma'$ on every radial interval and the cubic interpolant of the two for $V-(0,0,1)$. Shared endpoint jets give exactly the $C^2$ and $C^1$ regularity above. Add back the actual nontruncated waist tangent and constant vertical vector. The zero initial residual is set identically. The saved angular samples, radial knots, original material controls, and fixed waist constants now specify **one** continuous map by (1). Different physical solver resolutions may supply different candidate maps for the same prescribed $g$. Evaluator refinement of one saved definition changes only its quadrature and arithmetic precision. The script reports the resulting actual first and second derivatives, the original radial-development position difference, and the true end offsets in the same material labels.

Here is an explicit convergent whole-domain inequality for that definition. Subdivide each original radial cell into intervals $B$ and divide the angular period into cells $J_k$. Computations in this paragraph require outward enclosures. On $B\times J_k$ enclose $W,T$ by evaluating the fixed polynomials, trigonometric interpolants and normalization, first checking both positive pivots over the box. The actual waist angle can be obtained by integrating its compact curvature convolution, or by convolving the known piecewise-linear unwrapped angle. Both the original normalization mass and the numerator are ordinary integrals on compact intervals. Intersect quadrature cells with the source cutoff edges. For a cell touching $|x|=1$, enclose its kernel between zero and $\exp(-1/\max(1-x^2))$ on the interior, with value zero outside. This enclosure tends to zero at the edge. The given $p,p'$ follow by the original material's finite piecewise polynomial/sine velocity and definite radial integral. Exact real Fourier coefficients of frozen dyadic sample values can be enclosed by finite root-of-unity sums, including an explicit mirror projection.

For the left endpoint $u_j$ of $J_j$, enclose $(IW)(t,u_j)$ by integrating the kernel against the cell ranges for $W$. Split each cell at a kernel sign change or jump. On such a subcell its integral is the elementary signed area of an affine function, so multiplying this scalar by the vector range encloses that entire contribution. Bound $\overline T$ by the sum of cell widths times the corresponding ranges divided by $2\pi$. Since $\overline W=0$, every $u\in J_j$ has
$$
 d(t,u)\ \in\ (IW)(B,u_j)
       +[0,|J_j|]W(B,J_j)-T(B,J_j)+\overline T(B).
 \tag{4}
$$
Take the Euclidean norm upper bound of each resulting box, then the maximum on the full partition. This is a sufficient all-angle, all-meridian bound on $\delta$. Under strict positive pivots the inputs are uniformly continuous on this compact strip. As both mesh widths tend to zero, the overestimates in the two integral sums tend uniformly to zero by the oscillation of their integrands times, respectively, $\pi/2$ and one. The extra angular interval term tends uniformly to zero. Direct interval evaluation of the fixed finite formulas with increasing working precision converges on shrinking boxes. Thus this test can confirm any strict uniform margin possessed by the true continuous map. An unresolved box or a value above threshold from the coarse upper enclosure alone does not decide the opposite inequality.

The floating evaluator uses FFT angular primitives, a separate radial height quadrature and explicit physical derivatives. It reports finite readings; it has not executed (4) with directed arithmetic. The coordinate $t$ in (4) ranges over the **entire actual negative material piece**. A future marked phase family must also include one compatible middle and polar end, two-sided normal tube and its physical diameter. No whole-sphere or phase assertion follows merely from integrating this annulus.
