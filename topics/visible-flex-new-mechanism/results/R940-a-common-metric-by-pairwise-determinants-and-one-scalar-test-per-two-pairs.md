# An exact common metric from pairwise matrix differences and one scalar inequality per two pairs

**Proved.** At any one material point of a continuous motion, all material directions and the unknown tensor can be eliminated. The resulting tests use only differences of two $2\times2$ matrices. This makes an exact test available even at a projected-center stopping error comparable with the last available margin in the five-position search.

Let $\mathcal A$ be a nonempty compact set of positive definite $2\times 2$ real symmetric matrices, in one fixed tangent frame. For $0\le e<1$ put $T=(1+e)/(1-e)$. Write
$$
             h(A,C)=\sqrt{\det(TC-A)} .
$$
There is a single positive tensor $g$ with $(1-e)g\preceq A\preceq(1+e)g$ for every member if and only if both tests below hold.

1. For every ordered pair $A,C$ require $TC-A\succeq0$. Use $h$ only after this test.
2. For $A,B$ and $C,D$ any two unordered pairs, require
$$
 T^2\det(A-B)\det(C-D)\ \le\
           \big(h(A,D)h(B,C)+h(A,C)h(B,D)\big)^2.                    \tag{1}
$$
One must allow overlaps of the pairs, and separately use either pair in the numerator. One may skip a test (1) whenever either pair is comparable in the Loewner order.

For strict error below a **positive** $e$ use positive definiteness in test 1 and strict inequality in (1) for the retained pairs. On a compact material surface and compact time interval with jointly continuous fields, these strict tests at every material point suffice for one smooth common metric at strict tolerance. This statement allows a previously unspecified metric to be chosen. It does not supply refinement at one frozen metric.

## Eliminating the directions

Use the [four-direction dual of R938](./R938-four-tangent-directions-determine-the-obstruction-to-any-common-material-metric.md) and the [crossing-pair description](./R940-two-crossing-chords-of-material-projectors-or-one-shared-ray-attain-the-exact-two-dimensional-common-metric-dual.md). A shared line gives exactly test 1. For two columns $x,y$ on the numerator side absorb the square roots of the two weights into their lengths. Write $w,z$ for the denominator columns, with weights absorbed in the same way. The only balance is
$$
          [x\ y][x\ y]^t=[w\ z][w\ z]^t.
$$
In the invertible case the two matrices differ by right multiplication by an orthogonal matrix. In rank one all nonzero columns are parallel, and test 1 suffices. Conversely every choice of $x,y$ and a right orthogonal matrix provides such a balance, normalized when needed by dividing both sides by the common nonzero trace. Therefore the four-time requirement is exactly
$$
      x^tAx+y^tBy\le T(w^tCw+z^tDz)                                 \tag{2}
$$
for all $x,y$ and right rotations, since a column sign has no effect. If $A\preceq B$ replace both numerator matrices by $B$ and use test 1 on the two denominator matrices, applying the balance. The other comparabilities work in the same way.

In block coordinates the matrix of the right side minus the left side of (2) is
$$
        K(u)=\operatorname{diag}(E,F)+(rr^t)\otimes T(C-D),
        \qquad E=TD-A,\quad F=TD-B,\quad
        r=(\sqrt u,\sqrt{1-u})^t,\qquad 0\le u\le1 .
$$
This corresponds to $w=\sqrt u\,x+\sqrt{1-u}\,y$ and $z=-\sqrt{1-u}\,x+\sqrt u\,y$. Changing the off-diagonal sign is orthogonal conjugation. Thus positive semidefiniteness on this interval checks every angle.

Set $p(u)=\det K(u)$. For invertible $E,F$, factoring out the block diagonal and interchanging the two rectangular factors under the determinant gives
$$
 p(u)=\det E\det F\,\det\big(I_2+T(C-D)(uE^{-1}+(1-u)F^{-1})\big).
$$
The rectangular identity follows by taking either block Schur complement of a matrix with identity diagonal blocks and the two factors off-diagonal with opposite signs. Consequently $p$ is quadratic or lower with leading quadratic coefficient
$$
 a=T^2\det(C-D)\det(F-E)=T^2\det(C-D)\det(A-B).
$$
Here we used $E^{-1}-F^{-1}=E^{-1}(F-E)F^{-1}$. The resulting polynomial identity extends without any invertibility hypothesis. With $p_0=h(A,D)^2 h(B,C)^2$ and $p_1=h(A,C)^2 h(B,D)^2$ it reads
$$
                 p(u)=(1-u)p_0+u p_1-a u(1-u).
