# The original conductor-800 Mellin series has Iwasawa mu zero on every admissible tame branch

Fix either original numerator \(F=F_d:C\to A\) with its based primitive \(J\), the square \(O\), and the original normalized coordinate \(X_b\). The actual maps, ordinary coordinate and compact marking phases are those of [R1113](R1113-the-fixed-gaussian-double-primitive-is-integral-on-the-entire-ordinary-disc.md). For all sufficiently large split ordinary \(p\), and every \(a\in\{0,\ldots,p-2\}\) divisible by four,
\[
                  H_{J,a}(T)\notin pW[[T]],
\]
where \(W\) is the unramified coefficient ring of the ordinary Serre–Tate chart. In particular the usual Iwasawa \(\mu\)-invariant is zero. The assertion uses the fixed algebraic modular differential of the actual numerator. It is invariant under multiplying the quasi-map by a fixed nonzero scalar after the corresponding finite exclusions.

For precision, with q centered at 1, X_b=C_v log(q), C_v a unit, write μ for the bounded measure whose Amice transform is D_qJ. Set λ_p(x)=log_p(x)/log_p(1+p), and let ω denote the Teichmüller character. The original series is
\[
 H_{J,a}(T)=\int_{\mathbf Z_p^\times}\omega(x)^a x^{-1}(1+T)^{\lambda_p(x)}\,d\mu(x).
\]
No derivative or evaluation has been changed.

## Algebraic Igusa input and the rational stabilizer

Let \(q\) denote the ordinary Serre–Tate parameter, \(D_q=q\partial_q\) and \(f=D_qJ\). Its reduction \(\bar f\) is the expansion of a regular germ on the *algebraic* Igusa tower in characteristic \(p\). Indeed \(dJ=F^*\omega_A\) is an algebraic modular differential on the fixed connected curve. The Kodaira–Spencer isomorphism identifies it on the noncuspidal ordinary locus with a weight-two modular form. The ordinary Igusa structure trivializes the invariant differential by the canonical multiplicative differential; after reduction this trivialization is algebraic (its Lie effect already depends only on the level-\(p\) multiplicative embedding). In this trivialization the function representing \(dJ\) is \(D_qJ\) up to a fixed nonzero constant depending on the choice of the two Igusa bases. Equivalently take an algebraic local parameter \(z\) of the fine modular curve. Then
\[
  f=(F^*\omega_A/dz)\,D_q z.
\]
The factor on the left of the product is algebraic and regular there. The canonical algebraic Igusa derivative on weight-zero germs is, in the Serre–Tate coordinate, a unit constant multiple of \(q\partial_q\). These are the Kodaira–Spencer and differential-operator identifications in Hida (3.20) and (4.5), particularly the normalization discussion directly after (4.5), with \(F_{\rm totally\ real}=\mathbf Q\). Thus for the mod-\(p\) argument the input is an element of \(\mathcal O_{\rm Ig,x/\bar{\mathbf F}_p}\), up to a scalar of the residue field, rather than a general formal function. [Hida, *The Iwasawa \(\mu\)-invariant of \(p\)-adic Hecke \(L\)-functions*, Ann. Math. 172 (2010), pp. 79–80, 103–107](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p02-p.pdf).

This element is nonconstant for every sufficiently large \(p\). Let \(m_0\) be the fixed first index with \(j_{m_0}=[X_b^{m_0}]J\ne0\). The fixed fourth-root symmetry and centering give \(m_0\ge4\). The first term of \(f(q)\), in \(s=q-1\), is \(m_0 C_v^{m_0}j_{m_0}s^{m_0-1}\), where \(X_b=C_v\log q\) and \(C_v\in W^\times\). Its coefficient is a unit after the finitely many primes of the fixed integer \(m_0\) and the fixed nonzero algebraic number \(j_{m_0}\) have been excluded.

Put \(M=p-1\). Hida's Theorem 3.20 states that the images of the algebraic Igusa stalk under the respective \(q\mapsto q^{u_i}\), \(u_i\in\mathcal T(\mathbf Z_p)\), have injective tensor product over \(\bar{\mathbf F}_p\) if the \(u_i\) are pairwise distinct modulo \(\mathcal T(\mathbf Z_{(p)})\). Here the point is the ordinary CM point on the prime-to-\(p\) fine-level tower with a fixed Igusa marking. In this split Gaussian case \(\mathcal T(\mathbf Z_p)=\mathbf Z_p^\times\), and the rational stabilizer acts by \(q\mapsto q^{\alpha/\bar\alpha}\) for \(p\)-unit Gaussian \(\alpha\in\mathbf Q(i)^\times\), under the selected split embedding; this is (3.18) in Hida. Among \(\mu_M\) at most \(\mu_4\) belongs to this stabilizer, since a root of unity in \(\mathbf Q(i)\) has order dividing four. Hence representatives \(u_i\) of \(\mu_M/\mu_4\) meet the theorem's pairwise hypothesis, irrespective of their reductions being ordinary rational residues. Since \(\bar f\) is nonconstant in each stalk, the elements \(\bar f(q^{u_i})\) are linearly independent over \(\bar{\mathbf F}_p\). Explicitly in the tensor product the elements with \(\bar f\) in one factor and \(1\) elsewhere are linearly independent since \(\bar f,1\) are; the theorem injects the tensor product into the formal local ring. [Hida, same paper, pp. 72–75 and 98–99, Theorem 3.20](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p02-p.pdf).

