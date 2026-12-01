# A single finite-field Hecke test for the complete signed Hilbert-class first moments

**已证明。** 对一条正密度研究素数子列，每个充分大的 \(p\) 有 \(\gg p^{p/2}\) 个不同的最大虚二次整环，使算术 Frobenius 在整个 CM 类多项式的每条轨上恰有阶 \(p\)。下述定理在一个 \(\mathbf F_p\) 代数内同时处理所有轨、两个实际 \(32\) 标记、原 \(137\) 属特征以及全部未分歧一次导数。坏情形强迫原互反函数属于真实水平 Hecke 算子像之和。尚未证明对无穷多个 \(p\) 有一个 CM 包违反这一包含式。

## 1. Using the study prime as the horizontal prime

Take \(p\equiv7\bmod8\) with \((p/137)=1\), omitting the fixed finite exceptions for the elliptic quotient and reciprocity law. For positive \(B<p^{p/2}\) impose \(B\equiv0\bmod4\), \(p\nmid B\), and \(v_{137}(B^2-p^p)=1\). One fixed progression modulo \(4\cdot137^2\) for each \(p\) suffices for the first and third requirements, since the two roots modulo 137 are simple. Removing multiples of \(p\) still gives \(\gg p^{p/2}\) choices. Put \(K=\mathbf Q(\sqrt{B^2-p^p})\). Its fundamental discriminant \(D\) is \(1\bmod8\), because \(B^2-p^p\equiv1\bmod8\) and the removed square is odd. The prime 137 ramifies once, and \(p\) splits because the radicand is a nonzero square modulo \(p\). Thus \(\gamma=\chi_{137}|_{G_K}\) is the original unramified genus character, with \(\gamma(\mathfrak l_2)=1\) for each prime over 2.

The integral element \(B+\sqrt{B^2-p^p}\) has norm \(p^p\) and trace prime to \(p\). Its ideal is precisely the \(p\)-th power of one of the two primes over \(p\). Each \(K\) occurs for at most one positive \(B\), by uniqueness up to sign and conjugation of a generator for these two ideals, since \(137\mid D\) excludes extra units. If a prime over \(p\) is principal then a nonreal integer of norm \(p\) gives \(|D|\le4p\). Discarding these \(O(p)\) fields makes the class \(s=[\mathfrak p]\) of exact order \(p\). The study-prime restrictions define a positive-density progression union by Dirichlet. No assertion about the exponent or the rank of the rest of \(\operatorname{Pic}(\mathcal O_K)_p\) is needed.

## 2. The ordinary packet and its actual two flags

Let \(G=\operatorname{Pic}(\mathcal O_K)\), \(h=|G|\), and
\[
 A=\mathbf F_p[J]/(\overline H_D(J)).
\]
After fixing the residual embedding and the CM type, the geometric spectrum of \(A\) is a \(G\)-torsor. Indeed the reductions of maximal-order CM curves here are ordinary. An ordinary elliptic curve has a unique canonical lift, and the full split \(p\)-adic CM order forces the lifted connected–étale extension to split: its two idempotents split the associated \(p\)-divisible group. Thus none of the characteristic-zero \(j\)-labels collide. The prime-to-\(p\) ideal kernels are carried through reduction, and the connected prime above \(p\) acts by relative Frobenius. Number the geometric labels by \(g\in G\) so that arithmetic Frobenius acts by \(g\mapsto sg\), choosing the prime convention accordingly. All factors of \(\overline H_D\) over \(\mathbf F_p\) therefore have degree exactly \(p\). The harmless inverse change of \(s\) changes the corresponding Artin convention throughout.

