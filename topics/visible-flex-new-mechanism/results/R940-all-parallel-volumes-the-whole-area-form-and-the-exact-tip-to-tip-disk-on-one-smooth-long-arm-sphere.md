# All parallel volumes, the whole area form and the exact tip-to-tip disk on one smooth long-arm sphere

**Proved.** The lateral plates, saddle strip and rotating end disks can be realized on the **same** continuous $C^2$ family of embedded spheres, for $0\le q\le .63$. The family has
$$
       D_0<9.9304,\qquad \inf\operatorname{reach}>1,\qquad
            \delta_{\rm mat}>3.052,\qquad \delta_{\rm E}>.487.
$$
Both lower bounds hold at the last pose. The following assertions hold simultaneously.

* One disk runs from tip to tip and through the full axial interval, with one exact metric throughout. It contains the two entire terminal caps from $x=6.61$ with area greater than $10.73$ each. The axial strip can have a prescribed fraction less than one of its area in strictly negative curvature.
* Over the whole sphere the **material area form** is fixed. The enclosed volume, area, total mean curvature and all parallel volumes for signed distances less than one in absolute value are fixed. The respective first three values are in $(58.047,58.049)$, $(111.827,111.828)$ and $(58.008,58.010)$, in world units.
* The intrinsic distance $d_0$ on this very first sphere still satisfies
$$
          c_q\le d_0,\qquad
          d_0\le 2\arcsin(c_q/2)\ \text{when }c_q<2                       \tag{1}
$$
  on every pair of the assigned disk, where $c_q$ is the actual chord. This includes the complete circles of material in the two terminal cylinders.

The complementary open disk has the area constraint. The missing requirement is the control of its **full** metric. Nothing here bounds its largest relative error by $10^{-6}$.

## 1. Keeping both rigid passages when the plate widths change

Take the [two lateral plates](R940-two-lateral-plates-pay-all-three-parallel-volume-coefficients-on-the-pinched-strip-with-two-long-arms.md) with the parameters there. We use the [long-arm installation](R940-one-fixed-disk-from-tip-to-tip-of-the-long-radial-arms-with-a-saddle-strip-through-the-pinched-core.md), including the choice of convolution level preserving spherical patches. We first record precisely what changes at the rods.

At the upper end the plate extends into the positive $e_q$ direction over $3.415\le x\le6.595$. In coordinates around the rod write
$$
        x n_q+ H E+ r(\cos\lambda\, E+\sin\lambda\, e_q).
$$
For $3.410\le x\le6.600$, $r$ close to $b$ and $-\pi/2\le\lambda<0$, the distance to the enlarged core is exactly $r$. These normal directions are admissible and lie within the proved projection range. For $x$ just outside the plate interval this holds also for all angles. The lower end is the reflected copy. Thus one side of the cylinder always exists. Convolution at the outside line $\lambda=0$ could see the edge of a varying plate. The following small change avoids that issue.

Let $\epsilon=2H/N$ be the axial cell size in the installation, and use convolution radius $o(\epsilon^2)$. In the terminal frame rotate a neighborhood of the outside line about the rod by angle $\epsilon$, with a cutoff equal to one on the whole plate interval and a little beyond. Reduce the rotation to zero before $3.410$ and $6.600$ on the outside of this interval. Work in a fixed small neighborhood of $\lambda=0$, $r=b$, with fixed smooth cutoffs, equal to one on smaller neighborhoods. This can be done by a compactly supported flow of the cut off rotation field for time $\epsilon$. It costs $O(\epsilon)$ in $C^2$ as an ambient diffeomorphism. On $|\lambda|<\epsilon/4$ over the plate interval the resulting surface comes from a circular cylinder on which convolution sees only distance to the straight rod, because the original angle is at most $-3\epsilon/4$. Where the cutoff changes in $x$ one is a fixed positive distance beyond the plate. The resulting passage thus agrees exactly with the rigid smoothed cylinder of the installation. Its radius $b_*=b+o(\epsilon^2)$ is constant. No point of either complete cap from $6.61$ is changed. This operation can be made in both end frames.

