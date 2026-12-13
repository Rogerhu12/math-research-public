# Tests on the two transverse edges of the moving straight station fan

**Proved.** Consider the [moving transverse cells](R940-a-transverse-rate-that-changes-sign-gives-exact-saddle-cells-with-moving-interior-straight-lines-and-fixed-outer-jets.md) and any continuation retaining their straight stations. These include the two outside stations at $0,L$. On the full width under consideration let the metric be
$$
          g=H(y)^2 dx^2+dy^2,\qquad H(0)=1,\quad H'(0)=0 .
$$
Normalize in the common middle frame. Write $0=x_0(t)<\cdots<x_j(t)=L$ for the stations. Their positions are $X(x_i(t),y,t)=(x_i(t),y,0)$, the middle line is $X(x,0,t)=(x,0,0)$, and the middle frame is the standard frame. We give the limitations below specifically for these data. No existence of a continuation of any specified width is assumed.

## 1. No rigid transverse rim, even when slanted

Suppose $K=-H''/H<0$ for $0<y\le Y$ and
$$
                         0<\chi(Y)=\int_0^Y\sqrt{-K(y)}\,dy<\pi.
$$
Let a fixed regular material arc be the graph $y=f(x)$ with $0<f(x)\le Y$ and $0\le x\le L$. If any interior station varies continuously and nontrivially, the images of the arc cannot all be congruent as unmarked embedded arcs. Thus a single fixed cap, even if free to move rigidly, cannot fit along it. The same conclusion holds if $K$ first vanishes at $Y$.

Indeed on each straight station the transverse unit tangent $E=X_y=e_2$ is constant, $n=0$ and $m=\pm\sqrt{-K}$. Here $k,m,n$ are the entries of the normal derivative in the frame $(T=X_x/H,E)$, oriented by $N=T\times E$. The equations $T_y=-mN$ and $N_y=mT$ give
$$
              T=(\cos\chi,0,\mp\sin\chi),\qquad
              N=(\pm\sin\chi,0,\cos\chi).                                  \tag{1}
$$
The signs cannot change in a continuous family while $K<0$. The two endpoints of the graph have fixed positions. At the first endpoint its tangent $H T+f'E$ is fixed and not parallel to their chord, by its nonzero third component. If all arcs were congruent, positions of each fixed label would have only finitely many possibilities. The common arclength parameter matches up to reversal, and two endpoint positions and this one tangent leave at most a reflection choice for each order. By continuity every position would be fixed. On the interval swept by an interior station, this one fixed curve would equal $(x,f(x),0)$. Comparison of squared speeds forces $H(f(x))^2=1$ there, contradicting $H>1$ on the positive side.

## 2. Support and the reach budget

At a constant-height edge with $0<\chi(Y)<\pi$, no choice of normal at an interior station supports all the points of that edge. The other two outer stations are on opposite sides of its tangent plane by (1). Thus even a time-dependent filling with a supporting plane there containing the full edge on one side is impossible. This is a condition on the actual support plane at that point. It does not exclude an intervening band before a convex cap or a positive cap without that global support property.

For a piece of a closed surface of reach at least $r$, the two-sided tangent balls of radius $r$ give
$$
          x_{i+1}-x_i\ \ge\ 2r \max_{0\le y\le Y}|\sin\chi(y)|
$$
on every interval, by testing one station against the other at the same height. Also $r\sqrt{-K(y)}\le1$ at the stations.

For the power profiles $H''=y^{2p-2}H$, $p\ge2$, with both sides through $|y|\le Y$, the initial diameter is at least $\sqrt{L^2+4Y^2}$. At reach $r\ge .1D_0$ we get
$$
               Y^{p-1}\le1/r,\qquad
                  \chi(Y)=Y^p/p\le5/p<\pi .
$$
Thus both of the preceding exclusions apply over every feasible positive width of these profiles.

## 3. A change-of-curvature condition

Allow $K<0$ up to a first zero at $Y$. Suppose there is a connected strictly positive continuation immediately across the whole edge. One sign of $dN$ is positive definite in that continuation, hence positive semidefinite on the edge. With this choice use the station intervals where the left sign of $m$ is positive and the right sign negative. For every such interval of length $l$ one must have
$$
                       2\chi(Y)\le (l/r)(H(Y)-1) .                         \tag{2}
$$
Indeed $k(x,0)=0$ on the straight middle line. Integrate $(Hk)_y=m_x+H'n$ in the rectangle on that interval up to height $Y$. The two endpoint terms integrate to $-2\chi(Y)$, the remaining integral is at most $(l/r)(H(Y)-1)$, and the left side is nonnegative. This argument needs only continuous shape fields since the flux identity holds in distributions and one can pass to the rectangle by cutoffs. In a continuous motion with the same positive continuation the choice of sign is fixed, so the same class of intervals must obey (2) at every time. This restricts attempts to change the sign of $K$ while retaining all the straight stations to the first zero.

## 4. Necessary width for a marked test on the fan

For a label $x$ between stations $a,b$ at time $t$, the two chords from those stations at the same height are bounded by $H(y)(x-a)$ and $H(y)(b-x)$. Taking the convex combination of squared bounds with weights $(b-x)/(b-a)$ and $(x-a)/(b-a)$ gives
$$
       |X(x,y,t)-(x,y,0)|^2\le
                     (H(y)^2-1)(x-a)(b-x).                                \tag{3}
$$
Let $l_*$ be the maximum length of any one interval over all times. Aligning the middle frames, the marked change between any two states on the fan is at most
$$
                 l_* \max_{|y|\le Y}\sqrt{H(y)^2-1}
$$
by (3). For the power profiles, a marked displacement of $.3D_0$ on the fan therefore requires
$$
   H(Y)\ge\sqrt{1+.09(L^2+4Y^2)/l_*^2},\qquad
     Y^{2p}\ge 2p(2p-1)
       \left(1-\frac{1}{\sqrt{1+.09(L^2+4Y^2)/l_*^2}}\right).
$$
The second inequality follows by integrating $H''=y^{2p-2}H$ twice and bounding the integrand's $H$ by $H(Y)$. In particular $Y^p>.7$ is necessary for $p\ge2$. In the specific power-two cells the maximum normal rate on the middle line also gives $l_* r\le 2S$ with $S$ as in the linked construction. These bounds concern the marked change after aligning the middle frames. A remote moving piece could determine a different optimal alignment for a completed surface.
