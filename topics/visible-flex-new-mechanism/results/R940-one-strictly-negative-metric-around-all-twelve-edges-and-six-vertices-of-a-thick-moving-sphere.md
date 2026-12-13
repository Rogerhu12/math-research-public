# One strictly negative metric around all twelve edges and six vertices of a thick moving sphere

**Proved.** There is a closed sphere movie, continuous in spatial $C^2$, with
$$
 D_0<2.989384,\qquad \operatorname{reach}>.29919,\qquad
 \delta_{\rm mat}(1)>.89706,\quad \delta_{\rm E}(1)>0 .
$$
In particular the marked change exceeds $.3D_0$. There is a fixed open neighborhood of an octahedral graph on the material sphere on which **one common metric of strictly negative Gaussian curvature** is realized throughout the movie. It contains three complete simple closed geodesics meeting orthogonally, with all twelve arc lengths fixed. The graph includes the marks for the displacement. A smaller compact neighborhood of positive width has $K\le-c<0$ for one constant $c$. There are no flat intervals, points of zero Gaussian curvature or cuts at the intersections in this neighborhood.

On the same registered sphere the area element is fixed everywhere. The integrated mean curvature of **each of the eight faces** cut out by the three geodesics is constant. The initial and final volumes differ by more than $.00001438$. The remaining metric problem is on eight disks. The construction does not assert a one-ppm spectral bound there. In particular the new geodesics need not be fixed loci of ambient reflections.

We use the [five-integral sphere](./R940-a-thick-closed-sphere-movie-holds-all-five-integrals-and-the-tensor-on-all-three-mirror-circles.md), including its spatially smooth version, with the [planar vertices and cylindrical edges](./R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md) in the mirror preparation. Its parallel changes and width insertions preserve these kinds of patches. They can be made spatially smooth, with the prescribed totals solved after preparation as there. All the inequalities used here have slack. The input graph has time-independent arc lengths by the three total lengths and reflections. Each of its edges is planar and straight on small intervals at both ends. Its two end tangents are perpendicular because they point along distinct coordinate axes.

## A prescribed twist shared for the entire motion

For one edge of length $L$ fix the direction of traversal and use arclength $s$. Write $G,T,U,N$ for position, unit tangent, tangent conormal and normal, ordered so $T\times U=N$. Use the equations
$$
   G'=T,\qquad T'=aN,\qquad U'=bN,\qquad N'=-aT-bU .                     \tag{1}
$$
Originally $U$ is fixed perpendicular to the plane of the edge, $b=0$, and $a=a_t(s)$ is its signed curvature. Both the end positions and full end frames will be preserved at every time. Choose all working intervals uniformly over the compact movie.

At each of the six vertices choose fixed orthogonal tangent coordinates $x,y$ in the original planar disk, with unit normal $N_*$ and origin at that vertex. Prescribe the same patch in those frames in every pose,
$$
                          z=\epsilon xy .                              \tag{2}
$$
Both axes remain straight unit-speed lines with the same frame at the origin. On an incident edge, with $d$ distance from that end, the required twist is
$$
                  b=\sigma\epsilon/(1+\epsilon^2d^2),                 \tag{3}
$$
where $\sigma$ is the sign of the mixed derivative in the edge frame. This follows by normalizing the transverse vector of (2) on that axis. The sign includes both choices of direction and is fixed in time. This calculation permits opposite signs on different arms of a vertex.

Choose disjoint short straight intervals at the two ends. On each make a smooth real function $B_i$ supported there, equal to the required sign near the vertex, of integral zero, strictly positive near the interior end of its support up to the cutoff to zero. Its internal zeros are simple and finite in number. Include a smaller interval of strict positivity on which it is affine of **nonzero slope**. For explicit existence, with starting sign negative join the starting plateau increasingly to a positive one. With starting sign positive first join to a negative plateau and then to a positive one. Use smooth monotone transitions with positive speed in the interior in magnitude, and taper the final positive plateau to zero. Insert the affine part on a positive plateau using a cutoff times a sufficiently small linear function, then balance the integral by increasing the absolute value on a compact subinterval of the deficient sign. Leave straight portions beyond the two supports.

Let $B=B_0+B_1$. For small $\epsilon>0$ set
$$
 b_\epsilon(s)=\epsilon B(s)+\epsilon^2\chi(s)
    +\sum_i\chi_i(s)\sigma_i
          \left(\frac{\epsilon}{1+\epsilon^2d_i^2}-\epsilon\right).
                                                                         \tag{4}
$$
Use $\chi_i=1$ near each vertex and supported inside its starting plateau. Use $0\le\chi\le1$, vanishing near both vertices and equal to one from the final positive pieces of the supports throughout the intervening edge. It can reach one before either starting plateau ends. Thus (3) holds and **all zeros** of $b_\epsilon$ lie inside small preselected neighborhoods of the simple interior zeros, away from the affine pieces. A purely ruled strip would have zero Gaussian curvature at these zeros. We will prescribe a common nonruled patch there.

