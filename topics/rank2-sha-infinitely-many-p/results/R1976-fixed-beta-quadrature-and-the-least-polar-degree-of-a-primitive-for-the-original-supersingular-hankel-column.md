# R1976 — Fixed beta quadrature and the least polar degree of a primitive for the original supersingular Hankel column

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-fixed-beta-quadrature-and-the-least-polar-degree-of-a-primitive-for-the-original-supersingular-hankel-column.md)。以下保留全部证明正文。

# Fixed beta quadrature and the least polar degree of a primitive for the original supersingular Hankel column

Take the weight-two test \(\phi\), the old row \(c\), and the marked column \(y\) in [the exact supersingular weights](../notes/2026-12-11-exact-supersingular-weights-and-polynomial-inversion-in-the-original-hankel-test.md). Let \(p=12m+5+6\epsilon>11\), with \(\epsilon=0\) or 1. Write \(a=2m+\epsilon\), \(b=m+\epsilon\), \(L=1728\), and write \(k\) for a finite coefficient field of characteristic \(p\) containing the original marked data and all supersingular invariants. Let \(D\) be the monic polynomial of the complete supersingular set \(S\) on the \(j\)-line, including \(0\) and also \(L\) when \(\epsilon=1\). Put \(f(X)=(X-L)^{1-\epsilon}\). Set \(e_0=3\), \(e_L=2\) when \(L\in S\), and all other \(e_s=1\).

