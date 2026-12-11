# A horizontal offset gives a two-mark stroke; an analytic flat-cuff germ forces axial symmetry

**Status: proved** for the two-mark bound, annular scalar criterion and interface theorem. Three full finite harmonic-coordinate fits on the eccentric bodies are recorded below.

## Physical input and all-Euclidean marks

Start with a single saddle disk and a flat bottom receiver as in [R1727](R1727-one-static-saddle-shoulder-with-exact-latitude-metric-and-flat-receiver.md), but take $R=.26$. The lower cuff has radius $B$ and height $-H$. Shift the upper disk horizontally by $T>0$ in the $x$ direction. The shift is the restriction of the ambient shear $(x,y,z)\mapsto(x+T\chi(z),y,z)$, with $\chi=1$ on a neighborhood of the entire hard disk and zero near the entire bottom plane. It is a proper $C^2$ diffeomorphism for any $T$.

Over a half-turn the upper body is rotated in space by $-\pi$ and its material longitude is shifted by $\pi$. The hard disk itself has half-turn symmetry about its translated vertical axis. Take its positive $x$-axis mark and the fixed lower point $(-B,0,-H)$. Write $A=A_1(R)$ and $h=R^2/2$. The upper mark starts at $(T+A,0,h)$ and ends at $(-T+A,0,h)$. For any alignment of the two whole images, the absolute difference of the two marked distances is at most twice the maximum material error. In fact for the two marks alone equality is attained by aligning the segment midpoints and directions. Thus their exact full Euclidean quotient is
$$
 d_2=\frac{\sqrt{(B+A+T)^2+(H+h)^2}
             -\sqrt{(B+A-T)^2+(H+h)^2}}{2}.
$$
This remains a lower bound for the entire closed body. It needs only a small active disk. A fixed bottom marker of the kind in R1727 can pin the receiver. In any exact rotational upper disk, the pole is its only possible strict local maximizer of Gaussian curvature, because every other upper point lies on a nontrivial rotation orbit. The hard saddle makes the pole an actual strict local maximizer. Its changed world position after the half-turn therefore distinguishes the images once the receiver is identified. The finite fits below make no claim of a common whole metric.

For the unsheared physical meridians the center in the vertical half-plane is now $(c,-d)=(.34,-.29)$ and $.018<W<.73$. The closures in the three words remain embedded for every finite set of shape coefficients. To check the bounds in R1727 with these parameters, take $s_R=\sqrt{1-2R^2}>.92$. On the hard rim $\rho/R>.95$, $|P|=|\rho-c|<.10$, $Z=z+d>.256$ and $|z_\rho|<.283$. With the notation of R1727 this gives $Z-Pz_\rho>.227$, $|z_{\rho\rho}|<1.40$, $r_{\rho\rho}<5.4$ and $|\beta_{rr}/\beta_r|<17$. Hence the four fixed degree-64 speed coefficients are positive: $v_{\rm in}\le.56$ and the logarithmic derivative at the bottom has modulus at most $2v_{\rm out}/(H-d)<7$. The upper coefficient and its neighbor together contribute less than $6$ and the lower pair less than $7.1$ to the speed mass. The available total exceeds $65\pi/2$ because $\beta_{\rm in}<0$ while $\beta_{\rm out}>\pi/2$. On the whole shoulder $\rho>.34-.73(.10/.256)>0$. The initial hard disk remains ordered in the half-plane angle since $z+d-(\rho-c)z_\rho>.256-.34(.283)>0$ there. The flat return disk occupies the later angular interval. These properties survive application of the ambient shear. The numerical conformal coordinate is tested separately for monotonicity.

## A complete scalar test on the static annulus

Let $g$ be the smooth metric of an embedded candidate shoulder, with its two boundary components supplied by the physical pieces. Solve the scalar Dirichlet problem $\Delta_g u=0$, with $u=0,1$ on the two rims. Then the shoulder admits rotational metric coordinates with these rims as orbits if and only if
$$
                 |du|_g^2=\Phi(u)
