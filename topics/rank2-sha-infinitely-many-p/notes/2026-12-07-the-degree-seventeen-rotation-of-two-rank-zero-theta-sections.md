# A degree-seventeen rotation of two rank-zero theta sections and the native alternating derivative

Write $K=\mathbb Q(\delta)$, $\delta^2=-3$, $\gamma=(7+\delta)/2$, $c=\bar\gamma/\gamma$. Use the common $B=1$ coordinates $y^2=x^3+1$ and the sigma frame of [R297](../results/R297-jzero-actual-cm13-mass-kernel-cm7-product-and-angular-source.md). Put $H=\sigma^2x$, so $H(0)=1$ and $H(\zeta z)=H(z)$ for $\zeta\in\mu_6$. This is the actual rank-zero $E_1$ auxiliary line, whose central value is nonzero by the level-36 eta integral. The degree-34 native section in these coordinates is $S=S_1$ with leading term $z^6$. R297 gives $S_{17}(z)=S_1(17^{1/6}z)/17$. Choose the two ordinary formal generators compatibly under this fixed isomorphism when reverting to $E_{17}$.

## The full holomorphic identity

The integral quaternion matrix $B_0=\left(\begin{smallmatrix}1&4\\4&-1\end{smallmatrix}\right)$ satisfies $B_0^\dagger B_0=17I$. Thus
$$
F(z,w)=H(z+4w)H(4z-w)
$$
is an actual section of degree $(34,34)$ without a mixed polarization term. Let $F_{00}$ be its average under the two *independent* copies of $\mu_6$. In the basis $e_j=4^{-j}\sigma^{34}x^{2+3j}$, $0\le j\le5$, put
$$
\begin{aligned}
s&=(-2,-5,-3,-53,28,0),\\
U&=(1024,-27136,-238592,-17408,69632,1024),\\
V&=(-2048,48128,130048,25600,-53248,1024).
\end{aligned}
$$
Here $s=7S/64$ and $U(0)=V(0)=1$. The identity is
$$
F_{00}=V\otimes V-336(S\otimes U+U\otimes S).
\tag{1}
$$
For the genuine unnormalized $M=\mathscr M_\gamma$ of [R300 (9)](../results/R300-jzero-full-theta-prime-core-and-single-euler-measure.md), the three respective eigenvalues on $(S,U,V)$ are
$$
\rho_S=-(7+\delta)/2,\qquad \rho_U=(5-3\delta)/2,\qquad \rho_V=1+2\delta .
$$
In particular $(M_z-M_w)F_{00}=-336(\delta-6)(S\otimes U-U\otimes S)$. This eliminates the entire $V\otimes V$ family.

Here is a complete finite proof. Write $x=z^{-2}\sum x_n z^{6n}$, with $x_0=1$, $x_1=-1/7$. The equation $x''=6x^2$ gives $((6n-2)(6n-3)-12)x_n=6\sum_{j=1}^{n-1}x_jx_{n-j}$ for $n\ge2$. The coefficient of $z^{6n}$ in $\log(\sigma/z)$ is $-x_n/(6n(6n-1))$. Construct $H=\sum h_i z^{6i}$ to $i=10$. For every $0\le a,b\le5$, the $(6a,6b)$ coefficient of $F$ is
$$
\sum_{i+j=a+b}h_i h_j
\sum_{k+l=6a}\binom{6i}{k}\binom{6j}{l}4^{6i-k+l}(-1)^l .
$$
These 36 coefficients agree with the array $vv^t-3072(su^t+us^t)$ after conversion to the $e_j$ basis in each slot. The six basis sections have distinct leading orders $30,24,18,12,6,0$, so the array determines the complete independent-unit average. Multiplication by both integer matrices of R297 (10) verifies the three eigenvalues. As a one-variable check, $F(z,0)/\sigma^{34}=x^2(X-8)(X(X-8)^3-512(X+1)^3)$, $X=x^3$, by doubling twice. The [exact certificate](../scripts/certify_degree_seventeen_rank_zero_rotation.mjs) checks all coefficients and eigenvectors.

## The original ordinary restrictions

Use the strong split ray where the R300 Hecke parameter satisfies $\pi\equiv\bar\pi\equiv1\bmod 68$, and $p>13$. Write $b=\bar\pi$. On this ray the genuine $T_p$ acts as the identity on all degree-34 sections: R300 (12),(16) gives a scalar on the irreducible magnetic theta representation, and its value on $S$ fixes it. This also holds on the $B=1$ model by compatible sextic change. Every degree-34 section $W$ therefore has unit mass $(1-b^{-1})W(0)$. Outside the finite set of denominators of the fixed translated sections below, all readings are bounded without rescaling. For one input write $L_p(W)=\int_{\mathbb Z_p^\times}\log_p u\,d\nu_W(u)$. Thus $L_p(S)=\log_p(1+p)G'_{p,S}(0)$ in the Iwasawa coordinate. A principal-character reading in either variable already applies the separate finite $\mu_6$ averages. Use $\nu$ with the common CM formal generator in both variables.

