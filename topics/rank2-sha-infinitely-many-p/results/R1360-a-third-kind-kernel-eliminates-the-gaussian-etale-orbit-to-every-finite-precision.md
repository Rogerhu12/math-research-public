# R1360 — 第三类核把高斯移动 étale 轨道化成固定旧点留数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-third-kind-kernel-eliminates-the-gaussian-etale-orbit-to-every-finite-precision.md)。以下保留全部证明正文。

# A third-kind kernel on the Gaussian curve eliminates the moving étale orbit to every finite precision

We use the curve $E=C_{34}$ and the unramified place $\bar P$ in the [fixed Brauer target for the two original Gaussian systems](../notes/2026-12-08-a-fixed-real-quadratic-brauer-target-for-the-two-gaussian-elliptic-unit-families.md). Let $p$ be a sufficiently large prime completely split in the fixed field used there. Let $\pi=\psi_E(P)$ have norm $p$. At the chosen place $\pi$ is a unit and $\bar\pi$ generates the maximal ideal. The map $[\pi]$ is étale on the good model, while $[\bar\pi]$ reduces to Frobenius. Use the original invariant differential $\omega=dx/(2y)$ and its complex uniformization $\omega=dz$. We take $\mathbf Q(i)$ and its indicated finite extensions with both the fixed algebraic model and the specified $p$-adic embedding. Congruences can be checked after unramified extension. Throughout, the points of the original old divisor and its translates have order prime to $p$.

Write $f_\pi$ for the normalized multiplication function with divisor $\sum_{S\in E[\pi]}[S]-p[O]$ and put $g=\pi^{-1}D\log f_\pi$, where $D=d/dz$. The nonzero étale points give the coordinate algebra with Teichmüller coordinate $X=[\lambda]$ of the original first-character trace. In the original normalization the reduction of $g(Q+S)-g(Q)$ is $\lambda(S)$, independent of a regular auxiliary point $Q$. It is a nonzero additive map on $E[\pi]$; $\lambda(S)^p=c\lambda(S)$ with $c\in\mathbf F_p^\times$ the Frobenius scalar on this group. In particular $X^{p-1}=[c]$. These assertions also follow from the differences of the simple principal parts of $g$: their reductions agree at every étale point, so the translation differences are constant, and $g$ cannot descend along $[\pi]$ since the descended function would have just one simple pole. Frobenius on the cyclic group gives the displayed equation. In that equation and below $[\,]$ on residue-field elements denotes Teichmüller lift. For any integral array $F(S)$ the original coordinate reader is
$$
 [X^1]F=\frac{1}{p-1}\sum_{0\ne S\in E[\pi]}\frac{F(S)}{X(S)}. \tag{1}
$$
Indeed the nonzero roots form one multiplicative translate of $\mu_{p-1}$. Orthogonality on $1,X,\ldots,X^{p-2}$ gives (1) over the integral unramified field. No additive or multiplicative Gauss sum occurs.

## A characteristic-zero differential for each power of the correct coordinate lift

Let $\Lambda$ be the Gaussian period lattice and $\sigma,\zeta,\wp$ its Weierstrass functions in the frame above. Then $\wp=x$, $\wp'=2y$. If $s$ represents a torsion point $S$, put $a_S=\zeta(s)-\bar s/A$, where the area constant $A$ is chosen so that the quasi-period of $\zeta$ at $\ell\in\Lambda$ is $\bar\ell/A$. For a Gaussian lattice this is the usual reduced zeta function: equivariance under $i$ eliminates the holomorphic part of the quasi-period map. For $S\ne O$ the algebraicity of $a_S$ at torsion follows directly from multiplication and the addition formula. For instance for $m>1$ equal to $1$ modulo the order of $S$, $\zeta(mz)-m\zeta(z)$ is an algebraic elliptic function, regular at $S$, and its value there equals $(1-m)a_S$. Constants and derivatives in this argument use the fixed Weierstrass differential.

The multiplication formula $f_\pi(z)=\sigma(\pi z)/(\pi\sigma(z)^p)$ holds up to a constant, which disappears in $g$. To check periodicity, the exponential quasi-periods cancel since $\eta(\pi\ell)=\bar\pi\eta(\ell)$ and $\pi\bar\pi=p$. The sigma signs cancel because $\pi$ acts invertibly on $\Lambda/2\Lambda$ and $p$ is odd (the sigma sign is $+1$ on $2\Lambda$, $-1$ on its complement, in the sigma translation formula). The divisor and leading term identify the multiplication function. Thus
$$
 g(z)=\zeta(\pi z)-\bar\pi\zeta(z),\qquad
 A_S=-\bar\pi a_S\quad(0\ne S\in E[\pi]).                         \tag{2}
