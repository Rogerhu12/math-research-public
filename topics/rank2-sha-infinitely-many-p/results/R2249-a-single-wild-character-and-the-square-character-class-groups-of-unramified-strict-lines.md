# R2249 — A single wild character and the square-character class groups of unramified strict lines

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-wild-character-and-the-square-character-class-groups-of-unramified-strict-lines.md)。以下保留全部证明正文。

# A single wild character and the square-character class groups of unramified strict lines

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Take a sufficiently large good split prime $p$ with $a_p(E)^2\not\equiv1\bmod p$. These primes include, outside a finite set, all primes splitting completely in $K(E[4])$. Indeed $a_p\equiv2\bmod4$ at these primes, and Hasse's bound rules out $a_p\equiv\pm1\bmod p$ for large $p$ unless $a_p=\pm1$. The extra residual condition in this note is on the square character.

Choose either rank-one CM lattice $T=\mathbf Z_p(\beta)$ and set $A=T^{\otimes2}$. Write $T_m,A_m$ for reductions modulo $N=p^m$, and $R=\mathbf Z/N$. Here $A_m$ denotes a coefficient line. Let $S$ contain the archimedean places and the places over $2,3,5,p$. Write
$$
 D_m=H^1_c(K,S,T_m),\qquad L=H^1_c(K,S,T),\qquad
 r=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
Use Tate-modified compact supports. The groups $D_m$ are the original strict one-slot groups and $L$ is free of odd rank $1+r$. For a primitive element $x\in D_m$ of order $N$ put $F=K(T_m)$ and let $M=M_x$ over $F$ be cut out by $x|_{G_F}$. We use “primitive” here for a class whose restricted character maps onto $T_m$. For classes of order $N$ this holds by injectivity of restriction to $F$. Then $M/F$ is cyclic of degree $N$, everywhere unramified and split at all places over $S$. Over $K$ its group is $C\rtimes H$ with $C\simeq T_m$ and $H=\operatorname{Gal}(F/K)\simeq R^\times$. A choice of cocycle, equivalently a choice of origin in the torsor, gives a complement $H$. Fix $\sigma$ generating $C$ and write $t=x(\sigma)\in T_m$.

Let $\mathrm{Cl}_S(M)$ be the ordinary ideal class group modulo classes of the primes over $S$. Form the following concrete group of class group characters:
$$
 Q_{x,m}=\left\{a\in\operatorname{Hom}(\mathrm{Cl}_S(M),A_m):
       ha=a\ (h\in H),\quad(\sigma-1)^2a=0\right\}.                 \tag{1}
$$
Conjugation on the source and the arithmetic action $\beta^2$ on the target are both included in $ha$. Thus the untwisted class group quotient used in (1) has square character for the full scalar group, including its wild part. Changing the chosen origin conjugates the groups. The double-difference condition is independent of the generator of $C$.

There is a compact alternating pairing $\kappa_m:D_m\times D_m\to H^2_c(K,S,A_m)\simeq R$. Put $x^\perp=\ker\kappa_m(x,-)$. There is an exact sequence, with no assertion of surjectivity on the right,
$$
 0\longrightarrow x^\perp/Rx\longrightarrow Q_{x,m}
       \xrightarrow{\;\lambda_x\;} \operatorname{Hom}(H,R).        \tag{2}
$$
The target on the right has order $p^{m-1}$. At the first layer it is zero. More precisely, if $d=\dim_{\mathbf F_p}D_1$ and $q(x)=\dim Q_{x,1}$, then **every** nonzero strict line satisfies
$$
 q(x)=
 \begin{cases}
 d-1,&x\in\operatorname{rad}\kappa_1,\\
 d-2,&x\notin\operatorname{rad}\kappa_1.
 \end{cases}                                                       \tag{3}
$$
All these characters are new over $F$: the scalar-equivariant $S$-split square-character class group characters of $F$ itself vanish. In particular if $q(x)=0$ for even one line then $\Sha(E/\mathbf Q)[p^\infty]=0$. The same conclusion holds if $q(x)\le1$ for all lines. In the latter criterion the different lines use different unramified extensions of the same single-slot degree-$p-1$ division field.