Choose \(\mathfrak l_2\) above 2 and let \(P_g^+\) and \(P_g^-\) be the two actual \(X_0(32)\) labels over \(j_g\) with kernel annulling \(\mathfrak l_2^5\) and \(\bar{\mathfrak l}_2^5\), respectively. Use the degree-one elliptic parametrization of \(X=X_0(32)\) based at infinity, and the newform \(f=\eta(4z)^2\eta(8z)^2\) normalized by \(a_1=1\). Its elliptic target is supersingular at \(p\equiv7\bmod8\), while the input labels are ordinary canonical lifts. By Buium–Poonen, Theorems 3.5 and 3.17(ii), the residual detector is the actual function
\[
 U=\theta^{p-2}\bar f/\bar E_{p-1}^{\,p}.
\]
It is defined over \(\mathbf F_p\) on \(X_0(32)^{\rm ord}\) by its rational \(q\)-expansion and trivial diamonds, using the rational cusp on \(X_0(32)\). Equivalently, lift a cyclic mark to \(X_1(32)\) and use their formula, which is independent of the choice of generator. The excluded elliptic labels \(j=0,1728\) do not occur in this CM packet because \(D\) is maximal with \(137\mid D\). Write \(U_\pm(g)=U(P_g^\pm)\) and \(F=U_+-U_-\) in \(A\). A nonzero BP sum rules out divisibility by \(p\) of the corresponding original point already over the completed unramified local field, hence also over the global class field. The local implication in this direction suffices.

With the quotient-by-ideal action and \(a=[\mathfrak l_2]\), \(W_{32}P_g^+=P_{ga^5}^-\). The Fricke involution acts as minus one on the Jacobian: this also follows at once from \(\eta(-1/z)=(-iz)^{1/2}\eta(z)\) in the displayed newform. The cusp displacement is torsion. Applying BP to each pair gives \(U_-(ga^5)=-U_+(g)\). Complex conjugation of the principal marked CM point exchanges the two flags. Thus expansion of the actual \(D_\tau\,2(1-c)\) after the complementary trace uses precisely \(2F(g)\); the old fixed integer \(b\) killing the full genus trace multiplies this by \(b\). In particular the true relation \(\sum_g\gamma(g)F(g)=0\) gives \(\sum_g\gamma(g)U_+(g)=0\), since \(\gamma(a)=1\) and \(p\) is odd. For any additive \(d:G\to\mathbf F_p\), reindexing the negative flag produces \(5d(a)\sum_g\gamma(g)U_+(g)=0\) and leaves twice the positive-flag moment. This accounts for the change of flag even when the \(2\)-ideal has a nonzero \(d\)-value.

## 3. An Artin–Schreier coordinate with one global ambiguity

For \(u\in G\) let \(T_u f(g)=f(gu)\). There is a genus function \(\Gamma\in A^\times\) taking value \(\gamma(g)\) after fixing the principal label; it descends since \(\gamma(s)=1\). Given \(d:G\to\mathbf F_p\), choose \(\alpha\in\overline{\mathbf F}_p\) with \(\alpha^p-\alpha=d(s)\). The formula
\[
 \eta_d(g)=d(g)+\alpha
\]
defines an element of \(A^{\ker d}\) because \(\eta_d(sg)=\eta_d(g)^p\). It satisfies \(T_u\eta_d-\eta_d=d(u)\), and these *simultaneous* equations determine \(\eta_d\) up to one constant in \(\mathbf F_p\). This includes \(s\in pG\), in which case \(d(s)=0\) even for a genuine derivative in a larger cyclic summand. Solving the single Frobenius equation factor by factor would leave separate constants.

