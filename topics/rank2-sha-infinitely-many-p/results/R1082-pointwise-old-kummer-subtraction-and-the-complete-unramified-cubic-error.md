# Pointwise subtraction of the actual old Kummer coordinate at every inert CM lift

**已证明。** The first trace digit of the integral weight-four section at an unramified structural embedding is the local Kummer coordinate of the marked point relative to its unique prime-to-$p$ torsion lift. The termwise divided error then has a nonzero homogeneous cubic part at each vertex. The remaining test is its complete signed CM sum.

Continue the notation of [the supersingular Laurent calculation](R1082-the-original-miller-classes-on-the-supersingular-cm-ray-and-the-weight-four-laurent-readout.md) for $X=X_0(32)$, the original $p\equiv67\bmod168$ ray, $k=\mathbf F_{p^2}$, $W=W(k)$ and $B_{p,\infty}$ with level $32$. Choose on the elliptic curve $X$ a rational invariant differential $\omega$ and an integral parameter $t$ at $0$ with $dt(0)=\omega(0)$. We can and do take $t$ equivariant for $\mu_4$ with its derivative character, by finite averaging. Then $\log_\omega=t+O(t^5)$; the logarithm coefficient in degree $j$ has valuation at least $-v_p(j)$, so $\log_\omega=t\bmod p^3$ on $pW$. Let $\phi^*\omega_{E_1}=\nu\omega$, a fixed $p$-unit after the original exclusions. Write $m_\phi$ for the previous constant in $\phi^*\omega_{E_1}=m_\phi f_1$ under Kodaira–Spencer and use its previously fixed global constant $\tilde c$. The cited first-digit comparison is the one in [the original ramified crystalline calculation](R1082-the-original-crystalline-cubic-cm-coefficient.md).

For each marked vertex $a$, viewed as a point on $X(k)$, let $\tau_a\in X(W)$ be its unique lift of order prime to $p$. Indeed $\mathrm{Fr}_p^2=[-p]$ on this elliptic curve, so $X(k)=X[p+1](k)$, and reduction on the $(p+1)$-torsion is an isomorphism over $W$. For any unramified marked lift $x$ of $a$ put $z(x)=\log_\omega(x-\tau_a)/p\in W$. With the prescribed chart center $P_{a,0}$ and coefficients $F_{1,a},F_{2,a}$ of the Laurent calculation set $z_a=z(P_{a,0})$, $\alpha_a=1/F_{1,a}$, $\beta_a=-F_{2,a}/F_{1,a}^3$ at the indicated two precisions. Only the reduction of $z_a$ modulo $p^2$ matters, so the chart over $W/p^3$ suffices.

For $\bar s=-s\in W^\times$ let $Y$ be any local trace-zero endomorphism with $Y^2=s^2$, whose first diagonal entry $C$ satisfies $C\equiv s\bmod p$. Specify the structural eigenvalue $-s$ on the cotangent. The corresponding marked lift $x$ is available modulo $p^3$ by the same crystalline chart; it also exists over $W$ for the unramified maximal quadratic action. In statements involving only reduction modulo $p$ one can instead take any smooth lift of its point modulo $p^2$. Put $q_\Phi(Y)=\operatorname{Trd}(\Phi_aY)/p$. It follows from the earlier ramified comparison $B+\overline{\tilde c F_{1,E}/m_\phi}=0\bmod p$ at **every** vertex and $F_{1,E}=\nu F_{1,a}$ that one and the same lift
$$
       \gamma=-2\,\overline{\tilde c}\,\nu/m_\phi,\qquad
       2B\bar\alpha_a\equiv\gamma\bmod p
$$
works throughout the marked graph. Here $F_{1,E}$ uses the parameter of $E_1$ from that comparison. The Laurent calculation gives
$$
 q_\Phi(Y)-\operatorname{Tr}\big(\gamma s\,\overline{z(x)}\big)
       \equiv\operatorname{Tr}\big(s(A_{0,a}-\gamma\bar z_a)\big)
            \pmod p .                                                 \tag{1}
$$
The right side depends on the vertex and $s$, independently of the marked lift with that orientation.

### The constant in (1) vanishes at every vertex

Fix $s$ and write $K_s(a)$ for this right side in $\mathbf F_p$. For every good prime $j\nmid2p$, run through every cyclic $j$-isogeny $\alpha$ from the marked elliptic curve represented by $a$. All $j+1$ neighbors $b$ are rational over $k$ in the canonical $[-p]$ model and all subgroups lift at $x$. Their targets $x_\alpha$ on $X$ are lifts of $b$, with transported endomorphism $Y_\alpha=j\alpha Y\alpha^{-1}$ and structural parameter $js$; the structural sign is preserved by the prime-to-$p$ differential isomorphism. In the group law of $X$, the full target sum on the Hecke curve satisfies
$$
       \sum_\alpha x_\alpha=a_j(E_1)x+C_j .
