# One classical Gaussian eigenform reads the complete logarithmically labelled Hilbert-class derivative to precision \(p^2\)

**已证明。** 对前文每个原 CM 包，带全部属迹的指定未分歧一次矩等于单一经典高权 Gaussian CM 新形式的真实 toric period 除以 \(p\) 后的剩余。保留全部理想类、原水平 \(32\) 标和 \(137\) 属角。若该周期的 \(p\)-进估值为一，原曲线 \(E_{137}\) 的 usual \(p\)-primary \(\Sha\) 为零。本文未证明无穷多个 \(p\) 满足估值为一。

Use the moving \(K,p,\mathfrak l_2,\gamma\) and \(d_K\) of the [canonical unramified label](R1082-a-canonical-arbitrarily-deep-unramified-anticyclotomic-label-on-the-moving-frobenius-packets.md), and let \(p^e=|\operatorname{im}\chi_{\log}|\). Here \(e\ge1\). Use the indicated unit-root embedding \(i:K\hookrightarrow\mathbf Q_p\) for the action of \(K\) on the Hodge line of the ordinary CM curves. If that orientation is interchanged, change the two logarithmic embeddings and the CM type together. With the quotient-by-ideal convention, write \(\mathfrak p_\beta\) for the prime in \((\beta)=\mathfrak p_\beta^{p^k}\). Since \(i(\beta)\) is a unit, the connected prime for this Hodge embedding is \(\bar{\mathfrak p}_\beta\). Thus the actual Frobenius class is \([\bar{\mathfrak p}_\beta]\), and its logarithmic label has the negative of the sign in formula (2) of the canonical-label construction. All class coordinates below use this same quotient convention. Put
\[
 w=(p^2-1)p^e,\qquad \kappa=2w,\qquad u=w/p^e=p^2-1.
\]

## 1. The unramified algebraic counterweight

For a fractional ideal \(\mathfrak a\) prime to \(p\), choose \(\mathfrak a^m=(\alpha)\) and define
\[
 \Lambda_w(\mathfrak a)=
 \exp_p\!\left(w\,\log_p(1+p)\frac{L(\alpha)}m\right)\in1+p\mathbf Z_p .
\]
The argument belongs to \(p\mathbf Z_p\) by the defining property of \(e\). A common multiple of exponents proves independence and multiplicativity on the group of ideals prime to \(p\). On a principal ideal \((v)\) prime to \(p\) it is exactly \(i(v)^w/\bar i(v)^w\), since both components are \(p\)-units and \(p-1\mid w\). Its values are algebraic: their \(m\)-th powers are \(i(\alpha)^w/\bar i(\alpha)^w\). After fixing the algebraic \(p\)-embedding it therefore gives an algebraic Hecke character of infinity type \((w,-w)\), unramified at every finite prime. For the last statement one can extend to any fractional ideal \(\mathfrak b=(v)\mathfrak a\) with \(\mathfrak a\) prime to \(p\) by multiplying by \(i(v)^w/\bar i(v)^w\); the principal identity proves independence, with no local level at \(p\). The normalized value on an ideal prime to \(p\) satisfies
\[
 \Lambda_w(\mathfrak a)^{-1}\equiv 1-pu\,d_K([\mathfrak a])\pmod{p^2},
 \qquad N(\mathfrak a)^{-w}\equiv1\pmod{p^2}.
 \tag{1}
\]
Here \(\log_p(1+p)/p\equiv1\bmod p\).

## 2. A single eigenform at level 32

Let \(\psi\) be the Gaussian Hecke character of the normalized weight-two form \(f=\eta(4z)^2\eta(8z)^2\) on \(X_0(32)\). Its conductor is \((2+2i)\), and its value on an ideal prime to 2 is the primary Gaussian generator. The form
\[
 f_\kappa=\theta(\psi^{\,\kappa-1})
\]
is a normalized holomorphic CM newform of weight \(\kappa\) and level 32. Indeed the finite primary unit character has order four, so its odd power has the same conductor, and its restriction to rational units gives the same quadratic character cancelling the Gaussian discriminant character. This keeps the trivial nebentype. At positive integers \(m\) prime to \(p\), every Gaussian generator in the theta sum is a unit of \(\mathbf Z_{p^2}\), since \(p\equiv7\bmod8\) is inert in \(\mathbf Q(i)\). Its \(\kappa\)-th power is \(1\bmod p^2\), since \(p(p^2-1)\mid\kappa\). Thus its \((\kappa-1)\)-st power is its inverse modulo \(p^2\). For each contributing ideal of norm \(m\), the inverse of the primary generator equals its conjugate divided by \(m\). Conjugation permutes the ideals together with the primary generators. For \(p\mid m\), every contributing ideal contains the inert prime \((p)\), so its term is a multiple of \(p^{\kappa-1}\). The same statements are valid at even indices, where both original theta series have zero coefficient. Altogether the full \(q\)-expansion gives
\[
 f_\kappa(q)\equiv f^{(-1)}(q)
   :=\sum_{p\nmid m}\frac{a_m(f)}m q^m \pmod{p^2}.
 \tag{2}
\]
The equality uses the actual Gaussian eigenform, not a choice of a classical lift of a mod-\(p\) system.

