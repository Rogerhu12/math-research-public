# R2320 — Every centered rank-one isogeny test on the fixed elliptic square vanishes by a semiabelian norm identity

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-every-centered-rank-one-isogeny-test-on-the-fixed-elliptic-square-vanishes-by-a-semiabelian-norm-identity.md)。以下保留全部证明正文。

# Every centered rank-one isogeny test on the fixed elliptic square vanishes by a semiabelian norm identity

Use $k=\mathbf Q$, $E=389\mathrm a1$, its primitive point $P=(0,0)$, $O$ its origin, and the K3 quotient $X$ of [R2304](../notes/2026-12-12-every-usual-primary-class-is-the-sole-residue-of-a-degree-three-class-on-one-explicit-k3-double-plane.md). Fix a sufficiently large study prime $p>3$ as there, including $E(\mathbf Q_p)[p]=0$. Write $n=p^e$, $A=E_x\times E_y$, and $D_P=[P]-[O]$. For $\xi\in\Sha(E/k)[n]$, let $\beta\in\operatorname{Br}(E)[n]$ be its normalized Brauer class and let $z$ be a class produced in R2304 from any usual Selmer lift of $\xi$. Write $z_A$ for its field pullback to $A$. All cohomology classes of degree three at finite level have coefficients $\mu_n^{\otimes2}$. Put $K=k(E_x)$, and use $\beta(x)$ for its value at the generic point.

For any odd integer $a$ prime to $p$ put $c_a=(1-a)P/2\in E(k)$, $b_a(x)=ax+c_a$, and
$$
       M_{n,a}(x,y)=(x,b_a(x)+ny).
$$
Its translation-free part is an isogeny of degree $n^2$. Over $K$ let $f_a:E_y\to E$ be $y\mapsto b_a(x)+ny$ and choose $h_{n,a}\in K(E_y)^\times$ with
$$
                 \operatorname{div}_y h_{n,a}= f_a^*D_P-nD_P.       \tag{1}
$$
The divisor is principal over $K$ because its degree-zero class is $[n]^*P-nP=0$; translation does not change that pullback on $\operatorname{Pic}^0$. The choice is unique modulo $K^\times$.

We prove the following identities in the function field, up to the single simultaneous choice of sign in the residue convention:
$$
 \begin{split}
    w_{n,a}(\xi):=M_{n,a}^*z_A
      &=\pm\,\beta(x)\cup h_{n,a},\\
    w_{n,a}(\xi)&=w_{n,1}(\xi)=0.                                    \tag{2}
 \end{split}
$$
The cup uses the Kummer class of the actual function. The images in $H^3(k(A),\mathbf Q_p/\mathbf Z_p(2))$ all belong to the **same finite group** given by Saito and Sato for the fixed proper arithmetic model of $E^2$, including its proper generic-fiber condition. For each level (2) is a homomorphism of the usual $\Sha[n]$ and is independent of the choices of the Selmer lift and of the R2304 lift. A semiabelian group law in fact kills the field class at every finite level, even for an isolated class. At prime period it gives a genuine reduced-norm identity.

## Computation over the one-variable generic field

On $U^2$, $U=E-\{O,P\}$, the rotation average in R2304 gives an étale class with the indicated field value. It is antisymmetric under the geometric switch since switch conjugates the rotation to its inverse. The exact field residues on the four components are normalized $\pm\beta$ under the natural identifications: each comes from the one K3 divisor; the changes of variable are identity or $u\mapsto P-u$, which negates $\beta$. Indeed pullback on the Brauer quotient is negation and the constant is $\beta(P)=0$. The latter vanishing, as for all values at number-field points, follows from local solubility of $\xi$ and Brauer reciprocity.

Pass to the generic $x$. The étale class is now on the affine curve $U_K$ in the second variable. Its Hochschild–Serre edge in
$$
                  H^2(K,H^1(\overline U,\mu_n)(1))
$$
maps by the geometric puncture residue to $\pm\beta(x)\in H^2(K,\mu_n)$. Here the closed punctures are rational, the geometric residue of a degree-one class is the order modulo $n$, and compatibility of localization and Hochschild–Serre computes the field residue at that puncture. The sequence $0\to E[n]\to H^1(\overline U,\mu_n)\xrightarrow{\epsilon}\mathbf Z/n\to0$ and its signs are those of R2304.

