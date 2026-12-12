# R2525. Two free functions for actual material rings of exactly prescribed speed

**Proved.** Let $Y(x,q)\in\mathbb R^3$ be a family of closed regular curves, $q\in \mathbb R/2\pi\mathbb Z$. Assume that their spatial curvature is nonzero. Let $T=Y_q/|Y_q|$, $N=(I-TT^T)Y_{qq}/|(I-TT^T)Y_{qq}|$, $B=T\times N$. The following repair is periodic, changes the physical curves and preserves their material labels. Its quantitative hypotheses involve only functions on a compact set. Extra variables such as movie time may be included among the parameters or carried by uniform continuous dependence.

**Scalar equation.** First put $P=Y+fT+bB$ with two prescribed functions. Seek $Z=P+hN$ of prescribed speed squared $G_*(x,q)>0$. Write $D=-P_q\cdot N_q$. At $P=Y$, $D=N\cdot Y_{qq}=|(I-TT^T)Y_{qq}|>0$. Wherever $D>0$, expansion of $|Z_q|^2$ is equivalent to
$$
 h=F+c h_q+a h_q^2+d h^2,\qquad
 F=\frac{|P_q|^2-G_*}{2D},\quad c=\frac{P_q\cdot N}{D},
 \quad a=\frac1{2D},\quad d=\frac{|N_q|^2}{2D}.
$$
Here $N\cdot N_q=0$. One can instead choose the Frenet normal of $P$. This gives $c=0$ and the same exact speed equation. For the fixed frame the two functions $f,b$ are precisely the projections of $Z-Y$ on $T,B$. Thus they give one-to-one coordinates for all solutions in the small branch below.

**Explicit sufficient conditions.** Let $y=(q,x,\ldots)$, $p=h_q$, and
$$
 z=F+cp+ap^2,\qquad U(y,p)=2z/(1+\sqrt{1-4dz}).
$$
Work on $|p|\le P_0$ with discriminant uniformly bounded away from zero on the positive side and with bounded derivatives through order four. Partial derivatives below hold $p$ fixed. Write $A=\max_i\|U_{ip}\|_\infty$, $B_0=\|U_{pp}\|_\infty$, $C=\max_i\|U_{qi}\|_\infty$. Choose $P_0,M>0$ such that
$$
 \|U_q\|_\infty<P_0,\qquad C+2AM+B_0 M^2<M,\qquad 4(A+B_0M)<1 .
$$
Then there is a $C^2$ periodic solution. It is unique among small-branch solutions with $|h_q|\le P_0,\ |\partial_i h_q|\le M$. For $F=c=0$, the conditions hold by taking $P_0,M$ sufficiently small in succession, for example $M$ comparable to $P_0$. Since $U=O(p^2)$, $U_{ip}=O(P_0)$ and $U_{qi}=O(P_0^2)$, strict inequalities persist on a neighborhood of the data.

**Proof.** Evolve a periodic graph $p=p(\tau,y)$ from zero by
$$
 \partial_\tau p=U_q-p+U_p\,\partial_q p .
$$
Its characteristics satisfy $\dot q=-U_p,\ \dot p=U_q-p$. All other independent variables are frozen. The strip $|p|\le P_0$ is invariant. Along a characteristic its slope $m_i=\partial_i p$ obeys
$$
 \dot m_i=U_{qi}+(U_{qp}-1)m_i+(U_{pi}+U_{pp}m_i)m_q.
$$
The second strict inequality makes the box $\max|m_i|\le M$ invariant. In particular the periodic projection stays a circle diffeomorphism at every finite time, since its Jacobian solves a scalar linear equation with bounded coefficient. Two such evolving graphs contract in sup norm at rate at least $1-A-B_0M$. Subtract their graph equations and transport along the characteristic of the first. Comparing times $\tau,\tau+s$ proves uniform convergence to a stationary graph $p_*$.

Here is derivative control for the limit. For an order $k\ge2$ derivative of the graph the terms linear in derivatives of order $k$, in addition to minus that derivative, are $U_{qp}+U_{pp}m_q$ times it, plus one term for each differentiated variable $i$ of coefficient $U_{pi}+U_{pp}m_i$, with $i$ replaced by $q$ in the derivative. Every other term uses lower graph derivatives. Consequently the upper differential inequality for the maximum absolute derivative of order $k$ has linear coefficient at most $-1+(k+1)(A+B_0M)$. Apply it for $k=2,3$ with bounded lower terms. Compactness gives convergence along subsequences in $C^2$, with the unique uniform limit above. The stationary equation gives $\partial_q U(y,p_*)=p_*$, so $h=U(y,p_*)$ is the required solution. Contraction proves uniqueness by comparing a second stationary graph. Periodic symmetry and parameter dependence follow by uniqueness and uniform convergence, including spatial derivatives by the derivative bounds. Piecewise smooth radial coefficients are allowed if their two radial jets and angular derivatives agree at joins, with bounded one-sided higher derivatives. Finite-time characteristic flows match through two parameter derivatives, and their uniform one-sided third-derivative bounds give the same matching in the limit.

**Free directions and material collars.** At an exactly prescribed source speed, the derivative of this chart at zero in the $f,b$ directions is
$$
 V=fT+\frac{\partial_\ell f}{\kappa}N+bB,\qquad d\ell=|Y_q|dq .
$$
Indeed the full speed linearization for $fT+hN+bB$ is $2|Y_q|^2(\partial_\ell f-\kappa h)$. This proves that both free functions together span the entire kernel, including all material closures because the fields are periodic. To return smoothly to an old position at a collar end use free functions vanishing near that end and prescribe $G_*=(1-\eta)|Y_q|^2+\eta g_{qq}$, with a radial cutoff $\eta$ vanishing there. The exact small solution is zero there. A native quintic spatial position with matching two radial jets and finite angular Fourier representation has a Frenet frame with the same two radial jets. Thus forming $hN$ does not lose a radial derivative at these joins.

On the unperturbed R2151 shoulder the lower bound $|II_{qq}|/g_{qq}>.16364392$ from R2505 through $x=2.157076$ directly implies the required positivity of $D$ there, since $D\ge|II_{qq}|$ at $P=Y$. Verifying the other displayed bounds on the actual data gives an existence certificate for that angular component. The residual radial and mixed components must then be matched with the two free functions. This result by itself supplies neither their global solution nor an all-component error on the original movie.