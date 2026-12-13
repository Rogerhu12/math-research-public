# R3320 — The full local division of the original Stickelberger point and the exact denominator digits left by the primitive torsion norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-full-local-division-of-the-original-stickelberger-point-and-the-exact-denominator-digits-left-by-the-primitive-torsion-norm.md)。以下保留全部证明正文。

# The full local division of the original Stickelberger point and the exact denominator digits left by the primitive torsion norm

Use the fixed ordinary curve $A:y^2=x^3+225$, the split CM field $K$, the study prime $p\ge7$, $N=p^b$, $F=L_b$, and the actual numerator $Y_b$ of the [integral point theorem](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). For every $v\mid p$ one has, unconditionally,
$$
                              Y_b\in[N]A(F_v).                            \tag{1}
$$
The original finite or infinite usual primary is distinguished by division over $F$. Both cases satisfy (1).

For $e\ge1$ define the monic polynomial
$$
 f_e(X)=\prod_{\{T,-T\}}\big(X-x(T)\big)\in\mathbf Q[X],\qquad
 d_e=(p-1)^2 p^{2e-2}.
$$
Here $T$ runs over $\mathcal O/p^e\mathcal O$-generators of $A[p^e]$ modulo sign, so its degree is $d_e/2$. Write $f_e(B)=f_e(x(B))$. The set of these generators is stable under rational Galois, including conjugation of CM. With $\psi_N$ the usual odd division polynomial on the given equation, the following identity of rational functions holds:
$$
                f_e([N]U)=\frac{f_{e+b}(U)}{\psi_N(U)^{d_e}}.            \tag{2}
$$
In particular, for any $W\in A(F)$ locally $N$-divisible at $p$, choose $[N]U_v=W$ in $A(F_v)$. Assume the displayed evaluations are finite and nonzero, as for the nontorsion translates below. Write $\operatorname{ac}(z)=p^{-v_p(z)}z$ for the unit part of a nonzero element of $\mathbf Q_p$. Then
$$
 \operatorname{ac}\big(N_{F/\mathbf Q} f_e(W)\big)
     \operatorname{ac}\left(\prod_{v\mid p}
                 N_{F_v/\mathbf Q_p}\psi_N(U_v)\right)^{d_e}
                      \equiv1\pmod {p^{e+b}}.                            \tag{3}
$$
Consequently the absolute norm on its own is congruent to one, after removing the power of $p$, modulo $p^{\min(e+b,\,2e-1)}$. For $e\ge b+1$ this already accounts for the entire exponent $e+b$ predicted by global $N$-division.

## Why the original point is locally divisible

Use the stabilized point system $y_b$ and weighted group-ring sum $D_b$ in the integral point theorem. The [specialized strict Heegner class](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md) has zero localization at both places of $K$ above $p$. After restriction to the finite layer, its reduction modulo $p^b$ is the Kummer class of the weighted sum $D_b$ of the genuine point system on the original CM coefficient. A change of integral generator scales the weighted sum by a unit modulo $p^b$. Its Kummer image therefore vanishes at every place over $p$, and injectivity of the local Kummer map gives local $p^b$-division of this component.

Globally, modulo $p^b$, $Y_b$ lies in the single tame component $e_\theta$. In this actual point component the opposite CM coefficient vanishes, by the all-layer rank-zero partner theorem used for the integral point. The integral comparison gives
$$
       Y_b\equiv(p-1)\alpha^b D_b y_b+p\alpha^{-1}Y_{b-1}\pmod{p^b},
       \qquad Y_0=0,
$$
with the ordinary unit $\alpha$ evaluated in the active CM coefficient. The first summand has zero local point class by strictness. Inductively the parent is locally $p^{b-1}$-divisible; after restriction and multiplication by $p$ its contribution is zero modulo $p^b$. This proves (1) in the full ordinary local point group. It applies also to every $W$ obtained by adding an $N$-multiple of a global point to $Y_b$.

## The local cyclotomic norm

The zeros of $f_e$ on $A$ are the simple full generators at depth $e$ and its pole is $d_e[O]$. Under $[N]$, the inverse image of the zero divisor consists of exactly the full generators at depth $e+b$, each once. Also $d_{e+b}=N^2d_e$ and
$$
               \operatorname{div}\psi_N=\sum_{T\in A[N]}[T]-N^2[O].
$$
Thus both sides in (2) have the same divisor. With $t=-x/y$ at the origin, $[N]t=Nt+O(t^2)$, and $\psi_N$ has leading term $N t^{-(N^2-1)}$ since $N$ is odd. The leading coefficients on both sides agree, proving (2).

