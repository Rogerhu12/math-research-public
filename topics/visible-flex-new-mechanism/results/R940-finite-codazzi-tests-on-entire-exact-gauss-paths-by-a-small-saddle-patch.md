# Exact Gauss paths meeting finite Codazzi tests by changing a small saddle patch

**Proved.** Fix a smooth closed surface with metric $g$ and Gauss curvature $K$. Let $V$ be any nonempty open subset of $\{K<0\}$. Even if the linearized tests have cokernel, the full map on the exact Gauss constraint is locally onto its compatible finite test space, by changes compactly supported in $V$. Its corrections have a square-root estimate, are continuous over a time interval, and vanish at every already solved time. In particular, close genuine endpoint forms can be joined analytically in time subject to pointwise Gauss, any fixed finite list of analytic Codazzi tests on an analytic metric, and a strict focal budget. The patch can be disjoint from the waist and both caps.

This complements [exact Codazzi with finite Gauss moments](R940-exact-finite-gauss-moments-for-whole-codazzi-movies-by-controls-at-regular-curvature-levels.md). The support mechanism here uses the indefinite determinant restricted to the tangent plane of the Gauss constraint. One saddle patch suffices.

## Test space and assertion

Use symmetric covariant two-tensors with determinant, norm and cofactor taken using $g$. Fix smooth symmetric tensors $T_i$, $1\le i\le m$, and set
$$
                 L_i(B)=\int \langle T_i,B\rangle\,dA .
$$
A compatible increment $r\in\mathbb R^m$ is one for which
$$
              \eta\cdot r=0
              \quad\text{whenever}\quad \sum_i\eta_iT_i=0
                                               \quad\text{on }V.           \tag{1}
$$
This is necessary even without the Gauss constraint for changes supported in $V$.

Let $s\mapsto B_s$ be continuous on a compact interval with values in spatial $C^\infty$, with $\det B_s=K$. Then for every continuous compatible $r(s)$ of sufficiently small supremum norm there exists a continuous spatially smooth correction $D_s$, supported in a fixed compact subset of $V$, such that
$$
       \det(B_s+D_s)=K,\qquad L(D_s)=r(s),\qquad
                          \|D_s\|_{C^k}\le C_k\sqrt{|r(s)|}.                 \tag{2}
$$
The tolerance and constants may depend on the path, patch and tests. In particular the correction preserves strict focal slack for small enough increments. No constant-rank hypothesis is made on the derivatives of the test map. By passing to an orthonormal basis in the compatible space we may assume in the proof that the only linear combination of the $T_i$ vanishing identically on $V$ is trivial. Dimension zero is immediate.

## Local charts and missing test directions

For a form $B$ with determinant $K$ define on $V$
$$
 P_B U=U-\frac{\langle\operatorname{cof}B,U\rangle}{2K}B,\qquad
 \mathcal E_B(U)=U+\left(\sqrt{1-\det U/K}-1\right)B
                       \quad (P_B U=U).
$$
The first formula projects onto the tangent plane. The second gives an increment with $\det(B+\mathcal E_B(U))=K$ for small $U$, using the exact two-dimensional determinant expansion. Use only compactly supported inputs in a fixed region with $-K$ bounded away from zero. The expansion of the tested increment is
$$
 L(\mathcal E_B(U))=L(U)+\int \rho_B(x)\det U(x)\,dA+O(\|U\|_\infty^4),
 \qquad
                  (\rho_B)_i=-\frac{\langle T_i,B\rangle}{2K}.              \tag{3}
$$
The remainder has first derivative $O(\|U\|_\infty^3)$ in the sup norm.

Fix one reference $B_*$ on the path. Consider the image $Y$ of $L$ on smooth compactly supported tangent fields at $B_*$ in $V$, and its orthogonal complement $W$. A vector $\eta$ lies in $W$ precisely when
$$
                \sum_i\eta_iT_i=\lambda_\eta(x)\operatorname{cof}B_*
                                                        \quad\text{on }V .
$$
This follows by testing local smooth tangent sections times arbitrary bumps. Then $\eta\cdot\rho_{B_*}=-\lambda_\eta$. The projections of $\rho_{B_*}(x)$ onto $W$ therefore span $W$ by (1) after the stated reduction. Select $d=\dim W$ distinct points with projections a basis. Take both signs of each vector at these points, giving columns $v_j$ for $1\le j\le 2d$.

