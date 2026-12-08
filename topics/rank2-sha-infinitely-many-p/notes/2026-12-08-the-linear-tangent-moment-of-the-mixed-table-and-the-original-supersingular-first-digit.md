# The linear tangent moment of the mixed finite table recovers the original supersingular first digit

Let \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and use the original two degree-\(360\) rank-two sections \(s_A,s_B\) for \(E_{225},E_{-200}\), respectively. Write \(s_0\) for the common actual rank-zero reference in the [cyclotomic descent](2026-12-08-the-rational-quadratic-signed-coefficient-and-the-common-denominator-of-its-finite-real-traces.md). For either target put \(s=s_C,\ r_0=s_0(0)\), and use the Néron normalization of both sections. In particular \(s(0)=0\), both sections are even and invariant under the sixth roots, and \(r_0\) is a fixed nonzero algebraic unit away from fixed primes. Let \(J_C(n)=s^{(n)}(0)\) and \(J_0(n)=s_0^{(n)}(0)\).

Take a sufficiently large inert prime \(p\), \(e=p+1\). We use the [complete opposite primitive products](2026-12-08-the-denominator-free-opposite-wild-products-and-their-complete-weighted-special-unitary-neighbors.md) in an ordered pair. The first factor is always the target and the second is always the reference. At this order write
\[
 a_{C0}(\lambda,k)=\mathcal H_{C0}(V_{\lambda,k})\in K,\qquad
 \lambda\in{\cal I}=\{\lambda\in\mu_{p^2-1}:N\lambda=-1\},\quad k\in\mathbf F_p .
\]
These entries are values in one fixed finite list for each \(C\), including the common minus sign of the special-unitary Levi action. The set of labels varies with \(p\). The dimension of the fixed class table and a common integer clearing all its denominators are independent of \(p\). The coordinate \(k\) includes the original stabilizer character and additive orientation. We establish
\[
 \boxed{\quad \sum_{\lambda\in{\cal I}}\sum_{k\in\mathbf F_p}
              k\,a_{C0}(\lambda,k)
       =-e^2\kappa_p r_0\,\frac{J_C(e)}{e!}\pmod{\mathfrak p}.
       \quad}                                                        \tag{1}
\]
Residue equality is taken in the common local algebraic closure; \(\mathfrak p\) denotes reduction at the chosen place, with \(\kappa_p\ne0\) specified below. It is the same factor for both original targets with the same marking. Every interior Hermite coefficient is present on a single slope and is removed by the full sum in (1). In particular (1) applies to **all sufficiently large inert primes**, without choosing those split in the Gaussian field. Its left side is nonzero precisely when \(J_C(p+1)/p\) is a unit. This gives the [usual-primary finiteness test on the full inert progression](2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md) for the indicated curve. The test is sufficient for finiteness; finiteness need not give this unit.

## The original graph sums and the endpoint

Choose \(c\in\mathbf F_p^\times\), \(\epsilon\in\mu_p\) and a common Weyl labeling exactly as in (4)–(5) of the opposite products. In particular \(n=cN(x)\) and multiplication of the second label by its \(k\)-th norm-one principal lift produces \(\epsilon^{kn}\). For a fixed \(\lambda\) put
\[
 b_\lambda(n)=\sum_{cN(x)=n}\widehat s([x]/p)
                                      \widehat s_0(\lambda[x]/p).
\]
The reduced values here use the original rigidifier. From the normalized vacuum (coefficient \(p^{-1}\)) and the geometric sum \(\sum_{k=0}^{p-1}k\epsilon^{kn}=p/(\epsilon^n-1)\) we have
\[
 \sum_k a_{C0}(\lambda,k)=s(0)s_0(0)=0,\qquad
 \sum_{k=0}^{p-1} k\,a_{C0}(\lambda,k)
                  =\sum_{n\ne0}\frac{b_\lambda(n)}{\epsilon^n-1}.   \tag{2}
\]
Both equalities hold in characteristic zero. The excluded zero vector contributes zero because the first factor vanishes at the center. Thus independent changes of origins \(k\mapsto k+\beta(\lambda)\), for any choice at each line, have no effect modulo \(p\). This also applies after an arbitrary residual change of frame, since the transformed pairing is linear and the fiber mass vanishes separately for each line. The multiplicative scale induced by a residual frame change still matters.

