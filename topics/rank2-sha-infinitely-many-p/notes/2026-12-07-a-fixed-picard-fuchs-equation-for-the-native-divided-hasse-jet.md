# A fixed Picard–Fuchs equation computes the second derivative of the native divided Hasse difference

Continue the [complete Bell identity](2026-12-07-the-actual-bell-correction-and-all-three-integral-isogeny-columns.md). Write $N=37$, $t=\lambda^{-1}$, $X=t^6=\tau^{-1}$ and $M=m\lambda$. Keep the actual marked source Serre field $\mathscr S$. With $E=e/\lambda^3$, put $u=(2X-E)/t$; this use of $u$ below is only the logarithmic derivative of the mass frame. At the original centre set $\nabla=(9N/M^2)\mathscr S$. The ordered-chart formulas give
$$
 \nabla t=1-t^6,\qquad \nabla M=u M,\qquad
 \nabla u=6t^4(1-t^6)-u^2.                                         \tag{1}
$$
The first two identities hold along the relative branch. In fact $\mathscr S\lambda=m^2(\lambda^{-2}-\lambda^4)/(9N)$ and $9N\mathscr S m=m^3(v-e)$ with $v=\lambda^3+\lambda^{-3}$. For the last use $9N\mathscr S e/m^2=e^2-2ve+4$ at the original $a=0$. Substituting $E=e t^3$ gives $\nabla E=(E^2+(1-5X)E+4X)/t$ there. Differentiating the definition of $u$ proves (1). We use this last formula only at the centre.

## The same Hasse polynomial on a smooth chart at $t=0$

Normalize the target by $M$ in place of $m$, then scale its coordinates by the constant factors $9,27$ to give the model
$$
 Y^2=f(x,t)=x^3+a(t)x+b(t),\qquad
 a=6t-15t^4+6t^7,\quad b=1-14t^3+24t^6-14t^9+t^{12}.             \tag{2}
$$
Indeed prior to the last constant scaling the coefficients are $t^4(2u_0-1/3)$ and $t^6(u_0^2-2u_0/3+2/27)$ with $u_0=(1+t^3)^2/(27t^3)$. The constant $3$ has $(p-1)$st power $1$ modulo $p$, so in characteristic $p$ the Hasse value for (2) equals that in the $M$ frame. The fibre at zero is exactly the original short curve.

The operator
$$
                 L=(1-t^6)\partial_t^2-6t^5\partial_t-6t^4
$$
is the Picard–Fuchs operator in this frame. An explicit relative differential identity is
$$
                 L(dx/y)=d_x(C/y^3).
$$
Here $C=c_0+c_1x+c_2x^2+12t^4x^4$, with
$$
 \begin{aligned}
 c_0&=-6-24t^3-30t^6+30t^{12}+24t^{15}+6t^{18},\\
 c_1&=-12t+120t^4-336t^7+204t^{10}+12t^{13}-12t^{16},\\
 c_2&=-36t^2+144t^5-144t^8.
 \end{aligned}
$$
For direct verification clear $4y^5$ and substitute (2); the identity is
$$
 4f C_x-6f_x C
 =(1-t^6)(3f_t^2-2ff_{tt})+12t^5ff_t-24t^4 f^2 .
$$
In characteristic $p>5$, multiplying the differential identity by $y^p$ commutes with both derivatives and gives an exact $x$-differential on the right. Its $x^{p-1}$ coefficient vanishes. Thus $Lh=0$ for the Hasse polynomial $h=[x^{p-1}]f^{(p-1)/2}$.

For $p=6l-1$, its terms in characteristic $p$ have degrees $1\bmod6$. Indeed any monomial $a^i b^j$ in $h$ has $4i+6j=p-1$, so $i=1\bmod3$ and the same is true of its $t$-degrees. Also $h(-t)=-h(t)$ by the actual differential multiplier of the marked three-isogeny in the Bell identity. The degree is at most $2(p-1)-1$ since $\deg a=7,\deg b=12$ and $i\ge1$. Its initial coefficient is $6h_p=\kappa$ with $h_p=(3l-1)!/((2l-1)!(l-1)!)$, by (2). Finally $Lt^n=n(n-1)t^{n-2}-(n+2)(n+3)t^{n+4}$. It follows that a legitimate lift of the **entire** target Hasse polynomial in this frame is
$$
 g(t)=\kappa t\sum_{i=0}^{s} c_i^* X^i,\quad
 s=(p-2)/3,\qquad
 c_i^*=\frac{(1/2)_i(2/3)_i}{i!(7/6)_i}.                           \tag{3}
$$
Indeed the successive coefficient equation is $(6i+1)6i c_i^*=(6i-3)(6i-2)c_{i-1}^*$. Its denominators and the final $c_s^*$ are $p$-units in the indicated range. The inhomogeneous equation over characteristic zero has just one term:
$$
                     Lg/p=-2(2p-1)\kappa c_s^*t^{2p+1}.             \tag{4}
$$
This is the omitted endpoint of the finite sum, since its last power is $2p-3$.

## The actual divided relative Hasse term

In the common identity use $H_q=M^{p-1}g(t)$ and $\gamma=(H_q-H_s)/p$, with the original source lift $H_s$ retained. This is an admissible change of the auxiliary target lift. Precisely, if $H_q$ changes by $p b$ then in (3) of the Bell note $D_a$ changes to $D_a-bF$, $J_a$ changes to $J_a-2bD_a+b^2F$, and $\gamma$ changes to $\gamma+b$. The expression is unchanged identically, before reducing or differentiating. The parity is legitimate since $t^{-(p-1)}g(t)$ is odd in $t$.

Write $\partial=(1-t^6)\partial_t$, $K=6t^4(1-t^6)$. At the centre, for any $g(t)$ and integral weight $n$ the two actual Serre derivatives are
$$
 (9N)^2\mathscr S^2(M^n g)
 =M^{n+4}\big(\partial^2g+(2n+2)u\,\partial g+
                          n(K+(n+1)u^2)g\big).                      \tag{5}
$$
Indeed $\mathscr S^2=M^4(\nabla^2+2u\nabla)/(9N)^2$ and (1) gives (5). Since $(\partial^2-K)g=(1-t^6)Lg$, putting $n=p-1$ gives, using $\mathscr S^2H_s=0$ at the centre,
$$
 \frac{(9N)^2}{M^{p+3}}\mathscr S^2\gamma
     =(1-X)Lg/p+2u\,\partial g+(K+(p-1)u^2)g .
$$
At each of the true 37-quotients $g=0\bmod p$ by supersingularity. On the whole deformation $H_q=H_s\bmod p$, hence $M^{p+1}\partial g=9N\kappa\bmod p$ at its centre. Substituting (4) yields the complete second derivative
$$
 \boxed{\displaystyle
 (9N)^2\mathscr S^2\gamma\equiv
      2\kappa c_s^* M^{p+3}(1-X)t^{2p+1}+18N\kappa uM^2\pmod p .}  \tag{6}
$$
All geometric inputs in (6) are the original fixed marked values and their Frobenius powers; $c_s^*$ and $\kappa$ are explicit scalars depending on $p$. In (4) of the Bell note this computes the second derivative of the divided Hasse difference for the lift (3). It does not evaluate the remaining $D_a,J_a$, the first derivative of $\gamma$ or its value. For distinction the bare base field $\partial$ has $\partial^p=t^{4p}\partial$ in characteristic $p$: Cartier on $dt/(1-t^6)$ gives $t^4dt/(1-t^6)$ from its geometric series. This is the derivation in the modular parameter $t$ and is different from the elliptic fibre derivation.
