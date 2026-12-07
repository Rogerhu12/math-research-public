# R1278 — The inert mixed height and exact signed order two for two CM curves

**Proved.** For each of $y^2=x^3+37^3$ and $y^2=x^3-34^2x$, and every sufficiently large good inert prime in its CM field, the original signed anticyclotomic second coefficient is nonzero if and only if the entire usual $p$-primary Tate–Shafarevich group over $\mathbf Q$ is finite. Each curve has exact rank two. A mixed height on the two actual rational-point directions is nonzero without assuming finiteness. In the signed Selmer module localized at augmentation it gives at least two elementary divisors of length one. When the usual Selmer space has dimension two these account for the entire length. Showing that this occurs for infinitely many primes remains open.

The [original two-unit second cup](R1274-the-two-signed-global-units-and-the-secondary-cup-at-the-central-coefficient.md) supplies the corresponding global nonzero test. The proof below gives both rank bounds, the mixed-height computation and the integral-to-rational augmentation argument.

Let $E$ be either $y^2=x^3+37^3$, with $K=\mathbf Q(\sqrt{-3})$ and $u=\zeta_3$, or $y^2=x^3-34^2x$, with $K=\mathbf Q(i)$ and $u=i$. Put $\delta=u-\bar u$. Fix independent $P,Q\in E(\mathbf Q)$, for example $(407,8214),(11,228)$ in the first case and $(-2,48),(-16,120)$ in the second. Both curves have rank two. The assertions below concern sufficiently large good inert primes $p$; take $\Phi=K_p$, $\Gamma$ the anticyclotomic $\mathbf Z_p$-extension group, $\ell=\log_\gamma:G_K\to\mathbf Z_p$, $t=\gamma-1$. The fixed sign is positive. Write $\mathscr L_E$ for the original Rubin function, with either of the conjugate-variable conventions. Then
$$
     [t^2]\mathscr L_E\ne0
      \quad\Longleftrightarrow\quad
                 \#\Sha(E/\mathbf Q)[p^\infty]<\infty .                \tag{1}
$$
The proof below calculates a nonzero height on a fixed pair of Mordell–Weil directions. The remaining horizontal question is whether the equivalent conditions in (1) hold infinitely often.

## Two elementary rank upper bounds

For an integral model $D:y^2=X(X^2+aX+b)$ with rational $2$-isogenous curve $D':y^2=X(X^2-2aX+a^2-4b)$, write $\alpha$ for the coordinate square class, with $\alpha(0,0)=b\bmod\mathbf Q^{\times2}$. The classical $2$-isogeny descent gives $2^{\operatorname{rank}D(\mathbf Q)}=|\alpha(D(\mathbf Q))|\,|\alpha(D'(\mathbf Q))|/4$. Each class has a squarefree representative dividing the respective $b$, since at a prime outside $b$ a nonzero valuation of a rational $X$ is even by the equation. This descent follows by identifying the two images with the quotients by the dual isogenies and composing to multiplication by $2$.

For $E_{37^3}$ put $d=37$ and $X=x+d$. The models have $(a,b)=(-3d,3d^2)$ and $(a',b')=(6d,-3d^2)$. The first quadratic factor is everywhere positive, so $\alpha(D)$ is contained in $\{1,3,37,111\}$. The second image is in $\langle-1,3,37\rangle$. If it contained $-1$, writing $X=-(u/v)^2$ with coprime integers would give
$$
                w^2=-u^4+222u^2v^2+4107v^4 .
$$
Reduction modulo three forces $3\mid u,w$, after which the right side has $3$-adic valuation one since $3\nmid v$. The torsion value $b'=-3d^2$ is not in the class $-1$ either. Thus the second image has size at most four. The independent images of $(11,228),(407,8214)$ are proved using good reductions in [R1231, fixed inputs](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md); the upper bound $4\cdot4/4$ now gives rank exactly two.