$$
Although the two terms in $a_S$ are complex-uniformization expressions, $A_S$ is the algebraic regular part of $g$ after subtracting $1/(\pi z')$ in the invariant coordinate $z'$ about $S$. For a fixed nonzero auxiliary old point $Q$ of order prime to $p$, choose it so that $Q\ne\pm S$ after reduction. This holds for all such $S$ whenever $Q$ has good nonzero reduction of prime-to-$p$ order. The addition formula gives
$$
 g(Q+S)-g(Q)=A_S-\bar\pi\,
       \frac{y(Q)-y(S)}{x(Q)-x(S)} .                              \tag{3}
$$
The slope is integral at the study place, so $A_S$ is integral and has reduction exactly $\lambda(S)$. Formula (3) is used only to identify the Teichmüller branch.

For $m\ge0$ define the following rational function by a characteristic-zero coefficient:
$$
 K_m(z)=m![w^m]\,
 \frac{\sigma(\pi z+w)}{\sigma(\pi z)\sigma(w)}
             \exp\bigl(-\bar\pi\zeta(z)w\bigr).                   \tag{4}
$$
In particular the expression in (4) has a $w^{-1}$ term. To compute $K_m$ algebraically take $m![w^{m+1}]$ in
$$
 \frac{w}{\sigma(w)}
 \exp\left(g(z)w-\sum_{j=2}^{m+1}\frac{(D^{j-2}x)([\pi]z)}{j!}w^j\right). \tag{5}
$$
All series coefficients in (5) are algebraic over the fixed Weierstrass field, since $x$ has its standard invariant Laurent expansion and $-(\log\sigma)''=x$, with $\sigma(w)=w+O(w^5)$. Formula (5) uses the full $(m+1)$-st coefficient of the prefactor. A separate term with a $p$ in its denominator must be retained in characteristic zero. The only possible poles of $K_m$ are in $E[\pi]$, and its order at $O$ is at most $m+1$. The latter bound follows by comparing the pole order and $w$ degree in each factor of (5).

At **each nonzero** $S\in E[\pi]$, $K_m\omega$ has at most a simple pole, with the following exact residue over characteristic zero:
$$
                \operatorname {res}_S K_m\omega=A_S^m/\pi .       \tag{6}
$$
In fact take $z=s+z'$ and $\pi s=\ell\in\Lambda$. Translating the numerator and denominator in (4) contributes $\exp(\eta(\ell)w)$. Then $\sigma(\pi z'+w)/(\sigma(\pi z')\sigma(w))$ has just a simple pole in $z'$ with residue $1/\pi$, independent of $w$. The other factor is regular as a series in $z'$ and has value $\exp((\eta(\ell)-\bar\pi\zeta(s))w)=\exp(A_S w)$. Extracting $m![w^m]$ proves (6), including its sign. This proof works regardless of $m!$ having positive $p$-valuation. At $O$ the exponential of $\zeta(z)$ can produce higher-order principal parts, for which we retain the full residue after multiplication below.

## All three original logarithmic coefficients

For $t\ge1$ set $e=(2-p)/(p-1)$ and define the degree $t-1$ polynomial
$$
 B_t(Y)=\sum_{j=0}^{t-1}\binom{e}{j}(Y-1)^j
       =\sum_{v=0}^{t-1}b_{t,v}Y^v,\qquad
 \Omega_t=\pi\sum_{v=0}^{t-1}
       b_{t,v}[c]^{-v-1}K_{(v+1)(p-1)-1}\omega .                \tag{7}
$$
All $b_{t,v}$ are in $\mathbf Z_p$. Put $U=A_S^{p-1}/[c]$, so $U\in1+p\mathcal O$. Since $A_S/X(S)\in1+p\mathcal O$, raising to the $(p-1)$-st power gives $U$ and taking the unique $(p-1)$-st root on principal units gives
$$
 X(S)^{-1}=[c]^{-1}A_S^{p-2}U^e
     \equiv[c]^{-1}A_S^{p-2}B_t(U)\pmod {p^t}.
$$
By (6), $\Omega_t$ has just the resulting residue modulo $p^t$ at every nonzero $S$, and is regular off the kernel. The equality of residues of the characteristic-zero forms, before their reduction, is exactly the truncated polynomial in $A_S$. This construction does not require integrality of every Laurent coefficient of $\Omega_t$ at $O$.

Suppose $F(Z)$ is rational over the local coefficient field, regular on $E[\pi]\setminus\{O\}$, and integral there. Let $\mathcal D$ consist of $O$ and its other poles. The residue theorem on the smooth proper elliptic curve, (1), (6) and (7) give
$$
 [X^1]F\equiv-\frac{1}{p-1}\sum_{Q\in\mathcal D}
             \operatorname {res}_Q F\,\Omega_t\pmod {p^t}.         \tag{8}
$$
If $O$ is also a pole of $F$, it appears exactly once. A rational approximate weight having another pole at a translate of an étale point would require an extra orbit in (8); (4) avoids such additional poles.

For the actual reader take the nontrivial old torsion marks $T_b$ in the primitive finite Gaussian character of $E$, its old weights $\epsilon_E(b)^{-1}$, and the $(5)$-smoothed unit $\theta_5$. For $n=k(p-1)$, $1\le k\le3$, in the original strictly normalized height-one parameter $Y$ let
$$
 F_n(Z)=\sum_b\epsilon_E(b)^{-1}
     [Y^n]\log\theta_5(T_b+Z+\beta(Y)),\qquad c_n=[X^1]F_n ,
$$
where $\beta$ is the original identification with the formal elliptic curve. Only positive coefficients of the logarithm occur. More explicitly, letting $\ell(Y)$ be the invariant logarithm of $\beta(Y)$ and $L=D\log\theta_5$, the single-mark summand equals
$$
 \frac1n[Y^{n-1}]\left(\ell'(Y)
       \sum_{j=0}^{n-1}\frac{\ell(Y)^j}{j!}
                       (D^j L)(T_b+Z)\right).                     \tag{9}
$$
This identity fixes the invariant differential and the factorials, without presuming that each summand on the right is integral. The original formal group map is integral, and at a nonzero étale $S$ the point $T_b+S$ meets neither $O$ nor the $(5)$-torsion in the special fiber. Therefore the logarithmic **derivative in $Y$** of the unit is integral there, and $n$ is a $p$-adic unit for the indicated $p,k$. This proves integrality of the complete (9). Its poles are only in the fixed set $\bigcup_b(\operatorname{supp}\operatorname {div}\theta_5-T_b)$, of order at most $n$. In particular (8) may be applied to each of the three original $c_n$. All numerical old weights and stabilizer normalizations are carried linearly, so the formula holds as well with their original common normalization.

At $t=3$, (7) involves precisely $K_{p-2},K_{2p-3},K_{3p-4}$. Substituting (8) for the three $c_n$ in the original normalization gives, with $L_{\rm fin}=[X^1]\sum_b\epsilon_E(b)^{-1}\log\theta_5(T_b+Z)/p$,
$$
 (p-[c])L_{\rm fin}
  \equiv\frac1p\sum_{k=1}^{3}(-\bar\pi)^k
   \sum_{Q\in\{O\}\cup\bigcup_b(\operatorname{supp}
                       \operatorname {div}\theta_5-T_b)}
            \operatorname {res}_Q F_{k(p-1)}\,\Omega_3
                     \pmod {p^3}.                                 \tag{10}
$$
Here one uses the norm identity $(p-[c])L_{\rm fin}=-(p-1)\sum_{k=1}^3(-\bar\pi)^kc_{k(p-1)}/p\bmod p^3$ in the original Frobenius frame. The factors $(-\bar\pi)^k/p$ are integral. Formula (10) concerns that norm identity with its existing choice of old character, local CM period, primitive unit and smoothing. If the global unit is specified only up to a unit in that comparison, its nonzero residue and its integral depth are unchanged. No logarithmic constant has been discarded in deducing the norm identity anew: our substitution starts with its positive-coefficient right side.

## Input at the fixed points

All residue evaluations in (10) can be carried out without the coordinates of any moving étale or connected $p$-division point. For $Q\ne O$ in its support, evaluating (5) and its derivatives uses
$$
 g(Q)=a_{[\pi]Q}-\bar\pi a_Q,\qquad
 D^j g(Q)=-\pi^j (D^{j-1}x)([\pi]Q)+\bar\pi(D^{j-1}x)(Q)
                       \quad(j\ge1).                              \tag{11}
$$
These follow by differentiating (2) or using the reduced zeta and CM compatibility in (2). The points $[\pi]Q$ are again in one fixed finite torsion group. The Laurent parts of (9) use the same old points, the fixed unit divisor, and the finite formal logarithm coefficients of the original integral chart. For the $O$ term in (10), take the invariant Laurent expansion in $z$ in (2), (5) and (9), with the old translated arguments left in (9). Since the order of $\Omega_3$ at $O$ is at most $3p-3$, and the order of any $F_n$ at its poles is at most $n$, only finitely many coefficients are required. In this primitive nontrivial old character $O$ is a regular point of every $F_n$. If instead one retains a common formula that includes additional tame marks, the residue of the product at $O$ must always use the full Laurent product. Uniformization was used solely for algebraic identities in characteristic zero; their coefficients can subsequently be compared in the prescribed unramified $p$-adic field.

The size of the derivative indices and the powers of $\pi,\bar\pi$ in (10) still depend on $p$. Formula (10) gives the true finite-unit test from old marked points with the whole origin contribution. It provides no upper bound below three on $v_p(L_{\rm fin})$ for infinitely many research primes.
