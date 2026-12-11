# R1959 — One fixed integral 1-motive through every layer of the marked Prym tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-fixed-integral-one-motive-through-every-layer-of-the-marked-prym-tower.md)。以下保留全部证明正文。

# One fixed integral 1-motive through every layer of the marked Prym tower

Use the curve \(E:y^2=x^3+225\) over \(K=\mathbf Q(\sqrt{-3})\), its six \(K\)-rational branch points \(A_i\) and its fixed norm-one function \(V=cU\) from [the six-point Prym and the marked pairing](../notes/2026-12-11-one-six-point-prym-carries-the-full-mordell-weil-kummer-extension-and-the-marked-tame-pairing.md). In particular the orders of \(V\) at these points are \(e=(1,1,1,-1,-1,-1)\). Set
\[
 L=\ker(\sum:\mathbf Z^6\longrightarrow \mathbf Z)/\mathbf Ze,\qquad
 s:L\longrightarrow E(K),\quad v\longmapsto\sum v_i A_i,\qquad
 \mathcal M=[L\xrightarrow{-s}E].
\]
Here \(\sum e_i A_i=0\), since separately the points of each of the two lines sum to zero. The preceding calculation gives an injective \(s\) with image of finite index in the free part of \(E(K)\), and \(L\) is a constant rank-four lattice. This is one fixed Deligne 1-motive with Cartier dual a semiabelian extension of \(E^\vee\) by the split torus \(\operatorname{Hom}(L,\mathbf G_m)\); both the extension and its actual defining points are independent of the primes.

## The arithmetic isogeny over the original field

For a prime power \(M=p^a\), let \(C_M\) be the smooth complete cover \(t^M=V\), put \(J_M=J(C_M)\), and take the entire norm kernel \(B_M=\ker(\pi_{M,*}:J_M\to E)\) for \(\pi_M:C_M\to E\). Over the cyclotomic field let \(\tau\) be a generator of the deck group, and put \(D_M=B_M[1-\tau]\). This finite subgroup descends to \(K\): it is the fixed subgroup for the whole geometric deck action, which is stable under Galois. There is consequently a genuine \(K\)-isogeny
\[
                \varphi_M:B_M\longrightarrow B_M/D_M .
\]
Over \(K(\mu_M)\), identifying the target via the induced isomorphism given by \(1-\tau\) recovers the deck isogeny. No restriction of \(p\)-primary cohomology through an extension of degree divisible by \(p\) is required.

All six branch points are totally ramified. The pullback \(E\to J_M\) is injective: a nonzero kernel point is torsion killed by \(M\), and a nontrivial cyclic unramified intermediate cover would be needed to trivialize its nontrivial prime-order multiple. Every intermediate cover of degree \(>1\) in this cyclic cover still ramifies at the six points. Duality gives connected norm kernel. Every nonidentity deck transformation fixes exactly the six branch points, each with simple fixed locus in characteristic zero. The Lefschetz formula gives trace \(2-6=-4\) on \(H^1(C_M)\), hence \(-6\) after the two-dimensional quotient-curve contribution is removed. At the identity the dimension on \(B_M\) is \(6(M-1)\) by Riemann–Hurwitz. Its rational representation is six copies of the regular representation minus its invariant line in each copy. Thus \(\deg(1-\tau)=M^6\) on \(B_M\), by \(\prod_{i=1}^{M-1}(1-\zeta_M^i)=M\). The endomorphism \(1+\cdots+\tau^{M-1}=\pi_M^*\pi_{M,*}\) vanishes on \(B_M\), so \(M\) kills \(D_M\).

