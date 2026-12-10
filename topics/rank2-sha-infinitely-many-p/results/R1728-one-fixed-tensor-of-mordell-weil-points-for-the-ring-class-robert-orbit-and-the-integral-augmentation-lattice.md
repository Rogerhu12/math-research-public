# R1728 — One fixed tensor of Mordell–Weil points for a ring class Robert orbit and its integral augmentation lattice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-fixed-tensor-of-mordell-weil-points-for-the-ring-class-robert-orbit-and-the-integral-augmentation-lattice.md)。以下保留全部证明正文。

# One fixed tensor of Mordell–Weil points for a ring class Robert orbit and its integral augmentation lattice

Use $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $F=J_q$, $G=\operatorname{Gal}(F/K)$ and $N=(q+1)/6$ as in [the integral Mordell–Weil and cyclic descent formula](../notes/2026-12-10-the-mordell-weil-lattice-of-the-ring-class-robert-orbit-and-the-exact-capitulation-class-of-its-first-derivative.md). In this section fix $q$. Choose a complex uniformization of $E$ for the original differential, a Betti generator of its CM lattice, and the resulting compatible primitive division marks. For varying good inert $p\nmid 330q$ use their realizations and the cyclotomic basis from the complex roots of unity. Keep the point at the $q$-factor and the original normalized rational-residue and involution trace fixed. For each $p$ choose an embedding of $\overline{\mathbf Q}$ in $\mathbf C_p$ and use its place of $F$. Denote by $z_{q,p}$ the class from the smoothed Robert function with this marking. The previous result puts it in $E(F)\otimes\mathbf Z_p$, and identifies its nonzero Fourier components with the simple central zeros.

Write $\mathscr S_q$ for this set of complex characters, taking the same CM type and the idempotent convention as in that result. Work in the vector space
$$
             M_q=(E(F)\otimes\mathbf Q)\otimes_{K}\overline{\mathbf Q}
$$
for the selected embedding of the CM endomorphisms. For every $\vartheta\in\mathscr S_q$ there are a point vector $P_\vartheta\in e_\vartheta M_q$ and a scalar $d_\vartheta\in\overline{\mathbf Q}^{\,\times}$, both fixed independently of $p$, for which
$$
            z_{q,p}=\frac{p+1}{p}
                \sum_{\vartheta\in\mathscr S_q}
                   d_\vartheta\,\log_{E,p}(P_\vartheta)\,P_\vartheta.        \tag{1}
$$
This equality is after the chosen scalar extension to $\mathbf C_p$. A logarithm of a point vector means the linear extension of the ordinary group logarithm for the fixed differential and place. The same assertion can be expressed by saying that $p z_{q,p}/(p+1)$ is the contraction of one tensor in $M_q\otimes M_q$. The tensor uses genuine rank-one Mordell–Weil points and includes the algebraic periods of the Artin projections at $q$. In particular for every algebraic linear functional $\ell$ on $M_q$ and every such sufficiently large $p$ one has
$$
 \ell(z_{q,p})=0\quad\Longleftrightarrow\quad
                 \ell(P_\vartheta)=0\ \text{for every }\vartheta\in\mathscr S_q .
                                                                            \tag{2}
$$

## The fixed realizations

Fix a surviving character and put $f=\theta_{\psi_E\vartheta^{\pm1}}$, using the character belonging to the chosen component. Fix its weight-two modular abelian variety $A_f$, an invariant differential on the $f$-part, a compatible polarization and a Betti plus vector. The period $\Omega_f$ has the normalization in Burungale–Kobayashi–Ota (B.3). The Hecke component of $A_f(\mathbf Q)\otimes\overline{\mathbf Q}$ is a line by analytic rank one and Gross–Zagier–Kolyvagin. Fix any nonzero vector $Q_f$ on it.

