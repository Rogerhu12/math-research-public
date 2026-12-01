# A nondivisible full rank-one genus point on deep Frobenius norm shells

**已证明。** 存在正密度的 \(p\equiv7\bmod8,\ (-7/p)=(p/137)=1\)。对每个这样的充分大研究素数和每个充分可除的正整数 \(k\)，存在
\[
 p^{p^k}=B^2+959\,s f^2,\qquad
 4\mid B,\quad p\nmid B,\quad (959,sf)=1,
\]
其中 \(s>0\) 平方自由，且 \(X_0(32)\) 在最大整环 \(\mathcal O_{\mathbf Q(\sqrt{-959s})}\) 上的完整 \(\chi_{-959}\) 属和，经真实负号投影后在全 Hilbert 类域中不被 \(p\) 整除。这里 \(959=7\cdot137\)。这是与原 \(137\) 属共享 \(K\) 及两支 \(32\) 标记的秩一参考。该选择仍须另行控制 \([{\mathfrak p}]\) 的精确阶、规范对数首位、固定四元盘及原 \(137\) 属的一次导数。

## 1. A fixed cuspidal weight-two series

Set \(\vartheta(z)=\sum_{u\in\mathbf Z} q^{u^2}\). Tunnell's odd-input eigenform
\[
 g(z)=\eta(8z)\eta(16z)\vartheta(2z)
     =\sum_{m\ge1} b(m)q^m\ \in S_{3/2}(\Gamma_0(128))
\]
has trivial character, \(b(1)=1\), integral coefficients and Shimura lift the newform attached to \(E_1:y^2=x^3-x\). The Fourier coefficient at a squarefree positive odd \(s\) measures \(L(E_s,1)\); the same proportionality constant occurs for every such \(s\), with \(\sqrt{s}L(E_s,1)=b(s)^2L(E_1,1)\). Here \(E_s\) is the quadratic twist. [Tunnell, *A classical Diophantine problem and modular forms of weight \(3/2\)*, Theorems 2 and 3](https://doi.org/10.1007/BF01389327)

Twist \(g\) by the principal Dirichlet character modulo 959, thereby keeping precisely the coefficients prime to 959, and call the result \(g^\circ\). The twist is a cusp form at a fixed level with no level primes outside \(2,7,137\). This follows also from the finite additive translates giving coefficient depletion. The product
\[
 F(z)=\vartheta(16z)\,g^\circ(959z)=\sum_{M\ge1} A(M)q^M
\]
is a weight-two cusp form on a fixed \(\Gamma_1(L)\) with the same level primes. Indeed the second factor vanishes at every cusp and the first factor is holomorphic at every cusp. In particular \(A(M)\) is an integer and \(|A(p)|\le C_F\sqrt p\) at primes outside the level by the weight-two Ramanujan bound. With \(b^\circ(t)=0\) for nonpositive, nonintegral or noncoprime arguments, one has the exact identities
\[
 A(p^v)=\sum_{4\mid B} b^\circ((p^v-B^2)/959),\qquad
 D_v=\sum_{\substack{4\mid B\\p\nmid B}}b^\circ((p^v-B^2)/959).
\]

## 2. Removing the \(p\)-divisible half-traces

Restrict to \(p\equiv7\bmod8,\ (-7/p)=(p/137)=1\). Thus \((959/p)=-1\) and \(a_p(E_1)=0\). For odd \(v\ge3\) the terms with \(B=pB'\) have ternary argument \(p^2t'\), \(t'=(p^{v-2}-B'^2)/959\). The half-integral Hecke recurrence gives
\[
 b(p^2t')\equiv-\left(\frac{-t'}p\right)b(t')\pmod p.
\]
If \(p\mid B'\), the right side is zero. For \(p\nmid B'\), the symbol is \((959/p)=-1\), so the contribution is \(b(t')\). The 959-depletion is preserved exactly. It follows that
\[
 D_1=A(p),\qquad D_v\equiv A(p^v)-D_{v-2}\pmod p.                 \tag{1}
\]

Write \(F\) as a finite algebraic linear combination of normalized weight-two newforms and their old translates. For \(p\nmid L\) and \(v\ge1\), only the translate by one contributes, so \(A(p^v)=\sum_i c_i a_i(p^v)\) with a fixed finite list of algebraic \(c_i\). Let \(L'\) be a common normal coefficient field containing \(i=\sqrt{-1}\); omit the finitely many primes ramified in it or dividing a denominator. Fix a place over \(p\), and write \(a_i\) for the reduction of \(a_i(p)\). The newform Hecke recurrence gives \(a_i(p^v)\equiv a_i^v\). Choose \(k\) to be a positive multiple of \(2[L':\mathbf Q]!\), so for \(n=p^k\) one has \(n\equiv1\bmod4\) and \(a_i^n=a_i\) for every \(i\). In (1) the contribution of each \(a_i\) to \(D_n\) is
\[
 S_n(a_i)=a_i^n-a_i^{n-2}+\cdots+a_i .
\]
If \(a_i^2\ne-1\), multiplication by \(1+a_i^2\) gives \(a_i^{n+2}+a_i\), so \(S_n(a_i)=a_i\), including \(a_i=0\). For \(a_i^2=-1\) all \((n+1)/2\) terms equal \(a_i\), with sum \(a_i/2\) in the residue field. Therefore
\[
 D_n\equiv A(p)-\tfrac12\sum_{\{i:a_i^2=-1\}}c_i a_i\pmod{\mathfrak p}.   \tag{2}
\]
At the chosen place the latter correction is the reduction of an element of the fixed finite set \(\mathcal S=\{\frac12\sum_i c_i e_i:e_i\in\{0,i,-i\}\}\), with the letter \(i\) inside braces denoting a square root of \(-1\). Let \(P\in\mathbf Z[T]\setminus\{0\}\) be a common integer denominator times the product of the monic minimal polynomials over \(\mathbf Q\) of the distinct elements of \(\mathcal S\). Excluding the prime divisors of that denominator, \(D_n\equiv0\bmod p\) implies \(P(A(p))\equiv0\bmod p\). No rationality of an individual correction is needed.

## 3. A genuine positive-density supply

For \(p_0=1103=12^2+959\), the only contributing half-traces are \(B=\pm12\): \(B^2\equiv144\bmod959\), and \(B^2\le1103-959=144\). The integer 1103 is prime by trial division by \(2,3,5,7,11,13,17,19,23,29,31\). It lies in the required ray since \(1103\equiv7\bmod8,\ 1103\equiv12^2\bmod7\cdot137\). Hence \(A(p_0)=2\).

There is a positive-density Chebotarev subset of this ray on which the integer \(A(p)\) avoids every integer root of \(P\). To see this, fix an auxiliary prime \(\ell\ne2,7,137,1103\) away from all the fixed coefficient denominators. The traces of the fixed newforms used above are the traces of the two-dimensional pieces of a single \(\ell\)-adic modular Jacobian \(J_1(L)\), after extending coefficients. Over the finite field extension recording the prescribed congruences on \(p\), Bogomolov's homothety theorem gives an open subgroup of scalar matrices in the Galois image on its full Tate module. Thus one can multiply the Frobenius at \(p_0\) by Galois elements trivial on this finite extension whose joint action on the Tate module is \(u\operatorname{Id}\), for infinitely many \(u\in 1+\ell\mathbf Z_\ell\). The trace combination becomes \(2u\). Select \(u\) outside the finite forbidden set and reduce the joint representation at a sufficiently large fixed \(\ell\)-power to distinguish this value from all the integer roots of \(P\). The resulting nonempty set of Frobenius elements contains a conjugacy class in a finite quotient and gives the claimed density. [Bogomolov, *Points of finite order on an Abelian variety*, Theorem 3](https://doi.org/10.1070/IM1981v017n01ABEH001329)

Among primes \(p\le X\) in this subset, at most \(O_F(\sqrt X\log X)\) can divide \(P(A(p))\). There are \(O_F(\sqrt X)\) possible integers \(a=A(p)\). For each one, \(P(a)\ne0\), and it has \(O_P(\log X)\) distinct prime divisors because its absolute value is bounded by a fixed polynomial in \(\sqrt X\). This removes a density-zero set. For every remaining prime, (2) ensures \(p\nmid D_{p^k}\) for every allowed \(k\).

## 4. Extraction at maximal order and the complete genus point

At least one summand of \(D_n\) is nonzero modulo \(p\). Take its positive half-trace \(|B|\), and write \(t=(p^n-B^2)/959=s f^2\) with \(s>0\) squarefree. One has \((t,959p)=1,\ t\equiv1\bmod8\). Thus \(s\equiv1\bmod8\), \(f\) is odd and all the local Hecke recurrences removing its prime squares are at good odd primes. Explicitly, for \(r^j\Vert f\) the multiplier in \(b(sf^2)=b(s)\prod C_{r,j}\) is integral, with
\[
 C_{r,0}=1,\quad C_{r,1}=a_r(E_1)-\left(\frac{-s}r\right),\qquad
 C_{r,j}=a_r(E_1)C_{r,j-1}-r C_{r,j-2}\quad(j\ge2).
\]
The same formula works for \(r\mid s\), with symbol zero. This is a coefficient identity, including when a coefficient vanishes. Consequently \(b(s)\not\equiv0\bmod p\).

Now \(D=-959s\equiv1\bmod8\) is a fundamental discriminant, both 7 and 137 ramify, and \(K=\mathbf Q(\sqrt D)=\mathbf Q(\sqrt{B^2-p^n})\) has its original two horizontal \(32\)-flags. Let \(Y_s\) be the complete, unaveraged genus point \(\sum_{a\in\mathrm{Pic}(\mathcal O_K)}\chi_{-959}(a)P_a^+\) on the fixed elliptic quotient of \(X_0(32)\), evaluated with origin at infinity. The other flag is its Fricke partner. Complex conjugation acts on \(Y_s\) as minus one modulo torsion because the Fricke eigenvalue is \(-1\) and \(\chi_{-959}(2)=1\). Hence \((1-c)Y_s\) lies on the fixed quadratic-twist line of \(E_{-959}\). This also follows directly from the two characters of the biquadratic genus field: after the negative projection the remaining Galois character over \(\mathbf Q\) is \(\chi_{-959}\).

Apply the explicit Gross–Zagier formula to \(D=-959s\) and \(D_1=-959\), using the same modular parametrization in both cases. Both unit indices are one and all primes of 32 split. The product of \(L\)-functions factors as \(L(E_{-959},z)L(E_s,z)\). The fixed curve \(E_{-959}=E_{959}\) has analytic rank one, as proved for this curve in [the integral negative Heegner line](R1082-integral-negative-heegner-line.md) from the non-torsion Heegner point of discriminant \(-959\); \(L(E_1,1)\ne0\). The ratio of the heights of the two complete genus points is therefore \(\sqrt{s}L(E_s,1)/L(E_1,1)=b(s)^2\). The Néron–Tate height in the formula is over a quadratic field in both cases, hence uses the same absolute height factor. The negative projection multiplies both heights by four, up to the irrelevant torsion translations. On the fixed rational rank-one line this gives \((1-c)Y_s=\pm b(s)(1-c)Y_1\) modulo torsion. The same conclusion holds under the fixed rational \(2\)-isogeny between the optimal quotient and \(E_1\). [Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Theorem 1.1](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)

Exclude the finitely many primes dividing the fixed nonzero point index of \((1-c)Y_1\) or the fixed torsion and isogeny orders. The complete point is then nondivisible by \(p\) on its fixed negative line. It remains nondivisible over the entire Hilbert class field \(H_K\). Indeed the genus field \(K\mathbf Q(\sqrt{-959})\) is contained in \(H_K\), which is unramified at \(p\), since \(p\) splits in \(K\) and \(H_K/K\) is unramified. The good supersingular curve \(E_1/\mathbf Q_p\) has no \(p\)-torsion over unramified extensions (the two tame inertia characters have niveau two). Hence \(E_1[p](H_K)=0\). A \(p\)-division point in \(H_K\) of a point rational over \(\mathbf Q(\sqrt{-959})\) would be unique there; this extension is Galois over the fixed quadratic field, so the division point would already be defined there. The quadratic eigenspace decomposition is integral at odd \(p\).

Finally \(\beta=|B|+\sqrt{B^2-p^n}\) generates the \(n\)-th power of one prime over \(p\). The construction proves neither that this prime class has order exactly \(n\) nor that \(2|B|\) is non-Teichmüller modulo \(p^2\). The squarefree \(s\) here may contain Gaussian-inert primes. The period on the other \(7\)-component and nonvanishing of the supersingular local logarithm of the fixed reference point impose further conditions. The theorem concerns global nondivisibility of the complete rank-one reference point on the actual norm shell.
