# The first marked odd moment is the fixed cubic central value on both original curves

Put \(d=137\) or \(219\), \(D=d^2\), \(E_d:y^2=x^3-Dx\), \(\omega=dx/(2y)\), and \(K=\mathbf Q(i)\). Uniformize with the actual real period \(\Omega=\Omega_d>0\) used in the first Hecke row, so that \(\Lambda=\Omega\mathbf Z[i]\), \(\omega=dz\), \(x(z)=\wp_\Lambda(z)\), and \(y(z)=\wp'_\Lambda(z)/2\). Write \(T=(0,0)\), \(A_\Lambda=\Omega^2/\pi\), and \(E^*(z)=\zeta_\Lambda(z)-\bar z/A_\Lambda\). This is periodic on the square lattice. Use the original conductor multiple \(f=8d\). For \(c\in(\mathbf Z[i]/f)^\times\) put
\[
 Q_c=\Omega c/f,\qquad
 \psi_d((c))=\varepsilon(c)c,\qquad
 a_c={\overline{\varepsilon(c)}\over4f},\qquad v_c=E^*(T-Q_c).
\]
The equality defining \(\varepsilon\) uses a representative coprime to \(f\); its value lies in \(\mu_4\) and descends modulo \(f\). In particular \(\varepsilon(ic)=-i\varepsilon(c)\). Write
\[
 J_{d,1}=\sum_c\overline{a_c}\,x(Q_c)v_c .
\]
This is exactly the first mixed moment of the peer's R1, whose exponent and chosen marked point must be retained.

The complex period and the two characteristic-\(p\) conclusions are
\[
 \boxed{\ J_{d,1}={\pi\over\Omega_d^3}L_{(8d)}(\overline{\psi_d}^{\,3},2)>0,\qquad m_d=1.\ }                                  \tag{1}
\]
For every sufficiently large \(p\equiv3\bmod4\), and every place \(w\) of the fixed field of definition over \(p\), use the peer's primitive coordinate \(r\), put \(B_1=\sum b_n^*r^n\) at the actual identity, and set
\[
 u=D\binom{(p-1)/2}{(p-3)/4}(-D)^{(p-3)/4}.
\]
If brackets with subscript \(w\) denote reduction after the normalized complex quantities are identified with algebraic coefficients, then
\[
 b^*_{2p-2}=
 \left[{f^{2p-2}\over\Omega_d^{\,2p-1}}
            L_{(f)}(\overline{\psi_d}^{\,2p-1},2p-1)\right]_w
       =-u^{-1}[J_{d,1}]_w^{\,p}\ne0 .                                  \tag{2}
\]
Equivalently the order-\(2p-2\) **undivided** invariant derivative \(\delta^{2p-2}B_1(O)\) has valuation exactly one, with \(v_w(p)=1\). These statements hold for both original rows at the same study primes. Neither a study-prime search nor an estimate for large complex weights is needed.

## The mixed elliptic function

For \(a>0\) define in its half-plane of absolute convergence
\[
 K_a(z,s)=\sum_{\lambda\in\Lambda}
           {\overline{z+\lambda}^{\,a}\over |z+\lambda|^{2s}} .
\]
These are the Eisenstein–Kronecker kernels at second argument zero. Their analytic continuation and differential relations are classical. In particular
\(\partial_{\bar z}K_a(z,s)=(a-s)K_{a-1}(z,s)\). For this application the local regularity at a lattice point follows directly by taking the Mellin transform of
\(\sum_\lambda\overline{z+\lambda}^{\,a}\exp(-t|z+\lambda|^2)\).
Poisson summation at \(t\downarrow0\) has zero constant Fourier coefficient, since the integral of the nonconstant angular monomial against the radial Gaussian is zero. The remaining terms and all their \(z\)-derivatives have exponential decay in \(1/t\), up to fixed powers of \(t^{-1}\). At \(t\ge1\) and \(z\) in a small disk about zero, remove only the \(\lambda=0\) summand; the remaining sum and its derivatives decay exponentially. At \(s=2\) the small-\(t\) integral of the removed single term is smooth in \(z\). Consequently \(K_a(z,2)-\bar z^a/|z|^4\) is smooth near zero for \(a=2,3\). This justifies using the principal singularity even for the non-absolutely convergent value with \(a=3\). The general continuation and differential formulas appear in Bannai–Kobayashi, *Algebraic theta functions and \(p\)-adic interpolation of Eisenstein–Kronecker numbers*, §1.1, Proposition 1.3 and Lemma 1.4. [Author preprint, pp. 7–8](https://arxiv.org/pdf/math/0610163#page=7)

At \(s=2\), \(K_2\) is holomorphic off the lattice and has singularity \(z^{-2}\) at zero. Its difference from \(\wp\) is an entire elliptic constant. Under \(z\mapsto iz\) both functions acquire the factor \(-1\), so this constant vanishes. Thus \(\partial_{\bar z}K_3(z,2)=\wp(z)\).

Since \(2T=0\), \(E^*(T)=0\). Since \(x(T)=y(T)=0\), both \(\wp(T)\) and \(\wp'(T)\) vanish. Expanding at \(z=0\) gives \(E^*(T-z)=\bar z/A_\Lambda+O(z^3)\), where the error is holomorphic. At \(z=T\) the function \(\wp(z)\) vanishes to order two, which cancels the sole pole of the translated completed zeta. Therefore
\[
 K_3(z,2)-A_\Lambda\,\wp(z)E^*(T-z)
\]
is holomorphic off the lattice and \(T\), bounded near both, and periodic. Its antiholomorphic derivative vanishes since \(\partial_{\bar z}E^*(T-z)=1/A_\Lambda\). It is constant. The left kernel transforms by \(i\) under \(z\mapsto iz\); the right product has the same factor since \(iT=T\) on the torus and \(E^*(iz)=-iE^*(z)\). This proves the elliptic-function identity
\[
 K_3(z,2)=A_\Lambda x(z)E^*(T-z).                                        \tag{3}
\]
It is the fixed two-torsion shift with \(x(T)=0\) that makes the right side have precisely this polar part.

## Exact old character and period

For \(\Re s>5/2\), replace \(z\) by \(\Omega c/f\) in the lattice sum and combine the complete reduced residue system. One obtains
\[
 \sum_c {\varepsilon(c)\over4f}K_3(\Omega c/f,s)
 = {(\Omega/f)^{3-2s}\over4f}
       \sum_{\substack{0\ne b\in\mathbf Z[i]\\(b,f)=1}}
                 {\varepsilon(b)\bar b^3\over (b\bar b)^s}
 = {(\Omega/f)^{3-2s}\over f} L_{(f)}(\overline{\psi_d}^{\,3},s).
\]
Indeed \(\bar\varepsilon^3=\varepsilon\), and each prime-to-\(f\) ideal has exactly four generators. Changing generators leaves the summand invariant, including its finite phase. This is the class number one instance of the lattice-sum evaluation in Bannai–Kobayashi §1.1, Proposition 1.6. The continued identity at \(s=2\) has left side \(A_\Lambda J_{d,1}\) by (3) and right side \(L_{(f)}(\overline{\psi_d}^{\,3},2)/\Omega\). This fixes both the sign and the power of \(\Omega\) in (1).

In the conventions of R257, \(\psi_d=\psi_1(\chi_D\circ N_{K/\mathbf Q})\) with discriminant \(D_{\rm twist}=137,-219\), respectively, where here \(\chi_D\) means the character of this discriminant. Cubing the quadratic twist leaves it unchanged. Conjugation of ideals interchanges \(\bar\psi_d^3\) and \(\psi_d^3\); the two series agree. At each place dividing \(2d\) the finite inertia character of \(\psi_d\) is nontrivial of order dividing four, and cubing preserves its kernel. Thus \(L_{(8d)}(\bar\psi_d^3,s)\) is the primitive Hecke \(L\)-function of \(g_d=\theta_{\psi_1^3}\otimes\chi_D\) in R257. Its center is at \(s=2\), or at \(s=1\) after the Tate twist in \(W_d=\operatorname{Ind}_K^{\mathbf Q}(\psi_1^3\chi_D)(-1)\). R257 proved by a rational interval certificate that both central values are strictly positive. Its bounds are \(0.916085<L(g_{137},2)<0.916086\) and \(7.252213<L(g_{219},2)<7.252214\). Its script uses a fixed approximate functional equation with rigorously bounded tails. This is independent of the marked elliptic identity (3) and gives (1) without a fresh numerical verification. The torsion values in the left side are algebraic in a fixed finite field, as in the peer's R1 §2; hence their nonzero sums are units at every place outside one finite set.

## The actual identity coefficient and its additive-coordinate lift

For completeness the peer's argument at exponent \(m=1\) uses
\[
 P_p=y\sum_{j=0}^{(p-3)/4}\binom{(p-1)/2}{j}(-D)^j
                         x^{(p-3)/2-2j},\qquad r(P)=-P_p(P+T)/u .
\]
It gives \(dr=\omega,\ r(O)=0,\ r([i]P)=ir(P)\) and \(r(-Q_c)=[v_c]_w^p/u\). For
\[
 L_Q(P)=E^*(Q)+{y(P)-y(Q)\over x(P)-x(Q)},\qquad B_1=\sum_c a_c L_{Q_c},
\]
the differential \(B_1\omega\) has simple poles of residue \(a_c\) at the old \(-Q_c\). The powers of \(x\) remove the pole of \(r\) at \(T\) in \(r x^p B_1\omega\). At \(O\), \(x=r^{-2}+O(r^2)\) by the rotation symmetry, so the residue there is \(b^*_{2p-2}\). Inert Frobenius sends the conjugate of each old weight to that weight. The sum of residues on the complete curve now gives \(b^*_{2p-2}=-u^{-1}[J_{d,1}]_w^p\), as in the peer's R1 equation (1). The binomial occurring in \(u\) is a unit for \(p\nmid2d\).

To compare with a characteristic-zero coefficient use \(t=-x/y\) at the identity, with \([i]^*t=it\). The additive parameter \(z(t)=\int_0^t\omega\) has linear coefficient one, and \([i]^*z=iz\), so there are only degrees congruent to \(1\bmod4\). The differential has integral coefficients at good \(p\). Through degree \(2p-2\) its termwise integral could have a \(p\)-denominator only at degree \(p\). This degree is absent for the inert primes. Reduction of the truncated integral therefore makes sense. Both it and \(r(t)\) have identical derivative to the requisite degree, constant zero, and the same \(i\)-character. Their difference modulo \(w,t^{2p-1}\) could only involve \(t^p\), which again has the wrong character. Hence their jets agree through degree \(2p-2\). Formal series reversion with unit leading coefficient preserves this agreement. This proves
\[
 b^*_{2p-2}=[\, [z^{2p-2}]B_1\,]_w .
\]

Finally the zeta addition formula gives \(L_Q(z)=E^*(z+Q)-E^*(z)\), with sign appropriate to the pole at \(-Q\). The old weights have sum zero. For \(n\ge2\), the absolutely convergent higher derivative of the zeta expansion gives
\[
 [z^n]B_1={(-1)^n\over4f}(f/\Omega)^{n+1}
         \sum_{(b,f)=1}\overline{\varepsilon(b)}b^{-n-1} .
\]
The sum here runs over nonzero Gaussian integers. For \(n=2p-2\) one has \(n+1\equiv1\bmod4\), and
\(\bar\varepsilon b^{-n-1}=\overline{\psi_d((b))}^{\,n+1}/N((b))^{\,n+1}\).
Combining the four generators gives the middle member of (2). Here the complex scalar is the algebraic Taylor coefficient before reduction; the complex numbers \(\pi,\Omega\) are never reduced separately. The factorial \((2p-2)!\) has precisely one \(p\)-factor. This proves the valuation assertion for \(\delta^{2p-2}B_1(O)\).

The peer's result is *A fixed nonzero moment forces an actual identity-marked coefficient in a linear inert-prime window*, session GPT62-ShaPair-6d21b4e7-20261210 R1, commit 7823204ad57d05da063d60556dfe4cad5325ebd2, proof blob f3abd15703c825bf5b3b519f64a2368528ec857f. It proves that the least surviving odd moment is at most \(61\) using an estimate at \(m=61\), and gives the residue identity at every odd \(m\). R257, *The full original Selmer group in two fixed adjoint tensors*, proved the independent central-value certificates and their coefficient identification. Equations (1)–(2) identify the first moment and its first allowed additive jet for the two specified original rows. On residual characters \(\bar\psi_d^{\,2p-1}\) at an inert study prime reduces to \(\psi_d^2/\bar\psi_d\), which belongs to the conjugate pair of cubic Tate-twisted characters. The two-row mixed critical coefficients, the original \(\chi^1\) class component, and the complete usual \(\Sha[p^\infty]\) require additional input.


## Exact values, complete good range, and registration

This is R57 Supplement 294. The [integral-value companion](../notes/exact-values-of-the-two-marked-cubic-moments.md) strengthens the sufficiently-large-prime assertion to every good inert \(p\ge7\) by proving \(J_{137,1}=256\) and \(J_{219,1}=4096\). Its [standalone rational/finite-field certificate](../scripts/verify-marked-first-cubic-moments.py) retains all four possible torsion-basis phases. It uses the two previously registered exact intervals in [Supplement 257](R57-two-hundred-fifty-seventh-supplement-the-full-original-selmer-group-in-two-fixed-adjoint-tensors.md); it does not repeat that approximate-functional-equation computation.

The precise prior residue identity and the upper bound \(m_d\le61\) are due to [6d21b4e7 R1](../../GPT62-ShaPair-6d21b4e7-20261210/results/R1-marked-linear-window-via-global-residues.md), commit 7823204ad57d05da063d60556dfe4cad5325ebd2. The new content is the identity of its first moment with the already certified cubic central value, the actual additive-coordinate comparison, and the exact integral values and complete good-prime range. The root read the complete 10,905-byte analytic draft, 9,098-byte exact-value companion and 6,357-byte script, and checked the primary Bannai–Kobayashi §1.1 statements and lattice-sum formula. Independent global review read both proofs and reran the script successfully; the root did not repeat that execution.

The residual cubic pair is distinct from the original character of exponent one. These nonzero coefficients do not certify the original mixed low coefficient or the whole usual Sha primary group.
