# A second family of Airy phases for a waist interchanging the two sides

**Proved.** The [large-coefficient strip](./R940-the-large-coefficient-Airy-system-has-only-a-finite-obstruction-off-one-shifted-arithmetic-set.md) and its [arbitrary elliptic end](./R940-the-positive-strip-can-have-arbitrary-elliptic-coefficients.md) allow a second type of registration of the central circle. Use all their conventions except at $l=-A$. Write $+$ and $-$ for the projections invariant and anti-invariant under $z\mapsto z+\pi/2$ on the $\pi$-periodic space. Thus $+$ has indices $0\bmod4$ and $-$ has indices $2\bmod4$. Replace $q(l)=0$ by
$$
                           q_+(l)=0,\qquad p_-(l)=0.                    \tag{1}
$$
These are the second-form symmetry conditions when a coordinate reversal in the transverse direction interchanges the sides with a quarter shift in angle. The middle computational circle need not be the geodesic waist.

Keep condition (2) of the shifted Airy result for the $+$ indices, and put
$$
             C=\tfrac12\int_l^0 V_0(t)(-t)^{-1/2}\,dt .
$$
For the other indices impose
$$
         C+5/(72\gamma)\notin
              \{-\pi n/(16 f'(x)): n\in\mathbb Z\}.                     \tag{2}
$$
One may restrict this set to the integers $16m^2 f((4k-1)/(4m))$ occurring for arbitrarily large $m=2\bmod4$ with $|x-(4k-1)/(4m)|=O(m^{-2})$. The conclusion is again a Fredholm integral operator of index zero, with finite borders of equal size allowed as before.

## The second determinant

Only $m=2\bmod4$ needs a different scalar propagator. Set $\sigma=C/\sqrt A$ and use the homogeneous left condition
$$
                      P(l)+\sigma P'(l)/m^2=0.
$$
The scaled determinant on the right solution of (4) of the shifted result is now
$$
 m R_m(l)+\sigma R_m'(l)/m
       =A^{-1/4}\{m\sin J_m-(5/(72\gamma)+C)\cos J_m\}+o(1).             \tag{3}
$$
To verify the value correction, write $u=2v^{3/2}/3$, $Y=\sqrt\pi\,v^{1/4}\operatorname{Ai}(-v)$. It satisfies $Y''+Y=-5Y/(36u^2)$ with leading sine $\sin(u+\pi/4)$ and its differentiated asymptotic, by the [Green calculation](./R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md). In the integral from $u$ to infinity the kernel is $-5\sin(s-u)/(36s^2)$. The first integration on the leading sine gives $-5\cos(u+\pi/4)/(72u)$ plus $O(u^{-2})$ by one integration by parts in the doubled phase. The remaining iterates cost $O(u^{-2})$ by the exponential series of the integrated majorant. The right boundary correction is exponentially small as before. This proves (3). If the desired lower bound by $c(1+m|\sin J_m|)$ failed, put $\Delta=mx-k+1/4=O(1/m)$. Now $m\tan J_m=\pi m\Delta+o(1)$ and $16m^2 f((4k-1)/(4m))=-16 f'(x)m\Delta+O(\Delta^2)$, contradicting (2).

## The altered feedback

At finitely many smaller such $m$ choose $\sigma_m$ avoiding a zero determinant, and at all others set $\sigma_m=\sigma$. Build the same Green function using the new homogeneous scalar left condition. In (5) of the large-coefficient proof the reflected coefficient now has bound $C_1/(1+m|\sin J_m|)$, by (3) and the same scaled Wronskian, since the scaled left functional on $D_m$ is $O(m)$. Direct estimates are unchanged. On these indices prescribe the trial left datum
$$
        P(l)+\sigma_m P'(l)/m^2=(\sigma_m/m)r_j(l).
$$
Here $r_j$ is the trial scaled derivative, so the new equation enforces $p_-(l)=0$ exactly at a fixed point. Green integration gives the left contribution
$$
             -\partial_u G_m(t,l)(\sigma_m/m)r_j(l)
$$
since $G_m(t,l)=-(\sigma_m/m^2)\partial_u G_m(t,l)$. The extra derivative is thus paid for in the same scaled bounds. At the $+$ indices use (9) of the linked calculation, with the additional trial term $(b(l)q_-(l))_j$ in the prescribed left derivative. Take $q_0(l)=0$ in the forward mean integration as before. Consequently the projected equation for $q_+(l)$ at the fixed point is
$$
 (\partial_z+b_+(l))q_+(l)=\text{constant},\quad
                             \langle q_+(l)\rangle=0 .
$$
The integrating-factor argument gives $q_+(l)=0$. The equivalence in the interior and at the right boundary is unchanged. This also works under sufficiently small complex perturbations by the same bounded algebraic inverse.

For the compactness argument the extra $+$ trace term is off diagonal between the two classes, and the substitution of the leading expression for $q$ at the trace has compact error by (8) of the shifted proof. At the $-$ indices only the left contribution of (10) there changes. Its diagonal evaluation is now
$$
                    -\sigma_m (R'_m(l)/m)^2 .
$$
Along sequences with $m|\sin J_m|$ bounded this tends to $-\sigma\sqrt A=-C$. The bulk contribution still tends to $C$ and the $W_0$ term to zero. Thus the diagonal vanishes in the squared reflected operator for this class too. For each fixed nonzero frequency difference simultaneous near-resonance of the two classes would put an integer multiple of $\gamma$ in $\pi/2+\pi\mathbb Z$, impossible. Within either class the original irrational separation applies. This proves square compactness with just the bounded outgoing return. For a general elliptic end the proof with frozen angles is also unchanged. Its left solution still contains a growing term with coefficient one and a right term with coefficient bounded by a polynomial in $m$. In the slow variation estimate (9) there the two left conditions at shifted frequencies may now differ. For fixed positive cutoff both solutions and their scaled derivatives are exponentially small at $l$, so the induced left discrepancy is at most a polynomial times that exponential, with bounded or polynomial propagation by the estimates just proved. The rest of the norm-limit argument is identical. This gives index zero and the bordered result.

The two different small divisors concern the geometry. This lemma does not assume that the material coordinate change across the new interface has already been solved, or that an actual large saddle-waist sphere is available.
