# Physical area Fourier coefficients constrain approximate isometry of two marked Riemannian tori under every allowed material map

In normalized harmonic charts let the two actual metrics be $h_0 Q_0,h_1 Q_1$ on $\mathbb R^2/\mathbb Z^2$, with both constant flat matrices having determinant one. Thus the common flat area measure $dx$ has total mass one. Write $A_j=\int h_j$ and $\rho_j=h_j/A_j$. Suppose a registration of marking $M\in GL(2,\mathbb Z)$ makes both endpoint forms lie between $(1-\epsilon)g$ and $(1+\epsilon)g$ for one positive definite metric $g$, where $0\le\epsilon<1$. A continuous deformation with the same original marking uses $M=I$.

Set $K=(1+\epsilon)/(1-\epsilon)$, $B=Q_1^{1/2}M Q_0^{-1/2}$ and
$$
 \Delta=K+K^{-1}-\lVert B\rVert_F^2.
$$
Necessarily $\Delta\ge0$ and $A_1/A_0\in[1/K,K]$. Moreover there is **one translation** $a$ such that each dual lattice vector $k$ satisfies
$$
 \left|\widehat{\rho_1}(k)-e^{2\pi i k(a)}\widehat{\rho_0}(M^\mathsf{T}k)\right|
 \le 2\epsilon + 2\pi |k|_1 C_{P,0}\|\rho_0\|_2\sqrt{\Delta}.
$$
Here $\widehat\rho(k)=\int e^{2\pi i k\cdot x}\rho(x)\,dx$, $|k|_j^2=k^\mathsf T Q_j^{-1}k$, and $C_{P,0}=1/(2\pi\min_{k\ne0}|k|_0)$ is explicit. The absolute difference between Fourier magnitudes is a weaker necessary bound which requires no translation search. Using several complex modes preserves phase information because all must use the same $a$.

Lift the material map to $\phi(x)=Mx+w(x)$ with periodic $w$, and take $a=\int w$. Its normalized derivative $C=Q_1^{1/2}D\phi Q_0^{-1/2}$ has average $B$. The two singular values of $C$ have ratio at most $K$, since the conformal factors cancel in the condition number of the full Loewner comparison. Degree $\pm1$ gives $\int|\det C|=1$. Therefore
$$
 E^2:=\int\lVert Q_1^{1/2}Dw Q_0^{-1/2}\rVert_F^2
       =\int\lVert C\rVert_F^2-\lVert B\rVert_F^2\le\Delta .
$$
In the source flat geometry, Fourier Poincaré gives $\|w-a\|_{L^2(Q_1)}\le C_{P,0}E$, with values measured in the target flat norm. If $A=A_1/A_0$, the density ratio of $\phi^*(\rho_1\,dx)$ to $\rho_0\,dx$ lies in $[1/(KA),K/A]$. For probability measures with density ratio in $[l,U]$, the total variation is at most $(U-1)(1-l)/(U-l)$, by the chord bound on the convex function $(x-1)_+$. Substitution gives
$$
 \operatorname{TV}\le\frac{(K-A)(A-1/K)}{A(K-1/K)}\le\frac{K-1}{K+1}=\epsilon .
$$
The middle maximum is at $A=1$; at $K=1$ the densities already agree by pointwise comparison. It follows that the Fourier coefficients of $\phi_*(\rho_0\,dx)$ and $\rho_1\,dx$ differ by at most $2\epsilon$. Transport by $\phi$ instead of by $Mx+a$ changes the $k$th coefficient by at most $2\pi |k|_1\int|w-a|_{Q_1}\rho_0$, proving the estimate.

A density-independent version is sometimes easier to certify. Choose $0<2\delta<R_0$ and $2R_0$ below the injectivity radius of the source flat torus. Then
$$
 \|w-a\|_{\infty,Q_1}\le 2\delta\,\|B\|_{\rm op}+
 \sqrt{\Delta}\left[\frac{C_{P,0}}{\sqrt{3\pi}R_0}
 +\sqrt{\frac{\log(2R_0/\delta)}{2\pi}}
 +\sqrt{\frac{2\pi}{\log2}}\right]=:U_* .
$$
The preceding Fourier bound can consequently use $2\epsilon+2\pi |k|_1U_*$. In source flat orthonormal coordinates fix a center $x$ and let $m(r)$ be the circular mean of $w$. Jensen and the $L^2$ estimate on an annulus of area $3\pi R_0^2$ give $R\in[R_0,2R_0]$ with $|m(R)-a|_{Q_1}\le C_{P,0}E/(\sqrt{3\pi}R_0)$. Cauchy–Schwarz along radial lines in polar measure gives $|m(R)-m(r)|_{Q_1}\le E\sqrt{\log(R/r)/(2\pi)}$. For some $r\in[\delta,2\delta]$, $\int_0^{2\pi}|\partial_\theta w|_{Q_1}^2d\theta\le E^2/\log2$ by the angular part of that polar energy. On this whole circle $|w-m(r)|_{Q_1}\le E\sqrt{2\pi/\log2}$. The lifted homeomorphism takes the center inside the image of the circle and hence inside its convex hull. Every boundary image lies within $r\|B\|_{\rm op}+E\sqrt{2\pi/\log2}$ of $Mx+m(r)$, proving the uniform assertion. The proof applies to smooth material identifications; almost every circular trace suffices for quasiconformal homeomorphisms.

