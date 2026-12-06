# R488. The whole central Jacobi propagation through its first angular antiderivative

Fix a compact closed strip strictly between two regular turning circles of the real residual-corrected scalar Jacobi operator in [R476](R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md). This result propagates both waves and the physical scalar mean without cutting off angular Fourier modes. It identifies the angular order $-1$ term in each transported label and leaves a bounded $H^{-1}\to H^1$ operator, including all repeated interactions. It uses physical conformal time on the strip.

Write the unit-frame corrected flux coefficients as $D=\widetilde A_{11}$ and $E=\widetilde A_{12}$, with $D\ne0$, and let $h=\sqrt{-\det\widetilde A}=\sqrt{-K}/W>0$. Assume smooth coefficients on the strip at first. For $\sigma_i\in\{+1,-1\}$ write $j$ for the other index and define
$$
 c_i=(E-\sigma_i h)/D,\quad
 b_i=-(\partial_\tau+c_j\partial_\theta)\log\sqrt h,\quad
 s_i=b_i/(c_i-c_j),\quad
 d_i=\frac{\sigma_i w^2V}{2h}+b_i s_j.
$$
Here $V$ includes the off-shell $3F$ term. Let $\Phi_i(\tau,\alpha)$ be the flow of $c_i$ starting from the identity at $\tau=a$. Define $I=\partial_\theta^{-1}$ with zero output on constants. The first transport coefficient in the initial angular labels is
$$
 P_i(\alpha)=\int_a^b
 \partial_\alpha\Phi_i(\tau,\alpha)\,d_i(\tau,\Phi_i(\tau,\alpha))\,d\tau .
$$
In particular $\langle P_i\rangle_\alpha=\int_a^b\langle d_i\rangle_\theta\,d\tau$. This average can be evaluated without differentiating a fitted return conjugacy.

The exact propagator factorizes into two explicit invertible face transformations at the entry and exit, the two density transports, and an operator of the form
$$
 \mathbf 1+\operatorname{diag}(P_+ I,P_- I,0)+R,\qquad
 R:(H^{-1})^2\oplus\mathbb R\longrightarrow(H^1)^2\oplus\mathbb R .
$$
The final component carries the scalar mean. Face transformations and their order $-1$ terms are part of the result; they must be matched to the actual turning collars. The factorization and a norm rule for its whole remainder follow.

## Physical conservation equations

Set $z=y_\theta$, $\pi=Dy_\tau+E z$, $f_i=(\pi+\sigma_i h z)/(2\sqrt h)$ and $m=\langle y\rangle$. The Jacobi equation is
$$
 z_\tau=\partial_\theta((\pi-Ez)/D),\qquad
 \pi_\tau=-\partial_\theta((E\pi-h^2 z)/D)+w^2Vy .
$$
For $T_i f=\partial_\tau f+\partial_\theta(c_i f)$, addition of the two flux equations and differentiation of $\sqrt h$ give
$$
 T_i f_i=b_i f_j+\frac{w^2V}{2\sqrt h}
 \left[m+I\left(\sum_l\frac{\sigma_l f_l}{\sqrt h}\right)\right],
 \qquad
 m_\tau=\left\langle(\pi-Ez)/D\right\rangle .
$$
The compatibility $\langle z\rangle=0$ propagates by the first conservation equation. One can use the displayed augmented system on arbitrary initial triples and then restrict to the compatible subspace. All maps involving the scalar component with smooth angular coefficients act from the full $H^{-1}$ space to the full $H^1$ space, using Sobolev duality.

In the calculation below, order zero means bounded on $H^{-1}$, $L^2$ and $H^1$; order $-1$ means bounded both $H^{-1}\to L^2$ and $L^2\to H^1$; order $-2$ means bounded $H^{-1}\to H^1$. Use inhomogeneous weights $\max(1,|n|)$ and the same definitions for the augmented vector. Products of two order $-1$ operators have order $-2$. Multiplication by a $W^{1,\infty}$ function is bounded at the three base indices.

## Two exact commutators and both face transformations

Use the full resolvent $J=(\partial_\theta+\ell)^{-1}$, $\ell\ge1$. It has order $-1$ and base operator norm at most $1/\ell$. The difference $J-I$ has order $-2$, including its constant row. For a smooth multiplier $c$, $Jc-cJ=-Jc_\theta J$. Thus, up to an explicitly bounded order $-2$ term, the right hand side in the two nonconstant components of the flux system has the form $Bf+V_1J f$, with $B_{ij}=b_i$, $B_{ii}=0$ and $(V_1)_{il}=\sigma_l w^2V/(2h)$. This describes the full functions $f_i$, including their means.

The following identities hold on smooth angular functions without approximation:
$$
 \begin{aligned}
 T_i sJ-sJ T_j={}&(c_i-c_j)s+
     [s_\tau+(c_i s)_\theta-\ell(c_i-c_j)s]J
      -\ell sJ(c_j)_\theta J,\\
 T_i tJ^2-tJ^2T_j={}&(c_i-c_j)tJ+
     [t_\tau+(c_i t)_\theta-\ell c_i t]J^2
       +tJ(c_j)_\theta J+\ell tJ^2c_j .
 \end{aligned}
$$
They follow from $\partial_\theta J=J\partial_\theta=1-\ell J$. All commutators are between the indicated different scalar transports.

Define off-diagonal matrices $S_{ij}=s_i$ and
$$
 T_{ij}=t_i=
 \frac{(V_1)_{ij}-(s_i)_\tau-(c_i s_i)_\theta}{c_i-c_j}+\ell s_i
       =t_i^0+\ell s_i
