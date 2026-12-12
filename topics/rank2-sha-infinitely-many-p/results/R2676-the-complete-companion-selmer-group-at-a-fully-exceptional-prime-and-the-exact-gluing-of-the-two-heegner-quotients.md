# R2676 — The complete companion Selmer group at a fully exceptional prime and the exact gluing of the two Heegner quotients

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-complete-companion-selmer-group-at-a-fully-exceptional-prime-and-the-exact-gluing-of-the-two-heegner-quotients.md)。以下保留全部证明正文。

# The complete companion Selmer group at a fully exceptional prime and the exact gluing of the two Heegner quotients

Use $A,B,C$ with coefficients $225,2025,25$ over $K=\mathbf Q(\sqrt{-3})$, and let $p$ be sufficiently large. Let $F/K$ be an old simultaneously regular ring class $p$-quotient with group $G$, $R=(\mathcal O_K\otimes\mathbf Z_p)[G]$, and $P=B(F)\otimes\mathbf Z_p=R U'$. The raw numerator is $U=\Theta U'$. By [the integral two-source Pfaffian](../notes/2026-12-12-the-integral-pfaffian-of-the-two-source-point-quotient-on-arbitrary-simultaneously-regular-ring-class-groups.md), $\Sha(B/F)[p^\infty]=0$. Write $r=2|G|$ for the $\mathbf Z_p$-rank of $P$.

There is a positive-density supply of new split primes $q$ for this fixed $p,F$ with $\delta_q\ne1$, splitting in $F/K$, satisfying the complete two-fiber markings of [the genuine reduction theorem](../notes/2026-12-12-the-original-selmer-dimension-as-the-codimension-of-two-disjoint-genuine-heegner-reductions-at-one-new-prime.md) at depth one, and with
$$
                     \pi_B\equiv1+p\pmod{p^2\mathcal O_K}.                  \tag{1}
$$
Indeed use that theorem's Kummer proof over the field enlarged by $B[p^2]$, prescribing (1) before choosing the residual Kummer displacements. The scalar $2$ still acts on $B[p]$ over the old field and restriction to the enlarged abelian torsion field is injective on the old point classes. The simultaneous residual Kummer map is therefore still onto. CM reciprocity realizes the scalar $1+p$ together with the same fixed cubic and old field conditions. In particular $p\parallel q-1$ by taking norms in (1). Write $H=\langle\sigma\rangle=C_p$, $F'=FL_{\{q\}}$, $\lambda=\zeta_p-1$ and $a=(q-1)/p$. Superscript $*$ denotes the two raw points at $F'$. Put
$$
           u_A=(a_q(A)+1)/p,\qquad u_C=(a_q(C)+1)/p .
$$
These are rational integers congruent to $-1\bmod p$: the two $A$ roots are $\bar\delta\pi_B,\delta\bar\pi_B$ and the $C$ roots are $\delta\pi_B,\bar\delta\bar\pi_B$. The raw trace identities are $N U'^*=p u_AU'$ and $N U^*=p u_CU$.

