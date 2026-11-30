# R1082：同一固定CM代数展开的split与惰性Hankel判据

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本节把已证的两种完整局部判据写成同一个特征零代数序列的行列式条件，保留退化首系数情形。所有坐标比较只用于中心的有限阶形式系数。**这不是无穷p非消失证明；主目标仍未完成。**

Let $x_0\in X_0(389)(K)$ be the oriented CM point for $K=\mathbb Q(\sqrt{-7})$, and $\phi$ the normalized modular map to $E=389\mathrm a1$ with $\phi(x_0)=O$. The coefficients below are attached once in characteristic zero. In particular, no Frobenius-dependent choice of a complex period enters the final divisibility tests.

## The algebraic parameter

Fix a local parameter $s$ over $K$ at $x_0$. The element $\alpha=(1+\sqrt{-7})/2$ has norm two. Its kernel on the CM elliptic curve determines an actual branch $B$ of $T_2$ returning the original $389$ cyclic subgroup to itself. Both maps defining this branch are étale in characteristic zero at the point: the elliptic curve has only the scalar automorphisms $\{\pm1\}$, also after the flags are added. The branch is defined over $K$ by the CM action and defines a formal germ at $x_0$. Its tangent eigenvalue $r$ is one of $\alpha/\bar\alpha,\bar\alpha/\alpha$ by Hodge-line deformation, or by the complex elliptic fixed-point coordinate. It has infinite order since the two distinct primes over $2$ occur with opposite valuations. There is exactly one formal parameter
$$
 W=s+O(s^2)\in K[[s]],\qquad W\circ B=r W .
$$
Coefficient recursion divides by $r^n-r$ in degree $n\ge2$. Define the fixed sequence $a_n\in K$ by
$$
 \int_{x_0}\phi^*\omega_E=\sum_{n\ge1}a_n W^n.
 \tag{1}
$$
This is the ordinary characteristic-zero formal integral normalized to have zero constant term. All but finitely many study primes have good integral $s$ at $x_0$. The individual higher $a_n$ can have denominators.

For each sufficiently large supersingular prime $p$ of $E$, use the completion $K_v$ and its completed maximal unramified extension. Write $R$ for the latter's integers. In the split branch the genuine Serre–Tate self-map is $(1+t)\mapsto(1+t)^r$ after transporting the frame back to the same parent. The characterization of $W$ thus gives $W=\lambda\log(1+t)$, with $\lambda\in R^\times$ the derivative relative to the fixed $s$. In the inert branch the analogous coordinate admits a universal integral-to-rational comparison which we now compute.

## The inert period jet

Use the Gross–Hopkins height-two universal coordinate $u$ with $v_1=u,v_2=1,v_i=0$ for $i>2$, the centered Honda formal module framed by the canonical parent. Such a framing over $R$ respecting the given unramified quadratic order exists by the unique canonical lift for the fixed optimal embedding. The endomorphism $\alpha$ induces the same change of framing on the disk as the fixed branch $B$: transporting the prime-to-$p$ isogeny lifts its isomorphism of $p$-divisible groups, and the fixed oriented prime-to-$p$ flag lifts uniquely. Gross–Hopkins equivariance therefore makes $\Phi_1/\Phi_0$ an eigenparameter for $B$, since the unramified CM action is diagonal in the two coefficient embeddings. Its tangent is nonzero (in these coordinates it is one), so the eigenvalue is exactly $r$ in the physical convention. Hence $W=\lambda\,\Phi_1/\Phi_0$, with $\lambda\in R^\times$ by comparing integral parameters at their common origin. No assumption about the Fermat quotient of $r$ is used.

For the universal logarithm coefficients $b_j$, the height-two specialization of Gross–Hopkins (5.5) gives
$$
 b_0=1,\quad p b_1=u,\qquad p b_j=b_{j-2}+u^{p^{j-1}}b_{j-1}\quad(j\ge2).
$$
For $j\ge3$ the second summand is zero in the characteristic-zero jet ring modulo $u^{p^2}$, so the even and odd sequences stabilize immediately after rescaling. Taking the prescribed limits $\Phi_0=\lim p^k b_{2k}$, $\Phi_1=\lim p^{k+1} b_{2k+1}$ gives
$$
 \Phi_0=1+\frac{u^{p+1}}p+O(u^{p^2}),\qquad
 \Phi_1=u+O(u^{p^2}).                                             \tag{2}
$$
These are coefficient equalities over $R[1/p]$, not evaluations of a rational coordinate at the ramified CM point. In fact the latter can be outside the Gross–Hopkins fundamental disk. We only use (2) to change finitely many formal coefficients at the center. For a Teichmüller scalar $d\in\mu_{p^2-1}$, the coordinate change $X\mapsto dX$ on the formal group sends $u$ to $d^{p-1}u$ in one convention and the inverse in the other. This follows from the recursion or the homogeneous logarithm: $b_j(d^{p-1}u)=d^{p^j-1}b_j(u)$, using $d^{p^2-1}=1$. Thus the $u$ of (2) is exactly an allowed linear tame coordinate for the full trace. For the primary formulæ see Hopkins–Gross, *Equivariant vector bundles on the Lubin–Tate moduli space*, (5.5), (12.3), (21.6), (21.13), Proposition 23.5 and (23.7). https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf

## Inert determinant tests

Set $l=p+1$, $C=\lambda^l$. Write $c_j=[u^{jl}]\int\phi^*\omega_E$, the actual tame-invariant coefficients, using the index $j$ for the retained slots. For $1\le j\le5$ these coefficients are integral if $p>7$. The previous full-trace formula gives $c_1\in pR$ unconditionally, and the local point belongs to $X^2\ker N$ if and only if $c_2,c_3\in pR$, where $X=\sigma-1$. Set $x=c_1/p$, $y=c_2$, $z=c_3$.