For $C_{34}$ the first model gives $\alpha(D)\subset\langle-1,2,17\rangle$. Its $2$-isogenous curve $y^2=x(x^2+4\cdot34^2)$ becomes $Y^2=X(X^2+17^2)$ under $x=4X,y=8Y$, which preserves the coordinate class. On that model $X\ge0$ and only $17$ divides the quadratic constant, so $\alpha(D')\subset\{1,17\}$. The two independent rational points from [R1271](../results/R1271-the-two-gaussian-elliptic-units-and-a-nonzero-fixed-boundary.md) and the upper bound $8\cdot2/4$ give rank exactly two.

## The height of actual points at the single inert place

For each prime ideal $\mathfrak l\nmid p$ choose a generator $\alpha_\mathfrak l$. Define an idèle class character $d$ with values in $\Phi$ by $\log_p$ at the unique $p$-place, $\log_p(p)=0$, and by $-\operatorname{ord}_\mathfrak l(\,\cdot\,)\log_p\alpha_\mathfrak l$ elsewhere. Both fields have class number one and finite unit group, so the local terms sum to zero on $K^\times$. The character is equivariant for conjugation $c$ acting also on $\Phi$. The rational-valued character $d^-=(d-\bar d)/\delta$, where $\bar d$ conjugates the output, spans the anticyclotomic line. Indeed its restriction to $p$-adic units is nonzero on the trace-zero logarithm line, it is unramified outside $p$, and it is odd under $c$. Class field theory gives the unique such rational line, since fixed-field global units are finite. Thus $d^-$ is a nonzero scalar multiple of $\ell$ with a fixed reciprocity convention.

Use the Coleman–Gross height $h_d$, extending from $\mathbf Q_p$ to $\Phi$ on the output by linearity. On the good fibre over $\Phi$ use the algebraic line spanned by $\beta$, a nonzero algebraic multiple of $x\omega$ dual to $\omega=dx/(2y)$ modulo the Hodge line. It is an isotropic complement, stable under the CM automorphism and conjugation. The Coleman–Gross construction allows this choice in good supersingular reduction. Let
$$
     \eta_T=\frac{y+y(T)}{x-x(T)}\,\omega,\qquad
     \Psi(\eta_T)=a_T\omega+l_T\beta,\qquad l_T=\log_E T,
$$
using compatible dual normalization. Its residue divisor is $(T)-(O)$. The functoriality of $\Psi$ gives $a_{uT}=\bar u a_T$ since $[u]^*\eta_{uT}=\eta_T$ and $[u]^*\omega=u\omega$. For each of $T=P,Q,uP,uQ$, take the fixed generalized Jacobian $J$ of the reduced modulus $(O)+(P)+(Q)+(uP)+(uQ)$. The algebraic invariant form $\theta_T$ induced by $\eta_T$ has toric restriction $d\log$ on the $T$-coordinate. Lift the columns $S=P,Q$ to $b_S\in J$ by divisors $(R+S)-(R)$, $R=2P+2Q$, disjoint from the modulus. Multiply each column by torus coordinates which incorporate the finitely many away-from-$p$ height terms. In coordinate $T$ the unramified correction is a finite sum of rational intersection multiplicities times $\log_p\alpha_\mathfrak l$ with their local signs. The corresponding product of algebraic powers of the generators, after clearing denominators or taking algebraic roots, gives the required correction. Units of $K$ have zero logarithm. Denote the resulting algebraic lift by $b'_S$. This gives the exact formula
$$
      h_d(T,S)=\mathcal B_{T,S}-a_T l_S,\qquad
              \mathcal B_{T,S}=\theta_T(\log b'_S).                     \tag{2}
$$
The local normalization subtracts $a_T\omega$. The invariant-form integral on $J$ is its group logarithm, with the same branch on the torus. These assertions follow from [Besser, Prop. 2.3 and Cor. 2.4](https://arxiv.org/pdf/math/0209006) and [Besser, Theorem 3.7](https://arxiv.org/pdf/1711.06957), valid for a general good $p$-adic completion. The split-prime precursor is [the fixed four-point computation](../notes/2026-12-07-the-eisenstein-mixed-height-on-the-two-marked-rational-points.md); (2) here uses one inert place and the full $\Phi$-valued logarithm.

The isotropic complement makes the height symmetric, and $[u]$ is an isometry, so its height-adjoint is $[\bar u]$. Subtracting (2) for the two exchanged columns eliminates the products of periods:
$$
 h_d(\delta P,Q)=
     \mathcal B_{uP,Q}-\mathcal B_{uQ,P}
             -\bar u(\mathcal B_{P,Q}-\mathcal B_{Q,P}).                \tag{3}
$$
This is a nonzero algebraic linear form on $\operatorname{Lie}(J^2)$: the $uP$-torus coordinate of the second copy has coefficient one. The point $(b'_P,b'_Q)$ is Zariski dense under multiplication. Its projection generates $E^2$, since the two rational points are $\operatorname{End}(E)$-independent by conjugation. Moreover $P,Q,uP,uQ$ are $\mathbf Z$-independent, so $\operatorname{Hom}(J,\mathbf G_m)=0$ by the extension class of the generalized Jacobian. A proper connected subgroup of $J^2$ mapping onto $E^2$ would give a nonzero torus quotient of $J^2$, which this excludes. For all sufficiently large $p$ the fixed column divisors also have disjoint smooth reductions and one can take the torus corrections $p$-integral units (exclude the finite set of fixed intersection and denominator primes). Thus the logarithms lie on the domain of the algebraic $p$-adic logarithm after multiplying by a common positive integer. By the [analytic subgroup theorem, Fuchs–Pham, Theorem 2.2](https://arxiv.org/abs/1502.00768), (3) is nonzero. Equivariance under conjugation gives $\overline{h_d(\delta P,Q)}=h_d(-\delta P,Q)$. The local integrals and all unramified corrections for $\bar d$ are conjugates of the values for $d$ on the output. It follows that
$$
 h_{d^-}(\delta P,Q)=2h_d(\delta P,Q)/\delta\ne0,\qquad
                         h_{d^-}(\delta P,P)=0.                         \tag{4}
$$
The second equality follows from symmetry and skew adjointness. Because $l_P,l_Q\in\mathbf Q_p$ for rational points in the rational Néron frame, $W=l_P Q-l_Q P$ is a strict Kummer class at $p$, and $h_\ell(\delta P,W)=l_P h_\ell(\delta P,Q)\ne0$.

## The compact Bockstein computes this height on a strict input

We spell out the comparison to the actual strict/relaxed cohomology used in [the secondary-cup formula (4)–(5)](../notes/2026-12-07-the-secondary-cup-and-the-punctured-curve-transfer-for-the-moving-angles.md). Let $x$ be a finite Selmer class for the physical representation $V_pE$ and $y$ a locally zero class in its polarized dual. The strict compact lift is represented by $(y,(u_v))$ with $d u_v=y_v$. Pick a mixed extension with central entry $N$ satisfying $dN=-x\smile y$, choosing the upper-triangular convention in which $y$ is the upper quotient over the middle space. Such a cochain exists since $x\smile y$ is locally trivial and $H^2_S(K,\mathbf Q_p(1))$ injects into the local invariant tuples. Its choice changes local central entries by a single global Kummer class. In the compact cone,
$$
           x\smile\widetilde y\sim
             (0,(N_v-x_v\smile u_v)_v).
$$
This follows by adding the differential of $(N,0)$ to $(x\smile y,-x_v\smile u_v)$. The indicated local classes are precisely the central Kummer classes left after splitting the trivial local quotient $y_v$. In [Nekovář, *On $p$-adic height pairings*, §§4.5–4.8](https://webusers.imj-prg.fr/~jan.nekovar/pu/height.pdf) the local height on this kernel is the local idèle character, up to the uniform reciprocity sign: the retraction in (4.8) is the identity on its $\mathbf Q_p(1)$-term. Thus no assumption on a unit-root splitting occurs here. At the other finite places the analogous formula is valuation followed by the same character. Global reciprocity kills the ambiguity from $N$. Finally the coefficient Bockstein equals cup with $\ell$; graded commutativity and the sign in the compact cup yield
$$
   \operatorname{inv}_c(x\smile\beta^c_\ell\widetilde y)
          = \sum_v\operatorname{inv}_v\bigl(
                    \ell_v\smile (N_v-x_v\smile u_v)\bigr).
$$
This agrees up to that one sign with the geometric height, by [Besser, Theorem 1.1](https://arxiv.org/pdf/math/0209006). If the two adjacent representations are identified in the reverse order, dualizing the mixed extension gives the same nonvanishing. The calculation is compatible with the coefficient trace: normalize the $\Phi$-linear Cartier pairing by requiring its trace to be the physical Weil pairing. After replacing $x$ by $[\delta]x$ the trace is the physical height on $(\delta x,y)$. Hence (4) gives the following nonzero $\Phi$-valued pairing:
$$
                     \operatorname{inv}_c(P\smile
                                \beta^c_\ell\widetilde W)\ne0.          \tag{5}
$$
The second slot in the $\Phi$-pairing is identified via the semilinear polarization. Both coefficients of $W$ are rational $p$-adic scalars.

## Two elementary lengths at the augmentation prime

Write $R=\Lambda_{(t)}$, a discrete valuation ring with residue field $\Phi$, and use rational specialization. Suppose first that the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. The $\Phi$-dimension of the usual Selmer space over $K$ is two by quadratic descent: the quadratic twist by the CM discriminant is $\mathbf Q$-isogenous to $E$ via the purely imaginary CM endomorphism. The local finite image is the line generated by $P$. In fact the relaxed global $H^1_S$ also has dimension two: by the single-$p$ reciprocity argument of the secondary-cup note, every global class is locally finite at $p$. The strict subspace has dimension one and is generated by $W$.

Consider the ordinary unrestricted Iwasawa cochain complex with inverse tautological scalar action and either CM orientation. Its global $H^2$ localized at $(t)$ is the strict discrete Selmer dual localized there (up to the dual involution). Indeed the finite-level Poitou–Tate sequences followed by inverse limit identify the kernel of localization on $H^2$ with that dual; the strict local conditions are zero everywhere on the discrete side away from $p$, since away-from-$p$ local points tensor $\mathbf Q_p/\mathbf Z_p$ are zero. The local $H^2$ groups disappear at $(t)$: their reductions modulo $t$ are the base rational $H^2$, which vanish by $H^0(K_v,V^*(1))=0$ and local duality. This specialization uses cohomological dimension two. The same cohomological dimension and global Poitou–Tate give
$$
   H^2_{\rm Iw}\otimes_R\Phi=H^2_S(K,V)
              \simeq H^1_c(K,V^*(1))^*,
$$
which has dimension one, since local $H^0$ vanishes. The Iwasawa $H^2$ is torsion by [Agboola–Howard II, Prop. 3.3](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf), so its unique elementary divisor is $t^d$, $d\ge1$. The global specialization Bockstein from $H^1_S(K,V)$ to $H^2_S(K,V)$ is nonzero by (5), since compact and ordinary Bocksteins are adjoint up to sign under Poitou–Tate. Equivalently this is the cup with $\ell$ moved to the other argument. In the coefficient sequence this Bockstein is the surjection onto $H^2_{\rm Iw}[t]$ followed by reduction modulo $t$. For $R/(t^d)$ this is nonzero precisely for $d=1$. This proves $d=1$. Complex conjugation interchanges the two CM orientations and sends $t$ to $-t/(1+t)$, so their lengths agree.

Let $\mathscr S$ be the relaxed compact rank-one module and $C$ its submodule of elliptic units. By Agboola–Howard Prop. 3.3(ii), the length of $\mathscr S/C$ is $d=1$. Write $g$ for a generator of the free module $\mathscr S_{(t)}$ and let $H_+$ be the local positive line (the root number is $+1$). The exact splitting and Agboola–Howard Thm. 4.2 give $\operatorname{loc}_p g=b(t)v_+\ne0$. Its base class $g_0$ is nonzero since $\mathscr S/t\mathscr S$ injects into $H^1_S(K,V)$. The specialization $v_{+,0}$ is outside the finite line by [Burungale–Kobayashi–Ota, Lemma 3.15 and (3.16)](https://doi.org/10.1017/S147474802300021X). As all relaxed classes are locally finite at the base, $b(0)=0$ and $g_0$ is a nonzero multiple of $W$. The compact Bockstein of $g_0$ has a local representative equal, up to the inverse-variable sign, to $[t]b(t)v_{+,0}$, exactly as in the compact-support cochain calculation for a global lift. It must pair nontrivially with $P$ by (5). Therefore $\operatorname{ord}_t b=1$, and
$$
 \operatorname{length}_R(H_+/\operatorname{loc}_p C)
     =\operatorname{length}_R(H_+/\operatorname{loc}_p\mathscr S)
       +\operatorname{length}_R(\mathscr S/C)=1+1=2.                  \tag{6}
$$

By [Agboola–Howard II, Theorems 4.2–4.3](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf) and the proved [local splitting theorem](https://annals.math.princeton.edu/2021/194-3/p08), (6) is the order of the signed Rubin function. To compare the exact convention in (1), align the local basis and CM orientation by complex conjugation and invert the character as in BKO (3.1). On nontrivial interpolation characters of the positive sign, BKO Lemma 3.14 and AH Thm. 4.3 then have the same $L$-value divided by the same Coates–Wiles coordinate; at $p$ the twist is ramified and the primes in the primitive Hecke conductor have local factor one. The period ratio is an algebraic nonzero constant independent of the character (two period bases of the same CM curve differ by a CM scalar); changing a local basis contributes a group-ring unit. Bounded one-variable measures are determined by this infinite set of distinct finite-order characters by Weierstrass preparation. Thus the order for the specified BKO function is two. The reverse implication follows from the signed Selmer bound of [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md), using the same CM twist descent for the Gaussian curve. This proves (1). Combining (1) with the [secondary-cup formula](../notes/2026-12-07-the-secondary-cup-and-the-punctured-curve-transfer-for-the-moving-angles.md) gives the same criterion for the original global cup, independently of the finite valuation of a nonzero coefficient.

## Two simple elementary divisors at every admissible inert prime

In fact two simple factors occur unconditionally in the actual signed module, even if the usual Selmer space contains extra directions. This also gives (1) directly for the specified signed function.

At $R$ the local Iwasawa cochain complex at $p$ has only $H^1$, free with the two signed basis vectors. Indeed $H^0=0$ and $H^2$ disappears by base specialization and local duality as above. Take as the negative local condition the direct summand $R v_-[-1]$ mapping to that complex. This morphism in the derived category is determined by the inclusion on $H^1$ since the modules are free. At the other finite places the local complex is acyclic at $(t)$ by vanishing of all rational local cohomology. The signed Selmer complex is thus the mapping fibre for this condition, between the compact-support and unrestricted complexes. Base change gives exactly the usual finite local condition, since $v_{-,0}$ generates the local finite line. Over the dual representation take the conjugate-transported negative summand, its orthogonal complement by the self-pairing assertion and perfectness of BKO Lemma 3.15. Hence global Poitou–Tate duality identifies $H^2$ of this signed complex with the signed discrete dual $X_-$ (with the applicable involution); it identifies the specialized degree-two group with the $\Phi$-dual of the usual Selmer space for the dual representation. Equivalently these follow by the local and global Poitou–Tate exact sequences and the just specified complementary local summands. By AH Thm. 3.6 the compact negative signed $H^1$ is zero over $R$, and $X_-$ is torsion.

Let $h_{\rm sig}$ be the base signed Bockstein paired with Poitou–Tate duality. Naturality of coefficient boundaries and cup products in the maps
$$
        C_c(V)\longrightarrow C_-(V)\longrightarrow C_{\rm rel}(V)
$$
shows that whenever one argument is the strict point $W$, its signed height against a finite point equals its compact/relaxed height, with the appropriate dual and variable convention. This statement only compares the pairings on a strict argument; no geometric normalization of $h_{\rm sig}(P,P)$ is needed. The scalar trace and the trace after multiplying the first argument by $\delta$ suffice to recover a $\Phi$ value. By (4), geometric symmetry, and skew adjointness of $\delta$, the height is nonzero on both $(P,W)$ and $(W,P)$. In the latter direction use $h_\ell(\delta W,P)=-h_\ell(\delta P,W)\ne0$. Furthermore it vanishes on $(W,W)$, since the physical height on $(W,W)$ vanishes by anticyclotomic conjugation and that on $(\delta W,W)$ vanishes by skew adjointness. The coefficients $l_P,l_Q$ of $W$ belong to $\mathbf Q_p$, so these conjugation statements apply to this same point. These observations, applied in the physical representation and its semilinear polarization, show that the $2\times2$ block of $h_{\rm sig}$ with the fixed point directions $P,W$ on the two sides has the shape
$$
                         \begin{pmatrix} *&b\\c&0\end{pmatrix},
                              \qquad bc\ne0.                            \tag{7}
$$
The two-dimensional subspaces are the fixed Mordell–Weil planes after extending scalars; no assertion about the rest of the usual Selmer space enters (7).

For completeness the ring-theoretic conclusion does not require a semisimplicity hypothesis. A torsion module over $R$ with vanishing degree-one Iwasawa cohomology has, after deleting invertible pairs, a two-term free presentation with differential $\operatorname{diag}(t^{d_i})$, $d_i\ge1$. Its base Bockstein is that differential divided by $t$ and reduced modulo $t$. The number of summands is precisely the dimension $s_K$ of its base degree-one (usual Selmer) space, by the coefficient triangle. Its Bockstein rank counts the exponents equal to one. The invertible block (7) therefore gives **at least two elementary divisors $R/(t)$** for every admissible $p$. More precisely choose bases lifting the two fixed Mordell–Weil directions and their dual test directions in (7). In the differential divided by $t$ the upper $2\times2$ block is invertible over $R$; elementary block elimination separates off $t I_2$. The residual presentation is $t$ times a matrix of size $s_K-2$. Thus its base kernel has dimension $s_K-2$, and it has length zero exactly when $s_K=2$. Bases of the resulting direct summand over $R$ are not asserted to be canonical.

In particular $\operatorname{ord}_t\mathscr L_E\ge 2$ and equality is equivalent to $s_K=2$ by the signed main conjecture with the interpolation conventions of (6). Since the rational rank is exactly two and the two rational quadratic components over $K$ are isogenous, this is (1). The estimates include no bound on the finite valuation of a nonzero value of $[t^2]\mathscr L_E$ as $p$ varies.
