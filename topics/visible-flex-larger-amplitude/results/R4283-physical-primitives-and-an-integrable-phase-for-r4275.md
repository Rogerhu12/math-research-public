# R4283. Physical primitives and an integrable phase for R4275

### Explicit tangential primitive

Use the notation of R4275. All subscripts on $W$ are derivatives in $x,p$ before the implicit substitution. Put $u=W-cW_p^2/2$ and
$$
\begin{aligned}
 v_2&=-W_p/\kappa^2-cW W_p+c^2 W_p^3/3,\\
 v_1&=(b/c)v_2-cJ W_p-F'u+W_x/(c\kappa^2)+W W_x/2+g,\\
 g&=\tfrac18 B^2(3e\sin x+(r^2-4L^2)(\theta-\mu x)/L).
\end{aligned}
$$
In physical fast coordinates $x,y$, writing $E(h)=-2hK+dh\otimes dh$, one has exactly
$$
 E(F+u)-E(F)+Dv+Dv^t=
 \begin{pmatrix}2P+2bJ&cJ\\ cJ&0\end{pmatrix}.
$$
Thus for the whole nonconstant correction it suffices to add this primitive to the first-phase one. The latter has
$$
 v^{(1)}_1{}'=(a/c-a_0/c_0)f
 -\tfrac12(c^{-2}-c_0^{-2})((f')^2-\langle(f')^2\rangle),
 \qquad
 v^{(1)}_2{}'=2(b/c-b_0/c_0)f.
$$
Use mean-zero primitives for this pair. For evaluating them, put $\tau=-e/(1+r)$. The Fourier coefficients of $f''$ for $j\ne0$ are $\beta(1+r|j|)\tau^{|j|}$, by differentiating the geometric expansion of $1/w$ in its constant term. In particular
$$
 \langle(f')^2\rangle=2\beta^2\sum_{j\ge1}(r+1/j)^2\tau^{2j}.
$$
After $n$ terms the omitted part is at most $2\beta^2(r+1/(n+1))^2\tau^{2n+2}/(1-\tau^2)$.

To verify the new primitive, $W_{pp}=-\kappa^2W$ gives $W_p W_x-W W_{xp}=2J$. Direct differentiation at fixed physical coordinates gives
$$
 \partial_y v_2=c(W-cW_p^2),\qquad
 \partial_x v_2=-W_{xp}/\kappa^2-cW_x W_p+b(W-cW_p^2),\qquad
 \partial_y v_1=cJ+b(W-cW_p^2)-cF'W_p+W_{xp}/\kappa^2 .
$$
Since $u_x=W_x+bW_p,\ u_y=cW_p$, this proves the second diagonal and the mixed identity. By R4219 and the equal determinants for $F+u$ and $F$, the remaining first diagonal has zero second derivative in $y$. It is periodic in $y$, hence independent of it. Evaluate at $\theta+\kappa p=0\bmod 2\pi$. With $U=B\sqrt w$ its value is
$$
 2bJ+2(U'^2+U^2\theta'^2)+\kappa^2 D U^2+2g'=2bJ+2P.
$$
For the first equality before simplification use $W=U,\ W_p=0,\ W_{xp}=-\kappa U\theta',\ W_{xx}=\kappa^2 D U$ in $\partial_x v_1$. For the last step use
$4(U'^2+U^2\theta'^2)=B^2(2-w-(r^2-4L^2)/w)$ and R4275's expression for $D$.

### Realizing both phase gradients at one clock

On a smooth oriented material patch with a fixed metric take the smooth second form $K_*$ at the chosen clock and $d_*=-\det K_*$ relative to that metric. Now let $J$ denote the positive quarter turn. Choose any smooth first phase $\phi$ with nonzero gradient. Use the orthonormal frame $e_1=\nabla\phi/|\nabla\phi|,\ e_2=J e_1$ and take $c_*=K_*[e_2]\ne0$. With
$$
 \omega_*=K_*(J\nabla\phi,\cdot)
$$
choose a constant $A>\max(0,d_*)$ on the patch. Solve along the level curves
$$
 (J\nabla\phi)\lambda=*d\omega_* .
$$
This is one integration with smooth initial data on a transversal. Start with $\max(0,d_*)<\lambda^2<A$ and reduce the patch to preserve these inequalities. Set
$$
 \beta=A-d_*,\qquad r=(A-\lambda^2)/(A-d_*),\qquad e=\sqrt{1-r^2}.
$$
The precise required second differential in R4275 is now
$$
 \Omega_*=(\omega_*+\lambda\,d\phi)/(2\sqrt A).
$$
Indeed $\mu_*=\lambda/(2\sqrt A),\ \kappa_*=1/(2\sqrt A)$. The defining equation gives $d\Omega_*=0$, so on a simply connected reduced patch take $d\psi_*=\Omega_*$. For a large scalar $N$ the two angles are $N\phi,N\psi_*$ and the local length is $\ell=1/(N|\nabla\phi|)$. Multiply the profiles by $\ell^2,\ell^3$ as in R4275. Then $\ell N(d\phi,d\psi_*)$ has exactly the two required rows in the chosen orthonormal frame. The construction solves the full magnitude and direction equations.

### Other clocks

Keep $\beta,r,\phi$ fixed for the reference. At an active clock put $\omega_t=K_t(J\nabla\phi,\cdot)$ and
$$
 \Omega_t=\frac{\omega_t+\operatorname{sgn}(\lambda)\sqrt{d_t+(1-r)\beta}\,d\phi}
 {2\sqrt{d_t+\beta}} .
$$
Assume the strict domain and nonzero $c_t$ as before. In rectangular coordinates $s=\phi,z$ write $\Omega_t=A_t\,ds+C_t\,dz$. A continuous family of actual phases is obtained from
$$
 \psi_t(s,z)=\int_{s_0}^s A_t(v,z_0)\,dv+\int_{z_0}^z C_t(s,v)\,dv .
$$
The entire discrepancy is a multiple of $d\phi$,
$$
 d\psi_t-\Omega_t=d\phi\int_{z_0}^z(\partial_s C_t-\partial_z A_t)(s,v)\,dv .
$$
This formula vanishes at the chosen clock. With $m$ the absolute integral, a scalar profile $H$ has fast differential error at most $m|\partial_2 H|$ in the orthonormal fast variables. For $h$ and $v$ above the leading dimensionless metric tensor error is at most
$$
 2m|\partial_2 v|+2m|\nabla h|\,|\partial_2 h|+m^2|\partial_2 h|^2 ,
$$
where $\partial_2$ acts on the second angle and $\nabla h$ uses the ideal fast gradients. For the leading Hessian the corresponding error is bounded by
$2m|\nabla(\partial_2 h)|+m^2|\partial_2^2 h|$.
These are the chain rule with one changed row. The time-independent first wave has no such term. Derivatives of the slow coefficients, cutoffs, frame and phase gradients themselves still enter the finite calculation. The construction gives no global assertion about the size of these costs or the change in peak.
