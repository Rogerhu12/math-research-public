# Exact valuations of every full marked affine norm at every supersingular cyclic division level

**已证明。** 令 $s\ge1$。原 $E_{137}$ 的每条循环 $p^s$ 商同源、以及其对偶核的每个生成元，都给保留原全部 $2,137$ 标记的实在 Robert 范数单位。对每个充分大惰素数和全部这些单位，距 $1$ 的估价精确为 $(2p-1)/((p^2-1)p^{s-1})$，其实际 $p$ 进对数估价精确为 $(2p-1)/(p^2-1)-(s-1)$。证明用同一权一模截面的单零和真准典范形变，而非替换单位。文末给出第一层整分点域的生成结论；未推出原算术点的二阶非零。

Set $N=p^2-1$ and $e_s=(p+1)p^{s-1}$. Take a cyclic group $C\subset E[p^s]$ of order $p^s$, $\phi:E\to E'=E/C$, and $g_C=\operatorname{Nm}_{\phi}(g)$ for the complete odd Robert function. Write $b=d\log g/\omega$, $b_C=d\log g_C/\omega'$ for primitive differentials on good models and $\phi^*\omega'=\lambda_C\omega$. We normalize $v(p)=1$.

### The same simple zero on the actual quotient

Use the [simple modular zero of the original full marked weight-one section](R1082-a-fixed-transverse-derivative-makes-the-original-supersingular-critical-value-of-weight-two-p-minus-one-a-unit.md). The section on a smooth full level curve is the value at the origin of $d\log g/\omega$ in a chosen local frame, equivalently minus the sum of the signed completed first Eisenstein functions over its divisor. The division-function logarithmic derivative gives this identity on the entire family. Take a sufficiently large fixed full level, prime to $p$, recording all original tame and smoothing labels. The prescribed section is defined with integer divisor coefficients on the universal labeled family. Its value on $(E',\phi(T))$ is exactly $b_C(0)$: the pushforward of the divisor along $\phi$ keeps all those labels, identifies the smoothing torsion bijectively, and the possible constant in the norm has no logarithmic derivative. Changing a primitive frame multiplies this value by a unit.

The special fiber of $\phi$ is relative Frobenius to the $s$th power followed by an isomorphism. Indeed its kernel is supported at the identity since the original elliptic curve is supersingular, and in the smooth one-dimensional local ring the only subscheme of length $p^s$ supported there has ideal $(t^{p^s})$. In particular the labeled point on the residue moduli curve is the Frobenius conjugate of the original one. The reduction of the weight-one section has a simple zero at this point for every sufficiently large $p$. This follows from the fixed nonzero algebraic transverse derivative, including all conjugate full-level points. A prime-to-$p$ labeled level is étale in the deformation ring and removes automorphisms.

The quotient formal group is a quasi-canonical lift of level $s$ for the unramified quadratic extension. To see the level, identify the source Tate lattice with $\mathcal O=\mathbf Z_{p^2}$. The line generator is $p^{-s}$ times a unit of $\mathcal O$, so up to homothety the quotient lattice is $\mathbf Z_p+p^s\mathcal O$, whose multiplier ring is this very order. The identification of the special CM embedding is conjugated by relative Frobenius for odd $s$; the same unramified lifting theorem applies. The parameter of this lift in the height-two deformation disk has valuation $1/e_s$. This is [Gross, *On canonical and quasi-canonical liftings*, Proposition 5.3(2)–(3), scan pp. 77–78](https://archive.mpim-bonn.mpg.de/id/eprint/3578/1/preprint_1985_30.pdf#page=77); the lattice construction follows the same proposition. See also [Keating, §5, p. 234](https://www.numdam.org/article/CM_1988__67_2_211_0.pdf#page=25), which records both the unramified degree $(p+1)p^{s-1}$ and valuation one of the degree-$p$ coefficient, explicitly citing Gross's proposition. More explicitly, the coefficient of $X^p$ in the multiplication-by-$p$ series in a normalized height-two deformation parameter has valuation one in the ring class uniformizer, and the ramification index is $e_s$. This parameter reduces to a generator of the cotangent space of the formal deformation disk. By Serre--Tate deformation theory the smooth labeled elliptic deformation disk is this disk.

In the completed local ring $W[[u]]$, where $W$ is an unramified coefficient ring, the marked weight-one section in a frame consequently has a unit linear term in $u$ and constant in $pW$. At the quasi-canonical point $v(u)=1/e_s<1$, so its linear term is strictly the first in valuation. Thus
$$
 v(b_C(0))=1/e_s.                                               \tag{1}
$$
The $e_s$ cyclic subgroups of exact order $p^s$ therefore have total product valuation exactly one for these quotient first moments.

### Whole affine norms and their logarithms

A generator $Q$ of the kernel of the dual isogeny can be written $\phi(V)$ with $V\in E[p^s]$ whose reduction modulo $p$ in the free rank-two $\mathbf Z/p^s\mathbf Z$ module is independent of the cyclic generator. In primitive formal coordinates the isogeny has a distinguished polynomial with the $p^s$ points of $C$ as its simple roots, times a unit. On the source strict Lubin--Tate model, a primitive point killed by $p^a$ has valuation $1/(Np^{2a-2})$ for $1\le a\le s$: the first-division formula gives $1/N$ and each subsequent primitive division under $[-p](w)=-pw+w^{p^2}$ divides that valuation by $p^2$. The difference of the formal coordinates of two points has the same valuation as the coordinate of their group difference, by the integral group law with leading linear term. Each $V-T$, $T\in C$, is primitive of order $p^s$. For an integral primitive parameter $t'$ at the quotient origin this proves
$$
 v(t'(Q))=\frac{p^s}{Np^{2s-2}}=\frac{p}{(p-1)e_s},\qquad
 v(\lambda_C)=\sum_{a=1}^s\frac{(p-1)p^{a-1}}{Np^{2a-2}}.       \tag{2}
$$
The second equality uses the nonzero roots only, stratified by their exact order, in the linear coefficient of the same Weierstrass product. In particular (1) and (2) also evaluate $v(\sum_{T\in C}b(T))=v(\lambda_C)+1/e_s$ by differentiating the finite fiber norm.

The germ $g_C$ is integral and invertible at the quotient origin. Its zeros and poles are the prime-to-$p$ marked sections, which stay away from that origin, and the normalization $g_C(0)=1$ removes the vertical scalar: the latter identity follows by pairing $T,-T$ in $C$ and using $g(0)=1$, $g(-T)=g(T)^{-1}$. Thus the linear term of $g_C-1$ in $t'$ has valuation $1/e_s$ by (1), and all higher coefficients are integral. As $v(t'(Q))>1/e_s$, the linear term at $Q$ has strictly smaller valuation than the sum of all the higher terms. With $D=(2p-1)/N$ this gives the asserted exact value
$$
 v(g_C(Q)-1)=D/p^{s-1}.                                         \tag{3}
$$
This is the full affine fiber product $\prod_{\phi(P)=Q}g(P)$.

For $u=g_C(Q)-1$, the minimum of $v(u^j/j)$ over positive integers $j$ is attained uniquely at $j=p^{s-1}$. Indeed for fixed $v_p(j)=k$ the minimum is at $j=p^k$, and the successive differences of $p^kD/p^{s-1}-k$ change sign precisely at $k=s-1$, since $1/(p-1)<D<p/(p-1)$. Therefore the convergent logarithm satisfies
$$
 v(\log g_C(Q))=D-(s-1).                                        \tag{4}
$$
At the first division field $F=I(E[p])$ the full quotient value $g_C(Q)$ belongs to $F$ by its finite fiber expression with the original function defined over $I$. Its local field over $I_p$ has ramification index at least $N/\gcd(N,2p-1)$ by (3). Since $\gcd(N,2p-1)$ divides three, the full first-division extension of degree $N$ is already generated by this single algebraic unit whenever $p\equiv7\bmod12$. This assertion holds for every affine direction at those primes. For all $s$ the estimates (3)--(4) are statements on individual actual affine fibers. Arithmetic tame-character sums of the logarithms can cancel, and these estimates give no bound of two for the order of the original arithmetic Mellin zero.