Let \(\Phi:X_1(32)\to X_0(32)=X\) be the elliptic parametrization based at infinity. Buium–Poonen, Theorems 3.5 and 3.17(ii), give an integral weight-zero function \(\Psi=\Phi^\dagger\) on the formal ordinary open in their statement. Its *integral* \(q\)-expansion there is \(f^{(-1)}(q)\) because \(X\) is supersingular at the study prime, hence is not a canonical lift. The first equivalence of Theorem 3.5 asserts that an integral combination of canonical-lift points mapping to a torsion point has \(\Psi\)-sum exactly zero in the unramified \(p\)-adic ring. The field \(F_0\) of their Definition 3.3 may be taken to be \(\mathbf Q\) for the elliptic target; the roots of unity for the level coordinate require only an unramified base extension. [Buium–Poonen, original article, §§3.3, 3.5, 3.6](https://math.mit.edu/~poonen/papers/local.pdf) [Original preprint, Theorem 3.22(ii) with the integral Fourier expansion](https://arxiv.org/pdf/0706.0566)

Let \(H=E_{p-1}\) be the normalized integral Hasse lift. Its Fourier expansion is \(1\bmod p\), and \(p\mid\kappa/(p-1)\). Equation (2) is therefore the congruence of equal-weight integral forms on the original ordinary open
\[
 f_\kappa\equiv\Psi\,H^{\kappa/(p-1)}\pmod{p^2}.
 \tag{3}
\]
For the required \(q\)-expansion principle here, work after unramified base change on the geometrically integral ordinary special fibre at the specified cusp. The difference first vanishes on that fibre by injectivity on the function field; divide by \(p\) using flatness, and apply the same fact a second time. This argument is valid on the standard open of the theorem, whose special fibre is the ordinary noncuspidal locus with \(j=0,1728\) removed. It applies at each marked point in the packet. One may take any generator of each marked \(32\)-subgroup to use \(X_1(32)\). Equation (3) is invariant under changing that generator modulo \(p^2\). The exact genus relation used below holds for every choice of lifts, by the torsion assertion for the fixed map \(\Phi\).

## 3. The complete linear toric period

For a class \([\mathfrak a]\in G\) choose an integral ideal representative prime to \(2\cdot137p\). Use the CM quotient map \(\varphi_{\mathfrak a}:E_{\mathcal O}\to E_{\mathfrak a}\) with analytic lattice \(\mathfrak a^{-1}\), and the actual marked flag \(E_{\mathfrak a}[\mathfrak l_2^5]\), giving \(P_{\mathfrak a}^+\). Fix an algebraic primitive differential \(\omega_1\) on the principal curve with Hasse value one in the residue field. Such a choice is obtained after finite unramified extension by scaling a primitive differential by a lift of a residue scalar; \(\bar{\mathbf F}_p\) contains the required \((p-1)\)-st root. Set \(\varphi_{\mathfrak a}^*\omega_{\mathfrak a}=\omega_1\). All these prime-to-\(p\) pullbacks are integral isomorphisms on differential lines; functoriality of the Hasse invariant under the prime-to-\(p\) isogeny gives \(H(P_{\mathfrak a},\omega_{\mathfrak a})\equiv1\bmod p\). Consequently its power in (3) is \(1\bmod p^2\) pointwise.

Form the sum in the chosen algebraic \(p\)-embedding
\[
 {\cal P}_w=\sum_{[\mathfrak a]\in G}
       \gamma(\mathfrak a)\,N(\mathfrak a)^{-w}
          \Lambda_w(\mathfrak a)^{-1}
          f_\kappa(P_{\mathfrak a}^+,\omega_{\mathfrak a}).
 \tag{4}
\]
This is an integral CM toric evaluation of a single classical form with its infinity-type counterweight. To check representative independence, for \(\mathfrak a'=(v)\mathfrak a\), the identification \(E_{\mathfrak a'}\to E_{\mathfrak a}\) is multiplication by \(v\), with pullback of \(\omega_{\mathfrak a}\) equal to \(i(v)\omega_{\mathfrak a'}\). Thus the term \(f_\kappa\) changes by \(i(v)^{2w}\), exactly cancelled by \(N(v)^{-w}(i(v)/\bar i(v))^{-w}\). The two flagged points match, and the genus is unchanged. Replacing \(\omega_1\) by another primitive differential with Hasse value one multiplies (4) by a unit congruent to one modulo \(p^2\) (the ratio has reduction in \(\mathbf F_p^\times\) and \(p(p-1)\mid\kappa\)).

The **integral** sum \(\sum_{\mathfrak a}\gamma(\mathfrak a)\Psi(P_{\mathfrak a}^+)\) vanishes. Indeed the corresponding original signed sum with both flags is torsion, and \(W_{32}\) on \(X\) is minus one plus a torsion translation. Its actual reindexing by \([\mathfrak l_2]^5\) has \(\gamma(\mathfrak l_2)=1\). Thus twice the positive-flag genus point is torsion, hence that point itself is torsion. Apply the integral part of Theorem 3.5 before reducing. Combining (1) and (3) now gives the precise first digit
\[
 \boxed{\qquad
 {\cal P}_w\in p\mathcal O,\qquad
 \frac{{\cal P}_w}{p}\equiv
     -u\sum_{g\in G}\gamma(g)d_K(g)\,U_+(g)
     =\sum_{g\in G}\gamma(g)d_K(g)\,U_+(g)
       \pmod p .
 \qquad}
 \tag{5}
\]
Here \(U_+\) is the original Buium–Poonen reduction, and the last equality uses \(u=p^2-1\). There is no division by a changing class number, a Gauss sum, or an automorphic period in (5). To return to the original \(2b(1-c)\) donor, the signed flag sum is twice the positive sum: the extra \(5d_K([\mathfrak l_2])\)-term multiplies its zero full genus trace. Thus the residual original donor is \(4b\,{\cal P}_w/p\) in the normalized BP coordinate. All relevant factors of \(G\), including other \(p\)-primary factors, enter the sum (4).

Equation (5) supplies an algebraic eigenperiod carrying the original first moment, with its exact \(p\)-cost. Its valuation for infinitely many study primes has not been determined.
