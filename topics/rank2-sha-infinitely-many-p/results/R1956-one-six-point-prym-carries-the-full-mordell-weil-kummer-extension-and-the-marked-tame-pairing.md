# R1956 — One six-point Prym carries the full Mordell–Weil Kummer extension and the marked tame pairing

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-six-point-prym-carries-the-full-mordell-weil-kummer-extension-and-the-marked-tame-pairing.md)。以下保留全部证明正文。

# One six-point Prym carries the full Mordell–Weil Kummer extension and the marked tame pairing

Let \(E:y^2=x^3+225\), \(K=\mathbf Q(\delta)\), \(\delta^2=-3\), and let \(P_1,P_2\) be a basis of \(E(\mathbf Q)\) modulo torsion. Use \(X_1=12[\delta]P_1,\ X_2=12P_2,\ A=X_2+X_1,\ \bar A=X_2-X_1\), with \(d_+=d_A,\ d_-=\bar d_+=d_{\bar A}\) in the denominator-ideal convention of [the marked tame Mordell–Weil pairing](../notes/2026-12-11-the-tame-mordell-weil-pairing-as-the-first-variation-of-one-elliptic-frobenius-determinant.md). The three points
\[
              A,\quad [\delta]A,\quad [-1-\delta]A
\]
form a divisor \(S_+\) on one nonvertical affine line. They are distinct, since \(A\) is nontorsion, and their sum in the group law is zero. Let \(S_-\) be their complex conjugate divisor. The six points are all distinct: \(A,\bar A\) are independent over \(K\) in \(E(K)\otimes\mathbf Q\). Indeed \(P_1,P_2\) are independent over \(K\) by taking fixed and anti-fixed parts of a relation, and the passage from \(P_1,P_2\) to \(A,\bar A\) is invertible. Let \(l\) be the equation of the first line written \(y-mx-b\) and put \(U=l/\bar l\). Its divisor is \(S_+-S_-\), \(U(O)=1\), and \(\bar U=U^{-1}\). All this data is independent of the study prime.

For \(p>5\), let \(\mathcal C_p\) be the smooth projective curve \(t^p=U\), with projection \(\pi:\mathcal C_p\to E\), and let \(B_p\) be the connected kernel of the norm on Jacobians. Write \(H=K(\mu_p)\), let \(\tau\) act on the covering coordinate by \(t\mapsto\zeta_p t\), and put \(\varpi=1-\tau\) on \(B_p\) over \(H\). Over \(K\) the finite subgroup \(B_p[\varpi]\) is defined independently of the choice of generator of the deck group. The curve and projection also descend under complex conjugation, by combining the original descent on \(E\) with \(t\mapsto1/t\). The norm kernel is stable under this descent.

## The integral first layer

The cover has six totally ramified points, one \(H_i\) over each \(A_i\) of \(S_+\cup S_-\). Its genus is \(3p-2\) by Riemann–Hurwitz, and \(\dim B_p=3(p-1)\). The map \(\pi^*:E\to J(\mathcal C_p)\) is injective. Indeed its kernel is killed by \(p\), since the norm of the pullback is multiplication by \(p\). A nontrivial geometric kernel point would give a nontrivial order-\(p\) degree-zero line bundle trivialized by the cover, hence an unramified cyclic cover of degree \(p\) through which \(\pi\) factors. This is impossible because \(\pi\) has degree \(p\) and ramifies. Duality of pullback and norm gives connected kernel of the norm. In particular \(\pi^* E[p]\subset B_p[\varpi]\). The invariant part of rational first cohomology of the covering curve is the pullback from the quotient \(E\), by averaging in characteristic zero. The remaining rational representation of the cyclic group is a direct sum of six copies of its cyclotomic irreducible. Hence \(\varpi\) has degree \(p^6\) on \(B_p\), and \(B_p[\varpi]\) is killed by \(p\).

