# A sixth harmonic matched at both cylinder rims and an actual finite-parameter closed position field

**Static proof and numerical status.** Start with the previous two-waist $m=3$ reference, and on the first half add $k\sin^3(2\pi y)\cos(2\pi y)$ to its turning angle. Use the exact new terminating decimals
$$ c=-.5014824793677607,\quad d=.7931279734076653,\quad k=.06410821791077513. $$
Keep $p=.17,H=.061,g=.1$ and the same physical speed $\ell=1+g(\sqrt{\phi_y^2+1/4}-4)$. The separate directed run on these new coordinates proves again $D<1.251$, reach $\ge.127$ by the signed meridian normal-tube proof for the previous geometry. It obtains its own midpoint radius $(.35783266,.35819278)$, outer half-height $(.00992972,.01103544)$, positive signed radii $>.03744$, limb margins $>.04219,.01225$; the displayed supremum of its diameter cell bounds is $1.247736$. The following two-order endpoint compatibility for this reference is **numerical evidence**, not a proof of an exactly vanishing Jacobi or nonlinear residual.

Expand the physical position as $X+qV+q^2W$; no one-half is included in $W$. Let $V=(A\cos m u,-A\sin(mu)/m,J\cos mu)$ in the rotating cylindrical frame, with $m=3$, and write the $n=2m$ harmonic of $W$ as $(a\cos nu,b\sin nu,j\cos nu)$. A free angular mean of the full Gram is allowed at this discovery stage. Denote $P=-(m-1/m)A$, $Q=-mJ$ and set
$$ C=-(P^2+Q^2)/(4r),\quad M=(A'P+J'Q)/2,\quad N=((1-m^{-2})A'^2+J'^2)/4.$$
Indeed the coefficients of $|V_u|^2/(2r)$, $V_y\cdot V_u$, $|V_y|^2/2$ in modes $\cos nu,\sin nu,\cos nu$ respectively are $C,M,N$. Expanding all Gram components through second order gives
$$
 b=(-a-C)/n,\qquad
 a'=-\ell((n^2-1)\sin\phi\,a+n^2\cos\phi\,j)/r
       +(\ell\sin\phi\,C+nM)/r-C',
 \quad j'=-(\sin\phi\,a'+N/\ell)/\cos\phi.
$$
These equations follow directly from the $uu,yu,yy$ components in that order; no boundary periods are discarded. The regular horizontal-ring condition fixes $a(y_*)$ by $a'(y_*)=-N(y_*)/\ell_*$. One angular height $j(y_*)$ is free. The program integrates the inhomogeneous particular solution and the homogeneous solution separately. It chooses $j(y_*)$ to cancel the outer rim height and measures the remaining inner rim height. The initial series uses the first two analytic derivatives to avoid dividing by zero at the turning ring.

On the earlier $k=0$ geometry the resulting inner residual approaches $-.017223707$, so the already small $m=3$ heights do not suffice. Keeping the two first-order endpoint heights at zero and moving $k$ from $.05$ to $.10$ changes the second-order signed mismatch from approximately $-.004024$ to $+.010640$. A free three-variable solve of all three residuals, with last IVP start cut $2\,10^{-7}$ and relative tolerance $4\,10^{-12}$, gives the exact decimals above as finite coefficients. Its three observed residuals are $(6.1\,10^{-15},-3.6\,10^{-12},2.6\,10^{-12})$. The fitted central value $j(y_*)$ is $-15.82123397338$, the endpoint $A$ values are about $-.26212022,76.78498331$, and $a$ values about $.1842431,21958.13$. This fits the actual two cylindrical rims to second order; it does not construct an infinite expansion or an exact finite-amplitude solution.

For a concrete closed finite position field, `finite_twojet.py` evaluates the regular shoot on uniform meridian nodes, sets the two vertical perturbations to zero at the endpoints, and interpolates the six real angular amplitudes by degree-five B-splines with zero first and second derivatives at both endpoints. Thus the cylinder radius curves match their two actual spatial jets, whatever the small original IVP endpoint error. Close by the two exact cylindrical patches and reflection as in the static reference. At $q=.00045$ the new physical meridians have nonzero Fourier orders three and six. The endpoint equilateral triples at longitudes $0,2\pi/3,4\pi/3$ and their longitude shifts by $\pi/3$ have radius difference $2q|A(1)|>.06910$, since the sixth harmonic cancels and the two sine channels vanish. Centered RMS radius is invariant under all Euclidean motions, so this is a material lower bound for the phase-shifted physical maps. For the 256-span coefficient field, B-spline nonnegativity and partition of unity bound the position change everywhere (including cylindrical pieces) by
$$
 q\sqrt{\max(\|A\|_\infty,\|B\|_\infty)^2+\|J\|_\infty^2}
 +q^2\sqrt{\max(\|a\|_\infty,\|b\|_\infty)^2+\|j\|_\infty^2}<.03964.