Choose a smooth cutoff $h$ supported within the straight end intervals, away from the affine pieces, outside the vertex patches, equal to one on those zero neighborhoods. Replace $a_t$ provisionally by $a_t+\epsilon h$. We next restore both ends by additional changes to $a$ supported away from the vertices and $\operatorname{supp}h$, with $b_\epsilon$ left exactly fixed.

## Six end conditions from changes to a single function

Use the spatial rigid motion taking the desired final frame and point to the integrated final ones, starting the integration at the prescribed initial frame and point. Take local logarithm coordinates $(\omega,v)$, where an infinitesimal motion acts as $\omega\times x+v$. At zero perturbation the derivative with increments $\dot a,\dot b$ is
$$
 \int_0^L\left[
    \dot b(T,G\times T)-\dot a(U,G\times U)
 \right]\,ds.                                                           \tag{5}
$$
Indeed an angular increment rotates the remaining curve and frame about the indicated line through the current point. Equivalently differentiate (1) by variation of constants in the Euclidean motion group.

Split these six components into the planar subalgebra (rotation about $U$ and translations perpendicular to it) and its orthogonal complement. At $\epsilon=0$ the second projection vanishes for *all* nearby changes of $a$, since all endpoint motions stay planar. Divide the latter three equations by $\epsilon$, extending by differentiation at zero. This gives smooth finite-parameter equations, continuous in time. At the original $a_t$ they vanish also after division, since the first-order contribution from $h$ is planar, while on each straight end $(T,G\times T)$ is constant and $\int B_i=0$.

The three planar rows have rank three using controls on the interior away from the straight end work. Indeed the lines in the second term of (5) span this space as soon as they pass through three noncollinear positions in the original plane. Such positions exist since the intervening tangents join two perpendicular directions. We now show that the remaining three rows have rank three even on variations annihilating all the planar rows.

On an affine piece take a smooth function $\varphi$ compactly supported inside it with $\int\varphi=0$, and vary $a$ by $\varphi'$. At the base $b=0$ its first-order effects are
$$
         \dot T=\varphi N,\qquad \dot G=N\int^s\varphi ,
$$
with the primitive zero before the support. All effects on position and frame vanish beyond it. In particular the undivided endpoint derivative is zero. To differentiate the divided equations, differentiate the first-order $\epsilon$ endpoint increment in this direction. The contribution from varying the differential of the logarithm or the final frame identification vanishes since the undivided endpoint variation is zero. The planar $h$ part stays planar. Thus we need exactly the derivative of $\int B(T,G\times T)$. On writing $G=G_*+sT$ in this straight interval, it is
$$
 \left(N\int B\varphi,\quad
 G_*\times N \int B\varphi
       +(T\times N)\int B(s)\left[s\varphi(s)-\int^s\varphi\right]ds\right).
                                                                         \tag{6}
$$
If $B=\lambda+\mu s$ on the chosen interval with $\mu\ne0$, the first scalar is $\mu\int s\varphi$ and the last is $2\lambda\int s\varphi+(3\mu/2)\int s^2\varphi$ by integration by parts. The two moments are independent on zero-integral tests, since no nonzero combination of $s,s^2$ is constant on an interval. At one end obtain the rotation about $N$ and the independent translation along $U$. At the other the normal in the edge plane is perpendicular to the first normal. This supplies the third dimension.

This proves full rank in the divided system. For uniformity, a finite list of compactly supported smooth controls suffices by time compactness and openness of rank. At each time multiply the parameter vector on the right by the continuous right inverse $J^T(JJ^T)^{-1}$ of the six-row derivative. The implicit function theorem in these six coordinates has uniform size on the time interval, or one can use the uniform contraction given by subtracting the residual when the derivative is close to identity. The corrections tend to zero with $\epsilon$ in every fixed spatial norm. Equation (1) now gives the exact required endpoints and agrees with (2) on the straight leads by uniqueness in either direction. All twelve solutions can be made simultaneously with a single positive $\epsilon$.

## Crossing the zeros and closing the surface

Use on each corrected edge the strip
$$
 F_t(s,y)=G(s)+yU(s)-\tfrac12\epsilon h(s)y^2N(s).                        \tag{7}
$$
Where $h$ vanishes off its support the metric is $(1+b_\epsilon^2y^2)\,ds^2+dy^2$ and the Gaussian curvature is $-b_\epsilon^2/(1+b_\epsilon^2y^2)^2$. On an open neighborhood of the support of $h$ the data of (1) are exactly $\epsilon h,b_\epsilon$ for all poses. The strip there varies by rigid motions on each component, so its metric is again independent of time. Along $y=0$ the coordinate frame is orthonormal and the determinant of the normal second derivatives is
$$
              -a\epsilon h-b_\epsilon^2=-\epsilon^2h^2-b_\epsilon^2<0 .
