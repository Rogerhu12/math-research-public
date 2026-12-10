# R1707 — Algebraic integer expansions of the complete ordinary tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-algebraic-integer-expansions-of-the-complete-ordinary-tangent-with-its-original-first-level-marks.md)。以下保留全部证明正文。

# Algebraic-integer expansions of the complete ordinary tangent with its original first-level marks

Use the [fixed ordinary kernel](../notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md) with \(q=\pi a,\ d=90,\ C=s^dR,\ R=P_{225}(x^3)\), \(k_1=\eta_\pi/a\). At every nonzero \(U\in E_1[a]\) write \(\Gamma(U)=-qZ(U)\). Its native reduction \(\gamma(U)\) is the nonzero additive coordinate satisfying \(\gamma(U)^q=H\gamma(U)\) with \(H=a\bmod\pi\). Recall the fixed coefficients
\[
 A_0=R,\quad A_1=-DR/d,\quad
 A_k=-\big(DA_{k-1}+(k-1)xA_{k-2}\big)/d.
\]
The two expansions below compute the same complete tangent \(m_\pi\). The first keeps the half-factorial Archimedean order of the translated section. The second takes its coefficients in the original field by summing the entire Galois orbit.

## Teichmüller centers and individual integral coefficients

At the fixed native place take the genuine Teichmüller lift
\(\epsilon_U=[\gamma(U)]\). It satisfies \(\epsilon_U^{q-1}=[H]\), so all \(\epsilon_U\) have order dividing \((q-1)^2\). For each \(k\ge1\) define
\[
 B_k(U)=\epsilon_U^{-k}s_a(U)^d
       \sum_{j=0}^k(-1)^j {k\choose j}q^j
                  (\epsilon_U-\Gamma(U))^{k-j}A_j(U).
\]
Then
\[
        \frac{\log(1+q)}{k_1}m_\pi
                  =-\sum_{k\ge1}\frac1k\sum_{0\ne U\in E_1[a]}B_k(U).
\tag{1}
\]
Each \(B_k(U)\) is an algebraic integer outside a fixed finite set of rational primes independent of \(q\). This includes integrality at **both** primes of \(q\) under every conjugation. At the chosen native embedding \(v_\pi B_k(U)\ge k\). There is a fixed integer \(D_0>0\), supported only on the exceptional primes, such that \(D_0^{k+1}B_k(U)\) is an algebraic integer at all places. For every complex embedding,
\[
      \log^+\left|\sum_U B_k(U)\right|
        \ \le\ k\log q+\tfrac12 k\log(k+1)+O(k+\log q),              \tag{2}
\]
with a constant from the fixed original section and its finitely many old conjugates.

For (1), in the exterior kernel \(R\log Z-\sum_{j\ge1}A_j/(jZ^j)\) put
\[
              c_U=Z(U)+\epsilon_U/q=(\epsilon_U-\Gamma(U))/q.
\]
This element is integral in the chosen native embedding. Expansion in \((Z-c_U)^{-1}\) changes the coefficients \(A_k\) to
\(\sum_{j=0}^k{k\choose j}(-c_U)^{k-j}A_j\). This follows by expanding the \(Z\)-derivative, then matching the constant term at infinity. At the actual \(Z=Z(U)\), \(Z-c_U=-\epsilon_U/q\) has zero native logarithm; both Laurent expansions converge. Substitution gives precisely (1), including the sign \((-1)^j\).

At every good place away from \(q\) the point \(U\) reduces away from the origin, the true marked sigma has integral model norm, and all the \(A_j(U)\) are integral. The ratio of jets \(\Gamma(U)=(D^2\psi_a)/(2D\psi_a)(U)\) is also integral away from the fixed bad primes, since the division kernel is étale there. At the native prime \(\Gamma\) is a unit and all terms are integral; the specified Teichmüller matching gives the stronger \(q^k\) valuation. At the opposite prime the formal parameter of \(U\) has valuation \(1/(q-1)\). The sigma function is the ordinary integral sigma with unit linear term, so \(v_a s_a(U)=1/(q-1)\) and \(v_a Z(U)=-1/(q-1)\) by its invariant logarithmic derivative. Thus \(v_a\Gamma(U)=1-1/(q-1)>0\). In the fixed affine model \(R\) has pole order \(84\); by induction \(A_j\) has pole order at most \(84+j\) with integral Laurent coefficients at this good prime. Hence
\[
                 v_a(q^j s_a(U)^d A_j(U))
                          \ \ge\ j+(6-j)/(q-1)\ \ge 0.
\]
This proves the claimed variable-prime integrality, including after conjugating all the inputs. Teichmüller matching at the selected place does not impose \(q^k\)-divisibility at all its conjugates.

