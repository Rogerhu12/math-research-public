# R2081 — Simultaneous nonvanishing of the original Teichmüller component at every finite wild character on a sifted set of ordinary primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-nonvanishing-of-the-original-teichmuller-component-at-every-finite-wild-character-on-a-sifted-set-of-ordinary-primes.md)。以下保留全部证明正文。

# Simultaneous nonvanishing of the original Teichmüller component at every finite wild character on a sifted set of ordinary primes

Use the fixed fine curve $X$, its canonical marked CM point $P_0$, $K=\mathbf Q(\sqrt{-3})$, and the fixed differentials $\omega_C,\omega_V$ of [the shifted Abel comparison](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md). On an infinite subset of its strongly split primes, of size $\gg x/(\log x)^2$ in $[x,2x]$ for every sufficiently large $x$, the numerator has
$$
        L_C^J(\chi(1)-1)\ne 0
        \qquad\text{for every finite wild character }\chi.             \tag{1}
$$
The same prime works for all conductors, including the trivial wild character. The tame character in the Abel interpolation is precisely $\omega$, the Teichmüller character of exponent one. The corresponding point of the original weight disk is $(1+p)^{-1/(p-1)}\chi(1)-1$. The reference is already a unit on the whole disk.

We use [the fixed elliptic power](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md). Over a fixed number field there are maps $f_i:X\to E_1$, $E_1:y^2=x^3+1$, all taking $P_0$ to zero, and fixed algebraic numbers $c_i$ such that
$$
               \omega_C=\sum_i c_i f_i^*\omega_E.                     \tag{2}
$$
All old translates and contributing CM factors are included in (2), with the single original row of coefficients. No linear identification of the $c_i$ with actual CM endomorphisms is required.

## The primes and the coefficient field

Choose a fixed finite Galois extension $F/\mathbf Q$ containing $K$, all old defining data, all maps and all the $c_i$, and large enough that splitting completely imposes the strongly split ray (include the Galois closure of the fixed ray class field). Let $R$ contain $2,3$ and all finite primes ramified in $F$ or dividing the fixed level. Choose
$$
       S=\prod_{\ell\in R}\ell^{a_\ell}
$$
with $a_\ell\ge1$ large enough that the conductor of $F\cap\mathbf Q^{\rm ab}$ divides $S$. Impose splitting in $F$ and $p\equiv1+S\bmod S\operatorname{rad}S$. These conditions are compatible on the cyclotomic intersection and define a nonempty fixed Chebotarev class in $F(\mu_{S\operatorname{rad}S})$. In this class $p-1=Sm$, $(m,S)=1$, with the $R$-part exactly $S$.

