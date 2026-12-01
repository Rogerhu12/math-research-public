# A sign-independent quadratic reconstruction from the two actual local test lines at 7

**已证明。** 在固定 \(K=\mathbf Q(\sqrt{-959})\) 的实际 \(p^a\) 次环类商中，设 \(W_\gamma\) 为目标属的完整一阶对数矩，\(s_p\) 为固定负扭点的对数估价。去掉至多 \(s_p\) 个本原角色层后，同一物理嵌入下的两个四元数读数与对偶读数的乘积之比，连同已知的参考属周期，可直接给出 \(p^{2e}W_\gamma^2\bmod p^a\)，其中 \(e\le s_p\) 是去掉的层数。全公式保留两个 32 标、全部 Hall 迹及每个本原角色的真实参考值。它无需为各个角色独立选择平方根。

Use the notation of the regular inert ring-prime construction and [the complete primitive Fourier periods](R1082-full-primitive-fourier-periods-and-the-original-regular-ring-moment.md). In particular \(p>137\), \(m=p^a\), \(F=\mathrm{Fr}_{\mathfrak p}\) generates the actual unramified local cyclic extension, \(\gamma=\chi_{137}\circ N_K\) and \(\gamma'=1\) on \(K\). The weight-two logarithms include the actual two signed 32-flags and the full class-group traces. Set \(A=\mathcal O_{L_p}\),
\[
 P(Z)=\sum_{j=0}^{m-1}\mathcal L(Y_{\gamma,j})Z^j\in A[Z],\qquad
 P(1)=0,\qquad W_\gamma=P'(1).
\]
The exponent representative here is \(0,\ldots,m-1\); its reduction gives the intrinsic first moment modulo \(m\). For \(\epsilon=\gamma,\gamma'\) write \(U_\epsilon(z)=\sum_j z^j\mathcal L(Y_{\epsilon,j})\). Thus \(U_\gamma(z)=P(z)\). The reference polynomial in the integral Frobenius normal basis has constant term at 1 of valuation \(s_p=v_p(\mathcal L(Y'_0))\). The normal-basis formula implies that the valuation of \(U_{\gamma'}(z)\) is the same at all primitive conjugates of any exact order \(p^i\). Let
\[
 \mathcal E=\{1\le i\le a:v_p(U_{\gamma'}(z))>s_p
                         \text{ for } \operatorname{ord}(z)=p^i\},\qquad
 e=|\mathcal E|,\qquad B(Z)=\prod_{i\in\mathcal E}\Phi_{p^i}(Z).
\]
A zero value has infinite valuation. The preceding Newton-polygon proof gives \(e\le s_p\). The polynomial \(B\) is integral, \(B(1)=p^e\), and vanishes on **all** the discarded characters. [Regular inert ring prime](R1082-a-regular-inert-ring-prime-with-prescribed-study-prime-frobenius.md)

Let \(Q(Z)\in A[Z]\) of degree \(<m\) be the reduction of \((BP)^2\) modulo \(Z^m-1\). Folding an exponent \(n\) into \([0,m-1]\) does not change \(\binom n2\bmod m\), since \(m\) is odd. It follows that
\[
 Q(1)=0,\qquad \frac{Q''(1)}2
   \equiv \frac{\big((BP)^2\big)''(1)}2
   =p^{2e}W_\gamma^2\pmod {p^a A}.
\]
For \(x^m=1,\ x\ne1\), twice differentiating the finite geometric sum before evaluation gives
\[
 \frac1m\sum_{j=0}^{m-1}\binom j2 x^j
   =K_m(x):=\frac{m-1}{2(x-1)}-\frac{x}{(x-1)^2}.
\]
Exact finite Fourier inversion, including \(Q(1)=0\), therefore gives
\[
 p^{2e}W_\gamma^2\equiv
 \sum_{\substack{z^m=1,\ z\ne1\\
                  \operatorname{ord}(z)\ne p^i,\ i\in\mathcal E}}
 K_m(z^{-1})\,B(z)^2 U_\gamma(z)^2
 \pmod {p^a}.
 \tag{1}
\]
Here and below the subscript on the sum means that no discarded order is included. Each summand before substitution is integral: \(P(1)=0\) gives the two factors of \(z-1\) needed by the term with a double pole. There is no net denominator \(p^a\).

Take the one weight \(\kappa_N=(p^2-1)p^{N-1}\) with \(N\ge\max(a+1,s_p+1)\). In each retained order, let \(C_z=\gamma\Lambda_{\kappa_N/2}z^d\), \(C'_z=\gamma'\Lambda_{\kappa_N/2}z^d\), with the genuine algebraic type and the common conventions of the original toric construction. Write \(A^+(C_z)\), \(A^+(C'_z)\) for the true **single positive orientation** original algebraic toric periods before differential rescaling. Set \(b_0=\omega/\widehat\omega\) for the base physical differential relative to the ordinary Igusa trivialization, and write \(c\) for the common fixed integral normalization of the original signed point. Write \(b_2=\pm5d(\mathfrak l_2)\in\mathbf Z/m\) in the actual translated \(W_{32}\) convention, consistently in both genera. Thus the complete signed weight-two logarithm at \(z\) is \(c(1+z^{b_2})\) times its positive-flag logarithm before clearing. Here both genera have value \(+1\) on \(\mathfrak l_2\). The plus-flag Coleman comparison gives the following version which does not require an exact signed high-weight formula:
\[
 U_\gamma(z)\equiv
 \frac{c\,b_0^{\kappa_N}(1+z^{b_2})}{p+z^{-2}}\; A^+(C_z)
 \pmod{p^N},
\]
and it gives the identical expression with \(C'_z\) on the other genus. In particular the actual \(A^+(C'_z)\) is nonzero on every retained order: the other displayed factors are units and the reference valuation there is at most \(s_p<N\). The sign of the Frobenius exponent can be reversed only simultaneously with the earlier Artin indexing.

Use the precise scalar/dual comparison on the definite algebra of discriminant \(7\), with the original conductor-\(\ell\) test at \(\ell\). For each retained \(z\) let \(\Phi_z,\widetilde\Phi_z\) be the two definite automorphic forms for the actual representation \(\tau_z=\mathrm{AI}_K(C_z\xi_K)\) and its dual. Let \(\jmath_7\) denote the adele which is the quaternion uniformizer at 7 and identity elsewhere. Since the reference period is nonzero, the exact paired identity gives
\[
 D_z=\frac{\Phi_z(1)\widetilde\Phi_z(1)}
           {\Phi_z(\jmath_7)\widetilde\Phi_z(\jmath_7)}
     =\frac{A^+(C_z)^2}{A^+(C'_z)^2}.
\]
Both factors on the definite side are taken in the chosen physical algebraic embedding, with common global scalars cancelling inside the ratio. The local mass at \(\ell\) on the original side includes \(1/(\ell+1)\), which cancels between the two genuine ring characters only in the paired identity. [Reciprocal comparison on the two definite tests](R1082-two-full-hilbert-genera-on-the-same-definite-gaussian-test.md)

The promised value from the physical paired products is consequently
\[
 \boxed{\quad
 p^{2e}W_\gamma^2\equiv
 \sum_{\substack{z^m=1,\ z\ne1\\
                  \operatorname{ord}(z)\notin\{p^i:i\in\mathcal E\}}}
 K_m(z^{-1})\,B(z)^2
 \left(\frac{c\,b_0^{\kappa_N}(1+z^{b_2})}
 {p+z^{-2}}\right)^2
 A^+(C'_z)^2\,D_z
 \pmod {p^a}.\quad}
 \tag{2}
\]
All reductions in (2) are taken after forming the displayed products in characteristic zero. If instead division is performed on numerical approximations to the original squares, a reference of valuation \(d\le s_p\) has denominator square of valuation \(2d\). Recovering the integral product by division with the denominator known exactly may cost up to \(2s_p\) additional digits of the numerator. If the denominator itself is approximated, control its relative precision too: for \(A^2/B^2\), errors have lower bounds \(v(\Delta A^2)-2d\) and \(v(\Delta B^2)+2v(A)-4d\), respectively, assuming \(v(\Delta B^2)>2d\). The primitive Gaussian identity computes the exact cross-product and avoids introducing that numerical operation. The absolute valuations of raw definite test vectors also depend on their common scaling, so the bound on the normalized reference cannot be applied separately to unnormalized definite evaluations. In particular one does not reduce a nonunit denominator of \(D_z\) before multiplying it by the reference square. By the exact paired identity this product is the integral original square up to the stated common unit. Replacing \(U_\gamma(z)^2\) by its high-weight approximation loses at most \(2/(p-1)\) in valuation, since \(v_p K_m(z^{-1})\ge-2/(p-1)\) and all approximation inputs are integral. The chosen \(N\) gives the required precision. Each retained conjugacy orbit may be evaluated as one actual trace of the entire integrand. Its embedding set is the \(p\)-power roots in this field; it is not a product over unrelated primes above \(p\).

If the right side of (2) is nonzero, then \(W_\gamma\ne0\bmod p^a\); the regular ring-prime criterion implies that the original usual \(\Sha(E_{137}/\mathbf Q)[p^\infty]\) is finite. More explicitly, if \(b=v_p(W_\gamma)<\infty\), this test detects it precisely when \(2(b+e)<a\). Squaring can lose information on classes of small order at the chosen depth. The loss from eliminating unbounded or zero reference values is at most \(2s_p\), independent of \(a,\ell\). This proves that the actual two definite paired test values, taken across complete primitive orbits, can read this quadratic expression without resolving any choice of sign between different characters. An arithmetic nonvanishing of its right side for infinitely many research primes remains open.