At each of the finitely many other primes make a fixed extension of potential good reduction. The marked line has the bounded norms of its rigidified good model, up to one fixed change of invariant differential. A point of order \(q\) still avoids the origin there. One fixed power of a local uniformizer makes the old \(R\), \(x\), the invariant derivation and \(1/d\) integral on the affine complement of the origin. Recursion then gives a linear bound on the loss for \(A_j(U)\). For \(\Gamma(U)\) normalize the division function by a vertical factor on the good model; this factor cancels from its jet ratio. The horizontal divisor has a simple zero at \(U\) with unit derivative for a good invariant parameter, since the isogeny's degree \(q\) is a local unit. Change of invariant differential and the denominator two cost fixed factors. This gives the stated \(D_0^{k+1}\) uniformly.

Finally let \(C_{a,U}(z)\) be the actual translated section in the ordinary reduced marking. Its constant is \(C_a(U)\), and its fixed complex-translation formula gives \(|C_{a,U}(z)|\le C_0\exp(d|z|^2/(2A_\Lambda))\) uniformly in all true marks and their conjugates. The exponent is obtained by cancelling the real cross term of the translated Gaussian. By the Borel identity for \(A_j\) in the fixed-kernel source, including the \(j=0\) term,
\[
                \sum_{k\ge0}B_k(U)t^k/k!
                      =e^t C_{a,U}\big(qt/(d\epsilon_U)\big).
\tag{3}
\]
Indeed the change of center multiplies the generating function by \(e^{-c_U t}\); its exponent in the true translated frame was \(tZ(U)\). This proves (3) after the scaling \(-q/\epsilon_U\). Cauchy's inequality with radius proportional to \(\sqrt{k+1}/q\), and the \(q-1\) points, give (2).

## An expansion in the original orbit field

There is also a simultaneous native construction requiring no auxiliary cyclotomic field and no choice of Teichmüller embedding. Set
\[
         T_U=\Gamma(U)^{q-1}/a-1,\qquad
         e_k=\lceil k/(q-1)\rceil,\qquad r_k=e_k(q-1)-k .
\]
All \(T_U\) are integral outside the fixed exceptional primes. They are in \(q\mathcal O\) at every place over the chosen prime \((\pi)\), since \(\gamma^{q-1}=H\). At \(a\), the valuation of \(\Gamma^{q-1}/a\) is \(q-3>0\). In the formula below every sum over \(U\ne O\) is the original complete Galois orbit sum. With \(C_a(U)=s_a(U)^d R(U)\), one has
\[
\begin{split}
 \frac{\log(1+q)}{k_1}m_\pi
 &=\frac1{q-1}\sum_{b\ge1}\frac{(-1)^{b+1}}b
                       \sum_U C_a(U)T_U^b\\
 &\quad+\sum_{k\ge1,\ b\ge0}
 \frac{(-1)^{k+1+b}}k {e_k+b-1\choose b}
    \frac{q^k}{a^{e_k}}
        \sum_U s_a(U)^d A_k(U)\Gamma(U)^{r_k}T_U^b .                \tag{4}
\end{split}
\]
The fixed zero augmentation removes the common \(\log_\pi a\) from \((q-1)\log_\pi\Gamma(U)=\log_\pi a+\log(1+T_U)\). Inverting \(\Gamma^k\) via \(\Gamma^{r_k}/(a^{e_k}(1+T_U)^{e_k})\) proves the second line. Native valuations grow at least as \(b-v_q(b)\) in the first line and \(k+b-v_q(k)\) in the second, so summation and truncation to any prescribed precision are legitimate. Each inner sum with its indicated \(q^k/a^{e_k}\) factor has integral terms outside the fixed exceptional primes. At the opposite place its valuation there is at least
\[
 k-e_k+(6-k)/(q-1)+r_k(1-1/(q-1))=e_k(q-3)+6/(q-1)\ge0.
\]
At other good places this follows as before. Each complete coefficient lies in the field of the original section and marking data fixed under the opposite ray action, in \(K\) for \(C\). This follows by permuting \(U\) in the full sum, since \(\Gamma(U)\), \(s_a(U)\) and the invariant differential have their original equivariant normalizations.

A truncation of (4) has only the explicit integer denominators \(q-1,b,k\) outside the fixed model exceptions; multiplication by \(q-1\) clears the prefactor once. The use of powers \(\Gamma^{q-1}\) is an arithmetic cost of this construction and affects its Archimedean height. Formula (2) concerns (1), whose stronger Archimedean bound comes with the stipulated native Teichmüller marking. Both formulas preserve the same derivative in all native precisions.
