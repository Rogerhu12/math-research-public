# R2503. A local joint metric right inverse at a finite multiple crossing of real material characteristics

Consider a finite family of smooth immersed patches in two common material coordinates, with signed second forms $B_i$. Let $p_i(x,\xi)=|\xi|B_i(J\xi/|\xi|,J\xi/|\xi|)$ as in the neighboring R940. At a chosen material point suppose that whenever at least two $p_i$ vanish at a single nonzero covector, each of their roots in projective covector space is simple and their Poisson brackets are pairwise nonzero. No bound of two on the number vanishing is required.

**Theorem.** After shrinking the patch, the joint linear operator
$$
  (V_i,w_i,h)\longmapsto {\cal L}_{V_i}g_i+2w_i B_i-h
$$
has a local right inverse with the R940 estimate
$$
 \sum_i(\|V_i\|_{H^{s+1/2}}+\|w_i\|_{H^{s-1/2}})+\|h\|_{H^{s-1/2}}
 \le C_s\sum_i\|f_i\|_{H^s}
$$
for nonnegative half-integer $s$, using compactly cut off data on a larger patch. The constants may depend on the family, including its cardinality and its slope separations. If one of these rows is a chosen physical initial surface, assigning zero error to it imposes $h=\delta g_{F_0}$ while letting that initial surface vary.

**Reduction to real transport fields.** R940's homogeneous row and column changes eliminate the two tangential pivots per surface and the exceptional set's complementary rows by their elliptic normal columns. Keep all exceptional adjoint scalars $u_i$. Their remaining controls are $p_i(x,D)u_i$ and the elliptic common column $\Lambda\sum_i u_i$. Smooth changes of degree zero, quantization and cutoffs contribute bounded order-zero errors. Where only one row vanishes the common column supplies its full pivot. At a multiple zero orient coordinates $(x,y)$ so the common covector is proportional to $dy$. Each simple real homogeneous root branch factors on a cone as
$$
 p_i=e_i(x,y,\xi)(\xi_x+a_i(x,y)\xi_y),\qquad e_i\ne0 .
$$
This follows either by the implicit function theorem on $\xi_x/\xi_y$ or by factoring the quadratic second form. All $a_i(0,0)=0$. The bracket at that point, divided by its elliptic factors and by $\xi_y$, is $\partial_x(a_j-a_i)$, up to sign. On a smaller rectangle these derivatives have fixed signs and magnitudes at least $d_{ij}>0$. It suffices to prove a half-order estimate for $V_i=\partial_x+a_i\partial_y$. The adjoint's extra divergence term is order zero.

**One-dimensional phases.** Freeze $y=y_0$ in the coefficients, Fourier transform $y$ with frequency $\eta$, and gauge each amplitude by $e^{i\eta\int^x a_i(s,y_0)ds}$. On any $x$-interval of length $L/\sqrt{|\eta|}$, Poincaré controls the deviation from its gauged mean by $L/(\pi\sqrt{|\eta|})$ times its transport norm. For two distinct phases the integral of their relative exponential has absolute value at most $4\sqrt{2/(|\eta|d_{ij})}$, independently of the interval's location. Indeed split at $|\phi'|\le A$ for the difference phase $\phi$. This set has length at most $2A/(|\eta|d_{ij})$ and the two monotonic tails cost at most $4/A$ by integration by parts. Optimize in $A$. Thus the normalized Gram of the gauged constants has diagonal one and off-diagonals at most $4\sqrt2/(L\sqrt{d_{ij}})$. Choose $L$ so all row sums of the off-diagonal bounds are less than $1-g$ for some $g>0$. The mean coefficient vector is bounded by the norm of the sum and the square-summed deviation, exactly as in R2475. Summing the intervals and integrating in $\eta$ yields, for a $y$-band $|\eta|\asymp\lambda$,
$$
 \sqrt\lambda\|u\|_{L^2(\ell^2)}
 \le C\left(\|(V_{i,y_0}u_i)_i\|_{L^2(\ell^2)}
                  +\sqrt\lambda\|\sum_i u_i\|_2\right).
$$
The constant is independent of the frozen $y_0$. To use full intervals for compactly supported test functions one may extend the frozen speeds outside the $x$-rectangle linearly with their boundary slopes. Pairwise derivative separation persists on the extended line.