**Theorem.** The complete new point lattice and its entire usual primary group satisfy
$$
 \begin{split}
 B(F')\otimes\mathbf Z_p
      &=R U'\ \oplus\ R[\zeta_p](U'^*-u_AU'),\\
                         \Sha(B/F')[p^\infty]&=0.                       \tag{2}
 \end{split}
$$
Here $R[\zeta_p]=R\otimes_{\mathbf Z_p}\mathbf Z_p[\zeta_p]$, the new group acting by $\zeta_p$ on the second summand. Both summands are free over the displayed rings. The new prime has full $B[p]$ in every relevant residue field. The proof gives a sharp Selmer upper bound at these exceptional places.

There is a unique $\Phi\in R[\zeta_p]$ with
$$
       U^*-u_CU=\Phi\,(U'^*-u_AU'),\qquad
                           \Phi\equiv-\Theta\pmod{\lambda}.              \tag{3}
$$
The unique rational $p$-adic group-ring quotient of the new **raw** points has coordinates
$$
    \left(\frac{u_C}{u_A}\Theta,\ \Phi\right)
       \in R\times R[\zeta_p]\subset R[H]\otimes\mathbf Q_p.             \tag{4}
$$
The two residual branches of (4) are $+\Theta$ and $-\Theta$. In particular its obstruction to integrality in $R[H]$ is $2\Theta\bmod p$ under the standard difference map to $R/p$.

## The anomalous Selmer upper bound

Let $W=\operatorname{Res}_{F'/F}B$, $J=\ker(N:W\to B)$. The kernel is connected, as is evident after splitting $W$ into $p$ copies. The action of $\sigma$ on $J$ gives $\mathbf Z[\zeta_p]$, with $\sigma-1$ the $\lambda$-isogeny. There is a natural identification $J[\lambda]=B[p]$ by the diagonal subgroup. In $H^1(F,B[p])$ denote the usual $p$-Selmer structure by $\mathcal F$ and the residual structure of the $\lambda$-Selmer group of $J$ by $\mathcal J$.

Off the primes above $q$ their local conditions agree. At good places the extension is unramified and the local norm is onto, also at places over $p$. The fixed bad primes split in this new odd ring class $p$-extension: two and five are inert in $K$ and principal as rational primes, and the prime over three has square principal rational in the local ring class description. At $q$ the extension is totally ramified, the residue characteristic differs from $p$, and the two local conditions have intersection zero. These assertions follow from [Mazur–Rubin, *Finding large Selmer rank via an arithmetic theory of local constants*, Proposition 5.2 and Lemma 5.5](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf). In degree $p$ the intersection corresponds to the local norm image modulo $p$; in the totally ramified good case that image is zero. Both local conditions have half the total dimension by their local self-duality (ibid., §4). Thus their sum at these places is the whole local $H^1$.

Let $S_{\rm rel}$ be $\mathcal F$ relaxed at all places above $q$. Each half-fiber has old finite local dimension $r$, since $q$ splits in $F$ over each of its two $K$-places and $B[p]$ is rational locally. The two combined singular quotients therefore have dimension $2r$. The global $\mathcal F$-group has dimension $r$ by the old point and Sha assertions. Its localization is an isomorphism on either finite half-fiber by the complete marking; in particular its strict kernel is zero. Finite Poitou–Tate for the self-dual usual conditions gives
$$
            \dim_{\mathbf F_p}S_{\rm rel}=r+2r-r=2r .
$$
Indeed the dual of the map from the sum of singular quotients to the dual ordinary Selmer group is ordinary localization, which is injective. The global $\mathcal J$-group lies in $S_{\rm rel}$ and has zero intersection with the old $\mathcal F$-group by the local transversality and the zero strict kernel. Hence
$$
                         \dim_{\mathbf F_p}\operatorname{Sel}_\lambda(J/F)
                                  \le r.                                \tag{5}
$$

For the opposite bound, put $P'=B(F')\otimes\mathbf Z_p$. Both fields have zero residual point torsion, since a nonzero residual torsion space over these $p$-extensions would have invariants over $K$. The old lattice $P$ is the $H$-invariant lattice and is saturated in $P'$. Thus $M=P'/P$ is $\mathbf Z_p$-torsion-free. Its norm operator is zero, so it is a finite free $\mathbf Z_p[\zeta_p]$-module: rationally the only possible component is the primitive one and the coefficient integers form a DVR. The two marked reductions modulo $p$, each identified with $P/p$, give a difference map $P'\to P/p$ which kills $P$ and the image of $\sigma-1$. The latter follows since inertia is trivial on the residue fields. By the exchanged-column calculation in [the two unmodified point reductions](../notes/2026-12-12-the-unsquared-pfaffian-in-the-two-unmodified-point-reductions-and-a-necessary-exceptional-denominator.md), this difference sends $U'^*$ to $a(\delta-\bar\delta)U'$ modulo $p$, an invertible scalar times the entire old regular generator. Consequently $M/\lambda M$ surjects onto $P/p$ through that difference, and the rank of $M$ over $\mathbf Z_p[\zeta_p]$ is at least $r$.

The rational primitive rank is the same as that of $J(F)$ because its norm kernel is the complementary rational summand of $W(F)$ to $B(F)$. Its $\lambda$-Selmer rank bound (5) is an upper bound on this integral coefficient rank by Kummer. Thus equality holds. There is no $\lambda$-torsion over $F$ since $J[\lambda]=B[p]$. Kummer now gives $\Sha(J/F)[\lambda]=0$ and hence its whole $p$-primary group is zero. The marked difference induces an isomorphism $M/\lambda M\simeq P/p$. The map $R[\zeta_p]\to M$ given by the class of $U'^*$ is surjective by Nakayama over $\mathbf Z_p[\zeta_p]$, since its translates span the reduction. Both modules have coefficient rank $r$, so this map is an isomorphism. The lift $U'^*-u_AU'$ has norm zero by the trace formula and its translates give a lift over $R[\zeta_p]$. Its generated lattice intersects $P$ in zero since the norm on $P$ is $p$. This proves the full point decomposition in (2), with the primitive summand exactly $J(F)\otimes\mathbf Z_p$.

## The full primary group over the extension

Consider the isogeny
$$
 \beta:W\longrightarrow B\times J,\qquad x\longmapsto (Nx,(\sigma-1)x)
$$
and $\alpha:B\times J\to W$ given by diagonal inclusion plus inclusion of the norm kernel. Then $\ker\beta$ is the diagonal $B[p]$ and $\beta\alpha=(p,\lambda)$. On local points the two target summands for $\beta$ give exactly the two Kummer images for $p$ on $B$ and $\lambda$ on $J$. Indeed lift each via $\alpha$ from the corresponding division point; its connecting cocycle lies in the same diagonal kernel (up to the harmless sign convention for the identification). Therefore the $\beta$ local condition is their sum. By the preceding local computation $\operatorname{Sel}_\beta(W/F)=S_{\rm rel}$, of dimension $2r$. On the point decomposition already proved, $\beta$ acts by $p$ on the first summand and by $\lambda$ on the second. Thus the global point quotient $(B\times J)(F)/\beta W(F)$ also has dimension $2r$ at $p$. This exhausts the $\beta$-Selmer group, giving $\Sha(W/F)[\beta]=0$. The whole $p$-primary of the target $B\times J$ is zero. Its preimage in the $p$-primary of $\Sha(W/F)$ is therefore the $\beta$ kernel, just shown to be zero. Shapiro with the corresponding local groups proves (2).

## Gluing, denominators and mixed nonvanishing

The norm-zero numerator $U^*-u_CU$ lies in the primitive direct summand in (2), proving the integral existence and uniqueness in (3). Applying the same difference of reductions, where $\sigma$ acts trivially, gives $a(\bar\delta-\delta)\Theta$ for the numerator and $a(\delta-\bar\delta)$ for its primitive generator. Old subtractions are killed by the difference. This proves the exact negative sign in (3) over the *entire* ring $R/p$.

In the rational group algebra the old projections of $U^*,U'^*$ are $u_CU,u_AU'$, respectively. The norm-cleared generators are their primitive projections. This proves (4); the two components of the exchanged point generate rationally. The elementary pullback of $R[H]$ inside $R\times R[\zeta_p]$ consists of pairs with equal images in $R/p$ under the two augmentation maps. In fact a polynomial lifting the second coordinate gives one lift, and adding a multiple of the norm polynomial adjusts the first coordinate by any multiple of $p$. This proves the assertion about the integral obstruction. More precisely the cyclic module generated by the class of the raw quotient in $(R\times R[\zeta_p])/R[H]$ is isomorphic to the old ideal $(\Theta\bmod p)\subset R/p$. Multiplication by $p$ always suffices in this degree-$p$ layer and is necessary if the old quotient is residually nonzero.

Finally take a single optimal deep old axis $|G|=p^n$ with $p^{n-1}>d/2$, $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. Let $\chi_0$ have order $p^n$ and $\eta$ be any nontrivial character of $H$. On the old axis the true $\Theta$ has residual order $d/2$; at a primitive root its valuation normalized by $v(\zeta_{p^n}-1)=1$ is exactly $d/2$, because lower-coefficient multiples of $p$ have valuation at least $\varphi(p^n)>d/2$. The congruence (3) survives evaluation, with $\lambda$ now of valuation $p^{n-1}$. Hence
$$
                  v_{\zeta_{p^n}-1}(\Phi(\chi_0,\eta))=d/2
$$
for every such pair, in either compatible coefficient component. By (2) all the new primitive exchanged projections on the full old group are nonzero. For the indicated pairs the numerator projection is also nonzero by the valuation. The two primitive Yuan–Zhang–Zhang height formulas in [the split ring class system, §§2–4](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md) then give
$$
     L(\psi_A\chi_0\eta,1)L(\psi_C\chi_0\eta,1)
                            L'(\bar\psi_B\chi_0\eta,1)\ne0
$$
simultaneously for all these characters. The upper bound in (5) and the zero group in (2) concern the rank-one companion and its new twists. The valuation on the original $A$ side retains the parameter $d$; a bound $d=2$ at infinitely many $p$ is still needed.
