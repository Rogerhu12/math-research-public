# An alternating-height sphere with an elliptic equator and two saddle belts

**Proved.** For every sufficiently small fixed $e\ne0$ there is a smooth rotational metric $g_e$ on the sphere with exactly two simple changes of curvature on each hemisphere, positive curvature along the equator, and an isometric embedding $X_e$ of any required fixed finite regularity, with
$$
     D<2.001,\qquad \operatorname{reach}>.250 .
$$
As usual the smallness threshold may depend on the required order. The two vertical meridians are mirrors, the polar curvatures are unequal, and the physical equator is a nonplanar geodesic. Reflection of the signed meridian coordinate together with a material quarter rotation acts by a spatial quarter rotation and reversal of height. The fixed-metric angular motion
$$
             X_{e,t}(x,\theta)=X_e(x,\theta+\pi t/2),\quad 0\le t\le1
$$
satisfies
$$
      \delta_{\rm mat}(X_{e,s},X_{e,t})>
                2.413|e|\sin(\pi(t-s)/2)\qquad(0\le s<t\le1).
$$
This step retains a constant image. It does not give a lower bound on the permissible $|e|$.

## The waist return

Take the [compact odd reference](./R940-a-compact-odd-resonance-between-an-elliptic-waist-and-a-regular-pole.md) and the charts, two radial controls $\alpha,\beta$ and forcing $\Omega S(x)\sin(2\theta)$ of [the elliptic-equator construction](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md). Here $k$ in that construction is the profile coefficient denoted by $B$ in the compact reference. In particular $S$ is supported inside the unchanged polar-side positive strip with $\int Y S\ne0$. The scalar profile control is $\alpha b$ there, with $b$ nonnegative, nonzero and compactly supported. The negative profile and its short analytic collars carry the factor $1+\beta$. Both controls are absent near the equator. Work with angular period $\pi$ for the coefficient fields.

Use the actual material variables $u,v$ of (2) of that construction and define $J h(\theta)=h(\theta+\pi/2)$, $J^2=I$. Change the conditions at $x=0$ to
$$
       (I-J)u=0,\qquad (I+J)v=0,\qquad [v]_{2,\sin}=e .
 \tag{1}
$$
The last row is a single scalar row. The first two prescribe exactly one boundary datum per angular frequency. Indeed in the geometric differential the conditions are zero mixed entry for $j\equiv0\bmod4$ including the mean, and zero angular variation for $j\equiv2\bmod4$. The coefficient of the remaining form is determined by Gauss. Use a chart fixed to the material angle and radial reparametrization near this end. The angular and mixed variables are then independent, with fixed nonzero radial rescalings for the variations at this boundary. In particular no derivative of a variable angular assignment enters (1).

Here are the necessary changes to the inverse. In the notation of [the full belt](./R940-a-full-negative-belt-between-two-independent-positive-ends.md), on the nonzero modes the return of $Q+\sqrt T p$ from $Q-\sqrt T p$ has multiplier $-1$ on the first residue class, $+1$ on the second. No small-return estimate is needed. At the rotational background every coefficient and the round regular disk response are diagonal in angular frequency. Apply the full-belt inverse formulation at each of the two **constant** return multipliers and take the indicated subspaces. Both index-zero systems have bounded inverse on the complement of finitely many frequencies. Indeed the kernel and cokernel are finite dimensional and the diagonal blocks act on the absolute Fourier sum. Any failure of a uniform lower bound on an infinite sequence of disjoint invertible blocks would contradict closed range and finite kernel. On each fixed nonzero frequency each block has index zero, by the two first-order pairs with two matching conditions and one outer condition on each end, or by the scalar integral formulation whose fixed-frequency terms are compact. The mean block is unchanged. Consequently the selected system has index zero too. This establishes the reference claim without treating the shift as multiplication by a function of angle. Splitting under the meridian mirror likewise selects one of two equivalent real copies on each positive frequency. In that sector the mixed mean is absent and the scalar angular mean equation has its one terminal condition.

Write $P,Q$ now for the physical variations of $u,v$. Keep $\beta$ fixed initially. The homogeneous equations are
$$
           P_x=Q_\theta,\qquad
           Q_x=-kP_\theta+\dot\Omega S\sin(2\theta).
$$
The angular mean of $P$ is constant and zero by the polar condition. With $P_j$ in cosine and $Q_j$ in sine, the nonzero modes have $P'_j=j Q_j$, with $P'_j(0)=0$ on residue zero and $P_j(0)=0$ on residue two. Regularity is precisely decay on the final constant end as in the positive-waist proof. All unforced modes except $j=2$ therefore vanish. At two the Wronskian of $P_2$ and $Y$ vanishes at both ends, giving $2\dot\Omega\int YS=0$. Now $Q_2(0)=0$ in the homogeneous bordered system so $P_2$ also vanishes. The one-row, one-column border is invertible. For the signed system use both second harmonics with the corresponding two components of the mixed trace as gauges and both forcing components. The mixed mean is zero at the waist and its terminal condition omitted. The same proof works in each parity.

The scalar optical substitution is identical to that in the positive-waist proof. The unit $\beta$ response with fixed assignment is rotational, satisfies (1) with homogeneous last row, and has optical coefficient $-\gamma\ne0$. It does not produce any forcing. Thus the assignment correction on the entire belt is available, with its common optical midpoint and both analytic extensions.

## Exact equations and closure

