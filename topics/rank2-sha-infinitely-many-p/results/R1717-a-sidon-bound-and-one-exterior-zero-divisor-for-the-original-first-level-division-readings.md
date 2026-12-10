# R1717 — A Sidon bound and one exterior zero divisor for the original first-level division readings

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-sidon-bound-and-one-exterior-zero-divisor-for-the-original-first-level-division-readings.md)。以下保留全部证明正文。

# Sidon bounds and a common zero divisor for the exterior primes of the actual first-level division readings

For every sufficiently large ordinary study prime \(q=\pi a\) of \(K=\mathbf Q(\sqrt{-3})\), the [complete first-level expression](../notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md) uses \(\Gamma_a(U)=-q Z(U)\) for each \(0\ne U\in E_1[a]\), with \(E_1:y^2=x^3+1\). Fix any good rational prime \(\ell>3\) different from \(q\), and one common embedding into \(\overline{\mathbf Q}_\ell\). The reduction of each prime-to-\(\ell\) torsion subgroup is injective. The value \(Z(U)\) is integral there: it equals \(-\Gamma_a(U)/q\), and the denominator in the second-to-first jet ratio defining \(\Gamma_a\) is a unit in a good local frame. Use the same notation for reduced points and write \(\bar Z(U)\) for the reduced reading. Let
\[
              S_{\ell,a}=\{0\ne U\in E_1[a]:\bar Z(U)=0\}.
\]

For every \(R\ne O\) in this cyclic group there is at most one **unordered** pair \(P,Q\in S_{\ell,a}\) such that \(P+Q=R\), allowing a double. In fact the reduced zeta addition law gives
\[
          \bar Z(R)=\bar Z(P)+\bar Z(Q)
                       +\frac{y(P)-y(Q)}{x(P)-x(Q)}.
\]
The elliptic slope is taken to be the tangent slope at a double. Opposite pairs are excluded by \(R\ne O\). Thus the chord or tangent must be the unique affine line of slope \(\bar Z(R)\) through \(-R\). Its three intersection points with the cubic, counted with multiplicities, determine the required unordered pair. Since \(S_{\ell,a}\) is stable under negation, if \(m=|S_{\ell,a}|\) then
\[
                         m(m-1)\ \le\ 2(q-1).                         \tag{1}
\]
The exception at sum zero is essential. In addition \(\Gamma_a(U)\) and \(\Gamma_a(2U)\) have disjoint prime divisors among these good exterior places. Indeed
\[
             2\Gamma_a(U)-\Gamma_a(2U)
                       =q\,J_2(U)/2=3q\,x(U)^2/(2y(U)).
\]
The expression on the right is a unit: reduction of \(U\) avoids \(O\), the order-three locus \(x=0\), and the order-two locus \(y=0\). The identity uses exactly \(J_2=D\log\psi_2=3x^2/y\) with the given invariant differential.

Both the six rotations and the arithmetic Frobenius at the chosen prime of \(K\) over \(\ell\) preserve the zero set. Write \(\alpha_\ell\) for its scalar on \(E_1[a]\), including the residue-degree-two Frobenius at an inert exterior prime. A nonempty zero set therefore requires
\[
 \#\langle\mu_6,\alpha_\ell\bmod a\rangle
       \le \frac{1+\sqrt{\,1+8(q-1)\,}}2,\qquad
               2\bmod a\notin\langle\mu_6,\alpha_\ell\bmod a\rangle .
\tag{2}
\]
Consequently the number of possible residues of this Frobenius scalar among the \(q-1\) classes is at most \(O(\sqrt q\,\tau(q-1))\), by counting the elements in the cyclic group by order. This is a restriction on the arithmetic support of the original readings. It does not estimate their total external valuations by itself.

## One divisor for all study primes at a fixed exterior place

On the good \(\mathbf F_\ell\)-model put \(D=d/\omega\), and let \(H_\ell\) be the Hasse scalar in \(D^\ell=H_\ell D\), with \(H_\ell=0\) at a supersingular prime. At every nonzero prime-to-\(\ell\) torsion point \(V\) one has
\[
              \bar Z(V)^\ell-H_\ell\bar Z(V)
                                =(D^{\ell-2}x)(V).                   \tag{3}
\]
Here \(Z(V)\) is defined by the same reduced complex zeta marking. It is integral at \(\ell\); this follows, for example, from the division-jet formula with the order of \(V\) as an integer multiplier prime to \(\ell\).

To prove (3) first consider any positive \(n\) prime to \(\ell\). In the rational function field of the special fiber,
\[
 J_n^\ell-H_\ell J_n
       =n\big((D^{\ell-2}x)\circ[n]-n D^{\ell-2}x\big).             \tag{4}
\]
The derivative of the difference is zero: \(DJ_n=n^2(x-x\circ[n])\) and \(D^{\ell-1}x-H_\ell x\) is constant. For the latter assertion its derivative is zero, so it is an \(\ell\)-th power with only a possible pole of order at most \(\ell+1\) at \(O\). An \(\ell\)-th root could have at most one simple pole there, hence is constant. This allows the constant to be nonzero in the supersingular case. At a nonzero \(n\)-division point the leading coefficients of order \(-\ell\) in (4) agree because the leading coefficient of \(D^{\ell-2}x\) is \((-1)^{\ell-2}(\ell-1)!=1\). The same comparison at \(O\) has coefficient \(1-n^2\) on each side. Thus the difference in (4) is an \(\ell\)-th power with all pole orders less than \(\ell\), hence is constant, and oddness makes it zero. Choose \(n=1\bmod\mathrm{ord}(V)\) with \(n\ne0,1\bmod\ell\). The characteristic-zero identity \(J_n(V)=n(1-n)Z(V)\) then yields (3).

The function \(D^{\ell-2}x\) has one pole of order exactly \(\ell\), at \(O\). Every zero reading from every \(S_{\ell,a}\), for both split rays and all ordinary study primes \(q\ne\ell\), therefore lies in this **same divisor of degree \(\ell\)**. Distinct rays and distinct prime orders contribute disjoint reduced points. In particular
\[
                 \sum_{q\ne\ell}\ \sum_{a\mid q}^{\rm two\ split\ rays}
                                     |S_{\ell,a}|\le\ell .             \tag{5}
\]
The sum is for ordinary study primes and their nonzero marked points only. The two nonzero points fixed by the order-three rotation and the three nonzero points of order two already give five zeros of that divisor: their reduced zeta values vanish by rotation or by oddness. They can be removed on the right when \(q>3\).

There is an effective restriction even without computing the divisor. If \(d_\ell=\#\langle\mu_6,\alpha_\ell\bmod a\rangle/6\), then \(6d_\ell\le\ell-5\) and \(\alpha_\ell^{d_\ell}\) is a sixth root modulo \(a\). For a split exterior prime choose the actual CM Frobenius generator of complex norm \(\ell\); taking the norm of the nonzero difference from the corresponding sixth root gives \(q\le(\ell^{d_\ell/2}+1)^2\). For an inert exterior prime the square Frobenius on \(E_1\) is the rational scalar \(-\ell\), giving \(q\le(\ell^{d_\ell}+1)^2\) by the same argument. These bounds concern a single common exterior place and the full original Galois orbit in (5). They allow high valuations at the remaining possible places.