$$
Nonnegativity of this determinant gives exactly (1), since the infimum of $p_0/u+p_1/(1-u)$ on the open interval is $(\sqrt{p_0}+\sqrt{p_1})^2$, also when an endpoint value is zero.

## Sufficiency and equality cases

If the pairwise matrices are positive definite and (1) is strict on the retained tests, $K(0)$ is positive definite and the determinant never vanishes. Thus $K(u)$ stays positive definite. For the non-strict case increase $T$ to any $T'>T$. Each pair matrix becomes positive definite. Moreover
$$
         \frac{h(A,C)}{\sqrt T}
               =\sqrt{\det(\sqrt T\, C-A/\sqrt T)}
$$
increases strictly since the matrix in the last determinant increases strictly from a positive semidefinite one. Hence the sum of products on the right side of (1) before squaring, divided by $T$, increases strictly. This proves strict sufficiency at every $T'>T$, so $K(u)$ is positive semidefinite at $T$ by passage to the limit. This handles singular cases where testing a determinant in isolation would be unsafe. The dual now gives the pointwise assertion. In the strict case compactness of the time set, rotations and normalized column pairs gives a uniform strict margin in (2) at a fixed material point. A local smooth constant-in-frame choice and a partition of unity as in R938 give the global assertion. Necessity of the strict tests follows by first lowering the tolerance slightly at the point and applying the same monotonicity.

If a four-direction test binds **above** the pair maximum, the optimizing tensor at this material point is unique and can be recovered without fitting. Put
$$
    u_*=\frac{\sqrt{p_0}}{\sqrt{p_0}+\sqrt{p_1}} .
$$
Both endpoints are positive. At equality in (1) the determinant vanishes at this interior $u_*$. Take any nonzero real null vector $(x,y)$ of $K(u_*)$ and take the corresponding $w,z$ as above. The two numerator columns must be independent since rank one would give strict inequality by the strict pairs. For any feasible $Y=(1+e)g$ the decomposition of the slack in (2) into the four nonnegative terms from $Y-A,Y-B,TC-Y,TD-Y$ forces each term to vanish. Thus
$$
          Y=[Ax\ \ By][x\ \ y]^{-1},\qquad Yw=TCw,\qquad Yz=TDz.
$$
For a compact set, at the minimal tolerance above the pair maximum some such test must bind, by compactness and the strict criterion.

## Use at finite precision and on spatial elements

No square roots are required for deciding (1) on exact rational matrices. If $a-p_0-p_1\le0$ accept, and otherwise check $(a-p_0-p_1)^2\le4p_0p_1$. For strict tests use the corresponding strict comparison after treating a zero difference separately. One may equivalently use $(1+e)C-(1-e)A$ in all determinants defining $h$, replacing the left factor $T^2$ in (1) by $(1-e^2)^2$. In this version all signed differences are directly at the strain scale. Every test uses a common tangent frame, with the same determinant scaling on both sides under a change of that frame.

For five instantaneous matrices this requires at most 100 comparisons (1) after the ordered-pair check. More generally, suppose that on a spatial cell the tensors of every pose are given by nonnegative combinations of corresponding control matrices with the same scalar weights for all poses. The weights need only have positive sum. If tests 1 and 2 hold strictly for each fixed control index across all poses, the same combinations of the corresponding feasible metrics solve the cell, by linearity of the Loewner inequalities. The conclusion also applies to Bernstein controls at fixed values of a remaining angular coordinate. It is enough to check the controls separately at each angle, without requiring that their optimizing metrics vary smoothly. At a polar coordinate singularity the pointwise test must be made in regular frames or passed to limits with uniform slack. For exact time polynomials the same observation allows time subdivision, putting **all** time control matrices in a single list at a given material point.

In particular compact continuous motions on a finite collection of polynomial patches at strict tolerance in regular frames pass these finite control tests after sufficiently fine subdivision, whenever all the tensors are positive definite and their spatial Bernstein representations have common degree and subdivisions. Indeed under affine restriction to a small box the constant coefficient is the value at the corner and the other power coefficients are uniformly $O(\operatorname{diameter})$, by fixed degree and bounded derivatives. The change to Bernstein coefficients has fixed norm, so all the controls are uniformly close to that corner value. A smooth strict target on the compact set has a uniform slack, which absorbs these perturbations including the time subdivisions at each common spatial cell. This gives a finite certificate of strict feasibility with unrestricted static tensor, independent of a guessed center in a nearly active cell.
