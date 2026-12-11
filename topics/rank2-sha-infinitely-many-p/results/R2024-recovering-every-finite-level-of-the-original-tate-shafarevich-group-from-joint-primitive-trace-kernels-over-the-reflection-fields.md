# R2024 — Recovering every finite level of the original Tate–Shafarevich group from joint primitive trace kernels of Mordell–Weil rank one over their order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-recovering-every-finite-level-of-the-original-tate-shafarevich-group-from-joint-primitive-trace-kernels-over-the-reflection-fields.md)。以下保留全部证明正文。

# Recovering every finite level of the original Tate–Shafarevich group from joint primitive trace kernels of Mordell–Weil rank one over their order

Fix a sufficiently large good inert prime \(p\) and \(C:y^2=x^3+225\) as in [the order formula for one reflection trace kernel](../notes/2026-12-11-the-eventual-order-of-the-whole-usual-primary-group-of-the-primitive-trace-kernels-over-the-reflection-fields.md). We work over \(\mathbf Q\), with the rank-two real deformation \(\mathcal T\) over \(R=\mathbf Z_p[[Z]]\), where \(Z=\delta T/(2+T)\), \(\delta^2=-3\), and \(T=\gamma-1\). Put \(k=\mathbf Q_p\). For a finite nonempty set \(D\) of distinct sufficiently high levels in the rank-one parity, write \(r=|D|\), \(N=\max D\),
\[
 P_n(Z)=(\delta-Z)^{\varphi(p^n)}
             \Phi_{p^n}((\delta+Z)/(\delta-Z)),\quad
 P_D=\prod_{n\in D}P_n,\qquad R_D=R/(P_D).
\]
Each \(P_n\) is rational over \(\mathbf Z_p\) by the reciprocal identity for \(\Phi\) under \(\delta\mapsto-\delta\). It is monic since \(\Phi_{p^n}(-1)=1\), and \(P_n(0)=p\delta^{\varphi(p^n)}\). Its roots are the conjugates of \(Z_n=\delta(\zeta_{p^n}-1)/(\zeta_{p^n}+1)\), which has valuation \(1/\varphi(p^n)\). Hence the factors are distinct Eisenstein polynomials. The finite free order \(R_D\) has total quotient algebra \(\prod_{n\in D} k_n\), but its integral lattice couples their \(p\)-components. In particular
\[
                        R_D/ZR_D=\mathbf Z_p/(P_D(0))=\mathbf Z/p^r .
\]

Let \(U_D\) be the Galois-stable abelian subvariety of \(\operatorname{Res}_{L_N/\mathbf Q}C\) having precisely these primitive components, with its full connected image lattice as specified below. For \(p^r\)-torsion write
\[
 i_r=\ell_{\mathbf Z_p}\left(H^1_f(\mathbf Q_p,C[p^r])/
             \operatorname{loc}_p\operatorname{Sel}_{p^r}(C/\mathbf Q)\right).
\]
Here the finite local condition is the image of \(C(\mathbf Q_p)/p^r\), a free rank-one line over \(\mathbf Z/p^r\). Write \(M_{\rm fin}^{\mathbf Q}\) for the maximal finite submodule of the second cohomology of the relaxed real complex; unramified scalar extension gives the CM module \(M_{\rm fin}\). The numbers \(\lambda_H\) and \(c_F\) have their meanings in the single-theta global comparison.

**Theorem.** There is a threshold depending on \(p\) such that, for every finite set \(D\) in the stated parity beyond that threshold, its usual group \(\mathcal A_D=\Sha(U_D/\mathbf Q)[p^\infty]\) is finite and satisfies
\[
\begin{aligned}
 \#\mathcal A_D
  &=p^{2r\lambda_H}\,\#M_{\rm fin}^{\mathbf Q}[p^r]^2
    =[\,U_D(\mathbf Q)\otimes\mathbf Z_p:R_D(c_F)_D\,]^2,\\
 \#(\mathcal A_D/Z\mathcal A_D)
  &=p^{2i_r}\,\#\Sha(C/\mathbf Q)[p^r].                         \tag{1}
\end{aligned}
\]
The quotient uses the action dual to multiplication by \(Z\) on the signed Selmer dual. Under the determinant and trace identification below the action on each \(S_n\)-coordinate is multiplication by the original real \(Z_n\). The integers \(i_r\) are bounded independently of \(r\) for fixed \(p\); \(\Sha(C/\mathbf Q)[p^\infty]\) need not be finite. Consequently boundedness of the orders of these particular quotients for unbounded \(r\) is equivalent to its finiteness. At \(r=1\), \(\dim_{\mathbf F_p}\mathcal A_D[Z]\) is \(\dim_{\mathbf F_p}\Sha(C/\mathbf Q)[p]\) if the ordinary residual Selmer localization is nonzero, and two greater if it is zero.