Let $V=f_a^{-1}(U_K)$. The map on geometric $H^1$ induced by $f_a$ kills $E[n]$ since its action on the proper elliptic factor is multiplication by $n$. It therefore factors through $\epsilon$, and its value on $1$ is the geometric class of $h_{n,a}$, up to the common residue orientation. One can verify the full geometric Kummer class, including possible unramified additions, as follows. Over an algebraic closure choose $R$ with $nR=P$ and $g_R$ with $\operatorname{div}(g_R)=D_P-nD_R$, $D_R=[R]-[O]$. This gives a lift of the puncture generator on $U$. The divisor of $f_a^*g_R/h_{n,a}$ is $n(D_P-f_a^*D_R)$, and the divisor in parentheses is principal since $f_a^*R=nR=P$ in $\operatorname{Pic}^0$. The remaining constant is an $n$-th power over the algebraic closure. The Kummer class of $h_{n,a}$ on $V$ exists over $K$ itself, because its divisor on $V$ is divisible by $n$, as follows from the Kummer sequence or the degree-one Gersten sequence.

It follows by functoriality that the difference of the two classes in the first line of (2), on $V$, has zero edge in $H^2(K,H^1(\overline V,\mu_n)(1))$. For a smooth affine curve, geometric cohomology above degree one vanishes. Thus this difference is pulled back from $H^3(K,\mu_n^{\otimes2})$; the section $y=O$ of $V/K$ recovers it. For evaluating the function on that section in cohomology, use its actual étale Kummer class on $V$ (the function in (1) may have an order divisible by $n$ at $O$). Its specialization is the class of some $v\in K^\times$ modulo $n$. By the top-degree Hasse principle over the function field of the $k$-curve $E$,
$$
                          \beta(x)\cup v=0
                             \quad(v\in K^\times).                  \tag{3}
$$
Indeed $\beta$ is identically zero over every completion of $k$. This also proves independence of the choice in (1). We use the global-field function-field Hasse principle of Kato and Jannsen, as in [R2308](../notes/2026-12-12-minimal-simultaneous-removal-of-the-k3-residue-and-two-dimensional-coefficients-in-the-top-hasse-principle.md).

For $a=1$ the specialization of the original class on the diagonal is zero by antisymmetry. For general $a$ it is its specialization on the centered graph $(x,b_a(x))$. We verify that this graph also has zero field value. At every completion $k_v$, the original K3 field class is represented by proper $H^3(X_{k_v},\mu_n^{\otimes2})$. In fact the proper obstruction of [R2312](../notes/2026-12-12-the-integral-zero-cycle-obstruction-after-principalizing-the-k3-residue-and-its-exact-generic-division-cost.md) is $\pm\nu_*([Y_v]-[O])$ for a local point representing the Selmer lift. The proof of that coniveau identity applies over these fields verbatim and its cycle is zero modulo $n$: at $p$ the local point group modulo $n$ is cyclic, at the bad prime it is zero at the study primes, and at other nonarchimedean places use the good-reduction unramified norm argument of R2312. At infinity odd-primary cohomology contributes nothing.

Pull proper classes to $A$ using the quotient graph correspondence. After adjoining a half of $P$ and using it as origin in both factors, the rotation is $(x',y')\mapsto(-y',x')$. This change costs an extension of degree prime to $p$ (contained in the splitting extension of the four halves, with permutation group in $S_4$). The graph is now the homomorphism $(x',ax')$. For details about specialization of the proper class, its rotation-invariant pullback has no positive or negative arithmetic-filtration ambiguity from geometric degrees one and three, which have no rotation invariants. The degree-two coefficient splits into a divisor line and $\operatorname{Sym}^2 E[n]$. The former gives products of a constant Kummer class and a divisor class whose field image, also on the graph, is zero. The latter pulls back to zero on the centered graph: on the two degree-one factors it is the symmetric tensor with the geometric Koszul sign, and the graph cup on one copy of $E$ kills it. This is a statement on the relative degree-two summand as well: the origin projectors split the relative cohomology of $E$ into degrees zero, one and two, and a homomorphism graph takes the degree-two summand to degree two. Alternatively use simultaneous multiplication by a fixed scalar with distinct eigenvalues in geometric degrees zero through four at the sufficiently large study primes. Proper representatives with the same field value specialize identically at the generic point of the graph, by injectivity of unramified cohomology into the fraction field of its henselian discrete valuation ring. Thus the graph field value is everywhere locally zero over $k$ and is zero by the same top Hasse principle. This proves the first equality of (2). In particular every such class is zero in the function fields over every completion of $k$.

