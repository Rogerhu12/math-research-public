# Integer norms of the native primitive central products

Take either original \(d\), a sufficiently large split study prime \(p=\pi\bar\pi\), and the native product-pushed series \(F\in W[[T]]\) of R32, with \(W=W(\overline{\mathbf F}_p)\) at \((\pi)\). For a primitive principal character \(\chi\) of conductor \(p^j\) (\(j\ge2\)) put \(n=j-1\), \(e=\varphi(p^n)/2\), and
\[
 J(\chi)=\frac{L(1,\bar\psi_d\bar\chi_{\rm ac})}{\Omega_d},\qquad
 Z_j(\chi)=16B_d^2p^j J(\chi)J(\chi^{-1}),\qquad
 N_{j,d,p}=N_{\mathbf Q(\mu_{p^n})^+/\mathbf Q}\bigl(Z_j(\chi)\bigr).
\]
Here \(B_d>0\) is the fixed denominator for the actual circulants. \(N_{j,d,p}\) is an ordinary nonnegative integer, independent of the primitive character chosen. Whenever it is nonzero, it satisfies
\[
       N_{j,d,p}/p^{v_p(N_{j,d,p})}\equiv1\pmod {p^n}.               \tag{1}
\]
For every fixed \(d,p\), let \(\lambda_{d,p}\) be the Weierstrass degree of the full original series in the anticyclotomic regulator comparison; its \(\mu\)-invariant there is zero. If \(\varphi(p^n)>\lambda_{d,p}\), then
\[
         N_{j,d,p}\equiv p^{\lambda_{d,p}}\pmod{p^{n+\lambda_{d,p}}},
         \qquad v_p(N_{j,d,p})=\lambda_{d,p}.                          \tag{2}
\]
In particular the limit of these actual rational integers as \(j\to\infty\) in \(\mathbf Z_p\) is the ordinary power \(p^{\lambda_{d,p}}\). For the first wild conductor \(p^2\), \(p\ge11\), interpreting \(v_p(0)=+\infty\), one already has
\[
             v_p(N_{2,d,p})\le3\quad\Longleftrightarrow\quad
             \lambda_{d,p}\le3.                                       \tag{3}
\]
Each side suffices for usual finiteness by the full cohomological order bound. More precisely, [421b R62 (5) and (3)](../../Astra-TwoSha-421b40c0-20261203/results/R62-the-first-ordinary-theta-digit-and-a-local-quadratic-robert-kummer-product.md), applied via the exact integral R32 comparison, already show that \(\lambda(F)\) is even and that \(\lambda(F)\le3\) implies \(\lambda(F)=2\) and the entire usual \(p\)-primary group is zero. Those facts are prior results, not new assertions of the norm construction. The value of a nonzero norm's higher \(p\)-adic digits in (1) does not decide whether its initial \(p\)-valuation is at most three.

### The native integral norm factor

Let \(\gamma=1+T\), \(\iota(\gamma)=\gamma^{-1}\), and \(C=F\,\iota F\). The Galois calculation for the actual table gives \(\sigma F=\gamma^a F\) for arithmetic Frobenius \(\sigma\) on \(W\), with \(a\in\mathbf Z_p\): lift \(\sigma\) to local Galois at \(\pi\), and use \(a=-2\ell(v)\) for its étale multiplier \(v\). The same \(a\) works at all levels because the generating frames are compatible. In particular \(C\in\mathbf Z_p[[T]]\).

There is an integral unit \(V\in1+TW[[T]]\) with \(\sigma V=\gamma^aV\) and \(V\iota V=1\). First write \(V_0=\sum b_iT^i\), \(b_0=1\), and solve recursively
\[
      \sigma b_i-b_i=\sum_{k=1}^i {a\choose k}b_{i-k}.
\]
Indeed \(\sigma-1:W\to W\) is onto: modulo \(p\) the equation is \(x^p-x=y\), solvable over \(\overline{\mathbf F}_p\). Given a solution modulo \(p^r\), the correction divided by \(p^r\) solves an equation of the very same form over the residue field. Completeness gives the desired lift. Now \(V_0\iota V_0\) is fixed by both \(\sigma\) and \(\iota\), with constant 1. Its coefficients are in \(W^\sigma=\mathbf Z_p\); the latter equality follows by reduction modulo \(p\) and successive lifting of the fixed digits in \(\mathbf F_p\). There is a unique square root of \(V_0\iota V_0\) in \(1+T\mathbf Z_p[[T]]\) since \(2\) is a unit. Uniqueness makes the root \(\iota\)-invariant. Dividing \(V_0\) by this root gives \(V\). Consequently \(D=F/V\) is in \(\mathbf Z_p[[T]]\) and satisfies
\[
                         C=D\,\iota D.
\]
The unit \(V\) and the integral factor \(D\) need not be canonical; \(C\) is the original fixed autocorrelation. In particular \(D\) and \(F\) have the same Weierstrass invariants and order of vanishing.