**The actual integral joint component.** The geometric coordinates of \(\operatorname{Res}_{L_N/\mathbf Q}C\) are indexed by \(\Gamma_N=\langle\gamma\rangle\). Let \(d(X)=\prod_{n\in D}\Phi_{p^n}(X)\) and \(a(X)=(X^{p^N}-1)/d(X)\). Over the common splitting field take the image of the group-ring endomorphism \(a(\gamma)\); conjugation replaces this operator by its product by a signed power of \(\gamma\), hence its connected image descends to \(\mathbf Q\). In the permutation lattice the image ideal \((a)\) is saturated: the quotient is \(\mathbf Z_p[X]/(a)\), free over \(\mathbf Z_p\), while the kernel of multiplication by \(d\) is exactly \((a)\) by cancellation of monic polynomials. Over the splitting field a unimodular integral change of bases in the permutation lattice identifies the connected abelian image with a product of copies of \(C\); the same lattice saturation holds integrally over \(\mathbf Z\), giving the stated \(p\)-adic Tate module. Reflection sends \(a(X)\) to \(-X^{-\deg a}a(X)\); shifting by \(X^k\) with \(2k\equiv-\deg a\bmod p^N\) gives a generator \(a_0\) sent to \(-a_0\). Thus we have an integral isomorphism, with the inverse character convention,
\[
        T_p U_D \simeq \mathcal T\otimes_R R_D .
\]
Explicitly, after adjoining the unramified integers \(O=\mathbf Z_p[\delta]\), the change of parameter identifies the cyclotomic union order with \(O\otimes R_D\). The integral map is given by \(t\otimes f(X)\mapsto\delta t\otimes f(\gamma^{-1})a_0\). The two minus signs on \(a_0\) and \(\delta\) cancel. The operator \(1+\gamma^{-1}\) is invertible on this ideal over \(\mathbf Z\) since \(d(-1)=1\). Hence the real endomorphism \(Z=\delta(\gamma^{-1}-1)/(\gamma^{-1}+1)\) on the image descends to \(\mathbf Q\). Its relation \(P_D(Z)=0\) gives the stated integral \(R_D\)-action by completion.

Rationally \(U_D\) is isogenous over \(\mathbf Q\) to \(\prod_{n\in D} A_n\). Both its rational Mordell–Weil space and its rational finite local condition are free of rank one over \(\prod k_n\), by the rank-one theorem and the true local line at each high character. On \(T_p U_D\) the specialized compact signed line is \(R_D\)-free and its ambient quotient is \(R_D\)-free. Thus it is \(\mathbf Z_p\)-saturated. The actual compact Kummer condition is also saturated; comparison over \(\prod k_n\) identifies the two over \(\mathbf Z_p\). There is no multiplication by the conductor of \(R_D\) in this step.

The order is monogenic and reduced. Its integral trace dual is \(P_D'(Z)^{-1}R_D\) in the total quotient algebra. For example, the coefficient of \(Z^{\deg P_D-1}\) in a representative of degree below \(\deg P_D\) equals \(\operatorname{Tr}(f(Z)/P_D'(Z))\), by Lagrange interpolation in characteristic zero. The coefficient pairing on the power basis is unimodular (antidiagonal entries one, and the entries of lower combined degree zero). Tracing the specialized determinant pairing with this inverse different therefore identifies the underlying \(\mathbf Z_p\)-lattice with its true Tate dual. Multiplication by \(Z\) is self-adjoint for this trace pairing. Comparison of the local Kummer conditions by rational functoriality and saturation, as in the single-level result, identifies \(H^2(C_s\otimes_R^{\mathbf L}R_D)\) with the ordinary Selmer dual for \(U_D\). Its rational rank equals the Mordell–Weil rank by the factor-by-factor rank-one calculation, so its torsion is exactly \(\mathcal A_D^\vee\), and \(H^1(C_s\otimes_R^{\mathbf L}R_D)=U_D(\mathbf Q)\otimes\mathbf Z_p\). In the latter assertion the Mordell–Weil part exhausts the compact usual Selmer since the Tate module of the finite group vanishes.