The squared-character adjoint input in the inert case and an integral marked Heisenberg quotient for the prescribed old strict line occur in [R1541](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md). Restriction to the division field of one fixed rational point, including its precise scalar kernel, occurs in [R1543](../notes/2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md). [R2128](../notes/2026-12-11-fully-equivariant-unramified-heisenberg-lifts-of-two-original-strict-cm-classes-at-every-finite-precision.md) allows additional tame primes and passes to the maximal abelian base. [R2139](../notes/2026-12-11-an-infinite-hilbert-class-field-tower-over-either-single-ordinary-division-field.md) proves infinitude of the usual tower over the first single-slot field if $r>0$. Formula (2) instead recognizes all affine square-character ordinary characters in one specified unramified cyclic extension, exactly at the first layer and up to one explicitly defined wild character at every depth. No auxiliary primes occur in (2).

## The one-dimensional compact obstruction

Put $A^*(1)=\mathbf Z_p(\chi_{\rm cyc}\beta^{-2})$. Its character is the ratio of the other CM line to $T$. Its induction to $\mathbf Q$ is the off-diagonal direct summand of the trace-zero adjoint representation of the newform of $E$. This follows by restricting to the two distinct CM characters over $K$ and observing that complex conjugation exchanges the two off-diagonal endomorphisms. It is an integral decomposition for $p>2$. The same holds after reduction. Weston's weight-two unobstructedness theorem gives $H^2(G_{\mathbf Q,S_\mathbf Q},\operatorname{ad} E[p])=0$ for all sufficiently large primes in the stated set. Here $S_\mathbf Q$ consists of $p,\infty$ and the fixed bad primes. Shapiro and the direct summand give
$$
                   H^2(G_{K,S},A^*(1)/p)=0 .
$$
Weston's proof uses the adjoint Selmer theorems of Diamond, Flach and Guo. The weight-two condition in his Theorem 5.5 is exactly the indicated congruence since the nebentypus is trivial. [Weston, §§2.2, 5.3, Theorem 5.5](https://arxiv.org/pdf/math/0212091), [Diamond–Flach–Guo](https://www.numdam.org/item/ASENS_2004_4_37_5_663_0/).

The residual ratio is globally nontrivial by the independent ordinary inertia characters at the two primes. Thus the ordinary $H^0$ of this ratio is zero and its ordinary $H^1$ has dimension one by global Euler characteristic over the imaginary quadratic field. The vanishing in degree two persists at every precision by the coefficient sequences and in the lattice by compactness. The integral $H^1$ is torsion-free, its reduction is the residual $H^1$, and its reductions give all the finite groups. By finite Poitou–Tate duality,
$$
         H^1_c(K,S,A_m)=0,\qquad H^2_c(K,S,A_m)\simeq R.
                                                                    \tag{4}
$$
The same assertions with $\mathbf Z_p$ coefficients follow by inverse limits. A compatible choice of basis for the rank-one dual group gives compatible choices in (4). Also $H^0(K_v,A_1)=0$ for every finite $v\in S$: the global degree-two vanishing for the ratio, localization, and $H^0(K,A_1)=0$ imply this by local duality. The local $H^0(K_v,T_1)$ vanish by nonanomalous ordinary reduction and the old inertia calculation. These vanishings identify degree-one compact cohomology with the usual strict kernels for both lines. In particular $L/p^mL$ injects into $D_m$, and a primitive integral strict class is primitive after restriction to every $F$. Indeed $H^1(H,T_m)=H^2(H,T_m)=0$ by the central tame scalar, and residual independence survives restriction to each $F$ by the same argument. The rank of $L$, the parity of $r$, and the comparison of $D_1$ with the usual finite Selmer group are the [original strict calculation](../notes/2026-12-11-a-single-fixed-ramification-tower-in-every-nilpotence-class-forced-by-excess-usual-selmer-rank.md) and [R2137](../notes/2026-12-11-an-infinite-completely-split-class-tower-already-over-the-first-division-field-at-every-large-exceptional-primary.md).

Use the extension with underlying coordinates $A_m\oplus T_m$ and action
$$
      g(z,v)=\big(gz+x(g)\otimes gv,\;gv\big).
                                                                    \tag{5}
