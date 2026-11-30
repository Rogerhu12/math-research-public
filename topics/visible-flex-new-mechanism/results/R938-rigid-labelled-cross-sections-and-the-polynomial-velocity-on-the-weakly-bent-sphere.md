# Rigid cross sections of the weakly bent sphere and the velocity used on its released sections

Take the entire marked scale-four template and the new metric in [the weak initial bend](R938-a-weak-initial-bend-with-one-direction-of-strain-on-the-complete-turned-back-sphere.md). Write a material point as $(u,y,h)$ in the original Cartesian template, with height measured from the flat bottom. In the weak initial configuration its position is
$$
D_0(u)+y e_0+h f_0(u),\quad t_0=e_0\times f_0,\quad
D_0'=t_0,\quad e_0'=0,\quad f_0'=k_0t_0,\quad k_0=\epsilon\alpha'.
$$
The original generating plane is the plane orthogonal to $e_0$. On the whole template $1+h k_0>0$.

## An exact isometry which moves each labelled section rigidly is a single rigid motion

Suppose there are a $C^1$ space curve $D(u)$ and a $C^1$ orthonormal pair $e(u),f(u)$ on the range of $u$ such that the new position of **every** material point equals
$$
X=D(u)+y e(u)+h f(u).
$$
Allow each frame to turn in all three directions. If $X^*e_{\rm Euclidean}=g_\epsilon$, there exist a single $Q\in O(3)$ and a single vector $b$ with $X=QF_\epsilon+b$. This is a statement about rigid sections with their original point labels. A deformation which changes the shape inside a section has independent spatial variables.

Indeed let $t=e\times f$, let $\omega=\omega_t t+\omega_e e+\omega_f f$ be the angular velocity of this orthonormal frame, and write $D'=b_1t+b_2e+b_3f$. At any regular value of $u$ in the open range, the template intersects its level plane in a nonempty finite union of disjoint embedded closed regular curves. This follows from compactness, the regular value theorem and injectivity of the original sphere. Each component is a simple planar loop in $(y,h)$ with nonzero signed area. The mixed metric with any vector along the loop, tested against a material vector of $du=1$, gives on the loop
$$
(b_2-\omega_t h)\,dy+(b_3+\omega_t y)\,dh=0 .
$$
Integrate over one component. Its area forces $\omega_t=0$. Its image is not a line, so the remaining equation gives $b_2=b_3=0$. In the metric of the transverse material vector all terms involving its changes in $y,h$ now cancel, leaving
$$
(b_1+\omega_e h-\omega_f y)^2=(1+k_0h)^2 .
$$
The right hand factor is strictly positive. The sign of the square root is constant on the chosen component. The two affine functions agree up to that sign at three noncollinear points of the component. Thus $b_1=\sigma$, $\omega_e=\sigma k_0$, and $\omega_f=0$ with $\sigma\in\{-1,1\}$. Regular values are dense by Sard's theorem for the $C^2$ coordinate on the two-dimensional template. Continuity makes these identities valid on the entire open range, with one sign. In particular $e'=0$, $f'=\sigma k_0t$, $t'=-\sigma k_0f$. The orthogonal map carrying $(t_0,e_0,f_0)$ to $(\sigma t,e,f)$ is constant by these differential identities. Since $D'=\sigma t$, the two centerlines differ by this map and a translation. Continuity includes both extreme level sets. No estimate for a nonzero metric tolerance is asserted here.

## A common finite velocity primitive and its comparison with the analytic tensor

Fix $a\in[\epsilon,1]$, set $x=\alpha(u)/\pi\in[0,1]$, $V=\pi a$, and represent the generating-plane coordinates by real and imaginary parts. Define
$$
p(x)=\sum_{j=0}^{38}\frac{(-iVx)^j}{j!},\qquad
P(x)=p(x)+x\{e^{-iV}-p(1)\}.
$$
The integral remainder on the real interval uses $|e^{-iVx}|=1$. Consequently
$$
\sup_{0\le x\le1}|P(x)-e^{-iVx}|\le d,\qquad d=2\pi^{39}/39! .
$$
Both endpoint velocities agree. Use $P$ for the centerline velocity, the primitive anchored at $u=A$, and the exact transverse unit vector $i e^{-iVx}$ for the height offset. Each material differential differs from its analytic counterpart by the single vector $(P-e^{-iVx})\,du$. The analytic field at strength $a$ has differential $((1+ha\alpha')\,du,dy,dh)$ in its moving orthonormal frame. On the whole sphere $1+ha\alpha'\ge1-.02/.28=13/14$. Thus the error in its differential as an operator in this metric is at most $14d/13$, and the relative Gram error at most $2(14d/13)+(14d/13)^2$. At $a=\epsilon$ this also compares directly with the prescribed $g_\epsilon$. On a material interval of width $L$ the absolute centerline position error accumulated from its left end is at most $Ld$. These real-arithmetic comparisons apply to the single indicated polynomial. Rounding and quadrature errors of the binary realization are measured separately.

On the two ramps $x$ has degree six in $u$, on the central turning interval it is affine, and on each tail it is constant. The program integrates the position on each full or partial cell by 128-point Gauss–Legendre quadrature. For any polynomial $\psi(x)$ of degree at most four with $\psi(0)=\psi(1)=0$, the same rule also integrates $-i\psi(x)P(x)$. The degree is at most $6(38+4)=252$, below the rule's exactness degree 255. The associated free Cartesian profiles are obtained from the position
$$
\int_A^u -i\psi(x(v))P(x(v))\,dv+h\,\psi(x(u)) e^{-iVx(u)} .
$$
The integral is extended by its constant tail values. The physical position, both material derivatives, and all second material derivatives use this same primitive and its polynomial first derivative. Multiplication by independent functions of $y,h$ changes points within a section. The exact-isometry obstruction for rigid sections therefore does not exclude these fields. The physical calculation freezes the displayed analytic $g_\epsilon$, measures the actual binary comparison with the uncorrected rank-one formula, and measures all three metric components again after every spatial correction. The prescribed material displacement, the unlabelled comparison and the reach of a corrected closed sphere remain separate full-surface questions.