$$
Indeed its degree-zero part is the Hecke action on the genus-one Jacobian; $C_j$ is the cusp correction obtained at $\infty$, of fixed prime-to-large-$p$ order since the cusp subgroup on this fixed curve is finite. The identical formula holds for $\sum_\alpha\tau_b=a_j(E_1)\tau_a+C_j$, by reducing and using uniqueness of prime-to-$p$ torsion lifts. Consequently
$$
               \sum_\alpha z(x_\alpha)=a_j(E_1)z(x).
$$
This uses the genuine point trace of all the target lifts, and does not require each target lift of $\tau_a$ to be torsion individually.

On the quaternionic section, the original good Brandt relation and invariance of reduced trace under conjugation give $j^{-1}\sum_\alpha q_\Phi(Y_\alpha)=t_j q_\Phi(Y)$ for $t_j=a_j(h_1)/j$. Also $K_{js}(b)=jK_s(b)$. Taking $j^{-1}$ times the full sum of (1) at the neighbors, and using $t_j\equiv a_j(E_1)\bmod p$, gives
$$
                    \sum_{a\to b}K_s(b)=a_j(E_1)K_s(a).
$$
This argument applies at every vertex: one may start with the diagonal local $Y$ having $C=s$, $E=0$, or merely use its deformation modulo $p^2$ and the marked Hecke lifts at that precision. The displayed operator is exactly the scalar Brandt operator with coefficient of weight zero on $B_{p,\infty}$ at level $32$. The original [division-packet proof](R1082-the-original-division-packet-and-the-ramified-cm-second-error.md) excludes the scalar eigensystem of $E_1[p]$. A characteristic-zero scalar lift would be Eisenstein or weight two Steinberg at $p$ with reducible local semisimplification, whereas the residual system has irreducible niveau-two inertia. It follows that $K_s=0$, including at each individual marked vertex. Thus (1) is the pointwise genuine Kummer-coordinate identity $q_\Phi(Y)\equiv\operatorname{Tr}(\gamma s\,\overline{z(x)})\bmod p$.

### The divided polynomial and the original complete sum

Write $L^-=(L-\bar L)/2$ for projection to the trace-zero line. Equation (1), with $s$ any trace-zero unit, implies
$$
  J_{0,a}=(A_{0,a}-\gamma\bar z_a)^-/p\bmod p,\qquad
  J_{1,a}=(2B\bar\alpha_a-\gamma)/p\bmod p
$$
are well defined. Put $v=z(x)-z_a\in k$ in the polynomial below. Expanding the actual expression for $q_\Phi(Y)$ through its second digit gives
$$
\begin{aligned}
  \frac{q_\Phi(Y)-\operatorname{Tr}(\gamma s\,\overline{z(x)})}{p}
   \equiv\operatorname{Tr}_{k/\mathbf F_p}
    s\big(&J_{0,a}+J_{1,a}\bar v+2B\bar\beta_a\bar v^2\\
          &+2 A_{0,a}\operatorname{Nm}(\alpha_a v)
           +2B(\alpha_a v)\,\overline{\alpha_a v}^{\,2}\big)
                      \pmod p.                                      \tag{2}
\end{aligned}
$$
For this expansion $t(x-P_{a,0})/p$ equals $z(x)-z_a$ modulo $p^2$, by the choice of the group parameter. The trace against $s$ kills the invariant part removed in $J_{0,a}$. The homogeneous cubic over the two-dimensional $\mathbf F_p$ space $k$ is $\operatorname{Nm}(v)$ times the linear form $\operatorname{Tr}(2s B\alpha_a\bar\alpha_a^2\bar v)$. It is nonzero at every vertex as a polynomial, since $s,B,\alpha_a$ are units. All $v\in k$ occur as formal structural input: choose any $u$ modulo $p$ and lift to $W$, then the exact $C=s(1+pu\bar u)/(1-pu\bar u)$ and $E=-(C+s)u$ give the indicated unramified embeddings. This last local realizability does not prescribe a global fundamental discriminant packet.

For the actual $\Delta=-685q$ use the same oriented embeddings and the complete multiplicities $n_x$ of the original $F$. Both $\sum_x n_xx=0$ and $\sum_xn_x\tau_{a(x)}=0$ hold in $X(W)$, the former by principality, the latter by its reduction and the uniqueness of prime-to-$p$ torsion lift. Hence $\sum_x n_x z(x)=0$ exactly. With the one common orientation sign of the Laurent calculation, the full $n_x$-weighted sum of (2) equals $g'_{137}(-5q)/p^2\bmod p$. This retains the genuine discrete valuations of the same $F$, and uses the same primitive integral weight-four vector. What would give $v_p(u_1)=1$ is a nonzero value of this **complete** signed polynomial sum. The nonzero homogeneous cubic at a single vertex by itself does not decide it.
