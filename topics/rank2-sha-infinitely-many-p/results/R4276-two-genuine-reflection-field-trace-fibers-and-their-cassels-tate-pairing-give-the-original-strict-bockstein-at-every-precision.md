# R4276 — Two genuine reflection-field trace fibers and their Cassels–Tate pairing give the original strict Bockstein at every precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-genuine-reflection-field-trace-fibers-and-their-cassels-tate-pairing-give-the-original-strict-bockstein-at-every-precision.md)。以下保留全部证明正文。

# Two genuine reflection-field trace fibers and their Cassels–Tate pairing give the original strict Bockstein at every precision

Use the hypotheses, the marked cyclic generator and the local solubility theorem of the [trace torsor construction](../notes/2026-12-14-the-actual-reflection-field-trace-torsor-realizes-the-original-beilinson-flach-boundary-in-the-reduced-usual-primary.md). Write $N=p^n$, $M/\mathbf Q$ for the imaginary quadratic field, $\epsilon$ for its character, $A=E^\epsilon$, and $F_n=M_n^{\langle c\rangle}$. For $B=E,A$ write
$$
 R_n(B)=\operatorname{Res}_{F_n/\mathbf Q}B,\qquad
 J_n(B)=\ker(\operatorname{Tr}:R_n(B)\to B),\qquad
 \delta_{n,B}(P)=[\operatorname{Tr}^{-1}(P)].
$$
For both curves and every rational point these are usual locally trivial classes killed by $N$. For $E$ the local proof in the cited note applies verbatim over $M$, where the two curves are isomorphic. Define the sign of the Cassels–Tate pairing by using the Kummer boundary on its global first argument and the finite Weil pairing with a compact-support lift of its second argument, as in (3) below.

There is an integral isomorphism $D_n:J_n(A)^\vee\to J_n(E)$ over $\mathbf Q$. For fixed $T\in A(\mathbf Q)$ and any $P\in E(\mathbf Q)$ form
$$
 h_n(T,P)=\big\langle\delta_{n,A}(T),
                     D_n^{-1}\delta_{n,E}(P)\big\rangle_{\rm CT}
            \ \in N^{-1}\mathbf Z/\mathbf Z.                           \tag{1}
$$
These readings satisfy $p h_{n+1}=h_n$. They give a bilinear pairing $H_M$ on the two actual point lattices with values in $\mathbf Z_p$, where $h_n(T,P)$ corresponds to $H_M(T,P)\bmod N$ divided by $N$.

Let $w$ be an integral multiple, with nonzero $p$-adic scalar, of the original strict two-point direction $\ell_2P_1-\ell_1P_2$, $\ell_i=\log_\omega P_i$. Choose the multiple so its Kummer class has an integral compact-support lift $\widetilde w$. Let $b$ denote the integral anticyclotomic coordinate of the preceding note. Then
$$
                 2H_M(T,w)=\langle b\cup\kappa(T),\widetilde w\rangle
                                  \quad\text{in }\mathbf Z_p.          \tag{2}
$$
Here the right side is the Artin–Verdier trace with the principal polarization of $E$. Reversing the convention for Cassels–Tate reverses the left side. Changing $\gamma$ changes the integral coordinate; the same generator must be used on both sides. Thus one obtains the R4244 reading, up to its specified scalar normalizations, from two actual trace fibers. For a nonzero integral right side of valuation $d$ the Cassels–Tate value of these fibers has order exactly $p^{n-d}$ for every $n>d$. The second fiber is a linear combination of the fibers of the two fixed rational points $P_1,P_2$, using their strict coefficients modulo $N$.

## Integral duality of the two norm varieties

Use the principal polarizations of the two curves and the product polarization of their restrictions of scalars. Dualizing the norm sequence identifies $J_n(A)^\vee=R_n(A)/A_{\rm diag}$. Over $M$ identify $A$ with $E$ using the fixed quadratic twist. On tuples indexed by $j\in\mathbf Z/N$, with $\gamma[j]=[j+1]$, use the operator
$$
                                 D=\gamma-\gamma^{-1}.
$$
It commutes with translations, and the action of the chosen reflection conjugates it to $-D$. This cancels the sign on the twist identification, so it descends from $R_n(A)$ to $R_n(E)$ over $\mathbf Q$. On the integral permutation lattice it has kernel exactly the diagonal and image exactly the sum-zero lattice: $D=\gamma^{-1}(\gamma^2-1)$, and $\gamma^2$ permutes the odd number $N$ of labels transitively. Therefore the induced map of the quotient lattice onto the sum-zero lattice is unimodular. Taking the corresponding integer maps of products of elliptic curves gives the claimed isomorphism $D_n$, including on the group schemes over the good open.

