# Exact finite Gauss moments on entire Codazzi movies, with control on regular curvature levels

**Proved.** Let $g$ be a smooth fixed metric on a closed surface, $K$ its curvature. Suppose an open free set $V$ contains one compact regular level circle of positive $K$ and another of negative $K$. They may be as close as desired to the same regular parabolic circle. Let $B_s$ be any continuous family in the spatial $C^\infty$ topology of symmetric Codazzi forms on the whole surface, $0\le s\le1$. The following changes can all be made at once.

* Keep the metric, the complete Codazzi equations, the old forms off $V$ and **any fixed finite list of linear tests** of the forms, including the integral of the trace.
* Change $\int\det(g^{-1}B_s)\,dA$ by any prescribed continuous $r(s)$. At a zero of $r$ there is no change to the form anywhere.
* In every fixed spatial $C^k$ norm the correction has size at most $C_k\sqrt{|r(s)|}$, with constants independent of $B_s,r$.

The correction is continuous in time in every spatial $C^k$ norm. In particular a strict focal margin is preserved for sufficiently small uniform defects. The construction works with variable curvature on both signs. The idea of using opposite integral signs has a constant-patch precedent in [R1915](../../visible-flex-larger-amplitude/results/R1915-an-initially-realized-common-metric-with-moving-saddle-collars-and-exact-codazzi-and-integral-balances.md). Here there is no assumption that the family stays fixed on the correcting patches or lies in a finite-dimensional space. We give a multiweight version as well.

## General test

All tensors and contractions in the proof use $g$. For smooth weights $\psi_1,\ldots,\psi_m$, $m\ge1$, take the vector of moments
$$
           \mathcal G(B)_i=\int\psi_i\det(g^{-1}B)\,dA .
$$
For a compact connected regular level $C$ of $K$ contained in $V$, with unit tangent $T$, form the vector
$$
     v_i(C)=-\tfrac12\int_C
              \big(K\psi_i+\nabla^2\psi_i(T,T)\big)|\nabla K|\,dl.            \tag{1}
$$
If finitely many such vectors positively span $\mathbb R^m$, all assertions above hold for $\mathcal G$ with vector-valued $r$ in the Euclidean norm. Positive spanning means their nonnegative linear combinations fill that space. For the single weight $1$, (1) gives exactly the two signs in the opening assertion. Independent total determinant tests on disjoint regions can be used if each region contains both signs of regular circles, by taking weights constant on all the chosen collars.

## Local controls and their quadratic actions

Use a sufficiently narrow product collar of a regular circle with coordinate $z=K$. For $F\in C^\infty_c$ of its open level interval, put
$$
      f=F',\qquad u=f(K),\qquad \sigma=K f(K)-F(K),\qquad
                 A_F=\nabla^2u+\sigma g .
$$
All three fields extend by zero. Then $d\sigma=K\,du$, so $A_F$ is Codazzi. Indeed in dimension two the Codazzi condition is equivalent to zero divergence of the cofactor, and $\operatorname{div}(\Delta u\,g-\nabla^2 u)=-K\,du$.

For any weight $\psi$, the exact formula is
$$
 \begin{aligned}
   \int\psi\det(g^{-1}A_F)\,dA
      ={}&-\tfrac12\int(\psi K g+\operatorname{cof}\nabla^2\psi)
                               (\nabla u,\nabla u)\,dA\\
         &+\int\big(\psi\sigma^2-\sigma\langle d\psi,du\rangle\big)\,dA .
 \end{aligned}                                                           \tag{2}
$$
Here $\operatorname{cof}S=(\operatorname{tr}S)g-S$. For the Hessian determinant use
$$
 2\det(g^{-1}\nabla^2u)=
        \operatorname{div}\big((\Delta u\,I-(\nabla^2u)^\sharp)\nabla u\big)
                      +K|\nabla u|^2.
$$
Upon multiplication by $\psi$ and integration, the divergence term becomes $-\int(\operatorname{cof}\nabla^2\psi)(\nabla u,\nabla u)$. This follows by integrating the $\Delta u$ term once and then using $2\nabla^2u(\nabla\psi,\nabla u)=\langle d\psi,d|\nabla u|^2\rangle$. The mixed term $\psi\sigma\Delta u$ contributes $-\psi K|\nabla u|^2-\sigma\langle d\psi,du\rangle$ after integration. This proves (2).

The first integral on the right of (2), taken for all the weights, equals
$$
                         \int f'(z)^2 v(C_z)\,dz
$$
by the level-set formula, since the cofactor in the unit normal direction to the level is the tangential Hessian. Normalize $\|f'\|_{L^2(dz)}=1$. On any subinterval of length $\ell\le1$ carrying $F$, we have $\|f\|_2\le\ell$ and $\|F\|_2\le\ell^2$. The product collar has bounded metric coefficients, with $|\nabla K|$ bounded above and below, so the last integral in (2) is $O(\ell)$ uniformly over these tests.

Choose the spanning circles $C_j$, $1\le j\le N$, omitting repetitions. Given any small $\varepsilon>0$, take $m+1$ disjoint narrow subintervals near each of them. All $N(m+1)$ subcollars can be chosen mutually disjoint and compactly inside $V$. On each take a nonzero $F$ such that the prescribed finite linear tests annihilate $A_F$. The preimage of these homogeneous tests has finite codimension in the infinite-dimensional space of smooth compactly supported $F$. Normalize as above. We obtain smooth Codazzi controls $A_{jk}$ with
$$
               |\mathcal G(A_{jk})-v(C_j)|\le\varepsilon,\qquad
                       1\le k\le m+1 .                                     \tag{3}
