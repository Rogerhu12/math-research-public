# A variation bound for the complete half-order multiplier

This lemma prices multiplication on the entire angular circle from a
supremum, a Lipschitz bound and total variation. In particular, a thin
radial sleeve viewed on a tilted optical slice need not be charged by
the square root of its largest angular derivative everywhere. The
infinite angular tail is retained explicitly.

Use the normalized measure \(d\mu=dx/(2\pi)\), period \(2\pi\), and
\[
 \nu_j=\sqrt{1+9j^2},\qquad
 \|u\|_\nu^2=\sum_{j\in\mathbb Z}\nu_j|u_j|^2.
\]
The zeroth mode has weight one. Let \(b\) be a Lipschitz multiplier, and
let
\[
 B\ge\|b\|_\infty,\quad L_b\ge\|b_x\|_\infty,\quad
 V_b\ge\int|b_x|\,d\mu.
\]
All three quantities refer to the same optical time. If \(B=0\), the
multiplier is zero and no quotient below is needed. For \(B>0\) define
\[
 \ell_b=1+\log_+\frac{\pi L_b}{2B},\qquad
 A_b=\frac{\pi}{2}B V_b\ell_b,\qquad H_b=\pi B L_b.
\]

## A bound with an explicit infinite remainder

Let \(E\subseteq\mathbb Z\) be the allowed input modes; \(E=\mathbb Z\)
is the complete problem, including its mean. For any integer \(K\ge0\),
put
\[
 S_K(E)=\sum_{\substack{j\in E\\|j|\le K}}\nu_j^{-1},\qquad
 c_E=\sup_{j\in E}\sqrt{\frac{1+3|j|}{\nu_j}}.
\]
The empty supremum is immaterial. Then, for every \(u\) supported in
\(E\),
\[
 \boxed{\quad
 \|bu\|_\nu\le
 \left[c_EB+
       \sqrt{3A_bS_K(E)+\frac{H_b}{K+1}}\right]\|u\|_\nu .
 \quad}                                                    \tag{1}
\]
The output in (1) has no angular projection. In particular its mean
and all modes produced by multiplication remain present.

One may use \(c_E\le2^{1/4}\) for any \(E\). The elementary sums obey
\[
 S_K(\mathbb Z)\le1+\frac23(1+\log K)\quad(K\ge1).
\]
For input modes \(|j|\ge L\ge1\) and \(K\ge L\), one may use
\[
 S_K(E)\le\frac23\left(\frac1L+\log\frac KL\right),\qquad
 c_E\le\sqrt{\frac{1+3L}{\sqrt{1+9L^2}}}.
\]
The latter input restriction does not restrict the output or authorize
discarding lower intermediate modes of a full evolution.

### Proof

For the circle chord distance define
\[
 w_b(y)=\int
  \frac{|b(x)-b(y)|^2}{|e^{ix}-e^{iy}|^2}\,d\mu(x).
\]
The exact Fourier identity is
\[
 \iint\frac{|u(x)-u(y)|^2}{|e^{ix}-e^{iy}|^2}\,d\mu(x)d\mu(y)
       =\sum_j|j||u_j|^2.                                  \tag{2}
\]
For a single exponential, the integral in (2) is the integral of
\(\sin^2(jt/2)/\sin^2(t/2)\), equal to \(|j|\); orthogonality then
proves the identity for polynomials. Parseval and Tonelli extend the identity to the stated space;
Fourier approximation then extends the multiplier inequalities below,
whose finite constants are already established for polynomials.

Write \(t\) for the shortest signed angular difference, \(|t|\le\pi\).
Since \(2|\sin(t/2)|\ge2|t|/\pi\),
\[
 \|w_b\|_\infty
 \le\frac\pi4\int_0^\pi
          \min(L_b^2,4B^2/t^2)\,dt
 \le\pi B L_b=H_b.                                         \tag{3}
\]
For the angular average, the two translation estimates are
\[
 \int|b(y+t)-b(y)|^2d\mu(y)\le
       L_bV_b t^2,\qquad
 \int|b(y+t)-b(y)|^2d\mu(y)\le2BV_b|t|.
\]
The first follows by Cauchy--Schwarz on the translated interval and
\(\int|b_x|^2d\mu\le L_bV_b\). The second uses the uniform difference
bound \(2B\) and the \(L^1\) translation inequality.
Split the integral at \(\min(\pi,2B/L_b)\). This gives
\[
 \int w_b\,d\mu
 \le\frac\pi4 V_b\int_0^\pi\min(L_b,2B/t)\,dt
 \le A_b.                                                 \tag{4}
\]
The constant-multiplier case follows directly without dividing by
\(L_b\).

