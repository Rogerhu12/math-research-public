# Matching two genuine marks in harmonic coordinates

Work in marked lifts of $\mathbb T^2=\mathbb R^2/\mathbb Z^2$. Let $a,b$ be distinct domain marks and $u,v$ distinct image marks. Select a primitive $k\in\mathbb Z^2$ whose two projections separate each pair. Such a vector exists because the two annihilators of $b-a$ and $v-u$ are proper subgroups of $\mathbb Z^2$, whose union cannot equal the group. A successful vector remains successful after division by its greatest common divisor. Put $\eta=\{k\cdot(b-a)\}$ and $\zeta=\{k\cdot(v-u)\}$. Both lie strictly between zero and one. By changing the integer lift of $v$ one can arrange
$$d=(v-u)-(b-a),\qquad k\cdot d=\zeta-\eta.$$

Choose the increasing degree-one circle lift $\psi(0)=0$ defined away from integers by
$$\cot(\pi\psi(\theta))=\cot(\pi\theta)+c,\qquad c=\cot(\pi\zeta)-\cot(\pi\eta).$$
This extends analytically through the integers and sends $\eta$ to $\zeta$. For $\zeta\ne\eta$ set $\chi(\theta)=(\psi(\theta)-\theta)/(\zeta-\eta)$. At equality the continuous parameter limit is $\chi(\theta)=\sin^2(\pi\theta)/\sin^2(\pi\eta)$. The marked map
$$B(x)=x+(u-a)+d\,\chi(k\cdot(x-a))$$
takes $a,b$ to $u,v$. Since $DB=I+\chi'dk^T$, its determinant is $\psi'$ at every point, and is exactly one in the equal-projection case. The exact minimum and maximum are
$$\left(\sqrt{1+c^2/4}-|c|/2\right)^2,\qquad
\left(\sqrt{1+c^2/4}+|c|/2\right)^2.$$
Indeed $\psi'=(1+y^2)/(1+(y+c)^2)$ with $y=\cot(\pi\theta)$. The positive local diffeomorphism has degree one and hence is a global diffeomorphism. On a time interval a fixed separating vector and consistent lifts furnish a continuous family as long as the two projected separations stay strictly between zero and one.

There is also a sharp intrinsic cost within this two-mark rank-one class on **constant** flat metrics $Q_0,Q_1$. Write $A(s)=I+s d k^T$, $s_+=1/\eta$ and $s_-=-1/(1-\eta)$. For a nonsingular real linear map $M$, put
$$D(M)=\max\{\|M\|_{Q_0\to Q_1},\|M^{-1}\|_{Q_1\to Q_0}\}.$$
Over all smooth periodic $\chi$ with $\chi(0)=0$, $\chi(\eta)=1$ and positive Jacobian, the infimum of $\sup_x D(DB(x))$ is exactly
$$\max\{D(A(s_+)),D(A(s_-))\}.$$
The mean-value theorem forces both slopes on the two arcs. The forward norm is convex in the slope. The inverse matrix is $I-[s/(1+s k\cdot d)]dk^T$, where the scalar coefficient varies monotonically throughout the positive interval. Its norm also takes its maximum over that interval at an endpoint. The continuous triangular cardinal function has precisely the two limiting slopes. Convolve it with a nonnegative periodic approximate identity, subtract its value at zero and divide by its new difference between $\eta$ and zero. The two exact mark values are restored. The resulting range of slopes lies between $s_-/D_n$ and $s_+/D_n$, with positive $D_n\to1$, giving the upper bound by continuity and retaining positive Jacobian for large $n$. Strict smooth attainment is not needed.

For the two complete finite harmonic charts measured on the selected real torus at phases $3/8$ and $1$, choose $k=(1,0)$ using the recorded material lift differences. The $49\times31$ triangulation gives $d=(0.0008406367354,-0.0030426248020)$, $c=-0.00264561718$ and the flat correction's minimum Jacobian 0.99735788. The $27\times19$ chart gives $d=(0.001049730873,-0.004050971645)$, $c=-0.00330367515$ and minimum 0.99670178. With Euclidean flat coordinates the corresponding sampled-input exact-formula log-Gram peaks are 0.0125800 and 0.0164738, and their class infima are 0.0082145 and 0.0107572. These numbers concern only this correction between the two discrete marked lifts. They do not estimate the full physical metric or remove its area density.

If $U_t$ and $U_H$ are genuine marked harmonic diffeomorphisms, $U_t^{-1}\circ B_t\circ U_H$ produces the corresponding material registration. In the $U_H$ chart its metric is $\rho_t(B_t(x))DB_t^T Q_t DB_t$, which still carries the genuine spatial density and marked period tensor of that image. In the physical continuation the Fourier interpolants of numerical harmonic charts are used only to propose coefficients. The saved periodic spline shears preserve the actual two material marks and are checked for positivity by exact coefficient differences. Each accepted metric price must be computed from the original three-dimensional world at the moved materials.

[Measured harmonic coordinates](R940-a-second-spatial-lattice-finds-a-new-focal-violation-and-a-larger-common-metric-floor-on-the-actual-241-phase-torus.md). [Physical registration source](../scripts/r940_fit_a_two_landmark_harmonic_coordinate_transport_by_positive_periodic_material_shears_of_the_selected_expanded_physical_torus.py).
