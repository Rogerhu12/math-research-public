# The Airy boundary trace of the two complete positive caps

At either genuine turning circle of the final physical reference use the common-drift coordinate and the initial curvature angle $y$ of R498. It has period $2\pi/3$. In the positive cap let $t$ measure conformal distance **into** the cap, and write its principal energy
$$
 \int \bigl(a(t,y)|u_t|^2+k(t)d(t,y)|u_y|^2\bigr)\,dt\,dy .
$$
At the boundary $a(0,y)=a_0(y)>0$, $d(0,y)=a_0(y)/q_0^2$. Put $A_1=a_t/a_0$, $D_1=d_t/d(0)$ at $t=0$, $C_1=3A_1/10+D_1/5$, and $k(t)=\kappa_1t+\kappa_2t^2+O(t^3)$ with $\kappa_1>0$. The self-adjoint scalar impedance acts in $L^2(a_0\,dy)$, so its boundary value is $-u_t$. The actual whole cap admits the following expansion as a map from boundary displacement to outward momentum:
$$
 \Lambda_+=r_A\beta L_0^{1/3}+M_{C_1}+\frac{\kappa_2}{5\kappa_1}I+R,
 \quad L_0=-a_0^{-1}\partial_y(a_0\partial_y),\quad
 \beta=(\kappa_1/q_0^2)^{1/3},\quad r_A=-\operatorname{Ai}'(0)/\operatorname{Ai}(0).
$$
Here $(I+L_0)^{-1/6}R(I+L_0)^{-1/6}$ has singular values $O(j^{-4/3})$. This statement describes the complete boundary operator. The earlier finite-frequency bounds retain the actual radial correction $K_\Delta$. [Whole-cap estimates and canonical shifts](2026-12-06-e68bc6c3-R508-complete-cayley-with-intermediate-angular-orders.md)

## Radial response and its first moment

On the actual $[0,L]$, $L=1/16$, use the energy with coefficients $a(t)=1+zt$, $d(t)=1$, $z=0$ or $1$, with Dirichlet values $1,0$ and angular parameter $\nu$. Set $x=(\tfrac32\int_0^t\sqrt{k(s)/a(s)}\,ds)^{2/3}$ and $b=x_t$. Both $b$ and $ab$ are positive and smooth up to the boundary. The conjugation $Z=\sqrt{a b}\,u$ puts the energy into the scalar Airy form with the additional bounded potential $(\sqrt{ab})_{xx}/\sqrt{ab}$. For normalized displacement at $x=0$ the physical impedance is $a(0)b(0)(-Z_x(0)/Z(0))+(a(0)/2)\partial_t\log(ab)(0)$.

