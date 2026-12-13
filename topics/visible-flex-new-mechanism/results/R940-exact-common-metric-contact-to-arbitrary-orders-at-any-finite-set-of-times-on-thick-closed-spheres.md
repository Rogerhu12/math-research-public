# Exact common-metric contact to prescribed orders at any finite set of times on thick closed spheres

**Proved.** Prescribe any distinct times $t_i$ in $[0,1]$ including 0 and 1, any positive integers $r_i$ and an integer $P\ge2$. Then for all sufficiently small $e>0$ there is one metric $g_e$ on a closed material sphere and a movie $F(t)$ of $C^2$ embeddings, smooth in time in that topology, with
$$
 \begin{aligned}
 D_0&<2.80,\qquad \operatorname{reach}(F(t))\ge .34,\\
 \delta_{\rm mat}(F(s),F(t))&>.90e|t-s| \qquad(s\ne t),\\
 \left\|g_e^{-1/2}(F(t)^*g_{\rm Eucl}-g_e)g_e^{-1/2}\right\|_\infty
       &\le C e^P\prod_i |t-t_i|^{r_i}.
 \end{aligned}                                                          \tag{1}
$$
Here the last norm is the maximum absolute relative eigenvalue over the entire surface. Outside a compact annulus of strictly negative curvature the error is identically zero. The same $g_e$ serves all times. The images are pairwise noncongruent. At every time the velocity has a normal component different from that of **any** ambient rigid velocity, even allowing arbitrary tangential velocity.

Thus each selected time carries the exact isometry equations through order $r_i-1$, including the value. In particular, at each time with $r_i\ge2$ there is a genuine nonambient infinitesimal bending extending to the prescribed order. The amplitude threshold and $C$ may depend on the list, its orders and $P$. There is no fixed-amplitude limit in this assertion. The macroscopic displacement requirement is open.

## A radial profile with the required rank

Use the [finite exact embeddings construction](./R940-arbitrarily-many-pairwise-noncongruent-exact-embeddings-of-a-single-thick-sphere-metric.md), including its coordinates, fixed negative ramp, conical length parameter $X$ and polar solutions. Use rotation phases $\phi(t)=\pi t/2$ and write $T_t$ for replacement of $\theta$ by $\theta+\phi(t)$ and rotation of the output about the vertical axis by $-\phi(t)$. In the modification (1) of that proof take
$$
                           F=R+e^2p(v)
$$
using **only a radial function** and its reflection. Distinguish the radius in this formula from the movie map in (1) above. The formal shooting to all orders in $e$ works unchanged. The mixed entry still has sine parity, the conical length still cancels the second mode, and all other even modes have their original nonzero divisors. Every real shift now preserves the preparatory metric.

Take the two individual actual solutions from the poles, agreeing through arbitrarily high finite order on the northern ramp, and apply $T_t$ to each. In the notation of the [radial stress lemma](./R940-radial-metric-jets-alone-kill-the-stresses-including-coalescent-time-derivatives.md) use at time $t_i$ the Taylor coefficients through order $r_i-1$ of the shifted northern solution. We check all the hypotheses at a suitable point **before** choosing $p$.

Write $\phi_i=\phi(t_i)$. The first variations of the two speeds in the $x$ coordinate are the nonzero-amplitude cosines of $2\theta+2\phi_i\pm\gamma$ of the finite embeddings proof, with the respective signs there. Passing to the meridian arclength coordinate divides both by the same positive reference speed of arclength, independent of angle. Distinct phases here never differ by a multiple of $\pi$. Within one sign the leading coincidence curves are
$$
                       2\theta+\phi_i+\phi_j\pm\gamma\in\pi\mathbb Z.
$$
Include $i=j$ when $r_i>1$ since precisely those curves are the zeros of the leading time derivatives. Merge identical curves. As $\gamma'>2\beta$ we may again choose an interior latitude with no intersection of opposite signs, then a whole short band with disjoint curves transverse to both families of characteristics. Off their tubes the speed differences and the first derivatives in the longer blocks are bounded below in absolute value by $c e$ on compact sets, for sufficiently small $e$.

At this latitude the angular normal curvature is $1/(AR(1+A^2P_{\rm field}))$ in the notation of the [half-sphere proof](./R940-a-whole-nonlinear-isometric-half-sphere-and-the-single-waist-equation-with-sharp-linear-order.md). Thus $L^2=h_{\theta\theta}^2$ has a nonconstant first variation proportional to $\cos(2\theta+2\phi_i)$ since $P_2>0$. The mixed entry likewise has first variation a nonzero multiple of $\sin(2\theta+2\phi_i)$ since $Q_2>0$. Choose an angle avoiding the finitely many exceptions to the three tests of the radial lemma. Its successful preparation requires only finitely many real Taylor coefficients in $p(v)$ of order at least two. First compute these holding fixed the free angular jets of the $p=0$ formal shots. Realize them by a polynomial times the cutoff $\chi(v/h)$ of the finite embeddings proof.