When $Q_0=Q_1$ and $M=I$, $\Delta=(K-1)^2/K$. For $\epsilon=0$, the relative flat harmonic identification is affine, with $B$ orthogonal, and normalized area densities agree after that same affine map. For numerical use the coefficient is $A_j^{-1}\int e^{2\pi i k\cdot H_j(p)}dA_j(p)$ directly at the true surface quadrature points, where $H_j$ is the marked harmonic map. A finite-element estimate of a coefficient is diagnostic until its harmonic-coordinate and integration errors are controlled. These tests concern the intrinsic metric and require no unsupported implication from a zeroth-order Gram tolerance to curvature closeness.

The same uniform estimate retains the material-displacement condition. Let $\mathcal A$ be any outer enclosure of the translations satisfying the preceding complex coefficient inequalities. For continuous terminal embedding $F_1$ in flat coordinates, let $\omega_{F_1}(d)=\sup\{|F_1(x)-F_1(y)|:\operatorname{dist}_{Q_1}(x,y)\le d\}$. Then the displacement of every admissible registration obeys
$$
 \delta_{\rm mat}(F_0,F_1\circ\phi)\le
 \sup_{a\in\mathcal A}\ \inf_{T\in E(3)}\ \sup_x
 |F_0(x)-T F_1(Mx+a)|+\omega_{F_1}(U_*).
$$
For each allowed $\phi$, use its actual $a$, the uniform flat error, and the fact that each $T$ is a Euclidean isometry. A bound $\sup\sqrt{h_1}$ gives $\omega_{F_1}(d)\le d\sup\sqrt{h_1}$ when available. Thus a putative large material shift in a near-isometric candidate must also be compatible with the phases of the true density coefficients. This is a conditional upper-bound method, with genuine surface and Fourier enclosures required for a numerical exclusion.

A variational error bound allows a finite set of modes to be certified without a pointwise harmonic-map error estimate. On one true torus, let $\widetilde H$ be any registered trial chart with both correct periods, and let $E_h$ be its true $2\times2$ Dirichlet energy matrix (unnormalized surface integral). Let $E$ be the energy matrix of the exact harmonic chart $H$. The harmonic variational identity gives
$$
 E_h-E=\int d(\widetilde H-H)\,d(\widetilde H-H)^\mathsf T\,dA\succeq0
$$
with the differentials contracted by the inverse metric. The two-dimensional Hodge identity gives $\det E=1$, so inversion followed by conjugation by the quarter-turn gives $E\succeq E_h/\det E_h$. If $\lambda_1>0$ is any proved lower bound for the first positive Laplace eigenvalue, there is a common chart-origin translation $v=A^{-1}\int(\widetilde H-H)dA$ such that for every $k$,
$$
 \left| A^{-1}\int e^{2\pi i k\cdot \widetilde H}dA
       -e^{2\pi i k\cdot v}\widehat\rho(k)\right|
 \le 2\pi\sqrt{\frac{(1-1/\det E_h)\,k^\mathsf T E_h k}{A\lambda_1}}.
$$
This follows by the surface Poincaré inequality on $k\cdot(\widetilde H-H-v)$ and the Lipschitz bound for the complex exponential. No injectivity of the trial chart is needed for this observable. One can certify $\lambda_1$ in any normalized flat material coordinates of volume one: if the native conductivity is bounded below by $cI$ in flat orthonormal coordinates and the area density above by $m$, then $\lambda_1\ge c/(m C_P^2)$ by testing the surface variance against the flat mean. Validated physical integrals for the trial energy, area and Fourier test can now be propagated separately. Unvalidated quadrature values are not substituted for such bounds.

For the radius-$1.003$, $B=2.148$ two-cylinder example, a conservative prior bound is $\lambda_1>.007$. Use source coordinates normalized actual spine arclength and original meridian arclength, so the raw unsheared derivatives have orthogonal speeds $S_{\rm ins}(1+kx)$ and $L$. Here $14<S_{\rm ins}<14.5$, $19<L<19.1$, $|k|\le1/B$, $|x|<1.104$. The old principal curvatures have magnitudes bounded by $\max(1/1.012,(1/B)/(1-1.104/B))<1$. For $Y_b=L_\beta(X-Rn)+R\widehat{L_\beta^{-\mathsf T}n}$, let $J$ be the derivative of the normalized dual normal on old tangent vectors. Put $L=L_\beta$ in the next estimates only. We have $\|L-I\|<.048$, $\|L^{-\mathsf T}-I\|<.050$, and $d=|L^{-\mathsf T}n|\in[1/\sqrt{1+.048},1/\sqrt{1-.048}]$. Writing $N=L^{-\mathsf T}n/d$, for unit $v\perp n$ the formula $Jv=(I-NN^\mathsf T)L^{-\mathsf T}v/d$ gives $\|Jv-v\|\le\|L^{-\mathsf T}/d-I\|+|N\cdot v|<.130$. Therefore $\|dY_b-dX\|$ relative to an old physical unit tangent is at most $.048+1.003(.130+.048)<.227$. Including the proved uniform area scale in $(.9901,1.0068)$ leaves normalized physical singular values strictly between $5$ and $28$. In the unit coordinate square the conductivity is at least $(5/28)I$ and the area density at most $28^2$. Hence $\lambda_1>(5/28)4\pi^2/28^2>.007$, independent of the shear or the resistance root.