All remaining parts of the rigid outside meridians, the tips and the contact axis already have the required geometry. At $x=b$ the original cone and the strict spherical sector of Section 1 of the installation are unchanged. The added plates are separated from the foot neighborhoods in the original core. The global normal bound justifies using these neighborhoods for the local distance function. The center line on the rigid arms therefore has the same arclength, tangent and initial geodesic properties as in the installation. The passage can narrow with $\epsilon$, but on a fixed neighborhood of each axial exit the original lower bounds for its scaled width still hold.

## 2. The saddle connection and smoothing margins

Use Sections 2 through 4 of the installation on the enlarged core. They require the axial line, its first jets, the strict tube and the angle bounds $|\theta'|<.347$, $|\theta'(\pm H)|<.157$. The conical model and axial-cell end match are unchanged. The outside passage is now the one in Section 1. The smoothing and all attachments can be made continuous in three spatial derivatives before the final registration, using the $C^3$ joints of the [sharp twist construction](R940-a-longitudinal-twist-between-two-flat-seats-has-sharp-unit-curvature-cost.md), smooth cutoffs and the smoothed auxiliary graphs. The exact common-metric region is open around the full center line with its two tips, and around the terminal disks.

These surfaces converge uniformly in first jets in transverse charts to the carrier with plates, retaining a uniform strict principal curvature bound below one. The nonlocal normal-ball comparison follows from the limit reach $b$, and local pairs use the strict curvature bound as in the installation. In particular there is a common strict margin at radius one. All geometric estimates hold with room for an additional $o(1)$ perturbation in $C^2$ on fixed patches off the assigned region.

One may also cut the flat generators in the unused part immediately before the marked cylinders. Use a band inside $6.600<x<6.61$ where the plate has ended and the small rotation is zero. As in [Section 4 of the whole-cap comparison](R940-both-entire-terminal-caps-of-the-long-arms-pass-the-true-initial-distance-test-with-a-negative-band-before-each-cylinder.md), add $\eta F(x)g(\lambda)$ to the radius with $\eta>0$ tending to zero, $F$ zero from $6.61$ on and positive with $F''>0$ on $6.604<x<6.61$. For example use $\exp(-.02/(6.61-x))$ on the latter interval and cut off on the left. Vanish on an open angular window about the passage and take $g>0$ outside a slightly larger window. The diagonal entries of the second form have opposite signs on the indicated region by the same calculation. Only this short version of the optional band is used with the plates.

## 3. Restoring the three exact integral values after the geometric changes

Denote by $V,A,M$ the enclosed volume, area and integral of half the sum of the two curvatures of $dN$ with the outward normal. Write $A_*,P_*$ for the area and boundary length with multiplicity of the enlarged core. In the notation (2) and (5) of the plates proof,
$$
  A_*=2[H^2(1-\pi/4)+P(r_0)+m_0 E(r_0)],\qquad
  P_*=2[H(1+\pi/2)+2(L-H)+E(r_0)].
$$
Indeed at zero angle the one-sided part of the old pinched set has area $H^2$ minus a quarter disk of radius $H$. Its boundary before adding the plate consists of the inner straight edge, the circular slot edge and a tail of length $L-H$ counted twice. Formula (7) of that proof gives, for all poses,
$$
  V_* =2b A_*+\tfrac{\pi}{2}b^2P_*+\tfrac{4\pi}{3}b^3,\quad
  A_{\rm shell}=2A_*+\pi b P_*+4\pi b^2,\quad
  M_*=\tfrac{\pi}{2}P_*+4\pi b .
$$
Substituting the enclosing intervals of that proof gives the numerical windows in the statement.

