# R4272 — The actual reflection-field trace torsor realizes the original Beilinson–Flach boundary in the reduced usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-actual-reflection-field-trace-torsor-realizes-the-original-beilinson-flach-boundary-in-the-reduced-usual-primary.md)。以下保留全部证明正文。

# The actual reflection-field trace torsor realizes the original Beilinson–Flach boundary in the reduced usual primary

Let $E:y^2=x^3+225$. Fix an imaginary quadratic field $M$ in which the primes of the level of $E$ split and for which the twist $A=E^\epsilon$ by the character of $M$ has analytic rank one. Fix $T\in A(\mathbf Q)$ of infinite order. Let $p$ be a sufficiently large ordinary prime split in $M$. Write $M_n/M$ for the degree $N=p^n$ layer of the anticyclotomic $\mathbf Z_p$-extension. Choose complex conjugation $c$ and a topological generator $\gamma$ of this extension. Put
$$
 F_n=M_n^{\langle c\rangle},\qquad R_n=\operatorname{Res}_{F_n/\mathbf Q}A,
 \qquad J_n=\ker(\operatorname{Tr}:R_n\longrightarrow A).
$$
The fiber $X_n(T)=\operatorname{Tr}^{-1}(T)$ is a torsor for the connected abelian variety $J_n$ of dimension $N-1$. Over the algebraic closure its structural map is the sum of $N$ elliptic coordinates. In particular the trace used here is from the non-Galois degree-$N$ field $F_n$.

Take $S$ to include $p$, the infinite place, the ramified primes of $M$, and the primes of bad reduction of the two fixed curves. Write $U=\operatorname{Spec}\mathbf Z[1/S_{\mathrm f}]$. All the trace maps extend over $U$, using the finite étale normalization in $F_n$. Use the same letters for these extensions. Let $b\in Z^1(G_{\mathbf Q,S},\mathbf Z_p(\epsilon))$ describe the action on the anticyclotomic tower in the chosen coordinates, with $b(c)=0$ and $b(\gamma)=1$. Write $b_n=b\bmod N$.

**Theorem.** The class $\xi_n=[X_n(T)]$ belongs to the usual $\Sha(J_n/\mathbf Q)[N]$. There is a surjection of finite étale groups $\rho_n:J_n[N]\to E[N]$ such that, with the differential $dP(g)=gP-P$,
$$
 \rho_{n,*}\,\partial_N [X_n(T)]_U
       =-b_n\cup\kappa_N(T)\quad\text{in }H^2(U,E[N]).                 \tag{1}
$$
Here $\partial_N$ is the Kummer boundary on $H^1(U,J_n)$, and the coefficient on the right uses $A[N]\otimes\epsilon=E[N]$. In characteristic zero the right side, through the single $p$-adic inverse system, gives the marked central boundary of the original [transverse Beilinson–Flach class](../notes/2026-12-14-a-transverse-principal-part-of-the-genuine-beilinson-flach-class-has-the-original-strict-heegner-bockstein-as-its-boundary.md) after its specified rank-one point and character normalizations. The projected connecting map on the native integral cyclotomic cochain is the same cup operation at every cyclotomic specialization.

Suppose that the R4244 strict pairing $s_M$ of $b\cup\kappa(T)$ with the original two-point strict direction is nonzero. There is a constant $C=C(E,M,T,p)$ such that, for all $n>C$, the image of $\xi_n$ in
$$
 \Sha(J_n/\mathbf Q)[p^\infty]\big/p^n\Sha(J_n/\mathbf Q)[p^\infty]
$$
has order at least $p^{n-C}$. Its image modulo the maximal divisible subgroup has at least this order as well. The fixed menu of $65$ fields established in R4244 gives this conclusion for at least two fields at every sufficiently large ordinary $p$ split in the menu.

## Local solubility

The diagonal map $A\to R_n$ followed by trace is $[N]$, so $N\xi_n=0$. After base change to $M$, the fiber is the cyclic trace fiber for $M_n/M$, since $F_n\otimes_{\mathbf Q}M=M_n$. For the local statement it suffices to show that this cyclic trace is surjective on points at every place of $M$. Indeed restriction followed by corestriction from the quadratic local base change multiplies the class by $2$, a unit on its $p$-primary part. If the local algebra is a product, its trace contains the trace from any one factor.

Away from $p$ the tower is unramified. At a finite place of residual characteristic different from $p$, the formal reduction kernel permits division by the local $p$-power degree. On the connected component of the smooth special fiber the norm from a finite residue extension is onto. For example Lang's theorem makes cyclic $H^1$ of that component's points zero, and for the finite cyclic module of its points the kernel and cokernel formula gives vanishing of Tate $H^0$. The smooth reduction map lifts points. At bad primes the geometric component group of the fixed Néron model has order prime to all sufficiently large $p$, also after unramified extension. A bottom component can be reached by tracing a bottom point whose component is divided by the degree. The remaining error is in the connected subgroup, where the preceding argument applies.

