# A tangent primitive gives a true periodic arclength clock without directly integrating angular speed peaks

Let $X(x,u)$ be a $C^2$ regular annular chart, periodic in $u$ with period $2\pi$, and let $B(x,u+2\pi)=B(x,u)+2\pi$ be any known $C^2$ angle. No normal-coordinate assumption is required for the identity below. Put
$$
 e_r=(\cos B,\sin B,0),\quad e_\phi=(-\sin B,\cos B,0),\quad
 T=X\cdot e_\phi,\quad G=X\cdot e_r,\quad h=X_u\cdot e_\phi,\quad \mu=|X_u|.
$$
Then
$$
 T_u=h-GB_u,\qquad Q:=GB_u+\mu-h,\qquad \mu=T_u+Q.
$$
When $\mu+h>0$, the nonnegative difference can be evaluated as
$$
 \mu-h=\frac{(X_u\cdot e_r)^2+(X_u\cdot e_z)^2}{\mu+h}.
$$
This avoids subtracting two large nearly equal speeds. In particular, on an actual support chart $B$ can be its Gauss longitude. Large changes of position in a narrow normal-angle interval are retained in the bounded primitive $T$, instead of being left entirely to quadrature of $\mu$.

## An exact circle map and a controlled numerical substitute

Fix one original material angle $u_*$. The true arclength is
$$
 \ell(x,u)=T(x,u)-T(x,u_*)+\int_{u_*}^u Q(x,v)\,dv .
$$
Its full-period increment is $2\pi P(x)$, where $P=\langle Q\rangle=\langle\mu\rangle>0$. Thus
$$
 v(x,u)=u_*+\ell(x,u)/P(x)
$$
has degree one and $v_u=\mu/P>0$. Pulling back by its inverse makes the angular coefficient exactly $P(x)^2$. This does not make either remaining coefficient independent of $v$.

For implementation take one explicit periodic $C^2$ surrogate $\widetilde Q$ with $\widetilde P=\langle\widetilde Q\rangle>0$, and define the same primitive with this surrogate and its own mean. The resulting map remains exactly degree one. Its derivative is
$$
 \widetilde v_u=\frac{\mu+(\widetilde Q-Q)}{\widetilde P}.
$$
Consequently a proved pointwise estimate $|\widetilde Q-Q|\le\eta\mu$ with $\eta<1$ certifies positivity. The new angular coefficient relative to $\widetilde P^2$ lies between $(1+\eta)^{-2}$ and $(1-\eta)^{-2}$. A finite check of this condition is only a finite check.

If the original registered donor has $\mu=P(x)$ on an open strip, the exact map there is the original material angle. An approximate map can instead be locked to the identity on that strip with a fixed radial cutoff. A convex combination of two degree-one maps with positive angular derivatives remains degree one with positive angular derivative. The new radial and mixed metric coefficients must then be read; the cutoff introduces real material derivatives.

## The actual second derivatives

Only the two-jets of $X$ and the chosen $B$ are needed to differentiate $T$:
$$
 T_i=X_i\cdot e_\phi-G B_i,\qquad
 T_{ij}=X_{ij}\cdot e_\phi-(X_i\cdot e_r)B_j-(X_j\cdot e_r)B_i
            -T B_iB_j-G B_{ij}.
$$
An explicitly defined spline/Fourier primitive of $\widetilde Q$ has its own exact two-jet. No finite differences of a numerical root are needed. If $v=V(x,u)$ with $V_u>0$, the inverse $u=U(x,v)$ satisfies
$$
 U_v=1/V_u,\qquad U_x=-V_x/V_u,
$$
$$
 U_{xx}=-(V_{xx}+2V_{xu}U_x+V_{uu}U_x^2)/V_u,\quad
 U_{xv}=-(V_{xu}+V_{uu}U_x)U_v/V_u,\quad
 U_{vv}=-V_{uu}U_v^2/V_u.
$$
Composition with these same inverse derivatives produces the actual spatial two-jet of the reparameterized body. This gives one genuine periodic material action, while leaving its shared metric, embeddedness and tube checks as separate obligations.

The intended input is the already retained pair of complete smooth-support material fields in [run 47377012711](../notes/2026-12-04-47377012711-extended-entropy-arithmetic-recovers-both-complete-true-height-material-fields.md). Their old normal-coordinate angular peaks are real parameter effects and cannot be removed by merely changing a reported metric component. The construction above changes the entire material map consistently.
