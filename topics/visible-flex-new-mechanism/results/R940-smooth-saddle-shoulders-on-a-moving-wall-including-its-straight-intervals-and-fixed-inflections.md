# Smooth saddle shoulders on a moving wall including its straight intervals and fixed inflections

**Proved.** A moving generalized cylinder admits a common-metric saddle extension on a whole transverse interval of any fixed finite width. The size of the departure from the cylinder may have to be small. The extension can start with a true vertical product and use a smooth support cutoff in the longitudinal material variable. It works across common zeros of the wall curvature of arbitrary order, including flat intervals. No analyticity is required. We give the two boundary clocks of a bend with a reverse turn and a simultaneous forward turn as an example.

Let $\gamma_t(s)$ be a smooth plane curve of unit speed for each pose, with $s$ a material coordinate, $Z$ the fixed normal to this plane, and $N_t=\gamma'_t\times Z$. Write $k_t=\gamma''_t\cdot N_t$. The family can be on a circle or interval, continuous in pose in spatial smooth norms on a compact time set. Consider the product
$$
                     X_t(s,v)=\gamma_t(s)+vZ .
$$
Use a nonnegative smooth cutoff $a(s)$ and assume on a neighborhood of its support that
$$
        k_t(s)=\alpha(s)\rho_t(s),\qquad \inf_{s,t}\rho_t(s)>0 .               \tag{1}
$$
All functions have the indicated smoothness. There is no sign restriction on the fixed smooth function $\alpha$. The field $a$ can equal one on a whole circle. For an interval use smooth extensions a little beyond its ends.

For every fixed finite $V>0$ and all sufficiently small $\lambda>0$, the product on $v\le0$ extends with common metric on $0\le v\le V$
$$
 G=J^2 ds^2+dv^2,\qquad J=1+\frac{\lambda^2}{12}\alpha^4 a^2 v^4,\qquad
               K=-\frac{\lambda^2\alpha^4 a^2 v^2}{J}.                       \tag{2}
$$
The resulting maps are $C^2$ across the whole join, smooth up to the join on each side, and continuous in pose in these norms. They have the true product values and two-jets at every station where $a=0$ or $\alpha=0$. On bounded strips they converge in $C^2$ to the original product. A compact family of embedded product strips stays embedded.

This differs from the earlier [analytic construction through two moving-wall inflections](./R940-a-full-isometric-annulus-through-both-inflections-of-a-travelling-U.md). Here the support can be chosen on a given smooth wall and the new curvature is negative wherever active. On opposite sides of an inflection the transverse bending can have opposite signs.

## Desingularizing the two equations

Use coordinate entries $d,m,c$ of the second form in the order $ss,sv,vv$. Put
$$
 \tau=\lambda v^2/2,\qquad
 d=\alpha D,\quad m=\lambda v\alpha^2 a U,\quad
 c=\lambda^2 v^2\alpha^3 a^2 H,\qquad
 H=\frac{U^2-J}{D},\qquad J=1+\alpha^4 a^2\tau^2/3 .
$$
Then $dc-m^2=-JJ_{vv}$ identically. The Codazzi equations are
$$
 d_v=m_s-\frac{J_s}{J}m+\frac{J_v}{J}d+JJ_v c,\qquad
 m_v=c_s-\frac{J_v}{J}m .
$$
They follow, including at zeros, from the regular spatial system
$$
 \begin{aligned}
 D_\tau={}&\alpha a U_s+
   (2\alpha'a+\alpha a'-\alpha a J_s/J)U
       +(J_\tau/J)D+2\lambda\tau\alpha^2 a^2 JJ_\tau H,\\
 U_\tau+\frac{U}{2\tau}={}&
        \alpha a H_s+(3\alpha'a+2\alpha a')H-(J_\tau/J)U,\\
         D(s,0)={}&\rho_t(s),\qquad U(s,0)=0 .                              \tag{3}
 \end{aligned}
$$
The subscript $\tau$ means the scaled transverse time, unrelated to the pose $t$. In particular there is no derivative of the pose in (3). Extend coefficients and positive $\rho_t$ smoothly from a neighborhood of the support to a compact circle for this calculation, keeping $a$ zero away from the neighborhood if needed. One may use a cutoff of $\log\rho_t$ in making this extension. Outside the region where (1) is used, take the original product.

## Smooth solutions even at zero transverse time