Order the six marks by first taking \(S_+\), then \(S_-\). Define
\[
 W=\{(v_i)\in\mathbf F_p^6:\sum_i v_i=0\}/
                    \langle(1,1,1,-1,-1,-1)\rangle .
\]
All six are \(K\)-rational, so \(W\) is a trivial rank-four \(G_K\)-module. We have an exact sequence of \(G_K\)-modules
\[
       0\longrightarrow E[p]\xrightarrow{\pi^*}B_p[\varpi]
                    \longrightarrow W\longrightarrow0.                    \tag{1}
\]
To verify it, lift any \(v\) in the numerator to integral coefficients of sum zero, and take \(pY=\sum_i v_i A_i\) on \(E\). The class of \(\sum_i v_i H_i-\pi^*Y\) belongs to the invariant norm kernel. Changing \(Y\) changes its class by \(\pi^*E[p]\); changing the integral lift by \(p\) times a degree-zero vector changes no quotient class because \(\pi^*(A_i)=pH_i\). The stated relation is \(\operatorname{div}(t)\). Conversely, if such a divisor becomes principal after subtracting a pullback, a rational function defining it is an eigenfunction of \(\tau\), since its divisor is invariant. It has form \(t^k f\) with \(f\) a rational function on the base. Comparing orders at each \(H_i\) modulo \(p\) gives exactly the one displayed relation. This constructs \(W\) inside the quotient, and equality follows from its dimension and the degree \(p^6\). The connecting map sends \(v\) to minus the Kummer class of \(\sum_i v_i A_i\).

More precisely \(W\) maps isomorphically to \(E(K)/p\) under this marked sum, for all sufficiently large \(p\). In the four directions \(A,[\delta]A,\bar A,[\bar\delta]\bar A\), the coefficients are \(v_1-v_3,v_2-v_3,v_4-v_6,v_5-v_6\). Vanishing forces the three plus coefficients equal and the three minus coefficients equal, of opposite signs since \(p\ne3\). These four directions span \(E(K)\otimes\mathbf Q\). For any \(R\in E(K)\), \(R+\bar R\) is rational and \([\delta](R-\bar R)\) is also rational, giving this assertion from the rational rank two. The only possible integral-index and torsion exceptions are fixed. In fact the changes of coordinates described here introduce only the fixed factors from \(2,3,12\) and the rational torsion. Thus \(H^1(K,E[p])\to H^1(K,B_p[\varpi])\) kills exactly the global usual Kummer subspace; its image on the usual \(p\)-Selmer group is canonically isomorphic to \(\Sha(E/K)[p]\).

## A subspace lands in the genuine isogeny Selmer group

At a completion \(F\) containing \(\mu_p\), take \(X\in E(F)\). Its local \(p\)-Kummer class, after the inclusion in (1), belongs to the actual \(\varpi\)-Kummer subspace of \(H^1(F,B_p[\varpi])\) exactly when \(X\) is a norm of an element of \(J(\mathcal C_p)(F)\). For if \(\operatorname{Nm}Z=X\) and \([p]Y=X\), then \(W_0=\pi^*Y-Z\in B_p(\bar F)\), \(\varpi W_0\in B_p(F)\), and the Kummer cocycle of \(\varpi W_0\) is \(\pi^*(gY-Y)\). Conversely, equality with a \(\varpi\)-Kummer class gives such a \(W_0\) after adjusting it by a geometric \(\varpi\)-torsion point to make the cocycles equal. Then \(\pi^*Y-W_0\) is rational and has norm \(X\).

There is a fixed finite set of places of \(K\) outside which the original curve, its six disjoint marks and \(U\) have good reduction. At each other finite place \(v\nmid p\) the tamely ramified covering \(t^p=U\) has good reduction. Locally at each of its branch sections one takes a \(p\)-th root of a parameter times a unit, and all other sections are unramified. The cover remains totally ramified with the same smooth quotient on the special fiber. The norm map of the abelian schemes is smooth with connected special-fiber kernel, by the same argument on pullback and the equality of dimensions. It is onto on points over the local field by Lang's theorem on the residue field and smooth lifting. This remains true after the base change to \(H\). At the fixed exceptional places of \(K\), for \(p\) sufficiently large and distinct from their residue characteristics, \(E(K_v)/p=0\); the open pro-residue-characteristic subgroup and its fixed finite quotient prove this for any reduction type.

