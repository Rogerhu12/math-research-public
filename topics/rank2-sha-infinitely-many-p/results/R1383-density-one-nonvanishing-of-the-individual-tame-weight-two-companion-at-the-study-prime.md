# R1383 — 研究素数处原单个驯权二中央值的密度一非消失

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-density-one-nonvanishing-of-the-individual-tame-weight-two-companion-at-the-study-prime.md)。以下保留全部证明正文。

# Density-one nonvanishing of the individual tame weight-two companion at the supersingular study prime

Let \(D:y^2=x^3-648\), \(K=\mathbf Q(\sqrt{-3})\), \(f=72\), and let \(\phi((b))=\epsilon(b)b\) be the primitive CM character of \(D\). For each sufficiently large inert prime \(p\), fix the original \(p\)-adic embedding and put \(\xi_p=\operatorname{Teich}(\widehat{\phi/\bar\phi})\) as in [the opposite period chart](../notes/2026-12-08-the-opposite-period-chart-and-the-tame-central-values-of-the-original-supersingular-branch.md). Then
\[
                 L_K(\bar\phi\,\xi_p,1)\ne0                         \tag{1}
\]
for a set of relative natural density one among inert rational primes. In particular (1) holds for **every sufficiently large** inert \(p\) with \(13\nmid p+1\). This is the single primitive weight-two value of conductor \(fp\) in the original rank-two signed specialization. The proof detects it at another place of its coefficient field. Its valuation at the original place is a different question.

### The algebraic row and its conjugates

Write \(e=p+1,\ d=-648\); take a generator \(\Omega\) of the original CM lattice for \(dx/(2y)\). On that lattice put \(T_b=\Omega b/f\), \(S_x=\Omega x/p\), where \(b\in(\mathcal O_K/f)^\times\), \(x\in k^\times\), \(k=\mathbf F_{p^2}\). For \(a\) prime to \(e\) with \(a\equiv1\bmod6\), define
\[
 W_{p,a}=\sum_{x\in k^\times}\operatorname{Teich}(x/\bar x)^a
                 \sum_b \epsilon(b)\,\zeta^*(T_b+S_x).               \tag{2}
\]
Here \(\zeta^*\) is reduced zeta in the Néron frame on \(D\). These values at torsion are algebraic: choose \(c>1\) prime to six with \(c\equiv1\bmod fp\) and use the invariant logarithmic derivative of the sigma division function divided by \(c^2-c\). The rational division function and its logarithmic derivative are compatible with the model over \(\mathbf Q\). This argument is used for algebraicity and equivariance only; it does not clear any \(p\)-adic denominator in (2).