**Actual full order.** Let \(Y=H^2(C_s)\) and \(M_R\) be the real relaxed \(H^2\). In the two-term free signed presentation write \(J\) for the ideal generated by the coordinates of a primitive left null vector. Then \(Y/Y_{\rm tor}\simeq J\) by the corresponding row map and \(R/J\) has finite length, since locally at each height-one prime some coordinate is a unit. The exact free resolution of \(M_R\) is
\[
     0\longrightarrow R\xrightarrow{u} R^{d+1}
                   \xrightarrow{D_{\rm rel}}R^d\longrightarrow M_R\longrightarrow0.
\]
For the signed \(Y\) adjoin the local row and replace the second target by \(R^{d+1}\); the same \(u\) generates the kernel. The signed self-duality proved for the single-level formula identifies the coordinate ideal of \(u\) with \(J\). Reading the duals of the two resolutions gives
\(\operatorname{Ext}^2_R(M_R,R)=\operatorname{Ext}^2_R(Y,R)=R/J\).
For a finitely generated module \(X\) over the complete regular local ring \(R\) of dimension two, local duality identifies this Ext with the Matlis dual of \(H^0_{\mathfrak m}(X)\), its maximal finite submodule. For finite modules the Matlis dual has the same \(p\)-power elementary divisors as the group dual: apply exact duality to multiplication by \(p^r\) and use preservation of composition length, with residue field \(\mathbf F_p\). In particular \(Y_{\rm fin}\) and \(M_{\rm fin}^{\mathbf Q}\) have the same such elementary divisors; so does \(R/J\).

The modules \(M_R,Y_{\rm tor},R/J\) are finite over \(\mathbf Z_p\) because their characteristic divisors have \(\mu=0\) or they have finite length. On each one, after unramified extension, \(\gamma(Z)=(\delta+Z)/(\delta-Z)\) is a continuous pro-\(p\) operator. For sufficiently high \(n\) its \(p^{n-1}\)-power belongs to \(1+p^2\operatorname{End}_{\mathbf Z_p}\) of the lattice. To see convergence also on a lattice with torsion, reduce modulo each open submodule of the finite \(\mathbf Z_p\)-module of endomorphisms. The \(\mathfrak m\)-adic and \(p\)-adic topologies agree on a finite \(\mathbf Z_p\)-module here (\(Z\) acts nilpotently on reduction); \(Z\) commutes with \(\gamma\). On torsion-free quotient the assertion follows directly from the binomial expansion; on its finite torsion and the finite off-diagonal homomorphisms one can also use a fixed power to kill their finite pro-\(p\) action and then take further \(p\)-powers. Thus \(\sum_{j=0}^{p-1}\gamma(Z)^{jp^{n-1}}\) acts as \(p\) times an automorphism; expand \((1+p^2 H)^j\). Multiplication by \((\delta-Z)^{e_n}\) is an automorphism. Consequently the kernel and image of \(P_D\) on each module coincide with those of \(p^r\), by faithful unramified descent. This uses one threshold for all finite \(D\).

Since \(J[P_D]=0\), tensoring \(0\to Y_{\rm tor}\to Y\to J\to0\) embeds \(Y_{\rm tor}/P_D Y_{\rm tor}\) in \(Y/P_DY\). Also the torsion in \(J/P_D J\) is exactly \((R/J)[P_D]\), by tensoring \(J\hookrightarrow R\), because its image in \(R_D\) is \(\mathbf Z_p\)-free. These statements give an exact sequence of finite groups
\[
 0\to Y_{\rm tor}/P_DY_{\rm tor}\to (Y/P_DY)_{\rm tor}
                            \to (R/J)[P_D]\to0 .
\]
The middle term is \(\mathcal A_D^\vee\) by the two-term complex and ordinary comparison. The \(\mathbf Z_p\)-rank of \(Y_{\rm tor}\) is \(2\lambda_H\), by its signed characteristic ideal. The equality of the three finite elementary-divisor lists proves the first order in (1).

For the point index, coefficient change in the relaxed complex gives quotient \(M_R[P_D]=M_{\rm fin}^{\mathbf Q}[p^r]\) of the specialized relaxed \(H^1\) by \(R_D u\). This relaxed space is identical to the specialized signed one: the rational ranks agree, since the displayed quotient is finite, and their difference injects into the torsion-free quotient local module. The \(R_D\)-index of \((c_F)_D\) in \(R_Du\) has order \(p^{r\lambda_H}\) by taking the determinant of multiplication by \(H\) in \(\prod k_n\); each primitive factor has \(Z_n\)-valuation \(\lambda_H\). In using \(H\), choose the real global and local generators by descent; changing either by an unramified coefficient unit gives the same determinant valuation. This proves the point-index identity in (1).