Decompose \(u=u_{\le K}+u_{>K}\) only for this estimate. Fourier
Cauchy--Schwarz gives
\[
 \|u_{\le K}\|_\infty\le\sqrt{S_K(E)}\|u_{\le K}\|_\nu,\qquad
 \|u_{>K}\|_2\le[3(K+1)]^{-1/2}\|u_{>K}\|_\nu.
\]
Use the triangle inequality after multiplication by \(\sqrt{w_b}\),
then Cauchy--Schwarz on the two orthogonal frequency components:
\[
 \|\sqrt{w_b}u\|_2^2
 \le\left[A_bS_K(E)+\frac{H_b}{3(K+1)}\right]\|u\|_\nu^2.    \tag{5}
\]
Thus the infinitely many modes above \(K\) have been bounded, not
dropped.

Let \(X\) have Fourier squared norm
\(\|u\|_X^2=\sum_j(1+3|j|)|u_j|^2\). Apply Minkowski to the direct sum
of its \(L^2\) component and the difference quotient in (2), using
\[
 b(x)u(x)-b(y)u(y)
 =b(x)(u(x)-u(y))+(b(x)-b(y))u(y).
\]
Since \(\|v\|_\nu\le\|v\|_X\), this yields
\[
 \|bu\|_\nu\le B\|u\|_X+\sqrt3\|\sqrt{w_b}u\|_2.
\]
The relation \(\|u\|_X\le c_E\|u\|_\nu\) and (5) prove (1).
The sum estimates follow by comparison with the harmonic integral;
the high-input expression for \(c_E\) uses monotonicity for \(j\ge1\).

## Integrating the multiplier over actual optical time

Let \(g(s)\ge0\) be any weight and choose any measurable integer
\(K(s)\ge\max(1,L_b(s)/B(s))\) where \(B(s)>0\). Formula (1),
\(\sqrt{a+b}\le\sqrt a+\sqrt b\), and weighted Cauchy--Schwarz give
\[
 \boxed{\quad
 \int g(s)\|M_{b(s)}\|_{\nu,E\to\nu}\,ds
 \le(c_E+\sqrt\pi)\int gB\,ds+
 \sqrt{\frac{3\pi}{2}
       \left(\int gV_b\,ds\right)
       \left(\int gB\ell_bS_{K(s)}(E)\,ds\right)} .
 \quad}                                                   \tag{6}
\]
A fixed upper bound for \(c_E\) is enough. Direct integration of the
right side of (1) is another valid option when local variation bounds
are available. The weight may include the genuine Jost derivative
factor; its endpoint integrability must be checked on the support of
the corresponding multiplier.

In the actual R607 coordinates of the
[two-state identity](2026-12-09-e68bc6c3-R617-the-turning-cores-and-the-two-state-wave-primitive.md),
\(ds\,dx=J_c\,d\tau\,dX\), \(J_c=zQr_+r_-\). Consequently the
variation term in (6) has the exact area representation
\[
 \int g(s)V_b(s)\,ds
 =\frac1{2\pi}\int
      g(s(\tau,X))\,|b_x(s(\tau,X),x(\tau,X))|\,
      J_c(\tau,X)\,d\tau\,dX.                              \tag{7}
\]
An upper bound on the right of (7) may use the original complete
physical rectangles and their true angular Jacobian. It needs no
exchange of a supremum in \(x\) with an integral in \(\tau\). In
contrast, \(B(s)\), \(L_b(s)\) and the other factors in (6) require
genuine common-\(s\) upper bounds. The cutoff used in the two-state
identity vanishes on open endpoint collars, so no endpoint extension
of its nonzero multiplier is implicit here.

## The weak divergence terms of the symmetric two-state shear

Put \(D e_j=\nu_j e_j\). For a real coefficient \(\gamma\), let
\[
 A_\gamma=D^{1/2}M_\gamma D^{-1/2},\qquad
 T=3\partial_xD^{-1}.
\]
The operator \(T\) is bounded by one, including on the mean. In the
weak sense,
\[
 D^{-1/2}\{-3\partial_xM_\gamma+3M_\gamma\partial_x\}D^{-1/2}
       =-T A_\gamma+A_\gamma^*T .
\]
It follows that the normalized divergence pair is bounded by
\(2\|M_\gamma\|_{\nu\to\nu}\). The two diagonal \(\beta\) blocks are
\(A_\beta\) and its adjoint. Hence (1) or (6) applies directly to the
symmetric two-state shear while retaining its original remainder
\(R\); the large derivative term from changing to the fixed-angle
single primitive is not required by this estimate.

This is an operator lemma, not a numerical closure of the full
matching problem. Actual variation integrals, Jost normalizations,
the regular potential, both physical caps, all three projections,
the complementary feedback and the original phase row must still be
priced in their original domains. The proof neither inserts an
intermediate frequency mask nor removes any of those terms.