$$
Write it as $H_x$. The compact connecting homomorphism for (5) is $\kappa_m(x,-)$. It is bilinear by cup product with the cocycle $x$ and naturality of the compact cup construction. To check alternation including the local primitives, the column $(x(g)^2/2,x(g))$ is a global cocycle in (5); products here and below are tensor products after choosing the same generator in both lines. If $x(g)=(g-1)b$ locally this column is the coboundary of $(-b^2/2,b)$. Thus the column is compactly strict. It lifts $x$ and gives $\kappa_m(x,x)=0$; polarization gives alternation on every pair. The construction commutes with coefficient reduction. By (4), every $y\in x^\perp$ admits a unique compact lift in (5). Project its restriction to $M$ onto $A_m$. The class is unramified outside $S$ and zero above $S$, so it is an actual homomorphism on $\mathrm{Cl}_S(M)$. It is invariant under the chosen complement, and satisfies
$$
       (\sigma-1)a=\pm\,t\otimes\operatorname{res}_{M/K} y.        \tag{6}
$$
This follows by transporting the projection in (5) by $\sigma$; we fix the generator and the uniform sign throughout the inverse construction. In particular it lies in (1). If $a=0$, (6) shows that $y$ is zero on $G_M$. Its restriction to $G_F$ therefore factors through $C$, hence is a scalar multiple of $x$ there and globally by injectivity. Conversely the displayed quadratic cocycle shows that $Rx$ maps to zero. This gives the injection in (2).

## Recognition of every affine character and the wild defect

For $a\in Q_{x,m}$, differentiate once by $\sigma$ and divide by $t$, with the sign of (6), obtaining $b\in\operatorname{Hom}(G_{M,S},T_m)$. This homomorphism is invariant under $\operatorname{Gal}(M/K)$. Indeed $C$-invariance follows from the double difference, and conjugation by $h\in H$ takes $\sigma$ to $\sigma^{\beta(h)}$. On $a$, which is $H$-invariant, the latter difference is $\beta(h)(\sigma-1)a$; the factor cancels with $ht=\beta(h)t$. The class $b$ admits an extension $y_F$ to $G_{F,S}$. To see the cyclic transgression explicitly, lift $\sigma$ to $s\in G_{F,S}$. The homomorphism $b$ kills $s^N$ because it is the difference of two evaluations of $a$ on $s^N$, and $s$ commutes with $s^N$. The coefficient over $F$ is constant. A $C$-invariant homomorphism on $G_{M,S}$ therefore extends by prescribing value zero on $s$; the conjugation relations hold by invariance, and the power relation holds by the just-proved vanishing. The possible extensions differ by exactly $R x|_{G_F}$. All are split at $S$ because $M/F$ splits there and $b$ is split.

The ambiguity is fixed pointwise under $H$ with the $T_m$-twisted action. Define $\lambda_x(a)$ by
$$
             h y_F-y_F=\lambda_x(a)(h)\,x|_{G_F}.
                                                                    \tag{7}
$$
Both sides restrict to zero on $G_M$. The primitive $x|_{G_F}$ determines the scalar uniquely. The invariance of $x$ gives the additive homomorphism law on $H$ and independence of the chosen extension. The construction is additive in $a$. A true global $y$ gives $\lambda_x(a)=0$. For odd $p$ the group $H=R^\times$ is cyclic of order $(p-1)p^{m-1}$, giving the asserted bound and its first-layer vanishing.

Suppose conversely $\lambda_x(a)=0$. Then $y_F$ descends to $y\in H^1(G_{K,S},T_m)$: the two outer groups for inflation-restriction vanish by a central tame element acting nontrivially modulo $p$ on $T_m$. On $G_{M,S}$ form the pair $(a,y|_{G_M})$ in $H^1(G_{M,S},H_x)$. It is invariant under the affine Galois group $G=C\rtimes H$. Over $M$ both coefficients and the shear in (5) are trivial. Under $H$ the diagonal action gives invariance. Under $\sigma$, the shear on the first coordinate cancels the ordinary difference of $a$ by the choice in (6). It remains to descend this pair.

We have $H^2(G,A_m)=0$. In the Hochschild–Serre sequence for $C\rtimes H$, the three rows $H^j(C,A_m)$ for $j=0,1,2$ have characters $\beta^2,\beta,\beta$ as $H$-modules. In degree one this uses evaluation at $\sigma$, and in degree two the power of a lift of $\sigma$ in the central cyclic extension. An automorphism of $C$ acts inversely on the argument in both cases. All three have a central tame scalar of $H$ acting with unit difference from one, so all their $H$-cohomology vanishes. The coefficient sequence (5) now shows that $H^2(G,H_x)\to H^2(G,T_m)$ is injective. The transgression of the invariant pair projects to zero, because $y$ already exists over $K$. Functoriality of inflation-restriction thus lifts the pair to $H^1(G_{K,S},H_x)$. The second coordinate of this lift may differ from $y$ by a multiple of $x$, which does not change its restriction to $M$.

