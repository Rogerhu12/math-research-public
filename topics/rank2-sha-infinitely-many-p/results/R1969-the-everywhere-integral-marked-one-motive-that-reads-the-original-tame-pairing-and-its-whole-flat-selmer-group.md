# R1969 — The everywhere integral marked 1-motive that reads the original tame pairing and its whole flat Selmer group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-everywhere-integral-marked-one-motive-that-reads-the-original-tame-pairing-and-its-whole-flat-selmer-group.md)。以下保留全部证明正文。

# The everywhere integral marked 1-motive that reads the original tame pairing and its whole flat Selmer group

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $E:y^2=x^3+225$. In the notation of [the fixed semiabelian lift of the six branch divisors](../notes/2026-12-11-the-fixed-semiabelian-lift-of-the-six-branch-divisors-and-its-symmetric-kummer-pairing-for-the-original-tame-coefficient.md), $G$ is the extension of $E$ by the split $K$-torus $T$ dual to $[L\to E]$, and $\tilde u:L\to G$ is the lift specified by the function $U$. We use additive notation in rationalized groups, including $K^\times\otimes\mathbf Q$. The maps between lattices below are allowed one fixed common denominator.

There is a unique everywhere locally compact lift $u_{\rm int}:L_{\mathbf Q}\to G(K)_{\mathbf Q}$ of the original $u$. The ten-dimensional realization of
$$
 \mathcal N_{\rm int}=[L\longrightarrow G]_{\rm int}
$$
has the following two properties. At every original admissible auxiliary prime $\ell$, for each sufficiently large study prime $p\mid\ell-1$ with $p\nmid\#E(\mathbf F_\ell)$, the original tame value is exactly
$$
 j_\ell=2 H_{{\rm int},\ell}(P_2,\delta P_1)\pmod p .\tag{1}
$$
Here $P_1=(-6,3)$, $P_2=(6,21)$, and $H_{{\rm int},\ell}$ evaluates the reduction of this fixed lift by the original finite-field Kummer map. There is also one fixed finite Galois extension $F/\mathbf Q$ such that for all sufficiently large $p$,
$$
 H^1_{\rm fppf}(\mathcal O_F,\mathcal N_{\rm int}[p^\infty])^{\operatorname{Gal}(F/\mathbf Q)}
 \ \simeq\ \Sha(E/\mathbf Q)[p^\infty].\tag{2}
$$
The isomorphism includes the entire discrete group. Neither (1) nor (2) assumes its finiteness.

**The compact lift.** Over a finite completion $K_v$ there is a canonical component map
$$
 \nu_v:G(K_v)\longrightarrow X_*(T)\otimes\mathbf Q
$$
extending valuations on the torus and with kernel the maximal compact subgroup. One can first pass to a finite local extension over which $E$ has good reduction. The extension by the split torus extends there by the Poincaré bundle and the integral points parametrizing the extension. The quotient of the generic points by integral points is identified with the torus valuations. Indeed the map from integral points onto the abelian integral points is surjective since the split torus over the valuation ring has trivial first flat cohomology. This component map scales by the ramification index on further extension, so division by that index defines $\nu_v$ over $K_v$. The inverse image of the integral points is compact and every compact subgroup maps trivially into the discrete valuation lattice, giving the asserted kernel and naturality. Only finitely many $\nu_v(\tilde u(x))$ are nonzero on a basis of $L$.

The class number of $K$ is one. Choose $\pi_v$ of divisor $v$ and subtract from $\tilde u(x)$ the element $\sum_v\pi_v\otimes \nu_v(\tilde u(x))$ of $T(K)_{\mathbf Q}$. This gives $u_{\rm int}$. Two such lifts differ by a map into $(\mathcal O_K^\times\otimes\mathbf Q)^4=0$. In particular the lift commutes with the $D_G$ and $D$ of the preceding source, by uniqueness after applying $D_G$ to the images and $D$ to the arguments. It also descends under conjugation: conjugation exchanges the two marked triples and takes $U$ to $U^{-1}$. It preserves $L$, $G$, and the original $u$ with these descent actions. Clearing a single fixed integer and taking a conjugation-stable finite-index lattice gives an actual 1-motive over $\mathbf Q$. We use its $p$-divisible group at primes away from this integer. Every map in (1) and (2) is insensitive to this change through the resulting $p$-adic isomorphism.