**Unfreezing the second spatial variable.** Take real Schwartz $\chi$ with smooth Fourier support strictly inside $(-\pi,\pi)$, normalized so $\sum_{k\in\mathbb Z}\chi(v-k)^2=1$; Poisson summation gives constant periodization of the square. Both $\sum|\chi'(v-k)|^2$ and $\sum|(v-k)\chi(v-k)|^2$ are bounded. Set $h=\epsilon/\sqrt\lambda$, $y_k=kh$, $\chi_k(y)=\chi((y-y_k)/h)$. Multiplication by $\chi_k$ enlarges a $y$-frequency band by at most $\pi/h$, so for fixed $\epsilon$ and large $\lambda$ it stays in a comparable band. Extend the projective speeds in $y$ by composing with a smooth map into the rectangle equal to the identity on the test region and constant outside a slightly larger interval. Their $y$ Lipschitz bounds and pairwise $x$ slope separation are then uniform, and $|a_i|\le a_*$ on the $x$-support. Apply the frozen estimate to $\chi_k u_i$, using $y_k$ for each $k$. In square-summed $L^2$, the coefficient-freezing error and the cutoff derivative have respective bounds
$$
 C h\|\partial_y u\|_2\le C\epsilon\sqrt\lambda\|u\|_2,\qquad
 C a_* h^{-1}\|u\|_2=C(a_*/\epsilon)\sqrt\lambda\|u\|_2 .
$$
First choose $\epsilon$ small, then shrink the physical rectangle so $a_*$ is small enough to absorb the two terms. The derivative separation constants can be fixed beforehand. The common term remains $\chi_k\sum_i u_i$, so its squared sum has no localization loss.

Apply this band estimate to the $y$ Littlewood–Paley pieces. The finitely many small bands cost $C\|u\|_2$. For completeness the required square-summed commutator $([\Delta_\lambda,a]\partial_yu)_\lambda$ has $L^2$ norm at most $C\|u\|_2$. At each $x$ subtract the constant exterior value of $a$. For dyadic multipliers $\delta_\lambda$, the $\ell^2_\lambda$ norm of $\zeta[\delta_\lambda(\zeta+b)-\delta_\lambda(\zeta)]$ is at most $C|b|$, by the derivative bound for $|b|\le|\zeta|/2$ and finite overlap otherwise. Minkowski and Plancherel give the claim from the uniform $L^1$ norm of $|b|\widehat a(b)$. We obtain the desired $H_y^{1/2}$ bound. On the chosen cone it controls the full $H^{1/2}$ norm. Equivalently, $\partial_xu_i=V_i u_i-a_i\partial_yu_i$ is controlled in $L_x^2 H_y^{-1/2}$. The elementary Fourier inequality $|\xi_x|\le(\langle\xi_y\rangle+\xi_x^2/\langle\xi_y\rangle)/2$ gives the isotropic estimate. Thus, modulo order zero, the full adjoint gains half a derivative. A finite conic cover gives the local estimate on all covectors under the theorem's hypotheses. The auxiliary exterior columns, compactness kernel removal, coercive weak solve and scalar multiplier regularity bootstrap of R940 now apply unchanged.

**Application of the estimate at the R2483 triple ray.** The actual three clocks have pairwise normalized slope gaps exceeding .26402, 47.06 and 47.32 in the coordinates with the common material direction as $x$. For their constant transverse model, $L=24$ gives every average Gram, at any translated interval, least eigenvalue $>1/2$. In the one-frequency model the respective coefficients of the square-summed transports and the scaled common sum can be taken $24(1+\sqrt6)/\pi<27$ and $\sqrt2<1.415$. By strictness and smoothness in the native radial cell the microlocal half-order estimate holds on an open material/covector neighborhood of this actual triple ray. The displayed numerical constants are for the normalized one-frequency model. They do not include the elliptic row factors, cutoffs or Sobolev bootstrap. Results for an entire cotangent circle additionally require checking its other directions. None of the local finite-pose conclusions give uniform constants as a clock mesh tends to continuous time.

[R940's pivot, kernel removal and regularity proof](https://github.com/Rogerhu12/math-research-public/blob/8deb0e2a4b2f00b73c3303cf126debb27101e5a0/topics/visible-flex-new-mechanism/results/R940-a-local-half-derivative-right-inverse-at-the-actual-crossing-waist-directions.md) · [Directed actual R2483 slope certificate and three isolated clocks](https://github.com/Rogerhu12/math-research-public/actions/runs/48943809368).
