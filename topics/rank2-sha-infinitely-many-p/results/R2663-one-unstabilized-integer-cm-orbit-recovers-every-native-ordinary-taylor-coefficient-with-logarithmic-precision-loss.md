# R2663 — One unstabilized integer CM orbit recovers every native ordinary Taylor coefficient with logarithmic precision loss

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-unstabilized-integer-cm-orbit-recovers-every-native-ordinary-taylor-coefficient-with-logarithmic-precision-loss.md)。以下保留全部证明正文。

# One unstabilized integer CM orbit recovers every native ordinary Taylor coefficient with logarithmic precision loss

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and let $p$ be a sufficiently large split ordinary prime. Use the fixed integral definite quaternionic eigenfunction $f$ of the [native wild period](../notes/2026-12-12-the-ordinary-wild-discriminant-exactly-cancels-the-gauss-factor-in-the-genuine-toric-order.md). Take the original pure wild quotient $G_n=\langle g_n\rangle$ of order $p^n$ of the ring class group of conductor $p^{n+1}$, using compatible generators. At depth zero use the trivial quotient of conductor $p$. With compatible Gross points $x_{n+1}(a)$ put
$$
 A_n(T)=\sum_{j=0}^{p^n-1}a_{n,j}(1+T)^j,\qquad
 a_{n,j}=\sum_{[a]\mapsto g_n^j} f(x_{n+1}(a))\in\mathbf Z,\qquad
 M_{n,k}=\sum_{j=0}^{p^n-1}\binom jk a_{n,j}.
$$
All ring classes in a given fiber are included once. These are the unstabilized values of the same fixed function on its finite Shimura set, with no ordinary eigenvalue in the definition. Each $|a_{n,j}|\le (p-1)\|f\|_\infty/3$ by the ring class number formula.

Write $\vartheta(T)=\sum_{k\ge0}h_kT^k$ for the ordinary stabilized theta measure of this vector on the original trivial-tame quotient. Let $\alpha$ be the ordinary unit root and $\bar\alpha=p/\alpha$ the other root of the Frobenius polynomial of $A$. Put
$$
 b_p(k)=\#\{d\ge1:\varphi(p^d)\le k\}.
$$
For all $k\ge0$ and $n>b_p(k)$ the single unstabilized orbit gives the simultaneous Taylor congruence
$$
 A_n(T)\equiv \frac{\alpha^{n+2}}{\alpha-\bar\alpha}\,\vartheta(T)
             \pmod {p^{\,n-b_p(k)},\,T^{k+1}}.                      \tag{1}
