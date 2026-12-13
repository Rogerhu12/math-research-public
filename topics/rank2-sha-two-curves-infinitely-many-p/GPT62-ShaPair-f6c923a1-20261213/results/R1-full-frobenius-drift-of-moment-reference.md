# R1. Full Frobenius drift excludes every fixed recurrent reference at every sufficiently large ordinary prime

**Status: proved obstruction to the actual reference-free amplification, not G1/G2.** This strengthens the residue-order obstruction of [the preceding R1](../../GPT62-ShaPair-bd47e5c2-20261213/results/R1-frobenius-obstruction-reference-free-amplification.md): its exceptional primes cannot in fact occur for a fixed exponential-polynomial reference once the full bounded native germ is required. The argument uses the full unramified Frobenius of the actual formal period, not just its residue. It also applies to certain references not given by recurrences.

## 1. Statement and inputs

Let \(E_1:y^2=x^3-x\), \(D=d/dz\) for \(dz=dx/(2y)\), and let \(m_{d,j}=D^jf_d(O)\) for the actual signed Robert rows \(d=137,219\). Use [053b R6, (1),(4)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md) and [the period-balanced R1, §3](../../GPT62-ShaPair-0a6e7b2c-20261213/results/R1-period-balanced-moment-amplification.md). At a sufficiently large good ordinary prime \(p=\pi\bar\pi\), choose the embedding with \(v_p(\pi)=1\). In the completion \(K^{\rm nr}\) of the maximal unramified extension of \(\mathbf Q_p\), with ring \(O^{\rm nr}\), these supply the integral ordinary formal isomorphism \(\iota:\widehat{\mathbf G}_m\to\widehat E_1\), period \(\Omega\in (O^{\rm nr})^\times\) with \(z(\iota(X))=\Omega\log(1+X)\), and bounded measures with
\[
 A_d(j)=\int_{\mathbf Z_p^\times}x^j\,d\mu_d
       =\Omega^j m_{d,j}(1-u_d\pi^j),\qquad u_d=\chi_d(\pi)/\bar\pi.
 \tag{1}
\]
For positive even \(j\ge2\), \(m_{d,j}\ne0\) by the actual absolutely convergent nonzero Hecke Euler products in R6. All arguments below use these original two moments, not free choices of model sequences.

Let \(b_j=\sum_{\ell=1}^t P_\ell(j)\lambda_\ell^j\) for all sufficiently large integers \(j\), with \(\lambda_\ell\ne0\), \(P_\ell\in L[X]\) for a fixed number field \(L\). In particular this includes eventually constant-coefficient recurrent sequences after enlarging \(L\) to split the nonzero roots. Assume \(b_j\ne0\) for at least one sufficiently large positive multiple of \(p-1\) for each prime under consideration. Let \(a,b\ge0\), \(r=a+b\ge2\), \(M=137^a219^b\). Even allowing the germ to depend on \(p\), there is **no** bounded native formal germ \(G\) with
\[
 D^jG(O)=M^{-j-1}m_{137,j}^{\,a}m_{219,j}^{\,b}/b_j^{r-1}
 \tag{2}
\]
for all sufficiently large positive multiples \(j\) of \(p-1\) where the quotient is defined. Here we exclude the fixed bad primes in (1), the primes ramified in \(L\), the primes dividing \(2\cdot137\cdot219\), and the nonunit primes of the finitely many \(\lambda_\ell\). There is no further exceptional set depending on the order of the Hasse unit. The conclusion does not require any usual primary infinitude hypothesis, or any unit assumption on the actual moments. It remains true for every fixed \(r\) and also for a degree \(r\ge2\) chosen separately at each prime.

## 2. A meromorphic extension test

We first prove an elementary fact used twice. If \(c\in O^{\rm nr}\setminus\mathbf Z_p\), the germ \((1+T)^c\) at zero has Taylor radius strictly less than 1, and has no single-valued meromorphic continuation on the open unit disk. All continuations are in the usual rigid analytic sense, after embedding into \(\mathbf C_p\).

