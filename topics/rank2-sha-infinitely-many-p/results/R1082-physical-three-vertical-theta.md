# R1082：原E137 Gaussian theta源的三个实际竖向限制

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本篇沿同一CM−7 Igusa框保完整Gaussian权、137标签及p-depletion，给原始三个参数的严格恒等式。只用Rodriguez Villegas一般theta测度Th4.1；不调用其限同一CM域的Th4.2。非零已知在固定伴随槽，原二阶仍须独立求值。

Let $k=\mathbf Q(\sqrt{-7})$, $K=\mathbf Q(i)$, $D=137$, and $N=32D^2$. Let $A$ be the class-number-one CM elliptic curve of type $k$ with the Heegner choice of one prime at $2$ and one prime $\mathfrak l$ at $D$. Take $p\nmid 14D$ split in $k$. Use the same ordinary Igusa frame on $A$ for every form below. Write $\chi(x)=(x/D)$, extended by zero, and $\epsilon_4(u)=(-1)^{(u-1)/2}$ on odd $u$. Let $f_D,f_{2D}$ be the normalized forms of $y^2=x^3-D^2x$ and $y^2=x^3-(2D)^2x$. Define $V_2 f(z)=f(2z)$.

**A. Three exact modular forms.** For $a=0,1,2$ put
$$
 F_a(z)=\tfrac12\sum_{\substack{u\ {\rm odd}\\2^a\mid v}}
  \epsilon_4(u)u\,\chi(u^2+v^2)q^{u^2+v^2}.
$$
Then the identities of full Fourier expansions are
$$
 F_1=f_{2D},\qquad 2F_2-F_1=f_D,\qquad F_0-F_1=2V_2f_D.                 \tag{A1}
$$
For the Gaussian Hecke character of the congruent-number curve, sum over primary $u+iv$ (odd $u$, even $v$, $u+v=1\bmod4$) and twist by $\chi(u^2+v^2)$. Reflection $v\mapsto-v$ removes $iv$. On the full odd-even lattice the primary condition has indicator $(1+\epsilon_4(u)(-1)^{v/2})/2$. The constant part integrates to zero by $u\mapsto-u$. The additional character for $f_{2D}$ is $(2/(u^2+v^2))=(-1)^{v/2}$. This proves the first two identities, with the same factor $1/2$ throughout.

For the last identity, write $x=u-v$, $y=u+v$ for the two odd coordinates in $F_0-F_1$. The change is a bijection from the two opposite-parity classes in $(u,v)$. The norm is $2(u^2+v^2)$ and $\chi(2)=1$. For $u$ odd and $v$ even, $\epsilon_4(x)=\epsilon_4(u)(-1)^{v/2}$, and the term $-v$ in $x=u-v$ cancels under $v\mapsto-v$. For $v$ odd and $u$ even take $(u',v')=(-v,u)$ and reflect $v'$ instead. Each class gives $V_2f_D$. Thus the last coefficient is exactly two.

**B. The native $p$-reader of the identities.** Use the fixed unscaled arithmetic Mellin coordinate $s$ in which the dense positive exponents are $n=0\bmod(p-1)$ and the modular value at $n>0$ is the value of $\theta^{n-1}f^{\flat}$ in the given frame, times the common CM framing factor. Here $\theta=q\,d/dq$, and $\flat$ deletes all terms whose index is divisible by $p$. This is the class-number-one square-root BDP reader with its fixed choice of local reciprocity (inverting that choice inverts all the displayed group-like factors). Denote its linear extension to $F_a$ by $\mathcal F_a(s)$. Denote the two primitive readers by $\mathcal B_D,\mathcal B_{2D}$ with this same convention.

Choose $\kappa$ of norm two with kernel the chosen horizontal two-subgroup, and set $t=\kappa/\bar\kappa$. At any required finite depth, choose the analytic uniformization with $1/2^j$ generating the chosen horizontal subgroup and the prime-$D$ flag fixed; a basis realizing this finite primitive cyclic flag exists by lifting a primitive vector. For $L_z=\mathbf Z+\mathbf Z z$, the quotient by the subgroup of order $2^j$ then gives $L_{2^j z}=\bar\kappa^j L_z$. On the resulting CM isomorphism the form of weight $2n$ scales by $\bar\kappa^{-2jn}$. For $j=1$ the remaining level-$N$ cyclic subgroup is the original CM subgroup. At the Igusa point the CM complementary line is the ordinary unit-root line, so the same identity holds for the Katz derivatives. More explicitly the tame oldform and $p$-depletion commute, and $\theta^{n-1}V_2=2^{n-1}V_2\theta^{n-1}$. The resulting multiplier is $2^{n-1}\bar\kappa^{-2n}=t^n/2$. Density gives
$$
 \mathcal F_0-\mathcal F_1=\langle t\rangle^s\mathcal B_D,\quad
 \mathcal F_1=\mathcal B_{2D},\quad 2\mathcal F_2-\mathcal F_1=\mathcal B_D. \tag{B1}
