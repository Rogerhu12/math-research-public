# A Dirichlet energy for the change of optical phase on a full negative belt

**Proved.** For the [elliptic-equator alternating sphere](./R940-an-alternating-height-sphere-with-an-elliptic-equator-and-two-saddle-belts.md) one can take the preparations so that the multiplier $1+\beta(e)$ of its negative profile satisfies
$$
                \beta(e)=\beta_2 e^2+O(e^4),\qquad \beta_2<-65 .
$$
In particular the differential of the optical equation on the even normalized amplitude variation at fixed metric is nonzero for all sufficiently small $e\ne0$. Here even means meridian-mirror even, not even in the latitude. The formula below uses only the linear second harmonic. It works also with the planar waist parity.

On the rotational reference put $f'=p$, $p'=kf$, $G=1+p^2$, $Y'=2W$, $W'=2kY$ with the decaying boundary condition. On the negative belt use $l=\sqrt{-k}$, $dt=l\,dx$ from its first end, $0<t<L$, $L=\int l\,dx$. Suppose $L<\pi/2$. Define
$$
       M=\frac{p^2Y^2+f^2W^2-4fpYW}{12},\qquad R=l fpY .
$$
Let $A$ solve
$$
            A''+4A=2R,\qquad A(0)=A(L)=0                             \tag{1}
