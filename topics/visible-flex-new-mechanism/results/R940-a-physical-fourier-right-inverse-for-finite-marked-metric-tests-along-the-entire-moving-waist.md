# A physical Fourier right inverse along the whole moving waist

**Proved.** Use the upper disks, harmonic coordinates, boundary marking, half-turn and reflected closure of the [waist variation theorem](./R940-a-waist-variation-detects-one-common-unrestricted-metric-on-the-entire-moving-closed-sphere.md). Suppose the two normal curvatures tangent and conormal to the waist at the marked angle zero differ at every time. This includes a strict saddle there, since the two directions are principal by reflection. We construct one sequence of real observables with the following properties.

1. Agreement of all observables with their initial values is equivalent to the full marked common metric problem in those charts.
2. The first $m$ observables have a continuous physical right inverse for their differential on the entire time interval, for each $m$. We give its limiting matrix and singular values in scaled coordinates. The controls are disjoint in space and preserve all waist data. They can be placed in an arbitrarily small neighborhood of the two marks. No freedom of the initial shape is needed.
3. Every sufficiently small continuous change of these first $m$ values, vanishing at time zero, is realized exactly by continuous physical deformations fixing the initial disk, as small in spatial $C^2$ as desired when the data changes tend to zero. This holds subject to open geometric constraints. The size of the admissible change depends on $m$ and the disks.

Thus the local equations at a finite resolution admit direct correction, even if the existing errors have an arbitrary time dependence. A descent by comparing two opposite perturbations alone would not imply such a conclusion.

## A separating sequence

Write $B_j,Q_j$ for an enumeration of the four measure types and real monomials in the waist theorem, each pair repeated infinitely. Use only even total degrees, since all the measures are even. For each disk use $A(P)$ to denote its marked area integral. In the target plane identified with $\mathbb C$ put
$$
 L(s)=1+\log(2/s),\qquad F(w)=w/\bar w,\qquad
 H_j(z)=\operatorname{Re}\sum_{\zeta=\pm1}
      L(|z-\zeta|)^{-1/2+ij} F(z-\zeta),\quad j=1,2,\ldots .
$$
Set each summand to zero at its center. The tests are even. The observables are
$$
             M_j=B_j(Q_j)+j^{-1} A(H_j).
$$
The added terms tend uniformly to zero on bounded-area families. Repetition recovers the full set of polynomial integrals from equality of the $M_j$. The four measures then determine the metric, and the converse follows from invariance, as in the waist theorem. In the exact solution this registration also gives the matching across the reflected waist described there.

## Why the physical first derivative has a nonzero harmonic

In a tangent-plane half-ball at the positive mark use $y_1$ tangent to the waist and $y_2$ vertical upwards. The disk is a graph $f$, with $df(0)=0$. Write $T=D^2 f(0)$, $\Delta=T_{22}-T_{11}\ne0$ and $P=dU(0)$, where $U$ is the harmonic pair in this chart. The off-diagonal entry of $T$ is zero by the orthogonal meeting with the horizontal plane. All these data vary continuously and the charts can be taken with uniform size. Orient the horizontal coordinate so that $P$ preserves orientation.

For one fixed $j$ let $S_j$ be the stress in the convention $D M_j[\gamma]=\frac12\int S_j:\gamma\,dA_h$ of the waist theorem, for a metric change $\gamma$. Define the complex vector and matrix
$$
 v=\pi^{-1}\int_0^\pi \nabla F(P\theta)\,\theta_2\,d\vartheta,\qquad
 D=v\otimes e_2,\qquad \theta=(\cos\vartheta,\sin\vartheta)
$$
where the gradient is in the two real coordinates. On the rescaled upper half unit ball, including raised indices and integration density in graph coordinates, one has
$$
 \frac{S_j(r\,\cdot)}{\sqrt{L(r)}}=
 \frac{2}{j}\operatorname{Re}
 \left[\frac{\exp(ij\log L(r))}{1/2+ij}
                \operatorname{sym}(P^TD)^\circ\right]+o_{L^2}(1).
 \tag{1}
$$
Here the circle removes the Euclidean trace. Errors for each fixed finite list are uniform along the moving family.