There are $\gg x/(\log x)^2$ such primes in $[x,2x]$ for which every prime factor of $m$ exceeds $p^\epsilon$, for some fixed $\epsilon>0$. Here are the sieve details. The Chebotarev Bombieri–Vinogradov theorem provides a fixed positive level $\theta$ for moduli prime to $\prod_{\ell\in R}\ell$ in this fixed extension. The cyclotomic intersection for those moduli is trivial by disjoint finite ramification. For a squarefree such $d$ the congruence $d\mid m$ specifies $p\equiv1\bmod d$ and has local density $1/\varphi(d)$ relative to the class. The dimension-one product over $\ell\notin R$ is comparable to $1/\log z$ by Mertens, and the error sum up to $x^\theta$ is $O_A(x/\log^A x)$ after reducing $\theta$ if needed. Apply the lower linear sieve with $z=x^{\theta/4}$ and sifting level $x^\theta$, so the lower function at $4$ is positive. One may take any fixed $\epsilon<\theta/4$. In particular $m$ has at most a fixed number $k_0$ of distinct prime divisors. See [Murty–Petersen, A Bombieri–Vinogradov theorem for all number fields](https://doi.org/10.1090/S0002-9947-2012-05805-3) and the rational Chebotarev case of Murty–Murty cited there.

Set $F_0=F(\mu_S)$. For any $b\ge0$, $p$ in this set, and $p$ sufficiently large,
$$
            F_0\cap\mathbf Q(\mu_{m p^b})=\mathbf Q .                 \tag{3}
$$
Indeed $F_0$ is unramified outside $R$, and the second field is unramified at every prime of $R$. The intersection is unramified at every finite prime of $\mathbf Q$, hence is trivial by Minkowski. Both fields are Galois. Consequently *every* automorphism on the $\mu_{m p^b}$ coefficients extends while fixing all of (2) and the full $\mu_S$ coefficients. The power of a root of unity on the $S$ part is never varied in this argument.

## From the actual logarithm to bounded support

Fix $\chi$ of order $p^b$, $N=p^{b+1}$, and $\Delta=(\mathbf Z/N)^\times=\Delta_S\times\Delta_m\times\Delta_{p^b}$ with cyclic factors of the indicated orders. Write $\eta=\omega\,(\chi\circ\ell_p)$, $\ell_p(x)=\log(x^{p-1})/\log(1+p)$. This character is faithful on every factor. Put
$$
 {\cal V}=(E_1(\overline{\mathbf Q})/E_1(\overline{\mathbf Q})_{\rm tors})
                 \otimes_{\mathcal O_K}K,\qquad
 P_j=P_{\zeta_N^j},\qquad v=\sum_i f_i(P_1)\otimes c_i .
$$
The first factor has an action $\sigma_t$ on our orbit with $\sigma_t f_i(P_j)=f_i(P_{tj})$. In the chosen local embedding this follows from inertia: it fixes the unramified Serre–Tate frame and all fixed old data and acts on $\zeta_N$ by the full group $\Delta$. This action is $K$-linear and is extended to the tensor by acting only on its first factor. Separately the coefficient automorphisms used in (3) act only on its second factor.

If the left side of (1) vanishes, the Abel–Gauss identity and the $p$-adic analytic subgroup theorem give
$$
           \sum_{j\in\Delta}\eta(j)^{-1}\sigma_j v=0
                   \quad\text{in }{\cal V}\otimes_K\overline{\mathbf Q}.
                                                                         \tag{4}
$$
The common scalar $\eta(-1)^{-1}$ from the actual Abel divisor is harmless. To justify the use of the subgroup theorem, choose a $K$-basis of the finite span of the orbit points modulo torsion and clear denominators. The $p$-adic elliptic logarithms of these algebraic basis points are linearly independent over $\overline{\mathbf Q}$, for the fixed embedding of $K$ acting on $\operatorname{Lie}E_1$. Otherwise the subgroup theorem on a power of $E_1$, after multiplying the points into its logarithm neighborhood, produces a positive-dimensional algebraic subgroup contained in a proper Lie hyperplane and containing a multiple of the tuple. A proper abelian subvariety of $E_1^r$ is killed by a nonzero row of CM homomorphisms, which contradicts the basis property. This is also the CM elliptic logarithm case of [Fuchs–Pham, Some applications of the p-adic analytic subgroup theorem](https://doi.org/10.3336/gm.51.2.04).

By (3), (4) holds for the same character $\eta_S$ on $\Delta_S$ and for **all** faithful characters on $\Delta_m\times\Delta_{p^b}$. For each prime $q\mid m p^b$ choose any generator $t_q$ of its order-$q$ subgroup in $\Delta$. Finite-group diagonalization now gives the sharper sparse equality
$$
       \prod_{q\mid m p^b}(1-\sigma_{t_q})
       \sum_{s\in\Delta_S}\eta_S(s)^{-1}\sigma_s v=0 .                \tag{5}
$$
The projection onto $\eta_S$ kills other $S$ characters. On this component the product kills exactly the other characters that are nonfaithful at some $q$-primary factor, and the faithful components already vanish by (4). In particular a wild tower of arbitrary depth costs at most one additional difference, indexed by $q=p$. The support in (5) has at most $S\,2^{k_0+1}$ terms. All coefficients of the resulting tensor belong to the fixed list $\{\pm c_i\varepsilon:\varepsilon\in\mu_S\}$.

## The six genuinely nearby isogenies and their first term

Fix the reduction embedding of $\mu_6(K)$ into $\Delta_S$. Group its six elements into one ordered cluster at each coset of $\mu_6$ in $\Delta_S$ and each difference choice in (5). There are finitely many possible marked algebraic curves containing such six-tuples, all finite over the underlying first $j$ coordinate and independent of $p,b$. Indeed for $u\in\mu_6$ choose $\alpha_u\in\mathcal O_K$ with $\alpha_u/\bar\alpha_u=u$ and $N\alpha_u\in\{1,3\}$: use a unit for the cubes of unity and a unit times $\sqrt{-3}$ for the other coset. Reversing all these choices if required by the CM type gives the same catalog. Take the joint fixed isogeny correspondence in $X^6$, allowing the actual old levels at the two ends independently. This is finite over the first modular curve: there are only finitely many such kernels, images and choices of fixed fine level. At generic fibers its relevant components are curves; its compactification is proper and finite over the $j$-line.

More precisely on the ordinary formal branch the six coordinates are
$$
                         t\longmapsto (P_{t^u})_{u\in\mu_6}.           \tag{6}
$$
For an isogeny of the ordinary special fiber, Serre–Tate's lifting criterion equates the bilinear pairings on the étale generator and its dual; if its two CM actions are $a,\bar a$, the compatible pair of parameters satisfies $t_{\rm out}^{a}=t_{\rm in}^{\bar a}$ (interchange the names for the other choice of CM type). As both are units, the solution is $t_{\rm out}=t_{\rm in}^{\bar a/a}$. Apply this with the oriented $\alpha_u$ giving exponent $u$. Prime-to-$p$ old markings lift uniquely from the prescribed marked point in each coordinate. This uses neither an isomorphism induced by a norm-three isogeny on the 3-primary old marking nor deletion of that marking. All powers $t^u$ are the integral binomial series in $t-1$ and at torsion give the actual labels. Thus the branch lies on a single component of the fixed correspondence: its local analytic ring is a domain, and the branch is nonconstant in the first coordinate. This proves the assertion for all depths at once.

For the cluster tensor $\sum_{u,i}u^{-1}c_i f_i(P_{t^u})$, its logarithmic evaluation on (6) has first nonzero term of degree seven. Indeed (2) has the true order six at $P_0$ and its Abel primitive has the form $c(t-1)^7+O((t-1)^8)$, $c\ne0$. The sum gives
$$
                     c\sum_{u\in\mu_6}u^{-1}u^7=6c\ne0.              \tag{7}
$$
This is a Taylor statement in characteristic zero at the marked origin for each $p$. It proves that a true cluster map is nonconstant, without any convergence assertion about dominance of this single term at torsion of deep conductor. Multiplying it by any of the nonzero coefficients $\pm\eta_S(s)^{-1}$ preserves the statement.

## Separation of the remaining clusters

There is a bound $D$ to be specified below that is independent of $p,b$. We can choose the generators $t_q$ in (5) so that the underlying curves selected as first coordinates of distinct clusters are never linked by a cyclic isogeny of degree at most $D$, for all sufficiently large $p$.

Here is the isogeny check with the conductor and the labels. By the usual lattice description of these quasi-canonical points, their CM lattices may be taken, up to a common homothety, as index-$N$ sublattices $I_j$ of a fixed maximal-order lattice $\Lambda$ in $K$. Locally at $p$ these are the pullbacks of the lines $(j,1)$ modulo $N$ in the two CM components (a common invertible factor in $j$, or reversal of all ratios, is immaterial). Away from $p$ they equal $\Lambda$. Equivalently take the dual to the canonical cyclic $N$-quotient with mixed local generator; the ordinary extension parameter is $\zeta_N^j$. This ratio criterion can also be read directly from the Serre–Tate isogeny equation used in (6). Each $I_j$ spans $\Lambda$ over $\mathcal O_K$. Hence any isogeny between two such curves is given by a multiplier $\alpha\in K$ with $\alpha\Lambda\subset\Lambda$, so $\alpha\in\mathcal O_K$. Their equal covolumes make its degree $N_{K/\mathbf Q}\alpha$. For $p>D$ it induces an invertible map on both components and the label ratio must be one of the reductions of
$$
             {\cal R}_D=\{\alpha/\bar\alpha: 0<N\alpha\le D\},         \tag{8}
$$
allowing also their inverses. Alternatively reduce an isogeny of degree at most $D$ under good reduction: at the common ordinary reduction the endomorphism order is exactly $\mathcal O_K$, the orders on both sides being maximal at the central CM point. The Serre–Tate equation gives (8) modulo $N$ for that actual transported isogeny. These arguments concern underlying curves and therefore also rule out isogenies respecting any extra old structure.

When the difference choices match, two distinct cluster representatives from $\Delta_S/\mu_6$ have ratio an $S$th root of unity outside $\mu_6$. For all sufficiently large $p$ it differs even modulo $p$ from every element of (8): in characteristic zero the only roots of unity in $K$ are $\mu_6$, and only finitely many rational primes divide the finitely many nonzero differences in $K(\mu_S)$. When choices differ, choose the generators successively. At each step a new ratio involving the latest generator is $c\,t_q^{\pm1}$ with $c$ an earlier ratio from a list of size bounded solely by $S,k_0$. To keep these ratios outside (8) modulo $N$ excludes at most a fixed number of choices. The order-$q$ subgroup has $q-1$ generators, and every such $q$ exceeds $p^\epsilon$ or equals $p$. This applies also to the wild order-$p$ subgroup: although its elements reduce to $1$ modulo $p$, the exclusions are in $(\mathbf Z/N)^\times$. The discriminant of each underlying curve is $-3N^2$.

## The fixed graph, including its possible torsion value

Expand (5) over a fixed $K$-basis of $F_0$ and clear common fixed denominators. Each component of the relation says that a sum of actual $\mathcal O_K$-linear combinations of the $f_i$ on its marked six-tuples is a **torsion** point of $E_1$. Torsion orders in these relations need not be bounded. There are only finitely many ways to assign a component of the fixed six-tuple correspondence to each cluster and to assign the coefficient signs and roots of unity to its slots. On the product $Y_1\times\cdots\times Y_a$ of the normalized components, at least one of the fixed basis-coordinate maps
$$
                   h:Y_1\times\cdots\times Y_a\longrightarrow E_1
$$
is nonconstant. Indeed the first cluster already has nonzero derivative of order seven in (7) for one such coordinate map, and the other clusters are on independent factors of the product. The map $h$ is a sum of fixed morphisms after the common denominator is cleared. A constant map cannot have the nonzero seventh Taylor coefficient in that cluster.

Take the closure $\mathcal G$ of the image of $(j_1,\ldots,j_a,h)$ in $Y(1)^a\times E_1$ over the noncuspidal locus. It is irreducible of dimension $a$, finite over the base (use the proper compactifications), and its last coordinate is nonconstant. Consequently it contains no special subvariety that dominates the entire base. In fact the special subvarieties of this product are products of a modular special subvariety with either a torsion point or all of $E_1$. The latter would have dimension $a+1$ if it dominated, and the former would make $\mathcal G$ constant in its last coordinate. By [Pila, O-minimality and the André–Oort conjecture for $\mathbf C^n$, Theorem 1.1 and §12](https://annals.math.princeton.edu/2011/173-3/p11), all tuples in this graph whose modular coordinates are CM and whose last coordinate is torsion are contained in finitely many such proper special subvarieties. Their modular projections impose a fixed singular modulus or a fixed modular polynomial relation on two coordinates. This use of the elliptic factor covers the possibly varying torsion in (5).

There were only finitely many graphs, with bounded $a$, fixed coefficient tables and fixed possible components. Take $D$ larger than all fixed discriminants and all modular polynomial degrees in their exceptional lists (the index of the cyclic isogeny is what is bounded here). This choice precedes the selection of the $t_q$. The cluster separation and the discriminant $-3N^2$ now exclude every exception uniformly for $b\ge0$. Thus (5) cannot hold. This proves (1) for every character claimed.

At the trivial wild character this shows the valuation of the original Abel logarithm is finite. Its exact first digit would be needed to infer that the ordinary derivative $A_p$ is a unit: the required valuation is $1+1/(p-1)$, whereas a zero derivative is compatible with finite valuations starting at $2+1/(p-1)$. The argument proves simultaneous nonvanishing at the shifted finite characters and supplies no bound of this latter precision.