Here are the integral details for a nonzero reference mass. On the supersingular formal group let \(t=-x/y\) be the parameter and \(w(t)=(p^2-1)^{-1}\sum_{u\in\mu_{p^2-1}}u^{-1}[u](t)\) its integral angular parameter. Then \(w([u]P)=u w(P)\) and \(z=w+O(w^{p^2})\) as a formal expansion in characteristic zero, where \(z\) is the Néron logarithm. One must not evaluate this truncated logarithm at a division point. As in the [opposite-graph formal calculation, (4)](2026-12-08-principal-changes-of-the-tangent-frame-and-all-complementary-hermite-coefficients-in-a-self-product.md), the integral germ at the origin reading the product is
\[
               G_{C0,\lambda}(t)=s(z(t))s_0(\bar\lambda z(t)).        \tag{3}
\]
Indeed let \(B=S_Z^{360}\) be the common rigidifier and \(s=B f,\ s_0=B f_0\). The two elliptic functions \(f,f_0\) are integral near the origin outside fixed primes since the fixed divisor of \(B\) avoids it. Choose global \(a_\nu\equiv1\) at the required old places tending to \(\bar\lambda\) at \(p\). The normalized multiplication functions \(B(a_\nu z)/B(z)^{N a_\nu}\) are integral germs with constant 1 on the good formal model. Since \(N a_\nu\to-1\), their limit is the germ with Lie expansion \(B(\bar\lambda z)B(z)\). Integrality gives uniform tails at a fixed division label. For \(a_\nu\equiv\bar\lambda\bmod p^2\) the two physical Weyl factors differ from this multiplication function by \(b(v)^{1+Na_\nu}\to1\) with the common marked principal unit \(b(v)\). Multiplication by \(f(P_v)f_0([\bar\lambda]P_v)\) gives exactly (3) on this graph. This proof never divides by the value of the target or of the reference on the orbit.

On expansion in \(w\), all coefficients of (3) are integral. Its degree \(e\) coefficient is the value at \(Y=\bar\lambda\) of
\[
  P_{C0}(Y)=\frac{J_C(e)}{e!} r_0
   +\sum_{\substack{6\le j\le e-6\\6\mid j}}
             \frac{J_C(e-j)}{(e-j)!}\frac{J_0(j)}{j!}\,Y^j .         \tag{4}
\]
Indeed \(e<p^2\), and the possible top term \(J_C(0)J_0(e)/e!\) is identically zero in characteristic zero. There is a direct integral argument that covers even the endpoint: the polynomial (4) has degree less than \(e\) in characteristic zero, and all its values at the coset of \(e\) Teichmüller points are integral coefficients of (3). Fourier inversion on this coset divides only by \(e\) and by Teichmüller units. Consequently **all coefficients in (4) are integral**. Since \(r_0\) is a unit, this proves integrality of \(J_C(e)/e!\) directly from the mixed graph germs. The expression does not presume \(J_0(e)/e!\) integral.

Averaging (3) at \(P_n\) over the \(e\) norm-one Teichmüller rotations kills every exponent not a multiple of \(e\); its constant term is zero. Consequently
\[
     b_\lambda(n)=e\,[w^e]G_{C0,\lambda}\,w(P_n)^e
                      +O\big(w(P_n)^{2e}\big).
\]
Every term of the error is integral before evaluation. The valuation of \(w(P_n)^e\) is \(1/(p-1)\), the same as that of \(\epsilon^n-1\). The residue of the quotient of these two is a common nonzero \(\kappa_p\): inertia on primitive division points runs through \(\mathbf F_{p^2}^\times\) and its action on \(\epsilon\) is the norm, with the same \(cN(x)\) stabilizer convention. Inertia fixes the residue of a unit. The choice of a norm-one rotation within a stratum does not change the numerator. Formula (2) now gives, on each graph,
\[
             m_1(\lambda):=\sum_k k\,a_{C0}(\lambda,k)
                       =-e\kappa_p P_{C0}(\bar\lambda)
                       \pmod{\mathfrak p}.                           \tag{5}
\]
Finally \(\mathcal I\) is a full coset of \(\mu_e\). The sum of \(\bar\lambda^j\) is zero for every \(0<j<e\). Summing (5) proves (1); it is here that ordering the two different physical rows keeps a genuine constant endpoint. For either self-product of two rank-two rows that endpoint is zero.

## A single rational weighted integer