$$
for one positive function $\Phi$. Indeed, in radial arclength $g=dt^2+r(t)^2dq^2$ the unique Dirichlet solution has $r u_t$ constant. Conversely use the conformal equivalence of a smooth Riemannian annulus with a round annulus. Its harmonic measure $u$ is the normalized log-radius and has nonzero gradient throughout, including the smooth boundary by Hopf's lemma. A harmonic conjugate $v$ on the cover has positive period $P$ after orientation. Thus $(x,q)=(2\pi u/P,2\pi v/P)$ are global cylindrical coordinates of degree one and the conformal factor is $(P/2\pi)^2/|du|_g^2$. This proves sufficiency. At each rim the angular coordinate is proportional to actual arclength once the scalar criterion holds. The two additive angular constants are harmless for shifts. In the saddle quadrants the positive $x$ ray fixes this convention. Matching the first derivatives of the material rotations at the two seams also matches their second derivatives in the fixed $C^1$ metric: the Christoffel transformation law gives the second jet of an isometry from its first jet. The jets are already prescribed by the physical hard charts.

In the actual search the symmetric positive Dirichlet form is assembled in a sine-by-cosine Galerkin basis with zero boundary variations. The source fits $\log|du|_g^2$ by eight scalar cosine modes of $u$, tests both physical boundary flux densities and solves a higher-order harmonic problem for validation. A separate material diagnostic uses the level sets of a seam-locked clock. It blends the angular variation of $u$ to zero to second order at each rim, rejects a nonmonotone resulting clock, and puts true azimuthal arclength on each resulting level loop. The sampled Cartesian coordinates then supply all three relative initial Gram defects at 17 phases through the entire half-turn. This last numerical interpolation and differentiation has finite angular error even in the arclength row.

## Local theorem for a real-analytic shoulder

Suppose one side of a regular plane circular cuff is real analytic up to the boundary and that its exact metric admits rotation with the cuff as an orbit. Suppose its tangent plane coincides with the cuff plane there. Then the germ is a surface of revolution about the perpendicular through the center of the circle. If the physical immersion is analytic on a connected extension, the same ambient rotation field is tangent throughout that extension.

To prove the local assertion, choose one-sided intrinsic geodesic distance $t$ normal to the cuff and $q$ proportional to its oriented arclength. These coordinates are analytic for an analytic metric, analytic circle and regular immersion. Metric rotation gives $g=dt^2+r(t)^2dq^2$, $r(0)>0$. The ambient curvature vector of the circle lies in the tangent plane at $t=0$, so its geodesic curvature has magnitude $1/r(0)$ and $|r'(0)|=1$. Subtract the cuff height and let $z$ be the resulting ambient height. Its differential vanishes on the cuff. If the height is identically zero near the whole circle, the local assertion holds on that planar germ. Otherwise let $a(q)t^k$ be its first nonzero Taylor coefficient there, with $k\ge2$. In these coordinates the exact Darboux equation is
$$
 z_{tt}(z_{qq}+rr'z_t)-(z_{tq}-r'z_q/r)^2
       = K r^2(1-z_t^2-z_q^2/r^2).
$$
Here $K=-r''/r$ depends only on $t$. The leading coefficient on the left is $k^2(k-1)r(0)r'(0)a(q)^2$ at order $2k-3$. Therefore $a(q)^2$ is constant; $a$ is nonzero and constant on the connected circle. If the first angularly varying coefficient were $c(q)t^j$ with $j>k$, take the nonconstant part at order $k+j-3$. The only such contribution is
$$
   r(0)r'(0)k j(k+j-2)a\,[c(q)-\overline c].
$$
Terms involving $z_{qq}$ enter at least one order later. The mixed square starts at order $2j-2$, and the angularly varying part of the right-hand side enters later because $K=O(t^{2k-3})$. This contradicts the choice of $j$. Analyticity now gives a radial height throughout a collar. The Taylor argument also establishes formal radiality in the smooth finite-leading-order case; the step from formal equality to collar equality uses analyticity.

