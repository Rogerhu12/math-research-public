# R2416 — Both ordinary and supersingular primes in one quadratic different and the full unramified affine field tree over unramified coefficients

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-both-ordinary-and-supersingular-primes-in-one-quadratic-different-and-the-full-unramified-affine-field-tree-over-unramified-coefficients.md)。以下保留全部证明正文。

# Both ordinary and supersingular primes in one quadratic different and the full unramified affine field tree over unramified coefficients

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take *all* sufficiently large rational primes $p$. Choose a prime $\mathfrak p$ of $K$ over $p$, set $O=\mathcal O_{K,\mathfrak p}^{\wedge}$, $R_m=O/p^mO$ and $q_p=|R_1|$. Thus $q_p=p$ in the ordinary split case and $q_p=p^2$ in the supersingular inert case. Write $s_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. For every nonempty finite set $P$ of the study primes there are actual fields $H$ and $Y/H$ quadratic, with $D=\max_{p\in P}q_p$, such that
$$
           4D\log\frac{\operatorname{rd}(Y)}{\operatorname{rd}(H)}
                         =\sum_{p\in P}\frac{\log q_p}{q_p^{s_p}} .      \tag{1}
$$
For $P$ running through *all* the study primes up to $X$, the expression on the left is unbounded exactly when the fixed curve $E$ has its whole usual primary group finite at infinitely many distinct rational primes. This includes sparse sets and permits every successful prime to be supersingular. The fields extend the split construction of [R2412](../notes/2026-12-12-one-actual-quadratic-relative-different-sees-even-arbitrarily-sparse-finiteness-primes-of-the-original-cm-curve.md). The finite fields used to define permanent nodes can also be characterized by their minimum discriminant at all inert levels, including levels where the scalar group is noncyclic.

## The affine tree in the inert case

Fix $p$ and write $q=q_p$, $F_m=K(E[\mathfrak p^m])$, $\Delta_m=R_m^\times$. The [bare scalar calculation](../notes/2026-12-10-the-scalar-quotient-of-the-bare-cm-division-class-groups-at-every-level-and-its-original-strict-division-field.md), in particular its equations (2), (3), (5)–(7), applies to both residue degrees. It proves $\operatorname{Gal}(F_m/K)=\Delta_m$ via the scalar character, with full inertia at $\mathfrak p$. The scalar ordinary class quotient is $C/p^m C$ for a finitely generated $O$-module $C$ of rank $1+s_p$. Its full $R_m$-linear dual corresponds to the strict global classes with coefficients $E[\mathfrak p^m]$. A primitive integral character of $C$ exists from the original strict point line.

Consider all degree-$q^m$ fields $T/K$ whose normal closure has translation group the additive group $R_m$ as its derived group, linear fixed field $F_m$, and specified conjugation action given by the scalar character (up to an identification of the translation module). The class of fields includes the strict affine nodes. Every field in this class is an affine point field. Indeed the group extension splits: the central scalar $-1$ kills positive cohomology on $R_m$, and its complements are conjugate for the same reason. The stabilizer $H$ of the field has order $|\Delta_m|$ and trivial core. Put $W=H\cap R_m$. The image of $H$ in $\Delta_m$ has $p$-power index $|W|$, so contains the full Teichmüller subgroup of order $q-1$. Thus $W$ is an additive subgroup of $R_m$ stable by all these units. A generator of the residue multiplicative group has Teichmüller lift generating the unramified integer ring over $\mathbf Z_p$; this follows first in the residue field, then by Nakayama or successive reduction. Hence $W$ is an $R_m$-submodule of $R_m$, an ideal. It is normal in the full affine group, so the core condition forces $W=0$. Therefore $H$ is a complement. This step matters when the translation group over $\mathbf Z_p$ has rank two.

The discriminant of every such field is divisible by
$$
                           \prod_{j=1}^m\mathfrak d(F_j/K).              \tag{2}
