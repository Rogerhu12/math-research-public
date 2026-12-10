# Two nearby parabolic departures of the same family cannot both be stationary in the fourth-order splitting

**R645.** Fix the construction of [R643](R643-two-resonant-circles-on-a-single-closed-reference.md), with its choices independent of $m$ up to the specified splitting. For all sufficiently large $m$, the two small outgoing disk families cannot be joined in their given material metric to move the whole sphere. The result applies to independent parameter choices sufficiently close to the reference, with arbitrary relative rigid placement. It allows a different stationary rigid motion on each outer cap. This includes the particular R641 matching test at the waist.

In fact on the intermediate cylinder there is the following local rigidity. Require $II$ to be sufficiently close to the reference $II_*$ in $C^6$ on this cylinder, with the threshold allowed to depend on $m$. Require the second forms to agree to order $O(d^m)$ at both circles, where $d$ measures transverse distance to the respective circle. Then $II=II_*$ throughout. It suffices to have these assumptions on the moving side of each departure, up to the boundary, with $C^6$ closeness on the entire cylinder. There is no assumption of stationarity in the interior or of differentiability in a deformation parameter. The high-order departure hypothesis matters.

Unlike the fixed-order argument in [R644](R644-relative-determinants-at-two-stationary-departures.md), the width here shrinks with the order. We analyze the **exact difference** of two second forms. An expanding scalar mode at one end only gives a contradiction after controlling all oscillatory angular components and the slow transverse equation on the entire infinite time interval.

## 1. A common factor for the fast speeds

Use $s,y,h,L,a=a_m$ of R643. In its reference fast flow $\Phi$ introduce the smooth transverse coordinate
$$
 r(s,y)=\frac1L\int_{-L/2}^{L/2}
          \frac{\pi_y\Phi_z(s,y)}{h(s+z)}\,dz.
$$
It is odd under $(s,y)\mapsto(-s,-y)$ by reversibility. At $a=y=0$ its $y$ derivative is 1 at $s=0$, and $1/h(s)$ in general. Shrink the ribbon uniformly. On the two closed fast leaves $r=\pm A$, with $A=a+O(a^2)$. In coordinates $s,r$ the reference fast field is
$$
 D_*=\partial_s+F_*\partial_r,\qquad F_*=(A^2-r^2)^2 B_*(s,r).
$$
Indeed its derivative of $r$ is the difference of the two endpoint heights in the integral divided by $L h(s+L/2)$. This is the one-period displacement starting at the first endpoint. It has a double zero at both leaves because the transverse return derivatives are 1. Factorization is smooth jointly down to $a=0$, including all fixed orders of derivatives needed below. For a function vanishing at $r=A$ divide by $r-A$ using the integral of its $r$ derivative on the line from $A$ to $r$, twice for a double zero. Do the same at $-A$ on the quotient, which still has a double zero there for $a>0$. The integral formulas persist at zero.

At $a=r=0$ we have $B_*=B_0=C/L\ne0$, independent of $s$. To see the coefficient, at the section of R643 the return is $y+C y^4+O(y^5)$ since the midpoint variable is tangent to identity. Conjugating to phase $s+L/2$ by the flow with derivative $h(s+L/2)$ divides the quartic coefficient by $h(s+L/2)^3$. The initial height at that phase in the endpoint formula is $h(s+L/2)r+O(r^2)$. Substitution gives the claim, and in particular $B_*=B_0+O(a)$ on the cylinder.

Set $U=II-II_*$ and $S=(II+II_*)/2$. Both are Codazzi. The determinant constraint gives $\operatorname{cof}(S):U=0$ exactly, in any given coordinate chart, by the quadratic determinant identity. Take the two null fields of $S$ normalized as
$$
 D=\partial_s+F\partial_r,\qquad E=\partial_r+G\partial_s .
$$
They are well-defined near the reference since its transverse mixed entry is nonzero at the limit central curve. The slow field uses the root of the equation in $G$ that is finite there. By the order of agreement, $F-F_*=O(d^m)$ at both ends. The same four divisions give
$$
 \rho=A^2-r^2,\qquad F=\rho^2 B,\qquad B=B_0+O(a)
$$
with $B,G$ uniformly bounded in $C^2$. Here and below choose the $C^6$ threshold sufficiently small, for instance so the $C^2$ change of the divided coefficient is at most $a$. In particular $B$ has fixed sign. All coefficients used below, prior to division by $\rho$, are uniformly smooth to the indicated low orders in these coordinates, since the ribbons extend to a larger common chart.


## 2. Exact equations and the sign of the averaged product

In this frame $S(D,E)=b\ne0$ and $U(D,E)=0$ by the determinant identity. Write the metric connection as
$$
 \nabla_DD=pD+qE,\quad \nabla_DE=uD+vE,\quad
 \nabla_ED=\hat u D+\hat v E,\quad \nabla_EE=wD+xE .
