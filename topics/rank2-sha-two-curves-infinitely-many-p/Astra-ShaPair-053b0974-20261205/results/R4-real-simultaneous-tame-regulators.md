# R4 — Simultaneous horizontal nondegeneracy of the two original tame Mordell–Weil regulators

**Status: proved intermediate result.** This proves actual arithmetic height nonvanishing for every permitted fixed study prime, not the infinitude of successful study primes.

Let $E_d:y^2=x^3-d^2x$ for $d=137,219$ and let $P_{d,1},P_{d,2}$ be any fixed basis of the rank-two free quotient of $E_d(\mathbf Q)$, lifted to rational points. One may use any fixed independent pair instead, excluding primes dividing its saturation index. Take $p>5$ good for both curves, outside the finite primes dividing the component group orders at their old bad places. At every good rational prime $q\equiv3\bmod4$, $q\equiv1\bmod p$, let $H_{q,d}$ be the actual tame Mazur–Tate height matrix of these points in the unique order-$p$ quotient of $(\mathbf Z/q)^\times/\{\pm1\}$. We extend the pairing to both ground Mordell–Weil factors modulo $p$ by the prime-to-$p$ indices justified below.

**Theorem.** Within this set of $q$, the relative natural density of primes for which **both** original tame height matrices are nonsingular is
$$
                           (1-1/p)^2.                                      \tag{1}
$$
The same density holds inside any further compatible Frobenius condition in a fixed finite abelian extension of $\mathbf Q$. In particular, for every such $p$ there are infinitely many $q$ where the two actual tame regulators are simultaneously nonzero in $I(C_p)^2/I(C_p)^3$. More precisely, after marking the order-$p$ quotient as explained below, one can prescribe both symmetric matrices independently. The assertion is about the Mordell–Weil sides of the finite leading-term formula for the two original curves.

## 1. A fixed lift realizing every projected tame height

It suffices to replace all chosen $P_{d,i}$ by $D P_{d,i}$ where $D$ is the least common multiple of the exponents of the component groups at the old bad primes of both curves. Such replacement changes all matrices by the fixed unit $D^2$ modulo the permitted $p$. We use $P_i$ for the resulting points on one curve $E$. Put $\mathcal P$ for the rigidified Poincaré biextension of $E\times E$ by $\mathbf G_m$ via the principal polarization, and $G_j=\mathcal P|_{E\times\{P_j\}}$ for the semiabelian extension of $E$ by $\mathbf G_m$. Choose a rational point $U_{ij}\in G_j(\mathbf Q)$ over $P_i$. Its fiber is a $\mathbf G_m$-torsor over $\mathbf Q$ and has a rational point.

At every finite place $v$ the unramified Néron splitting on $U_{ij}$ is an integer $k_v$, normalized by $\operatorname{ord}_v$ on the torus. It is defined since $P_j$ is in the identity component everywhere. It is zero outside a finite set, by the integral Poincaré biextension at good places. Multiplying the lift by $\prod_v v^{-k_v}\in\mathbf Q^\times$ gives one **fixed** lift whose unramified Néron splittings are all zero. Denote the result again by $U_{ij}$. At a good $q$ it is integral in the smooth extension $\mathcal G_j/\mathbf Z_q$: the fiber over $P_i$ is an integral invertible line and the unramified splitting measures its valuation. This normalization leaves at most a rational sign choice.

