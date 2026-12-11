# R1972 — One auxiliary prime simultaneously realizing the ordinary local logarithms of the integral marked pairing

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-auxiliary-prime-simultaneously-realizing-the-ordinary-local-logarithms-of-the-integral-marked-pairing.md)。以下保留全部证明正文。

# One auxiliary prime simultaneously realizing the ordinary local logarithms of the integral marked pairing

Keep \(K=\mathbf Q(\sqrt{-3})\), \(E:y^2=x^3+225\), the two rational points \(P_1,P_2\), and the integral six-mark semiabelian 1-motive \(N_{\rm int}=[L\longrightarrow G]\). On its torus, use the original character \(\delta P_1\), \(\delta^2=-3\); on its lattice use \(P_2\), via the marked-point isomorphism \(L_{\mathbf Q}\simeq KP_1+KP_2\). These are the two entries giving \(j_{\ell,M}=2H_{\ell,M}(P_2,\delta P_1)\) when the finite field indices are taken modulo \(M\), as verified below. Work away from the finite denominators of the integral model and these identifications. Local and global Kummer cocycles have sign \(\sigma(z^{1/M})/z^{1/M}\). Frobenius is arithmetic.

Let \(\mathcal P\) be any finite set of sufficiently large good ordinary rational study primes, choose one place \(v_p\mid p\) in \(K\), and prescribe \(M_p=p^{k_p}\), \(k_p\ge1\), and compatible primitive roots \(\zeta_{M_p}\) at each \(p\). Associated with the two specified directions of \(N_{\rm int}\) is a local Kummer class of a principal unit
\[
                W_{v_p}\in(\mathcal O_{K_{v_p}}^\times)^\wedge_p.
\]
It is constructed on the integral ordinary local representation below. There is a positive-density set of degree-one prime ideals over rational split auxiliary primes \(\ell\) with the given old ray trivial wherever it was fixed in the construction, \(\ell\equiv1\bmod M_p\), \(\pi_\ell=-I\) on \(E[M_p]\), and
\[
          j_{\ell,M_p}=
             2\,\frac{p-1}{p}\log_p W_{v_p}\pmod {M_p}
                    \quad\text{for every }p\in\mathcal P .            \tag{1}
\]
Here a prime above this ideal in the finite Galois extension is chosen as part of the orientation. At \(\ell\) the exponent of an element \(b\) is determined by \(b^{(\ell-1)/M_p}=\zeta_{M_p}^{\,\operatorname{ind}_{M_p}b}\), using the reduction of the specified root. The entries of (1) are the tame pairings of the original two rational points with their fixed factor \(144\) and denominators. The choices do not prescribe arbitrary replacement heights.

## The finite symbol at every depth

