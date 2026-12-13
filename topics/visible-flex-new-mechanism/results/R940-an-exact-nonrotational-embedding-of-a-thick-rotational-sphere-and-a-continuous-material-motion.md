# An exact nonrotational embedding of a thick rotational sphere and a continuous material motion

**Proved.** For every sufficiently small fixed real $e\ne0$ there is a metric of revolution on a material sphere and a $C^2$ embedding in three-space inducing exactly that metric, with the following properties.

* The initial diameter is below $4.4$ and reach is at least $.54$.
* The geodesic waist is planar and has length $2\pi$. Its curvature in material angle is
$$
              1+\frac{e}{\sqrt{8/5}}\cos(2\theta)+O(|e|^{3/2}).
$$
* The same metric has a rotational embedding, and the two embedded images are not congruent.
* On the nonrotational embedding, the material motion given by a continuous quarter turn of the angular coordinate is exactly isometric, with the same thickness throughout and marked displacement larger than $.52|e|$. The motion is continuous in $C^2$. Its action is nonambient.

The construction solves the full matching equations at fixed nonzero amplitude. The control of the reference metric parameters is part of the existence proof. Once chosen, all of them stay fixed throughout the angular motion.

**Limit of this result.** The unmarked image of that motion is constant, so $\delta_{\rm E}=0$. The other embedding is a separate image with the same metric. No continuous path to it is proved. The small-amplitude theorem supplies neither the required macroscopic marked displacement nor a numerical value of the admissible radius.

## Equations used in the proof

Use the strip, material assignment and polar equations (1) through (6) of the [approximate inverse for the actual sphere](R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md). This construction uses the [simultaneous angular and Airy gaps](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md), the [fixed geometric principal part and material angle recovery](R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md), the [coupled inverse](R940-the-coupled-Airy-inverse-including-the-mean-resonance-and-elliptic-side-terms.md), and the [whole polar disk](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md).

