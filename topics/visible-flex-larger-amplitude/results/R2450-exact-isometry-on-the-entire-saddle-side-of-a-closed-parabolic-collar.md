# R2450. Exact isometry on the entire saddle side of a closed parabolic collar

**An exact band, including all seams and null contacts.** In [R2446](R2446-a-two-sided-isometric-neighborhood-of-every-null-tangency-and-exponentially-small-regular-joins.md) suppose in addition that the target curvature crosses simply and $n>0$ is the negative side. Then on some **whole closed one-sided annulus** $0\le n\le b$ with $b>0$ the metric can be made exactly $G$. The same smooth physical position on the other side still has the R2446 bounds. The condition on curvature is $K_G=-n a(s,n)$ with $a>0$ smooth, unrelated to the order of the tangencies. It suffices to have this condition near the regular joins to eliminate their positive-$n$ wedges. We give the smooth Cauchy argument there, so no analytic assumption on the transition functions is involved.

### A regular-arc Cauchy problem with a dissipative singularity

In target Fermi coordinates $G=A^2ds^2+dn^2$, write $P=A^{-1}\partial_s$, $u=A_n/A$. Let the initial second form satisfy Gauss and $E\ne0$ on a compact arc, with the frame components ordered tangent then transverse. Start from the Codazzi equations of R2446. Put
$$
 h=M/E,\qquad v=1/E,\qquad L=h^2 E+K_G v .
$$
Direct substitution gives
$$
 h_n=hPh+K_G vPv+v^2PK_G-u h(1+h^2+K_G v^2),\qquad
 v_n=hPv-vPh-u v(h^2-1+K_G v^2).
$$
For $n>0$ use $\lambda=\sqrt{na}$ and $w=\lambda v$. Put $d=P\log a/2$, $f=\partial_n\log a/2$. The equations for $U=(h,w)^T$ are
$$
 U_n=\begin{pmatrix}h&-w\\-w&h\end{pmatrix} PU+
 B(U)+\binom{0}{w/(2n)},\qquad
 B=\binom{-w^2d-u h(1+h^2-w^2)}
 {w(f-hd-u(h^2-1-w^2))}.
$$
The principal matrix $S(U)$ is symmetric. Now set $\tau=\sqrt n$, $U_0=(h_0,0)^T$, $U=U_0+\tau V$. The apparent growth term cancels exactly in the second component. With coefficients evaluated at $n=\tau^2$,
$$
 V_\tau+\tau^{-1}\Pi V=2\tau A^{-1}S(U)\partial_s V+F(s,\tau,V),
 \qquad F=2S(U)PU_0+2B(U),\quad
 \Pi=\operatorname{diag}(1,0).
$$
Here $V(0)=(0,\sqrt{a(s,0)}\,v_0)^T$. All coefficients on the right are smooth through $\tau=0$. The sole singular coefficient is a constant positive semidefinite matrix on the left.

### Existence, uniqueness and smoothness up to zero

For a local proof extend data and coefficients smoothly to a periodic interval beyond the arc, preserving positivity of $A,a$. In this auxiliary Cauchy problem one can extend the scalar coefficients independently, as only the portion on the original arc is used. Start at $\tau=\epsilon>0$ with $V(0)$ as data. The ordinary smooth symmetric hyperbolic problem has a solution on a common interval $[\epsilon,T]$ for all small $\epsilon$.

Here are details of the uniform estimates. Apply $\partial_s^j$ for $0\le j\le m$, multiply by $\partial_s^j V$ and integrate. The singular term contributes $+\|\Pi V\|_{H^m}^2/\tau$ on the left and no commutator. Integration by parts on the symmetric principal matrix and the ordinary product estimates in one dimension give, for $m\ge3$,
$$
 \tfrac12\partial_\tau\|V\|_{H^m}^2+\|\Pi V\|_{H^m}^2/\tau
 \le C_m(1+\|V\|_{H^m}^2).
$$
Here $C_m$ uses the smooth coefficient bounds and a bound on $\|V\|_{W^{1,\infty}}$. Indeed the principal commutator is bounded by a constant times $\|\partial_s(2\tau S/A)\|_\infty\|V\|_{H^m}+\|2\tau S/A\|_{H^m}\|V_s\|_\infty$. First take a bootstrap bound in $H^3$ using Sobolev embedding and choose $T$ small, then use the same $T$ for higher orders. This gives continuation independent of the starting point.

Denote the entire right side by $R$. It is uniformly bounded in every fixed spatial norm. The first component satisfies $V_1=\tau^{-1}\int_\epsilon^\tau \sigma R_1(\sigma)\,d\sigma$, so $V_1=O(\tau)$. Similarly $V_2-V_2(0)=O(\tau)$. All first time derivatives are consequently uniformly bounded in every fixed spatial norm. Compactness and a diagonal limit give a solution at zero with the specified data. The difference equation in $L^2$ has the same favorable singular term and bounded lower order coefficients, proving uniqueness. On intervals with boundaries moving inward faster than the bounded characteristic speeds the flux terms also have favorable sign. This proves local uniqueness and independence of the auxiliary extensions.

For the limit use
$$
 V_1/\tau=\int_0^1 y R_1(\tau y)\,dy,\qquad
 V_2=V_2(0)+\int_0^\tau R_2(\sigma)\,d\sigma .
$$
These formulas and the equation successively give all time derivatives, with spatial derivatives available at every step. The Taylor coefficients at zero are unique since $kI+\Pi$ is invertible at every positive integer $k$. The equations are invariant under reflection $\tau\mapsto-\tau$ with $V_1$ odd and $V_2$ even. This follows also from the $h,w$ equations with $h$ even and $w$ odd. The Taylor coefficients thus have this parity. It follows that $h=h_0+\tau V_1$ and $v=V_2/\sqrt a$ are smooth in $n=\tau^2$ up to zero. For this last step expand to arbitrarily high order with remainder before differentiating in $n$. Shrink the interval to keep $v$ away from zero. This solves both Codazzi equations and Gauss with the prescribed trace. All estimates work with uniform smooth bounds on the data. Compactness and uniqueness give continuous dependence in every fixed finite norm.

### Closing the physical surface

Around each regular join of R2446 take a small disjoint arc with $E$ separated from zero. Use the Cauchy construction on a slightly larger arc. Integrate the normal frame and position equations with the original closed curve and frame. The tangential equations propagate by compatibility. On both flanks of the join, outside a smaller arc, the original collar is already exactly isometric for a common small width. Local uniqueness of the Cauchy construction identifies the second forms there and then the actual positions, since the initial frames and positions agree. Choose the width smaller than both the available domain of dependence and that required to keep the original wedge inside the smaller arc. Thus each replacement glues on open overlaps and the whole negative-side annulus is exact.

At $n=0$ the previous position agrees to infinite metric order, so its second form satisfies the same formal recursion in the target metric. With $E\ne0$ all these normal derivatives are determined by the traces, including the position jets by the frame equations. The new side therefore glues smoothly to the unchanged side. On the old tangency neighborhoods no change was necessary. Closeness follows by continuous dependence and equality at the original data. A smooth cutoff farther out retains a positive exact width and global strict open margins. This gives no estimate that the band reaches the center of a particular disk, no positive-side exactness at its regular joins, and no numerical width across low-regularity material knots.
