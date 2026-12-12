# R2454. An entire isometric band with arbitrarily flat curvature degeneracy

**Exact deformations supported in a prescribed arc, on a closed one-sided band.** Let a smooth embedded material circle in a smooth immersed surface lie on $K=0$. Suppose on one regular arc of the circle the angular second form $E$ stays away from zero and in a one-sided Fermi strip there
$$
 K(s,n)=-b(n)^2 a(s,n),\qquad a>0
$$
with $a$ smooth through zero. Here $b(0)=0$, $b$ is continuous, positive for $n>0$, smooth for $n>0$, and nondecreasing near zero, with $b^2$ smooth up to zero. This allows every positive integral order of vanishing and infinite order, e.g. $b=e^{-1/n^2}$. The rest of the circle requires no regularity of the curvature zero set beyond smoothness of the surface.

In any smaller open subarc compactly contained in that arc, one can prescribe sufficiently small smooth changes of $E,M$ supported on a compact interior subinterval. There is a second disjoint subinterval in the regular arc for six closing controls. On some whole annulus $0\le n\le n_0$ one gets genuine smooth isometric deformations realizing those changes, equal to the original position away from the regular arc. Nonzero prescribed changes give noncongruent parametrized immersions, and the controls and width can be taken common for compact continuous parameter families close to the original data. The deformation can be extended smoothly over the original closed surface, keeping flat metric error at the circle on the opposite side and all strict open geometric margins under sufficiently small changes. Exactness of that extension farther out is not asserted.

This extends the quadratic degeneracy used for the specific rolls in [R794](R794-complete-weakly-hyperbolic-incoming-collars-and-restored-panels.md). It also supplies a version of the regular-join step of R2450 without a finite-order curvature hypothesis.

### No bound on the logarithmic derivative of the vanishing factor

Write $h=M/E$, $v=1/E$, $P=A^{-1}\partial_s$, $u=A_n/A$. Use the smooth initial functions $h_0,v_0$. First solve the scalar transport equation
$$
 H_n=H PH-uH(1+H^2),\qquad H(s,0)=h_0(s)
$$
by characteristics for a small common width. Set $z=(h-H)/b$ and $y=\sqrt a\,v$. The system in R2450 gives, for $d=P(\log a)/2,\ f=(\log a)_n/2$,
$$
 \begin{split}
 z_n+(b'/b)z
 &=h Pz-b y Py+z PH-u(1+h^2+hH+H^2)z+b y^2(uh-d),\\
 y_n&=h Py-b y Pz+y(f-hd-PH-u(h^2-1-b^2y^2)).
 \end{split}
$$
Indeed the term involving $PK$ in the original $h$ equation combines with $K vPv$ to give $-b^2 y Py-b^2d y^2$. The principal matrix is symmetric with diagonal $h=H+b z$ and off-diagonal $-b y$. No derivative of $b$ occurs on the right. On the left the singular term in each tangential energy has the favorable sign.

Start at $\epsilon>0$ with $z=0,\ y=\sqrt{a(s,0)}v_0$. Extend the coefficients on a larger arc as in R2450 and use the same symmetric hyperbolic energy proof. In every $H^m_s$ estimate the term $(b'/b)\|z\|_{H^m_s}^2$ may simply be dropped. The time of existence uses only bounds on $b$, the stated smooth coefficients and low spatial norms. Tangential estimates of arbitrary fixed order then hold on that same interval. If $R$ is the first right side, then
$$
 z(n)=\int_\epsilon^n \frac{b(r)}{b(n)}R(r)\,dr .
$$
Hence $z=O(n)$ and $y-y(0)=O(n)$ in all spatial norms, uniformly as $\epsilon$ tends to zero. Extract the limit first on compact subintervals away from zero, where the equations bound normal derivatives, then extend to zero by these estimates. The difference energy has the same sign, so uniqueness and finite propagation follow. In particular no boundedness or power-law asymptotic for $b'/b$ is needed.

Although $z$ itself need not have been shown smooth up to the edge, $h=H+b z$ and $v=y/\sqrt a$ are continuous through zero in every spatial norm. Their original equations in R2450 have smooth coefficients involving only $K,PK$ and the connection. Integrate from zero to recover one continuous normal derivative, then bootstrap the original system to all orders. For comparison with an existing smooth solution there is no hidden trace restriction on $z$. Indeed the difference $h-H$ satisfies a scalar transport equation with bounded linear coefficient and forcing $K vPv+v^2 PK-u h K v^2=O(b^2)$. The zero initial value gives $h-H=O(nb^2)$, also in tangential derivatives by differentiated transport. Thus the existing solution is in the uniqueness class.

### Returning to a physical circle

Keep $L=M^2/E$ on the modified portion of the circle. As in R2414, the six independent endpoint controls close the position and frame, starting from an original point before the prescribed interval and returning to the original motion after both intervals. Unchanged data on the complementary arc therefore retain their original positions and frames. Solve the above system on a slightly larger regular subarc. On both flanks the solutions agree with the original immersion by finite propagation and the frame equations, so the entire one-sided annulus is isometric and closes even if the complementary arc has null contacts. The width can be chosen small enough that both flanks are open overlaps. The changed second form excludes a single congruence of parametrized positions since a fixed open curved piece fixes any such Euclidean motion.

To extend to the other side, extend the changes of position jets by the shrinking cutoffs in R2442. Smoothness through the initial circle and exact equality on one side imply that all metric-error jets vanish there. Cut off the changes farther out on both sides. Compactness, the uniform energy argument and uniqueness give continuous dependence in finite spatial norms for smooth families, including when the prescribed changes vanish. The interior width and any outer transition costs are additional questions for a specified input.
