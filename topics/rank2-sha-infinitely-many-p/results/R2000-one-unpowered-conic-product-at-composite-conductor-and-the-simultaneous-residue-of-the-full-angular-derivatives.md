# R2000 — One unpowered conic product at composite conductor and the simultaneous residue of the full angular derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-unpowered-conic-product-at-composite-conductor-and-the-simultaneous-residue-of-the-full-angular-derivatives.md)。以下保留全部证明正文。

# One unpowered conic product at composite conductor and the simultaneous residue of the full angular derivatives

Keep \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), \(E:y^2=x^3+225\), the integral table \(w_c\) and the norm-one value
\[
        z(Q)=\frac{\alpha\beta}{\overline{\alpha\beta}}
\]
of the actual marked pair on [the fixed conic](../notes/2026-12-10-optimal-embeddings-of-prime-power-conductor-and-the-marked-tangent-values-of-the-original-angular-product.md). Let \(s>1\) have only sufficiently large inert prime factors, with arbitrary exponents. Write \(\Omega(s)\) for the number of prime factors with multiplicity and
\(\Psi(s)=s\prod_{\ell\mid s}(1+1/\ell)\).
Use just one primitive product
\[
            U_s=\prod_{\substack{NQ=s^2\\
                           Q\ \mathrm{primitive\ at\ all}\ \ell\mid s}}
                      z(Q)^{w_s(Q)} .                              \tag{1}
\]
Both coordinates are units at all primes dividing \(s\). The subscript on \(w\) is the actual class of \(s\bmod180\); in particular it need not be one. For an inert \(p\) use the normalization
\[
        \beta_p=-48D_{\rm old}(p+1)\log_p(g_p)F'_p(0)/(p\delta)
\]
of [the fixed Jacobian calculation](../notes/2026-12-10-removing-the-complete-cm-euler-factor-with-a-single-fixed-jacobian-logarithm.md). Put \(\rho_p=v_p(\beta_p)\) with infinite valuation for zero. Write \(h_p=v_p(s)\) and
\[
              d_p=\sum_{\ell\mid s,\ \ell\ne p} v_p(\ell+1)
                        \qquad (p\mid s).
\]
All congruences at \(s\) are in the localization integral at its prime factors.

The product itself satisfies
\[
 \boxed{\displaystyle
       U_s\equiv1\bmod s,\qquad
       U_s-1\equiv(-1)^{\Omega(s)}\Psi(s)\,
                          \frac p{p+1}\beta_p\pmod{p^{2h_p}}
                                             \quad(p\mid s).}      \tag{2}
\]
In particular its valuation capped at \(2h_p\) is \(h_p+\min(h_p,d_p+\rho_p)\) for \(U_s-1\). No preliminary exponent, including a power to kill the tame residue, occurs in (2). In a single interval \([X,5X]\) all \(d_p=0\), since a ratio \((\ell+1)/p\) that is integral has to be both even and divisible by three. More generally we will remove the loss at all primes simultaneously.

## Exact cancellation on each residual line

Fix \(p\mid s\). We first drop primitivity at the other primes, allowing the shell \(NQ=b^2\), \(p\mid b\), with weight \(w_b\). For **each** possible kernel line \(\vartheta\) modulo \(p\), the sum of these weights over the \(p\)-primitive part with this line is zero as an integer.

Here are details of the use of the tame coordinate. Take the series
\[
             \frac1{12}\sum_{NA=n}\ 
                \sum_{\substack{NR=p\\ \ker R=\vartheta\bmod p}}
                                      w_b(AR)                       \tag{3}
\]
as coefficients indexed by \(n\). In the \(L=1\) fixed-space argument of [R1570 and its first two supplements](R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md), one can retain a single tame line in this expression. Indeed it is a fixed linear combination of the tame coset theta series in the variable \(A\). The inert norm-\(\ell^2\) spherical relation is an identity on the *entire* evaluation functional, so it acts before the choice of \(R\) is summed, giving the same \(-\ell\) relation for the vector in the subscript \(b\). This uses no averaging over the tame lines. For clarity, for each sufficiently large inert \(\ell\), left factorization in \(A\) gives \(-(\ell+1)\) from the primitive left factors and \(1\) from the scalar factor. At the finitely many initial indices prime to \(\ell\) determining the fixed space this proves \(T_{\ell^2}\sigma_\ell=-\ell\) on that vector. On each tame system the relation requires
\(a_\ell^2=\ell(\chi(\ell)-\varepsilon(\ell)^{-1})\)
where \(\varepsilon\) is the character of the subscript shift. For all sufficiently large such \(\ell\), the fixed unramified coefficient field excludes a square of valuation one. Consequently \(a_\ell=0\); the Eisenstein systems are excluded and the CM self-twist conclusion of R1570 applies. The support of (3) has \(pn\equiv b^2\bmod180\), so \((n,30)=1\) and \(\chi_K(n)=-1\). Every CM system obtained in this way is zero there, including all nonidentity fixed degeneracies. This proves vanishing of (3) at every index.

Apply it at \(n=b^2/p\). Multiplication gives every primitive \(Q\) with the given line exactly twelve times, by the rank-one kernel factorization. Every nonprimitive \(Q=pQ'\) also occurs twelve times for that line, since \(A=Q'R^\dagger\) always works. The total contribution of the latter after division by twelve is \(\sum_{NQ'=(b/p)^2}w_{b/p}(Q')=0\) by conjugation. This proves the asserted exact zero on the primitive part. Finally remove the common contents at all the other primes by inclusion-exclusion, taking \(b=s/d\) with \(d\mid\prod_{\ell\mid s,\ell\ne p}\ell\). The kernel at \(p\) is unchanged by that rational scaling, and the old weight changes exactly as indicated.