The original full first moment up to the fixed factor \(2b\) is the finite étale trace
\[
 m_d=\operatorname{Tr}_{A/\mathbf F_p}(\Gamma\eta_d F)
     =[J^{h-1}]\left(\overline H_D'(J)\Gamma\eta_d F\bmod\overline H_D(J)\right).
\]
The extra \(\alpha\) multiplies the zero full genus trace. The coefficient formula follows by Lagrange interpolation at all simple roots. It requires neither a Hall idempotent nor division by \(h\). Translating the chosen principal label changes \(\eta_d\) by a constant and \(\Gamma\) by at most sign, preserving the test. For each nonzero \(d\), this trace is the derivative along an actual cyclic factor with the full complementary trace: write \(G_p\) as a product of cyclic factors, select a factor of least exponent on which \(d\) is nonzero, scale its generator to \(d=1\), and subtract its multiples from the other generators. Smaller factors already have \(d=0\); on larger ones the subtraction preserves their orders and is triangular invertible. The remaining factors are all traced. The descended point and applicable Selmer test then use the Tate and ring-prime comparisons in the moving Hilbert-class result. The double-trace formula is additionally available for a derivative specifically aligned with \(s\). [Original two flags, full signed genus trace, auxiliary sections and Selmer comparison](R1082-e137-moving-maximal-cm-horizontal-two-cycle-and-hilbert-derivative.md)

## 4. Eliminating the discrete logarithms altogether

For each rational prime \(\ell\nmid 2\cdot137pD\) split in \(K\), let \(L_\ell\) be the sum of the values at the two *maximal-order horizontal* \(\ell\)-neighbors. Over the class algebra its row above a root \(j\) consists exactly of the two horizontal endpoints common to \(\Phi_\ell(j,Y)\) and \(\bar H_D(Y)\). Every other subgroup gives endomorphism conductor \(\ell\). If the two ideal classes give the same endpoint, count that endpoint twice; a squarefree gcd alone would lose this multiplicity. The result is an \(\mathbf F_p\)-linear operator, \(T_u+T_{u^{-1}}\) for \(u=[\mathfrak l]\). Its sign \(\gamma_\ell=(137/\ell)\) needs no choice of the prime over \(\ell\).

The simultaneous equalities \(m_d=0\) for all \(d\) are equivalent, in the presence of the proved genus trace zero, to
\[
 \boxed{\quad F\ \in\ \sum_{\ell\,{\rm split}}\operatorname{im}
              (L_\ell-2\gamma_\ell)\ \subset A .\quad}
\]
Indeed the trace pairing on the finite étale algebra is perfect, \(T_u^*=T_{u^{-1}}\), and multiplying by \(\Gamma\) conjugates each signed operator to \(\gamma_\ell(L_\ell-2)\). Every inverse pair in \(G\) occurs at such rational split primes, by Chebotarev in the Hilbert class field over \(\mathbf Q\). For \(I\) the augmentation ideal in \(\mathbf F_p[G]\), the ideal generated by all \(T_u+T_{u^{-1}}-2\) is \(I^2\): each generator is \(T_{u^{-1}}(T_u-1)^2\), and modulo all these squares, expanding \((T_uT_v-1)^2\) gives \(2(T_u-1)(T_v-1)=0\). After base change to the geometric labels, a function annihilated by \(I^2\) has constant first differences, which define an additive character. Descent over \(\mathbf F_p\) is exactly the construction of \(\eta_d\) above, since a \(G\)-invariant function in \(A\) is in \(\mathbf F_p\). Thus the orthogonal complement of the signed image is precisely the span of \(\Gamma\) and all \(\Gamma\eta_d\). Its dimension is \(1+\dim_{\mathbf F_p}G/pG\). The displayed criterion can use \(U_+\) in place of \(F\), by §2.

This test involves the physical BP function and only unoriented spherical correspondences on one completely specified finite algebra. A failure for some packet implies \(\Sha(E_{137}/\mathbf Q)[p^\infty]=0\) by the cited Selmer test. Determining such failures for infinitely many \(p\) still requires an arithmetic nonvanishing argument. The degrees of the individual irreducible factors and nonzero bare differences on one Frobenius orbit do not establish failure of the full image condition.

[Alexandru Buium and Bjorn Poonen, *Independence of points on elliptic curves arising from special points on modular and Shimura curves, II: Local results*, Theorems 3.5 and 3.17, equation (3.15)](https://math.mit.edu/~poonen/papers/local.pdf)