$$
In particular the quadratic rational integer $M_{n,2}$ has full depth at the study prime itself. For the physical unshifted ordinary series of $A$ one has
$$
     \min\{n,v_p(M_{n,2})\}
             =\min\{n,2v_p(U_A'(0))\}.                              \tag{2}
$$
This is equivalent to an integral augmented group-ring test: $A_n\in I_n^2$ for every $n\ge1$, with $I_n$ the augmentation ideal of $\mathbf Z[G_n]$, and the full usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite if and only if $A_n\notin I_n^3$ at some depth. The same quadratic moment modulo $p^n$ can be evaluated with the full cyclic ring class exponents, taking a generator that maps to $g_n$. Indeed $\binom{j+p^n z}2\equiv\binom j2\bmod p^n$.

## The back edge and the conductor shift

For $n\ge1$ set
$$
  \omega_n=(1+T)^{p^n}-1,\qquad
  V_n=\sum_{b=0}^{p-1}(1+T)^{bp^{n-1}}=\Phi_{p^n}(1+T).
$$
The exact finite-level ordinary stabilization is
$$
 \alpha^{n+1}\vartheta(T)\equiv
             A_n(T)-\alpha^{-1}V_n(T)A_{n-1}(T)\pmod{\omega_n}.      \tag{3}
$$
For the normalization see [Burungale–He–Kobayashi–Ota, (2.6), (3.4), Definition 4.1 and Lemma 4.2](https://arxiv.org/html/2408.13932v3#S4). At conductor exponent $h=n+1$ the ordinary vector is $f-\alpha^{-1}\pi(\operatorname{diag}(1,p))f$, multiplied by $\alpha^{-h}$ in the theta element. Right multiplication of the Gross representative at depth $h$ by $\operatorname{diag}(1,p)$ gives the representative at $h-1$ times the central scalar $p$. This follows by multiplying the last diagonal matrix $\operatorname{diag}(p^h,1)$ in the split Gross representative. The fixed vector has trivial central character. Since both conductors have already included $p$, each earlier ring class is repeated once above each of its $p$ wild lifts after projection. This gives exactly $V_nA_{n-1}$ in (3), including $n=1$ with its conductor-$p$ ancestor.

## Precision in the truncated integral group ring

Keep $k$ fixed and write $b=b_p(k)$. In $\mathbf Z_p[T]/T^{k+1}$ one has, for $n>b$,
$$
                \omega_n\equiv0,\qquad V_n\equiv p
                         \pmod {p^{n-b}}.                            \tag{4}
$$
For $k=0$ this is exact. For $k\ge1$ one has $\lfloor\log_p k\rfloor\le b$. The identity $\binom{p^n}{s}=(p^n/s)\binom{p^n-1}{s-1}$ gives the first congruence. If $n=b+1$, the second follows from $V_n\equiv T^{\varphi(p^n)}\bmod p$ and $\varphi(p^n)>k$. For $n\ge b+2$ put $U=\omega_{n-1}$. Its truncated coefficients are divisible by $p^{n-1-b}$. In
$$
            V_n=p+\binom p2U+\cdots+\binom p{p-1}U^{p-2}+U^{p-1}
$$
every indicated nonconstant term before the last has the extra factor $p$, and $(p-1)(n-1-b)\ge n-b$ for the last term. This proves (4).

On this same truncation, (3) now reads $A_n\equiv\alpha^{n+1}\vartheta+\bar\alpha A_{n-1}\bmod p^{n-b}$. The unit $u_n=\alpha^{n+2}/(\alpha-\bar\alpha)$ solves $u_n=\alpha^{n+1}+\bar\alpha u_{n-1}$. At $n=b$ the claimed congruence modulo one is automatic. As $v_p(\bar\alpha)=1$, induction proves (1). The argument gives one common unit for all coordinates of the recovered jet.

## The quadratic coefficient and the integral augmentation quotient

The [paired native period identity](../notes/2026-12-12-the-native-wild-period-paired-with-its-inverse-and-a-fixed-weight-test-for-ordinary-degree-two.md) gives $\vartheta\vartheta^*=u\,\mathcal K\mathcal K^*$ with $u$ a unit and $\mathcal K$ the original primitive Katz series. The [ordinary convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) identifies $\mathcal K$ with the unary square up to a unit and a compatible change of angular generator. Since $U_A(0)=0$ and $T^\iota=(1+T)^{-1}-1=-T+O(T^2)$, this gives
$$
 h_0=h_1=0,\qquad v_p(h_2)=2v_p(U_A'(0))
$$
including exact zero on either side. As $b_p(2)=0$, (1) proves (2).

To check the integral augmentation, (3) at $T=0$ gives $A_n(0)=\bar\alpha A_{n-1}(0)$. Both masses are rational integers and $\bar\alpha$ is nonrational: it and its conjugate have distinct valuations at the marked place. Therefore all masses, including the one at depth zero, vanish. Equation (1) gives $p^n\mid M_{n,1}$. For $N=p^n$ the relation in $\mathbf Z[G_n]$ modulo $T^3$ is $NT+\binom N2T^2=0$, and its product by $T$ gives $NT^2=0$. As $N$ is odd, $N\mid\binom N2$. Thus the two positive-degree graded pieces modulo $T^3$ both have order $N$, the first coordinate of $A_n$ is zero, and its second is exactly $M_{n,2}\bmod N$. In particular the order of its class in $I_n^2/I_n^3$ is $p^{(n-2v_p(U_A'(0)))_+}$. Combining (2) with the [ordinary derivative comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) yields the asserted equivalence. Forcing a surviving quadratic moment on these native integer orbits for infinitely many distinct $p$ remains open.
