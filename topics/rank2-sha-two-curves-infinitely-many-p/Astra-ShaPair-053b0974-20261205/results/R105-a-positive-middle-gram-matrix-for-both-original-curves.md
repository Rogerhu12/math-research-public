# A positive Gram matrix of dimension \(p-2\) for the two-variable second-layer calculation

**Proved intermediate result.** The same original torsion table is used throughout; no horizontal nonvanishing theorem is asserted.

Use the [full second-layer torsion-trace theorem](R105-the-original-gaussian-group-matrix-at-the-second-division-level.md) with its original \(E_d\), the odd smoothed Robert function \(f_d\), and \(b_d=\partial^2\log f_d\), for \(d=137,219\). At a sufficiently large inert prime \(p\), write \((\mathbf Z[i]/p^2)^\times=\Delta\times H\), where \(\Delta\simeq\mathbf F_{p^2}^\times\) is lifted by Teichmüller and \(H=1+p\mathbf Z[i]/p^2\simeq\mathbf F_p^2\) is written additively. Use \(\tau=-x/y\). With the fixed old integer \(B_d\), the actual Gaussian table is
\[
 B_{d,\delta}(h)=\frac{B_d}{p^2}\sum_{T\in E_d[p^2]\setminus\{0\}}
                  \tau(T)b_d([\delta h]T),\qquad \delta\in\Delta,\ h\in H.
\]
All \(B_{d,\delta}(h)\) are in \(\mathbf Z[i]\). The lower \(E_d[p]\) orbit is included.

We use two precise inputs from the second-layer theorem. For any lifts \(w_\delta\in\mathbf Z[i]\) of \(\omega(\delta)\bmod p\), set \(c_d=\sum_\delta w_\delta B_{d,\delta}\in\mathbf Z[i][H]\). In \(A=\mathbf F_{p^2}[H]\), with augmentation ideal \(I\), its reduction \(\bar c_d\) belongs to \(I^2\); if \(D_d=\dim\operatorname{Sel}_p(E_d/\mathbf Q)\ge4\) it belongs to \(I^4\). These statements use the integral normal ideal, the high-degree correction in the trace-coordinate change, and the actual lower-orbit contribution. Second, for every complex character \(\nu\) of \(H\), there is some \(\delta\) with \(\widehat B_{d,\delta}(\nu)\ne0\). This follows, for example, from the existence in that theorem of a full-rank angularly weighted convolution on \(H\). These two inputs involve the same full table.

Write \(f_{d,2}\) for the degree-two part of \(\bar c_d\) in \(I^2/I^3\). We construct a positive-definite Gaussian Hermitian Gram matrix \(\mathcal G_d\) of size \(p-2\), with positive rational-integer determinant. It has the following properties:
\[
\begin{array}{ll}
 \bar c_d\in I^3 &\Longrightarrow\ \mathcal G_d\equiv0\pmod p,\\
 f_{d,2}\ne0 &\Longrightarrow\
                 \operatorname{rank}_{\mathbf F_{p^2}}(\mathcal G_d\bmod p)\ge p-4.
\end{array}                                                            \tag{1}
\]
In particular the original bad condition gives \(p^{p-2}\mid\det\mathcal G_d\). The same choices of the angle lifts and of the \(p-2\) input columns work for both \(d\), with
\[
 \log\det\mathcal G_d\ \le\
      (p-2)\big(13\log p+3\log\log p+O_{137,219}(1)\big).              \tag{2}
\]
The rank comparison tests the actual quadratic term. Its nonvanishing for a given prime of finite usual Tate–Shafarevich group remains a separate arithmetic question.

**An integral positive form.** For \(b\in\mathbf Z[i][H]\), let \(M(b)\) be convolution in the group-element basis of \(H\). An asterisk means complex conjugation and inversion on the group ring, or conjugate transpose on matrices. Use the following explicit positive form on the full group space:
\[
 K_d=M(c_d)^*M(c_d)
        +p^2\sum_{\delta\in\Delta}M(B_{d,\delta})^*M(B_{d,\delta}).     \tag{3}
\]
For every \(\nu\in\widehat H\), the corresponding eigenvalue of its second term is \(p^2\sum_\delta|\widehat B_{d,\delta}(\nu)|^2>0\). Thus (3) is positive definite for *every* lift of the angles. The sum uses the physical angular slices of the same original table. Modulo \(p\), (3) is multiplication by \(\bar c_d^*\bar c_d\). The correction ensures positivity independently of a simultaneous nonvanishing choice for the scalar lifts.