Take the centered representative \(\tilde k\in[-(p-1)/2,(p-1)/2]\cap\mathbf Z\) and set \(M_{C,p}=\sum_{\lambda,k}\tilde k\,a_{C0}(\lambda,k)\). Complex conjugation on the complete two real rows carries the slope \(\lambda u_k\) to \(\bar\lambda u_{-k}\). The original sum over all first labels is unchanged by its corresponding conjugation or sign. Thus
\[
                       \overline{M_{C,p}}=-M_{C,p}.
\]
This step uses no exchange of the target and reference. Choose once an integer \(D_*\) clearing the fixed finite list. Then
\[
       L_{C,p}=D_*\,{\rm Tr}_{K/\mathbf Q}(\delta M_{C,p})\in\mathbf Z,\qquad
       L_{C,p}\equiv-2D_*\delta\, e^2\kappa_p r_0\,J_C(e)/e!
                             \pmod{\mathfrak p}.                     \tag{6}
\]
Thus the physical first test is equivalent to \(p\nmid L_{C,p}\) outside the fixed exclusions. The same \(D_*\) works for the two tables. In characteristic zero this weighted sum is bounded by a fixed constant times \(p^3\) using the fixed finite list and the centered weights. No lower bound modulo \(p\) follows from this size.

## The fixed Gaussian graph

On \(p\equiv5\bmod12\) let \(i\) be either fourth root of unity with \(i^2=-1\) in \(\mathbf Z_p\). This is itself a Teichmüller element with norm \(-1\) in \(K_p/\mathbf Q_p\). In the notation of the [one-Cartier formula](2026-12-08-one-cartier-image-of-a-weight-three-gaussian-form-at-the-original-supersingular-point.md), keep the unrotated reference \(g=f_0\). The holomorphic divided form \(K_{f,g}=(B_{e/2}(f,g)-\chi E_{p-1}B_1(f,g))/p\) is regular by the same Gaussian Fourier proof, and (1) there computes its restriction at the marked point with this original fixed low tame level. Its characteristic-zero CM value is
\[
        K_{f,g}(\omega_0)=
             -\,\frac{e!}{p\,l_C l_0 u^{e/2}}\,P_{C0}(i),
                       \qquad u=2\Im(\omega_0)\lambda_{\rm osc}^{\,2}. \tag{7}
\]
Here \(P_{C0}\) is its characteristic-zero polynomial in (4), and the old scales and oscillator coordinate are those of the degree-360 rows (both in one scalar-five chart). Indeed \(E_{p-1}(\omega_0)=0\), and (1) of the joint Gaussian bracket with the full covariant raises gives exactly the coefficient of \(z^e\) in \(s_C(iz)s_0(z)\). Since \(i^e=-1\) and the sections are even, this is \(-P_{C0}(i)\). The usual Néron weight factor \(k_0^{p+2}\) makes the non-factorial period here a unit by the shared weight-one reference and \(k_0^2/u\) calibrations. Thus this fixed-level Gaussian value tests **one** complete slope of (5), with all interior products present, while (1) uses all slopes to return precisely the original first digit. No varying old level is needed in the finite special-unitary table.

## The residual change of coordinates

On the residue conic write the physical tangent field as \(H(s)\partial_s\) in a rational projective coordinate. Then \(H\) is a binary quadratic with two conjugate nonsplit roots. The first moment on a fiber determines a tangent vector value \(m_1(s)H(s)\partial_s\); the vanishing of the fiber mass in (2) makes this independent of the tangent origin. The ambient induced module is the direct sum of these tangent lines on \(\mathbf P^1(\mathbf F_p)\). The global degree-two vector fields \(H^0(\mathbf P^1,T\mathbf P^1)\) embed by evaluation, as a three-dimensional subspace. The dual linear weights on the fibers have this space's dual as a quotient, so factoring the physical functional through that quotient would require the actual vector to belong to the evaluated subspace.

In the geometric slope coordinate \(\lambda\), \(H(s)\partial_s\) is a fixed nonzero multiple of \(\delta\lambda\partial_\lambda\). A regular vector field divided by this field has values of the form \(c_{-1}/\lambda+c_0+c_1\lambda\). The actual \(m_1(\lambda)\) is invariant under \(\lambda\mapsto u\lambda\) for every \(u\in\mu_6\), by the physical second slot or directly by (5). It follows that the actual tangent vector belongs to the evaluated three-dimensional space if and only if \(m_1(\lambda)\) is constant. As (4) has degree strictly less than \(e\), this is equivalent to vanishing of **every** interior coefficient in (4) modulo \(\mathfrak p\). Vanishing of the scalar (1) imposes precisely the constant coefficient; it does not impose the interior conditions. Likewise, at a different class of the definite quaternion quotient the unsummed vacuum has value \(\varphi_{C0}(g)\), which need not vanish. Formula (2) establishes its vanishing at the physical basepoint. A global weight-four Brandt quotient, or a proof that at least one of the two integers (6) avoids divisibility by \(p\) for infinitely many inert primes, would need more arithmetic input.