The convergence of the free angular jets of the actual formal shots as $h$ decreases, proved there by the $O(h^2),O(h),O(1)$ bounds and integration on length $2h$, includes all required time derivatives. Indeed every time derivative on the normal coefficients is just a constant times an angular derivative. Hence the finite nonvanishing coefficient of the stress minor persists at some **fixed** small $h$. The formal spatial coefficients are analytic on the central half of this band, exactly as in that proof. Take a smaller closed annulus there. The compact-region conclusion of the radial lemma now gives the polynomial differential inverse off the leading curves. Only the speed conditions are needed on the compact sets. No extra curves for the last two tests need to be removed.

## Joining the time derivatives

Use order $L_*$ in amplitude for the actual two shots. Add the vertical translation $t e^{L_*+1}e_z$ to the shifted northern solution and keep the shifted southern solution fixed in its shifted placement. On the annulus the two prescriptions differ by $O(e^{L_*+1})$ in every required fixed joint norm in space and time. Both are exactly isometric for the preparatory metric on their domains.

On each of the disjoint leading curves apply the [transverse tube construction](./R940-a-fixed-entrance-and-independently-movable-complete-exit-collars-at-any-finite-set-of-times.md) to these two prescriptions for **every** time. The normal curvature is separated from zero already at $e=0$. The six closure controls can therefore be fixed at the reference and their coefficients solved smoothly with the time parameter. The hyperbolic continuation has a common shorter width by compactness. Differences from the northern solution are $O(e^{L_*+1})$ in every prescribed finite joint norm, by differentiating the finite-dimensional equations and the hyperbolic Cauchy systems with sufficiently many additional angular derivatives. Only finitely many derivatives are used in each estimate. Smoothness on a common smaller tube follows by the higher differentiated linear equations while the low norms and strict characteristic bounds hold. Interpolate over the rest of the annulus with the fixed spatial cutoffs of the tube construction. Denote the resulting full movie by $Z(t)$. It has the same order of error relative to the respective solutions there. On smaller tubes and end collars it pulls back the preparatory metric exactly. Its metric error and all fixed time derivatives of that error are $O(e^{L_*+1})$.

For clarity, time smoothness of the outer pieces holds in the spatial $C^2$ topology also at the poles and type changes. On the [ellipsoidal disk](./R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md) the exponentially weighted angular estimates of the half-sphere construction allow every fixed number of angular derivatives of the shape entries in the polar orthonormal frame, uniformly to the pole. The pole limits after shifting are the rotated constant Cartesian tensors. This follows by first taking a finite Fourier sum in the polar frame and then bounding the differentiated tail by the exponential weight. Passing to the regular frame uses bounded frame rotations there. On the cone and remaining compact latitudes the same angular estimates or smooth Cauchy dependence apply, including differentiating the inverse angle since its derivative is bounded away from zero. On either side of a type change the same traces persist under shifts. Continuous time derivatives of the shifted shape in fixed regular charts give those of the frame and position by integrating the frame system along fixed paths, starting at a regular latitude with its shifted initial frame and position. The frame system supplies the spatial derivatives through order two of the position. In particular no higher transverse regularity across the changes of type is being assumed.

Now restrict $Z$ to its time Taylor coefficients at the chosen times with the stated lengths. In the finite algebra of the radial lemma the residual is the projection of $\tfrac12 dZ^T dZ$ modulo scalar tensors. It is supported on the same separated compact subset as in the finite embeddings proof. Apply the smoothing correction there to this array of coefficients. We give the parameter details to make explicit that the time orders are attained exactly.