**The augmentation quotient.** The signed complex at \(\mathbf Z/p^r=R_D/Z\) uses exactly the original coefficient module \(C[p^r]\), and the \(p\)-local line \(L_s\) obtained by specializing the real signed direct summand at \(Z=0\). Write \(L_f\) for the ordinary compact finite line of \(C\) at the same place. Over \(\mathbf Z_p\), both are primitive isotropic lines in the same unimodular symmetric rank-two Tate module of local cohomology. The comparison of the original signed and finite specializations gives rational transversality. They form an integral direct sum: choose \(e\) primitive in \(L_f\), take \(f\) with \((e,f)=1\), and replace \(f\) by \(f-(f,f)e/2\) to make it isotropic. The two rational isotropic lines in this basis are exactly its axes, and each saturated integral line is the full corresponding axis. This proves the decomposition at every \(p^r\); residual local invariants and their duals vanish, so the compact lines reduce exactly to the finite-coefficient local conditions. [The original base signed line and its transverse pairing](../notes/2026-12-11-the-original-tate-shafarevich-classes-that-capitulate-in-the-supersingular-anticyclotomic-tower.md).

Let \(I\subset L_f\oplus L_s\) be the localization of the global relaxed \(p^r\) Selmer group with the equal ordinary conditions away from \(p\). Poitou–Tate for the strict/relaxed comparison gives \(I=I^\perp\) under the local Tate pairing; equivalently the comparison sequence carries the relaxed local image to the dual of the relaxed global group by exactly this pairing. In particular \(\#I=p^r\). Write \(i,j\le r\) for the least valuations of its projections on the two axes, with \(r\) assigned to zero. There exists an element attaining both minima whenever neither projection vanishes: the two exceptions in \(I/pI\) are proper linear subspaces, whose union does not cover it. Since every \((x,y)\in I\) is isotropic and \(2\) is invertible, \(xy=0\bmod p^r\). Therefore \(i+j\ge r\); the same inequality is immediate for a zero projection. On the other hand \(I\subset p^i L_f\oplus p^j L_s\) and its order forces \(i+j\le r\), hence
\[
                     I=p^i L_f\oplus p^{r-i}L_s .
\]
The exponent \(i\) is precisely \(i_r\). The signed and ordinary global Selmer groups have a common strict kernel, and the orders of their respective local images are \(p^{i_r}\) and \(p^{r-i_r}\). It follows that
\[
     \#H^1(C_s\otimes_R^{\mathbf L} R_D/Z)
       =p^{2i_r-r}\#\operatorname{Sel}_{p^r}(C/\mathbf Q).
\]

Multiplication by \(Z\) is injective on \(R_D\), since its values in all fields \(k_n\) are nonzero. The specialized coefficient sequence thus identifies the quotient of this finite signed group by \((U_D(\mathbf Q)\otimes\mathbf Z_p)/Z\) with \(H^2(C_s\otimes_R^{\mathbf L}R_D)[Z]\). The latter is \(\mathcal A_D^\vee[Z]\), because \(Z\) is invertible on the rational Mordell–Weil dual. The order of the displayed Mordell–Weil quotient is \(p^r\): the normalized lattice has full rank one over \(\prod k_n\), where the determinant of multiplication by \(Z\) is the product of the norms of the \(r\) uniformizers, of total valuation \(r\). Finally \(C(\mathbf Q)\) has rank two and no \(p\)-torsion. The Kummer formula \(\#\operatorname{Sel}_{p^r}(C)=p^{2r}\#\Sha(C)[p^r]\) proves the second equality of (1). Dualizing gives the asserted \(Z\)-coinvariants. Any fixed non-torsion original rational point has nonzero \(p\)-adic elliptic logarithm, so its image has fixed finite index in the rank-one local compact Kummer lattice. Its reductions bound all \(i_r\). This completes the proof.

In particular the second equality tracks the whole original divisible group as well as finite elementary divisors to arbitrary precision. Formula (1) gives no independent upper bound on the \(Z\)-coinvariants of these increasingly large joint trace kernels as \(r\) grows, and does not yet establish the original assertion for infinitely many study primes.