$$
In particular $\mathcal F_0-2\mathcal F_2=(\langle t\rangle^s-1)\mathcal B_D$. As $(\kappa)$ and $(\bar\kappa)$ are distinct, $t$ is an algebraic $p$-unit of infinite multiplicative order and $\log_p\langle t\rangle\ne0$. If $\mathcal B_D(0)=0$, then
$$
 (\mathcal F_0-2\mathcal F_2)''(0)=2\log_p\langle t\rangle\;\mathcal B_D'(0).
$$
In particular the nonzero $\mathcal B_{2D}(0)$ from the [independent genuine fixed Heegner point](R1082-cm137-conductor-eight-fixed-companion.md) fixes the three values $\mathcal F_0(0)=\mathcal F_1(0)=2\mathcal F_2(0)$. The displayed second derivative still requires its own evaluation.

**C. One-slot comparison with the same full Jacobi label.** Define $\theta_r(z)=\sum_{n=r\bmod D}q^{n^2}$ and $\theta(z)=\sum_n q^{n^2}$. For the unary theta distribution normalized by a common auxiliary $\theta$, the moment $u^j$ is read from this unary component and its harmonic derivatives in the fixed frame. Equivalently one can use the rank-two lattice measures of F. Rodriguez Villegas, *On the Taylor coefficients of theta functions of CM elliptic curves*, §4.1, Theorem 4.1, multiplying the two unary factors before evaluating. In this construction the identity between the product of two unary values and the binary value times $\theta(z)^2$ follows by separating the two independent summation coordinates in the Fourier expansion, with the specified theta frame held fixed. $\theta(z)^2$ is a $p$-unit, since the Jacobi product makes it invertible on the smooth elliptic locus away from $2$.

For $m=4^a$ and the horizontal lift just described, choose $\gamma z=mz$, writing the bottom row of $\gamma$ as $(c,d)$ and choosing its sign so that $cz+d=\bar\kappa^{-2a}$. At the $D$-part we may require the lift to preserve the horizontal $D^2$ flag. At $2$ choose a lift of depth at least $2a+2$. Then $\gamma\in\Gamma_0(4D^2)$, and the image of $d$ on the oriented $D$-line is the image of $\bar\kappa^{-2a}$. Indeed, under the basis $L_z=\mathbf Z+\mathbf Z z$, multiplication by $\kappa^{2a}$ preserves the line generated by $1$ modulo $4mD^2$. Dividing its $z$ coordinate by $m$ proves $4D^2\mid c$, and gives the claimed corner entry at $D$. The CM orientation at $2$ gives $d\equiv1\bmod4$ since $\bar\kappa$ is an odd $2$-adic unit on that line. This argument requires a finite lift for each $a$, never one rational lattice vector spanning an infinite $2$-adic CM line.

The unary theta transformation sends the $r$ index to $d^{-1}r$. Its direction can also be checked on every Dirichlet Fourier component: the theta series with the weights $\chi'(r)$ has diamond eigenvalue $\chi'(d)$. At $r=0$ the same multiplier holds, by conjugating $\gamma$ by $\operatorname{diag}(D^2,1)$ for $\theta(D^2z)$ (the odd square $D^2$ makes the theta multiplier unchanged). For degree zero the common factor is $C_a=\theta(4^az)/\theta(z)$, with $C_a^2=\bar\kappa^{-2a}$. In degree one with an odd character the additional $\chi_{-4}(d)$ from the harmonic unary theta transformation is $1$ here. Thus degree $j$ has the same factor times $(cz+d)^j$; take the degree zero or one base as appropriate and iterate the CM-split weight-raising operator. The needed coset-index and degree-one laws are proved directly from the Jacobi transformation below; Shimura, *On modular forms of half integral weight*, https://doi.org/10.2307/1970831, supplies the general background. All normalizing factors here can equivalently be defined through the two integral-weight product forms, using the same $\theta$ in numerator and denominator.