On the $f$-part extend the archimedean Néron–Tate pairing bilinearly to the Hecke projector, as in Appendix A of Burungale–Kobayashi–Ota. The finite Hecke field is totally real and the projector for the chosen real place is self-adjoint. Its component of a nonzero rational Mordell–Weil generator has positive height. Thus one can in particular start with its Hecke projection for $Q_f$. Their Theorem B.3(a)–(c) gives, for the Beilinson–Kato class with the chosen plus vector,
$$
 \lambda_{f,p}(\operatorname{loc}_p z_{f,p})
 =\frac{p+1}{p}\ c_f\,\lambda_{f,p}(Q_f)^2,\qquad
       c_f=\frac{L'(f,1)}{\Omega_f\langle Q_f,Q_f\rangle_\infty}
              \in\overline{\mathbf Q}^{\,\times}.                         \tag{3}
$$
Indeed $a_p(f)=0$. Their proof in Theorem A.6 uses a Heegner point on the $f$-part. Even if that auxiliary choice varies with $p$, it is an algebraic multiple of the fixed $Q_f$ in this one-dimensional space. In (3) both its squared logarithm and its projected height change by the square of this multiple. This also proves the stated algebraicity for the fixed choice. The finite rational Selmer line is the Mordell–Weil line and its localization is nonzero by the preceding result. Formula (3) therefore identifies the global class with $((p+1)/p)c_f\lambda_{f,p}(Q_f)\,Q_f$ in that line. [Burungale–Kobayashi–Ota, Theorem A.6, §B.2.1 and Theorem B.3](https://doi.org/10.1017/S147474802300021X)

We specify why transporting this formula adds only fixed algebraic factors. Extend a number field of coefficients once to contain $K$, the character values and the required isogenies and idempotents. The induced CM–Artin summand is a summand of the degree-one realization of $\operatorname{Res}_{F/\mathbf Q}E$. To see it, over $K$ take the $\vartheta$-projector of the regular representation of $G$ on the restriction of scalars, and the chosen CM projector of $E$. Induction to $\mathbf Q$ takes this pair together with its conjugate. All these projectors and induction maps are algebraic correspondences with the extended coefficients. The induced summand and the $f$-summand of $A_f$ have isomorphic two-dimensional Galois representations, by the CM Fourier coefficients. A nonzero morphism between them can be fixed over the number field of coefficients: Tate–Faltings identifies the morphism space after completion with the Galois morphism space, also after applying both algebraic projectors. The latter is a line by irreducibility of the induced character, since the two infinity types on restriction to $K$ differ. A fixed nonzero algebraic morphism is an isomorphism of the rational summands. Its Betti, de Rham and all its étale realizations are compatible by functoriality of isogenies and algebraic projectors.

Use the de Rham isomorphism of this morphism to prescribe the comparison of differential lines in Kato, Lemma 15.11. Its Betti and étale realizations then have the two separate uniqueness properties of that lemma. It is important here that these are weight-two abelian summands. A formal identification of the two isomorphisms in arbitrary weights does not follow from the two uniqueness statements alone. With this choice the original CM–Artin Betti vector maps to a fixed Betti vector at $f$. Its plus projection differs from the chosen plus vector by a fixed nonzero algebraic scalar. The original nonzero CM-Betti generator has nonzero plus projection on induction, where the two conjugate lines are exchanged. Kato (15.16.1) compares the corresponding elliptic and modular classes, linearly in this vector. This argument uses no comparison of variable Iwasawa generators. [Lei–Loeffler–Zerbes, Lemma 2.26 and Theorem 2.28, citing Kato §§15.11–15.16](https://arxiv.org/pdf/1112.5579)

There are two further normalizations. In the conductor $90q$ elliptic-unit transfer, the ordinary twisted trace followed by restriction is $N e_\vartheta$ applied to the original class over $F$, by the character-weighted restriction–corestriction formula. Thus the use of $e_\vartheta$ contributes the fixed denominator $N$. The $(11)$ smoothing contributes $121-\bar\psi_E((11))=132$, since $\vartheta$ is trivial on rational ideals. The normalization by representative multiplicities, if one writes the transfer using all old unit representatives, is the same on both sides. These are characteristic-zero comparisons and do not discard the denominator when $p\mid N$. The complex marking fixes the identification of the one-dimensional Betti Artin representation on the $F$-split fiber. The local $p$-adic realization used for twisting is consequently the realization of this fixed vector, not a newly chosen generator for each character.

Transport $Q_f$ back and project onto the chosen copy of $E$ on restriction over $F$ to obtain $P_\vartheta$. Equivalently this is the Shapiro point correspondence to the $\vartheta$-part of $E(F)\otimes\overline{\mathbf Q}$. It is nonzero since the rational Selmer line is nonzero and the point correspondence induces the same map on Kummer cohomology. On the $f$-part the pullback of the fixed differential of this copy of $E$ is an algebraic nonzero multiple of the fixed $f$-differential. This is seen after splitting the restriction of scalars over $F$: evaluation on a coordinate is nonzero on a character line, and the original CM differential selects its holomorphic embedding. Hence $\lambda_{f,p}(Q_f)$ is a fixed algebraic nonzero multiple of $\log_{E,p}(P_\vartheta)$ in the chosen embedding. This factor includes the change of Artin frame at the selected coordinate. The preceding comparisons combine with (3) to give $d_\vartheta$ and (1). The non-surviving components are zero by the integral orbit result.

## Independence at each study prime

For a CM elliptic curve the map
$$
 \log_{E,p}:\ (E(F)\otimes\mathbf Q)\otimes_K\overline{\mathbf Q}
                        \longrightarrow\mathbf C_p
$$
is injective as a map of $\overline{\mathbf Q}$-vector spaces, when $\overline{\mathbf Q}$ acts through the fixed embedding. For clarity, choose a $K$-basis consisting of rational multiples of actual points. A tuple of independent such points has Zariski-dense cyclic subgroup in the corresponding power of $E$. Indeed a positive-dimensional proper abelian subvariety containing a multiple of that tuple would be killed by a nonzero homomorphism to $E$, giving a relation over $\operatorname{End}^0(E)=K$. The same conclusion for a finite subgroup is immediate. A logarithmic relation would put the group logarithm of a nonzero multiple of the tuple in a proper algebraic hyperplane. The $p$-adic analytic subgroup theorem would put a further multiple of the tuple in a connected subgroup with Lie algebra contained in that hyperplane, a contradiction. The multiples can be taken in the formal neighborhood, and the differential of a CM endomorphism is its chosen embedding. [Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768)

The $P_\vartheta$ are independent over $\overline{\mathbf Q}$ because they lie on distinct nonzero character lines. Applying the injectivity just proved to $\sum_\vartheta d_\vartheta\,\ell(P_\vartheta)P_\vartheta$ proves (2). In particular a group-algebra operator over algebraic numbers either kills the selected character line or preserves a nonzero coefficient there at every study prime.

## The integral test at the first auxiliary layer

For $a=v_pN>0$, write $G=P\times H$ with $P$ cyclic of order $p^a$ and $|H|$ prime to $p$. Put $z'=\operatorname{Tr}_H z_{q,p}$, let $\sigma$ also denote the induced generator of $P$, and set
$$
 A=\mathcal O[X]\Big/\prod_{j=1}^{a}\Phi_{p^j}(X),\qquad
 A'=\prod_{j=1}^{a}\mathcal O_j,\qquad
             \mathcal O_j=\mathcal O[\zeta_{p^j}] .
$$
Here “first” refers to reduction modulo $p$ of the auxiliary derivative at $q$; the original $(11)$ smoothing remains in $z'$. Let $M$ be the kernel of the $P$-norm in $E(F^H)\otimes\mathbf Z_p$. Send $X$ to $\sigma$. The absence of residual $p$-torsion in $E(F)$ and the Kummer descent in the preceding note imply
$$
 \kappa_{q,1}\ne0
 \quad\Longleftrightarrow\quad
       A/pA\longrightarrow M/pM,\quad f\longmapsto f(\sigma)z'
             \ \text{is injective}.                                     \tag{4}
$$
Indeed $M$ is saturated inside the full lattice since it is a kernel. Restriction from $K$ is injective. Modulo $p$ the operator on $z'$ is a nonzero scalar times $(\sigma-1)^{p^a-2}$, which spans the socle of $A/pA=\mathbb F[t]/t^{p^a-1}$. Every nonzero ideal of this ring contains its socle. This proves (4) and in particular forces all $a$ pure-character orbits to have simple central zero.

Suppose all these orbits do have simple central zero. Then $M$ has full rational rank one over $A\otimes\mathbf Q_p$ by Gross–Zagier–Kolyvagin on each modular factor. With $e_j$ the rational idempotents, put $M_j=e_jM$; these are the projections of the actual lattice, not its intersections with the individual summands. They are free rank one over their respective discrete valuation rings. Length below is measured over $\mathcal O$. The true index is
$$
 \operatorname{length}(M/Az')=
 \sum_{j=1}^{a}\operatorname{length}(M_j/\mathcal O_j e_jz')+
       \sum_{j=1}^{a-1}(a-j)\varphi(p^j)-
                 \operatorname{length}(A'M/M).                           \tag{5}
$$
All terms are finite. The identity follows by comparing the two inclusions in $A'M=\bigoplus_j M_j$, and $A'z'/Az'\simeq A'/A$. The length of $A'/A$ is the sum of the pairwise resultant valuations, by adjoining successive monic cyclotomic factors and using the Chinese-remainder exact sequence. For $j<k$ the resultant is $p^{\varphi(p^j)}$, as $\Phi_{p^k}(\zeta_{p^j})=p$.

The last two terms of (5) together are nonnegative. Extend scalars unramified to make the residue field larger than $a$. There is then a point $v\in M$ after extension which generates every projection $M_j$ over $\mathcal O_j$: failure in each component is one proper residue-linear hyperplane, and fewer hyperplanes than the residue cardinal cannot cover the space. Thus $A'v=A'M$ and $Av\subset M$. The difference of the two terms is $\operatorname{length}(M/Av)$. Length is unchanged under this unramified extension. Its vanishing is equivalent to $M$ being a cyclic $A$-lattice. Cyclicity descends by Nakayama since $A$ is local and passage to the larger residue field preserves the dimension of the generator quotient. A cyclic lattice of this full rational rank is free of rank one over $A$.

Consequently (4) is equivalent to all pure orbits having simple zero, primitivity of each actual $e_jz'$ in $M_j$, and freeness of $M$ over $A$. For $a=1$ the order $A$ is already the discrete valuation ring $\mathcal O[\zeta_p]$ and the integral test is exactly primitivity of the one projected Mordell–Weil point vector in that lattice. Formula (1) supplies its characteristic-zero value, while (5) retains both its valuation and the integral gluing between different orders. Characteristic-zero logarithmic independence alone does not bound this index. In particular the trace to $K$ annihilates all the lines in (1), and these formulas have not established nonvanishing of the required base derivative at infinitely many study primes.

## The part of the full capitulation kernel missed by the actual orbit

Continue with $a>0$. Write $L'=L^H$, $L_0=(L')^P=E(K)\otimes\mathbf Z_p$, $Q=A z'\subseteq M=\ker N_P$, and $(M/Q)_P$ for coinvariants. The actual Robert element satisfies
$$
 N_PL'/p^a L_0\ \xrightarrow{\ \partial\ }\ (M/Q)_P
       \longrightarrow H^1(G,E(F))[p^\infty]/\mathcal O[z']
       \longrightarrow 0, \qquad
 \partial(N_Pv)=(\sigma-1)v \bmod\bigl(Q+(\sigma-1)M\bigr). \tag{6}
$$
Here $H^1(G,E(F))[p^\infty]$ is identified with $H^1(P,L')$ by the prime-to-$p$ averaging isomorphism. The notation $[z']$ means the cohomology class of $z'$ in the cyclic presentation. The two choices of ordinary versus normalized $H$-trace differ by a unit. This presentation retains the region where the actual orbit spans only a proper subspace in characteristic zero.

Indeed $(\sigma-1)L'/(\sigma-1)M$ is canonically $L'/(M+L_0)$ via $\sigma-1$, and $N_P$ identifies the latter with $N_PL'/p^aL_0$. Also $(M/Q)_P=M/(Q+(\sigma-1)M)$. Quotienting by the image of $\partial$ therefore gives $M/(Q+(\sigma-1)L')$. This is the term claimed in (6), since $Q$ has cyclic image generated by $[z']$ in the cohomology. The middle module is always finite: $\sigma-1$ is invertible on $M\otimes\mathbf Q_p$. No finite-index hypothesis on $Q$ is needed.

Under inflation, the kernel of all localizations on $H^1(G,E(F))[p^\infty]$ is precisely the kernel of restriction on the usual primary Tate–Shafarevich group. The particular class $[z']$ is locally trivial, by the actual Robert reduction at $q$ and the other local conditions in [the cyclic derivative formula](../notes/2026-12-10-the-mordell-weil-lattice-of-the-ring-class-robert-orbit-and-the-exact-capitulation-class-of-its-first-derivative.md). Thus the part of this full capitulation kernel modulo $\mathcal O[z']$ injects into the cokernel of $\partial$, as exactly the subgroup with all its localizations zero. In particular (4) implies $Q=M$, and (6) implies that the entire capitulation kernel is then generated by the Tate–Shafarevich image of the original depth-$a$ derivative $\kappa_{q,a}$. The depth-$n$ image is its $p^{a-n}$ multiple, with the same fixed trace convention. This identifies the generator when the integral test succeeds. It leaves open how often that happens as the study prime changes.