$$
with derivatives in $t$. Then the formula, in the normalization where the linear perturbation is $Y\cos 2\theta,W\sin 2\theta$, is
$$
  -\frac L2\beta_2
   =-\int_0^L GM\,dt
       +\frac12\int_0^L\big((A')^2-4A^2\big)\,dt .                  \tag{2}
$$
In particular negativity of the first integral $\int GM$ suffices for transversality. The same formula only needs $L$ away from integer multiples of $\pi/2$ for existence of (1) and the conjugacy calculation, with the irrational optical assumption used below. Positivity of the Dirichlet term uses the shorter length.

## Removing the quadratic mean and the first angular correction

Use [the physical equations](./R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md#equations-in-physical-coordinates) in the retuned coordinates. The mean of the quadratic coefficient of $u$ has derivative $-fp(kY^2+W^2)/2$ in $x$. Both this mean and $M$ vanish at the pole, the former by the bounded normal curvature in the defining normalization of $u$, including the differentiated regular disk, and the latter by exponential decay of $Y,W$. Direct differentiation of $M$ gives exactly this derivative, so $\langle u^{(2)}\rangle=M$. The mixed mean vanishes by the meridian mirror. No fourth-harmonic solve is required.

Use the two null directions of the second form, first from the inner to the outer turn and then in reverse to the inner turn. In material angle their slopes in $x$ are
$$
      \frac{-G_e v\ \pm\sqrt{1+\beta}\,l}{1+G_eu}.
$$
Here the radial controls change $G_e=G+O(e^2)$ and only the scale control changes $k$ on the belt. The return map is conjugate to translation by $2L$. Indeed in the actual computational coordinates the two characteristic lines have opposite fixed slopes determined by the prescribed special form; the diffeomorphism of the initial circle is the same at departure and arrival. One may use a real lift near the reference. This conjugacy depends differentiably through order two on the branch, by the chart construction.

Run a clock $r$ from zero to $2L$, with $t=r$ on the first half and $t=2L-r$ on the second. Write $\sigma=dt/dr$. In this clock the angular field is
$$
         1+e h_1(r,\theta)+e^2 h_2(r,\theta)+O(e^3),\qquad
    h_1=-GY\cos 2\theta-\sigma GW\sin(2\theta)/l,
$$
$$
                \langle h_2\rangle=\beta_2/2+G^2Y^2/2-GM .
$$
The expansion and angular derivatives hold with an integrable majorant $C(1+1/l)$ on a finite clock interval since $dt/l=dx$. Thus coefficients may be compared in the integrated flow, also at the turns.

Change angular variable by $\theta=\phi+eD(r,\phi)+O(e^2)$ so that the new flow is $\phi'=1$ to first order. With $D=a\cos 2\phi+b\sin 2\phi$, this requires
$$
             a'+2b=-GY,\qquad b'-2a=-\sigma GW/l,                      \tag{3}
$$
now differentiating in $r$. The first-order solution is periodic. Take $a=\sigma A(t)$ and $b=-GY/2-A'(t)/2$ where the prime on $A$ is in $t$. Substitution uses $G_t=-2lfp$, $Y_t=2W/l$ and proves (3). The two zero traces of $A$ ensure continuity at both joins. Any periodic solution of the full first-order angular equation differs by a constant by irrationality of the return. This constant will make no contribution.

To see directly the constraint at the next order, start with the conjugacy on the initial circle and transport it by the angular flow composed with uniform backward translation in the source angle. The resulting map is periodic in $r$ by the conjugacy of the return. Its second coefficient therefore has zero integrated derivative under $\partial_r+\partial_\phi$. Equating coefficients gives
$$
    0=\int_0^{2L}\!\langle h_2+(\partial_\phi h_1)D\rangle\,dr
      =2\int_0^L\left(\beta_2/2-GM-GY A'/2-GW A/l\right)dt .
$$
Integrating the term in $A'$ by parts cancels the $W/l$ term and leaves $-RA$. By (1) this gives (2).

## A lower test without solving (1)

The form $Q(H)=\int(H'^2-4H^2)$ on the zero-trace interval is positive by the Dirichlet Poincaré inequality. Polarization and (1) give for any nonzero such test $H$
$$
    \frac12Q(A)\ge
           \frac{2(\int RH)^2}{Q(H)}.
$$
Use $H=t(L-t)$, with $Q(H)=L^3/3-2L^5/15$. For the three blocks of the compact reference the [integer sums](../scripts/r940_alternating_optical_dirichlet_test.js), run with Node and no arguments, give
$$
 -7.106<\int GM<-6.871,\qquad
 1.5304<\int RH<1.5391,\qquad
           -\int GM+\frac{2(\int RH)^2}{Q(H)}>31.83 .
$$
Here $L=\tau<.965$. The interval units are $10^{-40}$, rounded outwards after each product and division. The program propagates the constant-block formulas of the compact reference with the proper double phase for $Y,W$. In each negative block it uses 1024 intervals of the **full** optical phase and multiplies whole-cell integrand enclosures by their widths. The trigonometric or hyperbolic polynomial through degree 34 has tail below $10^{-25}$ since $10(2.2)^{35}/35!<10^{-25}$. The displayed program integers are in millionths with outward rounding. The result can equally be verified with these finite sums as rational intervals.

The integrals in the lower test converge under the analytic smoothing of the compact reference. Indeed in physical $x$ their weights are $l$ and $l^2$ respectively, the profiles and linear modes converge with first derivatives and the integrated optical variable converges uniformly. All intervals have bounded length and all coefficients are uniformly bounded there. The further gap and resonance preparations can be arbitrarily small. Hence the right side of (2) can be kept above $31.6$, giving $\beta_2<-65$. This estimate concerns the Taylor coefficient at the origin and supplies no finite-amplitude extrapolation.

## The fixed-metric amplitude response

Let $\mathcal B(\alpha,e)$ denote the scale output of the augmented solve, before removing its scalar source. It vanishes for $e=0$ for every small $\alpha$, is even in $e$, and $\alpha(e)=O(e^2)$. Thus at the unforced solution
$$
        \partial_e\mathcal B(\alpha(e),e)=2\beta_2e+O(e^3).
$$
The derivative here holds the exterior profile control fixed. In the free-pole geometric differential with the assignment not yet solved, normalize the amplitude trace to one and allow the auxiliary forcing. Also consider the response to unit prescribed scale with zero amplitude variation. Write $m_a,m_b$ for their optical discrepancies, respectively, including the direct scale term in $m_b$. The scale discrepancy is nonzero since at the reference it is $-\gamma$ and the low solution and optical row are continuous. Restoring the assignment for the unit amplitude shot requires $m_a+m_b\,\partial_e\mathcal B=0$ by the linear optical equation. Hence $m_a$ is nonzero and of order $|e|$, as claimed. Moreover the fixed-profile forcing for that amplitude shot is $O(e^2)$. Indeed the full derivative $\partial_e\Omega(\alpha(e),e)$ at fixed $\alpha$ is $O(e^2)$ by oddness and $\partial_e\Omega(0,0)=0$. The forcing response to prescribed scale is $O(e)$ by smooth dependence of the prescribed-amplitude inverse and the rotational solution at zero amplitude. Subtracting its product with $\partial_e\mathcal B$ gives the assertion. Equivalently this last $O(e)$ follows by applying the low inverse to the $O(e)$ error in the rotational scale response. As a result replacing the even amplitude row by the optical row changes the scalar forcing on each bounded exterior input by $O(|e|)$ although the new inverse itself may cost $O(1/|e|)$.