We give the full modulus calculation because specializing a first-order characteristic polynomial over \(\mathbf F_p\) would only prove a statement at \(M=p\). Let \(M=p^k\mid\ell-1\), \(d=\#E(\mathbf F_\ell)\) prime to \(p\), and \(J=\operatorname{ind}_{M}\). Use the [original six-mark normalization](../notes/2026-12-11-the-tame-mordell-weil-pairing-as-the-first-variation-of-one-elliptic-frobenius-determinant.md). Write \(A_\pm=12P_2\pm12\delta P_1\) and \(Y_\pm=M^{-1}A_\pm\in E(\mathbf F_\ell)\), unique because \((M,d)=1\). If \(d_\pm\) are the consistently conjugate generators of the square roots of the denominator ideals of \(x(A_\pm)\), the defining expression is
\[
             144j_{\ell,M}=J\!\left(
               \frac{\Psi_M(Y_+)d_-}{\Psi_M(Y_-)d_+}\right).
\]
Exclude the finitely many primes at which the fixed marks collide, meet \(O\), or the fixed functions or constants have bad reduction. The separable endomorphism \(b=\phi_\ell-1\) has kernel \(E(\mathbf F_\ell)\) and degree \(d\). Its kernel sums to zero since the 2-torsion over this split prime is either trivial or the full rank-two group. Write \(F=F_b\) for its division function with leading coefficient the differential of \(b\), and likewise normalize the other division functions \(F_\alpha\) and \(\Psi_M\). Commutativity gives
\[
        (F\circ[M])\Psi_M^d=(\Psi_M\circ[b])F^{M^2}.
\]
Both divisors and leading coefficients at \(O\) agree. Compare the first nonzero term at \(Y_+\) and at \(Y_-\) in the invariant parameter. On the right the \(\Psi_M\) factor has a pole of order \(M^2-1\); its leading constant is the same at both points. The \(M^2\)-powers vanish under \(J\), giving
\[
 J(F'(A_+)/F'(A_-))=-144 d j_{\ell,M}+dJ(d_-/d_+).
\]
The same commutation with the actual \(\alpha=1,\delta,-1-\delta\) and the conjugate endomorphisms gives
\[
 J\!\left(F'(\alpha A_+)/F'(\bar\alpha A_-)\right)
  =N\alpha\,J(F'(A_+)/F'(A_-))
       -dJ(F_\alpha(A_+)/F_{\bar\alpha}(A_-)).
\]
Here the leading coefficient of \(F_\alpha\) at \(O\) cancels the factor from differentiating \(\alpha\); the remaining constant from \(b\) is identical for \(\alpha,\bar\alpha\). Denote the six marked points by \(A_i\), their signs by \(s_i=+1\) on the first triple and \(-1\) on the other. Since \(\sum N\alpha=8\), the normalized six-mark function \(V=cU\), where \(U(O)=1\) and
\[
        c=(d_-/d_+)^{-8}\prod_\alpha F_\alpha(A_+)/F_{\bar\alpha}(A_-),
\]
satisfies
\[
        \sum_i s_i J F'(A_i)+dJ(c)=-1152\,d\,j_{\ell,M}.             \tag{2}
\]
The same calculation applies to any of the chosen \(M\)'s.

For clarity let \(v_i\) denote the leading coefficient of \(V\) at \(A_i\) and \(c_F\) the leading coefficient of \(F\) at \(O\). The generalized Jacobian local pairing on the degree-zero six-mark lattice has the matrix
\[
 h_{ij}=d^{-1}J F'(A_i-A_j)\quad(i\ne j),\qquad
 h_{ii}=d^{-1}J(c_F)+s_iJ(v_i).
\]
These formulas follow directly by taking the leading coefficients of \(\prod_i F(Z-A_i)^{-x_i}\) in the local coordinates \(V^{s_j}\) for \(\sum x_i=0\); this function has divisor \(d\sum_i x_i(A_i)\). Signs from \(F'(-P)/F'(P)\) are killed since \(M\) is odd. In particular \(h\) is symmetric. For \(x=s\) the function is \(k_0 V^d\). Its leading value at \(O\) and (2) give
\[
           J(k_0)=-\sum_i s_i JF'(A_i)-dJ(c)
                    =1152\, d\,j_{\ell,M}.
\]
Taking leading values at \(A_j\) instead gives \(hs=-d^{-1}J(k_0){\bf1}\). Set \(B=\operatorname{diag}(s_i)\), \(D=Bh\), and use the symmetric form \(B\). On the line \(s\) and on the one-dimensional quotient by \(s^{\perp_B}\), \(D\) has the same scalar \(-d^{-1}J(k_0)\). Its full trace is \(\sum_i J(v_i)\). The line and the hyperplane are direct summands of the free module over \(\mathbf Z/M\), so the four-dimensional trace equals \(\sum_i J(v_i)+2304j_{\ell,M}\). The change of basis to the CM-marked lattice, the symmetrization of the lift, and the correction from replacing the lift by its integral one are the fixed rational maps in the six-mark construction. They apply over \(\mathbf Z/M\) after inverting their fixed denominators. The anti-invariant residual torus factor is a root of unity in \(K\), whose finite index is zero for \(p>3\). Thus the six-mark calculation of \(2H_{\ell,M}(P_2,\delta P_1)=j_{\ell,M}\) applies at every indicated depth, with the same fixed factors.

## Ordinary central subquotient

At \(v=v_p\) the field is \(\mathbf Q_p\). In the representation of the rank-one lattice and torus directions just specified, the elliptic middle block is \(T^+\oplus T^-=T_pE\). Here \(T^+\) comes from the formal elliptic group, and \(T^-\) is the unramified unit-root character. The two summands are dual with Tate twist via the Weil pairing. Rational 3-torsion and Hasse give \(p\nmid\#E(\mathbf F_p)\) for sufficiently large good split \(p\). In fact the only possible positive multiples \(p,2p\) below \(3p\) cannot be divisible by 3. Therefore the \(p\)-completion of \(E(\mathbf Q_p)\) maps isomorphically to its formal completion and the \(T^-\) Kummer component of either marked point is zero integrally. The same statement applies to the elliptic dual using the fixed polarization.

Write the upper-triangular representation in order torus, \(T^+\), \(T^-\), lattice. The extension of the lattice by \(T^-\) is split by the preceding Kummer assertion for \(P_2\). The extension of \(T^+\) by the torus is likewise split by the assertion for the dual marked point \(\delta P_1\), since \((T^+)^\vee(1)=T^-\). Choose these integral splittings, so the only remaining off-diagonal elliptic blocks are the lattice-to-\(T^+\) entry \(b_+\) and the \(T^-\)-to-torus entry \(c_-\). The torus-to-lattice corner in the usual upper-triangular matrix (the map from the lattice to the torus) now has no product correction in the cocycle rule. Equivalently one takes the stable preimage cut out by the vanishing \(T^-\)-coordinate and quotients by the split \(T^+\). The resulting two-dimensional subquotient is an extension of \(\mathbf Z_p\) by \(\mathbf Z_p(1)\). Both intermediate splittings are unique at the indicated graded maps, as \(H^0(K_v,T^-)=0\); changing the central splitting only adds a coboundary. The local Kummer class of this extension is \(W_v\). The integral six-mark 1-motive has good reduction at these primes. Its crystalline realization and the stability of crystalline representations under subquotients place \(W_v\) in the rational finite part. Local Kummer theory identifies the integral lattice here with principal units: the valuation coordinate is integral and zero rationally, hence zero integrally.

For a local or global automorphism with cyclotomic character \(1\bmod M\) and \(A-I\) invertible on \(E[M]\), the finite effective central coordinate is obtained by eliminating the elliptic block \(A\). In arbitrary graded frames with entries \(c,b_0,d_0\) this is \(d_0-c(A-I)^{-1}b_0\). For a good auxiliary arithmetic Frobenius this is precisely \(H_{\ell,M}\) with the fixed torus and lattice characters: subtract the unique elliptic \(M\)-division point fixed by Frobenius, then determine the toric Kummer class. Equivalently multiply the reduced point by \(d\), take its torus index, then divide by \(d\). In the ordinary local frames above, the cross term is zero. Thus for a locally represented element the effective coordinate is the central Kummer cocycle of \(W_v\) itself at modulus \(M\).

## Extracting an element supported at one study prime

Let \(F=\mathbf Q_p(\zeta_M)\). From the local class field element \(\operatorname{Art}_F(\zeta_M)\) choose a lift \(g\) in the local inertia group, using arithmetic Frobenius reciprocity. It acts trivially on all cyclotomic roots because \(N_{F/\mathbf Q_p}\zeta_M=1\). It fixes both CM elliptic components, since the unramified character and the cyclotomic character on it are both one. Its central cocycle in exponent notation is
\[
 \operatorname{ind}_{\zeta_M}(\zeta_M,W_v)_F
       =\frac{1-W_v^{-\varphi(M)}}{M}
       =\frac{p-1}{p}\log_p W_v\pmod M.                              \tag{3}
\]
Indeed \((W_v,\zeta_M)_F\) is the ratio of the action on a chosen \(\zeta_{M^2}\); a local unit acts by the inverse of its norm. Skew symmetry gives the first expression. For \(W_v\) a principal unit, \(\varphi(M)\log W_v\in M\mathbf Z_p\); the exponential expansion modulo \(M^2\) gives the last equality, also at \(k=1\).

It remains to isolate the actual central action, since the local \(g\) can translate intermediate elliptic divisions. Choose \(\tau_v\) of residue degree one and cyclotomic character one; it exists since the cyclotomic extension of \(\mathbf Q_p\) is totally ramified. Write \(\alpha,\alpha^{-1}\) for its two elliptic eigenvalues modulo \(M\). Both differ from 1 modulo \(p\), by nonanomaly. In the local image with diagonal grades one, the subspace of \(b_+,c_-\) and the central entry is an abelian group: the only possible composition through the elliptic block is the zero contraction between different CM factors. The central coordinate is fixed by \(\operatorname{Ad}\tau_v\) because the central Kummer entry is a cocycle and both cyclotomic values are one. On the remaining entries conjugation induces only the two possible characters \(\alpha^{\pm1}\), with diagonal action on these separate Hom spaces. Apply
\[
       \frac{(\operatorname{Ad}\tau_v-\alpha)
                    (\operatorname{Ad}\tau_v-\alpha^{-1})}
                  {(1-\alpha)(1-\alpha^{-1})}
\]
to the image of \(g\). At finite level this uses only conjugations, products and integral powers, taking representatives in \(\mathbf Z/M\); thus it gives the image of an actual element \(g'_p\) of the same inertia subgroup. It acts only in the central toric corner and retains exactly (3). One can perform this argument on all of \(N_{\rm int}[M]\) at once: each lattice column and each torus character has the same local vanishing in its opposite elliptic block. At every other study prime the Tate realization of this integral 1-motive is unramified at \(p\), so \(g'_p\) acts trivially there. Fixed old fields unramified at the selected study primes are also fixed.

## One global Frobenius class

In the finite product of the specified realizations choose the common elliptic action \(-I\), and the identity in the old 90 ray. Such an elliptic CM action exists by CRT in the arithmetic CM ideal character: impose \(-1\) modulo each \(M_p\mathcal O_K\) and \(1\) at the fixed old conductor and the specified old torsion modulus. If an additional old condition is used it must be a compatible ray condition in this same CM field. The cyclotomic action at every \(M_p\) is automatically 1. In the inverse image of the order-two scalar subgroup the kernel acts unipotently on the selected 1-motive realizations, and embeds into a product of finite groups of odd prime-power orders. It therefore has odd order. By Cauchy's theorem there is a lift \(\tau\) of the prescribed action of order two on this entire finite representation. Its effective central coordinate is zero at every \(p\): with \(2\) invertible, its invariant summand is an actual \(+1\)-eigenspace. Each middle elliptic block is in the \(-1\)-eigenspace.

The element \((\prod_{p\in\mathcal P}g'_p)\tau\) now has the same elliptic and old actions and the effective coordinate (3) independently at every specified \(p\); adding an element acting only centrally simply adds its central entry. Chebotarev in the finite composite extension over \(K\) realizes its conjugacy class at a positive density of prime ideals. Degree-one ideals have density one among prime ideals of \(K\). Choose a prime in the extension realizing the specified representative, and exclude the finitely many bad or colliding reductions. Formula (1) follows from the finite six-mark equality. This argument supplies simultaneous representatives of the indicated actual local constants for every finite collection of study primes. It gives no uniform upper bound for the least such auxiliary prime and no identification of a Mordell–Weil pairing with the leading coefficient of the full global Selmer determinant.