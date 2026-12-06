# R461. A full-circle phase condition for positive return to either reflecting waist

Use $ds=w\,d\tau$ and the notation of [R459](R459-a-full-circle-curvature-budget-for-an-ordinary-reflecting-waist.md). The data have material period $\pi/2$. On the band suppose $Q>0$ and $\langle P\rangle=0$. The latter holds for the reflected inputs here and is preserved by Codazzi. Angular means and primitives use the original material angle $\theta$. Define
$$
 q=\langle Q\rangle,\quad \psi=\partial_\theta^{-1}P,\quad
 \chi=\partial_\theta^{-1}(Q-q),\quad
 J=\langle P\chi\rangle+\frac{u}{2}\langle\psi^2\rangle ,
$$
where both primitives have zero mean. Put $A=q\langle P^2/Q\rangle$ and $B=q\langle1/Q\rangle-1$.

**Identity.** On any such band, including signed $k$,
$$
 (wJ)_\tau=w\left(A+kB-\frac{u^2+k}{2}\langle\psi^2\rangle\right). \tag{1}
$$
Indeed write $s_0=\langle S\rangle$ and $\eta=\partial_\theta^{-1}(S-s_0)$. From $P_\tau=S_\theta-uP$ and $Q_\tau=P_\theta+uS$ one has
$$
 \psi_\tau=S-s_0-u\psi,\qquad \chi_\tau=P+u\eta .
$$
For $C=\langle P\chi\rangle$ this gives
$$
 C_\tau=-\langle S(Q-q)\rangle+\langle P^2\rangle-uC
          +u\langle P\eta\rangle
       =A+kB-uC-u\langle\psi(S-s_0)\rangle ,
$$
using $QS-P^2=k$ and angular integration by parts. Substituting $S-s_0=\psi_\tau+u\psi$, $u_\tau=-k$, and $w_\tau=uw$ proves (1). This proof also applies to continuous shape data of a $C^2$ isometric immersion with smooth metric. Angular mollification preserves the two linear Codazzi equations, and each product in the integrated identity converges uniformly on compact bands.

**Continuation across zeros of $Q$.** For continuous complete shape data obeying Gauss and Codazzi and $\langle P\rangle=0$, the same $J$ is defined for signed $Q$. Keep $S$ as an independent shape entry in the calculation above. Before any division by $Q$, the first two terms in $C_\tau$ are $q\langle S\rangle-k$. Thus on the whole band
$
 (wJ)_\tau=w\left(q\langle S\rangle-k-\frac{u^2+k}{2}\langle\psi^2\rangle\right).
$
This formula applies through the zero set of $Q$ by the same integrated Codazzi argument. In particular a continuous negative-curvature continuation can be monitored using its three actual shape entries even while $Q$ changes sign. For $Q>0$ the identity $q\langle S\rangle-k=A+kB$ recovers (1).

**Positive return.** Let $k\ge0$ and suppose that at each slice at least one of the following two inequalities holds,
$$
 (u^2+k)\max_\theta Q\le 32q,\qquad u^2+k\le128/\pi^2. \tag{2}
$$
Then $wJ$ increases weakly. No sign condition on $u$ is required. For the first inequality, the lowest nonzero frequency is four, so $\langle\psi^2\rangle\le\langle P^2\rangle/16\le (\max Q)A/(16q)$. For the second, the smaller of the two total variations between a maximum and a minimum on a circle is at most half the full variation. Thus $\operatorname{osc}\psi\le(\pi/4)\langle|P|\rangle$. Its variance is at most $(\operatorname{osc}\psi)^2/4$, and $\langle|P|\rangle^2\le q\langle P^2/Q\rangle$. Both bounds in (2) therefore make the right hand side of (1) nonnegative.

At an ordinary waist $u=P=0$ one has $J=0$. At a twisted waist $u=0$, $Q(\theta+\pi/4)=Q(\theta)$ and $P(\theta+\pi/4)=-P(\theta)$; uniqueness of the zero-mean primitive makes $\chi$ invariant under the same shift, so $\langle P\chi\rangle=0$. Consequently every inlet of a band satisfying (2) up to either waist must have $J\le0$. More precisely, its $-wJ$ is the integral of the right hand side of (1) up to the waist. Later negative curvature or failure of both conditions in (2) changes the return test.

**Profiles currently under study.** In the [positive tail from the actual nonplanar waist](../notes/2026-12-06-e68bc6c3-twisted-waist-positive-tail.md), the 32-mode material quadrature at its zero-curvature opening gives $J\simeq-.10678594$. The sampled quantity $(u^2+k)\max Q/q$ runs from approximately $2.845$ at this opening to $15.571$ at the waist. At $\tau=.55$ the two-stage negative calculation with subsequent recovery of positive $Q$ instead gives $\langle P\chi\rangle\simeq.02419436$, $\langle\psi^2\rangle\simeq.01433154$ and $u\simeq.80702107$, hence $J\simeq+.02997729$. These computed signs distinguish the inputs even after $Q$ has become positive again. The recorded finite-band observations are floating calculations. The theorem excludes a proposed genuine connection only when its boundary sign and the hypotheses throughout the intervening band are established.

For the second calculation the starting port is the $\,.86$ scaled donor at $w=1.701165713$. The prescribed curvature is $k=c+(k_0-c)e^{-\tau/.015}+(-.48-c)B_{.025}(\tau-.065)+.34B_{.038}(\tau-.42)$, where $c=-.25$ and $B_g(x)=(1-e^{-\max(x,0)/g})^2$. The run uses $576$ characteristic labels, $1024$ material angles and $112$ radial cuts. The source port and output port have SHA-256 digests $79e0aa52d01072fac6e375bfb0fe52e38500a376d3c45b1856bc4876469a6a6e$ and $97d9a8c82c817bf0d67476a81e03d8afd42956c5b3740938abc265160c29fb75$ respectively. The [Fourier observer](../notes/2026-12-06-e68bc6c3-full-circle-phase-action.mjs) accepts either generated material port. With $Q=q+\sum q_j\cos(4j\theta)$ and $P=\sum p_j\sin(4j\theta)$ it evaluates $C=\sum p_jq_j/(8j)$ and $\langle\psi^2\rangle=\sum p_j^2/(32j^2)$.
