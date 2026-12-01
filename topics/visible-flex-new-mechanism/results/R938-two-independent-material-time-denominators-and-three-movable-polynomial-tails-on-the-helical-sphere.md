# Two independent material time denominators and three movable polynomial tails on the helical sphere

This construction extends the [single quadratic material clock](R938-companion-time-identities-on-the-material-level-curves-of-a-quadratic-helical-clock.md). It preserves an actual received time edge at zero update, can remove each of its three spatially varying polynomial tails while fixing both edge endpoints, and has positions outside the single-clock class even after arbitrary common translations.

Write $q_d(t)=t+d\,t(1-t)$ and $G(s)=1+s^2$. Divide the received degree-seven numerator in the common edge parameter to obtain
$$
 Y(s,p)=L_0(p)+L_1(p)s+L_2(p)s^2+L_3(p)s^3+R(s,p)/G(s)^2,\qquad\deg_sR\le3 .
$$
The quotient and proper remainder are taken on the true Cartesian position, with the same linear coefficient operations on both spatial derivative orders. Allow independent real $\lambda_1,\lambda_2,\lambda_3$ on each edge and put
$$
 Y_\lambda=Y+\sum_{j=1}^3\lambda_j L_j(p)s^j[4/G(s)^2-1].
$$
These fields vanish identically in all material jets at $s=0$ and $s=1$. The numerator remains of degree at most seven. Setting the three parameters to one replaces each positive polynomial power by a proper rational function and gives exactly the constant quotient $L_0$. The parameters may also be varied separately by a true finite shape step. The actual dyadic source reuses the eight received positive Bernstein weights and the three exact rational linear extraction maps.

Let $m(p)$ be the position on the true material reference divided by its Euclidean norm, and choose one of the three components $m_k$. Set
$$
 a=a(p),\qquad c(p)=\tfrac12+(1+\delta/2)m_k(p)/8,\qquad
 u=q_a(t),\quad v=q_c(t).
$$
For $\sup|a|<1$ and $|\delta|\le1$, the first clock is strictly increasing and $5/16\le c\le11/16$ makes the second strictly increasing as well. Both cover their full physical edge. Write $b_j(t)=\binom7j t^j(1-t)^{7-j}$. Choose real orthonormal Cartesian vectors $e,f$, let $E=e+if$, and put
$$
 Z=Y_\lambda(u,p)+
 \frac{(u-t)V+\sum_{j=1}^{6}b_j(t)B_j(p)+4b_7(t)B_7(p)
   +\gamma t(1-t)\operatorname{Re}[E(v+i)^2]}{(1+v^2)^2}.
$$
Here $V$ is a constant Cartesian vector for that edge, the seven $B_j$ can vary independently in all three spatial components, and $\gamma$ is an independent real shape parameter. For real time the displayed numerator field is evaluated as $(v^2-1)e-2vf$; its polynomial continuation in complex time uses the same coefficients. At $a=\lambda=\gamma=B_j=0$ the entire received history is recovered. The independent numerator vanishes identically at $t=0$. At $t=1$ the only surviving change is $B_7$, because $(1+v^2)^2=4$ there, with zero first and second material derivatives. On internal edges take $B_7=0$ to preserve the common positions and both spatial derivative orders. On the terminal edge its free $B_7$ enters the whole terminal observer. The physical edge clock flat to second order at the knots retains the joined $C^2$ family. All seven independent numerator terms are proper in real $t$ at each fixed material point: the denominator has degree eight and every numerator has degree at most seven. With all three $\lambda_j=1$ the whole position has only a constant polynomial part at infinity.

## The first three singular orders, and why the new numerator degree matters

Use the complex bilinear extension of the real Euclidean dot product. Suppose there is an exact real isometry for a nonempty open interval and consider a moving finite pole $z=z(p)$ separated from the other poles with $dz\ne0$ on a material patch. All clear-denominator metric identities extend to complex time. Near this pole write $w=t-z$ and $Z=A/w^2+B/w+C(t,p)$ with $C$ analytic in $t$ near $z(p)$. At fixed time the material differential has negative powers
$$
 d_pZ=2A\,dz/w^3+(dA+B\,dz)/w^2+dB/w+O(1).
$$
The coefficient of $w^{-6}$ in the Gram gives $A\cdot A=0$. Thus $A\cdot dA=0$. The coefficient of $w^{-5}$ gives $A\cdot B=0$ and hence $A\cdot dB=-B\cdot dA$. Substituting into the coefficient of $w^{-4}$ gives exactly
$$
 (dA-B\,dz)^\top(dA-B\,dz)=0 .
$$
Where $A\ne0$, its orthogonal plane in complex three-space has radical $\mathbb C A$; its quotient by that line is nondegenerate of dimension one. Each value of $dA-B\,dz$ is null and orthogonal to $A$, so it belongs to $\mathbb C A$. Along regular level curves of $z$ the projective direction of $A$ is therefore constant.