Choose smooth compactly supported tangent fields $H_i$ whose $L$ images form a basis of $Y$, and write $H(a)=\sum_i a_i H_i$. They can be supported away from the selected points. Indeed multiplication by cutoffs avoiding sufficiently small neighborhoods changes their images arbitrarily little. For every $|z|\le 2$ one can solve
$$
                     z=L(H(a(z)))+\sum_j y_j(z)v_j,\qquad
                                     1\le y_j(z)\le A                       \tag{4}
$$
with affine $a,y$ and a finite $A$. First expand the $W$ projection in the selected basis. Represent its coefficients as differences of paired positive coefficients by adding a large constant to both sides of each difference. Then solve the remaining $Y$ equation. Empty sums and zero-dimensional factors are allowed.

In a smooth local orthonormal eigenframe write $B_*=\operatorname{diag}(b,-c)$, $b,c>0$. A tangent matrix has entries $(p,q,q,cp/b)$ in row order. Its determinant is $cp^2/b-q^2$, so both signs are possible. In each selected point neighborhood take, for each of its two signs, $m+1$ tangent controls $U_{jk}$ with that determinant sign wherever nonzero and
$$
                \int|\det U_{jk}|\,dA=1 .
$$
Take a bump times a local section of the indicated sign and rescale. The supports can all be disjoint and disjoint from the $H_i$. Choosing the neighborhoods sufficiently small gives, for any prescribed $\varepsilon>0$,
$$
   \left|\int \rho_{B_*}\det U_j(w)\,dA-v_j\right|<\varepsilon,\qquad
                     U_j(w)=\sum_k w_k U_{jk},\quad |w|=1 .                \tag{5}
$$
Indeed the determinant integrals combine with coefficients $w_k^2$. The signs were chosen so the columns in (4) have the stated orientation.

## Solving along a continuous path

First take a path staying sufficiently close in $C^0$ to $B_*$. All tangent inputs above are replaced by their projections $P_{B_s}$. By continuity, the error in (5) with the projected inputs and $\rho_{B_s}$ is below $2\varepsilon$. The projected $H_i$ give tested vectors within $\varepsilon$ of their original ones.

Write $t=|r(s)|$. On $t>0$, for each $j$ choose a continuous unit $w_j(s)$ satisfying
$$
                  |L(P_{B_s}U_j(w_j(s)))|\le\varepsilon\sqrt t.            \tag{6}
$$
The matrix applied to $w_j$ has $m$ rows and $m+1$ columns. On each interval component of $t>0$ take a locally finite subdivision on whose individual subintervals the variation of this matrix is at most $\varepsilon\min\sqrt t/3$. Such subdivisions follow by exhaustion by compact intervals. Choose unit kernel vectors at the nodes with neighboring scalar products nonnegative, orienting successively in each direction from one node. Linear interpolation followed by normalization proves (6), as the interpolating norm is at least $1/\sqrt2$.

For $|z|\le2$ use the tangent input
$$
          U_s(z)=t P_{B_s} H(a(z))+
               \sqrt t\sum_j\sqrt{y_j(z)}\,P_{B_s}U_j(w_j(s)).
$$
Divide (3) by $t$. The first group contributes $L(H(a(z)))$ up to $O(\varepsilon)$ in its linear part and $O(t)$ in its quadratic part. The second group contributes $O(\varepsilon)$ in its linear part by (6), and $\sum_j y_j(z)v_j$ up to $O(\varepsilon)$ in its quadratic part by (5). There are no mixed quadratic terms between groups or columns, by the disjoint supports. All estimates hold for first derivatives in $z$ as well, since (4) is affine with $y_j\ge1$. The remainder after division is $O(t)$ with first derivatives by (3). Consequently
$$
                \frac{L(\mathcal E_{B_s}(U_s(z)))}{t}=z+E_s(z),\qquad
                      \|E_s\|_{C^1}\le C\varepsilon+C't .                   \tag{7}
$$
Here $C$ depends only on (4) and the dimensions. First choose $\varepsilon$ small, then fix the controls and the neighborhood of $B_*$, then choose the upper bound on $t$ small enough for the entire error to be below $1/2$. The constant $C'$ can depend on the chosen controls.