## The local norm at every study place

For all sufficiently large \(p\), at every \(v\mid p\) in \(K\) one has
\[
                      \operatorname{Nm} J(\mathcal C_p)(K_v)=E(K_v).
                                                                        \tag{N}
\]
We give a local argument using the actual fixed function \(U\). Write \(F=K_v\), \(k=\mathbf F_q\) for its residue field, and \(f=[k:\mathbf F_p]\in\{1,2\}\). The completion \(F\) is unramified. At inert \(p\), \(\#E(k)=(p+1)^2\). At split \(p\), the rational point \((0,15)\) has order three, whereas neither \(p\) nor \(2p\) is divisible by three and the Hasse upper bound is less than \(3p\) for large \(p\). Consequently \(p\nmid\#E(k)\). The formal logarithm identifies the first and second reduction kernels with \(p\mathcal O_F,p^2\mathcal O_F\), respectively. In particular \(E(F)/pE(F)\) is an \(f\)-dimensional \(\mathbf F_p\)-space and is a quotient of the length-two group \(E(W_2(k))\). The reduction kernel on \(E(W_2(k))\) maps isomorphically to this quotient.

Let \(\mathcal G\) be the length-two Greenberg transform of the smooth elliptic model. It represents \(R\mapsto E(W_2(R))\) over \(k\) and is an extension of \(E_k\) by a vertical additive line. In an étale local parameter \(t\), write a lift as \((t_0,t_1)\) in Witt coordinates. If \(D\) is the invariant tangent vector and \(v'\) is the additive coordinate of a vertical translate in the invariant frame, its effect on \(t_1\) is addition of \((Dt_0)^p v'\). This follows either by substituting in a function with square-zero vertical displacement or from the semilinearity \([u](0,b)=(0,u^p b)\) of length-two Witt vectors. These coordinates prove smoothness, the extension description and the asserted translation law locally. The group law supplies the global invariant frame. For the general finite-level construction see [Bertapelle and González-Avilés, *The Greenberg functor revisited*](https://arxiv.org/abs/1311.0051).

Remove the zeros and poles of \(U\) and the finitely many ramification points of its degree-three morphism. On this open the equation that the second Witt coordinate of \(U\) is zero gives a unique algebraic section \(s\) of \(\mathcal G\to E_k\): in any vertical coordinate the equation is affine with invertible slope \((DU)^p\). At a simple zero or pole the section in fact extends using the étale parameter \(U\) or \(1/U\). Denote the remaining open, deleting just the geometric ramification points, by \(E^\circ\).

Take \(P\in E^\circ(k_m)\) away from the six marked points, where \(k_m/k\) has degree \(m\). In the unramified extension \(F_m/F\) lifting \(k_m\), the étale parameter \(U\) lifts \(P\) to a point \(P'\in E(F_m)\) with \(U(P')\) the Teichmüller unit of its residue. Its reduction modulo \(p^2\) is \(s(P)\). That Teichmüller unit has a \(p\)-th root in \(F_m\), because \(k_m^\times\) has order prime to \(p\). Thus \(P'\) lifts to a point \(\widetilde P\in\mathcal C_p(F_m)\). There is also a fixed point \(\widetilde O\) over \(O\) with \(t=1\). The class of \(\operatorname{Tr}_{F_m/F}(\widetilde P-\widetilde O)\) in the Jacobian maps by the norm to \(\operatorname{Tr}_{F_m/F}(P')\). Modulo \(p^2\) this is the group trace of \(s(P)\) on \(\mathcal G\).

