# Higher polar Wronskians and two independent real phases of the elliptic bending

Consider the threefold elliptic material of [the actual third- and fourth-order continua](R935-the-true-elliptic-threefold-cubic-and-two-fourth-order-spatial-continuations.md). The coordinates on the circular auxiliary meridian are $v=z^2$, $U=b+(1-b)v$. Its true regular ground is $b_{3,*}$. Binary geometries and finite fitted fields are always identified separately.

## A finite nonresonance test with two regular ends

For each positive integer $k\ge2$, the even meridian null equation $a''+(k^2-1)(\rho''/\rho)a=0$ becomes, after writing $a=(1-v)^{(k+1)/2}A(v)$,
$$
4v(1-v)U^2A''+[2(1-v)-4(k+1)v]U^2A'
+[-k(k+1)U^2+(k^2-1)b(1-b)(1-v)-2(k^2-1)(1-b)vU]A=0 .
$$
Call its three coefficients $P,Q,R$. At $v=0$ the exponents are $0,1/2$. Exactly the analytic one represents an even meridian. At $v=1$ the factored exponents are $0,-k$. Exactly the analytic solution gives the admissible field at the polar disk. At either regular singular end use the inward variable $x$. There $P(0)=0$, $P_1>0$, $Q_0>0$ after the orientation change. Normalizing $A(0)=1$, comparison of the $x^n$ coefficient determines $a_{n+1}$ by division by $(n+1)(nP_1+Q_0)$. At an ordinary center the next coefficient $a_{n+2}$ divides by $(n+1)(n+2)P_0$. This uniquely determines both needed analytic germs. The ODE also follows directly from the elementary coordinate substitution, so no spectrum of a finite stiffness matrix enters this test.

Here is a directed finite termination criterion for each local Taylor tail. At an ordinary center choose $r>x>0$ and $N\ge2$ such that
$$
\sum_{j\ge1}|P_j|r^j+
\frac{\sum_j|Q_j|r^{j+1}}{N+2}+
\frac{\sum_j|R_j|r^{j+2}}{(N+1)(N+2)}<P_0 .
$$
At a singular center use
$$
\sum_{j\ge2}|P_j|r^{j-1}+
\frac{\sum_{j\ge1}|Q_j|r^j}{N+1}+
\frac{\sum_j|R_j|r^{j+1}}{N(N+1)}<P_1 .
$$
All absolute bounds are outward and the right hand sides are lower endpoints. In the first recurrence divide by $(n+1)(n+2)P_0$. In the second use $(n+1)(nP_1+Q_0)\ge n(n+1)P_1$. The remaining powers of $r$ are exactly those displayed. Thus a weighted maximum $M$ of the last retained coefficients $|a_i|r^i$, taken over at least the full recurrence span, inductively bounds the entire omitted tail from row $N$. If $n_0$ is the last retained index and $t=x/r$, summation of the geometric series bounds the value and derivative errors by
$$
M t^{n_0+1}/(1-t),\qquad
(M/r)t^{n_0}(n_0+1-n_0t)/(1-t)^2 .
$$
This also proves convergence independently of the formal coefficient construction. The ODE has a positive leading coefficient at every ordinary center used. At a shorter step the same initial interval solution can continue from its new regular center. Each transported line may be divided by a component only when its interval omits zero, retaining exact projective homogeneity. At $v=1/2$ both analytic lines have been propagated in their inward variables, so the determinant up to a nonzero sign and independent factors is $a_L a_R'+a_L' a_R$. A certified interval avoiding zero excludes an even regular kernel throughout the entire saved $b$ bracket.

