# Positive heat time compactness and uniform lifespan for both sides of the real metric

**Proved.** In the [two-sided relabeling equation](./R940-a-two-sided-parabolic-relabeling-of-thick-spheres-with-error-loss-linear-in-heat-time.md) assume that the target is a smooth embedded closed surface in three-space with absolute principal curvatures bounded by $1/R$. For smooth input the solution exists through any finite time $S$ with
$$
           e_0+CS\le .0018,\qquad C>3(\sup|K_g|+R^{-2}).
$$
For each $\tau>0$ on $[\tau,S]$ its physical positions have spatial first derivatives bounded in parabolic Hölder exponent $1/32$. The bound depends only on the source charts and metric in $C^1$ with uniform positive lower bound, $R$, $\tau$ and a finite upper time bound. More precisely it is uniform for $g$ in a sufficiently small $C^1$ neighborhood of a fixed positive metric. It does **not** involve the initial material metric gradients, the modulus of the second form of the image, or higher derivatives of either metric. Common spatial translations can be removed for a bound also on position values.

This includes the error range of the [764 ppm actual motion](./R940-one-thick-closed-sphere-motion-on-sixteen-cubic-time-intervals-at-764-ppm.md) with room for a small increase. Below we give constants for the small-coefficient estimate, since merely being in a perturbative range with an unknown threshold would not suffice for this application.

## A system for first derivatives with a small leading perturbation

Let $Z$ be the physical positions in the previous proof. In fixed small coordinate patches normalize $g$ to be within $.0001$ of the identity in operator norm. This can be done with fixed patches in a small $C^1$ neighborhood by shrinking the patches and making linear coordinate changes once. From the two-sided bound the eigenvalues of the coefficient relative to the inverse source metric lie between $1/1.0018$ and $1/.9982$. Its ordinary coordinate matrix $q$ therefore has
$$
                   \|q-I\|_{\rm op}<.00191.
$$
In (5) of that proof move the bounded source connection terms to the right. The equation is $Z_s=q^{ij} Z_{ij}+H$ with $|H|\le M$ uniformly, by the first derivative and principal curvature bounds. Write $u=(Z_1,Z_2)$, the pair of ordinary derivatives including all three components. Differentiating in divergence form gives
$$
                   u_s-\Delta u=\operatorname{div}(B\nabla u+D),
              \qquad \|B\|\le .004,\quad |D|\le \sqrt2 M .         \tag{1}
$$
Indeed the flux in direction $k$ for component $u_l$ is $\delta_{kl}[(q-I)^{ij}\partial_i u_j+H]$. Its linear part has norm at most $\sqrt2\,|q-I|_{\rm Frob}\le2\|q-I\|_{\rm op}$. No derivative of $q$ or $H$ needs a bound.

## An explicit interior caloric constant

Write $Q_r=B_r\times(-r^2,0]$ about any interior spatial point and ending time, translated to the origin. For a caloric vector $v$ in $Q_1$,
$$
            \sup_{Q_{1/64}}|v|^2\le110\int_{Q_1}|v|^2.           \tag{2}
$$
Here is a direct check. Apply the Euclidean heat kernel to $|v|^2$ multiplied by a spatial cutoff $\chi$ and a temporal cutoff $\zeta$. The former is one for radius at most $1/2$, zero from $3/4$ on, with cubic interpolation $1-3z^2+2z^3$ for $z=4(r-1/2)$. Thus $|\nabla\chi|\le6,\ |\Delta\chi|\le108$. The latter rises linearly from zero at $-1$ to one at $-1/2$ and stays one. Since $|v|^2$ is subcaloric, after integrating the mixed term once by parts the kernel majorant for the integral is
$$
        |\zeta'|\chi\Gamma+\zeta|\Delta\chi|\Gamma+
                          2\zeta|\nabla\chi|\,|\nabla\Gamma|.
$$
The first term is at most $.34$ by the time separation. The other two use distance at least $15/32$. For distance $d$ the two-dimensional heat kernel and its spatial derivative are bounded respectively by $1/(\pi \mathrm e d^2)$ and $8/(\pi\mathrm e^2d^3)$, by maximizing in elapsed time. Thus these bounds are below $.54$ and $3.4$, and $.34+108(.54)+12(3.4)<110$. The cutoffs can be used weakly or by approximation. This proves (2).

## Decay of derivative energy

Set $E(r)=\int_{Q_r}|\nabla u|^2$. On $Q_r$ solve the ordinary heat equation for $w$ with the right side of (1) and zero data on the bottom and sides. This linear energy solution can for instance be constructed by projecting on Dirichlet eigenfunctions of the ball, integrating the finite ODEs and taking weak limits with the following bound. Multiplying by $w$ and integrating by parts gives
$$
        V:=\int_{Q_r}|\nabla w|^2
                     \le 2(.004)^2 E(r)+C_0r^4.