We record the remainder estimate. With $X=x(L)$ fixed, let $E_0(w)=\int_0^X (|w'|^2+\nu^2x|w|^2)\,dx$ on zero endpoint traces. Splitting at $x=\nu^{-2/3}$, $|w(x)|^2\le x\int_0^x|w'|^2$ on the first piece and $\nu^2x\ge\nu^{4/3}$ on the second, so $\|w\|_2^2\le2\nu^{-4/3}E_0(w)$. Let $Z_0$ be the pure Airy solution with values $1,0$. Its difference from $\operatorname{Ai}(\nu^{2/3}x)/\operatorname{Ai}(0)$ is the multiple of the positive independent Dirichlet solution that enforces $Z_0(X)=0$. Airy decay and growth give $-Z_0'(0)=r_A\nu^{2/3}+O(e^{-c\nu})$, and comparison with the decaying positive solution gives $\|Z_0\|_2^2=O(\nu^{-2/3})$. For a bounded potential $V$, minimization on $Z_0+w$ gives an energy change of magnitude at most
$$
 \|V\|_\infty\|Z_0\|_2^2+
 \frac{2\nu^{-4/3}\|V\|_\infty^2\|Z_0\|_2^2}{1-2\nu^{-4/3}\|V\|_\infty}
 =O(\nu^{-2/3}).
$$
This also gives $\|Z\|_2^2=O(\nu^{-2/3})$ for the minimizer. The transformed potential is bounded for each of the two stated choices, so the Dirichlet impedances satisfy
$$
 D_z(\nu)=r_A\kappa_1^{1/3}\nu^{2/3}+\frac{3z}{10}+\frac{\kappa_2}{5\kappa_1}+O(\nu^{-2/3}).
$$
Indeed $b(0)=\kappa_1^{1/3}$ and $\partial_t\log b(0)=2(\kappa_2/\kappa_1-z)/5$.

For the actual $z=0$ radial minimizer $Y$ put $I_f=\int t|Y'|^2$. Testing $D_1$ with $Y$ gives $D_1-D_0\le I_f$. The exact minimization of the correction with zero endpoint traces bounds the other difference by $\int t^2 |Y'|^2$. Testing the radial equation with $t^2Y$ gives $\int t^2(Y'^2+\nu^2kY^2)=\int Y^2=O(\nu^{-2/3})$. Hence $I_f-3/10=O(\nu^{-2/3})$ for the true $k$. The angular retained operator $K_\Delta=\{I_f(L_0/q_0^2)-3/10,M_{A_1-D_1}\}/2$ therefore also has singular values $O(j^{-4/3})$ after the two trace weights. Indeed each weight has singular values $O(j^{-1/3})$, the middle radial diagonal $O(j^{-2/3})$, and the remaining multiplier is bounded. The product inequality $s_{m+n-1}(UV)\le s_m(U)s_n(V)$ proves the estimate. The previously established double compression of the remaining normalized whole-cap error is $O(J^{-4/3})$ above $J$ and removal of that compression changes the operator by rank at most $2J$. This proves the asserted expansion.

## Common trace on the negative side

Let $s=-t$ increase into the negative band. In its common-drift coordinate the characteristic velocities are $\pm\sqrt{s}\,d_*(s,y)$ with $d_*(0)=\sqrt{\kappa_1}/q_0$ constant. Write $d_*(s,y)=d_*(0)(1+e_1s+O(s^2))$. Smoothness of the physical coefficients through the circle gives $2e_1=A_1-D_1-\kappa_2/\kappa_1$. The symmetric optical labels of R479 have half-sum $\phi$ and oriented half-difference $\sigma$. Their transport equations yield
$$
 \sigma=\tfrac23 d_*(0)s^{3/2}\bigl(1+\tfrac35 e_1 s+O(s^2)\bigr),\qquad
 \phi=y+O(s^4),\qquad
 x=(3\sigma/2)^{2/3}=\beta s(1+\tfrac25 e_1s+O(s^2)).
$$
The higher vanishing of the change in $\phi$ follows since $\partial_y d_*(0)=0$: its transport equation differentiates $\sigma$ in $y$ and multiplies by $O(\sqrt{s})$. The elliptic side needs no optical continuation. On the negative side the actual radial density in $(x,\phi)$ has root value $A(0)=a_0\beta$ and
$$
 \frac12\partial_s\log A(0)=-C_1-\frac{\kappa_2}{5\kappa_1}.
$$
Indeed its logarithmic derivative is $-A_1+4e_1/5$; the angular Jacobian is $1+O(s^4)$ and the $x_y$ term enters only at higher order. The physical outward momentum $-a_0u_s$ in the variable $Z=\sqrt A\,u$ becomes $\sqrt{a_0\beta}[-Z_x+(\partial_s\log A)/(2\beta) Z]$. Thus the exact matching to the positive cap, divided by $\sqrt{a_0\beta}$, has normalized principal boundary condition
$$
 -Z_x+r_A|D_y|^{2/3} Z +E Z=0 ,
$$
where $(I-\partial_y^2)^{-1/6} E(I-\partial_y^2)^{-1/6}$ has singular values $O(j^{-4/3})$. In particular the complete polar trace agrees with the decaying model through the scalar order-zero boundary term after this common change of variables.

To verify the last replacement, $U_0u=\sqrt{a_0}u$ maps $L_0$ to $L=-\partial_y^2+V_0$ on ordinary $L^2$, with a bounded smooth potential. In the fractional-power integral for $(1+L)^{1/3}-(1-\partial_y^2)^{1/3}$ the resolvent identity gives a right Fourier tail on $|D_y|\ge N$ bounded by
$$
 C\|V_0\|_\infty\int_0^\infty\frac{t^{1/3}\,dt}{(1+t)(1+N^2+t)}
 = O(N^{-4/3}).
$$
The shifts by one change each diagonal fractional power by $O(j^{-4/3})$. The two $H^{1/3}$ trace norms are equivalent by form comparison for $I+L$ and $I-\partial_y^2$, so bounded norm changes preserve all stated singular-value estimates. The classical Airy boundary operator and its perturbed version then differ by a trace-class operator also after the normalized Cayley transform, by the resolvent identity and bounded self-adjoint resolvents. Computing the phase contribution of propagation between the two boundary traces and bounding its complete remainder remain additional steps. [Negative-side optical normalization](../results/R479-the-complete-optical-rotation-row-and-both-regular-turning-derivatives.md)
