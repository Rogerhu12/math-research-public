# A literal closed sphere chart attached to the alternating screw strip

Take the [smooth space waist](./R940-four-alternating-helices-give-a-smooth-space-waist-with-an-exact-flat-screw-strip-and-a-large-four-mark-displacement.md) with positive $c$ constant, $p=m/c$, and use the flat strip through $b=\pm b_0$. It is enough here that $p$ is $C^4$ at the axes with its odd extension. For instance one can use the taper with derivative $630u^4(1-u)^4$ on $[0,1]$, value zero below and one above, in the smooth-closure proof. Its transition generator on the rescaled unit interval has the same smooth parameter dependence. Use meridian coordinate $y\in[0,1]$ from the upper strip edge toward the upper pole, with $b=b_0+Ly$ at the seam. Use $\theta=\pi(x+1)/4$, $x$ modulo eight.

## Extension at finite angular resolution

Let $Q_0,Q_1,Q_2$ be the actual position, first and second $b$ derivatives on the edge. In the notation of the strip, $Q_1=V$ and $Q_2=-cp^2N/(1-b_0p')$. Write
$$
 h_0=(1-y)^3(1+3y+6y^2),\quad
 h_1=(1-y)^3y(1+3y),\quad
 h_2=(1-y)^3y^2/2.
$$
These have the three unit Taylor jets at zero and vanish to order three at one. Choose any real trigonometric interpolants $P_i$ of the three $Q_i$, respecting the two vertical mirrors. Fix $\nu>0$ and define $S_y$ to multiply angular wave number $k$ in $x$ by $\exp(-\nu^2 k^2L^2y^2/2)$. Start the cap with
$$
 S_y\big[h_0P_0+Lh_1P_1+L^2h_2(P_2-\nu^2 P_0'')\big].
$$
The second derivative of the multiplier is canceled by the last subtraction. For $0<d<1$ add the compact correction
$$
 h_0(\min\{y/d,1\})\sum_{i=0}^2{(Ly)^i\over i!}(Q_i-P_i).
$$
The sum now has the exact position and two normal-coordinate derivatives on the seam even at fixed finite mode count. Equality as functions gives the mixed and purely tangential matches too. The cutoff is $C^2$ at $d$. The correction needs up to two tangential derivatives of $Q_2$, available by differentiating the actual inverse $x=s-b_0p(s)$. In particular, with $J=1-b_0p'$ and $\lambda=c/J$, one has
$$
 p_x=p'/J,\quad p_{xx}=p''/J^3,\quad
 \lambda_x=cb_0p''/J^3,\qquad
 \lambda_{xx}=cb_0(p'''/J^4+3b_0(p'')^2/J^5).
$$

## Pole and free shape

Add the following terms with $t=1-y$, $k_3$ the vertical unit vector and $a=(\cos\theta,\sin\theta,0)$,
$$
 Hh_0(t)k_3+Lh_1(t)a-L^2h_2(t)(\kappa_x\cos^2\theta+\kappa_y\sin^2\theta)k_3.
$$
Add any vector of tensor-product splines that vanishes with its first two meridional derivatives at both ends. Use at least $C^2$ angular splines with even/odd extensions according to the Cartesian components at both mirrors. Near $t=0$ the leading terms, in Cartesian pole coordinates $(u,v)=Lt(\cos\theta,\sin\theta)$, are precisely
$$
 (u,v,H-(\kappa_x u^2+\kappa_y v^2)/2).
$$
The remaining terms are $O(t^3)$ with derivative bounds $O(t^{3-j})$ after $j\le 2$ radial derivatives and with bounded angular derivatives through the required orders after the same scaling. By the polar chain rule these remainders extend with zero two-jet. In particular the polar tangent map has full rank. Use the quarter roto-reflection with material displacement two and $b\mapsto-b$ to define the lower cap. Squaring the operation is the half-turn already respected by the mirrors. This gives a $C^2$ map of a connected sphere.

The comparison metric is $D(y)^2dy^2+J_0(y)^2 dx^2$ with
$$
 D=L+f(y),\qquad J_0=h_0(y)+(\pi L/4)h_1(1-y)+g(y)
$$
where the scalar splines $f,g$ have the same vanishing two-jets. Require $D>0$ and $J_0>0$ before the pole. This matches the strip. At the pole the angular radius is $(4/\pi)J_0=Lt+O(t^3)$, and $D=L+O(t^3)$. More precisely, the quadratic term in the Cartesian metric correction from the angular radius is a constant multiple of $(u\,dv-v\,du)^2$, with remaining coefficients of order three, hence the metric is $C^2$ there. Every material translation preserves this metric, even when the physical realization has a nonzero metric defect.

## A global embedding test

With positive $H$, if the normal is defined by $X_x\times X_y$ on the upper chart and $X_x\times X_b$ on the strip (here oriented **outwards**), require their unit version $N$ to satisfy $X\cdot N>0$ everywhere, and the corresponding condition on the lower chart. Assume both charts regular. Then the map to the unit sphere by central projection is a local diffeomorphism. Its compact connected domain makes it a connected covering, hence a diffeomorphism. Thus the original map is embedded. This test is sufficient and may be dropped for a surface with an overhang if embeddedness is proved separately. To apply the [swept-volume argument](./R940-the-second-volume-moment-separates-the-two-images-of-a-swept-screw-patch-without-a-rigidity-assumption-on-either-lid.md) one still needs the common-metric limit, diameter and full reach bounds. Neither positivity of the charts nor an error bound follows from the parametrization alone.
