# Curvature bounds the pole separation on one finite two-cap motion

**Proved.** Use the exact thick two-mode metric and the two terminal material disks of [R1599](R1599-two-finite-parabolic-caps-on-the-thick-matched-sphere.md). Every closed isometric embedding containing these disks with reach at least $.1D_0$ has pole chord less than $10.82612$. The cap axes may be tilted and their angular phases are unrestricted. There is no ambient symmetry assumption on the joining annulus. The prescribed terminal chord of approximately $10.2022$ is smaller than this upper bound. The following exact compatibility condition also determines the initial quadratic change of this same macroscopic pole stroke for a differentiable launch along its mode-two polar isometries. The complete finite common-metric motion is open.

## A scalar comparison from the full curvature tensor

Give the lower half the metric $ds^2+r(s)^2dq^2$, $p=r'$, with $s$ increasing from its pole toward the waist. This coordinate also applies separately to the upper half starting at its own pole. Let $v$ be the unit chord direction from the lower to the upper pole and $h=F\cdot v$; reverse $v$ when measuring the rise from the upper pole. Put $y=\langle h\rangle_q$ (uniform angular mean), $w=y'$ and $\eta=\arcsin w$. Use $E=\partial_s$ and $T=r^{-1}\partial_q$. With the second form taken relative to a unit normal $N$,
$$
 w'=\langle h_{;EE}\rangle=\langle (N\cdot v)II_{EE}\rangle,\qquad
 \frac{p}{r}w=\langle h_{;TT}\rangle=\langle (N\cdot v)II_{TT}\rangle .
$$
The second equality uses the periodic integral of $h_{qq}$. Since $h_s^2+(h_q/r)^2+(N\cdot v)^2=1$, Jensen's inequality gives $\langle|N\cdot v|\rangle\le\sqrt{1-w^2}$. A reach lower bound $\tau$ implies $|k_i|\le C$ whenever $C\ge1/\tau$. At fixed Gaussian curvature $K=k_1k_2$ the eigenvalues obey
$$
 |k_1+k_2|\le C+K/C,\qquad |k_1-k_2|\le C-K/C.
$$
For the first inequality expand $(C-k_1)(C-k_2)\ge0$ and $(C+k_1)(C+k_2)\ge0$. For the second use one plus and one minus factor. The absolute difference of the diagonal entries in any orthonormal basis is at most $|k_1-k_2|$. It follows at every $|w|<1$ that
$$
 |\eta'|\le C,\quad
 \eta'\le C+K/C-(p/r)\tan\eta,\quad
 \eta'\le C-K/C+(p/r)\tan\eta .
$$
The angular Hessian entry alone gives $\eta\le\arctan(Cr/p)$ on the increasing-radius half when $p>0$. At $p=0$ retain $\eta\le\pi/2$. The Lipschitz bound for $\eta$ extends through $\eta=\pm\pi/2$ by continuity (or by applying the chain rule to $\arcsin((1-\delta)w)$ first). The pole chord is exactly the sum of the two height rises to the same material waist mean. No planar-waist or common equatorial plane is needed for this cancellation.

At the actual disk radius $r_b=.75$ the circular mean height rise from its pole is at most $\gamma r_b^2(\lambda+\lambda^{-1})/4$, and $w$ is at most $\gamma r_b p(\lambda+\lambda^{-1})/2$, where $p=(1+\gamma^2 r_b^2)^{-1/2}$. Indeed the two horizontal position averages and their radial derivatives vanish in the exact cap formulas. The remaining vertical mean is multiplied by the scalar product of the cap axis with the directed pole axis. Thus even an arbitrary tilted upper cap satisfies both upper initial conditions. Use $\lambda=1.20,1/1.17$ respectively and $C=1/1.1386$, since the true $D_0>11.386$.

## Finite box and directed integration

The [144-bit checker](../scripts/r1511-explicit-outer/polar_chord_envelope.py) encloses both matching parameters in the R1594 box, including all five remaining meridian pieces on both hemispheres. On a graph use $c=z_s=\nu$, $p=\sqrt{1-c^2}$, $k=\nu_r$ and $K=kc/r$. On the turn $ds=b\,dx$, $\theta=\theta_0+(\pi/2-\theta_0)h(x)$, $k=\theta_x/b$ and $dr/dx=b\cos\theta$. Interval integration of $dr$ encloses the radius continuously from the actual turn entrance. On each end of the angular-speed ramp the unit coordinate is intersected with $[0,1]$ before bounding its two increasing primitive and speed polynomials by their endpoint values.

Here is the scalar upper update. Suppose $U$ bounds $\eta$ at the left end of a slab of length at most $d$. Any comparison line through $U$ with slope in $[-C,C]$ stays between $U-Cd$ and $U+Cd$. Evaluate upper bounds for the two tangent right sides there using the enclosed $p/r,K$; omit the respective tangent bound when its argument can cross the corresponding vertical endpoint. Take the lesser of these upper bounds and $C$, then enlarge it to $-C$ if smaller. A line with that slope bounds the true solution: at a possible contact the right side is bounded by the chosen slope. Equivalently, first take a strictly larger slope and pass to the limit. Also intersect with the angular upper obstacle on the whole slab. For the height increment use the upper sine over the resulting peak-phase bound, using $1$ if $\pi/2$ can be reached. Positive slopes use the upper interval length and negative slopes the lower length in the endpoint update.

Four resolutions of $100,300,900,2700$ slabs per full normalized piece (with the three ramp intervals subdivided separately) give whole-chord upper bounds $10.88449,10.84521,10.83103,10.82612$. Omitting the two sum/difference inequalities gives $11.42940,11.42368,11.42177,11.42114$. Each resolution independently covers the closed root box and the continuous latitudes; the result uses the last upper endpoint directly. [Validated computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48573171372).