We detail the modifications of the stress calculation. The singular test and its first two derivatives have bounds $C_j$, $C_j/d$ and $C_j/d^2$, with $d$ the distance to the nearer target mark. Thus the zero-Dirichlet Hardy estimate, the differentiation of the area integral and the energy derivatives in the waist theorem apply. The only unbounded leading source for the adjoint at this mark in the coordinate Lebesgue equation is
$$
 j^{-1}\operatorname{Re}\{s^{-1}L(s)^{-1/2+ij}\nabla F(P\theta)\},
 \qquad s=|y|.
$$
Indeed $U=1+Py+O(s^{1+\alpha})$ in complex notation. Differentiating the logarithmic weight or replacing $L(|U-1|)$ by $L(s)$ costs at most $C_j s^{-1}L(s)^{-3/2}$ in the source. The other errors are bounded by $C_j(1+s^{\alpha-1})$ and a divergence of a field bounded by $C s^2|dZ|$ for the adjoint $Z$. As in the odd extension in the waist theorem, these give bounded rescaled $L^2$ gradient terms. The first harmonic of the odd source gives $D$, and for fixed small $a$ the radial integral is
$$
 \int_{2r}^a L(s)^{-1/2+ij}\frac{ds}{s}
       =\frac{L(r)^{1/2+ij}}{1/2+ij}+O_j(1).
$$
The inner part and the error of replacing the outer kernel by its value at the center are bounded as there because the complex weight has modulus at most one. Substitution in the stress gives (1). The bounds use only a common ellipticity bound, graph bounds, harmonic chart bounds, the lower bound on the least singular value there, and the corresponding uniform adjoint energy bound.

It is specifically the diagonal part of (1) that a diagonal waist second form can detect to first order. Put $c=(P^Tv)_2$. By homogeneity,
$$
 \begin{aligned}
 c&=\pi^{-1}\int_0^\pi \sin\vartheta\cos\vartheta\,
             \partial_\vartheta F(P\theta)\,d\vartheta\\
  &=-\pi^{-1}\int_0^\pi \cos(2\vartheta)\,F(P\theta)\,d\vartheta
   =-\tfrac12 (u/\bar u)(1-|q|^2),\\
 Pz&=uz+v_0\bar z,\qquad q=v_0/u .
 \end{aligned}
$$
Indeed $F(P\theta)=(u/\bar u)(w+q)/(1+\bar q w)$ for $w=e^{2i\vartheta}$, with $|q|<1$. Only the coefficient of $w$ contributes. In particular $|c|$ is bounded below uniformly. Taking one fixed real angular component without varying the phase could lose this information.

## Physical matrix and inversion

Choose a real smooth bump $\psi$ of integral one supported in $1/2<|y|<1$, $y_2>0$. At each mark vary the scalar graph by the corresponding half-turn copy of $a r^2\psi(y/r)$. Its $C^2$ norm is at most a fixed constant times $|a|$. For $a=0$ use $\nabla f(ry)=rTy+o(r)$ in the metric derivative. Integration by parts gives
$$
 \frac{\partial_a M_j}{r^4\sqrt{L(r)}}=
          \operatorname{Re}\left[b_j(t)e^{ij\log L(r)}\right]+o(1),
 \qquad b_j(t)=\frac{-2\Delta c}{j(1/2+ij)} .
 \tag{2}
$$
In detail the symmetric stress pairs on one patch with $Ty\otimes d\psi$ after scaling. Integration against the constant matrix in (1) gives the negative of its contraction with $T$. The two diagonal entries of $2\operatorname{sym}(P^TD)^\circ$ are $-c,c$, and the half-turn doubles the answer. This computes the physical derivative without any boundary movement.

Take $n=2m+1$, and radii $r_l$ defined by
$$
       \log L(r_l)=2\pi k+2\pi l/n,\qquad 0\le l<n
$$
for a sufficiently large integer $k$. These are disjoint annular locations since successive radius ratios tend to zero. Let $D_m(t)$ be the $m$ by $n$ derivative matrix in the $n$ amplitudes. Divide each column by $s_l=r_l^4\sqrt{L(r_l)}$. By (2) the resulting matrix $E_m$ converges uniformly as $k\to\infty$ to $W_{jl}=\operatorname{Re}(b_j e^{2\pi ijl/n})$. Orthogonality of the discrete exponentials gives
$$
            WW^T=\tfrac n2\operatorname{diag}(|b_j|^2).