$$
with zero diagonal. Set $K_1=\mathbf1+SJ$ and $K_2=\mathbf1+T J^2$, leaving the true mean component unchanged. Use the largest of the three base multiplier norms and its induced matrix norm. For example, choose
$$
 \ell\ge\max(1,8\sup_\tau\|S\|,\sqrt{8\sup_\tau\|T^0\|}).
$$
Then $\|SJ\|\le1/8$, $\|TJ^2\|\le1/4$ and both face transformations are invertible on all three spaces. Their inverse bounds follow by the geometric series.

Substitute $f=K_1g$ in the flux system. The first commutator removes the order-zero off-diagonal matrix $B$. Its order $-1$ angular matrix is $B S+V_1-E_1$, where $(E_1)_{ij}=(s_i)_\tau+(c_i s_i)_\theta-\ell(c_i-c_j)s_i$. Indeed $K_1^{-1}-\mathbf1=-K_1^{-1}SJ$ has order $-1$, so multiplying this surviving first-order antiderivative by the inverse changes only an order $-2$ term. The diagonal entries are precisely $d_i$. Now put $g=K_2Z$. The second commutator removes the order $-1$ off-diagonal term. The displayed identities list the remainders from these steps as products of bounded multipliers and two resolvents, or terms involving $J-I$ or the finite mean component. This proves
$$
 T_i Z_i=d_i I Z_i+(\mathcal R_2 Z)_i,\qquad
 \mathcal R_2:H^{-1}\longrightarrow H^1 .
$$
The time derivatives of $s_i$ and $t_i$ in these formulas must be retained. In particular no pointwise bound on the second optical derivative of a half-density has been used in the order $-1$ coefficient.

## Complete time evolution

Pull back densities by $G_i=(\partial_\alpha\Phi_i)\, Z_i\circ\Phi_i$ and carry the mean as a scalar. These pullbacks and their inverses act on all three base spaces. Bounds follow from the positive lower and upper derivative bounds on $\Phi_i$, its second derivative, the chain rule and duality. These derivatives can themselves be bounded from $c_{i,\theta}$ and $c_{i,\theta\theta}$ by differentiating the flow equation.

For $G=\Phi' z\circ\Phi$, one has exactly
$$
 (Iz)\circ\Phi=I G-\langle z\rangle(\Phi-\mathrm{id})+C(z).
$$
Differentiating proves the equality up to the displayed constant. Its value is obtained by taking the angular average, and is bounded on $H^{-1}$ since $Iz\in L^2$. Both extra terms give smooth finite-dimensional angular outputs. Consequently the pulled-back evolution is
$$
 G_\tau=\mathcal L(\tau)G,\qquad
 \mathcal L=\operatorname{diag}((\Phi_i' d_i\circ\Phi_i)I,0)
             +\mathcal E_2(\tau),\qquad
 \mathcal E_2=O(-2).
$$
All products and conjugations above preserve the specified operator bounds. Set $A$ equal to the time integral of the larger of its two order $-1$ operator norms, $B_0=\int\|\mathcal L\|_{H^{-1}\to H^{-1}}$, and $C=\int\|\mathcal E_2\|_{H^{-1}\to H^1}$. Two integrations of Duhamel's formula bound the whole final remainder by
$$
 \|R\|_{H^{-1}\to H^1}\le C+\tfrac12 A^2 e^{B_0}.
$$
This includes every subsequent angular interaction. To recover the physical variables, apply $(K_1K_2)^{-1}$ at entry, and at exit undo the density pullback and apply $K_1K_2$. The original coefficient and its first angular derivatives, the two commutators, and the flow derivative bounds supply a direct norm calculation for $A,B_0,C$.

The same conclusion holds across finitely many radial subdivisions with piecewise smooth coefficients, common continuous $h,s_i,c_i$, natural continuous $y,z,\pi$ at the interfaces, and separated speeds, provided the one-sided norms above are finite. The first transformation then agrees at each seam. A jump of the second transformation gives $K_{2,+}^{-1}K_{2,-}=\mathbf1+K_{2,+}^{-1}(T_- -T_+)J^2$ in the transformed variables. These are additional order $-2$ factors of specified norm. Multiplying the finitely many strip propagators preserves the stated factorization, since products of their order $-1$ terms have order $-2$. A common-$C^2$ time spline for a scalar with smooth angular coefficients has continuous $s_i$ on a closed regular negative strip; one-sided derivatives of $s_i$ or $t_i$ need not agree. This observation does not give the higher contact hypotheses at a turning circle.

## Prices on one frozen threefold strip

On the 539-node [frozen centered scalar](../notes/2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-nodes.md), a 128-angle observation of its principal negative strip gives, after omitting .02 conformal time at each end, $\max |s_i|\simeq65.66$, $\int\max_{\theta,i}|d_i|\,d\tau\simeq15.73$. With .04 trimmed these observations are approximately 36.30 and 11.78. In the sign convention $D<0$, the slower velocity is $c-\sqrt{-k}/Q$ and its coefficient is $-w^2V/(2h)+b_i b_j/(c_j-c_i)$. These are binary64 samples. They do not enclose coefficient derivatives, the full $A,B_0,C$, or a Schur inverse. The [price observer](../notes/2026-12-06-e68bc6c3-central-physical-jacobi-normal-form-prices.mjs) and [price receipt](../notes/2026-12-06-e68bc6c3-central-physical-jacobi-normal-form-prices.json) record this calculation. The [principal-return observations](../notes/2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-optical-receipt.json) identify the corresponding frozen material input.

Joining these two physical face transformations to both genuine turning collars, obtaining the full regular-pole response, controlling the arithmetic and finite obstructions, and solving the nonlinear sphere remain separate requirements.