Making $v=2^a w$ first gives the index $2^{-a}r$, then the above diamond gives $d^{-1}2^{-a}r=t_{\mathfrak l}^{-a}r$ where $t_{\mathfrak l}$ is the residue of $t$ at the actual oriented prime of $k$ above $D$. At $p$ the scaling in the $j$-th moment of the vertical coordinate is $(2^a\bar\kappa^{-2a})^j=t_p^{aj}$. Polynomial moments determine bounded measures, including the $p$-unit-locus restriction by continuity. Hence $\mathcal F_a$ is obtained from the common measure with modulus $4D$ on the horizontal axis and $D$ on the vertical axis, times $C_a$ and the fixed common frames, using exactly
$$
 \epsilon_4(r)\chi(r^2+t_{\mathfrak l}^{2a}r'^2)
 \;\mathbf1_{Q_a(x,y)\in\mathbf Z_p^\times}
 \frac{x}{Q_a(x,y)}\,\langle Q_a(x,y)\rangle^s,
 \qquad Q_a=x^2+t_p^{2a}y^2.                                    \tag{C1}
$$
Both finite indices and both infinite summation coordinates remain present. In the Gaussian-split case $p\equiv1\bmod4$ one deletes both isotropic lines modulo $p$; in the Gaussian-inert case one deletes $(p\mathbf Z_p)^2$. All the constants common to the three readers are the physical BDP framing constants already used in (B1). The modulus-$D$ stretching in (C1) and the $p$-adic stretching arise from the same $t$, at their respective places. They cannot be adjusted separately.

A geometric constraint on possible exchanges follows directly from the two forms. If a $k$-linear matrix $M$ transports the positive polarisation and the heat norm both up to scalar, with $\bar M^{\,t}M=dI$ and $M^tM=eI$, then $M=(e/d)\bar M$. Thus $M=\lambda N$ for a rational matrix $N$ with $N^tN$ scalar. Such an $N$ acts on the Gaussian plane by a Gaussian multiplier, possibly followed by conjugation. After removing its power of $1+i$ and a Gaussian unit, an odd local multiplier switching $v=0$ and $v=2\bmod4$ has odd real coordinate and imaginary coordinate $2\bmod4$. Its norm is $5\bmod8$ after clearing an odd denominator. A Gaussian multiplier supported at $2,7,D$ cannot have this norm: away from $2$, powers of $D=1\bmod8$, even norm exponents at inert $7$, and odd rational squares all have residue one. A genuine new prime such as $29=(5+2i)(5-2i)=(1+2\sqrt{-7})(1-2\sqrt{-7})$ evades this calculation, at the cost of its full isogeny kernel. The identities above do not give an independent nonvanishing of either surviving native derivative.

## 原标签变换的直接核验

把加法特征记作 \(e(x)=e^{2\pi i x}\)，令
\[
\vartheta(W,z)=\sum_{n\in\mathbb Z}e(n^2z+nW),\qquad j_0=cz+d.
\]
Jacobi 变换（由 Poisson 求和得到）是
\[
\vartheta(W/j_0,\gamma z)
 =j_\vartheta(\gamma,z)e(cW^2/(4j_0))\vartheta(W,z),
\quad j_\vartheta^2=\chi_{-4}(d)j_0.
\]
当 \(4D^2\mid c\) 时，把 \(W\) 换成 \(W+j_0l/D\)，并用
\(\vartheta(Z+2kz,z)=e(-k^2z-kZ)\vartheta(Z,z)\)，其中
\(k=cl/(2D)\in\mathbb Z\)。
交叉 \(W\) 项严格相消，剩余相位为
\(e(-cdl^2/(4D^2))=1\)，所以
\[
\vartheta(W/j_0+l/D,\gamma z)
 =j_\vartheta e(cW^2/(4j_0))\vartheta(W+dl/D,z).
\]
乘 \(e(-rl/D)\) 对 \(l\bmod D\) 作完整 Fourier 和，立即得到
\(r\mapsto d^{-1}r\)，包含 \(r=0\) 而无例外。
在 \(W=0\) 取一阶导数得到乘子 \(j_\vartheta j_0\)；若写成
\(j_\vartheta^3\)，额外因子正是 \(\chi_{-4}(d)\)。
本文实际 \(d\equiv1\bmod4\)，这个因子为一。更高同奇偶矩由 CM 分裂的升权算子迭代，不独立改动有限标签与 \(p\) 轴。

因此 (C1) 的两个伸缩是同一代数数 \(t=\kappa/\bar\kappa\) 在两处的值。这既付出实际一槽比较，也保留了不能任意重排正负半格的限制。