$$
This uses continuity of the level integrals. All controls are fixed before the time-dependent solving step.

## Avoiding any constant-rank hypothesis in time

Write $A_j(w)=\sum_k w_k A_{jk}$. For $|w|=1$, disjoint supports give (3) with $A_j(w)$ in place of $A_{jk}$, by convex combination with weights $w_k^2$. The mixed contribution against the old form is the continuous matrix
$$
             M_j(s)w=\left(\int\psi_i
                       \langle\operatorname{cof}B_s,A_j(w)\rangle\,dA
                         \right)_{i=1}^m.
$$
Its domain has dimension $m+1$. Set $t=|r(s)|$. On the relatively open set $t>0$ choose continuous unit vectors $w_j(s)$ such that
$$
                     |M_j(s)w_j(s)|\le\varepsilon\sqrt t .                   \tag{4}
$$
For clarity, at each node of a locally finite subdivision choose any unit kernel vector. Subdivide sufficiently finely that on a subinterval the variation of $M_j$ from either endpoint is at most $\varepsilon \min\sqrt t/3$ on that subinterval. This is possible by exhausting each component by compact intervals and refining the successive strips. Starting from any one node, orient the vectors in both directions so neighboring scalar products are nonnegative. Linearly interpolate and normalize. The interpolating norm is at least $1/\sqrt2$, giving (4). This needs no continuous choice of an exact kernel, even when the rank changes. No limiting value of $w_j$ is required at $t=0$.

## Simultaneous solution

Let $V_0$ be the matrix with columns $v(C_j)$, and let $P$ be any right inverse. There is a vector $b$ with all entries positive in its kernel, because each negative column is a nonnegative combination of the columns, and one can add the resulting kernel identities. Rescale $b$ so that
$$
                      y(z)=b+Pz,\qquad 1\le y_j(z)\le L
                                 \quad (|z|\le2)
$$
for some finite $L$. For $t>0$ seek a correction of the form
$$
                   C_s=\sqrt t\sum_{j=1}^N\sqrt{y_j(z)}\,A_j(w_j(s)).
$$
Disjoint supports and the exact quadratic expansion show that
$$
       \frac{\mathcal G(B_s+C_s)-\mathcal G(B_s)}{t}=z+E_s(z)
$$
where
$$
 E_s(z)=\sum_j y_j(z)(\mathcal G(A_j(w_j(s)))-v(C_j))
       +\sum_j\sqrt{y_j(z)}\,M_j(s)w_j(s)/\sqrt t .
$$
On $|z|\le2$ the size and Lipschitz constant of $E_s$ are bounded by a fixed multiple of $\varepsilon$ depending only on $N,L,P$. Choose $\varepsilon$ in (3) and (4) small enough that both bounds are below $1/2$. The map $z\mapsto r(s)/t-E_s(z)$ contracts the ball into itself. Its unique fixed point is continuous wherever $t>0$, and gives exactly the desired increment. Extending $C_s$ by zero at $t=0$ is continuous in every spatial $C^k$ norm by the explicit square-root bound. This proves the general test.

## Restoring the trace integral as well

If $V$ contains a regular parabolic circle, one can first change the trace integral by an arbitrary continuous scalar $h(s)$. Here omit other linear tests for the first step. Take a narrow collar of the zero circle and let $J(z)=\int_{C_z}|\nabla K|^{-1}\,dl>0$. The control above satisfies
$$
      \int\operatorname{tr} A_F\,dA
                  =-2\int F(z)(2J(z)+zJ'(z))\,dz .
$$
Indeed the integral of the Laplacian vanishes and the other term follows by parts. A nonnegative nonzero bump sufficiently near zero has nonzero integral in this formula. Normalize it to change the trace integral by one. Apply $h(s)$ times this control, then the preceding construction on neighboring positive and negative levels with the trace integral among its homogeneous tests, correcting the remaining total determinant error. When both requested changes vanish, the output is the unaltered form. For bounded original forms the total spatial $C^k$ change is bounded by a constant times
$$
                   |h(s)|+\sqrt{|r(s)|+|h(s)|+|h(s)|^2}
$$
by expansion of the first correction. The support can be restricted to any chosen open neighborhood of the parabolic circle. This version needs no open constant-curvature patch.

For example, two genuine endpoint forms with the same integrated trace give an affine Codazzi path retaining that trace. Its total determinant error is
$-s(1-s)\int\det(g^{-1}(B_1-B_0))\,dA$.
It can be removed by changes supported near a regular parabolic circle with norm bounded by a constant times $\sqrt{s(1-s)}\|B_1-B_0\|_{C^0}$. For nearby endpoints with strict focal slack this gives an entire Codazzi path within the focal budget and with both integral constraints exact. The [global Gauss interpolation](R940-complete-gauss-and-focal-interpolation-through-parabolic-curves-with-a-prescribed-moving-equator.md) addresses the other ordering of the equations. Neither argument supplies the pointwise Gauss equation together with Codazzi everywhere, or controls distant normal contacts.
