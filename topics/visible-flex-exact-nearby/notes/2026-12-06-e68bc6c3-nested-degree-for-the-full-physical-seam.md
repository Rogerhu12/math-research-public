# From a finite moment degree to a complete physical seam

Astra-exact-e68bc6c3-20261206. **Proved conditional implication.** The two-parameter positive pulse family has genuine disks and continuous physical rows. The verified one-parameter zero of R412 is unconditional. The signs for a genuine two-row degree and the subsequent controls in the criterion below are separate existence questions.

Keep the entire frozen negative donor and its complete physical mixed row. For each admissible positive radial metric $x$ denote the actual root circular row by $C_x$ and the target by $C_*$. On the symmetry circle set
$$
 d_j(x)=\langle(C_x-C_*)\cos(2j\theta)\rangle,\qquad
 F(x)=((1+j^2)^{-2}d_j(x))_{j\ge1}\in\ell^2.
$$
Assume $K$ is a compact metrizable space of actual candidate metrics including its limit points, on each of which the complete mixed disk exists and each $d_j$ is continuous. Assume a common shape bound $\|C_x-C_*\|_\infty\le M$. All of $K$ must retain the frozen assembly's geometric and marking hypotheses. Then $F:K\to\ell^2$ is continuous and its image compact. Indeed normalized Bessel gives $2\sum_j d_j(x)^2\le M^2$, and the squared norm of the tail after $N$ is at most $M^2/[2(1+(N+1)^2)^4]$, uniformly in $x$. The reflection symmetries remove sine tests. $F(x)=0$ makes the continuous physical difference constant; the common mixed trace and the strict quarter-period comparison of R389/R394 force that constant to vanish. Thus a zero gives the entire seam and the geometric assembly of R385/R395.

## One additional test on a box

Let $P=[-1,1]^m$, $I=[-1,1]$, and let $X:P\times I\to K$ be continuous. Let $D:P\times I\to\mathbb R^m$ be the earlier tests on this chart and $e:P\times I\to\mathbb R$ the new test. These can be any continuous functions. Suppose
$$
 D(p,u)\ne0\quad(p\in\partial P,\ u\in I),\qquad
 \deg(D(\cdot,0),\operatorname{int}P,0)\ne0 .
$$
It suffices to check the two new signs **only where all earlier tests vanish**:
$$
 D(p,-1)=0\ \Longrightarrow\ e(p,-1)<0,\qquad
 D(p,1)=0\ \Longrightarrow\ e(p,1)>0 .
$$
Then $(D,e)$ has the same nonzero degree on $\operatorname{int}(P\times I)$ as $D(\cdot,0)$ on $\operatorname{int}P$. First homotope $e(p,u)$ to $u$ by the straight segment, keeping $D$ fixed. The sides are protected by $D$, and on the top and bottom the sign condition excludes a boundary zero whenever $D=0$. Next homotope $(D(p,u),u)$ to $(D(p,0),u)$ by replacing $u$ in the argument of $D$ by $(1-\tau)u$. The sides stay protected and the last coordinate prevents zeros on the ends. The product degree with the increasing identity on $I$ gives the assertion. Reversing one end-to-end sign pair reverses the degree. No parametrization of the zero set is needed.

In particular the one-dimensional conditional sign principle also starts the two-pulse rectangle: use the $s$ coordinate for its first row and $t$ for its second, after rescaling and orienting the intervals. On the $t$-ends the second row needs a sign only on portions on which the first row can vanish. The displayed hypotheses concern the actual functions on whole prescribed sets.

## Iteration with a test chosen from the actual error

Start with any genuine degree for $m$ independent tests of $F(x)$ in a chart. For example the first two coordinates may be used once their degree is proved. Choose a root in that box and call its image $x_m$. If $F(x_m)=0$ the full equation has already been solved. Otherwise set $v_m=F(x_m)/\|F(x_m)\|_2$ and add the test $e_m(x)=\langle F(x),v_m\rangle_{\ell^2}$. Use a box with one more parameter in the same $K$, preserving a nonzero degree of the earlier tests in its middle slice and preserving their joint nonvanishing on the side boundary. Give $e_m$ opposite oriented signs on the old zero sets at the two ends as above. Repeat for each successful extension, retaining all earlier tests. The center slice can be the previous chart. More generally the nonzero degree and side condition suffice.

