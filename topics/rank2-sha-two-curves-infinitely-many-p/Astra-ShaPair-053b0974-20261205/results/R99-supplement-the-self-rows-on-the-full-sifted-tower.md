# Each complete diagonal on the whole sifted cyclic tower

Use the two original signed sections, and let $C$ be the fixed positive integer clearing both self-products as in the diagonal-identity supplement. In the R87–R99 notation write $q=\pi\lambda$ with $\pi$ the chosen ordinary place and $\lambda=\bar\pi$. Put $U_j=(\mathbf Z/q^j)^\times$ and $X_{d,j}=\sum_{c\in U_j}X_{\lambda^j}^{d,d}(c)[c]$. Write $V_d(x_j(c))$ for the signed, parity-gauged fixed Hamilton potential in the R43 autocorrelation supplement on the ray $(c:1)$, with $V_d(x_0)=0$.

There is an exact sitewise equality, including all depths and all tame labels,
$$
             X_{\lambda^j}^{d,d}(c)=\frac C{e_d}V_d(x_j(c)),
                  \qquad e_{137}=1,\quad e_{219}=-1.                  \tag{1}
$$
Indeed set $m_j(t)=\mu_{P_d}(t+q^j\mathbf Z_q)$. By R43, *The original stabilized toric series in every layer is the autocorrelation of the integral Jacobi factor*, (5),
$$
 e_d\lambda^j\sum_{t\in U_j}m_j(tc)m_j(t)
           =V_d(x_j(c))-\lambda^{-1}V_d(x_{j-1}(c)).
$$
The absolutely calibrated scaling in the diagonal-identity supplement (2), with the same marking in both factors, gives the self version of R99 (1):
$$
 C\lambda^j\sum_{t\in U_j}m_j(tc)m_j(t)
           =X_{\lambda^j}^{d,d}(c)-\lambda^{-1}X_{\lambda^{j-1}}^{d,d}(c).
$$
Here the common unit change of the Fourier index merely reindexes $t$. The two factors $\epsilon_{d,q}^j$ multiply to one, as do the two annular signs $\epsilon_{d,q}$. The two parent labels are both the reduction of $c$. Both depth-zero values are exactly zero. Subtraction and induction give (1).

Suppose a finite exceptional set $S$ contains all large split primes at which either original usual primary group is finite, together with all fixed exceptions in the cited results and the primes at most 17. Use the family in the R99 whole-odd and full-tower supplements. Thus $q\notin S$ is split, $q-1=2^u M$, $u=3$ or $4$, and $M$ is odd and squarefree with all its prime factors split and outside $S$. For each of these $q$, every $j\ge1$, and both original curves, one has
$$
       64 X_{d,j}\in I_{\mathbf Z[U_j]}^4,\qquad
       64\big(X_{137,j}+3X_{219,j}\big)\in I_{\mathbf Z[U_j]}^4 .     \tag{2}
$$
All group-ring coefficients here are rational integers by the diagonal reflection and exchange of the two equal factors. All projections below sum over the full fibres.

To verify (2), the total augmentation is zero by the exact unit mass at the root and the true diagonal child recurrence. At each prime $r\mid|U_j|$, the averaging idempotent on the prime-to-$r$ subgroup identifies its component over $\mathbf Z_r$ with the ordinary pushforward to the $r$-Sylow quotient. On the complement $1-e$ is already an idempotent in $I$. For $\ell\mid M$ the quotient is $P=C_\ell$. Let $Y'_d$ be the projection of $\sum_{c\in U_1}V_d(x_1(c))[c]$. Its inversion involution fixes it by the autocorrelation; no conjugation of coefficients is used. The actual cross-study supplement (4) gives
$$
          (Y'_d)^2=\frac{k_d}{4q} A_d A_d^\#
                   \ \in I^{2s_d}\mathcal O[P],
       \qquad s_d=2+\operatorname{corank}_{\mathbf Z_\ell}
                              \Sha(E_d/\mathbf Q)[\ell^\infty].
$$
All fixed scalars in the inclusion are integral units at these study places after the fixed exclusions. The original R28 even-corank bound gives $s_d\ge4$ at the stipulated infinite usual primary group. Reducing at a place above $\ell$, in its residue field group ring $k[T]/T^\ell$, a first degree $a<4$ would give a nonzero degree $2a<8<\ell$ in the square. Thus the projected $Y'_d$, which has integer coefficients, belongs to $I^4$ modulo $\ell$. It has augmentation zero exactly. Lifting a fourth-ideal representative gives a difference in $\ell I$; the full-tower cyclic relation $12\ell I\subset I^4$ and $\ell>3$ give the integral local inclusion. Formula (1) at $j=1$ now gives the required inclusion for the actual projected $X_{d,1}$.

Write $t=\lambda+\pi$, and $X_{d,0}=0$. The true unstabilized diagonal tree has
$$
   {\rm pr}_{j+1,j}X_{d,j+1}=tX_{d,j}-{\rm Inf}_{j-1,j}X_{d,j-1}.
$$
Consequently ${\rm pr}_{j,1}X_{d,j}=B_{j-1}X_{d,1}$ with $B_0=1,\ B_1=t,\ B_a=tB_{a-1}-qB_{a-2}$. This retains all higher fibres and requires no invertibility of $B_a$. It proves the $\ell\mid M$ claim at every depth.

At the wild study prime $q$, the original measure $M_d^\# M_d$ is in $T^4$ since the original $M_d$ has order at least two in the assumed infinite case. Project the second equation in the proof of (1) to the principal finite quotient; its unit-cell term is the finite pushforward of exactly that measure times $C\lambda^j$. The other term is $\lambda^{-1}$ times the unnormalized inflation of the parent on the wild groups. For $j\ge2$ the $q-1$ tame labels on each fixed wild child map bijectively to those on its parent. Inflation sends $I^4$ into $I^4$, being multiplication of a polynomial lift by the group norm of the kernel. The base wild projection at depth one is zero. Since $\lambda$ is a $q$-adic unit at the chosen place, induction gives the wild inclusion. The use of a larger local coefficient ring for $M_d$ is harmless: the resulting table is rational integral and the augmentation ideal membership descends by faithful flatness.

At primes not dividing $|U_j|$ augmentation suffices. At 2 use $12|U_j|I\subset I^4$, obtained from the explicit cyclic relation in the full-tower supplement. Its 2-part divides $64$. These local memberships give (2) over $\mathbf Z$. In particular the two finite-difference primitives on the true angular boxes of the four-square supplement are integral after this same fixed multiplication by 64. Their affine or additively separated restrictions remain statements about the unaveraged table.