This lifted class is strictly zero at the finite places of $S$. The local image in $G$ is conjugate into $H$ because $M/F$ splits there. On this image (5) is isomorphic to the direct sum of the two characters. Both have nontrivial residual action there by the local invariant vanishings after (4). Thus the local image, an abelian subgroup of a conjugate of $H$, has vanishing $H^1$ on both summands by the central-element argument. The local restriction of the pair over $M$ is zero, and inflation-restriction forces the lifted class to be zero at the base place. Local $H^0$ vanish for (5) as well. Thus this is the unique compact lift of its second coordinate in $x^\perp$ and recovers $a$. This proves (2) at all depths, including when the scalar group has $p$-power order. The same descent, now using just $H$ and the coefficient $A_m$, shows that every $H$-equivariant $S$-split character over $F$ is zero by (4). This is the assertion of newness.

## One unramified tower retaining an entire rank

For the residual pairing let its rank be $2s$. Formula (2) gives (3), with exactly $(p^{d-2s}-1)/(p-1)$ projective lines attaining the larger value. In particular if $d\ge3$, every nonzero $x$ has $q(x)\ge1$. When $d=3$ some line has $q(x)=2$ since an alternating form in odd dimension has nonzero radical. If $d\ge4$, every line has $q(x)\ge2$. A nonzero $\Sha(E/\mathbf Q)[p]$ has even dimension at least two by the original parity result and the alternating pairing on the finite quotient. The rank-two Mordell–Weil group would then give usual Selmer dimension at least four, and the one-dimensional finite local quotient gives $d\ge3$. This proves both vanishing criteria. Conversely these new class characters can occur even if the primary is zero when the two old point classes are strict modulo $p$; (3) keeps the local loss explicit.

At integral precision let $\kappa$ be the compatible pairing on $L$ with values in the free rank-one module $H^2_c(K,S,A)$. For any primitive $x\in L$, its orthogonal complement is saturated of rank at least $r$, and $x$ lies in it. Choose $r-1$ further elements, if $r>0$, extending $x$ to part of a basis of this complement and of $L$. At each $m$ the reductions of these further elements give a copy of $R^{r-1}$ in $x_m^\perp/Rx_m$, hence in $Q_{x_m,m}$. In particular one may always use the prescribed old strict Mordell–Weil line here, so the cyclic extensions are obtained from true simultaneous divisions of the two old rational points.

One can retain one more full direction with a single compatible choice of the line. Since $L$ has odd rank, $\operatorname{rad}\kappa$ has positive rank over $\mathbf Q_p$; its intersection with $L$ is saturated. Take a primitive $x$ there. Then $L/\mathbf Z_p x$ has rank $r$, and its reductions yield
$$
             (\mathbf Z/p^m)^r\ \hookrightarrow\ Q_{x_m,m}
                         \qquad(m\ge1).                            \tag{8}
$$
The fields are obtained from this same integral strict cocycle and compatible CM division fields. The characters from (8) are reductions and restrictions of single integral compact lifts: in the long exact sequence for (5) over $\mathbf Z_p$, each chosen second entry has obstruction zero and a unique compact lift. This gives an actual same-slot square-character quotient of the $S$-split ordinary class group at each member of the tower. The maximizing line may involve a non-Mordell–Weil strict class.

Finally (2) gives a finite-depth estimate for every primitive strict $x$:
$$
          |\Sha(E/\mathbf Q)[p^m]|\le |D_m|/N
                         \le N\,|Q_{x,m}|.
$$
The first inequality is the one-dimensional local quotient and the two old points, as in [R2225](../notes/2026-12-12-a-height-bound-for-ordinary-artin-coverage-and-a-linear-multiplier-criterion.md). The second uses $|Rx|=N$ and the cyclic compact target. In particular $|Q_{x,m}|<N$ for *one* depth and *one* line rules out positive divisible corank. At the first layer (3) also controls nondivisible primary classes. Proving one of these class group bounds for infinitely many primes remains the missing arithmetic step.