$$
Here one may replace each norm by the maximum absolute value in its actual B-spline control vector. Hence $D<1.251+2(.03964)<1.3303$ and the material ratio exceeds $.0519$ for the realized finite coefficient field. Neither the base normal tube nor exact isometry transfers on the strength of this position bound.

The 64, 128 and 256 span fields at this same $q$ give measured relative angular Gram suprema $.01613290075,.01613289667,.01613289667$ on the 733-by-191 shifted audit, each against its own angular mean at this discovery stage. The resulting high-resolution field is not a one-ppm field, and meridian interpolation alone does not remove the truncation in physical amplitude. Pure angular translation on the unmarked entire image has $\delta_E=0$ even after any common postrotation. Its noncircular cylinder profiles do not contain proven circular open arcs, and the two-marker circular-window theorem must not be attached to them without changing the actual input. The base's strict tube must also be verified anew if a finite successor passes the curvature test.

The files used here are `second_shoot.py` (both angular orders), `new_twojet_tube.py` (directed static proof for these new decimals) and `finite_twojet.py` (generated closed finite positions). From their directory call `shoot(3,.17,.1,c,d,k,rad=2e-7,tol=4e-12)` from the first for the numerical residuals, or run the latter two as ordinary Python programs with a single BLAS thread. The varied reference parameters are discovery variables, not a fixed-metric convergence sequence.

## Exact finite-control inequalities and scope

The finite producer explicitly repeats the first and last three quintic controls to impose the endpoint two-jets exactly. The 256-span binary coefficient digest is `bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411`. The separate exact rational consumer uses q=9/20000, s1=3907/50, s2=22063 and verifies the squared control-norm comparisons, obtaining position displacement <15852303/400000000, triple witness 1945174625099667/28147497671065600 and D<266052303/200000000. Thus the stated .0519 material ratio is an exact bound on this specified finite field. It does not imply injectivity or the .1D tube for the finite field.

The finite 601×181 curvature observation was 6.6751112 with minimum sampled area element .10852695. An actual circumferential arclength registration used U_u=|X_u|/mean|X_u| and the full U_y integral, hence Y_y=X_y-X_u U_y/U_u. Its 521×384 observation gave relative full Gram .0116901834 and mixed component .00676332 against its new radial mean. Exact threefold/reflection symmetry fixes each multiple of π/3 in the registration, preserving the six witness labels. This is discovery of a new material reference, not convergence for the old g. The unmarked image change remains exactly zero. The normal projection to an ordinary circular torus failed a support test at signed offset −.126; that failure is not a proof of self-intersection or inadequate reach.

[R9006](../results/R9006-turning-ring-second-variation-obstruction.md) proves the new positive second-variation mean obstruction: changing q from the axisymmetric reference cannot supply a twice differentiable fixed-g path with this m3 velocity. Matching m6 alone must not be mistaken for removing the mean equation.

## Preserved producer identities

| Source | SHA-256 |
|---|---|
| `second_shoot.py` | `d0e2ac7b922fd3c7e565826f45ea5d669e9a9ba33c686adb73be0cef61077cb5` |
| `new_twojet_tube.py` | `26a475dccc3bb3734db78a6826e6b439c023b9e62cf250d77bf92db79f8296f5` |
| `finite_twojet.py` | `3bdaf5e0ea7a52d71ac588c3d55061e5476199350ac0b2eaf6e9f084d03675c5` |
| `finite_twojet_control_bounds.py` | `91a00673b31e3f7071429da0671631574211a38b1d709bb40a5b30e9ea08206e` |
| `finite_field_curvature.py` | `e7f738ed1bd54568d9dc3f2159270f471bfa52ea24a1f7924601aa6e33695dc7` |
| `arclength_register.py` | `b16124b241db26895ffe803410b02d58dec70fde8eede3bb10e183e21a25d009` |