We use Ki-Seng Tan, *Refined theorems of the Birch and Swinnerton-Dyer type*, Ann. Inst. Fourier **45** (1995), 317–374, §2.1 Definition 2.2, (L3), (L4), Remark 3, and §2.2 (24)–(26), Definition 2.6. In these conventions the unramified local splitting takes values in $\mathbf Q_v^\times/\mathbf Z_v^\times$, and the tame one at a good $q$ on second argument in $E_1(\mathbf Q_q)$ takes values in $\mathbf Q_q^\times/(1+q\mathbf Z_q)$. Both restrict to the specified quotient map on the torus and are homomorphisms in the biextension laws. Globally one takes the idèle class of the product of the local splittings of any rational lift. [Original text, §§2.1–2.2](https://www.numdam.org/article/AIF_1995__45_2_317_0.pdf).

For inert $q$ the Frobenius trace of $E$ is zero. Thus $n=\#E(\mathbf F_q)=q+1$ is a unit modulo $p$. By (24) of Tan and our choice of $D$, $nP_j$ belongs to the group of admissible second arguments. Its global height with $P_i$ divided by $n$ modulo $p$ defines the extended value $h_q(P_i,P_j)$. Bilinearity makes this independent of the chosen prime-to-$p$ multiple. Symmetry after extension follows either from the symmetry of the polarization or from Tan §2.1 Remark 3 applied after both arguments are multiplied by $n$. At $q$ put $k=\mathbf F_q$. The exact sequence of finite groups
$$
          1\longrightarrow k^\times\longrightarrow G_j(k)
            \longrightarrow E(k)\longrightarrow0
$$
is exact on the right by Hilbert 90. Hence $k^\times/k^{\times p}\to G_j(k)/p$ is an isomorphism since $E(k)$ has order prime to $p$. Under its inverse the reduction $\bar U_{ij}\bmod pG_j(k)$ gives exactly $h_q(P_i,P_j)$ in $k^\times/k^{\times p}$, up to the single choice of local reciprocity orientation. Here is the comparison with the canonical splitting.

Multiplication by $n$ in the *second* biextension variable gives $G_j\to G_{nP_j}$, identity on the elliptic quotient and $x\mapsto x^n$ on its torus. Since $n\bar P_j=0$, the new extension reduces to the rigidified split extension $E_k\times\mathbf G_{m,k}$. On its integral points the projected tame splitting for the formal second argument $nP_j$ is reduction followed by the torus projection to $k^\times/k^{\times p}$. Indeed this is a homomorphism with the specified restriction on units. Both it and the canonical projected splitting extend the same map on units; their difference factors through $E(\mathbf Q_q)$, which has no continuous map to an order-$p$ group, since its reduction has order $n$ and its formal kernel is pro-$q$. Surjectivity from the integral extension to $E(\mathbf Z_q)$ follows from the triviality of invertible modules over $\mathbf Z_q$. On $G_j(k)/p$ the resulting map is the $n$th power of the canonical inverse just described, since it is the $n$th power on the torus and the latter surjects modulo $p$. All local splittings away from $q$ are zero on this new lift by the choice of $U_{ij}$ and the second biextension law. The sign from the real place maps trivially. Dividing by $n$ proves the asserted identification. In particular all eight points $U_{ij}$, four for each fixed curve, are independent of $q$.

## 2. The joint primary Kummer maps

Write $V_d=E_d[p]$ and $D_p=\mathbf Q(i,E_{137}[p],E_{219}[p])$. Its degree is prime to $p$ since the images lie in the normalizers of split or nonsplit Cartan subgroups of $\mathrm{GL}_2(\mathbf F_p)$, of orders $2(p-1)^2$ or $2(p^2-1)$. The representations $V_d$ are absolutely irreducible: the two CM lines have distinct characters on inertia at the good $p$ (cyclotomic and trivial in the split case, and the niveau-two characters $\omega_2,\omega_2^p$ in the inert case), and complex conjugation interchanges the lines. Their traces at $5$ distinguish the two representations since $a_5(E_1)=-2$ and $(137/5)=-1$, $(219/5)=1$. Thus the traces are $2,-2$ and are distinct for the stated $p$.

Let $H=G_{D_p}$. For each $i,d$, choose a $p$-division point of $P_{d,i}$ and denote its Kummer cocycle on $H$ by $A_{d,i}:H\to V_d$. Over $H$ these are homomorphisms. Their joint image is
$$
              (A_{137,1},A_{137,2},A_{219,1},A_{219,2})(H)
                             = V_{137}^2\oplus V_{219}^2.                \tag{2}
$$
In fact the image is stable under $\operatorname{Gal}(D_p/\mathbf Q)$. If proper, semisimplicity and $\operatorname{End}_{G_\mathbf Q}(V_d)=\mathbf F_p$, together with non-isomorphism, give a nonzero scalar linear combination in a single pair annihilating the image. The Kummer cocycle of that rational linear combination would vanish on $H$. Inflation–restriction and $H^1(\operatorname{Gal}(D_p/\mathbf Q),V_d)=0$ would force it to vanish over $\mathbf Q$, contradicting independence of the points in $E_d(\mathbf Q)/p$. This proves (2) without assuming a Kummer index uniformly in $p$.

## 3. The central changes of the finite division fields

Use the finite realizations of the eight actual 1-motives $[\mathbf Z\xrightarrow{U_{ij}}G_j]$. The representation consists of the upper triangular blocks $\mu_p$, $V_d$, $\mathbf F_p$. The quotient by $\mu_p$ is the finite realization of $[\mathbf Z\xrightarrow{P_i}E_d]$, whose upper-right column on those two grades is $A_{d,i}$. Its subrepresentation on the first two grades is $G_j[p]$. By Cartier duality, this is the twisted dual of the realization of $[\mathbf Z\xrightarrow{P_j}E_d^\vee]$ under the principal polarization (replacing all $P_j$ by their negatives if the inverse Poincaré bundle convention is used). We use the finite perfect duality of Harari–Szamuely, *Arithmetic duality theorems for 1-motives*, J. reine angew. Math. **578** (2005), 93–128, §1, especially (3), which restricts on the abelian graded pieces to the Weil pairing. [Authors' text, §1](https://www.imo.universite-paris-saclay.fr/~david.harari/articles/motive.pdf).

In additive notation for $\mu_p$, let $e_d$ be the perfect alternating Weil form. Explicitly, on $H$ the dual of the transformation $(v,t)\mapsto(v+tA_{d,j}(g),t)$ sends a linear functional $(l,a)$ to $(l,a-l(A_{d,j}(g)))$. Via $V_d\simeq V_d^\vee(1)$, this makes the $V_d\to\mu_p$ block $B_{d,j}(g)(v)=\epsilon e_d(A_{d,j}(g),v)$, with a uniform $\epsilon=\pm1$ for the convention. The full matrix on $H$ therefore has the form
$$
          \begin{pmatrix}1&B_{d,j}(g)& C_{d,ij}(g)\\
                          0&1&A_{d,i}(g)\\0&0&1\end{pmatrix}.
$$
The upper-right entries $C_{d,ij}(g)$ may depend on the lifts, but cancel in every commutator. On $[g,h]=ghg^{-1}h^{-1}$ only a central block survives, and it is
$$
   Z_{d,ij}(g,h)=\epsilon\{e_d(A_{d,j}(g),A_{d,i}(h))-
                              e_d(A_{d,j}(h),A_{d,i}(g))\}.              \tag{3}
$$
By alternation (3) is symmetric in $i,j$. Its joint range under products of commutators is the full additive group
$$
                        \operatorname{Sym}_2(\mu_p)\oplus
                        \operatorname{Sym}_2(\mu_p).                    \tag{4}
$$
Indeed use (2) to take $g,h$ supported on the same index with $e(v,w)$ arbitrary. This gives diagonal entry $2\epsilon e(v,w)$ and zeros elsewhere. Taking them on indices $1,2$ respectively gives equal off-diagonal entries $\epsilon e(v,w)$ and zero diagonal. One may support both elements on either chosen curve and zero on the other. Products add these central blocks. These pure upper-right changes are central in the subgroup acting trivially on all graded pieces. Conjugation by the full Galois group acts on them by the cyclotomic character. All commutators used here act trivially on the graded pieces and on each $G_j[p]$. They fix every abelian extension of $\mathbf Q$ since they are already commutators in $G_\mathbf Q$.

## 4. Frobenius, marked values and exact density

Fix a primitive $p$th root of unity in $\overline{\mathbf Q}$. At a prime of the common finite division field above $q$, reduction marks $\mu_p(k)$; we identify $k^\times/k^{\times p}$ with it via $x\mapsto x^{(q-1)/p}$. This uses the order-$p$ quotient even if $p^2\mid q-1$. With arithmetic Frobenius $g$ at that place, $\det g=1$ on $V_d$ and $\operatorname{tr}g=0$. Thus $g-1$ is invertible on each $V_d$ with determinant $2$. Both $g$ and $cg$ for any central change $c$ from (4) act identically on $G_j[p]$. They act trivially on $\mu_p$. The inclusions
$$
             \mu_p\xrightarrow{\sim}G_j[p]/(g-1)G_j[p]
$$
are isomorphisms since $g-1$ is an isomorphism on $V_d$. The arithmetic finite-field Kummer map for $U_{ij}$ sends it to $(g-1)\widetilde U_{ij}$ modulo $(g-1)G_j[p]$, where $p\widetilde U_{ij}=U_{ij}$. All good integral reductions used here commute with prime-to-$q$ division; omit the finitely many primes of ramification of the field of these realizations. On the torus this Kummer isomorphism is precisely $x\mapsto x^{(q-1)/p}$. It computes the marked global tame height by §1. Replacing $g$ by $cg$ shifts this class by the entry $Z_{d,ij}(c)$: $c$ fixes $G_j[p]$ and adds that scalar on every lift above the final lattice generator. Reversing the fixed reciprocity orientation negates all these increments and has no effect on (4).

For any compatible fixed abelian Frobenius condition, take the compositum of its field, $D_p$ and the eight finite 1-motive fields. The elements satisfying the abelian restrictions, including inertness and $q\equiv1\bmod p$, form a nonempty conjugacy-stable union of cosets of the central changes. Within each coset the two marked symmetric matrices run over all $p^6$ possibilities equally often, by (4). Symmetry of the starting height matrices follows from §1, and every starting group element is a Frobenius representative by Chebotarev. A particular ordered pair of marked matrices can be realized by choosing a prime in the desired Frobenius conjugacy class and a place above it realizing the chosen representative. Nonsingularity of both matrices is independent of the place and of the mark, hence its relative rational-prime density is the proportion of pairs of nonsingular matrices. Among $p^3$ symmetric two-by-two matrices, $p(p-1)$ singular matrices have upper-left entry nonzero and $p$ have it zero. This proves (1). For $C_p=\langle s\rangle$, put $t=s-1$. Multiplying $(1+t)^p-1=0$ by $t$ gives $pt^2=0$ modulo $I^3$. The map $s\mapsto1+u$ into $\mathbf F_p[u]/(u^3)$ is well-defined for $p>2$ and sends $t^2$ to $u^2\ne0$. Thus $t^2$ has exact order $p$ in $I^2/I^3$, and the determinants give the claimed nonzero regulator classes.

## 5. The same primes can attain the actual minimum relative Selmer lengths

There is also a simultaneous positive-density family with the stronger, nonabelian Frobenius specifications of [#52 R36, §§1–5](../../Astra-ShaPair-94578025-20261204/results/R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md). For each fixed sufficiently large $p$, both prescribed height matrices may be any **nonsingular** symmetric matrices. At sufficiently large ordinary $p$, one can in addition prescribe $p^a\Vert q-1$ for any $a\ge1$ and retain the actual nonvanishing and phase conclusions of [#84 R2](../../Astra-ShaPair-93e06dda-20261205/results/R2-all-depth-actual-auxiliaries-and-synchronised-relative-signs.md). These joint assertions follow by choosing the cup primitives in the original constructions.

Start each basis $x_{d,1},\ldots,x_{d,t_d}$ of $\operatorname{Sel}_p(E_d/\mathbf Q)$ with the two Kummer classes of the fixed Mordell–Weil points. This is possible by their independence modulo $p$. Choose as cocycle representatives the $A_i$ from the same finite realizations as above. On all of $G_\mathbf Q$ the matrices have diagonal $(\chi_{\rm cyc},\rho_d,1)$ and off-diagonal blocks $B_j(g),A_i(g),C_{ij}(g)$. With compatible linear splittings on the $G_j[p]$ and elliptic graded pieces, Cartier duality gives
$$
     B_j(g)(v)=\epsilon e_d(A_j(g),\rho_d(g)v).
$$
In fact the twisted dual of $(v,t)\mapsto(\rho_d(g)v+tA_j(g),t)$ sends the linear functional $(l,a)$ to $(\chi_{\rm cyc}(g)l\rho_d(g)^{-1},\,\chi_{\rm cyc}(g)a-\chi_{\rm cyc}(g)l(\rho_d(g)^{-1}A_j(g)))$. The Weil equivariance gives the displayed block with the same sign convention as in §3. Group multiplication then gives
$$
 d C_{ij}(g,h)=-B_j(g)A_i(h)
                 =-\epsilon\,(A_j\mathbin{\cup}_{e_d}A_i)(g,h).          \tag{5}
$$
Consequently in the two-by-two Mordell–Weil block the R36 primitives for $i\le j$ may be taken to be $b_{ij}=-\epsilon C_{ji}$. Define the reverse off-diagonal entry by R36's cochain symmetry, which gives $b_{ji}(g)=b_{ij}(g)$ whenever all $x_i(g)=0$. For every other index pair use the global cup primitives in R36. Enlarge its finite ramification set to include the finite realizations just used.

R36 selects a Frobenius representative $g$ with every $x_{d,i}(g)=0$. On a $p$th division point of $U_{ij}$ the Kummer difference at that representative thus has coordinates $(C_{ij}(g),0)$ on $G_j[p]$. Section 4 identifies this scalar with the marked height, in the fixed reciprocity orientation. At any such Frobenius, §1 gives $C_{ij}(g)=C_{ji}(g)$ after marking. Thus (5) identifies the geometric height block with the actual chosen R36 primitives on the very same Frobenius. In the independent full symmetric-matrix prescription of R36 §2 one can specify for each curve a block diagonal matrix with its desired nonsingular two-by-two geometric block (including the known sign in (5)) and the identity on the $t_d-2$ remaining coordinates. Its full determinant is nonzero. R36 §§3–5 only use that the two complete obstruction matrices have zero kernel, so the usual trace-kernel Selmer modules are still killed by their first uniformizers and achieve precisely lengths $t_d$. The exact-depth modification in #84 R2 restricts the same construction to the indicated larger field $JF'$ while maintaining surjectivity of all the $x$ coordinates there, and hence the same arbitrary prescription by commutators. For ordinary $p$ the same auxiliary $q$ therefore realizes the prescribed height matrices, the least actual lengths, the nonvanishing of every nontrivial $p^k$-order twist for $1\le k\le a$, and the relative phase synchronization. The density claim (1) concerns the abelian progression of the theorem; the joint family in this paragraph is asserted to have positive density for fixed $(p,a)$.


These matrices are the actual tame biextension heights on the two original Mordell–Weil groups. Identifying their determinants, with the BSD factors, with the quadratic components of the original Mazur–Tate elements is a separate leading-term problem. The density (1) is therefore no density assertion for the modular-symbol classes or the usual Shafarevich–Tate groups.