## The actual first and second changes at launch

Write a displacement from the initial rotational surface as $Y=F-F_0$, and put $a=\langle Y\cdot e_r\rangle$, $f=\langle Y\cdot e_z\rangle$, $A=\langle|Y_s|^2\rangle$, $B=\langle|Y_q/r|^2\rangle$. For any exact isometry of the original metric, the angular Gram entry and the meridian Gram entry give
$$
 2a=-r B,\qquad 2(pa_s+cf_s)=-A .
$$
Indeed $\langle e_\theta\cdot Y_q\rangle=a$ by angular integration by parts. As $p_s=-kc$, $c_s=kp$, on every compact annulus with $c>0$ integration gives the **exact finite identity**
$$
 2[f]_{\rm ends}=[prB/c]_{\rm ends}
      +\int\left(\frac{kr}{c^2}B-\frac{A}{c}\right)ds .
$$
In particular a motion differentiable at zero in spatial $C^2$ has zero first variation of the axial pole distance. Equivalently the linear equations give $a^{(1)}=0$, $c f_s^{(1)}=0$. This conclusion alone does not require differentiability of the whole time class allowed by the problem.

For the second-order statement fix the bottom disk axis and phase at launch, $\lambda_-(t)=1.20^t$. Its initial velocity in mode two is $V=\beta Y_2$, $\beta=\gamma\log(1.20)/2$. The unit-normalized field on the open paraboloid has $f_2=r^2$ and $a_2=-2\gamma r^3/3$. The unique continuation of the *linearized isometry field* across the regular open annulus is the full R1594 mode two. To verify uniqueness without a frequency assumption, write any difference field in the cylindrical frame $(e_r,e_\theta,e_z)$ and take its Fourier coefficients. The angular row gives $a+b_q=0$ for cylindrical components $a,b$. The remaining equations are $p a_s+c f_s=0$, $r b_s+p(a_q-b)+cf_q=0$. Each nonzero Fourier frequency therefore solves a linear ODE with continuous coefficients away from the poles and zero initial data on the cap. For frequency zero the only possibilities are constant vertical translation and axial rotation, both fixed by the same cap. This determines the velocity up to the other pole. In particular the two reflected cap quadratic anisotropies must have the same complex phase and magnitude to first order, after removing any common ambient velocity.

For the R1599 realization with axial pole chord, choose a top cap clock with that first jet and permit upper rigid pose of order $o(t)$ in the cap's pole frame. The coefficient $d_2$ in $d(t)=d(0)+d_2t^2+o(t^2)$ is forced. On the increasing half put
$$
 A_2=\tfrac12\bigl[\tfrac54(a_{2,s})^2+(f_{2,s})^2\bigr],\qquad
 B_2=\frac{(9/4)a_2^2+4f_2^2}{2r^2}.
$$
Then
$$
 d_2=\beta^2\int_0^S
        \left(\frac{kr B_2}{c^2}-\frac{A_2}{c}\right)\,ds .
$$
Insert the first field in the finite identity on an annulus between cap rims and divide by $t^2$. Reflection gives two identical integrals, canceling the factor two at the left. On either cap the signed mean height is given by its exact disk formula. An upper infinitesimal rigid pose of size $o(t)$ changes its vertical mean rise only by $o(t^2)$. Equivalently the same quadratic integral on the polar pieces has vanishing pole boundary terms, since $Y_2=O(r^2)$ and its first derivatives are $O(r)$. This computation fixes the quadratic coefficient from first-order data even if the entire family lacks two time derivatives. It requires the stated spatially differentiable launch.

The coefficient has a determined sign on the **entire** R1594 root box:
$
                  -.042744<d_2<-.035397 .
$
Thus this differentiable finite-cap launch must first *decrease* the pole distance. A later outward stroke requires reversal. To certify the sign, the [176-bit calculation](../scripts/r1511-explicit-outer/polar_stroke_coefficient.py) evolves $(a_2,f_2)$ by the true two-component meridian system of R1594. On the paraboloid, after changing to $r$, the unscaled integrand is $-1.2r^3\,dr$. On a straight cone $w=dz/dr$, $f_{2,r}=m$ is constant and $a_{2,r}=-wm$, giving $-(1+5w^2/4)m^2\,dr/(2w)$. Both integrals are exact. On each drop and on the turn, propagate the two-by-two fundamental matrix with the R1594 interval Taylor recurrence, enclosing the turn radius by its true speed integral. For a full step $[0,h]$, bound both the intermediate state and the terminal state with the same Taylor polynomial and the remainder $h^d\sup\|T_d\|_\infty e^{h\sup\|M\|_\infty}$. Evaluate the polynomial over $[0,h]$ for the integrand and at $h$ for the next matrix. Dyadic prefix products preserve the physical order. Substitute the enclosed $(a_2,f_2)$, their two ODE derivatives and the true meridian coefficients in the scalar integrand over the full step. The degree-nine, 100-middle-step run already gives $d_2<-.02317$. Degree twelve with 360 middle steps gives the displayed enclosure. [Original directed computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48573701163).

The [physical position computation](../notes/2026-12-10-r1603-finite-polar-stroke-and-whole-annulus.md) uses this coefficient to reach the original finite stroke, preserves the two cap images, and gives every material latitude its prescribed length. Its remaining radial Gram error at that endpoint exceeds $.63$. The comparison theorem limits a finite geometric observable of any exact thick completion, but does not assert that this prescribed endpoint is attainable.