For the surfaces of Section 2 the three integrals approach these three targets uniformly. One justification which uses only first jet convergence and the tube is to take signed parallel volumes at distances $0,\pm1/2$. The bodies and the parallel bodies converge in volume uniformly by the uniform convergence of the normal graphs and the regular parallel boundaries. More explicitly the enclosed bodies agree outside a vanishing neighborhood of the limiting boundary, by the transverse graph identification. Signed distance then converges uniformly. The corresponding conclusion at each distance follows by the uniform bounds on volumes of thin layers from the carrier polynomial. The three values determine the three coefficients because the cubic term for a sphere is fixed.

Now choose three disjoint open patches in free material at the upper end. Each can be located in the rotating frame, with fixed small physical radius.

* On the planar outside face of the added plate choose a neighborhood of $x=5.005$, $v=.25$ in (1) of the plates proof, at height $H+b$ before smoothing. This is strictly inside the plate since its middle width $r-\sqrt{r^2-l^2}$ exceeds $.56$ and its slope is bounded. The distance there is to the plane of the plate. Convolution leaves a translated plane.
* On the opposite round side choose the cylinder at $x=5.005$, $\lambda=-\pi/2$. Use the circular region where the distance is to the line, away from all cutoffs. Its radius tends to $b$.
* On the sphere centered at $b n_q+HE$ choose the normal $(-2n_q-e_q+2E)/3$. Its radial component is strictly negative and its pairing with $F_y$ at the center is at least $(2-b\,\theta'(H))/3>0$. Thus this is strictly in the spherical sector of that foot, away from the entrance and the marked meridian.

These positions and normals follow from the actual projected foot inequalities. By compactness the smaller patches used here see those same primitive distance functions on open ambient neighborhoods over the whole clock. The rotation of Section 1 is supported away from them. All three smoothed patches are unchanged by the shrinking axial work.

Use smooth normal variations of compact support on these patches with integral one each. The differential of $(V,A,M)$ for a normal displacement $f$ is
$$
       \int f(1,k_1+k_2,k_1 k_2)\,dA .
$$
For example differentiate volume first and use the normal displacement $f$ also on the parallel surfaces. The change of the normal itself contributes only tangential velocity to a parallel. Comparing coefficients of the parallel volume derivative gives the three entries. Thus the limiting columns, in order, are
$$
        (1,0,0),\qquad(1,1/b,0),\qquad(1,2/b,1/b^2).
$$
They are independent. The variation maps have uniformly bounded second derivatives on a fixed small parameter ball since their changes are supported in the three fixed-size smooth patches. The local inverse theorem gives unique small amplitudes, continuous in the pose and uniformly $o(1)$, setting all three values exactly equal to the targets. The estimates of Section 2 survive. Because the sphere has a normal tube through radius one, the three equalities also fix every signed parallel volume there. None of these corrections uses a prescribed mark.

## 4. Verifying both tests on the actual disk

We specify why the earlier comparisons continue to hold for this new carrier. The inserted plates change the limiting initial metric, so this needs a check.

1. The initial crossing of the middle plane is still at transverse radius at most $2b$. The limiting arm meridians have the same positions and normals, including along the new plates. Thus every initial lower bound of [Section 1 of the connected disk proof](R940-the-true-initial-distance-passes-both-chord-tests-on-an-entire-connected-disk-from-one-radial-tip-to-the-other.md) still holds. The argument is by projecting to the two parts at the middle crossing and charging the angle of the endpoint tangent plane. It does not use the metric in the rest of the arms. Equivalently apply it directly to the smooth surfaces and pass to the limit in the end data and the crossing bound.
2. The complete terminal caps and the meridian data for the mixed comparisons in Sections 1 and 2 of the whole-cap proof are also unchanged. Those arguments use just the same middle crossing bound, the same end data and the curvature bound. Their strict margins persist. The limiting chord from a terminal cap or a positive-radius meridian point to any axial point is fixed, with nonzero pairing against the axial normal in the initial frame. Hence it is strictly shorter than the initial distance there.
3. For short center-line subarcs the direct Dirichlet inequality of Section 2 of the connected disk proof applies verbatim. On the rigid part the center line still lies in a neighborhood agreeing with the reflected old smoothing in its terminal frame, even where the plate was extended to one side. The rest is the actual middle geodesic of the longitudinal strip. The three integral corrections leave these neighborhoods untouched. Thus nearby pairs to subarcs of length less than $\pi$ have all their initial shortest paths inside the open common region. For center subarcs of length at least $\pi$ the limiting chord is still uniformly above two, since the limiting center line itself is unchanged. These facts give the short-chord implication in (1).
4. In the remaining near-axis comparison of Section 3 of the connected disk proof, all data near the axis agree with the old construction. In particular if endpoints limit to the axis with positive limiting axial separation, an outward distance $Y_*\gg\epsilon$ gives the same order-$Y_*^3$ vertical loss at the spherical endpoint. For $Y_*=O(\epsilon)$ any competing path with length at most a moved chord has transverse variation $O(\epsilon^{3/2})$, hence lies inside the actual strip and rigid end passages. This uses only the height and width bounds of the installation and the unit tangent length inequality. The plates and the three integral patches are separated from the entire testing region.

It follows by the same compactness and neighborhood argument that for a sufficiently large fixed $N$ and sufficiently narrow connecting disk, both tests hold on the union with the complete end disks. For points in a single rigid neighborhood the constant chords and the initial reach suffice. The disk and its rounded corners can be chosen inside a slightly larger open region of exact agreement, with both terminal caps retained. Passing to this $N$ preserves the diameter and tip comparisons by strictness and first jet convergence. The area of each retained whole terminal cap exceeds $10.73$ by the whole-cap calculation. The complement is a single open disk.

## 5. A fixed area form on the whole material sphere

First extend the common disk parametrizations over the remaining disk by the relative extension used in the installation. Take a slightly larger assigned disk before the extension, so the smaller closed disk still has a fixed open collar of metric agreement. The parametrizations before this last area correction can be taken continuous in $C^3$. In detail one may use small-time graph identifications along smooth transverse fields on finitely many time intervals. In each interval correct the registration on the assigned disk by the nearby diffeomorphism prescribed there, extended to the identity by cutting off its small displacement across the larger collar in smooth coordinates. This retains $C^3$ regularity. The time intervals exist by compactness and continuity of the embeddings in those charts.

Let $\mu_q$ be the resulting $C^2$ area forms. The difference $\mu_q-\mu_0$ has integral zero and fixed compact support away from the smaller disk, in the sense of inclusion in a common compact subset. Identify the open complementary disk smoothly with the plane and write the difference as $g(x,y)\,dx\wedge dy$ there. Choose a fixed smooth compactly supported function $a(x)$ of integral one and set $G(y)=\int g(x,y)\,dx$. The one-form
$$
 \eta_q=\left[\int_{-\infty}^x(g(t,y)-a(t)G(y))\,dt\right]dy
             -a(x)\left[\int_{-\infty}^y G(t)\,dt\right]dx
$$
is compactly supported, varies continuously in $C^2$ and satisfies $d\eta_q=\mu_q-\mu_0$. Extend by zero and flow from $s=0$ to $1$ the vector field given by
$$
     \iota_{Z_s}\big((1-s)\mu_0+s\mu_q\big)=-\eta_q .
$$
The forms are positive in a fixed orientation. Differentiating the pullback along the flow gives zero. The resulting reparametrization is continuous in spatial $C^2$, equals the identity on the fixed disk and at $q=0$, and gives area form $\mu_0$ everywhere. Neither (1) nor any physical image changes. The two eigenvalues of the remaining relative metric on the free disk now have product one, but their individual bounds are open.
