# R1762 — The original ordinary tangent digit from one residue-field division polynomial

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-original-ordinary-tangent-digit-from-one-residue-field-division-polynomial.md)。以下保留全部证明正文。

# The original ordinary tangent digit from one residue-field division polynomial

Let $E_1:y^2=x^3+1$, $d=90$, and $C=\sigma^dP_{225}(x^3)$ in the reduced Néron frame. At a sufficiently large ordinary prime $q=\pi a$ take $\pi$ to induce Frobenius and $a=\bar\pi$. Write $D_\omega=d/\omega$, $k_1=\eta_\pi/a$. Use the full logarithmic moment $m_\pi$ of the original numerator on the units, in the coordinate $\log\langle b\rangle/\log(1+q)$. Its nonvanishing tests the first derivative of the marked Mellin quotient because the numerator has zero augmentation and the reference has unit augmentation. We use the [complete tangent formula](../notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md), including its comparison of the two markings.

Put $N=(q-1)/6$, $X=x^3$, $H=x^2y$, $B=X^4(X+1)^3=H^6$. Let $D(X)$ be the monic polynomial of the nonzero geometric $q$-torsion on the special fiber, one $X$-coordinate for each orbit under $\mu_6$. In its finite étale algebra $\mathcal A=\mathbf F_q[X]/D$ put
$$
             \theta=\frac{7X+4}{2X(X+1)}+3\frac{D''}{D'} .
$$
The primes on $D$ and $P_{225}$ are derivatives in $X$. Fix a positive integer $r$ whose class generates $\mathbf F_q^\times/\mu_6$, $q\nmid r$. With the division function in its original normalization set $J_r=D_\omega\log\psi_r$ and $L_r=J_r/(r^2H\theta)\in\mathcal A$. The quotient $J_r/H$ is invariant under the six rotations. For $h\in\mathcal A$ write $\langle h\rangle=N^{-1}\operatorname{Tr}(h)$. Determine $t$ by
$$
     t([r]U)-t(U)=\langle L_r\rangle-L_r(U),\qquad \langle t\rangle=0.
                                                                    \tag{1}
$$
Here $[r]$ acts by the elliptic multiplication map on $X$. On the geometric roots this is one cycle of length $N$, a unit in $\mathbf F_q$, so (1) determines one element of $\mathcal A$.

The complete first residue is
$$
 \boxed{\left(\overline{m_\pi/k_1}\right)^q
  =6^{-89}[X^{N-1}]\left\{
 \frac{(P_{225}t-P_{225}'/(15\theta))^q}
      {B^{15}(D')^{89}}\bmod D\right\}.}                             \tag{2}
$$
Take the representative of degree less than $N$ before extracting the coefficient. Every denominator occurring here is a unit in $\mathcal A$.

## The exact mark and the cyclic difference

In characteristic zero let $D_0(X)$ be the analogous monic orbit polynomial. The normalized division function is $\psi_a=aD_0(x^3)$ by its divisor and leading coefficient at $O$, and $D_0\bmod\pi=D$. The étale kernel is disjoint from the branch points outside $O$. The quantity
$$
       \Gamma(U)=-qZ(U)=D_\omega^2\psi_a(U)/(2D_\omega\psi_a(U))
$$
on the punctured kernel has nonzero native reduction $\gamma(U)$ and this is an additive coordinate on that kernel. These assertions and the multiplication law come from the complete tangent formula. Since $D_\omega X=6H$, $D_\omega H=x(7X+4)$ and $H^2=xX(X+1)$, logarithmic differentiation at each simple root gives $\gamma(U)=H(U)\theta(X(U))$. This proves invertibility of $\theta$.

At the unramified opposite points the native logarithm of $\Gamma$ is divisible by $q$. The reduction $t_*(U)=\overline{\log_\pi\Gamma(U)/q}$ is $\mu_6$-invariant. The multiplication law $\Gamma(rU)=r\Gamma(U)-qJ_r(U)/r$ gives
$$
 t_*(rU)-t_*(U)=\overline{\log_\pi r/q}-L_r(U).
$$
Taking the mean identifies the constant exactly with $\langle L_r\rangle$. Thus $t=t_*-\langle t_*\rangle$ is independent of the choice of $r$. Frobenius equivariance puts it in the stated base-field algebra.

The first precision of the complete tangent formula now reads
$$
  \overline{m_\pi/k_1}=\sum_{U\ne O}\overline{s_a(U)}^{90}
        \left(P_{225}(X(U))\,t(U)-\frac{P_{225}'(X(U))}{15\theta(X(U))}\right).
                                                                    \tag{3}
$$
Indeed $\log_\pi q=0$, $\log(1+q)/q\equiv1$ and the translated term is $A_1/\Gamma$ with $A_1=-D_\omega P_{225}(X)/90$. All subsequent terms have valuation at least one after removal of this common $q$. The omitted mean multiplies the exact zero mass of the original orbit.

Differentiate the actual cubical identity $s_a([a]Z)=\psi_a(Z)s_a(Z)^q$ at $U$, in the opposite formal disk. As $s'_a(O)=1$, this gives $s_a(U)^q=a/D_\omega\psi_a(U)$. The values descend algebraically by [the opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), so this exact equality reduces also at the native place. Its reduction is $1/(6H D')$. Raise (3) to the $q$th power. Each of the $N$ orbits contributes six equal terms, and $H^{90}=B^{15}$. For any $b\in\mathcal A$, Lagrange interpolation gives $\operatorname{Tr}b=[X^{N-1}](D'b\bmod D)$. This proves both the constant and the power of $D'$ in (2).

## A canonical diagonal coordinate

Write $H_0=\bar a\in\mathbf F_q^\times$ for native reduction of the opposite multiplier (the bar in this expression denotes reduction). Since Frobenius acts on the additive coordinate by $H_0$, one has $\gamma^q=H_0\gamma$. Thus
$$
     Z=B\theta^6,\qquad \mathcal A\simeq\mathbf F_q[Z]/(Z^N-H_0).
$$
Indeed $Z=\gamma^6$ separates precisely the six-point orbits. Multiplication by $r$ sends $Z$ to $r^6Z$. The coefficients of $t$ in this basis are $t_0=0$ and $t_j=-(L_r)_j/(r^{6j}-1)$ for $1\le j<N$. For an explicit pairing put
$$
 b(Z)=6^{-90}B^{-15}(D')^{-90},\quad w(Z)=b(H_0^{-6}Z),\quad
 u=wP_{225},\quad e=wP_{225}'/(15\theta).
$$
Then $w^q=b$ and $w=\overline{s_a}^{90}$ on the orbit scheme. The zero mass gives $u_0=0$, and (3) becomes
$$
 \overline{m_\pi/k_1}
 =-6N\left(e_0+H_0\sum_{j=1}^{N-1}
                    u_{N-j}(L_r)_j/(r^{6j}-1)\right).                \tag{4}
$$
For almost all ordinary primes one may take $r$ of polylogarithmic size. Indeed [Greg Martin, The least prime primitive root and the shifted sieve, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa80/aa8037.pdf) gives this for all but $O_\epsilon(Y^\epsilon)$ prime moduli up to $Y$ for fixed sufficiently small $\epsilon>0$. No such size bound is required in (2).

There is also a degree lower bound in the $X$ coordinate. If $g(X)$ is any rational interpolant for $t$, defined at the orbit, of degree $k$, then $q-1\le150k+20$. Apply the same multiplication law with $2$ and $c_2=\langle L_2\rangle$. The rational function
$$
 K(P)=\{g(X(2P))-g(X(P))-c_2\}/J_2(P)
$$
equals $-1/(4\gamma(U))$ at the punctured kernel. Here $J_2=3x^2/y$ has total pole degree four and neither a zero nor a pole there. The degree of $K$ is at most $30k+4$, since $X$ has degree six and $[2]$ has degree four. The function $2K(2P)-K(P)$ vanishes at all $q-1$ points. If the asserted bound failed it would be identically zero, forcing $K$ constant by comparison of degrees and then zero, a contradiction.

## A full-precision summation by parts

Let $M(U)=s_a(U)^{90}P_{225}(X(U))$. On the six-point quotient let $K$ be the unique zero-mean solution of $K(r^{-1}U)-K(U)=M(U)$. Its values are native integral, since the orbit size is a unit and the total mass vanishes. With the functions $A_j$ of the complete tangent formula there is an exact convergent identity
$$
 \frac{\log(1+q)}{k_1}m_\pi
 =\sum_{j\ge1}\frac{q^j}{j}\sum_{U\ne O}
    \frac{(-1)^{j+1}s_a(U)^{90}A_j(U)-K(U)(J_r(U)/r^2)^j}
         {\Gamma(U)^j}.                                               \tag{5}
$$
To verify the logarithmic part, telescope $\sum M(U)\log_\pi\Gamma(U)$ against $K$ and apply the multiplication law. The constant $\log_\pi r$ vanishes after summing, leaving the expansion of $\sum K(U)\log_\pi(1-qJ_r(U)/(r^2\Gamma(U)))$. The remaining term in (5) comes from the translated section. Each term has valuation at least $j-v_q(j)$ since $r$ is prime to $q$. Equation (2) gives the native unit test at the first precision. A zero first residue leaves the higher digits of the same tangent open.
