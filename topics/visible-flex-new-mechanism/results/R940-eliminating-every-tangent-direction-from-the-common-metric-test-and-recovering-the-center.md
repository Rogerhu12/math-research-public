# Eliminating every tangent direction from the common metric test and recovering the center

**Proved.** For a compact family of positive definite real $2\times2$ Gram matrices $H_i$ at one material point, no direction search is needed in the [four-direction dual](./R938-four-tangent-directions-determine-the-obstruction-to-any-common-material-metric.md). There is a determinant-only extra condition after the pair tests. It is necessary and sufficient including at equality. It also gives a way to reconstruct the extremal comparison form.

Fix tolerance $0\le e<1$. Put
$$
 A_i=(1-e)H_i,\qquad C_i=(1+e)H_i,\qquad
 d_{ik}=\det(C_k-A_i),\qquad a_{ij}=\det(H_i-H_j).
$$
There is a positive definite form $g$ with
$(1-e)g\le H_i\le(1+e)g$ for every $i$ if and only if both tests below hold.

* For every ordered pair, $C_k-A_i$ is positive semidefinite.
* For every two **unordered** incomparable pairs $\{i,j\},\{k,l\}$, so $a_{ij},a_{kl}<0$, one has
$$
      (1-e^2)\sqrt{a_{ij}a_{kl}}\ \le\
          \sqrt{d_{ik}d_{jl}}+\sqrt{d_{il}d_{jk}}.                 \tag{1}
$$
The two pairs may share indices and the assignment of numerator and denominator pairs matters. For a strict window require both tests strictly, with positive definite pair differences. Equivalently use all pairs on each side, with the left side replaced by $(1-e^2)\sqrt{(-a_{ij})_+(-a_{kl})_+}$. All comparisons are invariant under a common change of frame.

For a finite set of poses, the data table has quadratic size. Each of the subsequent comparisons costs a constant number of scalar operations, even for rational exact comparisons. For that purpose set $b=(1-e^2)^2 a_{ij}a_{kl}$, $u=d_{ik}d_{jl}$, $v=d_{il}d_{jk}$ on the incomparable pairs. Check $b-u-v\le0$ or $(b-u-v)^2\le4uv$. For strict inequality use $<$ in both tests. This eliminates the directions, chord intersections and barycentric weights. It does not discretize physical time or material position.

## Two columns and one parameter

Write $Z=(1-e^2)g$, so $A_i\le Z\le C_k$ for all $i,k$. By the dual result cited above, infeasibility is witnessed by at most two weighted rays on each side, with the same sum of outer products. Absorb the square roots of the weights into vectors. For a one-ray test append zero columns. Thus write the columns as $x,y$ on one side and $u,v$ on the other, with
$$
                xx^T+yy^T=uu^T+vv^T .
$$
The two matrices of columns differ by right multiplication by an orthogonal matrix. Indeed their two rows have the same Gram matrix and the isometry on their span extends orthogonally. Column signs are immaterial. The required inequality, homogeneous so no trace normalization is necessary, is
$$
          x^TA_ix+y^TA_jy\ \le\ u^TC_ku+v^TC_lv .                 \tag{2}
$$
If either pair is comparable, replace both numerator forms by the larger or both denominator forms by the smaller, as applicable. The common sum of outer products then reduces (2) to the pair test. Hence restrict to the incomparable pairs.

Use $u=\sqrt{1-t}\,x-\sqrt{t}\,y$ and $v=\sqrt{t}\,x+\sqrt{1-t}\,y$, $0\le t\le1$. With $P=C_k-A_i$, $Q=C_k-A_j$ and $D=C_l-C_k$, the right side minus the left side of (2) has matrix
$$
 M(t)=
 \begin{pmatrix}P&0\\0&Q\end{pmatrix}
   +\begin{pmatrix} tD &\sqrt{t(1-t)}D\\
                     \sqrt{t(1-t)}D &(1-t)D\end{pmatrix} .         \tag{3}
$$
Both endpoints are positive definite when the pair tests hold strictly. By the determinant lemma,
$$
 \det M(t)=\det P\det Q\,
               \det\!\left(I+D[tP^{-1}+(1-t)Q^{-1}]\right).