For $m=p^a\mid\ell-1$ use the finite-field isomorphism $T(\mathbf F_\ell)/m\simeq G(\mathbf F_\ell)/m$ and the original index map on each torus coordinate. It gives a bilinear matrix $H_{{\rm int},\ell}$ at every such depth by evaluating $u_{\rm int}$. The matrix is symmetric. Here is a proof including bad places that may enter in the construction of the lift. Evaluation under $x,y$ places the lift in the Poincaré fiber over $u(x),u(y)$ with the elliptic curve identified with its dual by its polarization, consistently with the marked extension convention. The Poincaré biextension is symmetric under interchange of its two elliptic factors. There is a unique rationalized element of each of these fibers which is integral at all finite places: existence follows by the same valuation correction, uniqueness by the finite global unit group. Integrality in the fiber of the extension is preserved by switching the factors. At good reduction this follows from the symmetry over the valuation ring of the Poincaré biextension of the abelian scheme. At any remaining place base change to potential good reduction, or take multiples into both identity components and use the unique Poincaré extension there; the compact condition descends. Thus the switched everywhere integral trivialization equals the original one. To see the resulting equality of local Kummer values take multiples by $d=\#E(\mathbf F_\ell)$, use bilinearity of the biextension to compare the $(d,d)$-multiple in the doubly trivialized fiber, and invert $d$ modulo $m$. Equivalently the supplementary valuation matrices subtracted from the symmetric marked pairing are symmetric: the ratio of the marked rigidified Poincaré fiber and its transpose has zero Kummer index by the Weil reciprocity computation (4) of the preceding source, and one may use the everywhere integral symmetric trivialization directly. This argument retains symmetry for $H_{\rm int}$ as an actual finite-field evaluation. The CM relation is $D^\top H_{\rm int}+H_{\rm int}D=0$, by functoriality and the action $-D^\top$ on the torus.

**All valuations of the fixed correction.** Write $b(x,y)=\sum_i s_i x_i y_i$ as before, and let $C_U$ be the product of the six leading units in parameters with differential equal to the invariant differential. The possible correction in the contraction formula for $2304j_\ell$ is the index of the fixed element
$$
 \Xi_{\rm int}=\operatorname{contr}_{b^{-1}}(\tilde u-u_{\rm int})-C_U
       \quad\text{in }K^\times\otimes\mathbf Q .\tag{3}
$$
The contraction pairs the torus argument of each difference with the other lattice argument, then takes its trace with $b^{-1}$. We compute every valuation, including when distinct marks meet in a special fiber.

Work at a good place $v$ of residual characteristic prime to $30$. On the smooth proper elliptic model write $I_{ij}=(\overline P_i\cdot\overline P_j)_v$ for $i\ne j$. At $P_i$ let $t_i$ be a local equation of its section with invariant differential as the leading differential, let $u_i=(U/t_i^{s_i})(P_i)$, and let $\gamma$ be the multiplicity of the special fiber in the divisor of $U$. Then
$$
 v(u_i)=\gamma+\sum_{j\ne i}s_j I_{ij}.
$$
For the component of the lift in the preceding source the full six-by-six matrix inducing its valuations on the degree-zero arguments is
$$
 V_{ii}=s_i v(u_i),\qquad V_{ij}=-I_{ij}\quad(i\ne j).
$$
Indeed extend $\mathcal O(-\sum_jx_j P_j)$ by the horizontal Cartier divisors. At $P_i$ the prescribed vector $(U^{s_i})^{x_i}$ relative to the integral divisor frame has valuation $s_i x_i v(u_i)-\sum_{j\ne i}x_j I_{ij}$. The normalization of the degree-zero line along the zero section is a common scalar on all six fibers and vanishes on the second degree-zero argument. This fiber evaluation is the torus component of $G$: each degree-zero combination of fibers is the Poincaré evaluation on the elliptic scheme, which defines the integral lift of the corresponding torus extension even when the marked sections intersect after reduction.

On the six-space let $S_0=\operatorname{diag}(s_i)$. Then $Vs=\gamma{\bf1}$, so $S_0V$ carries $s$ to $\gamma s$. It is self-adjoint for $S_0$. It therefore has the same scalar $\gamma$ on the quotient dual to the line spanned by $s$, and preserves $s^\perp=\{\sum x_i=0\}$ for this form. On the full space its trace is $\sum v(u_i)=v(C_U)$. Restricting to $s^\perp/\mathbf Qs=L_{\mathbf Q}$ gives
$$
 v(\Xi_{\rm int})= -2\gamma. \tag{4}
$$

For completeness $\gamma$ itself vanishes at all these places by the exact choice of $U$ in the original curve. Put $e(X)=(\overline X\cdot\overline O)_v=v(d_X)$, where $d_X$ is the square root of the denominator ideal of the affine $x(X)$, generated as in the original source. The equality follows from the leading double pole of $x$ on the minimal good model. Take the three indices $\alpha=1,\delta,-1-\delta$; their norms are $1,3,4$. Since each is étale here and its leading coefficient at $O$ is $\alpha$, a unit, the section-divisor calculation for the original $F_\alpha$ gives
$$
 v(F_\alpha(A))=e(\alpha A)-N\alpha\, e(A).