The horizontal projection near the cuff is a local orientation-preserving or reversing diffeomorphism, and its metric is the radial metric $g-dz^2$. Its intrinsic circle shifts are plane isometries on the developed collar. Their action on the cuff determines them to be the rotations about its center (using the chosen orientation of the angular parameter). Together with the radial height this gives the actual ambient rotational symmetry. On an analytic extension the normal component of the corresponding ambient rotation field vanishes by analytic continuation. Equivalently one can use its scalar triple product with the two coordinate derivatives in each regular analytic chart. This conclusion uses the region of physical analyticity, not the trial harmonic or meridian coordinates.

In particular the analytic shoulders of R1727 cannot solve their static metric equation exactly. The present shear is only piecewise analytic, yet it is identically zero in an entire cuff neighborhood. The **unsheared** immersion underneath is analytic on the whole open shoulder and analytically up to the cuff. If the sheared trial had an exact rotational metric, the local theorem would force this unsheared immersion to be axial on that open neighborhood and thus throughout. Its inner rim is the centered saddle curve with varying height and is not an orbit of this rotation. More explicitly, the axial field transverse to that curve would have to be tangent to the hard saddle at it by two-jet matching; at $q=\pi/4$ the hard curve has zero height and nonzero angular height derivative, and the horizontal radial derivative there is perpendicular to the horizontal azimuthal direction. The axial field is not tangent there. This contradiction excludes an exact zero for the finite analytic carrier in all three words. It gives no numerical lower bound on the defect of general smooth or increasing-degree inputs. A genuinely nonanalytic interface, a moving noncircular interface or a different closed mechanism remains available.

## Original complete runs

Run 48699597165, scientific trigger 8ff26497fe35894c79af504ce33a640407c9777a, uses the [eccentric producer](../scripts/r1731/eccentric_saddle.py) and unchanged [R1727 geometry module](../scripts/r1727/static_saddle.py). All words use $R=.26$. The three fitting stages have shape orders $(4,3),(7,5),(9,7)$, harmonic orders $(5,4),(7,6),(9,8)$, and iteration limits 160, 250 and 340. The final validation uses $113\times192$ points and harmonic orders $(12,11)$.

| word $(H,B,T,v_{\rm in},v_{\rm out})$ | job | actual iterations | two-label displacement | final harmonic log-density residual | maximal boundary flux defect | 17-phase Gram defect | sampled principal curvature | centered diameter diagnostic |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| near $(.47,.55,.50,.50,.53)$ | 149695539259 | 45,194,340 | .404766 | 1.026 | .1643 | 3.529 | 11.541 | 2.105 |
| middle $(.53,.59,.57,.53,.56)$ | 149695539817 | 40,153,340 | .447705 | 1.442 | .3065 | 4.480 | 10.933 | 2.326 |
| far $(.58,.62,.59,.56,.59)$ | 149695539698 | 39,187,340 | .455578 | 1.516 | .2911 | 4.209 | 10.800 | 2.370 |

All nine stages returned normally. The first two stages of each word converged under the prescribed objective stopping rule; all final stages used the full iteration budgets. None reached the whole metric or curvature target. The radial diagnostics are finite samples and do not certify the actual diameter.

| word | JSON SHA-256 | NPZ SHA-256 |
|---|---|---|
| near | 6e75b3d0c76c075d8326d225a9004c0813521096a1472bc029d400e10767b32b | e74eab9f07ff3c4bb660e3f3d91b811cf1185644af10036ee4f96e705e6bf040 |
| middle | 954dc46694ba7271f0c9f504a398e1379ca09df60811e10fc4207dc29cb45d0e | b057a8b623bc234c7324fb2bb23414c2c6bc23be207fe714d2138b95d60fe16b |
| far | 6ab5bbc3b1dc4758342cdf25c7044b78031f323a2a208588d79696df4ab4220d | 8ccbf2302ac36f8ccd46b1ac5c9dc0828229b0b332d7553df7fc419a66d47674 |