Here are details of existence on a uniform small interval $0\le\tau\le\tau_0$ for $0\le\lambda\le1$. The principal matrix on the right of (3) and a symmetrizer are
$$
   A=\alpha a\begin{pmatrix}0&1\\ L&2U/D\end{pmatrix},
      \qquad {\cal S}=\begin{pmatrix}L&0\\0&1\end{pmatrix},
      \qquad L=(J-U^2)/D^2 .
$$
For $D$ close to the compact initial range and $|U|<1/2$ the symmetrizer is uniformly positive and smooth even where $A$ vanishes. The singular term on the left is dissipative.

Start at $\tau=\epsilon>0$ with the same initial data. For spatial derivative order $j$, take the inner product of the differentiated equation with $\mathcal S\partial_s^j(D,U)$, integrate in $s$ and sum for $0\le j\le m$. The leading spatial derivatives integrate by parts by symmetry. The terms involving the singular coefficient contribute
$$
                    \sum_{j=0}^m\frac{1}{2\tau}\|\partial_s^j U\|_2^2
$$
on the left with no commutators. In differentiating the symmetrizer the only apparently unbounded term is from $U_\tau$ in $L_\tau$. While the spatial $H^4$ norm is bounded by a fixed constant the nonsingular right side $F$ of the second equation is bounded in $H^3$. Thus
$$
               U(\tau)=\tau^{-1/2}\int_\epsilon^\tau z^{1/2}F(z)\,dz,
               \qquad \|U(\tau)\|_{H^3}\le C\tau ,
$$
so $L_\tau$ is bounded as well.

For $m=4$ the remaining terms in the energy derivative are bounded by a constant depending only on this norm bound, the compact range and the coefficient bounds. This follows by the product rule and the one-dimensional $H^1$ bound on the sup norm, putting a highest derivative in $L^2$. Choose the norm bound larger than twice the initial norm after accounting for the uniform upper and lower bounds on $\mathcal S$. The energy estimate and the bounds on $D_\tau,U_\tau$ in $H^3$ keep both the norm and the compact range inside these bounds up to a common $\tau_0>0$. Higher orders extend to the same time. For $m\ge5$, assuming a bound at order $m-1$, all commutators are bounded in $L^2$ by $C_m(1+\|(D,U)\|_{H^m})$. Indeed terms with a derivative of order at least $m-1$ put it in $L^2$ and all remaining derivatives in $L^\infty$, and the other terms use just the previous order. The energy inequality at order $m$ is linear in that energy plus one. Applying the integral formula at each higher order gives a uniform bound on the first time derivative in every finite spatial norm.

For a direct regular-system construction freeze the spatial matrix and nonsingular lower terms on the preceding iterate, retaining the diagonal damping on the left, starting with the time-independent initial data. Solve the linear equations by diagonalizing the smooth matrix inside the factor $\alpha a$ in $A$, which has distinct eigenvalues for $L>0$, and integrating the scalar transports with their linear lower terms. This diagonalization stays smooth at the zeros of the factor. The preceding energy estimates with one factor in each commutator from the preceding iterate give a uniform local $H^4$ bound on a sufficiently short interval. The integral formula above bounds the time derivative for the frozen symmetrizer as well. Differences have sources bounded in $L^2$ by a constant times the previous $L^2$ difference using the uniform first spatial derivative bound. Integration gives contraction on a short interval. Interpolation gives convergence with fewer derivatives and the same construction at higher order gives smooth solutions. The energy estimates provide continuation as long as the low norm and range stay within their bounds.

Let $\epsilon$ decrease to zero. The uniform spatial estimates and bounds on first time derivatives give subsequential convergence in every finite spatial norm continuously down to the prescribed initial values, extending by the initial data on $[0,\epsilon]$. For the limiting solution
$$
          U(\tau)/\tau=\int_0^1 z^{1/2}F(z\tau)\,dz .
$$
This formula and the two equations first give continuous first derivatives in $\tau$ and then continuous derivatives of every order by induction. The $L^2$ difference estimate with the same nonnegative damping proves uniqueness and continuous dependence, first at low order and then by interpolation. The compact family of data in (1) and $0\le\lambda\le1$ have the claimed common interval. In particular $U=O(\tau)$ and $D=\rho_t+O(\tau^2)$ with all finite spatial derivatives.

## Recovering the physical strip

