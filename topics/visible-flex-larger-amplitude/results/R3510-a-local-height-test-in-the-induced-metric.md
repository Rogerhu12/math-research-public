# R3510. Reduce the two point height test to an intrinsic Hessian bound

Use any of R3494 or R3498 with its fixed $g_B$, or R3398's $W_4$. In R3474 one may impose only the following **local** constraints on the height at each time. On the actual moving surface use its induced covariant derivatives and require
$$
 |h|\le4,\qquad|\nabla h|\le290,\qquad\|\nabla^2 h\|\le45750
$$
for $C^2$ heights. Take $q=\nabla h$ as a world vector. The same claim holds for $C^1$ heights piecewise $C^2$ with Lipschitz gradient and the Hessian bound almost everywhere. Thus R3474's joint linear test suffices with no point pairs to check. It also works with any larger linear residual bound $m$ between $.0098$ and $.5$, giving price below $m+.000168$ ppb.

**Proof.** Write $R=.3307,b=290,A=46000$. For every world point $z$ choose a nearest point $p$ and let $d=|z-p|$. For every surface point $x$ we claim
$$
 |h_p-h_x-q_x\cdot(z-x)|\le A|z-x|^2/2 .
$$
At $r=|z-x|\ge.026$ use $8+br\le Ar^2/2$. Otherwise reach gives $r^2\ge d^2+(1-d/R)s^2$ with $s=|p-x|$, so $s<.0272$. Project the chord to get intrinsic distance $\ell\le s/(1-s/(2R))<.029$. The tangent angle along a shortest geodesic is bounded by arclength separation divided by $R$. Integrating the dot product twice gives $s\ge2R\sin(\ell/(2R))$. Thus $\ell\le cs$ with $c=1.00032$.

The world derivative of $q$ has norm at most $J=\sqrt{45750^2+(b/R)^2}$ by the tangential and normal decomposition. This gives the Lipschitz estimate in intrinsic length also in the weak case, by local convolution in arbitrarily nearly orthonormal charts. Integrating along the geodesic and using $|q_x\cdot n_p|\le b\ell/R$ gives error at most $Jc^2s^2/2+bcsd/R$. This is at most the claimed allowance by completing the square in $d$, since
$$
 Jc^2+\frac{(bc/R+.0272A/(2R))^2}{A}<46000 .
$$
So the affine lower and upper obstacles at all surface points are ordered via the **same** $h_p$, even outside the reach tube. Minimize their difference over $z$ to recover R3474.

For the larger price use the identical construction with the smoothed linear residual below $m+.000001$. Including graph and transverse errors and the flow gives $c_0(m+.000096+c_0\,70000\cdot10^{-9})<m+.000168$, $c_0=\exp(200\cdot10^{-9})$. All three starting movies satisfy the same geometric margins. These sufficient conditions still require actual simultaneous fields.