Apply this to precisely the previously unchecked frequencies. The even $2,4,6,8$ channels use the earlier exact threefold isolation and signed gaps. The frequencies $k=5,7$ here have even meridian parity. On the half-meridian the center condition is Neumann. Write $Q_k(v)=\int (|v'|^2-(k^2-1)(\rho''/\rho)v^2)$. The earlier frequency-eight one-point estimate on its codimension-one subspace gives the bound $(k^2-1)M<1$ also for $k=5,7$, since $63M<1$. Their second eigenvalues are therefore positive. The regular threefold ground $a_3$ satisfies $Q_3(a_3)=0$ and belongs to the common energy form domain. Consequently $Q_k(a_3)=(1-(k^2-1)/8)\int |a_3'|^2<0$ for either $k$. Their first eigenvalues are negative and zero is excluded in the required even sector. The remaining cubic channels requiring a new check are $9,11,13$. The remaining fourth-order channels are $10,12,14,16,18$. Frequency one in the reduced homogeneous equation is $f''=0$. Its two solutions reconstruct rigid translation and tilt and are regular at both poles. A compactly supported meridian right hand side has a twice integrated particular with affine ends. At zero frequency the angular equation determines the radial displacement, the radial equation determines the vertical displacement up to a constant, and the mixed equation vanishes by the fixed reflection.

For the regular solvability assertion one can subtract true analytic particular fields near each pole before the meridian solve. In a polar graph with definite Hessian, the scalar compatibility equation for the normal graph correction has principal part $\operatorname{cof}(D^2 F):D^2w$, where $F$ is its reference height. Analytic local existence with Cauchy data on a noncharacteristic line is the polar construction of the earlier meridian result. Once $w$ has been chosen the planar symmetric-gradient equation can be integrated on the disk. Project the resulting particular to the prescribed harmonic, and subtract a collar cutoff. The remaining forcing is compactly supported toward the pole. The regular Sturm boundary problem is Fredholm (the singular end is limit point for these $k$, and the finite interval energy form has compact resolvent). A nonzero Wronskian gives an invertible signed channel. At $k=3$ solvability is orthogonality to the calibrated ground, exactly the earlier cubic work. The regular homogeneous pole solution is analytic after the polar factor. Adding the local analytic particular returns a smooth Cartesian field. Its ODE is analytic on the open meridian, hence the resulting true solution is analytic there as well.

Consequently, **if** the two directed elliptic cubic signs produce a compatible $q_*$ and the remaining Wronskians strictly exclude zero, there exist actual smooth whole-sphere $V,W_2,W_3,W_4$ with common reference at the true $b_{3,*},q_*$. The third frequency is absent from the fourth forcing. The Euclidean polynomial position then has full Gram defect $O(t^5)$ uniformly in all material labels. Its nonzero first threefold moment gives a changing image near zero. This finite-order assertion does not give the required material amplitude or a sequence converging at that amplitude. A failed interval test establishes neither resonance nor rigidity.

## The two phase-resolved fifth-order works

Let the real first speed have phase $\alpha$, so its radial part is $a(z)\cos(3p-\alpha)$. Choose all particular solutions by a fixed rotation-equivariant linear gauge on the circular auxiliary operator and orthogonality to its kernel on every resonant channel. One may define the projected inverse even away from cubic compatibility. In the genuine equation at a compatible parameter the projection leaves the forcing unchanged. With these choices $W_j$ is homogeneous of degree $j$ in the two first-speed amplitudes and of degree $j-1$ in $P$. This follows by induction from $\mathcal L_X W_j=-\sum_{i=1}^{j-1}dW_i^\top P\,dW_{j-i}$ with $W_1=V$. In particular the fifth-order source is the negative of
$$
dV^\top P\,dW_4+dW_4^\top P\,dV+
dW_2^\top P\,dW_3+dW_3^\top P\,dW_2 .
$$
A complex threefold component from five first amplitudes and four matrix factors must satisfy $3j+2h=3$, $j\in\{-5,-3,-1,1,3,5\}$, $|h|\le4$. Only $j=-1,1,3$ occur. For the two noncentral weights $h=\pm3$, exactly three matrix factors are horizontal traceless and one has zero weight. In axes aligned with the ellipse, reflection makes the coefficients real. In a frame rotating with the first phase, the fifth-order complex stress therefore has the form
$$
D_0+q^3[D_-e^{-2i\alpha}+D_+e^{2i\alpha}]
$$
up to the global choice of conjugation of the complex work. The reflection axes $\alpha=0,\pi/2$ each kill the perpendicular work. They can have different parallel works. This does not assume that the two real numbers differ or that either is zero. Common rigid fields or arbitrary non-equivariant homogeneous additions were not used in this statement.

Both choices are genuine velocities on **the same elliptic material**. Swap the horizontal auxiliary axes in $P$, change material bearing by $p\mapsto p+\pi/2$ and rotate the resulting Euclidean vectors back by $-\pi/2$. This returns the reference position exactly. For a positive harmonic $k$ the horizontal field becomes $i^kP_+\zeta^{k+1}+i^{-k}P_-\bar\zeta^{k-1}$ and the vertical field $H\Re(i^k\zeta^k)$. The meridian, inverse transposed affine factor and regular two-jets must all be carried by the same transformation. The two velocities are independent at the circular auxiliary ground. Their finite polynomial realizations are tested separately on both physical legs with the complete spatial fields free in the subsequent solve.

## A targeted lower endpoint and the next actual positions

At $q=0$ only the constant and sixth harmonics contribute. Keep the strict positive upper endpoint from the preceding official result. For the unresolved lower endpoint the sole secondary unknown is the sixth harmonic. Retain the old $W$ among candidate trials. Writing $S=1-z^2$, $J=-(k+1)zW+SW'$ and $L=S^2\rho''/\rho$, its full linear contribution to the strong weak-residual numerator is
$$
S^{(k-2)/2}\left[(k^2-1)LW-(k-1)zJ
  + S\{- (k+1)W -(k+3)zW'+SW''\}\right].
$$
This follows by differentiating $S^{(k-2)/2}J$ in the earlier residual formula. Fit this linear equation over the whole meridian by even Chebyshev polynomials. A separate set of points chooses the trial for directed verification. Any such trial is admissible. The original positive endpoint and the genuine bracket and signed inverse bounds are reused exactly.

There is also a sharper a posteriori estimate. On $0\le z\le1$ a test field vanishes at one, hence $|v(z)|\le\sqrt{1-z}\|v'\|_2$. For the residual $\int v{\cal U}/\sqrt S$ this bounds its dual norm by $\int|{\cal U}|/\sqrt{1+z}$. For the output functional $\int(S^{3/2}\alpha v'+\sqrt S\beta v)$ the dual norm is at most
$$
\left(\int_0^1 S^3\alpha^2\,dz\right)^{1/2}
  +\int_0^1 \sqrt{S(1-z)}\,|\beta|\,dz .
$$
The absolute contribution of the sixth-mode trial error over both halves is bounded by twice the product of these two norms and the previously proved inverse bound. A single strict negative lower endpoint together with the stored positive endpoint gives the previously stated directed interval for the true $q_*$. All signed quantities refer to the true differential equation even if the selection of the trial was done numerically.

For the finite bodies we first change the third- and fourth-order spatial fields on the real noncircular tensor. A weighted mixed Gauss and near-pole grid fits the full normalized meridian, mixed and angular rows. At $k=3$ a linear condition sets the field's discrete pairing with the original infinitesimal bending to zero. This controls the arbitrary resonant component that can feed into the fourth order. Every field is a single global Cartesian polynomial times the proper polar powers. The independent sphere mesh reports the size, location and full matrix of every coefficient through order five. The saved H71 fourth-order defect $1.77248605$ is the comparison for the aligned case. The independent quarter-phase fit uses its own actual two-jets. Each physical branch retains its own endpoint diameter, registrations and ordered contact measurements.