* For any fixed array the projected Gram operator is still quadratic in first spatial derivatives. Its linearization has the differential inverse of the radial lemma, including at approximate arrays. Spatial mollification acts on the finitely many real components. Multiplication in the truncated algebra and the projection are fixed bounded bilinear and linear operations. Thus the two tame estimates (2) and the support proof in the transverse tube construction apply without any time differentiation loss.
* Choose the test order, the buffer and the power exponents from the formal rank before choosing $L_*$. Use the notation $d_*,A_*,B_*$ for the integers $d,A,B$ of the smoothing proof. Increase the fixed power $p$ so the low ball of radius $c e^p$ is admissible, the tame constants are at most $C_{L_*} e^{-p}$, and the new residual has the bound $C_{L_*}e^{-2p}(N^{-15d_*+1}+N^{-14d_*+2})$ there. This uses the rational finite inverse and the interpolation estimate of that proof. As in the finite embeddings proof these exponents are independent of the later truncation order. Take $N_0=e^{-a}$ with $a>10(p+P+1)$, then $L_*>8ad_*+p+P+10$ large enough for every required formal coefficient. The initial error satisfies the $N_0^{-8d_*}$ estimate for sufficiently small $e$. The same induction with $N\mapsto N^{3/2}$ closes the high norm bound and the residual bound. The total low change is at most $C_{L_*} e^{-p}N_0^{-7d_*+1}=o(e^P)$.
* Write the resulting changes of Taylor coefficients as $D_{i,j}$, $0\le j<r_i$. They are supported in the interior of the annulus, away from smaller exact tubes, and are $O(e^P)$ in at least spatial $C^2$. After these changes the value slots of the metric agree exactly and every higher slot through the given orders is zero. Take the common value to be $g_e$, extended by the unchanged preparatory metric in the rest of the sphere.

Let $H_{i,j}(t)$ be the polynomials of degree below $m=\sum r_i$ whose Taylor tables are the unit vectors at $(i,j)$. They exist by divisibility of a polynomial with all entries zero by the product of the corresponding powers. Set
$$
                F(t)=Z(t)+\sum_{i,j} H_{i,j}(t)D_{i,j}.
$$
This uses fixed spatial coordinates, with no time-dependent shift of a correction of limited spatial regularity. It preserves both exterior prescriptions and all stated contacts. The time derivatives through $m$ of the metric difference are $O(e^P)$ on the whole annulus by the bounds on $Z$ and the corrections. They vanish identically off it. For any fixed material tangent vector of unit $g_e$ length take the scalar difference on that vector. At an additional time subtract the multiple of $\prod_i(t-t_i)^{r_i}$ making this difference zero there as well. Repeated Rolle gives the product bound with the supremum of the $m$th derivative divided by $m!$. Vector lengths in smooth fixed charts of the compact annulus are uniformly bounded by nondegeneracy. This proves (1) for the full metric.

## The change of shape, including its velocity

Uniform $C^2$ convergence to the reference gives the initial diameter and the normal tube exactly as in the finite embeddings proof. At the waist the half-chord length with starting angle $\theta$ is
$$
                  1-\frac{e}{3A_0}\cos(2\theta+\pi t)+O(e^2)
$$
with $.7070<A_0<.7072$, by that proof. The remainder is $O(e^2)$ also after one time derivative by the same angular expansions. Choose $\theta$ to maximize the absolute difference of the leading cosines. The half-chord difference is at least
$$
              \frac{2e}{3A_0}\sin(\pi|t-s|/2)-C e^2|t-s|.
$$
Use $\sin(\pi h/2)\ge h$ on $[0,1]$ and the reverse triangle inequality after any rigid alignment. This gives the stated uniform marked lower bound.

The only two connected open flat components remain the conical parts of the two exact solutions, since the compact changed annulus remains strictly negatively curved. Denote their surface-area barycenters by $c_N,c_S$. Their squared separation is
$$
           |b_e|^2+2t e^{L_*+1}(b_e)_z+t^2 e^{2L_*+2}
$$
as in the finite embeddings proof, with $(b_e)_z>0$. This gives pairwise positive unmarked discrepancy by rigid invariance and compactness after bounding translations.

We check that this increase cannot even infinitesimally be accounted for by tangential motion and one ambient rigid field $K$. Suppose $F_t-K(F)$ is tangential at a given time, writing $F_t$ here for the velocity. On either open flat component pull it back to a field $Y$ of the material annulus. It is Killing since the metric on that part is independent of time. Its metric is $dv^2+R^2d\theta^2$ with constant slope $R'=\alpha$, $0<|\alpha|<1$ by the inclined cone of the reference profile. The three Killing equations give
$$
 Y^v=b(\theta),\qquad \partial_v Y^\theta=-b'/R^2,\qquad
                    \partial_\theta Y^\theta=-\alpha b/R .
$$
Consequently $b''+\alpha^2 b=0$, so periodicity gives $b=0$ and $Y^\theta$ is constant. This calculation also follows in distributions for a $C^1$ field. The integral of the tangential term $dF(Y)$ over either component is zero by periodicity. The material area measure there is constant in time. Hence $c'_N=K(c_N)$ and $c'_S=K(c_S)$ by affinity. This contradicts the strictly positive derivative of their squared separation. The argument uses the flat components alone, so it holds even between the exact contacts.

Taking, for instance, arbitrarily many prescribed derivatives at both endpoints gives one fixed metric for both full tables, with a nontrivial normal velocity at both. Neither the number of times nor the orders can yet be sent to infinity with the same $e$ and the same metric.