For \(4\mid a\), the reduction of the **original** angular sum
\[
 f_a(q)=M^{-1}\sum_{\zeta\in\mu_M}\zeta^{1-a} f(q^\zeta)
\]
is therefore nonzero. Indeed \(J(q^i)=J(q)\) gives \(f(q^i)=i^{-1}f(q)\), so the four terms in each fourth-root coset coincide after applying their respective coefficients. Each factor \(4M^{-1}u_i^{1-a}\) is nonzero modulo \(p\).

## From the characteristic-p sum to the branch measure

Let \(\mu=\mu_{D_qJ}\) and \(P_a\mu=M^{-1}\sum_\zeta\zeta^{1-a}[\zeta]_*\mu\), so the Amice transform of \(P_a\mu\) is \(f_a\). Write \(\mu_k=[p^{-k}]_*(\mu|_{p^k\mathbf Z_p^\times})\). To check the exact branch, on a clopen set \(B\subset1+p\mathbf Z_p\) one has
\[
 M(P_a\mu_0)(B)=\sum_{\eta\in\mu_M}\eta^{a-1}\mu_0(\eta B).
\]
In \(H_{J,a}\) one integrates \(\omega(x)^a x^{-1}(1+T)^{\lambda_p(x)}\) against \(\mu_0\). On \(x=\eta y\) this multiplier is \(\eta^{a-1} y^{-1}(1+T)^{\lambda_p(y)}\). The logarithmic coordinate \(y\mapsto\lambda_p(y)\) is a homeomorphism \(1+p\mathbf Z_p\to\mathbf Z_p\), and multiplication of a measure by the continuous unit \(y^{-1}\) is invertible integrally. The integral Amice isometry for bounded measures now gives
\[
 H_{J,a}\in pW[[T]]\quad\Longleftrightarrow\quad
    (P_a\mu_0)|_{1+p\mathbf Z_p}\in p\,\mathrm{Meas}.
\]
By tame equivariance the latter holds exactly when \(P_a\mu_0\) is divisible by \(p\) on all of \(\mathbf Z_p^\times\).

The actual based split Hecke relation, with the two compact phases on general markings, gives the following original recurrence from R1113:
\[
 \mu_{k+1}=(\eta_eu)^{-1}[u^{-1}]_*\bigl(a_p(A)\mu_k-\eta_c r[u^{-1}]_*\mu_{k-1}\bigr),\qquad \mu_{-1}=0,
\]
where u=bar(π)² is a unit, r=p/u, and the two actual compact phases η_c,η_e are units.  The projector commutes with the unit pushforwards. All scalar coefficients in that recurrence are integral (the denominator \(\eta_e u\) is a unit). Thus if \(P_a\mu_0\) were divisible by \(p\), the same would hold for \(P_a\mu_k\) on each annulus. Moreover \(\mu(\mathbf Z_p)=f(1)=0\), so \((P_a\mu)(\mathbf Z_p)=0\). Every clopen subset avoiding \(0\) is a finite union of clopen subsets of annuli; for a clopen subset containing \(0\) use instead its complement and the total mass. Hence \(P_a\mu\) would be divisible by \(p\) as an entire bounded measure. Its Amice transform \(f_a\) would reduce to zero, contrary to Hida independence. This proves the assertion.

If \(\lambda_{p,a}\) is the least index with a unit coefficient, at every root \(\xi\) of exact order \(p^h\) with \(\phi(p^h)>\lambda_{p,a}\) one has exactly
\[
             v_p H_{J,a}(\xi-1)=\lambda_{p,a}/\phi(p^h).
\]
Indeed the term at index \(\lambda_{p,a}\) has strictly lower valuation than all earlier terms of valuation at least \(1\) and all later terms, as \(v_p(\xi-1)=1/\phi(p^h)\). If \(H_{J,0}'(0)=0\), the result implies \(2\le\lambda_{p,0}<\infty\), but places no uniform upper bound on this varying integer. In particular the trivial branch's derivative, and the values or derivatives at prescribed low-order roots in other branches, are still open at the primes of interest.

The original relation from nonzero H′_{J,0}(0) to finiteness of the entire usual group is the sibling R12 cited in R1113; its contrapositive only forces a double zero at the center. The present nonzero reductions and exact high-root valuations do not put an upper bound of one on that central multiplicity.
