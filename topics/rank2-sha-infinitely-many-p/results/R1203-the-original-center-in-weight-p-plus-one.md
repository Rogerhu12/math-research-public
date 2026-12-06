# R1203 — Weight $p+1$ at fixed tame level for the original first-wild digit

The exact two-shell source is [R1202](R1202-the-original-center-as-two-harmonic-theta-coefficients.md). The resulting designated coefficient still has to be proved nonzero for infinitely many study primes.

Use the preceding two-shell identity for $-12\delta Z_g$ with the original sources $S,H$, physical $g=1+p$, $q=u+Jv$, and fixed tame residue weight $f$. One can take $f(qe)=f(q)$ for all $e\in\mathcal O^\times$: in the evaluation of $f$ by the local components of $q^{-1}$ at the level primes, the extra left factor $e^{-1}$ is rational, an integral unit everywhere else and trivial in the archimedean weight. The reduced norm restriction on the support also respects this action. Put $d=p-1$ and, for a tame selector $h$ on $\mathcal O/M$, define the homogeneous harmonic theta series
$$
 A_h=\sum_{q=u+Jv}h(q)u^d\, Q^{n(q)},\qquad
 B_h=\sum_{q=u+Jv}h(q)v^d\, Q^{n(q)}.
 \tag{1}
$$
We use the same symbol for a residue selector and its periodic extension. For $\lambda\in\mathcal O_K$ prime to $M$ write $h_\lambda(q)=h(\lambda q)$, so the left multiplication in coordinates is $(u,v)\mapsto(\lambda u,\bar\lambda v)$. In contrast put $h^{[\lambda]}(q)=h(q\lambda)$ for right multiplication.

For every sufficiently large good split $p$, let
$$
 \mathcal K_{h,p}=\frac{1}{p}\left[
 T_p(A_h-B_h)-\pi^d A_{h_\pi}+\bar\pi^d B_{h_\pi}
                    -\bar\pi^d A_{h_{\bar\pi}}+\pi^d B_{h_{\bar\pi}}\right].       \tag{2}
$$
These are classical modular forms of weight $p+1$ on $\Gamma_1(L)$ with $L$ independent of $p$. For $h=f,f^{[\bar\pi]}$ their Fourier coefficients are integral at both primes over $p$ after extending the coefficient field for the fixed level if needed. The actual centered trace satisfies
$$
                   -12\delta Z_g\equiv
                   a_p(\mathcal K_{f,p})+a_1(\mathcal K_{f^{[\bar\pi]},p})
                        \pmod{\mathfrak p}.                         \tag{3}
$$
In particular (3) is a tame-level size-$p$ Hecke-coefficient calculation, with a single shifted tame weight for the correction. The normalization in (2) means literal division of a coefficientwise divisible classical form.

Indeed the fixed coset theta transformation for the even lattice $M\mathcal O$ and the two harmonic tests in (1) has weight $2+d$ and fixed finite Weil representation. The series have integer Fourier indices at infinity. They are therefore invariant under both $\Gamma(L)$, for sufficiently divisible fixed $L$, and translation by one, which together generate $\Gamma_1(L)$. Diamond transforms are $p$-integral for $p\nmid L$ outside the fixed denominators: they act via finite Weil transformations on dual-lattice cosets, with coefficients involving only fixed discriminant and level denominators; evaluating the polynomial on these dual-lattice vectors introduces denominators only at the same primes. In particular
$$
 a_n(T_p(A_h-B_h))\equiv a_{pn}(A_h-B_h)\pmod{p^2}
$$
by the standard Fourier coefficient formula, as the omitted term is multiplied by $p^p$. All forms have zero constant term at the cusp infinity.

To evaluate the coefficient $a_{pn}(A_h-B_h)$ work first at the chosen prime $\mathfrak p=(\pi)$. When both $u,v$ are units, $(u^d-v^d)/p$ is $q_p(u)-q_p(v)\bmod\mathfrak p$. When both are nonunits their two powers vanish modulo $\mathfrak p^2$. If $\pi\mid u$ and $\pi\nmid v$, the norm equation $u\bar u+v\bar v=pn$ gives $\bar\pi\mid v$, so $q=\pi q'$ on the left with $n(q')=n$, uniquely. The associated numerator is exactly $\pi^d A_{h_\pi}-\bar\pi^d B_{h_\pi}$ at index $n$. Allowing all $q'$ in this expression only adds points whose two original coordinates are nonunits at $\mathfrak p$, with zero contribution modulo $\mathfrak p^2$. The other mixed case is $q=\bar\pi q'$ and contributes $\bar\pi^d A_{h_{\bar\pi}}-\pi^d B_{h_{\bar\pi}}$. Thus after the subtractions in (2) only the two-unit contributions survive modulo $\mathfrak p^2$. At the conjugate prime the same argument interchanges the two subtractions, proving integrality there too. For all $n\ge1$ we have at the chosen prime
$$
 a_n(\mathcal K_{h,p})\equiv
 \sum_{\substack{n(q)=pn\\\pi\nmid uv}}
          h(q)\big(q_p(u)-q_p(v)\big) \pmod{\mathfrak p}.           \tag{4}
$$

For $h=f$ and $n=p$, (4) is the primary-column term of the two-shell formula. In its exceptional norm-$p$ term replace $q$ by $w=qJ$, with coordinates $(-\bar v,\bar u)$. This preserves the integral lattice and norm. Its shifted weight is $f(wJ^{-1}\pi)=f(w\bar\pi J^{-1})=f(w\bar\pi)$ by the genuine right-unit invariance. Equation (4) with $h=f^{[\bar\pi]}$ and $n=1$ now gives exactly the exceptional term. This proves (3). The reduction in weight is compatible with the common finite level and all denominators; the weight $p+1$ and the operators in (2) still depend on the study prime. Equation (3) does not supply nonvanishing of its right-hand side.