There is also one fixed integral series in the real local coordinate \(U=\gamma+\gamma^{-1}-2=T^2/(1+T)\) representing \(C\). Indeed \(t=(\gamma-\gamma^{-1})/2\) is an integral uniformizing coordinate, \(\iota(t)=-t\), and \(t^2=U(1+U/4)\). It follows that \(\mathbf Z_p[[T]]^\iota=\mathbf Z_p[[U]]\). This series belongs to \(U^2\mathbf Z_p[[U]]\) in general and to \(U^4\mathbf Z_p[[U]]\) if the original usual primary group is infinite. At a primitive parameter \(\zeta\in\mu_{p^n}\) it gives exactly \(B_d^{-2}\bar\pi^{-2j}Z_j(\chi)\), with \(U=\zeta+\zeta^{-1}-2\).

### The global integer and the full local norm

The original circulant formula identifies \(Z_j(\chi)\) with a primitive eigenvalue of \(B_d^2\bar\pi^{2j}C_j\). The block is Galois equivariant over \(\mathbf Q\): the autocorrelation is over \(\mathbf Q(i)\) by the Galois translation and the normalized block is real, and the primitive projector is defined over \(\mathbf Q\). Its spectrum is invariant under inversion. Thus \(Z_j(\chi)\in\mathbf Q(\mu_{p^n})^+\), and all its conjugates are precisely its values at primitive characters modulo inversion. The fixed \(B_d\) clears the old vertical denominators away from \(p\), including the finitely many potentially good primes by good reduction over a fixed extension as in the original circulant proof. At \(p\) the valuation of this eigenvalue is nonnegative because it is \((B_d\bar\pi^j)^2F(\zeta-1)F(\zeta^{-1}-1)\), evaluated integrally at the chosen place. There is a unique prime at \(p\) in the real cyclotomic field. The eigenvalue is thus an algebraic integer at every prime. Its real conjugates are nonnegative by the primitive central-product formula. This proves the asserted global integrality and sign.

Put \(H=\mathbf Q_p(\mu_{p^n})\), \(H^+=\mathbf Q_p(\zeta+\zeta^{-1})\). The full cyclotomic field and its real subfield are totally ramified over \(p\); their local degrees \(\varphi(p^n)\) and \(e\) are their global degrees. Therefore, using the factor \(D\) over \(\mathbf Z_p\),
\[
 N_{j,d,p}
    =(B_d\bar\pi^j)^{2e}
             N_{H/\mathbf Q_p}\bigl(D(\zeta-1)\bigr).                \tag{4}
\]
This uses \(N_{H/H^+}D(\zeta-1)=C(\zeta-1)\); complex inverse on roots acts as the nontrivial local involution because the coefficients of \(D\) have descended. The leading scalar is a \(\varphi(p^n)\)-th power of a \(p\)-adic unit, hence belongs to \(1+p^n\mathbf Z_p\).

For completeness the full local norm group here is \(p^{\mathbf Z}(1+p^n\mathbf Z_p)\). It has an elementary verification. Approximate a local integer of \(H\) by \(y\in\mathbf Z[\zeta]\) arbitrarily closely. For nonzero inputs the valuations and the unit parts of their norms modulo \(p^n\) eventually agree, by continuity and discreteness of the valuation. Every prime \(q\ne p\) has residue degree \(\operatorname{ord}_{p^n}(q)\) in the global cyclotomic field, by Frobenius action on the primitive roots modulo \(q\). Hence \(q\) has exponent divisible by this degree in the positive integer \(|N_{\mathbf Q(\zeta)/\mathbf Q}(y)|\). The absolute sign agrees with the norm itself by conjugate pairing. The prime-to-\(p\) part of the norm is consequently \(1\bmod p^n\). The same necessary condition follows for local fractions. Conversely, \(N(1-\zeta)=p\), and norms of base principal units include \((1+p\mathbf Z_p)^{\varphi(p^n)}=1+p^n\mathbf Z_p\), by the odd-\(p\) logarithm. This proves the group assertion and (1) from (4).

For \(\varphi(p^n)>\lambda_{d,p}\), the distinguished term of \(D\) gives \(v_p(D(\zeta-1))=\lambda_{d,p}/\varphi(p^n)\). Multiplying by the degree gives (2). Finally, if \(\lambda_{d,p}\ge4\) all coefficients \(D_i\) for \(0\le i\le3\) are in \(p\mathbf Z_p\). At \(j=2\), \(\varphi(p)=p-1>4\), so every term at \(\zeta-1\) has valuation at least \(4/(p-1)\). Formula (4) gives \(v_p(N_{2,d,p})\ge4\), including a zero value. For \(\lambda_{d,p}\le3\) apply (2) directly. This proves (3).