$$
Put $\beta=v-\hat v$. The bracket gives $\beta=-EF-F(u-\hat u)=-2\rho\rho_r B+O(\rho^2)$. With $\omega$ the absolute metric area on the ordered pair $D,E$, one has
$$
 D\log\omega=p+v,\qquad D\log|b|=p+v-2\hat v
$$
by parallelism of area and Codazzi for $S$, respectively. Define
$$
 \sigma=(\omega/|b|)^{1/2},\qquad z=U(E,E)/\sigma,\qquad l=U(D,D).
$$
Codazzi for $U$ gives
$$
 Dz=2\beta z-(w/\sigma)l,\qquad
 El=(2\hat u-u)l-q\sigma z .                                   \tag{1}
$$
For the first equation the unscaled diagonal coefficient is $2v-\hat v$, from which $D\log\sigma=\hat v$ is subtracted. No derivatives of the difference other than its two indicated transports are required.

A subscript 0 on a connection coefficient or $\sigma$ denotes the limit reference value at $a=r=0$. Write $\langle\cdot\rangle=L^{-1}\int_0^L\cdot\,ds$ and set
$$
 T=-w_0/(B_0\sigma_0),\qquad H=-q_0\sigma_0,\qquad
 \lambda=\langle T H\rangle .
$$
Here $H$ names a transport coefficient only in this proof. The sign we need follows from the *realized one-sided resonance*,
$$
                 \lambda=\lim_{m\to\infty}4A^2(m+1)(m+4)>0.     \tag{2}
$$
For verification use (1) separately with any one nonzero member of the R637 collar leaving the lower circle, on that collar alone. Put $d=r+A$. There $z=z_m(s)d^m+z_{m+1}(s)d^{m+1}+O(d^{m+2})$ with $z_m$ nowhere zero and $l=O(d^{m+1})$. Indeed the leading difference of forms is the transverse rank-one term of R644, and $D$ is tangent, $E$ transverse at $d=0$. The one-sided solution is smooth up to this circle. The coefficients used at $d=0$ and the quadratic coefficient $c(s)=[d^2]F=4A^2 B_*(s,-A)$ are those of the reference, since the difference starts at order $m>2$. Hence $[d]\beta=-2c(s)$. Comparing the first orders of (1) gives
$$
 z_m'=0,\qquad [d^{m+1}]l=-q\sigma z_m/(m+1),\qquad
 z_{m+1}'+(m+4)c z_m=(w q/(m+1))z_m ,
$$
where the right side coefficients are evaluated on the lower leaf. Integrate the last equality and divide by the nonzero constant $z_m$. Thus $\langle wq\rangle=(m+1)(m+4)\langle c\rangle$ there. The convergence of all reference coefficients and $ma\to\sqrt{LJ_0/(4C)}>0$ from R643 give (2) upon division by $B_0$. In particular this sign does not require a pointwise sign of either coupling in (1).


## 3. Removing the two order-one couplings to the fast oscillations

Use the full time line by $dr/d\xi=\rho$, that is $r=A\tanh(A\xi)$, and put $y=l/\rho$ in the open interval. In the rest of the proof $y$ denotes this new unknown only. Use normalized angular $L^2$ and $M=\|z\|_2+\|y\|_2$. A symbol $\mathcal E$ can change at each occurrence and denotes a scalar of absolute value or function of $L^2$ norm at most $C_1 a M$, with constants uniform for large $m$. From (1),
$$
 z_\xi+(\rho B)^{-1} z_s=T y+\mathcal E,\qquad
 y_\xi+\rho G y_s=H z+\mathcal E.                              \tag{3}
$$
Indeed $2\beta/(\rho B)=O(a)$, $\rho_r=O(a)$ and the other zero-order coefficients differ from their limits by $O(a)$. In particular $\rho\le A^2$, $|\rho_\xi|\le 2A\rho$, $B_\xi=O(\rho)$. The fast transport is skew at any frozen time with weight $B/\langle B\rangle>0$.

Let $[f]=\langle Bf\rangle/\langle B\rangle$, $Z=[z]$. Then $Z_\xi=\langle Ty\rangle+\mathcal E$, since the integrated fast derivative vanishes and $[f]-\langle f\rangle=O(a)\|f\|_2$. Denote by $P$ the periodic primitive of $B(z-Z)$ with zero unweighted mean. It has $H^1$ norm at most $C_2 M$. Differentiating its defining equation in time and using (3) gives
$$
 P_\xi=-(z-\langle z\rangle)/\rho+O_{L^2}(M).
$$
Indeed all other terms in the derivative of $B(z-Z)$ are bounded by $C_3 M$ in $L^2$. Thus
$$
 Y=y+\rho H P,\qquad
 Y_\xi+\rho G Y_s=H Z+\mathcal E,\qquad
 Z_\xi=W+\mathcal E,\quad W=\langle T Y\rangle .               \tag{4}