At the two places over $p$ we may suppose $p\nmid h_M$. Their inertia subgroups are interchanged by inversion in a procyclic group, so are equal. The quotient by inertia is unramified everywhere and has trivial $p$-part, hence these places are totally ramified. The curve $A$ is locally isomorphic to $E$. Its reduction at $p$ has order prime to $p$: the rational point $(0,15)$ has order three, and for sufficiently large $p$ the only possible multiple of $p$ in the Hasse interval is $p$. On the formal group the cokernel of the trace is $G/(1-u)G$, where $G$ is the local cyclic Galois group and $u$ is the ordinary unit root. Since $1-u$ is a unit, the formal trace is onto. Multiplication by the local degree on the unchanged reduction group is onto as well. This uses diagram (B.1), including its lower horizontal isomorphism, in [Mazur–Rubin, Appendix B](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf). There is no odd-primary obstruction at infinity. This proves the usual local conditions.

## The finite cochain and the cyclotomic family

Index the embeddings of $F_n$ by $j\in\mathbf Z/N$, with $[j]=\gamma^j\langle c\rangle$. The action on these labels is $g[j]=[b_n(g)+\epsilon(g)j]$. In $P_n=\mathbf Z_p[\mathbf Z/N]$ let $I_n$ be the usual augmentation ideal. As a Galois lattice $T_pJ_n=T_pA\otimes I_n$. The affine action on $P_n$ is inversion or the identity followed by multiplication by a group element. It therefore preserves $I_n^2$, acts through $\epsilon$ on $I_n/I_n^2$, and
$$
 I_n/I_n^2\simeq(\mathbf Z/N)(\epsilon),\qquad [j]-[0]\longmapsto j.
$$
Indeed the presentation $\mathbf Z_p[Y]/((1+Y)^N-1)$ gives the sole relation $NY=0$ in degree one. Tensoring the marked quotient with $A[N]$ gives $\rho_n$.

For any coefficient module $D$ carrying a continuous action, lift a one-cocycle $x$ by the additive section $x(g)\mapsto x(g)\otimes[0]$ of the sum map on $D\otimes P_n$. Its two-coboundary is
$$
     g x(h)\otimes\big([b_n(g)]-[0]\big).
$$
The marked quotient sends this to $b_n(g)\,g x(h)$. For $x=\kappa_N(T)$ the second Kummer boundary introduces the minus sign in (1). In detail choose $P$ with $NP=T$ and $B=P\otimes[0]$. Then $NB$ is a lift of $T$ to $R_n$. The cocycle $gNB-NB$ represents the trace fiber. Its $N$-division in $J_n$ is the cochain $gB-B-x(g)\otimes[0]$. Taking its differential gives exactly the negative of the previous two-coboundary. All lifts and differences are defined over the maximal extension unramified outside $S$: the division cover of the integral point $T$ is finite étale over $U$.

This connecting computation also applies with $D$ the lattice for $A$ tensored with any finite quotient of the native cyclotomic Iwasawa algebra carrying the inverse universal twist. For an integral smoothed Kato representative apply the displayed cochain identity to its cocycle. The trace permutations between layers send $[j]$ to $[j\bmod p^n]$ and respect the section and its projected cocycle. In the inverse limit the operation is $b\cup\mathbf z_A$, tensored with characteristic zero when passing to the cyclotomic germ. The raw anticyclotomic coordinate of R4244 is a nonzero scalar times $b$; its rank-one theorem gives $z_M(0)=d_{M,p}\kappa(T)$ with $d_{M,p}\ne0$. These are the scalars needed to recover its exact normalization. This cochain calculation requires no reduction modulo $p^n$ of a characteristic-zero power series field.

## Order in the ordinary locally trivial group

The nonzero strict pairing shows that $t=b\cup\kappa_{T_pA}(T)$ has nonzero rational image in $H^2(G_{\mathbf Q,S},T_pE)$. This integral cohomology group is finitely generated over $\mathbf Z_p$. The image of $t$ in its quotient by $p^n$ has order at least $p^{n-C}$ for a fixed $C$, by projecting to a free coordinate where $t$ is nonzero. The coefficient sequence injects this quotient into $H^2(G_{\mathbf Q,S},E[N])$. Its image continues to have the same order in étale cohomology of $U$. In degree two the edge map from fundamental-group cohomology for a finite locally constant sheaf is injective: on the universal pro-étale covering by connected finite étale covers the sheaf is constant, and any one-torsor is already trivial on a further finite étale cover. The five-term sequence gives the assertion.

Over the good open $U$ each element of the usual $\Sha(J_n/\mathbf Q)$ has a unique extension to $H^1(U,J_n)$. More precisely the subgroup locally trivial at the removed places identifies with $\Sha$ under restriction, by [Milne, Arithmetic Duality Theorems, II.5.5](https://www.jmilne.org/math/Books/ADTnot.pdf). If $p^k\xi_n=p^n\eta$ in the usual primary, the equality holds on $U$, so $p^k$ kills the left side of (1). The preceding order bound gives $k\ge n-C$. Division by a divisible subgroup cannot reduce this lower bound because that subgroup is contained in $p^n\Sha[p^\infty]$.

The torsors occur on abelian varieties of growing dimension. Their orders measure failure of global solubility of the trace fibers even though every local trace is onto. To conclude finiteness of the original $\Sha(E/\mathbf Q)[p^\infty]$ by the [actual norm dichotomy](../notes/2026-12-14-a-one-factor-bound-for-actual-anticyclotomic-point-norms-and-the-exact-dichotomy-for-capitulation-of-the-original-usual-primary.md), a positive bottom direction still needs traces exceeding the bound of its second case.