For $1\le m\le5$ define the rational units $A_m=\binom{ml}{m-1}/m$ and
$$
 h_m=p^{m-2}a_{ml}/A_m,\qquad H=h_1h_3-h_2^2.
$$
Each $h_m$ is integral at $v$. To see this, the tame projection is a function of $u^l$. Put $U=u^l/p$ and $V=W^l/(pC)$. By (2), in the first five relevant slots $V=U/(1+U)^l$. All omitted terms of $u$-degree at least $p^2$ are beyond $5l$. Before taking these slots no other residue class modulo $l$ can contribute, by the exact tame action. Lagrange inversion gives
$$
 C^m h_m=\frac1{m A_m}\sum_{j=1}^{m}j\,p^{j-2}c_j\binom{lm}{m-j}.
$$
Consequently
$$
 C^m h_m=x+t_m y+p\,u_m z\pmod {p^2},\quad
 t_m=\frac{2(m-1)}{pm+2},\qquad
 u_m=\frac{3(m-1)(m-2)}{(pm+2)(pm+3)}.                         \tag{3}
$$
The constants and the denominators are in $R$, and $C$ is a unit. In particular $C^4H=-y^2\bmod p$, using $t_m=m-1\bmod p$ for $m=1,2,3$. This first determinant tests the first genuine wild derivative.

If $H\in pR$ and $h_1$ is a unit, write $y=p y'$. For $m\le3$, (3) is $C^m h_m=x+p((m-1)y'+\binom{m-1}{2}z)\bmod p^2$. It follows that
$$
 C^4H/p=xz\bmod p.
$$
The complete local condition is exactly $H\in p^2R$ in this case. If instead $H,h_1\in pR$, both $x,y$ are in $pR$, and every $h_m$ is in $pR$. Put
$$
 H_3=\det\big(h_{i+j+1}/p\big)_{0\le i,j\le2}.
$$
After row and column rescaling by powers of $C$, its entries are the values at $n=i+j$ of $x/p+n y/p+\binom n2 z\bmod p$. Take first and second forward differences of rows and then columns in the three consecutive rows and columns. The resulting determinant is minus the cube of the second difference. Thus $C^9H_3=-z^3\bmod p$. In this case the complete condition is $H_3\in pR$. These two cases include the degeneracy of the constant term; a division by $a_l/p$ would have missed it.

## Split determinant tests

Now put $l=p-1$, $C=\lambda^l$, and for $m=1,2,3$ set
$$
 h_m=\frac{(ml)!\,a_{ml}}{mp}.
$$
Let $B$ and $\mu$ be the integral fully depleted series and measure on $\mathbb Z_p^\times$ in the split local proof. The moments $s_j=\int ((v^l-1)/p)^j\,d\mu(v)$ are integral, and $s_0=0$. In this chart $D=(1+t)\partial_t$. The identity $W=\lambda\log(1+t)$ gives $D^{ml}G_0(0)=C^m(ml)!\,a_{ml}$. The exact difference from $D^{ml}B(0)$ has the factor $p^{2ml-1}$ times an integral derivative of $g_2$ at the second canonical center. The binomial expansion of $\int(v^l)^m\,d\mu$ therefore gives
$$
 C^m h_m=s_1+\frac{m-1}{2}p\,s_2\pmod {p^2}.
$$
This proves integrality, and $h_1\in pR$ is exactly the first local condition. If it holds then $h_m/p$ are integral, and the determinant of the first three terms of the resulting affine sequence gives
$$
 C^4\frac{h_1h_3-h_2^2}{p^2}=-s_2^2/4\bmod p .
$$
Thus the full split condition is $h_1\in pR$ and $(h_1h_3-h_2^2)/p^2\in pR$. The first condition must be imposed before using the divided determinant.

All displayed final tests involve only the fixed algebraic coefficients (1), the rational integer $p$, and its place $v$ in $K$. Their truth is invariant under changing the integral linear scale of $s$ at that prime. The actual local point and its complete tame trace give the criteria. A failure at one place suffices to rule out the bad global full-Sha case. Proving that a failure occurs for infinitely many supersingular study primes is a further arithmetic problem.

## Root checks and applicability to the new CM target

The root read the original Hopkins–Gross recursion (5.5), the universal specialization (12.3), the period limits (21.6) and (21.13), and the equivariance in Proposition 23.5 and (23.7). With height two, the recursion gives the stated two period jets directly. This uses the canonical unramified quadratic embedding and the actual transported prime-to-\(p\) flag. It does not evaluate the period ratio at a level-two quasi-canonical point outside the small period disk.

For the inert determinant the \(j=2,3\) Lagrange coefficients are exactly the displayed \(t_m,u_m\). The \(3\times3\) test is necessary when \(h_1\) is not a unit: after two finite differences it reads \(-z^3\), so no nonzero constant coefficient has been assumed. In the split case one first imposes \(h_1\in pR\); only then is the divided \(2\times2\) determinant integral.

The same calculation applies to the [fixed E137 curve](R1081-cm137-double-inert-integral-second-division.md), using its own oriented \(N\)-flag and a fixed prime-to-\(N\) CM self-isogeny, for example \(2+\sqrt{-7}\) of norm \(11\), to define its own sequence \(a_n\). The sequence for E137 is not identified with the sequence for E389. Failure of either full local test at one admitted place rules out infinite usual \(p\)-primary Sha by the corresponding proved global descent. No failure for infinitely many primes is established here.