$$
Indeed its divisor on the abelian scheme is $[\alpha]^*(O)-N\alpha (O)$ with zero vertical multiplicity, the latter determined from the unit leading term at $O$. This proves the formula even when $\alpha A$ approaches $O$. The chord $l$ has leading term $-t^{-3}$ at $O$. Its divisor has the three plus points minus $3O$ on the generic fiber, so the vertical multiplicity of $l$ is $-\sum_\alpha e(\alpha A)$, with the conjugate formula for $\bar l$. Now $U=c\,l/\bar l$, where
$$
 c=\prod_\alpha {F_\alpha(A)\over F_{\bar\alpha}(\bar A)}(d_-/d_+)^{-8},
 \qquad v(d_+)=e(A),\quad v(d_-)=e(\bar A).
$$
The sum of the three norms is eight. Substitution shows that the two chord multiplicities cancel $v(c)$, giving $\gamma=0$ without any disjoint-specialization hypothesis.

The two remaining arguments of (3) transform as follows under the nontrivial $c_K\in\operatorname{Gal}(K/\mathbf Q)$. Both lifts are equivariant, and $b$ changes sign under the interchange of the marked triples. Thus the multiplicative contraction is taken to its inverse. The six leading units of $U$ are taken to the six inverses, since $c_K(U)=U^{-1}$ and the invariant differential is rational. Hence $c_K(\Xi_{\rm int})=-\Xi_{\rm int}$ in the rational tensor. Each of the primes outside the good calculation, over $2,3,5$, is fixed by $c_K$. Its valuation in (3) must be zero. An element of $K^\times\otimes\mathbf Q$ with zero valuation everywhere is zero since $\mathcal O_K^\times$ is finite. This proves the exact vanishing of (3), with no unspecified vertical factor. The preceding source's explicit matrix calculation applied to the symmetric CM form gives $\operatorname{tr}(b^{-1}H_{\rm int})=4608 H_{\rm int}(P_2,\delta P_1)$. Its formula (5) and (3) prove (1).

**The full flat Selmer group.** One possible fixed field is $F=K(E[5],E[7])$, Galois over $\mathbf Q$. The integral $j$-invariant gives potential good reduction at each finite place. At a given place use whichever of $5$ and $7$ differs from its residue characteristic. Over $F$ the finite inertia image on that Tate module lies in the first principal congruence subgroup, torsion-free for these odd primes. The Néron–Ogg–Shafarevich criterion gives good reduction everywhere. The abelian scheme over $\mathcal O_F$ will be denoted by $\mathscr E$. Its Poincaré extension by $T$ gives a semiabelian scheme $\mathscr G$ extending the chosen extension via the fixed dual points. A globally compact point becomes an integral point of this scheme by the construction of the component maps. Thus the lattice lifts give a 1-motive over $\mathcal O_F$ and each $\mathcal N_{\rm int}[p^a]$ is finite flat. Exclude the primes dividing the fixed lattice denominators, $[F:\mathbf Q]$, and the class number of $F$.

Let $\mathscr D_p=\mathbf Q_p/\mathbf Z_p$. Flat Kummer cohomology, using $\operatorname{Br}(\mathcal O_F)=0$ for the totally imaginary field $F$, gives
$$
 H^2(\mathcal O_F,\mu_{p^\infty})=0,\qquad
 H^1(\mathcal O_F,\mu_{p^\infty})=\mathcal O_F^\times\otimes\mathscr D_p .
$$
At finite level the transition on $\operatorname{Pic}(\mathcal O_F)/p^n$ in the second cohomology is multiplication by $p$, so its limit is $\operatorname{Pic}(\mathcal O_F)\otimes\mathscr D_p=0$. At the chosen primes that quotient already vanishes at every level. In degree one the class-group term is its $p$-primary torsion, which vanishes by the same fixed exclusion. The invariants of the unit tensor under $\operatorname{Gal}(F/K)$ vanish. Indeed the norm maps units to $\mathcal O_K^\times$, whose tensor with the divisible group vanishes, and on invariants restriction after norm is the invertible integer $[F:K]$. The torus splits over $K$. The sequence of $p$-divisible groups for $T,\mathscr G,\mathscr E$ and exactness of invariants at the chosen primes yield
$$
 H^1(\mathcal O_F,\mathscr G[p^\infty])^{\operatorname{Gal}(F/K)}
   \simeq H^1(\mathcal O_F,\mathscr E[p^\infty])^{\operatorname{Gal}(F/K)} .