The map $z\mapsto r(s)/t-E_s(z)$ contracts the ball into itself. The fixed point is continuous wherever $t>0$. Its exact output $D_s=\mathcal E_{B_s}(U_s(z))$ satisfies (2) by the explicit formulas with bounded coefficients. At zeros set $D_s=0$. This is continuous in every spatial $C^k$ because the controls are fixed smooth functions and the original family has bounded spatial $C^k$ norms. The smallness condition in sup norm needed to run the construction uses no higher derivatives.

For an arbitrary path, cover the parameter interval by finitely many open subintervals on each of which the path stays inside one such neighborhood with room to spare. Use a subordinate continuous partition of unity $\chi_\nu$ with compact supports in these subintervals relative to the original interval. Correct $\chi_\nu r$ successively, always projecting at the current form. At each step one can work on a closed subinterval containing the corresponding support and extend the correction by zero. The finite sum of sup norm estimates keeps the inputs inside the chosen neighborhoods for small enough $\sup |r|$. Higher spatial norms stay bounded by induction using the same formulas. Linearity of the tests gives the exact sum, proving (2).

## Close endpoints and analytic time

Suppose the surface is connected and $B_0,B_1$ are smooth with determinant $K$. Assume $B_0$ never vanishes as a matrix, automatic when zero is a regular value of $K$. Assume also that any linear combination of the $T_i$ vanishing on $V$ vanishes globally. For example, this holds for analytic tensors on an analytic surface. For $\delta=\|B_1-B_0\|_\infty$ sufficiently small, one can join the endpoints under pointwise Gauss with
$$
                    L(B_s)=(1-s)L(B_0)+sL(B_1) .                            \tag{8}
$$
The distance in sup norm from the affine path is $O(\delta\sqrt{s(1-s)})$. A constant path suffices for $\delta=0$.

Indeed let $A_s=(1-s)B_0+sB_1$. Then $\det A_s=K-s(1-s)\det(B_1-B_0)$. Using the Frobenius norm, solve
$$
 q_s |A_s|^2+q_s^2\det A_s=s(1-s)\det(B_1-B_0)
$$
for the small root. It exists uniformly since $|A_s|$ is bounded below. The field $\widehat B_s=A_s+q_s\operatorname{cof}A_s$ has exact determinant and differs from $A_s$ by $O(\delta^2 s(1-s))$. Now $r(s)=L(A_s-\widehat B_s)$ satisfies (1). All the forms $\widehat B_s$ lie close to $B_0$, so the single-neighborhood proof applies with a tolerance independent of small $\delta$. This proves (8).

One can in addition take the path real analytic in time after $s=\sin^2\tau$, $0\le\tau\le\pi/2$. In the single-neighborhood construction use $t=C_0\delta^2s(1-s)$ with $C_0>0$ chosen so $|r|\le t$. Here $\sqrt t=\sqrt{C_0}\delta\sin\tau\cos\tau$ and $r/t$ extends analytically through the endpoints by the small-root formula. The matrices in (6) are now analytic in time and have exact analytic unit kernel vectors on the interval. To see this, take a nonzero minor of maximum possible rank and extend the selected columns by one more. In these columns take the vector of alternating maximal minors of the selected rows, zero in the other columns. It belongs to the full kernel by maximality. Its isolated common zeros on the compact interval are removed by dividing out their common orders before normalization. Rank zero throughout allows a constant vector. With these choices the second group's linear term in (7) is identically zero, and all terms after division by $t$ extend analytically, by the convergent square-root expansion for the compactly supported controls. The contraction bound persists to the endpoints. The implicit function theorem gives analytic dependence of the fixed point, hence of the path in every spatial $C^k$ norm.

For Codazzi take
$$
         T_i=\operatorname{cof}(\operatorname{sym}\nabla X_i)
$$
for finitely many smooth vector fields $X_i$. The cofactor is self-adjoint as a linear operation on symmetric tensors. Integration by parts on the closed surface gives $L_i(B)=-\int\langle X_i,\operatorname{div}\operatorname{cof}B\rangle\,dA$. Thus genuine endpoints give zero in (8) throughout. On an analytic metric it suffices to choose analytic $X_i$. The close-endpoint construction makes a global determinant adjustment of order $\delta^2$ before using the saddle patch. For a pre-existing exact Gauss path with small compatible tested defects, (2) uses only that patch, preserving any waist and polar data outside it.

The estimates here depend on the chosen finite tests. They give no uniform limit as their number increases. Pointwise Codazzi, global integration to an embedding and distant normal separation require further arguments.