## The proper generic-fiber condition on the fixed square

We first establish this condition for $a=1$, putting $M=M_{n,1}$. In the preimage of the four boundary curves on $A$, the two vertical curves are $x=O,P$ and the other two are $x+ny=O,P$. Each is a smooth elliptic curve over $k$ and on it the map to the transverse original factor is $[\pm n]$ plus a rational translation. It therefore kills both the normalized field residue and the full étale residue on the component minus its intersection points. To see the second assertion, use the R2304 description of the étale residue edge as the image of the Selmer lift $y$ in the $H^1$ of the geometric open-curve coefficient; under pullback this part factors through the proper $E[n]$ and multiplication by $\pm n$ is zero. The remaining potential constant has zero field value: on the normalized Brauer class, multiplication by $\pm n$ kills the quotient and the evaluation at a rational translated point is zero. Constants inject into the Brauer group of the elliptic function field. Thus the pullback class extends across all the components after removing just the finite set $Z$ of pairwise intersections, by étale localization on the disjoint smooth components in $A-Z$.

The coniveau obstruction $d_2^{0,3}$ to a proper representative in $\mathrm{CH}_0(A)/n$ is now supported on $Z$. Write $x=P_i$, $x+ny=P_j$, with $P_i,P_j\in\{O,P\}$. The points of $Z$ thus have $ny=P_j-P_i$. The traces of the $y$-coordinates over each closed point can be computed exactly. On $E[n]$ the full linear group is transitive on points of any given exact order and each such orbit sums to zero by negation. On each of the two affine $n$-division fibers above $\pm P$ the Kummer action is transitive of size $n^2$ and their sums are $\pm nP$ (sum the torsion translates of a division point). Here the full residual linear image and primitivity of $P$ imply translation surjectivity over the $p$-power torsion field by the central-scalar restriction and Nakayama argument of R2312.

Each point is supported on $E$ at fixed first coordinate $P_i$. Under $\mathrm{CH}_0(E)\simeq\mathbf Z\oplus E(k)$ its degree-zero part is the computed trace, hence zero modulo $n$. All possible obstruction classes therefore lie in the span of $[O,O]$ and $[P,O]$ modulo $n$. The étale cycle map is injective on this span: push to the first $E$ and use the Kummer injection $\operatorname{Pic}(E)/n\hookrightarrow H^2(E,\mu_n)$. The resulting divisor cycle completely determines the original class in that span by the section $x\mapsto(x,O)$. The coniveau differential has zero étale cycle class, so it vanishes. We have shown that $w_{n,1}$ belongs to the field image of proper $H^3(A,\mu_n^{\otimes2})$.

In the notation of Saito and Sato, their finite group is
$$
  \mathcal U_p =
  \operatorname{im}\left[H^3(A,\mathbf Q_p/\mathbf Z_p(2))\to
                         H^3(k(A),\mathbf Q_p/\mathbf Z_p(2))\right]
   \cap H^3_{\mathrm{ur}}(k(A),\mathbf Q_p/\mathbf Z_p(2)),         \tag{4}