Choose $\lambda$ with $\lambda V^2/2<\tau_0$. Integrate the frame from the bottom, with $T=\gamma'_t$ and $E=Z$ there, using
$$
 X_v=E,\qquad T_v=(m/J)N,\qquad E_v=c N,\qquad
                N_v=-(m/J)T-c E .
$$
The longitudinal frame equations and $X_s=JT$ hold at the bottom and propagate by Codazzi and Gauss. In detail the frame connection is flat, so the discrepancy of the longitudinal frame equation solves a homogeneous linear ODE in $v$ with zero bottom data. Equality of mixed position derivatives then gives the position equation. For a circle, periodicity holds by uniqueness of each transverse initial value problem. There is no closing rotation or translation to be corrected.

At $v=0$, $m=c=0$, $J=1$, $J_v=0$, and $d=k_t$. These give the two-jet of the product. Where $\alpha=0$ the full second form vanishes and the transverse curves are straight. Where $a=0$ the transverse frame is constant, and $D$ is independent of $\tau$ there by (3) since $a'=0$. For fixed $V$ we have $m=O(\lambda^2 v^3)$, $c=O(\lambda^2 v^2)$ and $J-1,\ d-k_t=O(\lambda^2 v^4)$ on the active neighborhood. These estimates give convergence to the claimed product in $C^2$. Compact tangent projection charts give openness of embedding for compact products. If this strip is part of a closed surface with a strict reach margin and one extends the modification by a small $C^2$ interpolation on a further product collar, strict reach persists up to an arbitrarily small loss. Use the two-sided chord tests off the diagonal and local principal curvature bounds near it. Such an interpolation gives no metric assertion beyond the exact strip.

## The two material clocks in the reverse and forward bend

Here is one application, giving exact metric shoulders on a wall with large changes in bend angles. Write $\theta$ for the tangent angle with $T' = k N$ and $N'=-kT$, and compare the opposite side $\gamma+2N$ with material clock $\ell=s-2\theta(s)$, normalizing $\theta(0)=0$. Take successive intervals of lengths
$$
           .06,\quad .155,\quad 2.365,\quad 3.05\pi,\quad 3.50 .
$$
The first and last are straight. On the middle three use respective total turns
$$
        .05,\qquad -2.15+(\pi-1.5)t,\qquad \pi-(\pi-1.5)t,\qquad 0\le t\le1.
$$
Use smooth nonnegative profiles, one on each interval, of integral one and compactly supported inside it, with suprema at most $1.005$ times the reciprocal lengths. For instance take smooth tapers supported off the endpoints, equal to one on a central fraction $.997$ and then normalize. The adjustable turns retain their strict signs at every pose. The middle-side curvature has form (1) on the entire length. Take $\alpha$ equal to the signed sum of the three profiles with fixed signs $+,-,+$, and $\rho_t$ equal on each support to the corresponding absolute turn, smoothly interpolated through the stationary gaps. One may take $a=1$ on all three supports. Every nonstraight portion now has a full exact saddle shoulder and all intervening straight seats stay exactly straight. The result uses the actual range down to $(2.15-\pi+1.5)/2.365$ in absolute average signed curvature of the reverse bend. There is no small-angle hypothesis.

The opposite wall has positive speed $1-2k$ in $s$, since
$$
            k\le1.005\max(.05/.155,1/3.05)<.330 .
$$
Its total length in $\ell$ is independent of pose. Its signed curvature in the same traversal and frame convention is $k/(1-2k)$ at $s=s_t(\ell)$. With the indicated total turns the two junctions of the reverse interval in this clock are
$$
              .115,\qquad
          \ell_*(t)=6.78-2(\pi-1.5)t .
$$
The latter ranges from $9.78-2\pi$ to $6.78$. On any compact subset of a common strict-sign open interval, for example inside a common plateau of the reverse bend before $9.78-2\pi$, or a common forward plateau after $6.78$, take $\alpha$ constant with the appropriate sign and apply the cutoff version of (2). The strict lower bound required in (1) holds there by compactness. One can apply it simultaneously on finitely many disjoint subintervals. Thus there are genuine common-metric nonflat shoulders on both material clocks with the original full straight seats and end positions. This assertion concerns the two walls and their respective continuations. It does not assert a metric on a cap between them, an unchanged full initial closing path or a motion filling the whole moving-sign interval on the opposite wall.