$$
Thus the least singular value in the row space is eventually at least $\sqrt{n/8}\min_{j,t}|b_j(t)|>0$ for the scaled matrix. A continuous physical right inverse is
$$
     B_m(t)=\operatorname{diag}(s_l^{-1}) E_m(t)^T
                         (E_m(t) E_m(t)^T)^{-1}.
$$
The scale factors in this formula are essential.

For completeness the moment map restricted to these amplitudes is continuously differentiable in the amplitudes, continuously in time. One can work on fixed disks using the compactly supported graph changes. The conductivity varies continuously in uniform norm with continuous amplitude derivatives. The subtracted zero-trace equations and coercivity give the same assertion for harmonic solutions in energy norm, with derivative solving the differentiated equation. Here are details which avoid needing a regularity assumption on the perturbed harmonic charts beyond the energy solutions.

* The maximum principle gives $|U|\le1$. In a fixed thin material collar the new and old conductivities agree, since the finitely many supports avoid the boundary. Both $1\pm U^1$ are bounded below by a uniform positive constant times material distance to the boundary for all small perturbations. Indeed the original two functions have a uniform positive lower bound on a compact inner subcollar by invertibility and compactness in time. On some circle of this subcollar the energy and squared norm of the difference restricted to the circle are small by averaging. The one-dimensional integral inequality gives small uniform difference there. Apply the minimum principle inside this circle. On the collar up to that circle use a small positive multiple of $e^{\lambda d}-1$ for a smooth inward collar coordinate $d$ vanishing on the boundary. For large $\lambda$ this is a subsolution by uniform ellipticity and bounded first derivatives of the original conductivity. The comparison constants are independent of the selected circle.
* Thus the singular area terms are differentiable by the same Hardy and Taylor estimates as in the waist theorem. The gradient of the singular test evaluated on $U$, multiplied by material distance to the boundary, varies continuously in $L^2$ by boundedness and convergence in measure. This gives continuity of the derivative by the zero-trace Hardy inequality.
* For the smooth energy terms, a bounded scalar harmonic component $u$ satisfies $\int w^2|du|^2\le C\int|dw|^2$ for every zero-trace energy function $w$, by testing with $uw^2$, first with bounded $w$ and then by truncation. Hence Taylor errors in the polynomial coefficients integrated against $|dU|^2$ are quadratic in the energy change. The cross terms with a gradient change obey the same estimate by Cauchy–Schwarz. In the derivative terms involving the gradient of an amplitude derivative, the coefficient times $dU$ is continuous in $L^2$ by boundedness and strong convergence. In the terms involving its value against products of two harmonic gradients one may first approximate that zero-trace derivative by a bounded smooth function in energy, uniformly locally in the parameters, using the displayed estimate and Cauchy–Schwarz. For bounded tests continuity follows directly from strong energy convergence. This proves the asserted continuous differentiability for the finite list.

For amplitudes $a=B_m(t)z$, let $G_t(z)$ be the increment in the first $m$ observables. Then $G_t(0)=0$ and $G'_t(0)=I$. Choose a closed ball of radius $\delta>0$ with $\|G'_t(z)-I\|\le1/2$ there uniformly. For any continuous increment $e(t)$ of norm at most $\delta/2$, the iteration
$$
              z\longmapsto z+e(t)-G_t(z)
$$
is a contraction into this ball. Starting at zero yields a continuous solution by uniform convergence, zero at every unchanged time. Reducing $\delta$ first keeps the physical perturbations within any prescribed open tolerance. The reflected disks remain $C^2$ across the fixed waist since all supports avoid it.

In particular setting $e(t)=(M_j(0)-M_j(t))_{j=1}^m$ solves the finite comparison equations wherever this uniform smallness is available, including a sufficiently short initial interval. One can also prescribe an exact fractional reduction throughout the whole interval with one sufficiently small positive fraction for this finite list. The inverse contains potentially very large $s_l^{-1}$. This does not bound the continuation distance uniformly, or give the compactness and regularity of corrected families needed to pass to all moments. The complete geometric bounds must hold on the same family in any such passage.