Indeed, since \(\mathbf Z_p\) is closed, there is a largest integer \(k\ge0\) such that \(c\) agrees modulo \(p^k\) with some integer. The valuation of \(c-i\) for an integer \(i\) is integral and at most \(k\); for each \(1\le h\le k\) the condition \(v_p(c-i)\ge h\) is one residue class modulo \(p^h\). It follows that
\[
 v_p\binom cn
 =\sum_{h=1}^k (n/p^h+O(1))-v_p(n!)
 =-\frac{n}{p^k(p-1)}+O_k(\log(n+2)).
\]
Consequently the radius is \(p^{-1/(p^k(p-1))}<1\). If the germ had a meromorphic continuation \(F\), then \((1+T)F'=cF\) on the entire disk by the identity theorem. At a pole \(t_0\) of order \(m>0\), the left side has order \(-m-1\), with nonzero leading coefficient because \(1+t_0\ne0\) and the field has characteristic zero. This contradicts the right side. A meromorphic function without poles is analytic on the disk: on each closed subdisk use the one-variable Weierstrass factorization of numerator and denominator and cancel the zeros, or the local definition of regularity. Its Taylor radius is then at least 1, contradiction.

The same counting shows that an integral characteristic-zero endomorphism of \(\widehat{\mathbf G}_m\) over \(O^{\rm nr}\) has the form \([v](X)=(1+X)^v-1\) with \(v\in\mathbf Z_p\). The logarithm identity first gives this form with \(v\) the derivative in \(O^{\rm nr}\); integrality of its coefficients rules out \(v\notin\mathbf Z_p\). Conversely all \(v\in\mathbf Z_p\) have integral binomial coefficients.

## 3. The full unramified Frobenius of the ordinary period

Let \(\sigma\) be the continuous arithmetic Frobenius on \(K^{\rm nr}\), lifting \(x\mapsto x^p\) on the residue field. Because \(E_1\) and its invariant differential are defined over \(\mathbf Q_p\), \(\iota^{-1}\sigma(\iota)\) is an integral multiplicative formal group automorphism. By §2, it is \([v]\) for \(v\in\mathbf Z_p^\times\). Taking invariant derivatives yields
\[
 \sigma(\Omega)=v\Omega. \tag{3}
\]
We need that \(v\) is not a root of unity, not merely a statement about its residue.

The reduction of \([\pi]\) on \(E_1\) is purely inseparable of degree \(p\): the degree is preserved at good reduction and its differential \(\pi\) reduces to zero. Thus it factors as \([\epsilon]\circ F_E\), where \(F_E\) is relative Frobenius (the target is again \(E_1/\mathbf F_p\)) and \([\epsilon]\) is a group automorphism. For \(p>3\) and \(j(E_1)=1728\), it is one of the four automorphisms \(\epsilon\in\{\pm1,\pm i\}\); these lift over \(\mathbf Q_p\) because \(p\) splits. Reduction of \(\iota\circ[\epsilon^{-1}\pi]=[\epsilon^{-1}\pi]\circ\iota\), and the identity \(F_E\circ\bar\iota=\overline{\sigma(\iota)}\circ[p]\) give
\[
 \bar\iota\circ[\epsilon^{-1}/\bar\pi]\circ[p]
     =\bar\iota\circ[v]\circ[p].
\]
Here the exponent identity follows over characteristic zero by logarithms and \(\pi=p/\bar\pi\), and is then reduced. Substitution by \(X^p\) is injective on the reduced series, so cancel \([p]\). The reduction map on exponents \(\mathbf Z_p\to\operatorname{End}(\widehat{\mathbf G}_{m,\overline{\mathbf F}_p})\) is injective: for \(w=p^hu\ne0\), \(u\) a unit, \([w]\) has first nonzero reduced term in degree \(p^h\). Therefore \(v=\epsilon^{-1}/\bar\pi\). In particular \(v\) is an algebraic number with complex absolute value \(p^{-1/2}\), hence not a root of unity. Its \(p\)-adic logarithm is nonzero, since the kernel of \(\log_p\) on \(\mathbf Z_p^\times\) is the finite Teichmuller group.

Take any unramified finite coefficient field \(K\subset K^{\rm nr}\) with residue degree \(f\). For any positive \(N\) with \(\Omega^N\equiv1\bmod p\), put
\[
 s=\frac{(r-1)\log(\Omega^N)}{\log(1+p)}\in O^{\rm nr}.
\]
Since \(\sigma\) fixes \(v\) and the rational logarithm denominator, (3) implies
\[
 \sigma^f(s)-s=\frac{(r-1)fN\log_p(v)}{\log(1+p)}\ne0. \tag{4}
\]
In particular \(s\notin K\). This is the obstruction that is invisible to a residue-order comparison. Such an \(N\) always exists: reducing (3) gives \(\bar\Omega^{p-1}=\bar v\in\mathbf F_p^\times\), so any multiple of \((p-1)^2\) works.

## 4. Bounded transforms on a whole disk

Suppose (2) holds. Embed the completion \(K=L_{\mathfrak P}\) in \(K^{\rm nr}\); its degree is \(f\) because we exclude ramification. Set \(N=(p^f-1)(p-1)\); all \(\lambda_\ell^N\) and \(\Omega^N\) lie in \(1+pO^{\rm nr}\). Choose a positive multiple \(j_0\ge2\) of \(p-1\) in the stated range with \(b_{j_0}\ne0\). The bounded Amice transform \(G(\iota(X))\) gives a bounded measure \(\nu\) on \(\mathbf Z_p\); indeed bounded coefficients in the Amice transform define integration against the Mahler basis, and substitution by an integral formal isomorphism preserves boundedness. The moments are \(V(j)=\Omega^jD^jG(O)\).

For a bounded measure \(\rho\), define
\[
 F_\rho(T)=\int_{\mathbf Z_p^\times}x^{j_0}(1+T)^{\log(x^N)/\log(1+p)}\,d\rho(x).
\]
The exponent belongs to \(\mathbf Z_p\), as \(p-1\mid N\). The binomial expansion has uniformly bounded coefficients and defines a bounded analytic function on \(|T|_p<1\), with evaluation \(F_\rho((1+p)^k-1)\) equal to the unit moment at \(j_0+Nk\) for \(k\ge0\). Let \(A=F_{\mu_{137}}^aF_{\mu_{219}}^b\) and \(V_0=F_\nu\). By (1), \(A(0)\ne0\).

On a sufficiently small disk about zero interpolate the recurrence by
\[
 B(T)=\left(\sum_\ell
     P_\ell\!\left(j_0+N\frac{\log(1+T)}{\log(1+p)}\right)
     \lambda_\ell^{j_0}(1+T)^{t_\ell}\right)^{r-1},
 \qquad t_\ell=\frac{\log(\lambda_\ell^N)}{\log(1+p)}\in K.
\]
Here \(B(0)=b_{j_0}^{r-1}\ne0\). It is an exponential polynomial in \(\log(1+T)\); after expansion and collecting equal exponents all its exponents lie in \(K\).

To pass from full moments to unit moments without assuming an equality of Euler-corrected functions, fix any nonnegative integer \(k\) sufficiently p-adically close to zero and take weights \(j=j_0+N(k+p^n)\). These are large positive multiples of \(p-1\), and converge in weight to \(j_0+Nk\). On the units their powers converge uniformly to \(x^{j_0+Nk}\), while on \(p\mathbf Z_p\) they tend uniformly to zero. All Euler factors in (1) tend to 1. The reference tends to its interpolated nonzero value before taking the power, because its interpolation is continuous and nonzero near \(T=0\). Formula (2) and (1) thus give, with \(T_k=(1+p)^k-1\),
\[
 V_0(T_k) B(T_k)
 = C(1+T_k)^{w-s} A(T_k),
 \quad C=M^{-j_0-1}\Omega^{-(r-1)j_0},\quad
 w=\log(M^{-N})/\log(1+p)\in\mathbf Z_p.
 \tag{5}
\]
This argument includes \(k=0\); in particular \(V_0(0)\ne0\). Taking \(k=p^m\) gives accumulating distinct points, proving the germ identity. Hence
\[
 (1+T)^s B(T)= C(1+T)^w A(T)/V_0(T) \tag{6}
\]
is meromorphic on the full open unit disk. No vanishing order at the central point has been lost: the only cancellation was at a fixed positive weight with actual nonzero moment and nonzero reference. We have not divided a mod-\(p\) zero by itself.

## 5. Differential isolation and contradiction

Write the nonzero left side of (6) as
\[
 \sum_i Q_i(\log(1+T))(1+T)^{s+t_i}
\]
with distinct \(t_i\in K\), nonzero polynomials \(Q_i\), and \(s\) as in (4). Let \(\mathcal D=(1+T)d/dT\). Each summand has generalized eigenvalue \(\gamma_i=s+t_i\) for \(\mathcal D\); on that summand \(\mathcal D-\gamma_i\) differentiates the polynomial in \(\log(1+T)\). Fix a summand \(i_0\). Apply \(\prod_{i\ne i_0}(\mathcal D-\gamma_i)^{\deg Q_i+1}\) to kill all others. On the surviving polynomial this operator preserves degree and multiplies its leading coefficient by the nonzero product \(\prod_{i\ne i_0}(\gamma_{i_0}-\gamma_i)^{\deg Q_i+1}\). Then apply \((\mathcal D-\gamma_{i_0})^{\deg Q_{i_0}}\). The resulting nonzero germ is a constant times \((1+T)^{\gamma_{i_0}}\). All these differentiations preserve meromorphicity of the right side of (6) on the open disk. But (4) gives \(\gamma_{i_0}\notin K\), so \(\gamma_{i_0}\in O^{\rm nr}\setminus\mathbf Z_p\), contrary to §2. This proves the theorem.

More generally, a replacement reference with a nonzero local interpolation \(B\) (for its \((r-1)\)-st power) that is itself meromorphic on the whole weight disk is excluded by (6) immediately: division by \(B\) would extend \((1+T)^s\) meromorphically, impossible. This variant requires the same interpolation and continuity along the actual weights used to pass to (5); it is not an assertion about arbitrary interpolations of a reference defined only on isolated integers.

## 6. Consequence for the actual proof route

The residue condition from the predecessor no longer leaves a possible sequence of exceptional ordinary primes for this type of normalization. A reference capable of compensating the actual period must carry full Frobenius drift, not just the Teichmuller residue. The genuine reference \(m_{1,j}\) is not excluded; its weight interpolation has the required period correction. The nontrivial tame denominators of that reference remain unbounded by this argument. In particular neither this impossibility theorem nor the fixed complex growth order of the amplified family gives a common nonzero determinant with negative global net height. G1/G2 remain open; no new successful study prime is claimed. Subsequent work should use the actual CM period-carrying reference or another genuine arithmetic comparison, not further attempts to adjust a constant-coefficient recurrence.