In the cubic-numerator version the independent terms had the common factor $t(1+t^2)^2$ multiplying a real vector polynomial $C_2(t,p)$ of degree at most two. At all four distinct zeros of $1+v^2$ this scalar factor is nonzero. Work on a patch where the four new poles are all disjoint from the received ones and $dc\ne0$. The other summand is analytic there, so its contribution to $A,B$ vanishes. The root derivative is nonzero in the $c$ direction because $t(1-t)\ne0$ at these simple nonreal roots. At each root $z$, $A\cdot A=A\cdot B=0$ imply that $C_2\cdot C_2$ vanishes to order at least two: its value and derivative there are zero after removing the scalar factor and the squared simple denominator. If $C_2(z)=0$ the same two vanishings hold directly. The real polynomial $C_2\cdot C_2$ of degree at most four would have eight roots counted with multiplicity. Hence $C_2=0$ on the real line. The independently added cubic numerator in that version must vanish on such a patch for an exact solution.

The actual degree-seven field has an explicit nonzero choice satisfying all three leading orders, without approximation by compact material basis functions. With just the $\gamma$ term active it is
$$
 \frac{\gamma t(1-t)}2\left[\frac{E}{(v-i)^2}
                     +\frac{\overline E}{(v+i)^2}\right].
$$
At each pole the negative coefficients are scalar multiples of the same spatially fixed complex null vector $E$ or $\overline E$. Both $A,B$ and their material derivatives there therefore satisfy the three displayed leading conditions. The code adds the entire analytic spatial two-jet of this field and its derivative in $\delta$ before computing either contact order or principal curvature. Lower-order pole equations can involve the regular part of the full position. All three leading conditions alone leave the exact metric, global immersion, reach and amplitudes open.

## A material-chord test distinguishes the two function classes

Suppose $a,c$ are two distinct real numbers. The complex poles arising from $1+q_a(t)^2$ and $1+q_c(t)^2$ are disjoint. At a supposed common zero write $q_a=i\epsilon$ and $q_c=i\epsilon'$ with signs $\epsilon,\epsilon'\in\{-1,1\}$. Equal signs force $t(1-t)=0$ and are impossible. Opposite signs imply that $(a-c)t(1-t)$ and $t=q_a-at(1-t)$ are both purely imaginary. Writing $t=ix$ gives $\operatorname{Re}(t(1-t))=x^2$, so $t=0$, also impossible. For nonzero real $a$ there are four distinct roots: the two quadratics $q_a=\pm i$ have disjoint roots and each discriminant is nonreal. In particular a root of $1+q_c^2$ for nonzero $c$ is different from $\pm i$.

Take two genuine material labels for which $a_1,c_1,a_2,c_2$ are different and nonzero. Smooth clocks satisfying the strict real bounds exist with this property. For an explicit member of this class take $Y=X(p)+U/G(s)^2$ with a nonzero real Cartesian vector $U$, set $V=0$, and take $B_7$ nonzero at both labels on the terminal edge, with all other independent fields zero. At each of the four old poles $U$ gives a nonzero principal part. At each of the four other poles the numerator $4t^7B_7$ is nonzero by the preceding result. All sixteen poles for the two labels are distinct. Their vector difference therefore has sixteen distinct poles. For every single quadratic clock with any finite polynomial Cartesian correction of the prior type, the two-label position difference has at most eight distinct finite complex poles. An arbitrary spatially common translation cancels identically in this test. Thus the new physical class contains trajectories that no single quadratic clock and no common translation can represent. One can choose the norms of $U$ and of a constant $B_7$ arbitrarily small so that a smooth embedded sphere $X$ retains its embedding on the compact physical time interval; inclusion in that class establishes no exact isometry. The pole counts are an example for the full class, not an asserted property of any measured candidate before the relevant coefficients have been read.

## Marked all-time inequalities in the actual field

On an edge put $H=(1+u^2)(1+v^2)$. Then $Z=P/H^2$ with $\deg_t H\le8$ and $\deg_tP\le22$. Indeed the seven-degree raw numerator composed with $u$ has degree at most fourteen and acquires the other degree-eight squared denominator. The independent degree-seven numerator has degree at most fifteen after multiplication by $(1+u^2)^2$. For material indices $i,j$ write
$$
 A_i=H P_i-2P H_i,\qquad C_{ij}=H^2P_{ij}-2H(P_iH_j+P_jH_i+P H_{ij})+6P H_iH_j .
$$
The spatial derivatives are $Z_i=A_i/H^3$ and $Z_{ij}=C_{ij}/H^4$, with numerator degrees at most $30$ and $38$. The signed relative Gram inequalities have entries of degree at most $60$ and determinants at most $120$. Set $N=A_1\times A_2$. For a tangent direction $\xi$, the principal-curvature inequality for radius $\tau$ is
$$
 |N|^2|A_\xi|^4-\tau^2H^4(N\cdot C_{\xi\xi})^2\ge0 .
$$
Its time degree is at most $240$ and it is homogeneous of degree four in $\xi$. Positivity of $|N|^2$ is a separate rank condition. For a second label with data $P',H'$ use $d=P'H^2-P(H')^2$. Then the ordered two-sign ball test is
$$
 |N|^2|d|^4-4\tau^2H^4(H')^4(N\cdot d)^2\ge0 .
$$
It has time degree at most $272$; the reverse ordering uses the other source normal. The exact primal polynomials can be assembled from the same frozen material data, genuine quotient corrections, both material clocks and the independent Cartesian fields. Marked polynomial signs and finite-time samples do not give bounds on missing material points or on the difference between a rounded material input and the entire analytic surface.