$$
Here and below $C_i$ can depend on $M$. The difference $h=u-w$ is caloric. Its spatial derivatives satisfy (2) by rescaling, also by interior mollification for a weak solution. With $\theta=1/64$ this gives
$$
 \begin{aligned}
   E(\theta r)&\le 2V+2(110)\pi\theta^4\int_{Q_r}|\nabla h|^2\\
     &\le 2V+440\pi\theta^4(E(r)+V)\\
     &\le .00015\,E(r)+C_1 r^4 .
 \end{aligned}                                                    \tag{3}
$$
Indeed $4(.004)^2+440\pi\,64^{-4}(1+2(.004)^2)<.00015$. Since $.00015<\theta^{2+1/16}$, iteration gives, with $\alpha=1/32$,
$$
                         E(r)\le C_2 r^{2+2\alpha} .               \tag{4}
$$
For this iteration start at a common small radius $r_0$ with $Q_{2r_0}$ inside the chart and at positive time, for all centers at times at least $\tau/2$. The starting energy bound follows by testing (1) with $\chi^2u$ using a space-time cutoff on $Q_{2r_0}$ equal to one on $Q_{r_0}$, zero on the lower and lateral boundaries. The linear perturbation costs at most $.004\int\chi^2|\nabla u|^2$. The remaining mixed terms cost at most half this unweighted-coefficient energy plus a constant times $\int((|\nabla\chi|^2+|\partial_s\chi|)|u|^2+\chi^2 |D|^2)$ by Young's inequality, taking a nonnegative cutoff at most one. This gives the required bound by the uniform spatial first derivative estimate for $Z$. The geometric series in (3) converges at exponent $2+2\alpha$, and monotonicity fills the intermediate radii.

For clarity, (4) gives a parabolic Hölder bound for $u$ itself. Use a smooth spatial weighted mean $m(s)$ in $B_r$ of mass one, with weight and gradient bounded by $C/r^2,C/r^3$ respectively. Spatial Poincaré gives $\int_{Q_r}|u-m(s)|^2\le C r^2 E(r)$. By (1) the oscillation of $m$ over the time interval is at most
$$
        C r^{-3}\int_{Q_r}(|\nabla u|+|D|)
                  \le C r^{-1}(E(r)^{1/2}+Cr^2)\le C' r^\alpha.
$$
Hence the mean square oscillation about the cylinder mean is at most $C r^{2\alpha}$. Differences of nested cylinder means at ratio two are bounded by $C r^\alpha$ by Cauchy–Schwarz. Summing on dyadic scales gives the same bound from the mean to the point. For two points use a common cylinder at the later time of radius three times their parabolic distance and compare its mean to the two smaller means. This proves the stated bound. The position itself is uniformly Hölder in time by the displacement comparison of the preceding proof started at any positive time, and uniformly Lipschitz in space.

## Continuation

Suppose the maximal smooth time $T$ for some fixed smooth data is positive and no greater than $S$, with failure of smooth continuation there. On $[T/2,T)$ the estimate just proved bounds the first derivatives in parabolic $C^\alpha$. For this fixed smooth target, the normal-valued second form is a smooth function on the target and can be extended to a neighborhood. Thus $q$ and the entire zero-order source in the covariant physical equation are bounded in parabolic $C^\alpha$. This last bound can depend on higher derivatives of the particular target. Uniformity in targets is needed for the first derivative conclusion only.

Use Hong Huang, [The Cauchy problem for fully nonlinear parabolic systems on manifolds](https://arxiv.org/abs/1506.05030) (2015), Theorem 2.3, on the trivial ambient vector bundle with the actual coefficients now regarded as given. It gives bounds in $C^{2+\alpha,1+\alpha/2}$ up to any earlier upper time with a common constant since the upper time is bounded. Commuting spatial covariant derivatives with the equation and using the same estimate on the tensor bundles bootstraps to all orders, starting at the smooth slice $T/2$. At each step the differentiated right side uses at most one spatial derivative more than the differentiated unknown, already controlled by the previous estimate. Consequently a smooth limit exists at $T$, maps into the same target and is still a diffeomorphism by the positive lower bound and the covering number. The coefficients remain strictly positive even at the closed spectral bounds. Short-time existence there continues the solution, a contradiction. If necessary the constant $S$ can be enlarged slightly for the local restart without needing the uniform estimate past $S$. This completes the smooth continuation and compactness assertion. In particular the method controls the spatial oscillations at any fixed positive heat time. It leaves open the cost of repeated smoothing as the accuracy tends to zero.