For a two-variable section $D$, the alternating reading is the integral of $\log_p(x/y)$ over *both* units. The genuine $M_zF$ itself, before subtraction of $M_wF$, has reading
$$
{\cal D}_p=-336(\delta-6)(1-b^{-1}) L_p(S).
\tag{2}
$$
Indeed apply (1) to $M_zF_{00}$. The self-product has zero alternating derivative; the other two terms have opposite readings because $S$ has zero mass. The sum of the same restricted masses, without the logarithm, is exactly $\rho_V(1-b^{-1})^2$. These are identities on the actual principal unit disk. They require no square-root choice or analytic-rank assumption about a new automorphic factor.

## Fixed thirteen-division markings on the rank-zero parent

Let $\Lambda$ be the equianharmonic period lattice and use its real-linear zeta quasiperiod extension $\eta_v$. Choose
$$
Q=c\lambda,\qquad \lambda\in\Lambda/\gamma\Lambda.
$$
This specifies lifts modulo $\bar\gamma\Lambda$ and represents the full kernel $E[\gamma]$. For degree two define
$$
H_Q(z)=e^{-2\eta_Q(z+Q/2)}H(z+Q),\qquad
A_Q(z)=H_Q(z)/H_Q(0),\qquad C_Q=H_Q(0)H_{4Q}(0).
$$
All denominators are nonzero: the two zeros of $H$ are the nonzero points over $x=0$, of order three. Set $A_0=H$. The normalized $A_Q$ only depends on the point modulo $\Lambda$. Its thirteenth power divided by $\sigma^{26}$ is an elliptic rational function over $\overline{\mathbb Q}$: the torsion multiplier is killed, its divisor is algebraic, and its leading Laurent coefficient at $O$ is one. Consequently the normalized series have algebraic coefficients in the common elliptic frame. Away from a fixed finite set of primes these give bounded Amice measures: take the integral thirteenth power in the integral formal parameter and its unique constant-one thirteenth root. The constants $C_Q$ are also algebraic. They are the individual smooth values at $z=0$ in the pull/trace (R300 (9)) applied to $G(z)=H(z)H(4z)$. Each sheet of the algebraic isogeny is étale, its coefficients in the frame are algebraic at the torsion point, and the common $z^{34}$ cancels its possible pole there. This argument only needs the product of the two theta constants.

Direct calculation of the actual frame gives
$$
M_z F(z,w)=\sum_Q C_Q A_Q(cz+4w) A_{4Q}(4cz-w).
\tag{3}
$$
Indeed write the inverse sheet as $(z+\lambda)/\gamma$. The quotient between the sigma frame at $z$ and at $z+\lambda$ contributes $e^{-34\eta_\lambda(z+\lambda/2)}$. Because $\eta_{c\lambda}=\bar c\,\eta_\lambda$, this is precisely the magnetic factor at $cz+Q$. Separating the two $H$ factors gives exponents $-2\eta_Q(cz+4w+Q/2)$ and $-2\eta_{4Q}(4cz-w+2Q)$ whose sum is the required exponent. Changing $\lambda$ by $\gamma\Lambda$ preserves the complete sheet, including its phase. In particular $C_Q$ is independent of the allowed lifts. Formula (3) concerns analytic germs in the fixed algebraic frame, and transfers to the common ordinary formal parameter.

Put $L_1=u+4v$, $L_2=4u-v$, and $\mathcal U_p=\{(u,v)\in\mathbb Z_p^2:L_1,L_2\in\mathbb Z_p^\times\}$. Additive pushforward in (3), followed by (2), gives the full expression
$$
{\cal D}_p=\sum_Q C_Q\int_{\mathcal U_p}
\log_p(cL_1/L_2)\,d\nu_{A_Q}(u)d\nu_{A_{4Q}}(v).
\tag{4}
$$
This includes inputs with one nonunit and removes both cancellation lines. No original unit shell is dropped. The fixed-log part of (4) is exactly
$$
\rho_V(1-b^{-1})^2\log_p(c).
\tag{5}
$$
It is nonzero at each prime in this ray: $b\ne1$ by its norm, and the two distinct norm-13 primes give $c$ infinite order. The kernel of the ordinary logarithm on $\mathbb Z_p^\times$ is the torsion subgroup.

For $Q=0$, the remaining integral of $\log_p(L_1/L_2)$ is zero. The substitution $(u,v)\mapsto(v,-u)$ preserves the identical even measures and exchanges the two linear forms up to sign. For the nonzero $Q$ there are exactly two $\mu_6$ orbits. Both $C_Q$ and the remaining integral are constant on each orbit: $H(\zeta z)=H(z)$ and the simultaneous rotation preserves the ratio and its full domain. Moreover $4$ has order six modulo $13$, so there is one $\epsilon\in\mu_6$ restricting to $4$ on $E[\gamma]$. Then $A_{4Q}(z)=A_Q(\epsilon^{-1}z)$. For either chosen representative, its residual is the self-product integral of
$$
\log_p\frac{u+4\epsilon^{-1}v}{4u-\epsilon^{-1}v}
$$
on the locus where both displayed linear forms are units. Thus (4) consists of (5) and just two fixed translated rank-zero inputs, each with its coefficient $6C_Q$ and its original full-depth self-product measure. The vanishing of this residual has not been established. In particular the explicit nonzero term (5) by itself does not prove the nonvanishing of the sum, or the required cross-prime finiteness.
