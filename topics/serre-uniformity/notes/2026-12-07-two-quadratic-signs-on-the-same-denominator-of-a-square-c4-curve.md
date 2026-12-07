# Two quadratic signs on the same denominator of a square-\(c_4\) curve

Let \(u,v\) be coprime positive integers, prime to six, with \(u\ne v\). Set
\[
 a=u^2,\quad b=-v^2,\quad S=u^2-v^2,\quad D=u^2+v^2,\quad
 t=D/S,\qquad J=-432S^2/(uv)^2.
\]
The model \(E_t:y^2=x^3-3x+2t\) has \(j=J\) and square \(c_4=144\). For any non-CM rational curve with this invariant, an exceptional \(p>37\) with \(p\equiv5\bmod12\) requires
\[
                    \chi_{12}(uv)=(3/uv)=1.                         \tag{1}
\]
Here and below the symbols on odd composite arguments are Jacobi symbols. The argument proves two congruences modulo the product \(P_5\) of every attained \(p^{h_p}\) in this residue class, taking one depth per prime. The support of \(S,D,uv\) has no prescribed size.

## The same Gaussian product and the same Tate signs

At such a prime the original Cartan field is \(M=\mathbf Q(\sqrt{-3})\). This follows directly from R1927, since the reduced denominator \((uv)^2\) is a square, \(J<1728\), and \(J-1728=-432D^2/(uv)^2\) has square class \(-3\). It also follows from the full two-field calculation for this square-\(c_4\) family. All the following congruences use this field on the same curve. [Two-field and full-depth calculation](2026-12-07-the-gaussian-or-eisenstein-pole-and-fixed-supersingular-reductions-for-square-c4.md)

For every odd prime \(q\mid D\), one has \(q\equiv1\bmod4\), since \(q\nmid uv\) and \((u/v)^2=-1\bmod q\). Also \(D\equiv2\bmod3\), so \(q\ge5\). We have \(q\nmid S\), and \(E_t\) has good reduction \(A:y^2=x^3-3x\) at \(q\). The residual prime \(p\) cannot divide \(D\), since \(J\bmod p=1728\) would then be ordinary at \(p\equiv1\bmod4\), contrary to R294.

Write \(\pi_q\) for the Frobenius of \(A_0:y^2=x^3-x\), in either Gaussian orientation. Its norm is \(q\). Its real coordinate is odd and its imaginary coordinate is even, since \(A_0[2]\) is rational and the Gaussian CM order acts faithfully modulo two. At each \(p^{h_p}\) we claim
\[
                         \pi_q=\bar\pi_q\bmod p^{h_p}.               \tag{2}
\]
For \(A\) the Frobenius differs from \(\pi_q\) by a Gaussian unit \(\epsilon\) with \(\epsilon^2=(3/q)\). Indeed \(A\) is the quartic twist by \(3\), and on a fourth root of \(3\) the square of the Frobenius twisting factor is the quadratic character of \(3\). Quadratic twists of the original \(E_t\) change neither eigenvalue ratio.

At an outer Frobenius the trace is zero at the attained depth. At an inner Frobenius the endomorphism lies in the integral nonsplit Cartan modulo \(p^{h_p}\) and in the split Gaussian algebra. It is scalar there. In fact, writing it as \(x+yi\), if \(v_p(y)<h_p\), subtract \(x\) and divide by \(p^{v_p(y)}\) using the saturation of the integral Cartan. Modulo \(p\) the Cartan would contain the nonscalar \(i\) with distinct rational eigenvalues. Thus \((\epsilon\pi_q)/\overline{\epsilon\pi_q}\) equals \(\chi_{-3}(q)\) modulo \(p^{h_p}\). As \(q\equiv1\bmod4\), this character equals \((3/q)=\epsilon^2\), proving (2). This local statement and its multiplicativity on Gaussian norm factors are the square-denominator case of the earlier R2051 Gaussian-coordinate criterion.

Now form the specific Gaussian integer
\[
           \alpha=\frac{u+iv}{1+i}=\frac{u+v}{2}+i\,\frac{v-u}{2}.
\]
Its norm \(D/2\) is odd, and every prime factor is one of the split primes just treated. Factor \(\alpha\) in \(\mathbf Z[i]\), taking the generators \(\pi_q,\bar\pi_q\) with odd real and even imaginary coordinate. Their product in this factorization is real modulo \(P_5\) by (2), and is \(1\bmod 2\mathbf Z[i]\). The remaining unit is real if \((u+v)/2\) is odd and purely imaginary otherwise. Thus
\[
                       u/v=\chi_{-4}(uv)\pmod{P_5}.                 \tag{3}
\]
The prime divisors of \(uv\) are precisely the genuine poles. Each such \(r\) satisfies \(r=\chi_{-3}(r)\bmod p^{h_p}\) by the integral Tate-line calculation. Multiplying with the actual exponents of \(u\) and \(v\), and dividing the resulting units, gives
\[
                       u/v=\chi_{-3}(uv)\pmod{P_5}.                 \tag{4}
\]
If \(P_5>1\), equality of the signs in (3) and (4) is equality over the integers. Their product is \(\chi_{12}(uv)\), proving (1).

## Two varying inert poles and complete surjectivity

Fix any prime \(p_0>37\) with \(p_0\equiv5\bmod12\). By Dirichlet's theorem choose distinct, arbitrarily large primes
\[
 r\equiv5\bmod12,\qquad s\equiv11\bmod12,\qquad
 r\equiv s\equiv-1\bmod p_0 .
\]
Set \(u=r^{p_0}\), \(v=s^{p_0}\). The reduced denominator of \(J\) is exactly \(r^{2p_0}s^{2p_0}\), so \(J\) is nonintegral and the curve is non-CM. Any original exceptional prime above \(37\) must divide each pole order by the Tate inertia criterion (and cannot itself be a pole by R2). Thus only \(p_0\) is possible. Both poles are inert in the proposed \(M\), and both satisfy its required norm residue \(-1\bmod p_0\). But \(\chi_{12}(uv)=(3/r)(3/s)=-1\). Equation (1) eliminates \(p_0\) as well. Every rational curve with any of these invariants has full image at every prime above \(37\).

Even the two independent cubic and fourth-power contact tests in R2106 can both be inapplicable on this family. Choose two additional large primes \(\ell_1,\ell_2\nmid6p_0\), with \(\ell_2\equiv1\bmod4\). In the preceding construction require \(r/s\equiv1+\ell_1\bmod\ell_1^2\); this gives \(v_{\ell_1}(S)=1\). At \(\ell_2\) choose a fourth root of unity of order four as the residue for \(r/s\). It is a simple root of \(Z^{2p_0}+1\) there, so choose any lift other than its unique root modulo \(\ell_2^2\). This gives \(v_{\ell_2}(D)=1\). The additional congruences are compatible with the two prime choices by CRT. Both reduced contact numerators now have a valuation two away from six. The Gaussian product and the two Tate signs still apply.