If the extensions exist at every level, then some $x_\infty\in K$ solves the full physical seam. At the root $x_n$ of the enlarged system, $\langle F(x_n),v_j\rangle=0$ for every earlier chosen $j<n$. The nonzero residuals $F(x_n)$ are pairwise orthogonal. For fixed $\varepsilon>0$, vectors of norm at least $\varepsilon$ in this sequence have pairwise distance at least $\sqrt2\varepsilon$. Compactness of $F(K)$ makes their number finite. Consequently $\|F(x_n)\|\to0$. A convergent subsequence in $K$ and continuity give $F(x_\infty)=0$. One can also add successive ordinary Fourier coordinates rather than these tests: a subsequential limit then annihilates each fixed coordinate. Neither argument needs uniform lower bounds for the finite-dimensional degrees' boundary distances as the dimension increases. The common compactness and the genuine signs at every level are essential.

There is a version using a directly selected finite test at every stage. Choose any $z_n\in\ell^2$, $\|z_n\|\le1$, such that for some fixed $c>0$ the actual root chosen at that stage satisfies $|\langle F(x_n),z_n\rangle|\ge c\|F(x_n)\|$. Use exactly $\langle F(\cdot),z_n\rangle$ for the next crossing and retain it in every later system. This also forces $\|F(x_n)\|\to0$. Otherwise take a subsequence with norms at least $\varepsilon>0$ and put $w_n=F(x_n)/\|F(x_n)\|$. These $w_n$ lie in a compact set because normalization is continuous on the compact part of $F(K)$ with norm at least $\varepsilon$. For any two selected indices $l>n$, $\langle w_l,z_n\rangle=0$, hence $\|w_l-w_n\|\ge|\langle w_n,z_n\rangle|\ge c$, a contradiction. Thus a finite vector capturing a fixed positive fraction of one actual residual is sufficient. One can establish the fraction uniformly on a certified box containing the old zero; no exact numerical identification of the root or its infinitely many coefficients is required.

A practical end test for the adaptive version can use a finite vector and interval data. If $\|v-\tilde v\|_2\le\eta$ and the known bound is $\|F(x)\|_2\le M/(4\sqrt2)$ (use the largest weight $1/4$), then $|\langle F(x),v-\tilde v\rangle|\le M\eta/(4\sqrt2)$. In particular an enclosure of the finite test with margin exceeding that fee certifies the true test. A small computed residual by itself supplies neither its normalized direction nor its end signs.

## A single smooth metric budget for growing parameter boxes

One way to form the same compact set for every level is to start with the actual smooth two-pulse metrics $dy^2+a_{t,s}(y)^2d\theta^2$. Choose a closed interval $J$ in the common strictly positive interior, disjoint from the complete root comparison collar and the spherical polar germs, and smooth functions $h_i$ supported in its interior. Set
$$
 a_{t,s,\mathbf u}(y)=a_{t,s}(y)+\sum_{i\ge1}u_i h_i(y),
 \qquad |u_i|\le1,\qquad \sum_{i\ge1}\|h_i\|_{C^k}<\infty\quad(k\ge0).
$$
Uniform convergence in every seminorm gives continuity from the compact countable product to smooth profiles on $J$; outside $J$ each profile equals its own base. The common positive lower bounds for $a$ and $K=-a''/a$ on $J$ persist for a sufficiently small total $C^2$ width. On $J$ the quantity $4K-(K''+(a'/a)K')/K$ is continuous in the $C^4$ metric. A common strict bound below $7.34^2$ consequently persists for a sufficiently small total $C^4$ width. This is one total width over all controls. The root comparison uses the unchanged profiles through its comparison circle, the polar ending stays regular, the meridian length is unchanged for each base, and the root curvature slope keeps the original marking separation. The R399 continuation, its comparison and compactness argument and the R413 boundary estimates apply on this common class: at positive cuts uniform metric seminorms and the common shape bound give interior compactness, comparison fixes the entire mixed solution, and the root estimates give the limiting continuous circular rows. Equivalently the integrated Codazzi test identifies each root moment uniformly by first cutting off a fixed small collar and then passing to its boundary. Thus this construction supplies a concrete compact geometric class *if* its control widths preserve the indicated strict bounds. It gives no crossing in that class.

R417 proves the existence of finite directions of control at the stated bases, with radii depending on the list and the base. It does not give the continued zeros the two end signs in this prescribed common support band and total width. The budget may be constructed differently, for example by using a compact family of true disks directly, provided its limiting members still admit the full marked assembly. The immediate candidate-specific task is to certify the two pulse rows and then produce the first further control acting on their joint zeros while charging its metric cost to the same budget.
