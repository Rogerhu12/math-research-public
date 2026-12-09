# R1548 — 严格像的 projective Kummer 实现与全局范数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-projective-kummer-realization-and-the-global-norms-of-the-strict-classes-on-the-affine-division-tower.md)。以下保留全部证明正文。

# The projective Kummer realization and the global norms of the strict classes on the affine division tower

Fix an inert $p$ sufficiently large for the original affine comparison with $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $R=(-6,3)$. Put $N=p^n$, $S_n=\mathcal O_K/N$, $V=K(E[N])$, $Y=K(R_n)$ and $X=V(R_n)$, with $[N]R_n=R$. Write $\alpha=\alpha_n$ for the CM action, $\Sigma$ for the places above $2,3,5,p$ and infinity, and $b_p$ for the usual primary corank. Strict classes are unramified outside $\Sigma$ and zero locally at the finite places of $\Sigma$. We give two integral interfaces for the classes in the [fixed-point strict map](../notes/2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md).

First, let $W=V^{(\mathbf Z/N)^\times}$, $B=YW$ and $\theta=\alpha/\bar\alpha$. Then the strict image of length at least $b_p n-\min(e_p(R),n)$ injects into the $\theta^{-1}$ eigensubmodule of the strict ordinary multiplicative Kummer group
$$
 \left\{[u]\in B^\times/B^{\times N}:
   v_w(u)\in N\mathbf Z \text{ for finite }w\notin\Sigma,\quad
   u\in B_w^{\times N} \text{ for finite }w\in\Sigma\right\}
                    \otimes_{\mathbf Z/N}S_n .                        \tag{1}
$$
The eigencondition uses the full integral action of $\operatorname{Gal}(B/Y)$, whose order is $(p+1)p^{n-1}$. The trivialization is $S_n(\alpha^2)=\mu_N\otimes_{\mathbf Z/N}S_n(\theta)$, from $\alpha\bar\alpha=\chi_{\rm cyc}$. Indeed $Y\cap V=K$ by the affine group, hence $\operatorname{Gal}(X/B)=(\mathbf Z/N)^\times$. On $G_B$ the character $\alpha$ is scalar, $\theta=1$, and the scalar $2$ acts by $4$ on $\mu_N$. Thus $H^0(B,S_n(\alpha^2))=0$. Inflation–restriction gives injectivity on the whole group $H^1(Y,S_n(\alpha^2))$ for every $n$, including when $p$ divides $[B:Y]$. Localization preserves the strict conditions and taking invariants gives the indicated eigencondition. The divisor of any representative in (1) is an $N$-fold ideal divisor, including the primes in $\Sigma$. Its divided ideal class is in $\operatorname{Cl}(B)[N]$. The kernel of this ideal-class map consists precisely of classes of global units which are local $N$th powers at $\Sigma$. Tensoring by the free $S_n$ and intersecting with the eigensubmodule retains these statements without a semisimple projector.

## Norms from the field giving the actual affine characters

Let $y\in H^1_{\rm str}(K,E[N])$. Over $V$ evaluate its restriction by the Weil pairing with any fixed $Q\in E[N]$, and let $[u_y]\in V^\times/V^{\times N}$ be the resulting multiplicative Kummer class. There is a representative of this class which is the field norm of an element of $X^\times$. The preimage may be chosen to be an $N$th power locally at every place of $X$ above a finite place of $\Sigma$. In particular this applies to the actual input $y$ of the fixed-point map and to the full extension cutting out all the characters in [the affine resolvent formula](../notes/2026-12-09-the-two-elliptic-resolvent-matrices-on-the-fixed-division-fiber-and-the-integral-period-of-the-artin-quotient.md).

Write $S=\operatorname{Gal}(X/V)\simeq S_n^+$ and let $\iota$ be the order-two element of the chosen linear complement acting by $-1$ on $E[N]$. Its determinant is one, so it fixes $\mu_N$. Since the restriction of $y$ is a homomorphism transforming by the original linear action, the Kummer class satisfies $\iota[u_y]=[u_y]^{-1}$. At every finite place of $\Sigma$ its representative is a local $N$th power. All local norm quotients for $X/V$ have exponent dividing $N$, by local reciprocity for the abelian translation extension. At a good place outside $\Sigma$ the extension is unramified and $v(u_y)$ is divisible by $N$, again giving a local norm. This proves the local assertion at all places for any choice of representative.

Here are the exact global obstruction and the involution needed to kill it. The knot group is the quotient of the everywhere local norms in $V^\times$ by $N_{X/V}X^\times$. Tate's theorem computes it, up to the equivalent dual formulation, from
$$
        \bigwedge\nolimits^2 S\ /\!
          \sum_w\operatorname{im}\!\left(\bigwedge\nolimits^2 D_w
                                              \to\bigwedge\nolimits^2 S\right)
                                                                    \tag{2}
$$
where $D_w$ denotes a decomposition group. Voskresenskiĭ's exact sequence for the norm-one torus $T$ places the defect of weak approximation $A(T)$ in the natural dual of $H^3(S,\mathbf Z)$ with quotient the knot group. For finite abelian $S$ the latter cohomology is naturally $\operatorname{Hom}(\bigwedge^2S,\mathbf Q/\mathbf Z)$. These constructions commute with automorphisms of the extension. Equivalently the local and global class formation identifications use the canonical invariant of the fundamental class, preserved by field automorphisms. Consequently $\iota$ acts trivially on both obstruction groups, since it acts as $-1$ on $S$ and as $+1$ on its exterior square. [Tate and Voskresenskiĭ in Frei, Loughran and Newton, Theorems 6.1 and 6.2 and Lemma 6.4](https://pure.manchester.ac.uk/ws/portalfiles/portal/55657924/HNP.pdf#page=35)