$$
The middle curve is a geodesic by (1). In the overlap with (2), a transverse displacement $z$ in the old planar coordinate is represented in (7) by $y=z\sqrt{1+\epsilon^2d^2}$ with the transverse axis taken in the direction of $U$ at the vertex. This gives precisely the same position, since the coordinate rulings of (2) are straight lines. Use this scaling near the vertices and interpolate the factor back to one away from the overlaps. The scaling is independent of time. The vertex patch itself has $K=-\epsilon^2/(1+\epsilon^2(x^2+y^2))^2$.

In the old flat registration, edge arclength and the transverse distance give the same Cartesian coordinates at the ends for all times. One may extend these identifications to the disks by extending their time isotopy from a slightly larger collar, as in the flat preparation. Equivalently one can first smooth the starting movie also in the time parameter before the exact scalar calibrations, preserving the exchange of endpoints by symmetrization, then extend the velocity of the collar with a cutoff. All the choices of controls above can be smooth in that parameter.

Make (2) and (7) first on fixed small patches of this registration. As $\epsilon$ tends to zero their differences from the old positions converge uniformly to zero in spatial $C^2$ by (1) and the finite smooth controls. Extend those differences by a fixed cutoff equal to one on a smaller neighborhood of the graph. Only *after* doing this choose $\epsilon>0$ sufficiently small, and then choose the common neighborhood on which $K$ is strictly negative by compactness. This order does not require a uniform negative bound as $\epsilon$ tends to zero. For the chosen movie one can shrink once more to a smooth regular neighborhood whose closure has $K\le-c<0$. Its complementary regions are disks. The two-foot argument of the flat preparation, or its special case for a spatially $C^2$-small change, keeps the stated reach on the entire sphere. The six axial labels are in exactly their prescribed positions.

## Matching the integrals and the area density

Take a face to mean the material triangle up to the three geodesic arcs. On each face restore exactly its old area, integral of mean curvature and signed cone volume $\frac13\int F\cdot N\,dA$ in every pose. The changes needed tend uniformly to zero. For the outer unit normal and $H=\frac12\operatorname{tr}dN$ the three derivatives on a compactly supported normal speed $f$ are the integrals of $f$ times $2H,K,1$, respectively. Indeed the area derivative is $2Hf$, the mean curvature derivative is $-(\Delta f+|dN|^2 f)/2$, and the cone volume derivative follows by closing with the unchanged rest of the sphere. There are no boundary terms.

These three functions are linearly independent on the original open face. There is a planar open part near a vertex. There is a cylindrical interior point with $H\ne0$ and $K=0$, since the edge tangent turns between perpendicular directions. Finally Gauss-Bonnet gives $\int K\,dA=\pi/2$ on the face by its three right angles and geodesic sides. Thus three smooth localized tests suffice at each time. Choose a finite list over time, away from the graph, before making the cutoff extension, shrinking its width if needed. Using again a continuous right inverse in the implicit function theorem gives exact restoration, with arbitrarily small spatial $C^2$ changes supported away from the graph. In the old family area and total mean curvature were constant and the eight faces were congruent in each pose. The new family therefore has both integrals constant face by face. Summing cone volumes shows that the entire old volume function is retained. The strict initial diameter bound and the marked inequalities follow by smallness and the unchanged labels. The terminal volume discrepancy rules out congruence and gives positive unmarked distance.

Write $\nu_t$ for the resulting area forms. They agree near the graph and integrate equally on each face. In an oriented chart of the open face onto $\mathbb R^2$ write $\nu_t-\nu_0=f(x,y)\,dx\wedge dy$ and $g(y)=\int_\mathbb R f(x,y)\,dx$. With a smooth compactly supported unit-integral function $\psi$ the form
$$
 \eta=\left(\int_{-\infty}^x(f(u,y)-\psi(u)g(y))\,du\right)dy
           -\psi(x)\left(\int_{-\infty}^y g(u)\,du\right)dx
$$
has compact support uniformly in $t$ and $d\eta=\nu_t-\nu_0$. Integrate in $0\le\lambda\le1$ the vector field defined by contracting $(1-\lambda)\nu_0+\lambda\nu_t$ to $-\eta$. Its terminal pullback gives $\nu_0$ and the registration is unchanged near the graph. This uses only continuous dependence on $t$. The initial induced metric on the whole sphere now agrees with all metrics on the graph neighborhood and has the correct area form everywhere.

## Two disk types

The construction can be performed equivariantly under the four orientation-preserving diagonal sign matrices. At a vertex the sole nonidentity stabilizer reverses both tangent axes, leaving (2) invariant. Choose the patches at opposite vertices by transport. Each edge has trivial stabilizer, so choose the three representative solutions of (1) independently and transport them. Use invariant cutoffs. Faces also have trivial stabilizer and form two orbits distinguished by the sign of the product of the three coordinate signs in the **original** labeling. Thus all subsequent corrections and registrations can be transported from two faces. The same reduction applies to any future metric fillings agreeing with the given collars. It still requires compatibility of both types with the edge data and checking the two-foot inequalities also between different copies.