$$
Also $H^1(\mathcal O_F,L\otimes\mathscr D_p)=0$: the lattice is constant here and every everywhere unramified abelian $p$-extension is detected by the excluded class group. Apply the flat sequence for $\mathscr G[p^\infty],\mathcal N_{\rm int}[p^\infty],L\otimes\mathscr D_p$. Its connecting map on global $L\otimes\mathscr D_p$ is the ordinary Kummer map of the lifted lattice up to the fixed sign. Its projection to $\mathscr E$ has image exactly $E(K)\otimes\mathscr D_p$, since the marked lattice spans $E(K)_{\mathbf Q}$ and tensoring the finite-index image with $\mathscr D_p$ surjects onto the point tensor.

For clarity, $H^1(\mathcal O_F,\mathscr E[p^\infty])$ is the usual $p^\infty$-Selmer group over $F$. At finite level a torsor extending over the valuation ring has Kummer local condition since $H^1(\mathcal O_{F_w},\mathscr E)=0$ by smooth reduction, Lang's theorem and Hensel lifting. Conversely a global finite flat torsor on the generic fiber extending at all finite places glues over the Dedekind ring: it spreads out off finitely many places, and the finite flat coordinate algebras on the exceptional valuation rings determine the missing lattices in the generic algebra. The local torsor with its generic identification is unique for an extendable class, since a section of a finite flat torsor extends by properness; the group action and torsor identity glue as well. This gives the assertion at each finite level and hence after direct limit. Restriction and corestriction identify the $F/K$ invariants of the usual group with the group over $K$, since their degree is a $p$-adic unit and both operations preserve the local point conditions. Dividing by the image of the lattice gives precisely $\Sha(E/K)[p^\infty]$. Finally take invariants for $K/\mathbf Q$, again of order prime to $p$, and apply ordinary restriction and corestriction to the local and global Kummer sequences. This proves (2).

In fact the same comparison is exact before passage to the direct limit. Enlarge the fixed exceptions by the index of the marked image in the free Mordell–Weil lattice, the torsion order of $E(K)$, and $|\mathcal O_K^\times|$. For every $n\ge1$ one then has
$$
 H^1_{\rm fppf}(\mathcal O_F,\mathcal N_{\rm int}[p^n])^{\operatorname{Gal}(F/\mathbf Q)}
       \simeq \Sha(E/\mathbf Q)[p^n].
 \tag{5}
$$
Indeed $H^2(\mathcal O_F,\mu_{p^n})=0$ at these primes and $H^1(\mathcal O_F,\mu_{p^n})=\mathcal O_F^\times/p^n$. Its $F/K$ invariants are zero by the same unit norm, since the norm of any unit lies in the group of order six. The lattice is constant over $F$ because all six marks and their orderings in the two triples are defined over $K$. The $H^1$ of $L/p^n$ vanishes by unramified class field theory. The two exact sequences and usual local Kummer descent now give the ordinary $p^n$-Selmer group modulo $u(L)/p^n=E(K)/p^n$, followed by the same quadratic descent. These identifications are compatible both with inclusion and with multiplication by $p$.

**Complex value.** In the convention $L(V_pE,s)=L(E,s+1)$ the descended motive has
$$
 L(V_p\mathcal N_{\rm int}^{\vee}(1),s)
     =\zeta_K(s)^2\zeta_K(s+1)^2 L(E,s+1) .
$$
Here the dual and twist are taken on the representation. Both the lattice and the torus cocharacters are two copies of the induced rational trivial representation of $G_K$. These factors are exact also at the bad primes. To compute a local Euler factor take a Tate prime distinct from the residue characteristic. The points classifying the semiabelian extension are locally compact and their rational Tate Kummer classes vanish. The integral lifted points are compact too, so the second extension likewise splits locally in rational representations. This can be checked after the fixed finite extension giving good reduction, and descends in characteristic zero by averaging. The direct lower bound in [the global semiabelian lift, final section](../notes/2026-12-11-the-global-semiabelian-lift-of-the-original-robert-derivative-and-its-local-tate-boundary.md) proves the analytic order of $E$ is exactly two, with its root number and tail estimate specified. This order-two zero of $L(E,s+1)$ at zero and the two simple Dedekind poles give the finite nonzero value $\pi^2 L''(E,1)/1944$, using $\zeta_K(0)=-1/6$ and $\operatorname{Res}_{s=1}\zeta_K(s)=\pi/(3\sqrt3)$. These are factors of the ordinary finite-part $L$-function; the individual archimedean gamma factors of $\zeta_K(s)$ still have poles at zero.

Equations (1) and (2) put the original auxiliary Frobenius row and the entire usual group on a single fixed motive, with every torus normalization and finite local condition specified. They do not identify an integral global zeta element for this mixed motive with the original Robert class, and do not by themselves bound (2) as the study prime varies.

The integral Poincaré extension on identity components is the one in SGA 7 I, VIII, 7.1 and IX, 1.4.3. A modern geometric account is [Edixhoven–Lido, §6.7](https://doi.org/10.1017/S1474748021000244).