More precisely, write $e'=\min(e_p(R),n)$. The only possibly noncyclic $D_w$ is at $p$ and equals $p^{e'}S$, by the local Kummer argument in [the radial congruences](../notes/2026-12-09-integral-radial-congruences-for-the-actual-affine-kummer-characters-on-a-linear-division-field.md). The map from its exterior square has image $p^{2e'}\bigwedge^2 S$. Hence the knot group has order $p^{\min(2e',n)}$ and the weak approximation defect has order $p^{n-\min(2e',n)}$. Both are cyclic. This calculation uses the image of the exterior power map itself.

For a representative $u$ take $(u/\iota u)^{(N+1)/2}$. It is in the same Kummer class and is anti-invariant as an element of $V^\times$. Its local norm obstruction is zero by the preceding local calculation. Its global obstruction in the knot group is both fixed and negated by $\iota$, hence zero since the group has odd order. This gives an actual global norm.

For the additional local conclusion first multiply any representative $u$ by a global $N$th power to make it arbitrarily close to one at the finite places of $\Sigma$ in $V$. Weak approximation on $V$ applies to the inverses of the chosen local roots. Then take the anti-invariant representative above, retaining the required closeness simultaneously over this stable set of places. Call it $u'$. The norm map of the local étale algebra $\prod_{w'|w}X_{w'}$ is open at one since its differential is the surjective trace in characteristic zero. The subgroup of local $N$th powers is open as well. Thus by requesting enough closeness there are local solutions $z_w$ of $N z_w=u'$ all of whose entries are $N$th powers. Take a global solution $z$ from the preceding paragraph. The tuples $t_w=z_w/z$ are local points of the norm-one torus. Extend the finitely specified tuple by the identity at the other places. Its quotient by its $\iota$-transform has zero image in $A(T)$ since $\iota$ fixes that group. By the definition of $A(T)$ one may approximate this quotient at the specified places by a global point $t\in T(V)$. Then $t\,z/(\iota z)$ has norm $(u')^2$ and is as close as required to the local $N$th powers $z_w/(\iota z)_w$. Its $(N+1)/2$ power gives a global preimage locally an $N$th power, and its norm represents exactly $[u_y]$.

The involution argument also works for a compositum of division fields of finitely many $K$-rational points of $E$, including both original rational generators. Its translation group over $V$ is a subgroup of a product of copies of $E[N]$, is abelian of exponent dividing $N$, and is acted on by scalar inversion. A lift of $-1$ of order two exists in the preimage of the order-two group since the translation kernel has odd order. The same local norm and obstruction arguments give one norm from that entire compositum for each $[u_y]$.

A global preimage obtained this way may have valuations outside $\Sigma$ which are not divisible by $N$. Consequently the proof gives a global norm with all prescribed local conditions at $\Sigma$, while the separate ideal-divisibility condition on the preimage remains an integral class-group problem. Bounding the specified image in (1) still requires such independent arithmetic information.


## 补证：整 norm 的 inflated 障碍与下半线性塔

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-inflation-pairing-and-the-old-layers-of-the-integral-norm-obstruction-on-the-affine-division-tower.md)。以下保留全部证明正文。

# The inflation pairing and the old layers of the integral norm obstruction on the affine division tower

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $R=(-6,3)$ and let $p>5$ be a sufficiently large inert prime. Use $N=p^n$, $\mathcal O=\mathcal O_{K_p}$, $S_n=\mathcal O/N$ and $C_n=\mathbf Z/N$. Write $T_n=S_n(\alpha_n)=E[N]$, where $\alpha$ is the integral CM character and $\alpha\bar\alpha$ is cyclotomic. Set $V=V_n=K(E[N])$ and $X=V(R_n)$ for a compatible division point $[N]R_n=R$. Put $V_0=K$. The group $S=\operatorname{Gal}(X/V)$ is the additive group of $S_n$, via the restriction of the original Kummer cocycle $r_n$. The linear complement on $V/K$ is $S_n^\times$. Take $\Sigma$ over $2,3,5,p$ and infinity, use Tate-modified compact support there, and take all cohomology unramified outside $\Sigma$. These field and coefficient identifications are proved in [the fixed-point comparison](../notes/2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md).

Fix $y\in H^1_c(K,T_n)$ and $Q\in E[N]$. Restriction to $V$ and the Weil coordinate $P\mapsto e_N(P,Q)$ give a specific class $u\in H^1_c(V,\mu_N)$. In particular its local trivializations are transported with it. Its usual class is one of the [global norms on the affine tower](../notes/2026-12-09-the-projective-kummer-realization-and-the-global-norms-of-the-strict-classes-on-the-affine-division-tower.md). Here we test the stronger integral norm problem on these compact classes. If $\mathcal B_n$ denotes
$$
 \ker\{H^2(V,C_n)\longrightarrow H^2(X,C_n)\},
$$
then by finite-coefficient compact global duality and restriction–corestriction adjunction the cokernel of $H^1_c(X,\mu_N)\to H^1_c(V,\mu_N)$ is dual to $\mathcal B_n$. The pairing is the invariant of the global compact cup product, valued in $\tfrac1N\mathbf Z/\mathbf Z$, identified with $C_n$ by multiplication by $N$ followed by reduction of the numerator. Equivalently $a/N\bmod\mathbf Z$ corresponds to $a\bmod N$. [Milne, *Arithmetic Duality Theorems*, Chapter II, §3](https://www.jmilne.org/math/Books/ADTnot.pdf).

There are two restrictions on the part of this obstruction detected by $u$.

1. The values of its pairing with the entire inflated subgroup $\operatorname{im}H^2(S,C_n)$ lie in $p^{n-1}C_n$. Thus $pu$ annihilates this whole subgroup.
2. Let $1\le k<n$, or let $k=0$ and $n\ge2$. Take any rank-one $S_n$-character of $G_{V_k,\Sigma}$ trivial on $G_{V,\Sigma}$, any degree-one class $\eta$ with those coefficients over $V_k$, and any $C_n$-linear coordinate $\eta'$ of its restriction to $V$. Let $\chi:S\to C_n$ be any additive character, inflated to $V$. The pairing of $u$ with $\chi\smile\eta'\in\mathcal B_n$ is divisible by $p^{\min(n,2(n-k))}$ for $k\ge1$ and vanishes for $k=0$. In particular all these tests from $k\le\lfloor n/2\rfloor$ vanish on $u$ itself.

## The inflated Bocksteins

Write $\iota=-1$ in the linear complement. It acts by inversion on $S$ and fixes $\mu_N$. The Weil coordinate of the restricted compact class changes sign under $\iota$. The even part of the inflation therefore pairs to zero. For the finite abelian group $S$, the universal coefficient sequence for central extensions has kernel $\operatorname{Ext}^1_{\mathbf Z}(S,C_n)$ and quotient $\operatorname{Hom}(\bigwedge^2S,C_n)$. The kernel is odd and the quotient is even. As 2 is invertible, the odd part is precisely this kernel. It is generated by the Bocksteins of the characters $\chi_c=\operatorname{Tr}_{S_n/C_n}(c r_n)$, $c\in S_n$, for $0\to C_n\xrightarrow{N}\mathbf Z/N^2\to C_n\to0$. Indeed the trace pairing on this unramified quadratic ring is perfect, and the Bockstein identifies the two copies of $C_n$ in $\operatorname{Hom}(S,C_n)$ with the two cyclic extension classes.

There is a particular formula for the inflation of these Bocksteins. On $G_{V,\Sigma}$ set $t=(\alpha-1)/N\bmod N$. This is an additive $S_n$-valued character invariant under the whole linear group, since $\alpha$ is globally abelian. Lift $c$ modulo $N^2$ and lift the function $\chi_c$ to $\operatorname{Tr}(c r_{2n})$, using the actual point $R_{2n}$. With the additive differential $d f(g,h)=f(g)+f(h)-f(gh)$, the twisted cocycle law gives
$$
 \operatorname{inf}\beta(\chi_c)=-\operatorname{Tr}(c\, t\smile r_n)
                  \quad\hbox{in }H^2(V,C_n).                       \tag{1}
$$
This formula retains the original division branch. A different integral lift produces the same Bockstein class.

We describe its pairing with $u$. After extending scalars from $C_n$ to $S_n$, each linear coordinate of $r_n$ and of $y$ is a combination of the two embeddings of $S_n$. For $y$ use a fixed generator of $\mu_N$ over $V$ in the Weil coordinate. In the expansion of (1) paired with $u$, the two cochains from $r_n,y$ with respective coefficients $(\alpha_n,\alpha_n)$ or $(\bar\alpha_n,\bar\alpha_n)$ give zero. Indeed their coefficient maps into $\mu_N\otimes S_n$ have characters $\bar\alpha_n/\alpha_n$ or its inverse. On Teichmüller units these are nontrivial already modulo $p$, and the scalar-valued global invariant is unchanged under the action of $\operatorname{Gal}(V/K)$. The character $t$, and likewise $\bar t$, has trivial conjugation action here.

The other terms use a compact class $r_n\smile\bar y$ or $\bar r_n\smile y$, with the sign corresponding to the order of the cup factors. Conjugation here acts on the coefficient ring only, so the two factors of either cup have product character $\alpha_n\bar\alpha_n$. Via a fixed CM basis and Weil identification with $\mu_N\otimes S_n$, these compact classes already exist over $K$. Every constant coefficient multiplying them is $G_K$-invariant in this identification. The projection formula consequently replaces the remaining factor $t$ or $\bar t$ by its corestriction to $K$. If $d=[V:K]=(p^2-1)p^{2n-2}$, transfer to the abelian image of $\alpha$ gives
$$
 \operatorname{cor}_{V/K}t(g)
 =\frac{\alpha(g)^d-1}{p^n}\bmod p^n
 =(p^2-1)p^{n-1}\frac{\log\langle\alpha(g)\rangle}{p}\bmod p^n.  \tag{2}
$$
The Teichmüller part is killed by $d$ and the logarithm of the principal unit is divisible by $p$. The quadratic and higher terms of its scaled exponential vanish at the displayed precision, also for $n=1$. The same identity holds with bars. Equations (1) and (2) prove the first assertion. In particular the uniform one-digit possible value is determined by the two mixed CM compact cups and the two components of a fixed logarithmic character reduced modulo $p$. The $\alpha_n^2$ cup defining the kernel of the fixed-point strict map has a different coefficient from these mixed cups.

## Products descending partway down the linear tower

The class $\chi\smile\eta'$ restricts to zero over $X$ since $\chi$ does. Expand all $C_n$-linear coordinate maps after extension to $S_n$, using $S_n\otimes_{C_n}S_n=S_n\times S_n$. Each term of the compact triple product before this final scalar evaluation is the restriction from $V_k$ of
$$
                B=y^{(i)}\smile r_n^{(j)}\smile\eta^{(l)}
                         \ \in H_c^3(V_k,M),                         \tag{3}
$$
where $(i),(j),(l)$ are the two coefficient embeddings, and $M$ is the tensor product of the three resulting rank-one coefficient lines. The first two factors in (3) are restricted from $K$. The input characters of all three lines are trivial on $G_V$. The evaluation of this term over $V$ is therefore given by some
$$
          \phi\in H^0(V,\operatorname{Hom}_{S_n}
                      (M,\mu_N\otimes S_n)).
$$
The projection formula for corestriction identifies its invariant with the invariant over $V_k$ of $(\operatorname{cor}_{V/V_k}\phi)_*B$. This treats coefficient maps that are only defined on $V$, including those which acquire a nontrivial principal-unit character over $V_k$.

For $k\ge1$ the group of this transfer is $(1+p^k\mathcal O)/(1+p^n\mathcal O)$, a product of two cyclic groups of order $p^{n-k}$. Each generator acts on the rank-one Hom line by a unit $v\equiv1\bmod p$. For $m=n-k$ its geometric sum $1+v+\cdots+v^{p^m-1}$ is divisible by $p^m$. This follows by lifting to $\mathcal O$, where for $v\ne1$ the numerator $v^{p^m}-1$ has valuation $m+v_p(v-1)$, and the formula also holds for $v=1$. The transfer of $\phi$ is the product of both geometric sums times $\phi$. At $k=0$ the principal part instead has two cyclic groups of order $p^{n-1}$, and the additional Teichmüller sum is integral. Thus the divisibility is $p^{2(n-k)}$ for $k\ge1$ and $p^{2n-2}$ for $k=0$, truncated at $p^n$. Faithful scalar extension gives the assertion over $C_n$.

For clarity about the remaining obstruction, the Hochschild–Serre sequence for $G_{X,\Sigma}\subset G_{V,\Sigma}$ identifies $\mathcal B_n/\operatorname{im}H^2(S,C_n)$ with a subgroup of $H^1(S,H^1(X,C_n))$, namely the kernel of the next differential to $H^3(S,C_n)$. This follows from the low-degree filtration in continuous cohomology, or by taking the filtered limit of the finite-quotient seven-term sequences. [Dekimpe, Hartl and Wauters, seven-term sequence](https://arxiv.org/abs/1103.4052). The estimates above handle all inflated classes and the displayed family of actual products in this filtration. An upper bound for the other mixed terms, including newly occurring classes higher in the linear tower, is still needed to deduce integral norm-surjectivity on the specified strict classes or an upper bound for the usual primary corank.


## 补证：共轭首列直接进入原单点域的乘法 Kummer 群

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-conjugate-first-column-and-two-local-unit-pairings-on-the-field-of-a-single-division-point.md)。以下保留全部证明正文。

# The conjugate first column and two local unit pairings on the field of a single division point

Fix $E:y^2=x^3+225$, $R=(-6,3)$, $K=\mathbf Q(\sqrt{-3})$, and a sufficiently large inert $p$. Put $N=p^n$, $C_n=\mathbf Z/N$, $S_n=\mathcal O_{K_p}/N$, $T_n=S_n(\alpha)=E[N]$ in the fixed CM basis, and write $b=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. With compatible division points $[N]R_n=R$, let
$$
 V=K(E[N]),\qquad Y=K(R_n),\qquad X=V(R_n),\qquad r(g)=gR_n-R_n .
$$
In the CM basis $\bar r(g)=\overline{r(g)}$ is a cocycle of character $\bar\alpha$ on the same absolute Galois group. As in [the fixed-point comparison](../notes/2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md), $Y/K$ has degree $p^{2n}$, $r(G_V)=S_n$, and $G_n=\operatorname{Gal}(V/K)=S_n^\times$. Compact support and strict localization are taken at $2,3,5,p$ and infinity, with unramified cohomology elsewhere. Over $K$ the integral compact module $M=H_c^1(K,T_pE)$ is free of $\mathcal O_{K_p}$-rank $1+b$, and $M/N$ injects into $M_n=H_c^1(K,T_n)$ and into usual global cohomology. The local $H^0$ for $T_n$ vanish at the specified finite primes.

We construct an injection from the kernel of a single conjugate-coefficient cup on $M_n$ into
$$
 \mathcal U_{\rm str}(Y,N)\otimes_{C_n}S_n,\qquad
 \mathcal U_{\rm str}(Y,N)=\{[u]\in Y^\times/Y^{\times N}:
 \ v_w(u)\equiv0\bmod N\ (w\nmid 30p),\
 [u]_w=1\ (w\mid 30p)\}.                                           \tag{1}
$$
The image of $M/N$ intersected with this kernel has $S_n$-length at least $(b-1)n$. In particular it supplies a free submodule of rank at least $b-1$ in (1) when $b\ge1$, by first taking the kernel on the integral lattice as below. The multiplicative Kummer group in (1) is on $Y$ itself. The result needs no condition on the local divisibility of $R$ at $p$.

## The target of the cup and its lift

Identify $D_n=S_n(\alpha\bar\alpha)$ with $\mu_N\otimes_{C_n}S_n$ by a choice of cyclotomic basis. For the integral comparison choose these bases compatibly. At $2,3,5,p$ the local fields of $K$ contain no $\mu_p$. For the old primes the residue fields have sizes $4,3,25$ and for $K_p$ the extension over $\mathbf Q_p$ is unramified. The kernel of localization of $H^1(K,\mu_N)$ is zero. Indeed $\mathcal O_K$ has class number one, so this Kummer group unramified outside $\Sigma$ is the group of $\Sigma$-units modulo $N$th powers. Strictness forces the valuations at all primes in $\Sigma$ divisible by $N$; the remaining global units are $\mu_6$, all $N$th powers. It follows that $H_c^1(K,D_n)=0$.

Moreover the Kummer sequence on $\operatorname{Spec}\mathcal O_{K,\Sigma}$ and $\operatorname{Pic}(\mathcal O_{K,\Sigma})=0$ embed $H^2(K,\mu_N)$ into the Brauer group of $K$, with local invariants supported on $\Sigma$. Brauer local–global injectivity shows that $H_c^2(K,\mu_N)$ is exactly the cokernel of degree-one localization. Global generators of the prime ideals in $\Sigma$ remove the valuation coordinates independently, the unit groups at $2,3,5$ have trivial quotient by $N$th powers, and the global units give no further relation. Thus the compact connecting homomorphism induces
$$
 U^1(K_p)/U^1(K_p)^N\xrightarrow{\ \sim\ }H_c^2(K,\mu_N),
 \qquad H_c^2(K,D_n)\simeq S_n^2.                                  \tag{2}
$$
Here $U^1$ denotes principal local units. The first group is free of $C_n$-rank two by the local logarithm. All identifications commute with reduction in $n$.

Use the actual extension with action
$$
 0\to D_n\to U_n\to T_n\to0,\qquad
 g\longmapsto
 \begin{pmatrix}\alpha(g)\bar\alpha(g)&\alpha(g)\bar r(g)\\
                  0&\alpha(g)\end{pmatrix}.
$$
Its compact connecting homomorphism on $M_n$ is $y\mapsto\bar r\smile y$, with the inhomogeneous cup convention. In particular the first column uses the original point without imposing strict local triviality upon $r$. Exactness attaches to each $y$ in the kernel a unique compact lift. Over $G_Y$ both $r$ and $\bar r$ are zero, so its first-coordinate projection is a global $D_n$-class whose restrictions at the specified local places vanish. Global Kummer theory over $Y$ and the unramified condition at places away from $30p$ put it in (1). This holds even if local invariants appear after extending to $Y$.

This map is injective, including on finite-coefficient classes. If the projected class vanishes over $Y$, then its cocycle evaluates to zero on $G_X$: the coboundary there is zero for these coefficients. On $G_V$ the three off-diagonal entries $(\bar r,y,z)$ obey the Heisenberg law with cross term $\bar r(g)y(h)$. Every commutator of two elements of $G_V$ lies in $G_X$. Consequently $\bar r(g)y(h)-\bar r(h)y(g)=0$ for every $g,h\in G_V$. Choosing $g$ with $\bar r(g)=1$ forces $y=a\bar r$ there. Both restricted cocycles are homomorphisms. Under the linear group they transform by $\alpha$ and $\bar\alpha$, respectively. There is a Teichmüller scalar with $\alpha-\bar\alpha$ a unit. Therefore $a=0$. The central scalar $-1$ on $T_n$ gives $H^1(G_n,T_n)=0$ by Sah's lemma, whence $y=0$ over $K$ and in $M_n$.

The source $M/N$ has length $(1+b)n$, and (2) has length $2n$, proving the asserted length estimate. On the integral compact group the target is free of rank two, by (2) and the inverse limit (the degree-one compact groups for $D_n$ vanish). The integral kernel is saturated, has rank at least $b-1$, and its reduction injects into the finite kernel. This gives the free submodule assertion. Mapping (1) to $\operatorname{Cl}(Y)[N]$ by dividing the principal ideal divisor by $N$ leaves a kernel of global units modulo $N$th powers with the same local-root conditions. The bound concerns their combined multiplicative Kummer group.

## The two ordinary fields of degree $p^n$

For every sufficiently large $p$ split completely in $K(E[2])$, the same multiplicative assertion holds on each of the fields
$
       Y_{\pi,n}=K(\pi^{-n}R),\qquad
       Y_{\bar\pi,n}=K(\bar\pi^{-n}R)
                                                                    \tag{4}
$
of degree $p^n$, choosing one compatible preimage in each tower. Here $p=\pi\bar\pi$, and each coefficient line is over $C_n$. In each field the strict multiplicative Kummer group itself contains a free $C_n$-submodule of rank at least $b-1$ for $b\ge1$.

Indeed the [one-sided ordinary comparison](../notes/2026-12-09-the-strict-adjoint-image-on-the-one-sided-ordinary-division-tower.md) gives the two integral strict modules $M_\pi,M_{\bar\pi}$ of rank $1+b$, their compact identifications and their injective reductions. On $M_\pi$ use the cocycle of the *other* division point, $r_{\bar\pi,n}$ on $E[\bar\pi^n]$, with character $\alpha_{\bar\pi}$. This and the input with character $\alpha_\pi$ have product the cyclotomic character, so the center is exactly $\mu_N$. Formula (2) now has as its units the product $U^1(K_\pi)U^1(K_{\bar\pi})\simeq\mathbf Z_p^2$, by the identical localization argument. Its rank remains two. Both local fields are $\mathbf Q_p$ and contain no $\mu_p$. The compact kernel thus has a saturated integral sublattice of rank at least $b-1$, and each finite lift is unique. The first-coordinate projection takes place over $Y_{\bar\pi,n}$, where the actual first entry vanishes.

For injectivity restrict to the full linear field $V_\pi V_{\bar\pi}=K(E[p^n])$. The ordinary Cartan image is $C_n^\times\times C_n^\times$: at $\pi$ the connected line gives the whole first unit group on inertia while the second is unramified, and the roles interchange at $\bar\pi$. The restriction of $r_{\bar\pi,n}$ to this full field still fills $E[\bar\pi^n]$. For all sufficiently large $p$ the fixed point is nondivisible by $\bar\pi$ over $K$ by finite generation, and restriction of its residual Kummer class to the full linear field stays nonzero by the central scalar $-1$ and inflation–restriction. Lifting the residual image gives surjectivity. A vanishing projected class thus implies on that subgroup $y=a r_{\bar\pi,n}$ by the same commutator calculation, and an element with $\alpha_\pi-\alpha_{\bar\pi}$ a unit forces $a=0$. Sah descends this to $K$. Interchanging the two prime ideals gives the assertion on $Y_{\pi,n}$. Neither ordinary estimate uses $e_p(R)$, and the two conjugate fields in (4) are used individually. Their multiplicative Kummer groups combine possible ideal classes and locally divisible global units as in (1).

## All decomposable norm tests on the original same-character kernel

There is a second interpretation of the two local entries in (2). Here impose the original condition $r\smile y=0$ in $H_c^2(K,S_n(\alpha^2))$, the condition for the [same-character lift](../notes/2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md). Put $z=y\smile\bar r\in H_c^2(K,D_n)$. For $Q\in E[N]$ let $u_Q\in H_c^1(V,\mu_N)$ be the restriction of $y$ followed by the Weil coordinate at $Q$. Let $\chi_c=\operatorname{Tr}_{S_n/C_n}(cr)$ on $G_V$ for $c\in S_n$. These are all the characters of the actual group $\operatorname{Gal}(X/V)$. For any $\eta\in H^1(V,C_n)$ the class $\chi_c\smile\eta$ is in the restriction kernel testing the [integral norm obstruction](../notes/2026-12-09-the-inflation-pairing-and-the-old-layers-of-the-integral-norm-obstruction-on-the-affine-division-tower.md).

Choose the cyclotomic basis so $u_Q$ has coordinate $\operatorname{Tr}(b_Q y)$ on $G_V$. A primitive $Q$ gives a unit $b_Q$ by perfectness of the Weil and trace pairings. Expand the two traces using the two embeddings of $S_n$. The same-character cups $y\smile r$ and $\bar y\smile\bar r$ both vanish, since the compact connecting cup vanished and the compact cup product commutes up to the usual signed interchange with ordinary classes. The two surviving terms are the restrictions of $b_Q\bar c\,z$ and its coefficient conjugate over $K$. With the degree-one factors ordered as $u_Q,\chi_c,\eta$, the projection formula yields
$$
 \langle u_Q,\chi_c\smile\eta\rangle_V
 = \operatorname{Tr}_{S_n/C_n}
       \bigl(b_Q\bar c\,\langle z,\operatorname{cor}_{V/K}\eta\rangle_K\bigr).
                                                                    \tag{3}
$$
The target invariant $N^{-1}\mathbf Z/\mathbf Z$ is identified with $C_n$. In particular every character $\eta$ unramified at the unique place over $p$ gives zero, including all characters of the entire ideal class group of $V$. Indeed (2) represents $z$ by principal units at that place of $K$, and after restriction their local reciprocity pairing with an unramified character is zero. This applies at the actual top level $V_n$.

Both global test directions in (3) can be realized at the top level without a loss of $p$-power. To verify this, let $K^{(p)}$ be the maximal pro-$p$ extension of $K$ unramified outside $p$, and $F=\operatorname{Gal}(K^{(p)}/K)$. It is free pro-$p$ of rank two. Indeed the strict Kummer group $H^1_{\rm str}(K,\mu_p)$ for this smaller ramification set vanishes by the same class-number and unit argument, and the local $H^2(K_p,\mathbf F_p)$ is zero since $\mu_p(K_p)=1$. Poitou–Tate gives $H^2(G_{K,\{p,\infty\}},\mathbf F_p)=0$. Inflation from the maximal pro-$p$ quotient is injective in degree two: a nonzero invariant homomorphism from its kernel to $\mathbf F_p$ would yield a larger pro-$p$ quotient. The pro-$p$ freeness criterion applies; its rank is two by class field theory and the rank of $U^1(K_p)$. Allowing the three old primes does not change the $C_n$-valued characters of $K$, since their unit groups have trivial $p$-quotients.

The field $V'=V^{\mu_{p^2-1}}$ lies in $K^{(p)}$: the old inertia groups have prime-to-$p$ image in the CM Cartan. Write $H=\operatorname{Gal}(K^{(p)}/V')$, $D=F/H$, and take two free generators $s_1,s_2$ of $F$. For each $i$ form a homomorphism $F\to\mathbf Z_p[D]\rtimes D$ by $s_i\mapsto([1],\bar s_i)$ and $s_j\mapsto(0,\bar s_j)$ for $j\ne i$. This follows from the universal property of the free pro-$p$ group. On $H$ take the identity-coordinate of its first entry, a continuous $\mathbf Z_p$-valued character $\eta_i'$. Its corestriction to $F$ has value one on $s_i$ and zero on the other generator. In fact in the transfer formula, summing over representatives of $D$ cancels the initial and final representative terms by permutation; the remaining sum of translates of $[1]$ has identity-coordinate one. Equivalently, in the covering Cayley graph for these two generators the transfer of $s_i$ runs through every oriented $i$-edge once, and the chosen coordinate counts one such edge. This verifies the integral normalization for any finite quotient $D$, including $D=1$. Restrict these two characters to $V$ and divide by the unit $[V:V']=p^2-1$. Their corestrictions to $K$ are the two dual generators, also after reduction modulo $N$.

Hence for even one primitive $Q$, the pairings (3) for all $c,\eta$ vanish if and only if $z=0$. This uses the perfect compact duality pairing in (2) with $H^1(K,C_n)$, the two explicit corestrictions, and the perfect trace pairing as $c$ varies. It characterizes the entire decomposable family on the specified same-character kernel. General classes in the Hochschild–Serre mixed term need not be such cup products. An upper bound for the specified multiplicative Kummer image (1) for an unbounded set of study primes remains open.


## 补证：全部tame transfer与一个有限射线类群的长因子门槛

完整补证原稿见 [来源笔记](../notes/2026-12-09-all-tame-transfer-tests-for-the-affine-obstruction-and-the-long-elementary-divisors-of-a-single-ray-class-group.md)。以下保留全部证明正文。

# All tame transfer tests for the affine obstruction and the long elementary divisors of a single ray class group

Use the fixed curve $E:y^2=x^3+225$, point $R=(-6,3)$ and field $K=\mathbf Q(\sqrt{-3})$. Let $b$ be the usual $p$-primary corank over $\mathbf Q$, $N=p^n$ and $C_n=\mathbf Z/N$. The [conjugate-column comparison](../notes/2026-12-09-the-conjugate-first-column-and-two-local-unit-pairings-on-the-field-of-a-single-division-point.md) constructs free strict multiplicative classes over a single point field. We give a finite ray class test at a specified modulus and complete the evaluation of the decomposable obstruction on arbitrary strict inputs, including those with a nonzero same-character cup.

## A finite modulus and a count of cyclic factors

For ordinary $p$ sufficiently large and split completely in $K(E[2])$, let $Y$ be either field in (4) of the conjugate-column comparison. Thus $Y$ has degree $p^n$ over $K$. At sufficiently large inert $p$ use $Y=K(R_n)$ of degree $p^{2n}$ over $K$. In both cases put $d=[Y:K]=r_2(Y)$. If $C$ is a finite abelian group, set $t_n(C)=\dim_{\mathbf F_p}(p^{n-1}C/p^nC)$, the number of its cyclic $p$-primary factors of order at least $p^n$. Then
$$
             t_n\!\left(\operatorname{Cl}_{p^{\,n+1}\mathcal O_Y}(Y)\right)
                  \ \ge\ 1+d+\max(b-1,0).                          \tag{1}
$$
In particular a count of $1+d$ at even one $n$ for one of these actual fields implies $b=0$, since $b$ is even. This statement asks for the count of long factors of a single ray class group. It needs no prior Leopoldt assumption on the field.

For the proof let $A_Y$ be the Galois group of the maximal abelian pro-$p$ extension of $Y$ unramified outside $p$, $\delta_Y$ its Leopoldt defect and $\mathcal T_Y$ the finite torsion subgroup of $A_Y$. Global class field theory gives $\operatorname{rank}_{\mathbf Z_p}A_Y=1+d+\delta_Y$. Write $G_{Y,p}$ for the full Galois group unramified outside $p$ and infinity. Then $H^2(G_{Y,p},\mathbf Z_p)$ has rank $\delta_Y$ by the global Euler characteristic. Its torsion subgroup is the Pontryagin dual of $\mathcal T_Y$: apply the coefficient sequence $\mathbf Z_p\to\mathbf Q_p\to\mathbf Q_p/\mathbf Z_p$ in degrees one and two, using $H^1(G_{Y,p},\mathbf Q_p/\mathbf Z_p)=\operatorname{Hom}_{\rm cts}(A_Y,\mathbf Q_p/\mathbf Z_p)$, whose maximal divisible subgroup is exactly the image of rational characters. Cohomological dimension two, including the inverse-limit statement for $\mathbf Z_p$, gives $H^2(G_{Y,p},C_n)=H^2(G_{Y,p},\mathbf Z_p)/N$. The finite-coefficient groups are finite so that no derived inverse-limit term in degree three intervenes.

Strict multiplicative classes in the conjugate-column comparison are locally trivial at the old primes. They are therefore unramified outside $p$ and still strictly zero at the primes above $p$. For $b\ge1$ their free $C_n^{\,b-1}$ in ordinary degree one over $Y$ lifts to $H^1_c(G_{Y,p},\mu_N)$ by projectivity over $C_n$ and the compact localization sequence. In the inert case tensoring the underlying Kummer group with the unramified free quadratic $S_n$ does not alter its number of cyclic factors of full length if counted over $S_n$; this follows directly from elementary divisors. Perfect compact duality now gives a free quotient of rank $b-1$ of $H^2(G_{Y,p},C_n)$. Thus
$$
                     \delta_Y+t_n(\mathcal T_Y)\ \ge\ b-1.           \tag{2}
$$
For $b=0$ the left side is nonnegative. These applications of duality and the Euler characteristic use full restricted Galois cohomology. [Milne, *Arithmetic Duality Theorems*, Chapters I and II](https://www.jmilne.org/math/Books/ADTnot.pdf).

For every completion $Y_w$ above $p$, the subgroup $1+p^{n+1}\mathcal O_{Y_w}$ consists of $N$th powers of units. In fact $\log(1+p^{n+1}a)/p^n\in p\mathcal O_{Y_w}$, where the exponential converges for odd $p$, independently of the ramification index. Thus class field theory at modulus $p^{n+1}\mathcal O_Y$ gives
$$
 A_Y/p^n A_Y\simeq
   \operatorname{Cl}_{p^{\,n+1}\mathcal O_Y}(Y)/p^n
             \operatorname{Cl}_{p^{\,n+1}\mathcal O_Y}(Y).
$$
Counting its factors of order $p^n$ proves (1) and the exact excess over $1+d$ is $\delta_Y+t_n(\mathcal T_Y)$. In particular $p$-rationality of a tested field suffices, in the sense of [Gras, Theorem 1.2](https://pmb.centre-mersenne.org/article/PMB_2019___2_29_0.pdf). The fields here are nonnormal single-point fields of a specified curve, with affine normal closures. The usual ascent of $p$-rationality in a $p$-extension of a $p$-rational base does not itself give the count in (1).

## Integral transfer in the three relevant characters

For the rest take $p$ inert. Put $S_n=\mathcal O_{K_p}/N$, $\alpha=\alpha_n$, $\bar\alpha=\alpha_n^c$, $\nu=\bar\alpha/\alpha$ and $V=K(E[N])$. Use the original set $\Sigma$ over $2,3,5,p$ and infinity. Characters of $\operatorname{Gal}(V/K)=S_n^\times$ will also denote their inflations. For $B=1,\nu,\bar\nu$ fix the basis of $S_n(B)$ over $V$. Shapiro followed by the coefficient map
$$
    S_n[S_n^\times]\longrightarrow S_n(B),\qquad [g]\longmapsto B(g),
                                                                         \tag{3}
$$
is transfer of the scalar input multiplied by the chosen basis. The three maps together surject:
$$
 H^1(V,C_n)\otimes_{C_n} S_n\longrightarrow
 H^1(K,S_n)\ \oplus\ H^1(K,S_n(\nu))\ \oplus\ H^1(K,S_n(\bar\nu)).
                                                                         \tag{4}
$$
This claim includes all finite levels, with no division by a wild group order.

Indeed let $\Delta=\mu_{p^2-1}$. The three tame characters are distinct; the two ratios have inverse characters of order $p+1$. In the convention of (3), use $\frac1{|\Delta|}\sum_{t\in\Delta}B(t)^{-1}[t]$. The corresponding direct summand maps onto $S_n(B)$, the other two summands map to zero in that coordinate, and all composition factors in the kernel are the residual character $B_1$. This follows since the remaining group is a $p$-group, using its nilpotent augmentation ideal in characteristic $p$. For $\nu_1,\bar\nu_1$, $H^2(K,S_1(B_1))=0$ by the two integral adjoint vanishings, local invariants, and global duality in [the marked Heisenberg comparison](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md). For the trivial residual character, strict Kummer cohomology over $K$ is zero, and the local $\mu_p$ invariants vanish at every finite member of $\Sigma$, giving the same result. Dévissage gives $H^2$ zero on the kernel of each evaluation (3). The long exact sequence proves (4). The two ratio targets are free of $S_n$-rank one, and the trivial target has rank two by class field theory.

For $y\in H_c^1(K,S_n(\alpha))$ write $r(g)=gR_n-R_n$ in the CM basis. Fix any primitive $Q\in E[N]$, let $u_Q$ be the compact multiplicative Weil coordinate of $y|_V$, and let $\chi_c=\operatorname{Tr}_{S_n/C_n}(c r)|_{G_V}$. Then
$$
 \langle u_Q,\chi_c\smile\eta\rangle_V=0\
       \text{ for every }c\in S_n,\ \eta\in H^1(V,C_n)
 \quad\Longleftrightarrow\quad
 r\smile y=0\quad\text{and}\quad \bar r\smile y=0
                          \ \text{in their compact groups over }K.     \tag{5}
$$
These are one and two $S_n$ coordinates respectively. To see this, identify $\mu_N\otimes S_n$ through the chosen basis, and write the coordinate for $Q$ as $\operatorname{Tr}(b_Q y)$ with $b_Q$ a unit. Expanding both traces in the cup gives a term for $y\smile r$ with coefficient $b_Qc$, one for $y\smile\bar r$ with coefficient $b_Q\bar c$, and their coefficient conjugates. The first coefficient line is $\alpha^2$, whose Hom into the cyclotomic line is $\nu$; the conjugate line gives $\bar\nu$. The other two terms already have cyclotomic coefficient and give the trivial-character transfer. The projection formula pairs these compact cups with precisely the three coordinates in (4). Vanishing on integral scalar $\eta$ is equivalent to vanishing after the free scalar extension. Surjectivity (4) and compact duality isolate the first cup by testing the $\nu$ coordinate alone. For the trivial coordinate the two conjugate terms give the trace of $b_Q\bar c$ times the mixed cup pairing. Varying $c$ and using the perfect trace pairing isolates the mixed cup. This proves (5) in both directions with the usual sign for interchanging degree-one factors. In particular for $b>2$ a saturated submodule of the original strict lattice of rank at least $b-2$ annihilates all these decomposables at every level, by taking both compact cups integrally.

If $\eta$ is unramified at the unique prime over $p$ in $V$, all the left pairings of (5) already vanish for every $y$. For the trivial transfer, the mixed compact class is represented by a principal unit at $p$ by (2) of the conjugate-column comparison. It pairs trivially with the restricted unramified character. For either ratio transfer, restrict again over $V_w$ at $w\mid p$. The Mackey sum of conjugates of the original unramified local character remains unramified. Its values must transform according to the ratio character, which has nontrivial tame inertia, while inertia acts trivially on unramified homomorphisms. Its restriction therefore vanishes. Inflation–restriction descends this vanishing at $K_p$, since the abelian local linear group contains a central element with $B-1$ invertible. At $2,3,5$ the entire local $H^1(K_v,S_n(B))$ vanishes by the local Euler characteristic, since $B$ and its Tate dual have no residual invariants. The transferred class is thus strict over $K$ and vanishes by the same adjoint Selmer result. This includes every ordinary ideal class character of $V$.

The remaining mixed term of the Hochschild–Serre filtration can contain classes other than these decomposable products. Neither their integral transfer nor the upper bound $t_n\le d+1$ for one field on infinitely many study primes follows from (1)–(5).


## 补证：有理Weil首列与实除点域的射线门槛

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-rational-weil-column-and-the-ray-class-threshold-on-one-real-division-point-field.md)。以下保留全部证明正文。

# The rational Weil column and the ray class threshold on one real division-point field

Let $E/\mathbf Q$ have rank $r\ge2$, let $R\in E(\mathbf Q)$ be fixed and nontorsion, and write $b=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. For $N=p^n$ choose compatible real points $[N]R_n=R$ and set $J_n=\mathbf Q(R_n)$. Such a choice exists since multiplication by the odd prime $p$ is surjective on the real elliptic group. The tested primes are sufficiently large good primes with $E(\mathbf Q_p)[p]=0$ and the linear image conditions verified below. In particular we may take the sufficiently large inert primes for $y^2=x^3+225$, $R=(-6,3)$, or its sufficiently large ordinary primes split completely in $\mathbf Q(\sqrt{-3},E[2])$.

For the finite ray class group of $J_n$ at the ordinary finite modulus $p^{n+1}\mathcal O_{J_n}$, let $t_n$ count the cyclic $p$-primary factors of order at least $p^n$. Then
$$
 [J_n:\mathbf Q]=N^2,\qquad
 (r_1(J_n),r_2(J_n))=(N,(N^2-N)/2),\qquad
 t_n\ \ge\ 1+\frac{N^2-N}{2}+r-2+b.                            \tag{1}
$$
In fact a particular strict multiplicative Kummer group *on $J_n$* contains a free $(\mathbf Z/N)^{r-2+b}$. For the curve with coefficient 225, a single count at most $2+(N^2-N)/2$ implies $b=0$ by evenness of $b$. The construction over $\mathbf Q$ uses one compact scalar equation. The [two individual ordinary fields over the CM field](../notes/2026-12-09-the-conjugate-first-column-and-two-local-unit-pairings-on-the-field-of-a-single-division-point.md) give another tradeoff, with smaller degree and two compact scalar equations.

## The finite representation

Use additive notation $\epsilon:E[N]\times E[N]\to\mu_N$ for the perfect alternating Weil pairing, so scalar multiples on the source act by the corresponding powers on the target. Write $\rho$ for the linear action and $r_N(g)=gR_n-R_n$. Take $\Sigma$ to include the bad primes, $p$, and infinity. The column representation $U_N$ on $\mu_N\oplus E[N]$ has action
$$
    g(z,P)=(\chi_{\rm cyc}(g)z+\epsilon(r_N(g),\rho(g)P),\ \rho(g)P).
                                                                    \tag{2}
$$
The cocycle identity for $r_N$ and equivariance of $\epsilon$ verify (2). It is also the Cartier dual finite realization of $[\mathbf Z\xrightarrow{R}E]$, with the sign of the cyclotomic coordinate chosen as in (2). Indeed that realization before dualizing has a lift of $1$ given by $R_n$ and off-diagonal entry $r_N$. Dualizing and identifying the elliptic dual by the Weil pairing gives (2) after a possible inversion of the torus coordinate. Equivalently one may take the $N$-torsion of the corresponding extension of $E^\vee$ by $\mathbf G_m$. [Harari and Szamuely, §1, formula (3)](https://www.imo.universite-paris-saclay.fr/~david.harari/articles/motive.pdf#page=6).

Let $M=H^1_c(\mathbf Q,T_pE)$ with the specified places and Tate-modified real cochains. For the large primes in question it is free of rank $r-1+b$. Here are the local and integral points. The usual integral Selmer group fits into the Kummer sequence with endpoints $E(\mathbf Q)\otimes\mathbf Z_p$ and $T_p\Sha(E/\mathbf Q)$, of ranks $r,b$. At a bad prime different from $p$ its integral local Kummer condition is zero for all sufficiently large $p$, since the local point group is an extension of a pro-$\ell$ group by a fixed finite group. At $p$ the local points have $\mathbf Z_p$-rank one, and the localization of a rational nontorsion point has nonzero elliptic logarithm after passage to the formal group. The kernel of this localization in the integral Selmer group consequently has rank $r-1+b$. Away from $\Sigma$ the unramified condition agrees with the integral finite condition, and at the specified finite places the residual representation has no invariants by the local hypothesis and exclusion of finitely many old prime divisors. Thus the compact group equals this strict kernel. The usual integral Selmer is torsion-free since the residual linear representation has no global fixed vector, and $M/N$ injects into finite compact cohomology by coefficient reduction. The latter injects into ordinary global cohomology by the local $H^0$ vanishing.

As over the CM field, the class number one Kummer sequence, compact localization and Brauer local–global injectivity give
$$
 H_c^1(\mathbf Q,\mu_N)=0,\qquad
 H_c^2(\mathbf Q,\mu_N)=U^1(\mathbf Q_p)/U^1(\mathbf Q_p)^N
                              \simeq \mathbf Z/N.                   \tag{3}
$$
In detail take $p$ outside the prime divisors of $\ell-1$ for all fixed bad $\ell$. Rational $\Sigma$-units remove each valuation independently and the old local unit quotients are trivial. The real place contributes zero to Tate cohomology at odd $p$. The global units $\{\pm1\}$ contribute no further relation. Taking inverse limits in (3) gives the single free integral target. The connecting map $\partial_R$ of (2) uses the compact cup with the genuine $r_N$ followed by $\epsilon$; the class of $R$ itself need not be strict. Its integral kernel on $M$ is saturated, of rank at least $r-2+b$, and reduces injectively into the finite kernel.

## The projection over the real division point

On the finite compact kernel, lift uniquely through $U_N$ by (3), and over $G_{J_n}$ project to the first coordinate since $r_N|_{G_{J_n}}=0$. On each specified local decomposition group the projected class is a coboundary, since the compact lift restricted and projected is locally trivial. The result is a multiplicative Kummer class in $J_n^\times/J_n^{\times N}$ which is locally an $N$th power at $\Sigma$ and whose valuations elsewhere are divisible by $N$.

Write $V=\mathbf Q(E[N])$. The two linear properties used here are
$$
 r_N(G_V)=E[N],\qquad
 \operatorname{End}_{\operatorname{Gal}(V/\mathbf Q)}E[N]
                      =(\mathbf Z/N)\operatorname{Id},             \tag{4}
$$
and the linear image contains central $-1$. For a fixed non-CM curve the image is $\mathrm{GL}_2(\mathbf Z_p)$ for all sufficiently large $p$ by Serre's open image theorem. For the specified CM curve the image over $K$ contains the full Cartan: at inert primes by Lubin–Tate and at split primes by the surjective unit actions of the two inertia groups on opposite lines. An element above complex conjugation induces conjugation on the Cartan, whose commutant over $\mathbf Q$ on $E[N]$ is therefore just the scalar ring. More explicitly the algebra generated by the Cartan is $\mathcal O_K/N$ acting regularly, and its fixed subring under conjugation is $\mathbf Z/N$. At residual level the full linear group is irreducible in each case; in the split CM case the two lines are exchanged. The residual Kummer class of the fixed point is nonzero for sufficiently large $p$ by finite generation; restriction to $G_V$ is injective by central $-1$ and inflation–restriction. Its image there is a nonzero stable additive subgroup and is therefore all of $E[p]$. Nakayama gives the first identity in (4) for all $n$. [Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*](https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=2).

The projection over $J_n$ is injective. If it vanishes, the central entry $z$ of the lifted cocycle vanishes on $G_{VJ_n}$ because $\mu_N$ is trivial there. For $g,h\in G_V$ the commutator lies in $G_{VJ_n}$. Its central entry is
$$
             \epsilon(r_N(g),y(h))-\epsilon(r_N(h),y(g)).
$$
Take $h$ in the kernel of $r_N|_{G_V}$. The first identity of (4) and the perfect Weil pairing imply $y(h)=0$, hence over $G_V$ the homomorphism $y$ has the form $A r_N$. Equivariance forces $A$ to commute with the full rational linear group. The second identity of (4) gives $A=a\operatorname{Id}$. The displayed commutator is then $2a\,\epsilon(r_N(g),r_N(h))$ by alternation, so $a=0$. Central $-1$ again shows that $y=0$ over $\mathbf Q$, and finite compact-to-usual injectivity completes the argument. This last alternating-pairing step uses the rational commutant.

The full translation subgroup in (4) acts transitively on the fiber of $R$, giving degree $N^2$. Conjugation fixes $R_n$ and has eigenvalues $1,-1$, each of multiplicity one on odd-order elliptic torsion. Precisely $N$ elements of the fiber are real, proving the signature in (1). In the inert case the local residual noninvariance at $p$ follows from good supersingular reduction and $p\nmid p+1$. At the indicated ordinary primes, divisibility of $\#E(\mathbf F_p)$ by four makes $a_p$ even; Hasse's inequality then excludes $a_p\equiv1\bmod p$ for sufficiently large $p$. Thus $E(\mathbf Q_p)[p]=0$ also there.

Finally apply the finite compact duality, integral Euler characteristic, and the modulus estimate $1+p^{n+1}\mathcal O_{J_w}\subset J_w^{\times p^n}$ of [the long elementary-divisor calculation](../notes/2026-12-09-all-tame-transfer-tests-for-the-affine-obstruction-and-the-long-elementary-divisors-of-a-single-ray-class-group.md) over $J_n$. Its free baseline is $1+r_2(J_n)$; real places at odd $p$ do not contribute a further factor. This proves (1). The result applies in particular to any fixed non-CM curve of rank at least two at its sufficiently large nonanomalous primes. An upper bound for the required count on an unbounded set of the associated division-point fields remains to be established.


## 补证：所有层同一真正Robert单位与一个norm理想

完整补证原稿见 [来源笔记](../notes/2026-12-09-an-elliptic-unit-and-one-norm-ideal-for-the-ordinary-adjoint-obstruction-at-every-depth.md)。以下保留全部证明正文。

# A norm of an ideal and the adjoint obstruction on the ordinary division fields

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $R=(-6,3)$. Let $p$ be a sufficiently large prime splitting completely in $K(E[2])$. Choose $\mathfrak p\mid p$ in $K$ and a generator $\pi$ of $\mathfrak p$. Put $N=p^n$, $D_n=\mathbf Z/N$, $T=T_{\mathfrak p}E=\mathbf Z_p(\alpha)$, and fix a basis. Use a compatible generator of $E[\pi^n]$ and compatible division points of $R$. For the Kummer cocycle use the convention $r_n(g)=gR_n-R_n$, identifying the kernels compatibly with $T/NT$. Equivalently use $[p^n]$ on the $\mathfrak p$-primary component, with the unit $\bar\pi^n$ accounted for in the basis. Write
$$
 V_n=K(E[\pi^n]),\qquad X_n=V_n(R_n),\qquad Y_n=K(R_n).
$$
The Galois groups of $V_n/K$ and $X_n/V_n$ are $D_n^\times$ and $D_n$, respectively. We identify the latter group by $r_n$ and denote by $\sigma_n$ its element of coordinate one. Write $\Sigma$ for the places above $2,3,5,p$ and infinity. The local conditions, the full affine images and the adjoint duality used here are those of [the ordinary fixed-point construction](../notes/2026-12-09-the-strict-adjoint-image-on-the-one-sided-ordinary-division-tower.md).

Set $Z_n=D_n(\alpha^2)$, $Z_n'=\mu_N\otimes D_n(\alpha^{-2})$. The marked extension of $T/NT$ by $Z_n$ has connecting map
$$
 \partial_{R,n}:H_c^1(K,T/NT)\longrightarrow H_c^2(K,Z_n),
 \qquad y\longmapsto r_n\cup y .
$$
Cohomology over a number field uses $\Sigma$ and its inverse images. There is a choice of genuine Robert units $u_n\in\mathcal O_{V_n}^{\times}$ with $N_{V_{n+1}/V_n}u_{n+1}=u_n$ having the following property at every $n$. Solve the two norm equations
$$
 N_{X_n/V_n}\gamma_n=u_n,\qquad
 (\gamma_n)=\mathfrak B_n^{\,1-\sigma_n},\qquad
 \mathfrak d_{R,n}=N_{X_n/V_n}\mathfrak B_n .                         \tag{1}
$$
The first is a norm of an element and the second is an equality of fractional ideals. The class of $\mathfrak d_{R,n}$ modulo $N$ in the $\Sigma$-ideal class group is independent of the solutions. At every level and for every strict class $y$ one has
$$
 \partial_{R,n}(y)=0
 \quad\Longleftrightarrow\quad
 (\operatorname{res}_{V_n}y)(\operatorname{Art}_{V_n}\mathfrak d_{R,n})=0
       \quad\text{in }D_n .                                             \tag{2}
$$
On the right use the everywhere unramified character determined by $y$ on the actual linear division field. It is trivial on the decomposition groups over the finite places of $\Sigma$. The two sides, identified by a primitive dual basis as below, agree up to the common cup and Artin sign. Thus their valuations truncated at $n$ also agree. In particular (2) retains all $n$ digits even though $[V_n:K]=(p-1)p^{n-1}$.

## The dual generator from elliptic units

Write $\Delta=\operatorname{Gal}(V_1/K)$, $\omega:\Delta\to\mathbf Z_p^\times$ for the Teichmüller lift of $\alpha_1$. The earlier Diamond–Flach–Guo calculation gives
$$
 H^1(K,Z'_n)\simeq D_n,\quad H^2_c(K,Z_n)\simeq D_n,\quad
 (\mathbf Z_p\otimes{\rm Cl}(V_1))^{\omega^2}=0 .                      \tag{3}
$$
For the last statement any unramified $\alpha_1^2$-equivariant character modulo $p$ descends since $|\Delta|=p-1$. At $\mathfrak p$ the full inertia acts nontrivially and at $\bar{\mathfrak p}$ the unramified Frobenius acts with square different from one. At the old places the nontrivial cubic inertia persists on the square. Thus the descended character lies in the zero strict adjoint group. The vanishing lifts to the whole tame integral component of the finite class group. The exceptional congruences at the conjugate ordinary prime were excluded in the ordinary fixed-point construction using the full rational two-torsion in reduction and the Hasse bound.

Dirichlet's unit theorem gives rank one for $(\mathbf Z_p\otimes \mathcal O_{V_1}^\times)^{\omega^2}$. Indeed $V_1/K$ is abelian of degree $p-1$ over an imaginary quadratic field and its archimedean permutation representation is regular. The field $V_1$ is unramified at $\bar{\mathfrak p}$ and contains no $\mu_p$. The Gras theorem of Rubin for $p\nmid w_K[V_1:K]$ identifies the index of elliptic units in this integral component with the order of the corresponding class group. By (3) it is one. Here the theorem is used at the tame layer. Oukhaba–Viguié recall Rubin's range in their introduction and give the explicit Robert generators, the distribution relation at a repeated prime and the comparison of definitions in §4. [Oukhaba–Viguié, pp. 148–149, 155, Remark 4.3](https://arxiv.org/abs/1102.0903)

Choose one generator whose $\omega^2$ component is nonzero modulo $p$. Explicitly it can be taken as the norm of $\Psi(1;\mathfrak m,\mathfrak g^{-1}\mathfrak m)$ from $H_{\mathfrak m}=K(\mathfrak m)$ to $W_1=H_{\mathfrak m}\cap V_1$, included in $V_1$. A Galois translate or a difference of translates used in a generating set can only be nonzero on this component if the generator itself has nonzero projection. Roots of unity contribute zero. For a contributing generator the character $\omega^2$ factors through $W_1/K$, so $\mathfrak m$ is divisible by $\mathfrak p$ and by an old prime because this character has nontrivial inertia at both. These Robert values are therefore actual units. Choose $\mathfrak g$ prime to $6\mathfrak m$ as in that construction. The choice of the generator and smoothing may depend on $p$.

For $n\ge1$ replace $\mathfrak m$ by $\mathfrak m\mathfrak p^{n-1}$ and use the same $\mathfrak g$. Norm the resulting Robert value to $W_n=V_n\cap H_{\mathfrak m\mathfrak p^{n-1}}$ and include it in $V_n$ to define $u_n$. Here $V_n=V_1 L_{n-1}$, where $L_{n-1}/K$ is its unique subextension of degree $p^{n-1}$. It is inside the ray class field of modulus $\mathfrak p^n$ by the one-sided local CM character: its conductor divides $\mathfrak p^n$, the old inertia has order prime to $p$, and at $\bar{\mathfrak p}$ it is unramified. The prime-to-$p$ part of $H_{\mathfrak m\mathfrak p^{n-1}}$ is already in $H_{\mathfrak m}$. Hence $W_n=W_1L_{n-1}$, $V_n=V_1 W_n$, and $N_{V_n/V_1}$ on $W_n$ is $N_{W_n/W_1}$. The same holds for each consecutive pair. Since $\mathfrak p$ already divides every modulus, the distribution formula gives exactly $N_{V_{n+1}/V_n}u_{n+1}=u_n$. The roots of unity congruent to $1$ modulo any of the moduli are trivial since $p>3$. This accounts for the integer $r_{\mathfrak m}/r_{\mathfrak m\mathfrak p}$ in that formula.

The character $\alpha_n$ is trivial on $G_{V_n}$. With the chosen basis put
$$
 \eta_n=\operatorname{cor}_{V_n/K}
             \big(\kappa_N(u_n)\otimes 1_{\alpha_n^{-2}}\big)
             \quad\text{in }H^1(K,Z'_n).                                \tag{4}
$$
On reducing modulo $p$, transitivity of corestriction and the actual norm of the units give $\eta_1$. Restriction of $\eta_1$ to $V_1$ is the weighted trace $\sum_{g\in\Delta}\alpha_1(g)^{-2}\kappa_p(gu_1)$. It is nonzero by the choice of $u_1$, since the tame order is a unit. Thus $\eta_n$ generates (3) at every $n$. This computation first transfers the unweighted unit from $V_n$ and uses the degree-$p^{n-1}$ norm just once.

## The norm ideal with cyclotomic coefficients

The extension $X_n/V_n$ is cyclic and can ramify only over the unique prime of $V_n$ above $\mathfrak p$. At every other good place of residue characteristic different from $p$ the division morphism is étale. At $\bar{\mathfrak p}$ its kernel is étale on the good model. At an old place the potentially good inertia is killed over $V_n$: its CM scalar is of finite order prime to $p$ and detected on $E[\pi]$. Good reduction there gives the same unramified conclusion. Over $\mathfrak p$ the Lubin–Tate inertia already fills $\operatorname{Gal}(V_n/K)$. All $V_n$-units are local norms away from this single possible place. Global reciprocity then gives the local norm at the last place, and the Hasse norm theorem gives the first solution in (1). Since $N(\gamma_n)=u_n$ is a unit, the ideal of $\gamma_n$ has exponent sum zero on each orbit of primes of $X_n$. This gives the second solution in (1) by summing integer differences around each cycle.

For precision we prove the norm-ideal cup formula directly for the coefficient pair $D_n,\mu_N$; the proof works without adjoining $\mu_N$. Write $V=V_n$, $X=X_n$, $\sigma=\sigma_n$, $u=u_n$, $\gamma=\gamma_n$, $\mathfrak B=\mathfrak B_n$, and let $\chi:G_V\to D_n$ correspond to $X/V$ with $\chi(\sigma)=1$. In $H^2(G_{V,\Sigma},\mu_N)$ the cup satisfies
$$
               \chi\cup\kappa_N(u)=[N_{X/V}\mathfrak B]                 \tag{5}
$$
using the Kummer inclusion of $\operatorname{Pic}(\mathcal O_{V,\Sigma})/N$. This is the unit case of the ideal formula in McCallum–Sharifi with the cyclic character kept constant and the other input cyclotomic. [McCallum–Sharifi, Theorem 2.4 and §6](https://www.math.ucla.edu/~sharifi/pairing.pdf)

To check the coefficient and sign, take $w^N=u$ and write $i$ for the representative in $[0,N-1]$ of $\chi(g)$. Put $B_i=\prod_{0\le j<i}\sigma^j\gamma$, $B_0=1$, and $\theta=\prod_{j=0}^{N-1}(\sigma^j\gamma)^j$. One has $\sigma\theta/\theta=\gamma^N/u$ and
$$
                 (\theta)=(N_{X/V}\mathfrak B)\mathcal O_X\,
                                  \mathfrak B^{-N}.
$$
With the inhomogeneous cochain differential, the differential of $g\mapsto w^i/B_i$ is $\kappa_N(u)\cup\chi$: the two carries both equal a power of $u$ and cancel. Work in the maximal extension unramified outside $\Sigma$, using fractional ideals away from $\Sigma$. Choose a generator $a$ of the extended $\mathfrak B$, which exists by the principal ideal theorem after an unramified extension of $X$. The cochain $b(g)=(w^i/B_i)/(ga/a)$ consists of $\Sigma$-units, and
$$
                    b(g)^N=g v/v,\qquad v=(\theta a^N)^{-1}.
$$
The ideal of $v$ is the extension of $(N_{X/V}\mathfrak B)^{-1}$. Under the Kummer boundary for $\Sigma$-units the cocycle $g v/v$ therefore gives the negative of the displayed class on the right of (5). The boundary is also the differential of $b$, giving $\kappa_N(u)\cup\chi$. Graded commutativity gives the sign in (5). This proves independence in the $\Sigma$-ideal class group as well. Reduction to ordinary ideal classes in the tame $\omega$ component loses nothing: each removed prime has decomposition group on which $\omega$ is nontrivial, by the ordinary and old local conditions above.

Pair $\partial_{R,n}(y)$ with the generator $\eta_n$ of the perfect compact-support dual. The projection formula for (4) gives the invariant over $V_n$ of $\operatorname{res}r_n\cup\operatorname{res}y\cup\kappa_N(u_n)$ after cancelling the coefficient bases. Interchange the two characters of degree one and use (5). Global ideal-class duality now evaluates the unramified character $\operatorname{res}y$ on $\mathfrak d_{R,n}$; the overall sign depends only on the Artin and compact-pairing conventions. There is no multiplicative field degree in this projection formula. This proves (2). For several fixed rational points the cup class in (5) is additive in the point with the same $u_n$, because the Kummer character is additive. In particular the construction evaluates linear combinations of the two original points with their original coefficients.

## The first augmentation quotient at the tame level

Let $n=1$, $V=V_1$, $X=X_1$, $S=\langle\sigma\rangle$, $A_L=\mathrm{Cl}(L)[p^\infty]$, and $I=(\sigma-1)$. Set $B=N_{X/V}A_X\subset A_V$. The tame complement $\Delta$ acts on each group, with the canonical action on $I/I^2$ given by $\omega$ modulo $p$. Then there is an isomorphism of $\mathbf F_p$-spaces
$$
        (IA_X/I^2A_X)^{\omega^2}
                 \simeq (B/p A_V)^{\omega}/
                         \langle e_{\omega}[\mathfrak d_{R,1}]\rangle .
                                                                          \tag{6}
$$
The line in the denominator may be zero. Here the bracket is evaluated in $B/pA_V$ by taking the $p$-primary component. The choice of $\sigma$ identifies the one-dimensional character accounting for the shift.

Indeed the ambiguous class number formula and the fact that all units are norms give $|A_X^S|=|A_V|\,e(X_{\mathfrak P}/V_{\mathfrak p})/p$. Global class field theory gives $[A_V:B]=[X\cap H_V:V]=p/e(X_{\mathfrak P}/V_{\mathfrak p})$, where $H_V$ is the Hilbert class field; this uses the single possible ramified prime and allows it to be unramified. Since a finite cyclic module has equally many invariants and coinvariants, $N:A_X/IA_X\longrightarrow B$ is an isomorphism. Multiplication by $\sigma-1$ identifies $A_X/(IA_X+A_X^S)$ with $IA_X/I^2A_X$. Modulo $I^2$, changing $\sigma$ to $\sigma^d$ multiplies this map by $d$. This quotient is killed by $p$.

It remains to compute $N A_X^S$ in the $\omega$ component. Strongly ambiguous ideals are generated by extended ideals and the products of the primes over a ramified prime. The latter product over the sole possible ramified prime is $\Delta$-invariant. Thus their norms contribute exactly $(p A_V)^\omega$. For a general ambiguous ideal class, write $(1-\sigma)\mathfrak B=(\gamma)$ in additive ideal notation. The map to $u=N\gamma$ gives the quotient of ambiguous by strongly ambiguous classes as $\mathcal O_V^\times/N\mathcal O_X^\times$. It is surjective by the global norm and ideal arguments above; its kernel is exactly the strongly ambiguous subgroup by Hilbert 90. Under $g\in\Delta$, the exponent $1-\sigma$ acquires the unit factor $\alpha_1(g)^{-1}$ when moved past $g$. Thus the $\omega$ component on ideals maps to the $\omega^2$ component of units. Explicitly the unit attached to $g\mathfrak B$ is $g(u)^{\alpha_1(g)^{-1}}$ in the exponent-$p$ quotient. The $\omega^2$ part of $\mathcal O_V^\times/p$ is generated by $e_{\omega^2}u_1$. Its corresponding ambiguous ideal has norm $e_\omega[\mathfrak d_{R,1}]$ modulo the strongly ambiguous norms. This proves (6).

The formula removes the affine class group from the first graded piece in this character and identifies the finite-depth obstruction against a primitive dual basis. Bounding the remaining $\omega$-component or controlling these norm ideals as the study prime varies still requires an arithmetic input. Neither (2) nor (6) gives such a bound for infinitely many primes.


## 补证：普通塔完整augmentation商与惯性位两个循环norm理想

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-full-augmentation-quotient-on-the-ordinary-tower-and-the-two-norm-ideals-at-inert-primes.md)。以下保留全部证明正文。

# The full augmentation quotient on the ordinary tower and the two norm ideals at inert primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and $R=(-6,3)$. We use the notation and the ordinary Robert units $u_n$ of [the norm-ideal calculation](../notes/2026-12-09-an-elliptic-unit-and-one-norm-ideal-for-the-ordinary-adjoint-obstruction-at-every-depth.md). Write $A_F=\mathrm{Cl}(F)[p^\infty]$, $N=p^n$, and use additive notation for ideal classes. All study primes are sufficiently large. The compact-support cohomology uses the places over $2,3,5,p$ and infinity.

## An ordinary integral normal basis

Suppose first that $p$ splits completely in $K(E[2])$. Choose $\pi\mid p$, set $V_n=K(E[\pi^n])$, $X_n=V_n(\pi^{-n}R)$, and let $\Delta$ be the tame factor in $\operatorname{Gal}(V_n/K)$. Put $\Gamma_n=\operatorname{Gal}(V_n/V_1)$, write $\alpha_n$ for the action on $E[\pi^n]$, and write $\omega$ for its tame Teichmüller character. Let $e_\theta$ denote a tame integral idempotent, and $U_n=\mathbf Z_p\otimes\mathcal O_{V_n}^{\times}$. Then
$$
           e_{\omega^2}A_{V_n}=0,\qquad
        e_{\omega^2}U_n=\mathbf Z_p[\Gamma_n]\cdot e_{\omega^2}u_n
                   \simeq\mathbf Z_p[\Gamma_n].                         \tag{1}
$$
The first layer follows from the two adjoint Selmer calculations and the Gras theorem as in the norm-ideal calculation. For $V_n/V_1$, the sole ramified prime above $\pi$ is totally ramified. All units are global norms of elements, because the norm has only one possible local obstruction and the extension is cyclic. The ambiguous class number formula gives $|A_{V_n}^{\Gamma_n}|=|A_{V_1}|$. The ideal norm is onto since the intersection with the Hilbert class field is trivial. The invariants and coinvariants of a finite cyclic module have the same order. Thus the norm identifies the coinvariants with $A_{V_1}$, and Nakayama gives the vanishing in (1).

To control the kernel of the unit norm on coinvariants, let $g$ generate $\Gamma_n$. A norm-one unit is $g b/b$ by Hilbert 90. Its fractional ideal $(b)$ is invariant. An invariant ideal is an extended ideal times a power of the unique ramified prime. After applying $e_{\omega^2}$ the latter prime disappears and the ideal downstairs is principal in the $p$-completed ideal sequence since $e_{\omega^2}A_{V_1}=0$. Therefore $e_{\omega^2}H^1(\Gamma_n,U_n)=0$. Equivalently the norm of $e_{\omega^2}U_n$ is injective on its coinvariants. This argument with completed ideals follows also by tensoring the exact unit, principal-ideal and ideal sequences with the flat module $\mathbf Z_p$ before projecting. Its image contains the generator $e_{\omega^2}u_1$, by the actual norm relation. Nakayama over $\mathbf Z_p[\Gamma_n]$ gives cyclicity. The rational character of $U_n$ is the regular representation of $\Delta\times\Gamma_n$ minus the trivial representation, by Dirichlet's theorem. Thus this cyclic quotient has full $\mathbf Z_p$-rank $|\Gamma_n|$, giving the indicated isomorphism. The norm maps in these bases are the natural group-ring projections.

## One orbit of ordinary ideal classes

Let $I_n=(\sigma_n-1)$ for the translation subgroup of $X_n/V_n$, with $\sigma_n$ of coordinate one under the Kummer character of $R$. Define $B_n=N_{X_n/V_n}A_{X_n}$ and write $d_n=e_{\omega}[\mathfrak d_{R,n}]$ using equation (1) of the norm-ideal calculation. Its class belongs to $e_\omega(B_n/N A_{V_n})$. The entire corresponding component of the first augmentation quotient has the following presentation as a module for the diagonal complement in the affine group:
$$
 e_{\omega^2}\frac{I_n A_{X_n}}{I_n^2 A_{X_n}}
 \simeq
 \left(\frac{e_\omega(B_n/N A_{V_n})}
                {(\mathbf Z/N)[\Gamma_n]\,d_n}\right)
                    \otimes_{\mathbf Z/N}(\mathbf Z/N)(\alpha_n).
                                                                         \tag{2}
$$
Here $N A_{V_n}$ means scalar multiplication. The numerator uses the ideal norm from $X_n$, which may have proper image.

Indeed $N_{X_n/V_n}$ identifies $A_{X_n}/I_n A_{X_n}$ with $B_n$. To see this at arbitrary $n$, let $e$ be the ramification index of the unique possibly ramified base place. All units are global norms of elements as above. The ambiguous class number formula gives $|A_{X_n}^{\langle\sigma_n\rangle}|=|A_{V_n}|e/N$. The index of the ideal norm image is $N/e$, by the Hilbert class field, since the maximal unramified subextension has that degree. Comparison of sizes proves the assertion. Multiplication by $\sigma_n-1$ identifies the next augmentation quotient with $B_n/N_{X_n/V_n}(A_{X_n}^{\langle\sigma_n\rangle})$. The source of this identification must be twisted by $\alpha_n$ because $\sigma_n^a-1\equiv a(\sigma_n-1)\bmod I_n^2$. The quotient is killed by $N$.

In $e_\omega$, the norms of strongly ambiguous classes contribute precisely $e_\omega N A_{V_n}$. The additional invariant product of primes over the sole possibly ramified prime is fixed by $\Delta$. The quotient of ambiguous classes by the strongly ambiguous subgroup is identified with the quotient of $V_n$-units by norms of $X_n$-units: to $(\gamma)=\mathfrak B^{1-\sigma_n}$ attach $N_{X_n/V_n}\gamma$. The independence, surjectivity and Hilbert 90 kernel are as in the tame-layer proof. Moving $1-\sigma_n$ past $g\in\operatorname{Gal}(V_n/K)$ gives the unit factor $\alpha_n(g)^{-1}$ in the exponent-$N$ quotient. Thus the full $e_\omega$ contribution of these norms is obtained from $e_{\omega^2}U_n$. By (1) it is exactly the $\Gamma_n$ orbit in (2), with generator computed by the actual norm equation for $u_n$. There is no semisimple projection in the wild variable.

The classes $d_n$ give one element of $e_\omega\varprojlim_n A_{V_n}$, with the ideal norm transition maps. Indeed their $\Sigma$-classes modulo $p^n$ are the cups $r_n\cup\kappa_N(u_n)$. Corestriction, reduction and the two compatibilities give $N_{V_{n+1}/V_n}d_{n+1}\equiv d_n\bmod p^n$. In the tame $\omega$ component the $\Sigma$- and ordinary class groups coincide, because all the removed primes have decomposition groups on which $\omega$ is nontrivial. For finite $p$-groups $A_n$ the natural map $\varprojlim A_n\to\varprojlim (A_n/p^n A_n)$ is an isomorphism: at each fixed layer take a trace from a layer of index larger than its exponent to obtain the unique coordinate. The same reasoning with the cup gives a $\mathbf Z_p$-linear map from the norm-coherent $e_{\omega^2}$ units to the norm-coherent $e_\omega$ classes, satisfying $d_R(gu)=\alpha(g)g\,d_R(u)$. In particular (2) uses specializations of one integral cyclic orbit.

## Two cyclic norm equations for the original inert obstruction

Let now $p>5$ be inert in $K$. Write $\mathcal O=\mathbf Z_p[\delta]$, $S_n=\mathcal O/p^n$, and $V_n=K(E[p^n])$. A chosen CM basis identifies the Kummer character of the fixed point on $G_{V_n}$ with the surjective homomorphism
$$
      r_n=\chi_{1,n}+\delta\chi_{2,n}:G_{V_n}\longrightarrow S_n,
                   \qquad \chi_{i,n}:G_{V_n}\to\mathbf Z/N .
$$
Let $X_{i,n}$ be the fixed field of $\ker\chi_{i,n}$ over $V_n$. These are two specific cyclic subfields of the simultaneous torsion and division-point field. Each has degree $N$. No claim of normality of either field over $K$ is required. Put $Z_n=S_n(\alpha_n^2)$ and $Z_n'=\mu_N\otimes S_n(\alpha_n^{-2})$, using the given embedding of the CM Tate character. The original [adjoint calculation](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md) gives $H^1(K,Z_n')\simeq S_n$ and $H_c^2(K,Z_n)\simeq S_n$. It also kills the entire tame $\alpha_1^2$ component of $A_{V_1}\otimes\mathcal O$ by equivariant unramified descent. Here and below a tame character in an integral idempotent denotes its Teichmüller lift.

There is a sequence of actual norm-compatible Robert units $v_n\in\mathcal O_{V_n}^{\times}$ for which
$$
       \operatorname{cor}_{V_n/K}
        \big(\kappa_N(v_n)\otimes 1_{\alpha_n^{-2}}\big)
              \quad\text{generates } H^1(K,Z_n') .                     \tag{3}
$$
For detail, at the first layer the group is $\Delta=\mathbf F_{p^2}^\times$. Its order is prime to $p$, and the unit representation over $\mathcal O$ has a rank-one free part on the $\alpha_1^2$ component by Dirichlet's theorem. Although $V_1$ contains $\mu_p$, its character there is $\alpha_1^{p+1}$, different from $\alpha_1^2$ for $p>3$. The tame Gras theorem therefore supplies an actual normed Robert value with nonzero projection on this line modulo $p$. In applying the theorem over $\mathbf Z_p$, use the irreducible character belonging to the Frobenius orbit of $\alpha_1^2$: vanishing of its class group follows by scalar conjugation from the adjoint result. Extend scalars and take the stated component afterwards.

As before a contributing ray modulus $\mathfrak m$ must contain $(p)$ and an old prime, because the character has the indicated nontrivial inertia at both. Fix the smoothing ideal and replace $\mathfrak m$ by $\mathfrak m(p)^{n-1}$. The $p$-Sylow subextension of $V_n/K$ has degree $p^{2(n-1)}$ and conductor dividing $(p)^n$ by Lubin–Tate theory and the prime-to-$p$ old inertia. This yields $V_n=V_1 L_{n-1}$ with $L_{n-1}$ contained in the thickened ray field. Its tame intersection remains the one at $\mathfrak m$ since thickening adds only a $p$-extension. Norming through these intersections gives $N_{V_{n+1}/V_n}v_{n+1}=v_n$ by the repeated-prime Robert relation. The mod-$p$ reduction of (3) is consequently the bottom trace, which on restriction is the nonzero $\alpha_1^2$-projection times $p^2-1$. A nonzero residual coordinate in this free rank-one cohomology proves (3) at full precision.

For each $i$ choose $\sigma_{i,n}$ with $\chi_{i,n}(\sigma_{i,n})=1$, and solve
$$
    N_{X_{i,n}/V_n}\gamma_{i,n}=v_n,\qquad
       (\gamma_{i,n})=\mathfrak B_{i,n}^{\,1-\sigma_{i,n}},\qquad
       D_{i,n}=N_{X_{i,n}/V_n}\mathfrak B_{i,n}.
$$
Both norm equations are solvable. The inert study prime has full Lubin–Tate inertia on $V_n$ and hence only one prime above it; after adjoining $V_n$, good reduction outside $p$ or potential good reduction with trivialized old inertia gives unramified Kummer fields away from $p$. A global unit of $V_n$ is a norm in each of these cyclic extensions by local and global reciprocity. The ideal equation follows as before.

For any strict $y\in H_c^1(K,T/p^n)$ the actual adjoint obstruction vanishes precisely when
$$
  (\operatorname{res}_{V_n}y)(\operatorname{Art}D_{1,n})
         +\delta\,(\operatorname{res}_{V_n}y)(\operatorname{Art}D_{2,n})
                     =0\quad\text{in }S_n .                             \tag{4}
$$
Indeed the two constant-character cups with $\kappa_N(v_n)$ are the corresponding ideal classes in $\operatorname{Pic}(\mathcal O_{V_n,\Sigma})/N$. Their indicated combination is $r_n\cup\kappa_N(v_n)$ with its original CM basis. Projection formula and global duality pair this with $\operatorname{res}y$ as in the ordinary proof. To detect the full $S_n$ coordinate one uses the $\mathcal O$-linear pairing, or tests the trace pairing against every $\mathcal O$ multiple of the generator (3). Unramifiedness of $\mathcal O$ makes its trace pairing unimodular. The coordinate in (4) has the same truncated valuation as the obstruction. This calculation uses two cyclic Hasse norm theorems. It requires no Hasse norm assertion for the full noncyclic extension. Neither the elliptic-unit generator nor the ideals in (2) and (4) have supplied the remaining upper bound as $p$ varies.