At $v\mid p$ all CM endomorphisms are defined over $F_v$. If an element of $G_{F_v}$ fixes $x(T)$ for a full generator of $A[p^h]$, it takes $T$ to $T$ or to $-T$. On the entire module it acts by the same sign, of determinant one. The Weil pairing implies
$$
                           \mu_{p^h}\subset F_v(x(T)).
$$
Each monic irreducible factor of $f_h$ over $F_v$, evaluated at $x(U_v)$, is the norm of $x(U_v)-x(T)$ from the corresponding root field. The norm down to $\mathbf Q_p$ consequently belongs to the norm group of $\mathbf Q_p(\mu_{p^h})/\mathbf Q_p$. Its unit part is one modulo $p^h$, by local reciprocity; the norm of $1-\zeta_{p^h}$ is $p$, so extracting the power of $p$ preserves membership in that norm group. Take $h=e+b$ and use (2) at every place over $p$. This proves (3), including its independence of the chosen local roots. Every rational $p$-adic unit to exponent $d_e$ lies in $1+p^{2e-1}\mathbf Z_p$, giving the stated precision.

## What remains in a product of primitive primes

Take the [single-mark family](../notes/2026-12-13-primitive-reductions-of-one-genuine-heegner-translate-have-a-unique-rational-mark-and-read-the-full-two-sided-cm-division-ray.md)
$$
 W=W_{m,l}=Y_b+[Nu\omega]Q+[N](mP+lQ),\qquad u\in\{0,1\}
$$
with the choice there, $n=p^e$, and the corresponding finite exclusion set $S$, including $p$. Let
$$
       B^S(W)=\prod_{w\nmid S}(Nw)^{d_w(W)},\qquad
       I_e^S(W)=\prod_{\substack{w\nmid S\\
                     \operatorname{Ann}_{\mathcal O}\bar W=(p^e)}}
                       (Nw)^{d_w([p^e]W)} .
$$
Here $w\nmid S$ means that its rational prime lies outside $S$, and $d_w(B)=\max(0,-\operatorname{ord}_w x(B)/2)$. These are positive rational integers. At a good place away from $p$, all $p^e$-torsion has distinct reduction and integral $x$-coordinates away from the origin. Near a primitive zero, $x-x(T)$ is a uniform parameter because $2T\ne O$, and $[p^e]$ has unit differential. At a pole the polynomial is monic. It follows that the prime-to-$S$ part of $N_{F/\mathbf Q}f_e(W)$ equals $I_e^S(W)/(B^S(W))^{d_e}$. The absolute norm is positive because $F$ contains the imaginary quadratic field.

Compare two translates $W,W'$ with the same total norm valuations of $f_e$ at each prime of $S\setminus\{p\}$. Such matching can always be preserved on a sufficiently small return neighborhood of either global translate, away from the nonoccurring vertical zeros and poles of these evaluations. Since $p$ is omitted from $I_e^S,B^S$, extracting its power gives the exact unit identity
$$
 \frac{I_e^S(W)}{I_e^S(W')}=
 \operatorname{ac}\left(N_{F/\mathbf Q}\frac{f_e(W)}{f_e(W')}\right)
          \left(\frac{B^S(W)}{B^S(W')}\right)^{d_e}.                    \tag{4}
$$
If the original usual primary is infinite, every prime in either primitive product splits completely in $K(A[p^{e+b}])$ by the single-mark theorem. In particular (4) is one modulo $p^{e+b}$. This argument includes all primitive multiplicities.

For $e\ge b+1$ that necessary comparison of absolute norms is satisfied for every study prime already by (1)–(3) and the exponent on the denominator. For $1\le e\le b$, put
$$
       U(W,W')=
       \frac{B^S(W)/B^S(W')}
       {\operatorname{ac}\left(\prod_{v\mid p}N_{F_v/\mathbf Q_p}
                     \big(\psi_N(U_v)/\psi_N(U'_v)\big)\right)} .
$$
Combining (3) and (4), the scalar congruence at full depth $e+b$ is equivalent to
$$
                        U(W,W')^{p-1}\equiv1\pmod{p^{b-e+2}}.           \tag{5}
$$
Indeed $d_e=(p-1)^2p^{2e-2}$ and raising a principal unit to the $p$th power increases its positive valuation of departure from one by exactly one unless the unit is one. At $e=b$ equation (5) is precisely a rational Fermat-quotient digit. At $e=1$ it retains exponent $b+1$. Failure of (5) for any matched pair suffices for finiteness at that $p$. Neither local division (1) nor the existence of infinitely many marked prime factors in the primitive products proves such a failure.
