# R2250. Signed physical metric correction on a closed saddle annulus

**Theorem.** Let $P_t$ be a movie of immersions of a closed surface, continuous in spatial $C^2$. Suppose it has a fixed separating annulus with smooth material coordinates $(s,\theta)\in[0,1]\times\mathbb R/(2\pi\mathbb Z)$, with uniformly Lipschitz second derivatives there. Let $B$ denote the moving second form. Assume throughout the annulus
$$
 \det B<0,\qquad ds(v)\,d(e\cdot P)(v)>0
 \quad\text{on both nonzero null lines of }B ,
$$
where $e=e_t$ is a spatially constant continuous unit vector. For instance one can use height for $s$, up to increasing rescaling, if the horizontal circles are nowhere asymptotic. Let $H_t$ be any continuous family of uniformly spatially Lipschitz symmetric tensors supported in a fixed compact subannulus of the interior. There is **no sign condition** on $H_t$. Let $0\le \tau(t)\le1$ be continuous with $\tau(0)=0$.

For every $\rho>0$ and all sufficiently small $\epsilon>0$ there are actual positions $Y_t$, continuous in spatial $C^2$, with
$$
 \|G(Y)-G(P)-\epsilon\tau^2 H\|_\infty\le C_\rho\epsilon^{5/4},
 \qquad
 \|Y-P\|_{C^0}\le C_\rho\epsilon,\quad
 \|Y-P\|_{C^1}\le C_\rho\sqrt\epsilon,\quad
 \|Y-P\|_{C^2}<\rho.
$$
All estimates hold on the full movie in fixed material norms. At every zero of $\tau$ the map is unchanged. On the two sides, including collars, the changes are spatially constant translations, one of them zero. For smooth data with bounded spatial derivatives through order five the metric remainder is $O_\rho(\epsilon^{3/2})$. The construction uses exactly two circle-valued phases and one common integer frequency, without an angular seam.

### Removing the sign restriction by a translation

Choose a smooth nonnegative cutoff $a(s)$ supported in the interior and one near the given support. Put $\chi(s)=\int_0^s a(r)^2\,dr$ and extend by its two constant values. Set
$$
 U=-L\chi e,\quad D=H+2L\,ds\odot d(e\cdot P),
 \qquad H=J_P(U)+a^2 D ,
$$
where $J_P(U)=2\operatorname{sym}(dP^T dU)$ and $\odot$ averages the two orders. The transversality is strict on the compact unit null directions, so a fixed $L$ makes $D$ strictly positive on both throughout. On the two complementary sides $J_P(U)=0$ exactly.

In a null basis $B$ has only mixed entry $b\ne0$. Set $f=-D_{12}/(2b)$. Then $D+2fB$ is diagonal with positive entries. The term $f n$ for the unit normal $n$ has $J_P(f n)=-2f B$. The two positive diagonal entries can therefore be supplied by R2238. This argument depends only on the signs of the two null evaluations even if $\det D<0$.

### Global phases and regularity

First let $h=1/N$ for a large positive integer $N$, and write $\delta=\sqrt h$. Smooth $B,D$ spatially at scale $\delta$, using bounded Lipschitz extension at the ends and periodic convolution in angle. Denote the results by $B_0,D_0$. They differ from the originals by $O(\delta)$, their first derivatives are bounded, and derivatives of orders two and three are $O(\delta^{-1})$ and $O(\delta^{-2})$. Strict signs persist. The null fields of $B_0$ have the form $\partial_s+\lambda_\pm\partial_\theta$ with separated, bounded real slopes. Indeed $B_0(\partial_\theta,\partial_\theta)$ stays away from zero. The same derivative estimates hold for the ordered slopes.

For each field assign to a point the angle at which its integral curve meets $s=0$. Write the resulting circle maps as $u,v$. Their lifts increase by $2\pi$ under one turn. Their angular derivatives are exponentials of signed integrals of $\partial_\theta\lambda_\pm$ along the curves, hence bounded above and away from zero. Since $u_s=-\lambda_+u_\theta$ and $v_s=-\lambda_-v_\theta$, $(du,dv)$ is a uniformly invertible coframe. Its derivatives of orders one and two are $O(\delta^{-1})$ and $O(\delta^{-2})$. To see this, differentiate the scalar flow equation two and three times in its starting angle. The inhomogeneous terms involve respectively $\lambda_{\theta\theta}$ times bounded factors, then $\lambda_{\theta\theta\theta}$ times bounded factors and $\lambda_{\theta\theta}$ times the second flow derivative. Integrate the linear equations with bounded first-order coefficient, invert in angle, and use the transport equations for the remaining derivatives.