Choose the ordered basis of \(H\) provided by \(1,i\) in its additive coordinates and put \(X=[(1,0)]-1,\ Y=[(0,1)]-1\). Then
\[
                   A=\mathbf F_{p^2}[X,Y]/(X^p,Y^p).
\]
For \(s=0,\ldots,p-3\) let
\[
       v_s=\sum_{a\in\mathbf F_p}r_{s,a}[(a,sa)],\qquad
                         r_{s,a}\in\mathbf Z,\quad r_{s,a}\equiv a^2\bmod p .
\]
Use the \(p-2\) columns \(V=(v_s)_s\) and set \(\mathcal G_d=V^*K_dV\). In one variable \(Z\), the coefficient of \(Z^j\) in \(\sum_a a^2(1+Z)^a\) is \(\sum_a a^2\binom a j\). For \(j<p-3\) this vanishes, and for \(j=p-3\) it is \(-1/(p-3)!\ne0\). This follows by summing powers of \(a\), with \(0\le a<p\) in the exponent. Substitute \(Z=(1+X)(1+Y)^s-1\). The initial forms of the \(v_s\) are therefore a common nonzero multiple of \((X+sY)^{p-3}\). The \(p-2\) slope parameters are distinct and all binomial coefficients of degree \(p-3\) are nonzero. The Vandermonde determinant now shows these forms are a basis of the homogeneous space \(S^{p-3}\). Thus the original integral columns are already linearly independent over \(\mathbf C\). The positive form (3) gives strict positivity of \(\det\mathcal G_d\), and Hermitian symmetry makes this Gaussian integer real.

**Exact graded comparison.** If \(\bar c_d\in I^3\), then \(\bar c_d v_s\in I^p\), so \((\bar c_d v_s)^*(\bar c_d v_t)=0\) since \(I^{2p-1}=0\). This proves the first line of (1), taking the identity coefficient for the group-basis inner product. If \(f_{d,2}\ne0\), the vectors \(\bar c_d v_s\) have initial terms in \(S^{p-1}\) spanning \(W=f_{d,2}S^{p-3}\) of dimension \(p-2\). Multiplication here takes place in ordinary binary forms through degree \(p-1\), so a nonzero \(f_{d,2}\) acts injectively. In all their pairings only the product of these initial terms can contribute, since higher terms have total degree greater than \(2p-2\). Inversion induces \((X,Y)\mapsto(-X,-Y)\) on degree one, and Gaussian conjugation induces Frobenius on \(\mathbf F_{p^2}\). On \(S^{p-1}\) the resulting Hermitian form is the coefficient of \(X^{p-1}Y^{p-1}\) in the conjugate product. Indeed the identity coefficient of this socle monomial in the group basis is one. This form has an antidiagonal matrix of units in the monomial basis, hence is nondegenerate on the space of dimension \(p\). Consequently \(\dim W^\perp=2\), the radical of its restriction to \(W\) has dimension at most two, and the second line of (1) follows.

**Size with all the physical coefficients.** Set \(m=p^2-1\) and \(N=p^2\). On the primitive \(N\)-division orbit, the arguments run through \(\Delta\times H\), and the full normalized trace restricted to primitive points is a multiplicative convolution divided by \(N\). The decreasing absolute values of the two physical kernels are \(O_d(N j^{-1/2})\) and \(O_d(N^2 j^{-1})\), by the fixed old simple and double poles on the \(1/N\) grid. Young's inequality in counting measure gives \(O_d(N^2(\log N)^{3/2})\) for the \(\ell^2\) norm over this orbit. The lower \(p\)-division term is the first-level table divided by \(p\), repeated \(|H|=p^2\) times. Its \(\ell^2\) norm is \(O_d(p^2(\log p)^{3/2})\). In particular,
\[
              \sum_\delta \|B_{d,\delta}\|_2^2
                           \ll_d p^8(\log p)^3.                         \tag{4}
\]
Independently round the two coordinates of each \(w_\delta\bmod p\) to mean zero in adjacent representatives differing by \(p\). Then
\(\mathbf E\|c_d\|_2^2\le 2p^2\sum_\delta\|B_{d,\delta}\|_2^2\).
Choose each integer \(r_{s,a}\) independently by the corresponding real mean-zero rounding, independently of the \(w_\delta\). Given any coefficient vector \(b\), translation is an isometry, so
\(\mathbf E_r\|M(b)v_s\|_2^2\le p^3\|b\|_2^2\) upon expanding the squared norm and using independence. Apply this both to \(c_d\) and to every \(B_{d,\delta}\) in (3). It follows from (4) that the expected trace of \(\mathcal G_d\) is at most \(O_d((p-2)p^{13}(\log p)^3)\). Take the sum for the two curves to see there are common choices satisfying this bound for both. The arithmetic–geometric mean inequality on the positive eigenvalues gives (2). All the reductions and rank conclusions hold for every outcome of the rounding.

The leading size in (2) is linear in \(p\log p\) on this matrix, and the bad divisibility contributes \((p-2)\log p\). The current coefficients of these two terms leave a gap. Positivity alone gives no prime with \(f_{d,2}\ne0\).

**One positive matrix for the pair.** With the common choices above set \(\mathcal G=\mathcal G_{137}+\mathcal G_{219}\). It is a positive-definite Gaussian Hermitian matrix and \(\det\mathcal G\) is a strictly positive rational integer. If both original curves have \(D_d\ge4\), each summand is entrywise divisible by \(p\), hence \(p^{p-2}\mid\det\mathcal G\). The same trace estimate gives \(\log\det\mathcal G\le(p-2)(13\log p+3\log\log p+O(1))\). No rank lower bound for a summand modulo \(p\) is transferred to the sum; only the stated simultaneous-bad divisibility is used. This is one actual positive matrix, with the same remaining constant gap.
