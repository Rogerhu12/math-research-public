# The spatial frames and curvatures of one closed-angle annulus

At the original R607 metric take the [exact spatial closure](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md), with the direction and center chosen there. This is a single closed-angle input, not the original approximate Cauchy data. On this very immersion one has the following strict bounds. Differences use the **same physical angle** and the underlying R607 approximate scalar as reference. The two columns include both true turn boxes. All position and full-frame comparisons hold for the unrolled reference angles $|\theta|\le 3\pi$. The curvature and scalar comparisons are periodic.

| Quantity on the entire leg | South | North |
|---|---:|---:|
| Maximum error $E$ in either real characteristic speed | .000351318 | .000087058 |
| Positive lower bound for $d$ everywhere | .1884127 | .1913142 |
| Lower bound for $d$ on the root box | .4209052 | .8412870 |
| Difference $|d-d_A|$ | .0101443 | .0054420 |
| Angular shape entry $|\Delta Q|$ | .055993 | .007641 |
| Mixed entry $|\Delta P|$ | .026661 | .001976 |
| Radial entry $|\Delta S|$ | .012684 | .002879 |
| Physical shape-operator difference in operator norm | .082571 | .006047 |
| Support-frame coordinates $Z$ in Euclidean norm | .00050907 | .00004430 |
| Squared-radius scalar $|v-v_A|$ | .00008210 | .000019502 |
| Integrated absolute angular speed along a $c$ path | .15014 | .19870 |
| Angular connection defect of the radial reference frame | $1.83\,10^{-8}$ | $1.334\,10^{-7}$ |
| Orthogonal frame difference in operator norm | .00018840 | .00001626 |
| Euclidean position difference | .000030854 | .000007632 |

The $S,P,Q$ entries are the physical second form in the orthonormal material frame times $w$, in the negative signed support convention. Denote the orthogonal three-frame of the true solution by $R$, the original off-equation angular development from zero at the middle followed by its actual radial connection at each fixed angle by $R_A$, and compare $X=Rz$ to $X_A=R_A z_A$. Here $z$ has third coordinate $-\sqrt W$ and the true origin is the one selected in the closure proof. Use the shared starting orthogonal frame. The reference $X_A$ need not have exact angular period.

## Equal-angle control up to the roots

Use the common partition and the simultaneous $E,L,\bar q,d$ comparisons of the [two-root theorem](../notes/2026-12-10-e68bc6c3-R634-one-physical-zero-gauss-graph-between-the-two-actual-turns.md). The launch bounds are $E<5\,10^{-8}$, $Z<7\,10^{-7}$, $|d-d_A|<4\,10^{-8}$. Start $\bar q/\bar q_m$ at 1 and $L/\bar q_m$ at the lesser of $5.08$ and the reference middle bound $L_{A,\rm hi}/\bar q_{A,\rm lo}$ plus $.000002$. Indeed the changes in speed derivatives are bounded by $(3.5+.396\cdot5)10^{-7}$ in the closure proof. Multiplication by $1.977$ and adding $2.569(4\,10^{-8})$ costs less than the stated increment. This uses the supremum of $|d\,\partial_\theta s_i|$ at launch, with the new density in its own coordinate. The $E,L$ upper estimates and $d$ lower estimate thus apply without the wider open-box loss.

Write $P_{\rm sp}=s_+s_-$ to distinguish that product from the mixed entry. Along the actual path $\theta'=c$, one has
$$
 D_c d=d c_\theta-uP_{\rm sp} d.
$$
Along the reference path the corresponding formula has an additive term of magnitude bounded by
$$
 b_d=d_A |F_A|\left(u/|C_A|^2+|p_A|/(|C_A| W_A)\right).
$$
This follows by taking the half-difference of the two reference forcing terms in the two-root theorem and dividing by $\sqrt k$ on the open leg. Here $C_A,M_A$ are the original scalar Hessian entries in that theorem, $p_A$ the radial first derivative, $k=u'>0$. The continuous bound has no singular endpoint factor. Moving instead along the true path costs at most $E|(d_A)_\theta|$. With $m_0$ bounding both reference speeds and $p_*$ bounding $|P_{\rm sp}|$, it follows that an upper difference $D_d$ can be advanced over a cell of length $h$ by
$$
 \left[D_d+h\left(
 L/\bar q + d_A |(c_A)_\theta|
 +E|(d_A)_\theta|+b_d+u d_A E(2m_0+E)\right)\right] e^{hu p_*}.
$$
All right-hand quantities in the increment use whole-cell upper bounds. Use $|p_A|\le2.65$, $|C_A|\ge .386$. This comparison works in either direction, since $|d c_\theta|\le L/\bar q$. Where the full cell has $k_{\rm lo}>0$ also take the minimum with $E/\sqrt{k_{\rm lo}}$. The propagation without that minimum is needed, in particular, on the last cell. No pointwise estimate at a root divides by its zero speed separation.

