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