For the passage to the nearby inverse and to a real solution use the same residual subtractions and finite smoothing induction as in the [positive-waist proof](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md#inversion-at-the-reference-and-on-a-low-neighborhood). We explain why its estimates apply with the different boundary. The reference scalar operators up to the terminal return, the cut, both turns, the weighted elliptic principal parts, the disk and the assignment reconstruction are unchanged. Keep the two classes of terminal signs in the linear formulation at nearby states as well. The reference inverse just obtained is on the direct sum of the angular spaces used there. The additional projections $(I\pm J)/2$ have norm at most one on every absolute angular weight, commute with angular differentiation and translations and use only the fixed positive terminal trace. For the low norm the same bounded perturbation proof therefore applies even when interior coefficients mix the two residue classes. For the high estimate the products and commutators are those of the original two strips. The new projections at the end introduce no commutator. The gauge is an order-zero trace in place of another such trace. Smooth the independent positive-side fields at this end by subtracting the forbidden projections of their traces times a fixed cutoff in the stationary waist chart, after the ordinary smoothing. Equivalently use the inhomogeneous traces in the linear solve. These operations preserve the two-turn estimates and the omitted Lie derivative error bounds, since the chart cannot move here. This gives the same loss allowance and complex parameter convergence. In particular the chart solution and the two scalar outputs are analytic in $\alpha,e$ in the prescribed lower norms.

At $e=0$ the solutions are rotational for every small $\alpha$, with $\beta=\Omega=0$. Differentiate in $e$ at zero. The optical response vanishes on the pure second harmonic, hence $\beta_e(\alpha,0)=0$. The remaining amplitude $U_2$ of the angular variation satisfies
$$
    U_2''=4(k+\alpha b)U_2+2\Omega_e(\alpha,0) S,\qquad
                  U_2(0)=0,\qquad U_2'(0)=2 .
$$
At $\alpha=0$ it is $Y$ and $\Omega_e(0,0)=0$. Differentiation and integration of the Wronskian give
$$
          2\Omega_{\alpha e}(0,0)\int YS=-4\int bY^2\ne0.
$$
The equation $\Omega/e=0$ therefore has an analytic solution $\alpha(e)$. As in the positive-waist construction translation by a quarter period negates the gauge and source amplitudes and preserves both projections and mirror conditions. Take equivariant linear solves and smoothing, so that $\Omega$ is odd in $e$ and $\beta$ even. Then $\alpha(e),\beta(e)=O(e^2)$.

To see closure directly, reflect the solved form across the equator by the material map
$$
                     (x,\theta)\longmapsto(-x,\theta+\pi/2).
$$
Use tensor pullback including the sign on the mixed entry. The two independent traces agree by (1) and the third agrees by Gauss since the angular entry stays positive. All required derivatives agree as well. In this collar the equations for the two independent entries solve for their two $x$ derivatives from the fields and their angular derivatives, with smooth fixed metric coefficients and nonzero angular entry. The two sides obey the same equations and induction gives every available transverse jet. The square of the map acts by a half turn, which already preserves the data. Both polar disks are regular. The actual Codazzi equations hold without forcing and the mixed mean is zero by the meridian mirror. The fundamental theorem on the simply connected whole sphere gives the closed immersion. It is close in $C^2$ to the rotational embedding, so embeddedness and the strict bounds persist by compact stability of a slightly larger normal layer.

The two meridian reflections and the exchange act by ambient isometries by uniqueness of integration. A common fixed center exists by finite group averaging. At the rotational reference the two reflections are orthogonal plane mirrors and their product is the half turn about the pole line. The same holds nearby, since the involution eigendimensions persist and the two actions commute. The exchange squares to this half turn and swaps the poles. It therefore acts in suitable coordinates by $(x_1,x_2,x_3)\mapsto(-x_2,x_1,-x_3)$, taking the angular orientation at the reference. The decaying second harmonic on the tail has nonzero coefficient and separates the polar eigenvalues at first order by the same limit of $f\sqrt{1+f'^2}\,Y$ as in the positive-waist proof.

## Physical displacement

The first variation at zero after undoing the computational charts is precisely the odd mode $Y\cos(2\theta), W\sin(2\theta)$ with $W=Y'/2$. The radial controls have zero derivative. Normalize the frame by the mirrors and the poles as above. The displacement in the compact reference calculation has the required parity, and no nonzero infinitesimal ambient motion preserves this framing. Indeed a commuting rotation must commute with both coordinate mirrors and a translation vector fixed by them is negated by the exchange. Thus the pair of radius and height at the chosen station has expansion
$$
          C_0+e(U,V)\cos(2\theta)+O(e^2)
$$
with the remainder also bounded in the first angular derivative. Chart inversion here needs only a finite number of spare derivatives. At the equator the nonzero height term $-e\cos(2\theta)/6$ excludes a plane, since the horizontal projection spans two directions and the half turn leaves the heights unchanged.

For each pair of times choose the starting angle to maximize the difference of the two translated cosines. Its magnitude is $2\sin(\pi(t-s)/2)$. Heights at this station stay positive. Apply the [four-label orbit inequality](./R940-an-exact-image-changing-thick-sphere-with-alternating-heights-on-a-material-geodesic.md#a-four-label-test-that-keeps-the-vertical-gain) with the three other labels obtained by the exchange. The two-dimensional norm of changes in radius and height gives a lower bound after all Euclidean alignments. The remainder difference costs at most $C e^2(t-s)$. The strict linear coefficient above $2.414$ proves the asserted bound uniformly, including for arbitrarily close times.