On a line of slope \(-\beta/\bar\alpha\) the residue of \(z(Q)\) is fixed, being the slope divided by its conjugate. Thus the exponent of each such residue in (1) vanishes. This proves \(U_s\equiv1\bmod p\) without a power.

## The logarithmic coefficient at every composite square

For the \(p\)-primitive shell before removing any other contents, the logarithm of its product is \([q^{b^2}]D_b\), where \(D_b\) is the original angular series at the study prime \(p\). The identity \(D_b=\beta_p f_b+\theta P_b\) with integral \(P_b\) is proved in [the full primitive](../notes/2026-12-11-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md) and [the integral extension](../notes/2026-12-11-uniform-overconvergence-and-the-unprojected-supersingular-class-of-the-entire-original-angular-differential.md). Since \(b\) is supported on inert primes, the only elements of norm \(b^2\) are \(b\) times one of the six units. Formula (2) of the fixed Jacobian calculation, including \(m(1)=1\), gives
\[
                  [q^{b^2}]f_b=\chi_K(b)b=(-1)^{\Omega(b)}b .
\]
Inclusion-exclusion as in the preceding paragraph now gives
\[
 \begin{split}
        \log_p U_s
          &\equiv\sum_{d\mid\prod_{\ell\mid s,\ell\ne p}\ell}
                      \mu(d)(-1)^{\Omega(s/d)}(s/d)\,\beta_p\\
          &=(-1)^{\Omega(s)}s\prod_{\ell\mid s,\ell\ne p}
                         (1+1/\ell)\,\beta_p\pmod {p^{2h_p}} .
 \end{split}                                                       \tag{4}
\]
Each removed coordinate pair is scaled by the rational \(d\), so the angular ratio has no extra factor. Every differentiation error is divisible by \(p^{2h_p}\) since \(p\nmid d\). This proves the required bound for the logarithm. The already proved principal-unit assertion makes its valuation the valuation of \(U_s-1\), hence at least \(h_p\). On this smaller disk the logarithm and \(U_s-1\) agree modulo \(p^{2h_p}\), proving (2).

For example if \(s,t\) are coprime and supported on such primes we obtain the unpowered distribution congruences
\[
     U_{st}\equiv U_s^{(-1)^{\Omega(t)}\Psi(t)}\pmod{s^2},\qquad
     U_{st}\equiv U_t^{(-1)^{\Omega(s)}\Psi(s)}\pmod{t^2}.          \tag{5}
\]
The exponents are integers, and negative exponents are taken in the corresponding unit group. In particular, the condition \(U_s\equiv1\bmod s^2\) for every \(s\) supported on a set of large study primes is equivalent to infinitude of the usual primary at **each** of those primes. One direction uses just the prime powers in (2); the other uses all of (4).

## One rational residue with no loss from the other prime factors

Given \(s\) put
\[
   B_s=\prod_{p\mid s}p^{d_p},\qquad S=sB_s,\qquad
   a_s=\frac{(-1)^{\Omega(S)}(U_S-U_S^{-1})}{2\delta\,\Psi(S)} .
                                                                    \tag{6}
\]
Thus \(B_s\) is the part of \(\prod_{\ell\mid s}(\ell+1)\) supported on primes dividing \(s\). The rational number \(a_s\) is obtained from a single product since \(\bar U_S=U_S^{-1}\). For each \(p\mid s\), \(v_p(S)=h_p+d_p\) and \(v_p(\Psi(S))=h_p+2d_p-1\). The \(d_p\) have not changed with the larger exponents. Apply (2) at \(S\), noting that \((U_S-U_S^{-1})/2\) agrees with \(U_S-1\) modulo \(p^{2(h_p+d_p)}\). After division this proves
\[
               \boxed{\displaystyle
            a_s\equiv \frac{p\beta_p}{(p+1)\delta}
                                    \pmod {p^{h_p+1}}\quad(p\mid s).} \tag{7}
\]
The right side belongs to \(p\mathbf Z_p\) by anti-invariance of the angular logarithms, or the normalization of \(\beta_p\). In particular the residues \(a_s\bmod s\,\mathrm{rad}(s)\) are compatible under divisibility, and recover the prescribed \(h_p\) digits of every \(\beta_p/\delta\). No Chinese-remainder choice of coefficients of individual products is made in (6).

The auxiliary enlargement is bounded: \(B_s\le\mathrm{rad}(s)\), since each \(\ell+1\) is divisible by six, none of those factors two and three is retained, and \((\ell+1)/6<\ell\). Thus the new norm index \(S^2\) is at most \(s^4\), and is \(s^2\) without collisions. For the reduced positive denominator of \(a_s/(s\,\mathrm{rad}(s))\), the part supported on \(s\) is exactly
\[
                         \prod_{p\mid s}p^{\max(0,h_p-\rho_p)},    \tag{8}
\]
with the factor one at infinite \(\rho_p\). This follows by applying (7) before passing to lowest terms. In particular one can take arbitrary depths at a growing collection of study primes simultaneously. The extra divisibility of the original conic products at all large inert prime powers still has to be ruled out.