All the following coordinate formulas are local in $(u,v)$ but depend only on this coframe and the periodic arguments $(Nu,Nv)$. Injectivity of the phase pair is unnecessary. Compute $b,f$ as above with $B_0,D_0$ in the phase coframe and write
$$
 D_0+2f B_0=p\,du^2+q\,dv^2 .
$$
Here $p,q$ are bounded above and below by positive constants, and $|b|$ is bounded below. All three and $f$ have slow derivatives of orders $j=1,2$ bounded by $C\delta^{-j}$.

### Real positions and error orders

Take $N=\lfloor c/\sqrt\epsilon\rfloor$ with $c>0$ small and fixed, and put $k=\sqrt\epsilon/h\le c$. In [R2238](R2238-two-interacting-asymptotic-waves-with-a-pointwise-gram-identity.md) use the amplitudes
$$
 A=k\tau a\sqrt p,\qquad D_{\rm wave}=k\tau a\sqrt q .
$$
The inverse denominator is uniformly separated from zero by taking $c$ small. Denote the cell functions there by $W,Z_i$. Smooth $n$ and the two material dual tangents of $P$ in the original annular coordinates at scale $h$ with an even kernel on the support. They are $C^{1,1}$, so the value errors are $O(h^2)$, first derivative errors $O(h)$ and second derivatives bounded. Call the smoothed normal $n_h$ and multiply the smoothed dual tangents by the components of $du,dv$ to obtain $T_h^1,T_h^2$ (approximating $dP((du)^\sharp),dP((dv)^\sharp)$). Use
$$
 Y=P+\epsilon\tau^2 U+h^2(W+k^2\tau^2a^2 f)n_h+h^3\sum_i Z_i T_h^i.
$$
All cell terms vanish in the collars. These are $C^2$ spatial maps continuous in time by continuous dependence of the smoothed data, flows and inverse cell. Each fast derivative through order two is $O(c)$ for the cell functions; taking $j$ slow derivatives as well costs at most $C\delta^{-j}$ for the required orders by the uniform inverse denominator.

For clarity, put $M=W+k^2\tau^2a^2f$. The first derivative equals
$$
 dP+h\,d_fW\, n+\epsilon\tau^2 dU
 +h^2(M\,dn+\sum_i d_f Z_i\,T^i)
 +h^2 d_s M\, n+O(h^3/\delta).
$$
Here $d_f$ uses the unscaled phase coframe and $d_s$ holds the fast arguments fixed. The true $n,T^i$ can be used in this expansion by the preceding smoothing errors. The term with $d_s M$ is normal and contributes only $O(h^3/\delta)$ to the metric. By the pointwise cell identity, replacing $B$ by $B_0$ at cost $O(h^2\delta)$, the remaining increment is
$$
 \epsilon\tau^2[J_P(U)+a^2(p\,du^2+q\,dv^2-2fB_0)]
 =\epsilon\tau^2[J_P(U)+a^2 D_0].
$$
Replacing $D_0$ by $D$ costs $O(\epsilon\delta)$. This proves the asserted metric bound. Directly differentiating the position twice gives a leading fast Hessian of $W$ times $n_h$ of norm at most $C c$ with constant independent of $c$ for small $c$. The other terms are $O(h/\delta+h^2/\delta^2)$ or smaller. Choose $c$ and then $\epsilon$ for the required $C^2$ cost. The lower order position bounds follow from the same formula. With smooth data use the actual fields without smoothing and all slow derivatives are bounded, giving the improved order.

In particular an entire signed residual supported in such a band admits uniform superlinear correction with arbitrarily small fixed curvature cost. This is a local-in-size result. It does not locate such an annulus on R2151 or control the constants at its measured error scale. The residual outside the band is unchanged, and a new step cannot assume uniform Lipschitz bounds on the new second jets.