Let $\rho_n:J_n(A)[N]\to E[N]$ be the marked quotient of the preceding note. After the twist identification, its Cartier dual with respect to the Weil pairing sends $Q\in E[N]$ to the class of the tuple $(jQ)_j$ modulo constant tuples. Indeed pairing such a tuple against $(a_j)_j$ of sum zero gives the pairing against $\sum j a_j$. A change of lift of any $j$ adds $NQ=0$. In the chosen shift convention $D$ acts on this tuple by replacing its $j$-coordinate with $(j-1)Q-(j+1)Q$. In other words,
$$
                   D_n\,\rho_n^\vee(Q)=(-2Q)_{\rm diag}
                                          \quad\text{in }J_n(E)[N].
$$
This is a map into the sum-zero subgroup since $NQ=0$.

If $P\in E(\mathbf Q)$ and $NQ=P$, the diagonal tuple of $Q$ traces to $P$. Its coboundary is the diagonal tuple of $\kappa_N(P)$. Consequently the composite of $\rho_n^\vee$ on finite Kummer classes, passage to $H^1(J_n(A)^\vee)$, and $D_n$ is exactly $\delta_{n,E}(-2P)$. This also holds for every residue of $E(\mathbf Q)\otimes\mathbf Z_p$ modulo $N$.

## The finite pairing and its inverse limit

Write $U$ for the good open with the chosen set of places removed. For an abelian scheme $J/U$ with dual $J^\vee$, a class $x\in\Sha(J)$ with its unique extension $x_U$, and a compactly supported finite class $\widetilde v\in H_c^1(U,J^\vee[N])$, the Poincaré biextension formula gives
$$
 \langle x,\operatorname{im}(\widetilde v)\rangle_{\rm CT}
       =\operatorname{tr}_U\big(\partial_N x_U\ \cup_{e_N}\ \widetilde v\big).
                                                                         \tag{3}
$$
The map on the second entry passes through $H_c^1(U,J^\vee)$ and its image in $H^1(U,J^\vee)$, identified with the usual $\Sha$ on this image. To see the compatibility in (3), the Poincaré morphism $J\otimes^{\mathbf L}J^\vee\to\mathbf G_m[1]$ pairs a global first class with a compact second one. Restrict its second entry to $J^\vee[N]$. The multiplication-by-$N$ triangle on the first entry factors this restriction through the connecting map to $J[N][1]$ and the pairing $J[N]\otimes J^\vee[N]\to\mu_N$. The latter pairing is the Weil pairing, by its definition from the two division trivializations of the biextension. Applying cohomology with supports and the trace to $\mathbf Q/\mathbf Z$ gives (3), with the uniform sign specified above. The good-open identification and the biextension realization of Cassels–Tate are [Milne, Arithmetic Duality Theorems, II.5.5–5.7 and Appendix C](https://www.jmilne.org/math/Books/ADTnot.pdf); the comparison with the homogeneous-space pairing is also spelled out by [González-Avilés, Appendix, equations (10)–(11)](https://www.ms.u-tokyo.ac.jp/journal/abstract_e/jms100207_e.html).

The rational strict direction has a compact lift because of its local vanishing. Scaling by a fixed power of $p$ gives an integral lift: use the compact-support cone on integral cochains and the finite generation of local and global cohomology, or take a multiple in the image of $H_c^1(U,T_pE)$ after rationalization. Real places are taken in Tate's convention at the odd prime $p$. Reduce this specified lift modulo $N$ and push it through $\rho_n^\vee$. Formula (3), adjunction of $\rho_n$ and its dual, and the negative sign in the double boundary of the trace fiber give
$$
       -2h_n(T,w)
           =-\operatorname{tr}_U\big((b_n\cup\kappa_N(T))
                              \cup_{e_N}\widetilde w_n\big).            \tag{4}
$$
The finite trace on the right is the integral trace reduced modulo $N$ and embedded by $a\mapsto a/N$. Formula (4) identifies both global classes in the ordinary pairing. Existence of an abstract dual class of large order would not identify the original points.

For general rational $P$, the trace $R_{n+1}(A)\to R_n(A)$ restricts to $J_{n+1}(A)\to J_n(A)$ and pushes $\delta_{n+1,A}(T)$ to $\delta_{n,A}(T)$. Its dual on the quotients by the diagonal is repetition of coordinates. This commutes with $\gamma-\gamma^{-1}$ and on $J_n(E)$ is induced by the inclusion $R_n(E)\to R_{n+1}(E)$. The sum of a repeated tuple is $p$ times the old sum, so the latter map pushes $\delta_{n,E}(P)$ to $\delta_{n+1,E}(pP)$. Functoriality of Cassels–Tate now gives $h_n(T,P)=p h_{n+1}(T,P)$, as claimed. Each $h_n$ factors through point residues modulo $N$ so the limit extends to the completed point lattices. Passing (4) to that limit proves (2).

Whenever $s_M\ne0$, $H_M(T,-)$ is nonzero on the rational strict direction and has a rank-one kernel on the span over $\mathbf Z_p$ of the two fixed independent points. Any compatible family of point norms lies in its kernel because its trace fibers are trivial at every level. It takes additional arithmetic information to show that a primitive element of this kernel is represented by such norms; Cassels–Tate orthogonality to a single family of fibers does not suffice.