$$
Equality holds exactly when the normal closure over $F_m$ is unramified everywhere. Compare fixed points for the affine permutation $x\mapsto ax+t$ with those for $x\mapsto ax$. For every element the affine fixed-point count is at most the linear one, with equality precisely when $t\in(a-1)R_m$. The linear action on the elements of order ideal $p^j$ is transitive with field $F_j$. Averaging the fixed-point inequality on inertia and its higher ramification groups in a common finite quotient proves (2) by the Artin conductor formula. Equality forces every inertia element acting trivially on $F_m$ to have zero translation.

Conversely, if the extension over $F_m$ is unramified, the affine cocycle on inertia factors through its scalar image. At $\mathfrak p$ that image is the full group $\Delta_m$ and contains the central scalar $-1$, so its $H^1$ on $R_m$ vanishes, including for the noncyclic wild group in the inert case. At the old places the CM curve has potentially good reduction. The scalar inertia on its prime-to-residue-characteristic Tate module has finite image of order prime to the large study prime: one can use a fixed extension of good reduction at the finitely many old places, or the finite local-unit character of the fixed CM Hecke character. Cohomology in degree one therefore vanishes there as well. At other unramified places scalar inertia is trivial. Thus the affine action on inertia is conjugate to the linear one everywhere, proving equality. In the ordinary case the opposite study place has unramified scalar action. This argument only uses the actual inertia images of the curve. It avoids a claim about degree-one cohomology of arbitrary subgroups of $R_m^\times$ in residue degree two.

By ordinary class field theory and the bare scalar identification, the nodes attaining (2) are precisely
$$
                        \operatorname{Sur}_O(C,R_m)/R_m^\times .
$$
Indeed equivariant maps to the additive translations descend uniquely in cohomology, and the automorphisms of the translations commuting with all scalars are exactly $R_m^\times$ as scalar multipliers. Intermediate fields of one node correspond to the ideals of $R_m$, since its complement acts by *all* units. This gives the same unique lower node at depth $j\le m$. Reduction of the characters gives that tree transition by the ideal norm description in the bare scalar calculation.

The permanent nodes are reductions of primitive $O$-linear maps $C\to O$, modulo a scalar unit; compactness, or normalization of a primitive coordinate along a compatible path, proves the assertion. At depth $m$ their joint translation group is $R_m^{\,1+s_p}$. The smallest field containing copies of them all has degree $q^{m(1+s_p)}$: in the joint normal closure the stabilizer of a tuple of chosen embeddings meets translations trivially, and a common scalar complement gives equality. Conjugacy of complements proves uniqueness at equality. This is the same argument as [R2404](../notes/2026-12-12-the-minimum-common-point-field-of-all-permanent-cm-paths-and-an-exact-horizontal-root-discriminant-ratio.md) with $O$-linear quotients. In particular the depth-one local point set at $\mathfrak p$ consists of zero and scalar lines of size $q-1$ in $\mathbf F_q^{1+s_p}$. Strictness implies its local action is the linear one. There is one unramified local factor of degree one and all other local factors are totally tamely ramified of degree $q-1$.

For completeness the splitting-distance formula of [R2400](../notes/2026-12-12-minimum-discriminant-cm-fields-attain-the-sharp-universal-splitting-distance-and-the-usual-corank-is-its-hausdorff-dimension-doubled.md) at common depth $b<m$ becomes
$$
                  \frac{2q^{1-2b}}{q^3-1}\big(1-q^{-3(m-b)}\big).
$$
Indeed the joint translation module is the fiber product $x\equiv y\bmod p^bO$ after a unit rescaling, since the image of either character on the kernel of the other is an ideal. The fixed-point test and the independent truncated valuations use residue mass $1/q$ per digit. When translation valuation $t$ is below $v_p(a-1)$, every actual cycle has length $p^{m-t}$, including in residue degree two: the iteration multiplier has valuation $v_p(j)$ for $j$ iterations. Thus distinct truncated valuations still correspond to distinct cycle types, which is all the probability calculation uses. The finite sibling distance remains $2/(q^m)^2$ and the permanent path space has Hausdorff dimension $s_p/2$, since a level adds $q^{s_p}$ children at metric scale $q^{-2}$.