Let \(H_{i,M}\) be the unique point over \(A_i\). The \(M\)-division group of \(\mathcal M\) has representatives \((v,Y)\) with \(v\in L\), \(Y\in E(\bar K)\), \(MY=-s(v)\), modulo \((v,Y)\mapsto(v+Mw,Y-s(w))\). There is a canonical \(G_K\)-isomorphism
\[
 \mathcal M[M]\ \xrightarrow{\ \sim\ }\ D_M,\qquad
 (v,Y)\ \longmapsto\ \sum_i v_i H_{i,M}+\pi_M^*Y.                   \tag{1}
\]
A representative of \(v\) in the degree-zero sublattice of \(\mathbf Z^6\) is used in the divisor. Changing it by \(e\) adds \(\operatorname{div}(t)\). Changing by \(Mw\) adds a pullback canceled by \(-s(w)\). The image has norm zero and is invariant. If the resulting divisor is principal, its rational function is a deck eigenfunction \(t^j f\) for \(f\in\bar K(E)\). Its orders modulo \(M\) at the six branch points give exactly \(j e\). Once the marked coordinate vanishes, injectivity is that of \(\pi_M^*:E[M]\to J_M\). Both sides have order \(M^6\), proving (1). In particular the exact sequence is
\[
             0\longrightarrow E[M]\longrightarrow D_M
                      \longrightarrow L/ML\longrightarrow 0,
\]
with connecting map the actual negative Kummer of \(s(L)\).

For \(M'=pM\), the map \(C_{M'}\to C_M\) is \(t\mapsto t^p\). Its pushforward gives \((v,Y)\mapsto(v,pY)\) in (1), since the branch points have the same residue fields and norm after a relative pullback is \(p\). Its pullback gives \((v,Y)\mapsto(pv,Y)\), because the branch sections have relative ramification index \(p\). Both preserve the norm kernels and their fixed torsion, hence induce maps of the arithmetic isogenies over \(K\).

## The usual groups at full exponent

For every sufficiently large \(p\) and every \(a\ge1\) there is a natural isomorphism
\[
 \Sha(E/K)[p^a]\ \simeq\
 \ker\!\left(\operatorname{Sel}_{\varphi_{p^a}}(B_{p^a}/K)
                   \longrightarrow H^1(K,L/p^a L)\right).          \tag{2}
\]
It is compatible with both transition maps. On the left, pushforward is multiplication by \(p\) and pullback is inclusion. The prime bound is independent of \(a\).

