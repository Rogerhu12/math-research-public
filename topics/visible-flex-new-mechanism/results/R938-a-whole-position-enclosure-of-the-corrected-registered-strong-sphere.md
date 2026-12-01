# The diameter of the corrected strong sphere can be bounded from its actual complete position

The [forty-seven-update terminal field](../notes/2026-12-01-r938-forty-seven-registered-changes-and-the-signed-curvature-discrepancy.md) has a sampled diameter on each of two material nets. To obtain a bound on its whole image, take one Euclidean ball, enclose the position over every surviving material box, and retain the complete subdivision. This uses the full stored terminal coefficient array, including its three-by-three generator matrix and its mobile caps.

## The complete material and the endpoint coordinates

Write the rounded-strip coordinates as $(u,y,h)$. Its material is the level
$$h^2+H(|u|-L/2)+H(|y|-W)=R^2,$$
where $L=.78$, $W=.02$, $R=.105$ and the smoothing width is $\sigma=2^{-30}$. For $v=x_+$, $(v-\sigma)_+^2\le H(x)\le v^2$. In the middle polynomial interval this follows from $H=\sigma^2 t^5(1-t+2t^2/7)$ for $0\le t\le1$. In the outer interval use $H=x^2-\sigma x+2\sigma^2/7$. These inequalities enclose all material in $[-.50,.50]\times[-.13,.13]\times[-.106,.106]$. A closed box can be discarded whenever its lower or upper bound for the left side strictly excludes $R^2$. Using solid coordinates covers the boundaries between all six angular charts and every small smoothing layer.

Let $B$ be the actual equal-area base, $V$ the longer-turn base, and $J$ the three terminal rows of the coefficient array. With row-vector coordinates the terminal field is
$$Y=B(I-J)+VJ+\sum_i f_i q_i.$$
The other columns comprise the two masked partitions of unity, free broad and Gaussian columns, the longitudinal correction, four released cap frames, and the actual registration columns. The registration centers and anchor positions are the ones used by the source. The enclosing calculation freezes the donor's binary parameters, rule, polynomial coefficients, frame anchors and centers. It evaluates the corresponding real position expression throughout each box. Its domain contains the exact level above. The initial field uses the two tips at $u=\pm(L/2+\sigma/2+\sqrt{R^2-\sigma^2/28})$, $y=h=0$.

The two centerlines retain their original finite quadrature. Each original interval contributes the actual 128 nodes and weights from the source, evaluated over its clamped integration width and its polynomial velocity. The full-width contributions are cached as intervals. The two normal terms use the sine and cosine of the actual angle. The positive partition can be evaluated without its common exponential shift, which cancels in the quotient. Each component of a normalized weighted average stays in the interval between the smallest and largest coefficient in that component. This also bounds boxes with a tiny denominator lower bound.

## Outward estimates and the conclusion of a completed cover

The scalar operations enclose their endpoints by rounding outward. Reductions of $n\le1024$ summands pad their sum by $4n\epsilon$ times the computed sum of absolute bounds and an absolute allowance for subnormals. This exceeds the usual successive-rounding bound $n\epsilon/(1-n\epsilon)$, including the error of the absolute sum used in the padding. Negative Gaussian exponentials use a dyadic table through 64. At each table point the degree-ten and degree-eleven alternating Taylor polynomials enclose $\exp(-x/128)$, after which seven squarings enclose $\exp(-x)$. Monotonicity encloses every interval between table points. For $x>64$ the upper bound $2^{-64}$ suffices. For trigonometric functions the complex Taylor polynomial through degree 34 at the midpoint has error at most $4^{35}/35!<2^{-55}$ for angles of magnitude at most four. Both components are 1-Lipschitz, so the full width is included. Position arguments, signed coefficients and both generating surfaces are held in the same original spatial coordinates.

Choose any binary center $c$. The finite cloud is used to choose $c$ and compare the implementations at common material labels. Every accepted material box carries an outward upper bound $U_i$ for $|Y-c|^2$. If every initial box has been discarded by the level inequality or covered, the entire terminal diameter is at most $2\sqrt{\max U_i}$. Let $d$ be the enclosed initial tip-distance lower bound. For any isometry $A$,
$$d_H(A X_0(M),Y(M))\ \ge\ \tfrac12\bigl(d-2\sqrt{\max U_i}\bigr).$$
This follows by choosing terminal partners of the two transformed initial tips and applying the triangle inequality. Both components of $O(3)$ and all translations are included. A positive lower bound grants image separation for these two specific fields. The metric and reach of the corrected sphere require their own estimates. An unresolved frontier yields only the bounds on its completed boxes. The first public calculation will determine which conclusion applies to these coefficients.

## An independent test at the same two material quarters

Use the two exact material points
$$y=0,\qquad h=-R/\sqrt{2},\qquad
u=\pm\left(L/2+\sigma/2+\sqrt{R^2/2-\sigma^2/28}\right).$$
They satisfy the level equation. Evaluate the initial and terminal position at both points. For this narrow comparison the exponential function uses the actual interval endpoints in its alternating Taylor bounds before the seven squarings. It skips the dyadic table's additional width. If the resulting two chord lengths have disjoint intervals, half their separation bounds the registered material amplitude from below for every rigid motion. This test has its own recorded sign against $2979/10000$.

The relevant normalization is the full initial diameter. Clamp $(u,y)$ to the middle rectangle and set $h=0$. The initial centerline over all clamped $u$ is enclosed with its actual quadrature, covering $[-L/2,L/2]$ by closed subintervals. The Cartesian extent of that enclosure together with the transverse width $2W$ gives a diagonal upper bound $b$ for the full physical rectangle. Write the unclamped excesses as $e_u=(|u|-L/2)_+$ and $e_y=(|y|-W)_+$. The material-level comparison gives
$$ e_u^2+e_y^2+h^2\le(R+\sqrt{2}\sigma)^2.$$
Indeed the vector $((e_u-\sigma)_+,(e_y-\sigma)_+,h)$ has norm at most $R$ and differs by at most $\sqrt{2}\sigma$. In the middle region the physical displacement from the clamped point has only the transverse and unit normal components. On the two tails the additional axial displacement uses the actual outgoing constant tangent. At the left it is the first horizontal unit tangent. At the right write $T=P(1)$ for the finite velocity and $N=i\exp(-i\,\mathrm{START}\,\pi)$. The squared operator norm of that physical frame is at most
$$s^2=\max\{1,|T|^2+|T\cdot N|,1+|T\cdot N|\}.$$
This is the row-sum bound for the symmetric two-by-two Gram matrix, augmented by the transverse unit direction. The whole initial diameter is therefore at most $b+2s(R+\sqrt{2}\sigma)$. The material comparison records its own lower margin against three tenths of this upper bound. Its outcome is available independently of termination of the terminal-image cover.