The unknown $X$ consists of the material coordinate perturbation on the negative strip, two fields on the full strip vanishing on the negative part, and the scalars $\beta,\Omega$. Write $\mathcal F(X)$ for the augmented residual, with the waist parameter $e$ and the positive-side profile parameter $\alpha$ external. The desired equations are $\mathcal F(X)=0$ and $\Omega=0$. We first solve the augmented equations for all $\alpha$ in one small interval and then use a scalar sign change. The differential estimates of the approximate inverse proof give (in its notation)
$$
 \begin{aligned}
 \|\mathcal F(X)\|_r &\le C(1+\|X\|_{r+50}),\\
 \|\mathcal I_X D\|_r
   &\le C\big(\|D\|_{r+50}+(1+\|X\|_{r+50})\|D\|_{100}\big),\\
 \|(\mathcal F'(X)\mathcal I_X-1)D\|_{100}
   &\le C\|\mathcal F(X)\|_{101}\|D\|_{150}.                             \tag{1}
 \end{aligned}
$$
Use these at the fixed finite orders $100\le r\le M$, $M=10000$. Take a fixed low neighborhood $\|X\|_{200}+|\alpha|+|e|<\epsilon$ on which these estimates and (13) there hold. All constants may depend on $M$. The large integer here keeps apart the orders in the elementary smoothing estimates below.

## Smoothing that preserves the latitude constraints

For $N\ge1$ we require linear maps $S_N$ taking corrections of finite regularity into smooth ones within the linear constraints on the unknowns. For $1\le i\le j\le M$, use bounds
$$
 \begin{aligned}
        \|S_N H\|_j&\le C N^{j+1-i}\|H\|_i,\\
        \|(1-S_N)H\|_i&\le C N^{i+1-j}\|H\|_j\quad (j\ge i+1).           \tag{2}
 \end{aligned}
$$
In particular $\|S_N H\|_i\le C\|H\|_{i+1}$ by the second estimate. The scalars are unchanged.

Here is one construction. On finite intervals extend functions at the ends by the linear extension of the approximate inverse proof, allowing reflected coordinates, and cut off a fixed distance away. For the two fields zero on the negative part use the zero extension to the left and a continuation at the right endpoint. For each coordinate use convolution at scale $1/N$ with a smooth compactly supported kernel of integral one and moments zero through degree $M$. In the longitudinal coordinate take a kernel supported in $(1,2)$, using the values at $t-y/N$; thus the two fields supported on the positive part stay zero at and to the left of zero. In angle use an even kernel and periodic continuation. Such kernels are obtained by multiplying a nonnegative smooth bump by a polynomial: the finite moment matrix is positive definite since the integral of the square of a nonzero polynomial against a positive bump is positive. The angular kernel can be symmetrized. On each interval, differentiating the scaled kernels or using Taylor expansion and the vanishing moments gives (2) without the two occurrences of $+1$ in the exponents before reimposing boundary conditions.

For the perturbation of the longitudinal assignment subtract its two boundary traces times fixed smooth functions that are one at the corresponding end and zero at the other. For the angular perturbation subtract its left derivative trace times a fixed function having derivative one there. This linear projection preserves angular parity and is the identity on the original constraints. It costs at most one derivative, proving (2) by applying the projection to the smoothed fields and to their differences from the inputs, respectively. Only finitely many kernel and extension estimates are used.

## Starting the iteration on an interval of actual metrics

For the zero-amplitude rotational solutions $X_{\rm rot}(\alpha)$ of the approximate inverse proof, take a small interval $[-\alpha_0,\alpha_0]$ with the states and parameters inside a quarter of the low neighborhood. By (14) there the scalar component of the first variation for unit waist data, denoted $\Lambda(\alpha)$, has strict opposite signs at the two endpoints. Write $Z(\alpha)$ for the full first variation. It is smooth in the spatial variables with finite $M$ norm bounded uniformly on the interval. Indeed the geometric part was obtained there from a scalar frequency-two equation on a bounded interval with a fixed nonzero terminal slope at zero parameter. The material transport has just that same angular frequency at the rotational solution, and all the remaining operations there preserve smoothness, including the extension across zero. Dependence on $\alpha$ is continuous in these norms.

For fixed $e\ne0$ start at
$$
                 X_0=X_{\rm rot}(\alpha)+e Z(\alpha).
$$
The only direct dependence of the residual on $e$ is the subtraction in the waist normalization. Since the differential at the rotational solution was solved exactly, Taylor's theorem and the second derivative bound give
$$
       \|\mathcal F(X_0)\|_{100}\le C |e|^2,\qquad
       \|X_0\|_M\le C,\qquad \Omega_0=e\Lambda(\alpha).                   \tag{3}
$$
All constants are uniform on the interval.

## A convergent iteration at that fixed amplitude

Let $N_0=|e|^{-1/600}$ and $N_{n+1}=N_n^{3/2}$. At a state $X=X_n$ denote $N=N_n$, $D=\mathcal F(X)$, and take
$$
           H=-\mathcal I_X D,\qquad X_{n+1}=X+S_N H .
$$
The induction bounds are
$$
                 \|D\|_{100}\le N^{-1000},\qquad \|X\|_M\le N^{400}.       \tag{4}
$$
Keep the states inside the low ball. The first step satisfies (4) by (3), since $|e|^2=N_0^{-1200}$. The radius of $e$ will be reduced finitely many times to allow the fixed constants.

Assume (4). By (1), $\|D\|_{M-50}\le C N^{400}$. Interpolation of the residual norms between $100$ and $M-50$ gives $\|D\|_{251}\le C N^{-978}$. Indeed the interpolated exponent is $-1000+1400(151)/(M-150)<-978$. For the trace sequence use Hölder's inequality on the weighted sums. For fields one applies the ordinary derivative interpolation on a fixed strip to each derivative of order 100, as in the coupled inverse proof. Likewise $\|X\|_{251}\le C N^3$ by interpolation from the low ball and order $M$. In (1) take $r=201$ and $r=M-100$ respectively. This gives
$$
                  \|H\|_{201}\le C N^{-978},\qquad
                  \|H\|_{M-100}\le C N^{400}.
$$
Consequently, for sufficiently large $N_0$,
$$
 \begin{aligned}
   \|S_N H\|_{200}&\le C N^{-978}\le N^{-970},\\
   \|S_N H\|_M&\le C N^{501},\\
   \|(1-S_N)H\|_{150}&\le C N^{151-(M-100)+400}=C N^{-9349}.              \tag{5}
 \end{aligned}
$$
The sum of the low changes is at most $2 N_0^{-970}$. This keeps the whole iteration, including the straight segments of the steps, inside the low ball by reducing $|e|$ once more. The high bound for the new state follows from $N^{400}+C N^{501}\le N^{600}$.

Expand the residual at $X$. The residual plus $\mathcal F'(X)H$ has norm at most $C N^{-1956}$ in order 100 by the last bound of (1). Replacing $H$ by $S_N H$ costs at most $C N^{-9349}$ by (5) and the low first derivative bound. The quadratic Taylor remainder has norm at most $C N^{-1940}$ by the low second derivative bound. The sum is at most $N^{-1500}=N_{n+1}^{-1000}$. This proves the induction. In this iteration each new state is smooth because of the smoothing of the update; the differential inverse was only needed to finite order.

The limit $X(e,\alpha)$ exists in $C^{200}$ for the fields and in the ordinary scalar norms. It satisfies the coordinate constraints, is in the low ball, and has $\mathcal F(X(e,\alpha))=0$ by continuity. The two extra positive-side fields still vanish on the negative part. Each finite step depends continuously on $\alpha$ by the construction of the inverse, and convergence is uniform on the parameter interval. In particular
$$
      \|X(e,\alpha)-X_{\rm rot}(\alpha)-eZ(\alpha)\|_{200}
                       \le 2 |e|^{970/600},\qquad
      \Omega(e,\alpha)=e\Lambda(\alpha)+O(|e|^{970/600}).                 \tag{6}
$$
For each sufficiently small nonzero $e$ the final scalar therefore has strict opposite signs at $\pm\alpha_0$. By continuity choose $\alpha(e)$ between them with $\Omega(e,\alpha(e))=0$. This is an exact zero for the ordinary Gauss and Codazzi equations including the full terminal equations. The argument does not assume smooth dependence of the chosen root on $e$.

## Realization of the closed embedded sphere

Fix one such $e$ and choice of root. The other reference parameter $\beta$ is the scalar in the limit $X(e,\alpha(e))$. The material metric is (1) of the approximate inverse proof, now fixed. The material assignment is a diffeomorphism on the strip. Transporting the computational tensors by its inverse gives a metric and second form in ordinary material coordinates satisfying both equations. At the terminal circle, $Y$ is the identity on a neighborhood, and (6) of that proof matches the angular and mixed entries on the whole circle to the true nonlinear pole solution. The last entry agrees by Gauss since the angular entry is positive. The reference profile is $C^2$ across the transition to the ellipsoid, and the second form has a continuous common trace.

Start with the actual disk immersion of the pole proof and integrate the frame and position equations from its boundary across the strip. In regular coordinates their compatibility is precisely Gauss and Codazzi. More explicitly, solving the longitudinal linear frame equations with the disk boundary frame makes the angular equation hold by the equation for its defect, a homogeneous linear longitudinal system with zero initial data. The position equations then integrate by equality of the mixed derivatives. Periodicity follows from uniqueness for the longitudinal equations with periodic initial data. The frame is $C^1$ at the joining circle by the common connection and second form, and the immersion is $C^2$. At the pole the disk construction already gives regularity in Cartesian charts. The finite regularity of the limit on the strip is more than is needed in these operations.

At the waist $r=l$ the material metric is the unit angular circle, its longitudinal and angular coordinates are orthogonal, and its angular geodesic curvature is zero by $f'(l)=0$. In (2) of the approximate inverse proof, $r_z=0$ there and $\theta_t=0$. Thus the mixed entry of the second form is zero in the material coordinates as well as in the computational ones. The unit meridian vector is constant along the waist by its angular derivative equation. The full circle lies in the plane perpendicular to it. Reflect the northern immersion in that plane with reversal of meridian arclength. The first derivatives agree. The mixed derivative at the edge is zero for the meridian unit vector, and the pure meridian second derivative is normal to the surface, hence lies in the reflecting plane. The angular jets agree on the plane curve. This gives the claimed $C^2$ closure with the reflected material metric on the second half.

We detail the geometric margin. Over the small compact interval of $\alpha$, the rotational reference spheres with $\beta=0$ are uniformly close to the Airy sphere as $\alpha_0$ decreases, by integration on the compact profile strip and the regular ellipsoid formulas. Use the same material strip and the same polar variable $y$ as in the disk proof with $q_e=\sigma\sqrt T$ fixed. Near the pole $y\cos\theta,y\sin\theta$ give common regular charts. After normalizing a frame, (6) gives convergence of the actual closed immersions to their corresponding rotational embeddings in $C^2$, uniformly in $\alpha$ at the zeros of $\Omega$ as $e\to0$. On the strip this follows by convergence of the metric, second form and integrated frame equations. On the polar disk it follows from the contraction in its weighted norm and the continuous limiting Cartesian tensor at the pole, hence from the frame equations in regular charts. The reflecting planes converge by the waist frame. These comparisons are uniform by the fixed small balls and the compact interval of profiles.

The original normal layer on the product of the material sphere with $[-.54,.54]$ is an embedding with nonsingular derivative, by the strict curvature and layer estimates of the Airy sphere. All the new normal maps are $C^1$ close to it after shrinking $\alpha_0$ and the amplitude bound. To see injectivity persist, in each of finitely many small convex coordinate neighborhoods, including one-sided neighborhoods at the layer ends, the derivative is within half the least singular value of a fixed invertible linear map. The segment estimate gives local injectivity uniformly; pairs outside these neighborhoods together have a positive separation by compactness. Thus the new layers remain embedded. Any point at distance less than $.54$ from the surface has its nearest point on a normal segment and cannot have a second one by this injectivity. This proves the reach bound. The strict diameter bound follows by the same uniform convergence and the strict bound for the Airy sphere.

## Marked motion and distinct images

The rotational waist has unit curvature. Its first variation in the normalized shot of (14) of the approximate inverse proof is $\cos(2z)/\sqrt\sigma$ by the pure second mode at the waist and the cancellation of angular registration in (11) there. Equation (6) of the present proof bounds the error for the actual solution. In changing from $z$ to $\theta$ the order-one term in the coordinate change acts on a constant at zero amplitude, so the same first variation holds in the material angle. In particular the true planar waist is noncircular for small nonzero $e$.

Take the two pairs of opposed waist labels starting at $0$ and $\pi/2$. In an aligned plane frame the tangent angle relative to its initial value is
$$
             \theta+\frac{e}{2\sqrt\sigma}\sin(2\theta)+O(|e|^{3/2}).
$$
Integrating unit tangents over the two intervals of length $\pi$ gives the two half-chord lengths
$$
              1-\frac{e}{3\sqrt\sigma}+O(|e|^{3/2}),\qquad
              1+\frac{e}{3\sqrt\sigma}+O(|e|^{3/2}),
$$
in some order. For instance the first coordinate variation in the chord direction uses $\int_0^\pi\sin(2\theta)\cos\theta\,d\theta=4/3$; the other chord has the opposite variation. The angular motion $\theta\mapsto\theta+\pi u/2$ for $0\le u\le1$ exchanges the pairs. For any rigid alignment of either sign the maximum pointwise discrepancy is at least the absolute difference of these two half lengths, by applying the triangle inequality to one pair. Since $2/(3\sqrt\sigma)>.527$, the marked bound follows. The angular shifts are smooth diffeomorphisms of the material sphere, extending as rotations in the polar charts. Their action preserves the common metric exactly and gives a continuous $C^2$ motion of the embedding.

Finally the waist is intrinsic. The curvature $K_G=\sigma^2 k_{\rm mat} f^4/A^4$ has its minimum precisely on that circle. Indeed on the negative part $k_{\rm mat}$ is strictly increasing for small $\beta$, $f$ decreases from one while positive and $A\ge1$. Every other latitude there has strictly larger curvature, and the rest has nonnegative curvature. Reflection gives the same conclusion on the other half. A congruence of the two images must carry the unique minimum set to itself, since it preserves Gaussian curvature. One such set is a round circle and the other is noncircular. Thus the rotational and nonrotational embeddings have noncongruent images. This distinction between two embeddings does not make the unmarked image of the continuous angular motion vary.