Here is the local input at full exponent. Fix \(v\mid p\) and \(F=K_v\). The length-two local calculation in the cited proof gives, over the degree-five unramified extension \(F_5/F\), lifts \(P'\in E(F_5)\) whose \(V(P')\) are Teichmüller units and for which \(\operatorname{Tr}_{F_5/F}(P')-5A_1\) covers all \(E(F)/pE(F)\). Teichmüller units of \(F_5\) have \(M\)-th roots there for **every** \(a\), as they have order prime to \(p\). The same points thus lift to \(C_M(F_5)\), and the degree-zero divisors obtained by subtracting \(H_{1,M}\) give genuine norms in \(E(F)\). The norm group \(N_M\) contains \(ME(F)\) by pullback. As \(N_M+pE(F)=E(F)\), its quotient \(E(F)/N_M\) is annihilated by \(p^a\) and equals its own \(p\)-multiple. It is zero. At a good place away from \(p\) the tame smooth cover has the same six totally ramified branch points, and the norm is smooth surjective with connected kernel on the special fiber. Lang and smooth lifting again give all local points. At the remaining fixed finite places \(E(K_v)/p^a=0\) for all sufficiently large \(p\), uniformly in \(a\).

For any completion \(F=K_v\), inclusion \(E[M]\to D_M\) sends the usual local \(M\)-Kummer class of \(X\) into the \(\varphi_M\)-Kummer condition if \(X=\operatorname{Nm}Z\) for some \(Z\in J_M(F)\). Indeed with \(MY=X\) take \(P_0=\pi_M^*Y-Z\) in \(B_M(\bar F)\). Its conjugate differences belong to \(D_M\), so \(\varphi_M(P_0)\) is an \(F\)-rational point of the quotient and has the required Kummer class. The converse in this criterion follows by adjusting a lift by a \(D_M\)-point and subtracting it from \(\pi_M^*Y\). All arguments use the quotient isogeny over the original field.

The forward map in (2) is therefore induced from the usual \(M\)-Selmer group; by (1) its ambiguity is exactly \(s(L)\bmod M=E(K)/ME(K)\) for large \(p\). Conversely a class in the indicated kernel has a lift \(\kappa\in H^1(K,E[M])\). Its image \(\xi_v\) in local Weil–Châtelet cohomology maps to zero in \(H^1(K_v,J_M)\), by the \(\varphi_M\)-Kummer condition. The adjoint of this pullback in local Tate duality is the norm on local Jacobian points, which is onto modulo \(ME(K_v)\) by the preceding paragraphs. Thus \(\xi_v=0\) at every place. This proves (2), including the full local conditions. On cohomology pushforward and pullback in (1) induce precisely the asserted operations on \(\xi\). All assertions descend to the usual plus group for \(E/\mathbf Q\), using the involution over complex conjugation and the fact that 2 is invertible.

## An integral consequence at auxiliary primes

Taking the inverse limit for the pushforward in (2) embeds \(T_p\Sha(E/K)\) canonically in \(H^1(K,T_p\mathcal M)\). Continuous \(H^1\) commutes with this inverse limit: the finite invariant groups in degree zero satisfy the Mittag–Leffler condition. Concretely a compatible class is a compact Selmer lift modulo the Kummer of \(s(L)\otimes\mathbf Z_p\). The lifted usual Selmer classes can be taken compatible because their global ambiguity \(E(K)/p^a\) has surjective transition maps. The direct-limit counterpart of (2), for pullback, retrieves \(\Sha(E/K)[p^\infty]\).

For a finite place \(v\), write \(\widehat E_v=\varprojlim_a E(K_v)/p^a\) and
\[
                         C_v=\widehat E_v/(s(L)\otimes\mathbf Z_p)_{\rm image}.
\]
Integral Kummer and the exact sequence of the 1-motive identify \(C_v\) with the image of the local compact Kummer submodule in \(H^1(K_v,T_p\mathcal M)\). For \(v\nmid p\) it is finite, and at a good place is exactly \(E(k_v)[p^\infty]\) modulo the \(p\)-primary projections of the six-point lattice. At \(v\mid p\) it too is finite. In the local logarithm the image of \(s(L)\) has full \(\mathbf Q_p\)-span: for a nontorsion rational point \(P_1\) the logarithm is nonzero, and in the unramified quadratic completion the two logarithms of \(P_1,[\delta]P_1\) are independent. Indeed \(\log([\delta]P_1)=\delta\log(P_1)\) and \(\delta\notin\mathbf Q_p\) there. At split places the first logarithm suffices.

Jossen's integral local-global theorem applies to this specific 1-motive. Its lattice is constant over \(K\) and \(\operatorname{End}_{\bar K}(E)\otimes\mathbf Q=K\) is a division algebra. [Jossen, *On the second Tate–Shafarevich group of a 1-motive*, Algebra & Number Theory 7 (2013), Lemma 5.2](https://msp.org/ant/2013/7-10/ant-v7-n10-p05-p.pdf) asserts \(\Sha^1(K,T_p\mathcal M)=0\) under these hypotheses. Consequently
\[
                      T_p\Sha(E/K)\ \lhook\joinrel\longrightarrow\
                                   \prod_{v} C_v .                       \tag{3}
\]
Every nonzero compatible class has local readings of unbounded \(p\)-power order. Otherwise a fixed power would annihilate every local reading and hence, by (3), the class, contrary to torsion-freeness of a Tate module. The orders remain unbounded after omitting an arbitrary fixed finite set of places. For any given \(a\) a finite set of good \(v\nmid p\) suffices to distinguish the compact lattice up to \(p^a\): local maps are continuous into finite groups and compactness of \(T_p\Sha\setminus p^aT_p\Sha\), together with the same unbounded-order assertion, gives a finite subcover by complements of local kernels.

In particular the auxiliary obstruction in (3) uses primes with \(p\mid\#E(k_v)\), where a true local Mordell–Weil quotient survives. Each individual \(C_v\) becomes zero over \(\mathbf Q_p\); proving a uniform **integral** bound on all readings for an infinite set of study primes would instead force the corresponding usual Tate modules to vanish. The normalized tame determinant and (3) use the same marked lattice, but the nonanomalous auxiliary pairing alone supplies no such integral bound.