We show that every class modulo \(pE(F)\) is attained by such a trace, even with \(m=5\) uniformly. Write \(A_F=E(F)/pE(F)\). Each nontrivial complex character of \(A_F\) pulls back to a character of \(\mathcal G(k)\) whose restriction to the vertical \(\mathbf G_a(k)\) is nontrivial. The Lang isogeny of the connected group \(\mathcal G\) gives its rank-one multiplicative local system \(\mathcal L\), with an auxiliary coefficient prime different from \(p\). On \(k_m\) its trace is the original character applied to the group trace to \(k\), by telescoping Frobenius on the Lang covering. On the vertical line it is the Artin–Schreier local system of \(a v'\) for some \(a\in k^\times\). Indeed any character of \(k^+\) factors as \(\psi\circ\operatorname{Tr}_{k/\mathbf F_p}(a\,\cdot)\) with \(\psi\ne1\). The restriction and norm identities also follow from [Cunningham and Roe, *From the function-sheaf dictionary to quasicharacters of \(p\)-adic tori*](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/abs/from-the-functionsheaf-dictionary-to-quasicharacters-of-padic-tori/B73F28D3E18B5248F09015FCCB86641F).

Here \(s^*\mathcal L\) is geometrically nontrivial for every such \(a\). Riemann–Hurwitz gives total ramification order six for \(U:E\to\mathbf P^1\). Its six simple zeros and poles ensure that every geometric ramification point has finite nonzero image. The points and their indices \(e\in\{2,3\}\) spread out, after omission of finitely many \(p\), with their same indices and separable residue extensions. At each such geometric point, pass to an unramified extension containing the chosen ramification point and a local unit root. There is an étale local parameter \(t\) in which \(U=c+t^e\), with \(c\) a unit: start with the local defining parameter of the lifted ramification section and extract the \(e\)-th root of the multiplying unit on an étale neighborhood. This supplies length-two Witt coordinates on the entire vertical fiber, including meromorphic sections above a punctured disk.

Write \(c=(c_0,c_1)\) in these coordinates and use \(t\) for the reduction of the local parameter. The defining equation of \(s\) gives exactly
\[
 e t^{p(e-1)}t_1
  =-c_1+\sum_{j=1}^{p-1}\frac{\binom pj}{p}\,c_0^{p-j}t^{ej}
                                                              \quad\bmod p.
\]
Choose the regular local section \(t_1=0\). By the vertical translation law, \(s^*\mathcal L\) is a lisse factor across the point tensored with the Artin–Schreier system of \(a t_1/(Dt)^p\). The term from \(-c_1\) is a \(p\)-th power of a Laurent series over the geometric residue field up to a constant, so its principal part reduces, modulo \(h^p-h\), to order at most \(e-1\). The \(j=1\) term has pole order \(p(e-1)-e\), prime to \(p\), with nonzero coefficient \(a c_0^{p-1}/(e\,Dt(0)^p)\). The remaining terms have smaller pole order. The positive-order terms of \((Dt)^{-p}\) have orders divisible by \(p\) and cannot change this leading coefficient. Since \(p(e-1)-e>e-1\) at \(p>5\), the conductor at this point is exactly \(p(e-1)-e\). This argument includes \(c_1=0\).

For an explicit size bound, the sum of these Swan conductors is at most \(6p\). The rank-one systems are of finite order, hence pointwise of weight zero. The trace formula, the conductor Euler characteristic and the Weil bound on curves give absolute value at most \((6+6p)q^{m/2}\) for each nontrivial complete character sum on \(E^\circ(k_m)\): the number of punctures is at most six, the genus is one, and geometric nontriviality kills the degree-two invariant term. Removing the six marks adds at most six. Equivalently one can take the corresponding eigenspace of the finite cyclic Artin–Schreier cover and apply the curve Weil bound there. By character orthogonality for the group of size \(q\), each class in \(A_F\) occurs
\[
             {q^m\over q} + O\bigl((1+p)q^{m/2}\bigr)
\]
times among the traces of these actual lifted points, with an absolute implied constant. For \(m=5\), the main term exceeds the error for all sufficiently large \(p\) uniformly for \(f=1,2\). Since \(pE(F)\) is already in the norm by pullback, this proves (N).

## Recovering the exact usual group from the Prym Selmer condition

Let \(\Delta=\operatorname{Gal}(H/K)\). Give \(B_p[\varpi]\) its intrinsic action from \(B_p\); the image of the local \(\varpi\)-Kummer condition is stable under \(\Delta\). In fact conjugating \(\varpi\) multiplies it by the cyclotomic unit \((1-\tau^a)/(1-\tau)\), where \(a\in(\mathbf Z/p)^\times\). We claim
\[
 \Sha(E/K)[p]\ \simeq\
   \ker\!\left(\operatorname{Sel}_{\varpi}(B_p/H)^\Delta
               \longrightarrow H^1(H,W)\right) .                             \tag{S}
\]
After taking complex-conjugation invariants this also identifies the full group \(\Sha(E/\mathbf Q)[p]\), since the quadratic extension has degree prime to \(p\). The action includes the stated involution \(t\mapsto1/t\). It exchanges the two triples in \(W\).

For the forward inclusion, take an ordinary Selmer lift in \(H^1(K,E[p])\). Its global ambiguity is precisely the marked connecting map in (1). At every place, its original local Kummer point becomes a norm over \(H_w\): this follows at the study places from (N), at good places away from \(p\) by the smooth norm, and at the remaining fixed places because \(E(K_v)/p=0\). The local criterion puts the image in the true Prym Selmer group, and its projection to \(W\) vanishes.

Conversely, a class on the right descends to \(H^1(K,B_p[\varpi])\) by restriction and inflation, since \(|\Delta|\) is prime to \(p\). Its projection in \(H^1(K,W)\) vanishes for the same reason. Choose a lift \(\kappa\in H^1(K,E[p])\) using (1), and denote its image in \(H^1(K,E)[p]\) by \(\xi\). The local image of the descended class in \(H^1(H_w,J(\mathcal C_p))\) is zero: it is already a Kummer class for \(B_p\). By functoriality, this is the restriction of \(\pi^*\xi_v\). Corestriction, with \([H_w:K_v]\) prime to \(p\), proves that \(\pi^*\xi_v=0\). Under local Tate duality for abelian varieties the adjoint of pullback on first cohomology is the norm on points of the dual Jacobian. At the study places (N) makes the norm onto. At each remaining place it is onto modulo \(pE(K_v)\) by the arguments above, which suffices for a class killed by \(p\); archimedean places contribute nothing. The local pairings are perfect, hence \(\xi_v=0\) everywhere. Thus \(\kappa\) satisfies precisely the usual Selmer conditions. The calculation of the global connecting map proves both the asserted isomorphism and its independence of the lifts. No prior finiteness of either Tate–Shafarevich group enters.

## The very same covering and the original tame pairing

Let \(\ell\) be a sufficiently large split auxiliary prime, \(\lambda\mid\ell\) an orientation, \(p\mid\ell-1\) admissible with \(p\nmid D_1=\#E(\mathbf F_\ell)\), \(L=\log_g\bmod p\) the fixed angular reading, and \(L_r=L\circ N_{\mathbf F_{\ell^r}/\mathbf F_\ell}\). Write \(\phi\) for the auxiliary Frobenius, \(D_r=\#E(\mathbf F_{\ell^r})\) and \(a_r=\ell^r+1-D_r\). The six marks remain distinct and avoid \(O\) and 2-torsion. At a marked point \(A_i\), let \(u_i\in K^\times\) be the leading coefficient of \(U\) in the local parameter translated from the invariant differential at \(O\). The order is \(e_i=1\) on the first three and \(-1\) on the last three.

For \(\alpha\in\{1,\delta,-1-\delta\}\) choose the normalized \(F_\alpha\in K(E)^\times\) with divisor \([\alpha]^*(O)-N\alpha(O)\) and leading coefficient \(\alpha\) in the Néron parameter at \(O\). These divisors are principal because their kernel point sums are zero: the kernels are trivial, cyclic of order three, and \(E[2]\), respectively (\(-1-\delta\) is twice a sixth root of unity). Set
\[
 R_*=\prod_{\alpha}{F_\alpha(A)\over F_{\bar\alpha}(\bar A)},\quad
 J_* =1152j_\ell+L\!\left(R_*(d_-/d_+)^{-8}\right),\quad
 C_*=L\!\left(\prod_i u_i\right).
\]
All factors inside these fixed corrections are nonzero global numbers in \(K\). Then, in \(\mathbf F_p\) for every \(r\ge1\),
\[
   \sum_{Q\in E(\mathbf F_{\ell^r})\setminus(S_+\cup S_-)}
                      L_r(U(Q))=-r(D_r J_*+C_*).                         \tag{2}
\]

To prove this, let \(F_r\) be the Lang division function with divisor \(\ker(\phi^r-1)-D_r(O)\) used in the preceding marked pairing calculation. Weil reciprocity with \(U\) gives
\[
  \prod_{Q\in E(\mathbf F_{\ell^r})\setminus(S_+\cup S_-)} U(Q)
               =\prod_i (D F_r(A_i))^{e_i}\Big/\prod_i u_i .
\]
The six tame-symbol signs cancel, \(U(O)=1\), and \(F_r\) has simple zeros at all six marks. For \([p]Y_i=A_i\) take the unique base-field division points. Applying the leading-term division identity to each ratio with total exponent zero yields
\[
  \sum_i e_i L_r(D F_r(A_i))=-r D_r\sum_i e_i L(\Psi_p(Y_i)).
\]
In the plus column take \(Y_i=[\alpha]Y\) with \([p]Y=A\) and in the minus column take \(Y_i=[\bar\alpha]\bar Y\), where here \(\bar Y\) denotes the unique local division point of \(\bar A\) at the same chosen place. No global choice of a conjugate division point is needed. Commutation of \([p]\) and \([\alpha]\) gives the exact identity
\[
      \Psi_p([\alpha]Y) F_\alpha(Y)^{p^2}=F_\alpha([p]Y)\Psi_p(Y)^{N\alpha}.
\]
Its divisors and the leading coefficients at \(O\) agree. The base points and all denominators avoid the finitely many fixed exceptional specializations; since \([\alpha]A\ne O\), \(F_\alpha(Y)\ne0\) there. Taking logs kills the \(p^2\)-power. Summing \(N\alpha=1+3+4=8\) and using the original normalization \(144j_\ell=L(\Psi_p(Y)/\Psi_p(\bar Y))+L(d_-/d_+)\) proves (2), even when \(p\mid D_r\).

The Prym has its actual rank-six cyclotomic Tate lattice. Over \(\mathbf Q_p\) its rational first cohomology lies entirely in the nontrivial deck characters; over \(\mathbf Z_p[\zeta_p]\) its lattice is free of rank six since it has no additive torsion and this local cyclotomic ring is a discrete valuation ring. At \(\ell\) split in the cyclotomic field, specialize the nontrivial deck character giving trace \(\zeta_p^{L(U(Q))}\) at \(Q\) in the cohomological convention. More explicitly the fiber over a rational unbranched point has points \(t_j=\zeta_p^j t_0\); when \(\zeta_p\) reduces to \(g^{(\ell-1)/p}\), arithmetic Frobenius sends \(j\) to \(j+L(U(Q))\). Its action on functions by pullback gives the indicated trace on the chosen eigenline. The six ramified fibers have no nontrivial deck component, and neither \(H^0\) nor \(H^2\) of the smooth complete curve contributes one. Thus its rank-six Frobenius polynomial is the nontrivial character \(L\)-polynomial on this punctured elliptic curve. This equality is in characteristic zero on the actual Prym; one need not specialize cohomology of the trivial character on an open curve.

Now reduce that integral Frobenius polynomial modulo \((\zeta_p-1)^2\), writing \(\zeta_p=1+\varepsilon\). Its \(r\)-th power trace is \(-(D_r-6)+\varepsilon r(D_rJ_*+C_*)\) by (2). Since \(\ell\equiv1\bmod p\), \(D_r=2-a_r\bmod p\). The six Newton identities (\(p>5\)) and coprime factor lifting at \(D_1\ne0\bmod p\) give the two summands:
\[
 \begin{split}
    Q_E(z)&=1-a_1(1-\varepsilon J_*)z+\ell(1-2\varepsilon J_*)z^2,\\
    Q_{\rm branch}(z)&=(1-z)^4-\varepsilon(2J_*+C_*)z(1-z)^3 .
 \end{split}
\]
Indeed the elliptic root power sums change by \(-rJ_*a_r\) and the four boundary roots have total first-order change \(r(2J_*+C_*)\), exactly the signed trace above. These are local Frobenius summands, with no assertion of a global splitting of (1). The marked pairing is therefore read on the same abelian variety for which the first layer receives the usual Selmer image. Proving that this image vanishes at infinitely many study primes would require a further global bound on the displayed Prym Selmer group or on its indicated subspace.

## A fixed arithmetic normalization of the covering

There is a single global twist which reads the Mordell–Weil pairing itself on the elliptic Frobenius summand. Take
\[
             c=R_*(d_-/d_+)^{-8}\in K^\times,\qquad U_{\rm norm}=cU .
\]
The denominators are conjugate and the functions \(F_\alpha\) are conjugate to \(F_{\bar\alpha}\), by their specified Néron leading coefficients. Hence \(c\bar c=1\) and the involution giving descent of the covering still applies. The global choices of denominator generators can change \(c\) by a sixth root of unity; for \(p>5\) that root already has a \(p\)-th root in \(\mu_6\), giving an isomorphic covering.

The marked geometric divisor and all six individual \(K\)-rational ramification points are unchanged. The invariant torsion extension (1), including its complete marked Kummer map, is unchanged by the same divisor argument; equivalently the twist is through the deck group which acts identically on \(B_p[\varpi]\). The forward and reverse Selmer comparisons continue to hold. At the fixed places of nonzero valuation of \(c\), the original curve's local \(p\)-Kummer space vanishes for all sufficiently large study primes. In (N) use the branch point \(H_1\) as reference, since \(U_{\rm norm}(O)=c\) need not have a \(p\)-th root. Subtracting \(H_1\) changes the observed class from \(\operatorname{Tr}(P')\) to \(\operatorname{Tr}(P')-mA\). This permutes the target classes. The first Witt calculation uses the new nonzero critical values of \(cU\) and gives exactly the same conductors.

On every unbranched auxiliary fiber each logarithm in (2) increases by \(rL(c)\). There are \(D_r-6\) terms. Thus the new two constants are
\[
            J_{\rm norm}=J_*-L(c)=1152 j_\ell,\qquad
            C_{\rm norm}=C_*+6L(c).
\]
In the fixed normalized covering \(t^p=U_{\rm norm}\) the complete coprime elliptic factor is therefore
\[
      1-a_1(1-1152\varepsilon j_\ell)z
                   +\ell(1-2304\varepsilon j_\ell)z^2 .
\]
In particular its determinant reads the full marked pairing even when \(a_1=0\bmod p\). Its first-order term has no logarithm of a compensating constant; the boundary factor retains \(C_{\rm norm}\). Equation (S) recovers the usual group from the actual Prym of this same normalized cover. A uniform global estimate for the kernel in (S) is still required for the infinitely-many-primes question.