The original matrix \(H=(w_{m+1+i+j})_{0\le i,j\le b}\) has determinant a unit, and
\[
 H=V\,\mathrm{diag}(d_s)V^{t},\qquad
 V_{is}=s^i,\qquad d_s=144f(s)D'(s)/e_s^2.
\]
The \(s=0\) term includes the polynomial corner. Use the actual marked \(y_i=[z^{a+1+i}](F/I)\) of that source, with its original normalization at the study prime. Equivalently, in the prime-index array first divide the marked column \(Y(p)\) by \(p\) before reduction, with the indicated scalar and coefficient conjugation. All the identities below are linear in this **entire** column. Let \(K_b\) be the last row of \(H^{-1}\), viewed as a polynomial of degree at most \(b\), so \(K_b(s)=1/(d_sD'(s))\). The original marked test is the evaluation of that row on \(y\), multiplied by its prescribed unit.

Consider the single characteristic-zero probability moment functional
\[
 \mu(x^j)=\frac{(1/3)_j}{(5/6)_j},\qquad
 d\mu(x)=\frac{x^{-2/3}(1-x)^{-1/2}\,dx}{\mathrm B(1/3,1/2)},\quad 0<x<1.
\]
Here \((z)_j\) is the rising factorial. Define
\[
 C=\frac{(1/3)_{m+1}(1/2)_{m+\epsilon}\,m!\,(5/6)_{m+\epsilon}}
 {(5/6)_{2m+\epsilon}^{\,2}},\qquad
 t=\frac{(-1)^{1-\epsilon}}{144L^{\,2m+1+\epsilon}C}.
\]
Both are \(p\)-units. For every \(0\le j\le a\) the following is an equality in \(k\):
\[
 \sum_{s\in S}\frac{K_b(s)}{e_s}\,s^j=t L^j\mu(x^j).                 \tag{1}
\]
The quotient by \(e_s\) in (1) is essential. The extra elliptic weights will be put back into the actual marked column below.

## The two quadratures and the first resonant moment

Let \(A=1/3\), \(B=\epsilon-1/2\), and let \(P_m(x)\) be the monic orthogonal polynomial for \(x(1-x)^\epsilon\,d\mu(x)\). The monic lift of \(D(Lx)/L^{b+1}\) is \(x(x-1)^\epsilon P_m(x)\). Indeed the interior factor is the monic normalization of \(P_m^{(1/3,\epsilon-1/2)}(1-2x)\), by the Brillhart–Morton formula for the supersingular polynomial. See [Brillhart–Morton, Theorem 3](https://www.sciencedirect.com/science/article/pii/S0022314X0400023X) and [Cullinan–Hajir, §2.1, equations (1)–(3)](https://faculty.bard.edu/cullinan/papers/supersingular_final.pdf). The leading coefficient in absolute value for this Jacobi polynomial is \(L_m=\binom{2m+A+B}{m}\), a \(p\)-unit. The reduction of the monic lift is separable. Its distinct nodes and their derivative denominators therefore admit simultaneous specialization in the finite étale algebra over \(\mathbf Z_p\); no choice of a real root is required in the modular identity.

Write \(\omega_s\) for the interpolatory weight for \(\mu\) at the lifted node \(x=s/L\), and \(\widehat D(x)=x(x-1)^\epsilon P_m(x)\). Exactness through degree \(a\) follows by dividing a polynomial by \(\widehat D\). The quotient has degree at most \(m-1\), so its multiple of \(\widehat D\) integrates to zero by orthogonality. For an interior node \(x\) the Gaussian weight for the modified measure \(x(1-x)^\epsilon d\mu\) is \(C/[x(1-x)P_m'(x)^2]\). To see the factor, let \(h_m=\int P_m^2x(1-x)^\epsilon d\mu\). The monic Rodrigues formula and integration by parts give
\[
 h_m=\frac{\mathrm B(m+A+1,m+B+1)}{L_m\,\mathrm B(1/3,1/2)},\qquad
 (2m+A+B+1)h_m=C.
\]
The usual Lagrange weight is \(h_{m-1}/(P_m'(x)P_{m-1}(x))\). At a node one has \(x(1-x)P_m'(x)=(C/h_{m-1})P_{m-1}(x)\). For the latter identity add \((mx+c)P_m\) to \(x(1-x)P_m'\), choosing \(c\) to remove degree \(m\). Integration by parts gives orthogonality through degree \(m-2\), while integration against \(x^{m-1}\) gives \((2m+A+B+1)h_m\). Division by \(x(1-x)^\epsilon\) now recovers \(\omega_s\).

At 0 integrate \((1-x)^\epsilon P_m(x)/P_m(0)\) against \(\mu\); Rodrigues gives \(C/[A P_m(0)^2]\). Equivalently, its integral is \(\mathrm B(A,m+B+1)/(\binom{m+A}{m}\mathrm B(1/3,1/2))\). At 1, when prescribed, the reflected calculation gives \(C/[B P_m(1)^2]\). Thus at every node
\[
 \omega_s=\frac{(-1)^{1-\epsilon} C e_s}
 {(x-1)^{1-\epsilon}\widehat D'(x)^2},\qquad x=s/L.
\]
Consequently the true \(K_b(s)\) reduces from \(t e_s\omega_s\), proving (1). The first denominator divisible by \(p\) in \(\mu(x^j)\) occurs exactly at \(j=a+1\), since \(6a+5=p\). There is an exact rational correction at this degree:
\[
 \mu(x^{a+1})-\sum_s\omega_s(s/L)^{a+1}=(-1)^\epsilon\,6C/p.       \tag{2}
\]
Subtract the polynomial \(x( x-1)^\epsilon P_m(x)^2\) from \(x^{a+1}\). The difference has degree at most \(a\), the subtracted polynomial vanishes at every node, and its integral is \((-1)^\epsilon h_m\). In particular the right way to form the quadrature corner for \(\epsilon=1\) is to add \(6C/p\) to \(\mu(x^{2b})\) before reduction.

## The entire inverse matrix and the original marked polynomial

Let \(J_D\) be the symmetric coefficient matrix of \((D(X)-D(Y))/(X-Y)\) in degrees 0 through \(b\). It is unimodular, since its antidiagonal consists of ones and all higher total degrees are absent. Let \(A_D=V\,\mathrm{diag}(s)V^{-1}\). Then there is the full identity
\[
 H^{-1}=J_D D'(A_D)^{-1}\,\mathcal M\,J_D,\qquad
 \mathcal M=V\,\mathrm{diag}(K_b(s))V^t.                              \tag{3}
\]
Indeed \(V^tJ_DV=\mathrm{diag}(D'(s))\). Substitution in (3) gives \(V^{-t}\mathrm{diag}(1/d_s)V^{-1}\), including symmetry. The matrix \(D'(A_D)\) is invertible by separability. In \(\mathcal M\), the measure \(\omega_s\) gives entries \(t L^{i+j}\mu(x^{i+j})\) in the exactness window. The two possible differences from \(e_s-1\) are explicit multiples of \(v(s)v(s)^t\), with \(v(s)=(1,s,\ldots,s^b)^t\). When \(2b=a+1\), the last corner has the additional correction in (2), applied in characteristic zero. All matrices in (3) have size \(b+1\).

For the original \(y\), let \(Y_y(X^i)=y_i\), and let \(\ell_s(X)=D(X)/((X-s)D'(s))\). Define the unique degree-\(\le b\) polynomial \(R_y\) over \(k\) by
\[
 R_y(s)=e_s\,Y_y(\ell_s),\qquad s\in S.
\]
This definition uses all the marked entries and both elliptic weights. It is invariant under a relabeling of the roots with their coefficient Frobenius. Polynomial interpolation gives the precise marked equality
\[
 \lambda=\mu(R_y(Lx)),\qquad e_b^{t}H^{-1}y=t\lambda.                 \tag{4}
\]
Indeed \(Y_y(K_b)=\sum_s K_b(s)Y_y(\ell_s)\), and the quadrature is exact through degree \(b\). No degree bound on \(F/I\) itself is used in (4).

## Sharp least polar degree on the fixed elliptic curve

Put \(v^2=1-u^3\), or \(X=-u,\ Y=v\) on \(E_1:Y^2=X^3+1\). On this same fixed equianharmonic curve in characteristic \(p\) form the actual differential
\[
 \Omega_y=R_y(Lu^3)\,\frac{du}{v}.
\]
The original marked row vanishes if and only if this differential has a rational primitive of total polar degree strictly less than \(p\), even after extending the constant field. If it vanishes there is a primitive with its only pole at the origin and polar degree at most \(6b-1\). If it is nonzero, the least total polar degree of a primitive is exactly \(p\).

For the proof introduce \(\mathcal D q=x(1-x)q'+(1/3-5x/6)q\). Integration by parts gives \(\mu(\mathcal D q)=0\) for \(\deg q<b\), also after reduction. The highest coefficient on \(x^i\) is \(-(i+5/6)\) in degree \(i+1\), a unit for \(0\le i<b\). Therefore there is a unique \(q\) of degree \(<b\) with \(R_y(Lx)-\lambda=\mathcal Dq\). The independent polynomial
\[
 B_a(x)=3\sum_{j=0}^a\frac{(5/6)_j}{(4/3)_j}x^j
\]
has nonzero top and bottom coefficients and \(\mathcal D B_a=1\) in characteristic \(p\). The consecutive coefficients cancel by the displayed recurrence and \(a+5/6=p/6\). Direct differentiation gives \(d(uvQ(u^3))=3(\mathcal DQ)(u^3)\,du/v\). Thus \(uv(q(u^3)+\lambda B_a(u^3))/3\) is a rational primitive. Its polar order at the origin, when \(\lambda\ne0\), is \(5+6a=p\); for \(\lambda=0\) its pole order is at most \(6b-1\).

Over the algebraic closure any other primitive differs by a \(p\)-th power. A new pole away from the origin has order at least \(p\). To lower the order \(p\) at the origin without a new pole would require a nonconstant function on the elliptic curve with only one simple pole. Riemann–Roch excludes it. This proves the exact dichotomy. The differential and primitive here come from the entire \(p\)-indexed marked column. Both branches have exact differentials in characteristic \(p\); the distinguishing quantity is their least polar degree. A proof that the larger minimum occurs at infinitely many study primes for an original admissible mark remains open.