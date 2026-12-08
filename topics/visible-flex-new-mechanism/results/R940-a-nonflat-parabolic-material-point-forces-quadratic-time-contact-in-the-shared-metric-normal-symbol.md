# A parabolic material point and the shared metric symbol

**Proved.** Let a connected compact torus carry a fixed smooth metric $g$ realized by a continuous family of $C^2$ immersions $F_t$ in $\mathbb R^3$, with continuity in the $C^2$ topology. There is a material point $p$ with $K_g(p)=0$. At each such point either its second fundamental form vanishes at every time, or one can choose an interior time $t_0$ at which it has rank one. In the second case let $v$ be a unit vector in its kernel there. With a continuous local choice of normal, the function $b(t)=II_t(p)(v,v)$ has a constant weak sign near $t_0$ and $b(t_0)=0$. Consequently any existing two-sided time derivative at $t_0$ is zero.

More quantitatively, put $B_t=g^{-1}II_t(p)$ and let $P_t$ be its orthogonal range projection near $t_0$. If $P_t$ is locally Lipschitz in time, then $|b(t)|\le C|t-t_0|^2$. When the second fundamental forms are $C^1$ in time, this Lipschitz assumption holds locally. In general the same bound holds with the squared modulus of continuity of $P_t$ in place of $|t-t_0|^2$.

**Proof.** Gauss–Bonnet and continuity give a zero of $K_g$ on the connected torus. The Gauss equation gives $\det B_t=0$ at the chosen material point at every time. If its rank is ever one, its trace $\lambda_t$ is nonzero on a time neighborhood, which contains interior times. There $B_t=\lambda_t P_t$ and $P_t=B_t/\lambda_t$. Since $P_{t_0}v=0$,
$$
 b(t)=\lambda_t |P_t v|_g^2,\qquad
 |b(t)|\le \sup|\lambda_t|\,\|P_t-P_{t_0}\|_g^2 .
$$
This proves every assertion, including the weak-sign statement with no time differentiability assumption.

## Consequences for a simultaneous normal correction

Fix a nonzero material covector $\xi$ annihilating $v$. In the metric variation $\mathcal L_Vg-2fII$, the tangential principal symbol is the symmetrized product of $\xi$ and the lowered tangential displacement. Its evaluation on $(v,v)$ vanishes. The common metric variation contributes one and the same scalar $s$ at all times. After absorbing the fixed factor and sign in the scalar normal unknown, the remaining symbol equations are
$$
       s+b(t)f(t)=r(t).
$$
At $t_0$ they prescribe $s=r(t_0)$. With bounded $f$, the estimate above requires $r(t)-r(t_0)=O(|t-t_0|^2)$ in the locally Lipschitz projection case. In particular, prescribed differentiable data with $r'(t_0)\ne0$ are outside the range with bounded $f$. If the rank is zero for every time at the chosen point, the equations require the entire function $r$ to be constant.

For a finite time grid use Euclidean norms on the source and target of the reduced map $(s,f_1,\ldots,f_n)\mapsto(s+b_i f_i)_i$. If two distinct sample times are within $h$ of $t_0$, the unit load $(e_i-e_j)/\sqrt2$ has adjoint norm $\sqrt{(b_i^2+b_j^2)/2}\le Ch^2$. Thus any right inverse for arbitrary such loads has norm at least $1/(Ch^2)$, with a zero adjoint giving failure of surjectivity. The same quadratic growth obstruction applies when one grid point equals $t_0$. Conversely, for the single ray, if $b(t)=(t-t_0)^2\widetilde b(t)$ with continuous nonzero $\widetilde b$ and $r\in C^2$, the compatibility $r'(t_0)=0$ suffices locally: Taylor's integral remainder makes $(r(t)-r(t_0))/b(t)$ continuous across $t_0$.

This statement concerns inversion on arbitrary prescribed principal-symbol residuals. A compatible residual or a solution of the full equations including spatial terms can satisfy the pointwise condition. The theorem concerns an exact common metric. It does not assign a vanishing curvature locus shared across time to a family controlled only in the relative norm of its first fundamental forms.