## All rational primes in a single different

Use the fixed dyadic field $K'$ of R2412, so all $K$-elements become local squares at its dyadic completions. Discard its finitely many ramified rational primes and those at most $[K':K]$. For $p\in P$ choose $\alpha_p\mathcal O_K=\mathfrak p$; at inert $p$ one may take $\alpha_p=p$. Let $M$ be the compositum over $K'$ of the minimum permanent point fields at residual level for the primes in $P$. Their affine normal closures are independent over $K$ and disjoint from $K'$. The derived group of each is a $p$-group and the scalar quotient is generated by the inertia at its chosen $\mathfrak p$, while the other study fields are unramified there. This separates each from the others, and the argument using the fixed base degree separates $K'$ as in R2404. Put $r_p=1+s_p$. Over $\mathfrak p$ there are distinguished places $w$ of ramification index one over $K$, with
$$
           \sum_{w\ {\rm distinguished}}[\kappa(w):\kappa(\mathfrak p)]
                                        =\frac{[M:K]}{q_p^{r_p}}.        \tag{3}
$$
The local description follows from the one zero orbit and unramifiedness of all other factors. The other places have even tame index $q_p-1$.

Set $\alpha=\prod_{p\in P}\alpha_p$. Construct a degree-$D$ field $H_0/K$ with local algebra over each $\mathfrak p$ equal to $q_p$ copies of $K_{\mathfrak p}$ and $(D-q_p)/2$ copies of a ramified quadratic extension. As in R2412, weak approximation of separable defining polynomials and an Eisenstein condition at another place unramified in $M$ give a field with $[H_0M:M]=D$. Put $H=H_0M$ and $Y=H(\sqrt\alpha)$. At each distinguished $w$ exactly $q_p$ local factors of $H/M$ retain odd valuation of $\alpha$, each with residue degree one. The other factors become even; above nondistinguished places the valuation already was even. There is no dyadic ramification or ramification of this quadratic extension away from its displayed odd valuations. Each ramified factor contributes relative different exponent one. Using $\log N\mathfrak p=\log q_p$ and (3) gives
$$
                  \log N_{H/\mathbf Q}\mathfrak d(Y/H)
                     =\frac{[M:\mathbf Q]}2
                                  \sum_{p\in P}\frac{\log q_p}{q_p^{s_p}},
$$
and hence (1). As in R2412 the local weight is at most the base-change degree, proving minimality of $D$ for this local prescription.

One can also realize each weight individually by an unramified degree-$q_p$ extension at the distinguished places. At an ordinary prime the opposite old point field of R2412 does this. At an inert prime, choose an auxiliary rational prime $\ell\notin P$ unramified in the fixed base, with $\ell\equiv1\bmod p^2$. Its cyclotomic field over $K$ has a cyclic subfield $A_p/K$ of degree $p^2=q_p$; indeed $K$ has conductor three, and $\ell$ may be chosen different from three. This field is supplied by the Weil pairing on the original $E[\ell]$. It is totally ramified above $\ell$, where the original point fields and $K'$ are unramified, and is unramified at $p$. Thus $[MA_p:M]=q_p$ and adjoining $\sqrt{\alpha_p}$ over $MA_p$ gives (4) of R2412 with $(p,\log p)$ replaced in the denominator and numerator by $(q_p,\log q_p)$. Distinct such auxiliary primes can be chosen by Dirichlet's theorem. This individual construction asserts no second inert CM slot.

At the primes with positive $s_p$ the contribution to (1) is bounded by $(\log q_p)/q_p^2$ by parity, giving a convergent sum over both types. At the other primes it is $\log q_p$. Exponentiating (1) therefore gives the product of $q_p$ over all the successful primes up to a bounded factor. The argument identifies the required unboundedness with finiteness at infinitely many primes for this particular rank-two curve; it supplies no independent lower bound proving that unboundedness.