$$
In obtaining the middle equation one uses $\langle z\rangle-Z=O(a)M$. Integrate the $Y$ equation against $T$ and move the slow angular derivative onto $TG$. This gives
$$
                        W_\xi=\lambda Z+\mathcal E .            \tag{5}
$$

It remains essential to control the two infinite-dimensional remainders, since errors are charged to $M$. Let $Q$ be the zero-mean periodic primitive of $B(TY-[TY])$. We have
$$
 \|Q\|_{H^1}+\|Q_\xi\|_2\le C_4 M.
$$
For the second estimate, $Y_\xi$ from (4) has $H^{-1}$ norm at most $C_5 M$ by writing $G Y_s=(G Y)_s-G_sY$. The derivative of the weighted mean has the same scalar bound after integration by parts. Multiplication by the smooth coefficients and the mean-zero primitive from $H^{-1}$ to $L^2$ give the estimate. Now put
$$
 f=z-Z-\rho Q,\qquad g=Y-HW/\lambda .
$$
The transport of $\rho Q$ supplies $TY-[TY]$ in the first equation of (3). Equations (3)–(5) therefore give
$$
 f_\xi+(\rho B)^{-1}f_s=\mathcal E,\qquad
 g_\xi+\rho Gg_s=\mathcal E .                                 \tag{6}
$$
All changes from $P,Q$ themselves have size $O(\rho M)$, so $M$ is bounded above by a uniform constant times $|Z|+|W|+\|f\|_2+\|g\|_2$. Conversely each of these quantities is bounded by a constant times $M$. This removal of the forcing uses no uniform angular derivative bound on $z$ or $y$.


## 4. No sufficiently fast departure can remain bounded at the opposite end

Let $\nu=\sqrt{\lambda}$ and $X_\pm=(Z\pm W/\nu)/2$. Equations (4) and (5) imply
$$
 (X_\pm)_\xi=\pm\nu X_\pm+\mathcal E .
$$
Use $\mu=\nu/2$ and $\mathcal M=\sup_\xi e^{-\mu\xi} M(\xi)$. This is finite. Near the first departure $M=O((r+A)^{m-1})$ by the assumed agreement of forms and division by $\rho$ at fixed $m$. The decay rate $2A(m-1)$ at $-\infty$ tends to $\nu$ by (2). At the other end $M$ is bounded by the same order of agreement. Thus all the weighted norms tend to zero at $-\infty$. Integrate the expanding scalar backward from $+\infty$ and the contracting one forward from $-\infty$. The resulting bounds are
$$
 \sup_\xi e^{-\mu\xi}|X_\pm(\xi)|
 \le \frac{C_6 a}{\nu-\mu}\mathcal M .
$$
For (6) use $\|f\|_B=[f^2]^{1/2}$ and ordinary $\|g\|_2$. Integrating by parts, the transport terms in the squared norms contribute zero and at most $\rho\|G_s\|_\infty\|g\|_2^2$, respectively. The derivative of the first weight costs $O(\rho)\|f\|_B^2$. It follows that
$$
 \frac{d}{d\xi}(\|f\|_B+\|g\|_2)\le C_7 a M .
$$
The upper derivative interpretation at zero norm follows directly from (6). Integration from $-\infty$ bounds the weighted supremum of their sum by $C_7 a\mathcal M/\mu$. By norm equivalence $\mathcal M\le C_8 a\mathcal M$. For all sufficiently large $m$ this forces $\mathcal M=0$. Then both diagonal entries and the mixed entry of $U$ vanish in the null frame.

## 5. Application to actual disk joins

At an ordinary matching circle of R643, agreement to $C^2$ of the two maps gives a single second form there after choosing a consistent normal. The two smooth one-sided fields glue smoothly, since the noncharacteristic Codazzi evolution of R641 with the common trace determines successively all transverse jets on both sides. The order at each departure is that of R637. For fixed sufficiently large $m$ the departures and continuations of R643 tend in $C^6$ of second forms on their respective closed half cylinders to the reference as the two parameters tend to zero. Here one uses the one-sided smooth estimates at departure and ordinary finite-cylinder evolution with sufficiently many derivatives, and $m>6$. Normals are chosen consistently with the reference second forms. If permitting improper placements, the relative choices still agree near the waist since the reference trace of the second form stays away from zero on this small annulus. Hence the rigidity result applies. Equality of both fundamental forms implies one rigid motion on the connected cylinder by integrating the frame. Nonzero departure parameters would change the transverse jet. There is therefore no such small moving join.

This rules out a specific narrowing strategy with a nonzero limiting average product. The argument gives no rigidity for a transition between different kinds of characteristic boundaries, for an intervening change of curvature type, or for arbitrary $C^2$ departures lacking the stated smallness and decay.