## Shape entries and skew cancellation

In real physical frames
$$
 Q=1/d,\qquad P=-c/d,\qquad S=c^2/d-kd .
$$
The same formulas at the reference hold with the addition to $S_A$ of $b_A=w^2 F_A d_A/W_A$. In particular $|b_A|\le w|F_A|/(\sqrt{W_A}|C_A|)$. These formulas give the cell estimates
$$
 D_Q=D_d/(d_A d),\quad D_P=E/d+|c_A|D_Q,\quad
 D_S=E(2|c_A|+E)/d+c_A^2D_Q+kD_d+|b_A|.
$$
Use the larger of $D_Q+D_P,D_S+D_P$ divided by the lower $w$ for the physical operator. One must take this maximum on each separate cell before taking the supremum.

For the real frame and position comparison avoid integrating $D_Q,D_S$ separately. The two angular velocities of the frame along the **same** path $\theta'=c$ are the axial vectors with entries $P+cQ,-S-cP,cu$ in the convention of the closure proof. In the second entry the quadratic term cancels on the true field. The two nonzero differences therefore have bounds $E/d_A$ and $(\sqrt k+|c_A|/d_A)E+|b_A|$ by the speed difference. An upper bound on the operator norm difference of the skew generators is
$$
 \Omega=E\sqrt{(\sqrt k+|c_A|/d_A)^2+1/d_A^2}+|b_A|.
$$
This holds up to the true roots by continuity. The two coordinate vectors $z$ satisfy the same affine driving term $w(e_1+c e_2)$ there, including for the reference since its scalar determines its own Hessian connection. Advance $Z$ by $2.70 h\Omega$ using $|z_A|<2.70$ and real orthogonality. Initialize the scalar height bound by $2.70 Z_m+Z_m^2/2$ and add $h w\sqrt{1+(|c_A|+E)^2}\,Z$ using the updated $Z$. The upper angle variation is advanced by $h(|c_A|+E)$.

## Spatial placement on the unrolled interval

Although $R_A$ solves its radial equation exactly, the angular equation has a defect. At the middle this defect is zero by the definition of $R_A$. Its transport in the radial direction is the connection curvature inserted in the angular derivative, with homogeneous skew evolution. By the identity in the closure proof its norm is therefore bounded by $B$ obtained by accumulating
$$
                  h\,2.70 w^2 |F_A|/W_A^{3/2} .
$$
This estimate applies to the whole universal angle line. In particular the defect of the angular derivative of $X_A$ from $wR_A e_2$ is at most $2.70 B$, while its radial derivative is $w R_A e_1$ exactly. All formulas also follow by integrating the equations on each smooth time element, since the matched scalar jets give continuous connection coefficients across the faces.

Every true path ending at $|\theta|\le3\pi$ starts at $|\theta|<11$ since the computed variation is below 1.5. On the entire starting interval the actual angular curvature correction has pair norm below $10^{-8}$. The middle-frame difference is thus at most $11\,10^{-8}$. The middle position difference is bounded by $2\cdot11^2\,10^{-8}/2+5\,10^{-8}<1.27\,10^{-6}$, including the origin shift. Advance upper bounds $D_R,D_X$ on the spatial differences in this order, always using updated right-hand bounds,
$$
 \begin{aligned}
 D_R&\gets D_R+h\{\Omega+(|c_A|+E)B\},\\
 D_X&\gets D_X+h\{w\sqrt{1+(|c_A|+E)^2}\,D_R+2.70(|c_A|+E)B\}.
 \end{aligned}
$$
The first line uses variation of constants along the same $c$ path and orthogonality on both sides. The second integrates the actual spatial velocity along that path. In particular the two coordinate and frame errors are not directly added when bounding the ambient position.

The [reproduction program](../notes/r508_physical_material_integral/r634_spatial_curvature_tube.py) takes the same three arguments as the integer comparison of the two-root theorem, including the hash-pinned 3484-by-24 physical slope enclosure. It uses that comparison's outward arithmetic and its partitions. The additional zero-based data columns used for the new estimates are 6, 7 for the two physical angular derivatives, 9 for the lower squared support and 20, 21 for the suprema of $|c_A|,d_A$. Run 48630958597, job 149454440095, CPython 3.12 and NumPy 2.3.5, produced standard output including final LF with SHA256 d946a6d2c9ef5a0f813e227c0eeef5dc8eb016acdf19e3b69281b227ba287a68. The printed snapshots only sample cumulative bounds. The table above uses every refined cell.

The estimates compare one actual immersion with an off-equation development. Angular periodicity holds for the first by construction. Injectivity, a complete match on the two positive sides, prescribed characteristic phase and the geometry of a resulting closed moving family require additional arguments.