$$
This quadratic has values $u_0=d_{ik}d_{jl}$ at zero and $u_1=d_{il}d_{jk}$ at one. Its leading coefficient is
$$
     \det P\det Q\det D\det(P^{-1}-Q^{-1})
        =\det D\det(Q-P)=(1-e^2)^2a_{ij}a_{kl}=b .
$$
Thus for all $t$,
$$
        \det M(t)=(1-t)u_0+t u_1-bt(1-t).                          \tag{4}
$$
This polynomial identity also extends to singular pair differences.

## Removing the parameter and recovering the metric

Under strict pair tests $M(t)$ remains positive definite precisely when (4) stays positive, by continuity from an endpoint. On $0<t<1$, dividing by $t(1-t)$ leaves
$$
                    u_0/t+u_1/(1-t)-b .
$$
Its minimum is $(\sqrt{u_0}+\sqrt{u_1})^2-b$ at $t=\sqrt{u_0}/(\sqrt{u_0}+\sqrt{u_1})$. This proves the strict criterion. More explicitly, positivity of all the block matrices has a uniform margin by compactness (include comparable pairs via the pair argument). Decrease $e$ slightly and use the non-strict dual (2) there to obtain a strict solution at $e$. Conversely a strict solution gives strict block positivity. The case $e=0$ has no strict solution and fails the strict pair test.

For non-strict necessity take a feasible $g$ at $e$ and pass to the limit from larger tolerances. For sufficiency increase $e$ slightly. Every pair difference increases by a positive definite amount, so every $d_{ik}$ strictly increases, while the left side of (1) cannot increase. The strict criterion now applies. As the tolerance decreases to its original value, the resulting forms lie in a compact positive definite order interval by the bounds from any one input. This proves feasibility at the original tolerance.

Take the optimal tolerance $e_*$. A limiting form exists by compactness. It can be found at fixed $e_*$ as follows.

1. If some pair difference is singular, take any nonzero vector $x$ in its kernel. Then $Zx=A_ix=C_kx$ since both intervening differences are positive semidefinite. In a basis starting with $x$ only the second diagonal entry of $Z$ remains. For a lower form $A$ write the difference as $\left(\begin{smallmatrix}a&b\\ b&z-A_{22}\end{smallmatrix}\right)$. If $a>0$ impose $z\ge A_{22}+b^2/a$. If $a=0$ one has $b=0$ by feasibility and requires only $z\ge A_{22}$. Use the opposite bounds from every $C$. Any value in the resulting interval works.
2. Otherwise (1) is an equality for some incomparable pairs. Indeed in its continuous positive-part version compactness and strict pair inequalities would otherwise allow a smaller tolerance. For the minimizing $t$ above take any nonzero null vector $(x,y)$ of (3). Its columns are independent. If they were dependent, $u,v$ would be collinear with them and strict scalar pair comparisons would give strict (2). The four nonnegative contributions from the differences through $Z$ sum to zero, hence $Zx=A_ix$ and $Zy=A_jy$. In particular the unique answer is
$$
                  g=(1-e_*^2)^{-1}
                     [\,A_ix\quad A_jy\,]\,[\,x\quad y\,]^{-1}.
$$

The formula is also constructive on the failure side. With strict pair tests and a violated (1), form (3) at the minimizing $t$ for (4) divided by $t(1-t)$. Its determinant is negative. Any negative test vector gives two numerator and two denominator vectors obeying the exact moment identity, suitable for differentiating the actual positions using the four-direction result. To avoid radicals at rational inputs, the sign can first be decided by the scalar comparisons above. A strictly negative witness can be approximated with rational columns $x,y$ and a rational orthogonal matrix via the rational circle parametrization, preserving the moment identity exactly.

For a whole motion apply (1) at each material point to the time-indexed Gram family. Strict inequalities everywhere give a smooth common metric by the local constant extension and partition argument of the cited dual proof. Pointwise recovery at equality alone does not assert smooth selection. On a polynomial time patch, all pair tests and the squared comparisons become polynomial sign tests in the time variables. The earlier area obstruction on the 54-span physical motion remains independent of these tests. We use the new test for physical design and separation on the current moving spheres.
