# A directed two-column test using the verified count of possible small singular values

Use the square two-cap physical nodal Schur $B$ in the [material count](2026-12-06-e68bc6c3-R487-low-schur-complete-material-border.md). Its $H^1$-plus-Euclidean Hilbert norms use the physical angle, with $\delta\eta$ scaled by $1/16$. All radial zero-nodal directions have already been eliminated in $B$. Write its singular values in increasing order and use $g=.00295925$ or $.00167385$ as the proved lower bound for the third. For actual orthonormal two-frames $R,L$ in the two Hilbert spaces set
$$
 C=L^* B R,\qquad e_R=\|B R\|,\quad e_L=\|B^*L\|.
$$
Then
$$
 \sigma_1(B)\ \ge\ \sigma_1(C)-e_Le_R/g. \tag{1}
$$
To see this, project onto the exact left and right two-dimensional small singular spaces; in a tie choose compatible singular frames. On the complementary space $\|(I-P_R)R\|\le e_R/g$. Thus the high contribution to $C$ has norm at most $e_Le_R/g$. The remaining compression factors as $L^*P_L$ followed by the two-dimensional exact low singular block and $P_RR$. These outside factors are contractions, so each ordered singular value of that remaining matrix is at most the corresponding singular value of the exact low block. Subtraction by the triangle inequality proves (1).

For closer trial frames price the *off-diagonal* errors instead:
$$
 \epsilon_R=\|BR-LC\|,\qquad \epsilon_L=\|B^*L-RC^*\|.
$$
If $c=\|C\|<g$, projection of both equations onto the complementary true singular spaces gives
$$
 a_R=\|(I-P_R)R\|\le (g\epsilon_R+c\epsilon_L)/(g^2-c^2),\quad
 a_L=\|(I-P_L)L\|\le (g\epsilon_L+c\epsilon_R)/(g^2-c^2).
$$
The high part of $C$ then costs at most
$$
 \min\{(c a_L+\epsilon_R)a_L,\ (c a_R+\epsilon_L)a_R\}.
$$
For example $(I-P_L)BR=(I-P_L)(LC+E_R)$ and the high component of $L$ has norm $a_L$. One may also retain the cheaper of (1) and this off-diagonal price. A material singular-vector design and its dyadic rounding still need true directed field and source prices to apply either inequality.

[Direction selection on the original physical grid](2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs) computes new point samples of the weak physical rows using the verified final state artifact, including the two raw cap Jacobians, center and physical Möbius amplitude, the $\eta$ and fixed KW columns and the third compact-metric source. Two-point quadrature is performed on the common refinement of the 19,601 elements and the original 7,232-node clock. [The weighted inverse-direction calculation](2026-12-06-e68bc6c3-R487-low-schur-select-directions.py) uses the exact mathematical $H^1$ P1 mass formula and both Euclidean border weights. In floating point $M=TT^*$, so the singular vectors of $T^*B^{-1}T$ are converted by $T^{-*}$ to physical right directions and dual tests. Its four smallest singular values, angular/meridional energy masses, parameter components, scalar gauge values and left pairings with all three physical columns are diagnostics only. Any local runner vectors are disposable design choices. Their hashes bind a later directed check without publishing reproducible arrays.
