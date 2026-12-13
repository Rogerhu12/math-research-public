# Recovering the unique optimal tensor, exact shape derivatives, and spatial control tests

**Proved.** The pair and four-form test below was already obtained in [the earlier R940 determinant pricing proof](./R940-exact-whole-tensor-pricing-by-a-single-quadratic-for-each-four-physical-forms.md). In particular, reduction to a quadratic in the rotation, its endpoint formula, the strict decision and recovery of maximizing rays from a null vector belong to that earlier result. Here we use its test to obtain the tensor itself, first variations with and without a pair tie, and a finite spatial control criterion. We restate the notation needed for these uses.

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

## Equality and recovery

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

Set $p(u)=\det K(u)$. the earlier determinant calculation gives
$$
       p(u)=(1-u)p_0+u p_1-a u(1-u),
\quad a=T^2\det(A-B)\det(C-D),
$$
where $p_0=h(A,D)^2 h(B,C)^2$ and $p_1=h(A,C)^2 h(B,D)^2$. The identity extends to arbitrary $E,F$ by polynomial continuity. For the non-strict statement one can pass to strictly larger thresholds: every pair matrix becomes positive definite, and $h(A,C)/\sqrt T=\sqrt{\det(\sqrt T\,C-A/\sqrt T)}$ increases strictly since its matrix increases strictly from positive semidefinite. The strict test therefore applies at each larger threshold, and the pointwise feasible matrices have bounded convergent subsequences. Necessity at equality follows by continuity.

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

## A derivative oracle, including ties

Write $\tau$ for the optimal value of $T$, possibly also taking the maximum over a compact material parameter. Work with uniformly positive continuous data indexed by compact spaces. Consider a first variation $\dot A$ with $A(s)=A+s\dot A+o(s)$ uniformly as $s\downarrow0$. In the presence of material parameters use a finite local frame cover, with compact subdomains. One may include variation of physical positions in $C^1$, in which case $\dot A=dX^t d\dot X+d\dot X^t dX$.

If $\tau$ is strictly above the global ordered-pair bound, one has the formula
$$
 \frac{d^+}{ds}\bigg|_0\frac{\tau(s)-1}{\tau(s)+1}
     = \frac{2}{(1+\tau)^2}\max_{\rm active}
                       \frac{-\dot{\mathcal F}_{\rm data}}{\partial_T\mathcal F},
\quad
 \mathcal F=\frac{h(A,D)h(B,C)+h(A,C)h(B,D)}{T}
                 -\sqrt{\det(A-B)\det(C-D)} .                         \tag{3}
$$
The maximum includes the foot if applicable. It is over attaining quadruples of incomparable pairs at $\tau$. In particular it does not require choosing a differentiable maximizing time or a tensor field. To evaluate the derivatives, use
$$
   d\sqrt{\det M}=\operatorname{tr}(\operatorname{adj}(M)\,dM)/
                                           (2\sqrt{\det M})
$$
on the positive matrices. Use the ordinary product rule on the last radical, whose argument is strictly positive at such a contact. The denominator in (3) is strictly positive: each $h/\sqrt T$ has strictly positive derivative by the matrix derivative of $\sqrt T\,C-A/\sqrt T$, which is positive definite.

Here is a proof covering even an accumulation of contacts. The balanced column ratios (2) lie on a compact test space after trace normalization with uniformly positive denominator. The maximum is consequently locally Lipschitz in the uniform matrix norm. The strict pair gap persists under small perturbations. At attaining incomparable quadruples, the two negative determinants are bounded away from zero in absolute value, uniformly also for small perturbations, by the positive lower bound on all four $h$ and the upper bound on all differences. Hence the active index set is compact and the smoothness margins and lower bound on $\partial_T\mathcal F$ persist on a neighborhood. For every old contact feasibility at the new threshold and uniform first-order expansion of $\mathcal F$ give the lower bound on the right derivative of $\tau$. Conversely take new contacts along any sequence approaching zero. Pass to a subsequence of the indices converging to an old contact, use old feasibility at these new indices and new equality there, and expand uniformly to get the reverse bound. This proves (3), also for perturbation directions converging uniformly to $\dot A$.

There is an exact extension for a pair tie or singular matrix. Include each ordered choice of $A,B,C,D$ and each $u$ with $\det K(u)=0$ at the optimum. The polynomial for this test has degree at most two, so only the roots, or the whole interval in the identically zero case, need be considered. Write $H=\partial_T K(u)$, positive definite as the orthogonal transform of $\operatorname{diag}(C,D)$, and $R=\dot K(u)$ at fixed $T$. Replace the maximum quotient in (3) by
$$
               \max_{\text{indices},u}\ \max_{0\ne w\in\ker K(u)}
                        \frac{-w^t Rw}{w^t H w}.                        \tag{4}
$$
The inner maximum is a symmetric generalized eigenvalue on the nullspace. This includes shared rays, by allowing repeated indices. At $\tau=1$ it still applies. Indeed normalized balanced ratios are smooth in all matrix data, with uniform remainder. Their old maximizers are precisely the listed null tests, up to the immaterial column signs. The derivative of a fixed such ratio is the quotient in (4). The lower and upper comparison using old and new maximizers proves the formula as above. Thus a strictly negative result of this test for a displacement is a genuine simultaneous first-order improvement at every maximizing foot. None of (3) or (4) assumes that a projected center computed by iteration has reached its optimum.