The lattice summation with \(z=(\Omega/(fp))b'\) gives
\[
 W_{p,1}=\epsilon(p)^{-1}\,6(fp/\Omega)L_K(\bar\phi\xi_p,1).
\]
Indeed \(b'\equiv pb\bmod f\), \(b'\equiv fx\bmod p\), and \(f\) is rational. All good \(b'\) and all six generators occur, with the exact weights of (2). The same computation for general \(a\) has the finite angular character raised to \(a\).

Because \(K\subset\mathbf Q(\mu_e)\) and \(a\equiv1\bmod6\), the automorphism \(\zeta_e\mapsto\zeta_e^a\) extends to some \(\sigma\in G_K\). Its actions on \(D[f]\) and \(D[p]\) are multiplications by invertible scalars at the respective moduli, as it commutes with CM. It fixes \(\mu_6\), thus the complete \(b\)- and \(x\)-rows can be reindexed. It follows that \(\sigma W_{p,1}\) is \(W_{p,a}\) times a root of unity. No disjointness is assumed between the torsion fields and the cyclotomic coefficient field, and \(\sigma\) need not fix the study-prime place. Consequently nonvanishing of one such \(W_{p,a}\) implies (1).

### The finite jet of all first-shell centers

Fix \(M\in6\mathbf Z_{\ge0}\), put \(a=M+1\), and take \(p>2M+13\) outside the fixed bad-reduction exclusions. We prove the following sharper valuation. If \(a\) is prime to \(e\) and the fixed normalized high value \(H_D(M)\) is a \(p\)-unit, then
\[
                             v_p W_{p,a}=\frac{a}{p+1}.               \tag{3}
\]
In particular \(M\) is fixed *before* varying \(p\).

Let \(\pi^e=p\), \(A,B\) be the Picard–Fuchs periods in [the signed weight comparison, (6)](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md), and \(b_0(t)=B(t)/t\) with \(b_0(0)=1\). Use \(A_*(X)=A(\pi X)\), \(U(X)=X b_0(\pi X)\). The opposite-chart calculation identifies the \(e\) marked quotient kernels with the \(e\) distinct roots \(R_\tau\) of \(A_*\), indexed by \(\tau=\operatorname{Teich}(\bar x/x)\) on the line of \(x\), and yields the scalar \(\mu\) of valuation \(1/e\). At the canonical predecessor the quotient differential pulling back to the source Néron differential gives the corresponding old value \(\mu U(R_\tau)F_D(\pi R_\tau)\). In that statement the special Frobenius inverse transports \(T_b\) to \(T_{h\bar b}\). Reindexing the old row replaces that transported weight by \(\epsilon(\bar h)\epsilon(b)\). For the nontrivial character \(\tau^{-a}\), the zero \(p\)-division point has zero total contribution. The distribution sum of reduced zeta on each line is the value on its quotient lattice, directly by partitioning the regularized lattice sum. Therefore
\[
        W_{p,a}=\mu\,\epsilon(\bar h)^{-1}
                 \sum_{\tau\in\mu_e}\tau^{-a}U(R_\tau)F_D(\pi R_\tau).
                                                                        \tag{4}
\]
Here \(F_D\) is the complete original target old section, with the original inverse finite character on its target labels.

For any series \(V(t)\) let \(V_{\le M}\) mean its ordinary polynomial truncation. Put \(c_p=p[t^e]A(t)\), a unit by [the Newton calculation](../notes/2026-12-08-the-absolute-supersingular-reference-period-and-all-the-leading-diagonal-digits.md). In the integral restricted power series ring one has
\[
 \begin{split}
 A_*(X)&\equiv A_{\le M}(\pi X)+c_p X^e(b_0)_{\le M}(\pi X),\\
 b_0(\pi X)&\equiv (b_0)_{\le M}(\pi X)\pmod{\pi^{M+1}}.            \tag{5}
 \end{split}
\]
To justify all missing degrees, the global Newton bounds at degree \(l\) give valuation at least \(l-e\lfloor\log_p(l+1)\rfloor\) with \(v_\pi(\pi)=1\). In degrees \(M<l<e\) the actual period coefficients are \(p\)-integral. Between \(e+M\) and \(p^2-1\) the lower bound is at least \(M+1\) for \(l\ge e+M+1\); from \(l=p^2-1\) onward group by \(h=\lfloor\log_p(l+1)\rfloor\ge2\) and use \(p^h-1-he>M\). The first possible denominator \(p\) for \(b_0\) occurs no earlier than \(l=2p-1\), since \(3i+1\) first reaches a multiple of \(p\) at \(2p\). For the remaining degrees of \(A_*\) the coefficients occur at \(l=e+3i\). From the Picard–Fuchs differential equation the ratio from degree \(n\) to \(n+3\) is
\[
                 -\frac{(4n+1)(4n+7)}
                         {108d^2(n+2)(n+3)} .
\]
Starting at \(n=e\) the recurrence is congruent modulo \(p\) to the one starting at \(n=1\), which gives \(B(t)\) with first coefficient one. The denominators are units throughout the finite window \(3i\le M\). Hence \(p A_{e+3i}\equiv c_p [t^{3i}]b_0\bmod p\). Its error contributes at least \(\pi^{e+3i}\) after the leading \(p^{-1}\) has been compensated by \(\pi^e\); since \(e>M\) the precision asserted in (5) follows. This feedback from the second solution is needed even for a short fixed window.

Choose \(r\) with \(r^e=-c_p^{-1}\) and residue that of \(R_1\). It is a unit in a finite unramified extension. Write \(u_\tau=\pi r\tau,\ t_\tau=\pi R_\tau\). Using (5) at \(R_\tau\) gives
\[
  (R_\tau/(r\tau))^e\equiv
           A_{\le M}(t_\tau)/(b_0)_{\le M}(t_\tau)
              \pmod{\pi^{M+1}} .
\]
The left-hand root close to \(1\) has exponent \(1/e\). Here \(1/e\equiv1\bmod p\); in the binomial expansion on the right the first \(M\) coefficients reduce to those for exponent \(1\), and all remaining terms have positive argument valuation to order at least \(M+1\). Thus
\[
 R_\tau/(r\tau)\equiv A_{\le M}(t_\tau)/(b_0)_{\le M}(t_\tau)
                          \pmod{\pi^{M+1}}.
\]
Let \(t(u)\) be the characteristic-zero *formal* inverse to \(u=B(t)/A(t)\) at the origin. The implicit equation for its \(M\)-jet has unit linear coefficient and integral coefficients in this window, and the right side of \(t=u A_{\le M}(t)/(b_0)_{\le M}(t)\) is contracting at \(u=u_\tau\). We may therefore use the truncated \(t(u_\tau)\) in every term through degree \(M\). Together with the second part of (5), this gives
\[
 U(R_\tau)F_D(t_\tau)\equiv
 r\tau\,\big[A(t(u))F_D(t(u))\big]_{\le M}(u_\tau)
                          \pmod{\pi^{M+1}}.                          \tag{6}
\]
Only a formal truncation at the origin appears on the right. The full function \(A\) vanishes at the actual first-shell root.

Multiplying (6) by \(\tau^{-M-1}\) and summing with the factor \(1/e\) keeps exactly the coefficient of degree \(M\), because \(M<e\). The original period normalization \(s=u/(6d)\) gives
\[
 e^{-1}\sum_\tau\tau^{-M-1} U(R_\tau)F_D(t_\tau)
   \equiv \pi^M r^{M+1}\frac{H_D(M)}{M!(6d)^M}
                              \pmod{\pi^{M+1}}.                      \tag{7}
\]
All factors besides \(\pi^M\) on the right are units under the hypothesis of (3), giving (3) by (4).

### An explicit progression and density one

The [exact weight-26 certificate](../notes/2026-12-08-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md) gives \(H_D(12)=348136901387680204800\ne0\). This fixed number is a unit outside finitely many primes. Take \(M=12\) and \(a=13\) in (3). If \(13\nmid p+1\), the character is an actual coefficient conjugate, so the original value in (1) is nonzero. Its conjugate in (3) has valuation exactly \(13/(p+1)\).

More generally, the [auxiliary-prime Katz nonvanishing theorem for this family](../notes/2026-12-08-simultaneous-eventual-nonvanishing-of-the-two-moving-central-hecke-values-at-one-auxiliary-prime.md) gives \(H_D(M)\ne0\) for all sufficiently large \(M\in6\mathbf Z_{>0}\). Choose any sufficiently large fixed prime \(\ell\equiv1\bmod6\) and use \(M=\ell-1\). All sufficiently large inert primes with vanishing in (1) would have to satisfy \(p\equiv-1\bmod\ell\), by (2)–(7); the exceptional exclusions, including primes dividing the nonzero fixed algebraic scalar, are finite for this \(\ell\). By the prime number theorem in arithmetic progressions and the Chinese remainder theorem the upper density of this exceptional set **relative to inert primes** is at most \(1/(\ell-1)\). Such \(\ell\) are arbitrarily large, proving relative density zero of the vanishing set. Equivalently one can impose any finite list of these congruences simultaneously. This deduction requires no uniform estimate for the exceptional primes as \(\ell\) increases.

The original place satisfies \(v_p(6fp L_K(\bar\phi\xi_p,1)/\Omega)\ge d_p+1/(p+1)\), where \(d_p\) is the order of the original signed function. The conjugation used in (1) preserves complex nonvanishing; it can move that place to a different prime over \(p\). Formula (7) therefore proves characteristic-zero nonvanishing of the original weight-two companion on a density-one set. It does not bound \(d_p\) there.