$$
with arithmetic unramifiedness at codimension-one points of a proper regular flat integral model, including the support conditions for their étale Tate twists at $p$. Such a model exists here: start with the regular semistable model of $E$, resolve the products of nodes in its square at the bad prime (the split strict local model is $xy=uv$, whose ordinary double singularity is resolved by blowing up the closed singular locus in characteristic different from two), and retain its smooth good fibers, in particular at $p$. Alternatively apply resolution of singularities in dimension three for excellent arithmetic schemes while keeping the regular locus. The arithmetic vertical conditions also hold: $\beta$ becomes zero already over the henselization of $k$ at any finite place. Indeed the smooth torsor has a point over the completion and hence over that henselization, by a smooth étale coordinate chart and Hensel approximation; normalization of the Brauer class then kills the constant. A henselian local ring at a vertical prime over that place receives the base henselization, so the displayed cup has zero henselian field restriction, stronger than the required boundary vanishing. At horizontal divisors we have the proper representative just proved. For this $A$ the square-free conductor, absence of CM and $p\ge5$ are exactly Fact 1.1(2) of Saito and Sato, giving finiteness of (4) by their Corollary 1.3. Their corollary includes the intersection with the proper generic-fiber image; the coniveau calculation above verifies it. See [S. Saito and K. Sato, *A p-adic regulator map and finiteness results for arithmetic schemes*, Documenta Mathematica, Extra Volume Suslin (2010), Fact 1.1, Theorem 1.2 and Corollary 1.3](https://www.lcv.ne.jp/~smaki/articles/arcyc.pdf).

The coefficient map from field $H^3(k(A),\mu_n^{\otimes2})$ to the discrete group in (4) is injective. Its kernel is the quotient of $H^2(k(A),\mathbf Q_p/\mathbf Z_p(2))$ by $n$. The latter group is divisible by the degree-two norm-residue theorem, which identifies it with $K_2^M(k(A))\otimes\mathbf Q_p/\mathbf Z_p$.

## The semiabelian identity kills the cup

We prove the vanishing intrinsically, including for nonzero $\xi$. For each $R\in E(k)$ and $b\in E(k(E_x))$ of the form $b=ax+c$ with $a$ prime to $p$ and $c\in E(k)$, write $h_{n,b,R}$ for any function with $y$-divisor
$$
                    (b+ny)^*D_R-nD_R,\qquad D_R=[R]-[O].
$$
Then
$$
                          \beta(x)\cup h_{n,b,R}=0.                 \tag{5}
$$
One can allow arbitrary $c$ in this identity since all its $\beta$ evaluations vanish over $k$. Centering the graph was used to compute the full field pullback of $z_A$ above.

We give the argument for $b=x$ first. Rigidify the degree-zero line bundle associated to $D_R$ at $O$ and take the corresponding semiabelian extension
$$
                 1\longrightarrow\mathbf G_m\longrightarrow G
                        \xrightarrow{\pi} E\longrightarrow0.
$$
This is the standard degree-zero line-bundle construction by the theorem of the square with a rigidification (dualing the line bundle switches the sign convention). Its underlying $\mathbf G_m$-torsor is the complement of the zero section in a line bundle. It has a rational fiber coordinate $t$ of torus weight one whose divisor on $G$ is $\pi^*D_R$, choosing the dual convention when needed. A local trivialization makes this description explicit: if a rational section has divisor $-D_R$, the ratio of the variable nonzero vector to that section has divisor $\pi^*D_R$.

Consider the field class
$$
                          \omega=\pi^*\beta\cup t
                            \quad\text{on }k(G).
$$
It is unramified at every divisor on $G$. The only possible residues are over $O$ and $R$, and these vanish by $\beta(O)=\beta(R)=0$. It has an étale representative on all of $G$. Indeed $\mathrm{CH}^2(G)=0$ by Chow localization and homotopy invariance for the total line bundle over the curve $E$. The Bloch–Ogus sequence in degree three used in R2312 now gives the representative, for finite coefficients exactly.

We use this elementary cohomological consequence of the semiabelian group structure:
$$
       (g,h\mapsto g+nh)^*\gamma=\operatorname{pr}_1^*\gamma
             \quad\text{on } G^2,\qquad
       \gamma\in H^3_{\mathrm{et}}(G,\mu_n^{\otimes2}).             \tag{6}
$$
For detail, consider the Leray spectral sequence for the first projection of $G^2$; its second geometric degree $j$ has coefficient $H^j(\overline G,\mathbf Z/n)$ with the indicated twists distributed as usual. This is a product family, and smooth base change identifies its higher direct images with the pullbacks from $\operatorname{Spec}k$. Multiplication by $l$ on the second factor acts by $l^j$ on this coefficient. In characteristic zero one can check this over $\mathbf C$: the complex points of a semiabelian variety have a contractible universal cover and fundamental lattice of finite rank, and multiplication acts by $l$ on that lattice. Comparison, invariance under algebraically closed extensions and exterior cohomology of a lattice give the stated formula with finite coefficients. In this case the lattice has rank three. Choose a positive integer $l$ of order greater than three modulo $p$. The four eigenvalues for $0\le j\le3$ have pairwise unit differences in $\mathbf Z/n$. Therefore the Leray filtration in total degree three splits into its four eigencomponents: the product of the distinct factors $(T-l^j)$ kills the filtered module since each factor kills the corresponding graded term, and the factors are comaximal. The map $1\times[n]$ preserves this splitting and acts by $n^j$, hence by zero for $j>0$, and by identity on $j=0$. The origin section of the projection identifies its $j=0$ summand with pullbacks from the first factor. Thus $1\times[n]$ has the same action as replacing the second factor by the origin. Apply this to the addition pullback of $\gamma$ to prove (6). This proof concerns actual total cohomology, including the arithmetic filtration.

Apply (6) to an étale representative of $\omega$. The Brauer class is primitive under addition on $E$: the difference of the pullback along addition and the two projection pullbacks is zero. In the algebraic Brauer quotient this follows by the additivity of $\operatorname{Pic}^0$ under pullback and the class of $\xi$ in $H^1(k,E)$. The remaining constant is zero by evaluation at $(O,O)$. In particular $\beta(x+ny)=\beta(x)$. Taking the difference of the two field restrictions in (6) consequently gives
$$
              0=\pi^*\beta(x)\cup
                         \frac{t(g+nh)}{t(g)t(h)^n}.
$$
The function in this ratio is invariant under both fiber tori, since their multiplicative coordinates act with characters $1$, $n$ on the numerator. It descends to $k(E_x\times E_y)$. Its divisor in $y$ is exactly $(x+ny)^*D_R-nD_R$, by the divisor of $t$ and the group projection; this identifies it with $h_{n,x,R}$ up to $K^\times$. The function field of $G^2$ is purely transcendental of degree two over $k(A)$. Field cohomology injects under this extension, for example by restriction to iterated Laurent series and the unramified specialization. Together with (3) this proves (5) for $b=x$. Pull it back by $x\mapsto ax+c$. Since $\beta(ax+c)=a\beta(x)$ and $a$ is a unit modulo $n$, we obtain (5) in full. In particular the class fitting (4) is always its zero element.

For $e=1$ and nonzero $\xi$, this is a genuine reduced-norm statement. The central division algebra of $\beta(x)$ over $K$ has degree $p$: its period is $p$ by normalization and injectivity to the function field, and a degree-$p$ constant extension splitting $\xi$ exists by period-index equality for locally soluble genus-one torsors. After passage to $K(E_y)$ its index is still $p$. Indeed a split algebra there would give a rational map from $E_y$ to the Severi–Brauer variety over $K$, which extends at the $K$-rational origin by properness and splits it over $K$. For a division algebra of square-free index the Merkurjev–Suslin reduced-norm theorem identifies the kernel of $f\mapsto[\beta(x)]\cup f$ in degree three with its reduced norms. Thus $h_{p,b,R}$ is a reduced norm over $k(A)$, even for a nonzero $\xi$. For $e>1$ equation (5) is the unconditional assertion at the indicated full thickness. We do not use a general higher-index reduced-norm conjecture. See [A. Merkurjev and A. Suslin, *K-cohomology of Severi–Brauer varieties and the norm residue homomorphism*, Math. USSR-Izv. 21 (1983), Theorem 12.2](https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=1657&wshow=paper).

There is also a transfer identity that makes the arithmetic norm kernel explicit before invoking the universal vanishing (5). The expression $W_n(\xi,R)=\beta(x)\cup h_{n,x,R}$ is bilinear in $\xi,R$. In the second argument, write $D_{R+S}-D_R-D_S=\operatorname{div}\phi$. The ratio of the three functions differs from $\phi(x+ny)/\phi(y)^n$ by an element of $K^\times$. Its cup is zero by (3) evaluated on $x$ and on $x+ny$, using $\beta(x+ny)=\beta(x)$. For a finite number field $L/k$ and $R'\in E(L)$, the pushforward of $D_{R'}$ differs from $D_{\mathrm{Tr}R'}$ by a principal divisor. Applying the same calculation to the norm of the function, then using projection formula, gives
$$
       W_n(\xi,\mathrm{Tr}_{L/k}R')=
                  \operatorname{cor}_{L(A)/k(A)}
                            W_n(\xi|_L,R').
$$
Thus it already vanishes on sums of point norms from fields splitting $\xi$. Equation (5) proves vanishing on all marks without requiring any claim about that subgroup of $E(k)$.

These computations kill every centered nonvertical slope with unit parameter, not just the diagonal fixed by factor exchange. The finite arithmetic group (4) does give an unconditional upper bound for proper unramified classes, but the present rank-one isogenies place the normalized residues in its zero element. Recovering primary finiteness by this method would require a different probe that survives the semiabelian group law.
