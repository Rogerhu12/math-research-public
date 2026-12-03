# R29. A relative two-point class for the original Robert divisors

**状态：已证明；属于中间进展，尚未给通常 Tate–Shafarevich 主部的无穷素数有限性。**

Inputs are the exact original functions and norm identities in this session’s R6, R15 and R24, and the complete original convolution in session Astra-2Sha-a091f83b-20261203, R17. All statements below preserve the original functions and their moving two-point boundary.

Fix the two original functions $f=R_{137}$, $g=R_{219}$ on $E:y^2=x^3-x$. Write $\mathrm{div}(f)=\sum_A r_A[A]$, $\mathrm{div}(g)=\sum_B s_B[B]$, $N=4\cdot137\cdot219$. Every displayed mark is killed by $N$, from the original CM marking in R6 and R15. The two supports are disjoint and omit $O$. Let $H(X)=\prod_A g(A-X)^{r_A}$ be exactly the R15/R24 cross function. At a point where the divisors are disjoint, Weil reciprocity gives $\prod_B f(B+X)^{s_B}=H(X)$. Also $H(-X)=H(X)$, because $f(-z)=f(z)^{-1},g(-z)=g(z)^{-1}$. Work over a characteristic-zero field $k$ defining the two functions and $X$, initially containing their tame marks. Exclude $O$ and the finitely many translations for which the supports or marked base points in the formulas below intersect. All nonzero $p$-primary points with $p\nmid 2\cdot137\cdot219$, generic $X$, and nontorsion $X$ satisfy this condition. Fix $p\nmid N$ and use $\mathbf Z_{(p)}$ coefficients. If the marks are not all rational, use their fixed splitting field and normalized corestriction, excluding the fixed finite set of divisors of its degree. No denominator depending on the order of $X$ occurs in the relative construction.

## Concentration at $O,X$ with a common denominator

For each mark $A$, take $g_A\in k(E)^\times$ with $\mathrm{div}(g_A)=N([A]-[O])$. This exists because the degree-zero Picard class is $NA=O$. Choose leading coefficient 1 at $O$ in $t=-x/y$, and use the same functions for all $X$ and all levels. This also gives Galois-equivariance over the field of definition of the marks, and $g_{-A}(z)=g_A(-z)$ because $N$ is even. Set $u_A=g(A-X)^{-r_A}$, $v_B=f(B+X)^{s_B}$. With tame symbol $\partial_P\{a,b\}=(-1)^{v_P(a)v_P(b)}a^{v_P(b)}/b^{v_P(a)}$ in the residue field, put
$$
 L_X=\{f(z),g(z-X)\}
 -N^{-1}\sum_A\{u_A,g_A(z)\}
 -N^{-1}\sum_B\{v_B,g_B(z-X)\}
       \ \in K_2^M(k(E))\otimes\mathbf Z_{(p)}.                    \tag{1}
$$
At $A$ the first symbol gives $u_A$, and the second cancels it; at $X+B$ its value $v_B$ is cancelled by the third. At $O$ and $X$ one obtains, respectively,
$$
 \partial_O L_X=\prod_Au_A=H(X)^{-1},\qquad
 \partial_X L_X=\prod_Bv_B=H(X).                                    \tag{2}
$$
All other residues vanish. Thus $L_X$ is an unramified Milnor symbol on $E-\{O,X\}$ after localization at $p$, with these specified boundary values. Changing the individual constants of $g_A$ only changes the answer by constant $K_2$ classes. The asserted correction for tame splitting descends (2), since $O,X,H(X)$ are fixed and the norm of the restricted residue raises it to the extension degree. If $f,g$ are individually defined only after a further fixed tame extension, apply the same descent whenever $H(X)$ is defined over the smaller field. The results hold in particular for all $P+\gamma^jQ_m$ with fixed nontorsion $P$ defined over the field in use and the R24 actual division orbits after the corresponding finite base changes, and for every $\gamma^jQ_m$ alone.

As $X$ varies, (1) also holds at the generic point of the parameter curve, with $k$ replaced by $k(E_X)$. For an isogeny $[\alpha]$ prime to the marks, on nonintersecting fibers where R24 gives $\mathrm{Nm}_{[\alpha]}H=H^{\eta(N\alpha)}$, sum the pushforwards $[\alpha]_* L_Y$ over the fiber $[\alpha]Y=X$ (or transfer each closed-point summand). The pushforward of tame symbols on $z$-curves is the joint norm on residues. The result has residue $H(X)^{\eta(N\alpha)}$ at $X$ and its inverse at $O$. Hence it agrees with $\eta(N\alpha)L_X$ modulo an unramified class on the proper curve; this does not identify any particular unramified summand.

## Actual Somekawa and étale consequences

For any $\{a,b\}\in K_2^M(k(E))$, apply the defining reciprocity relation for $K(k;E,\mathbf G_m)$ on the proper curve $E$, with the everywhere defined section $z\mapsto z$, the $\mathbf G_m$-function $a$, and rational function $b$. One obtains
$$
 \sum_{P\in E^{(1)}}\mathrm{Cor}_{k(P)/k}\{P,\partial_P\{a,b\}\}_{k(P)/k(P)}=0 .
$$
At points where both $a,b$ have orders this is the complete multiplicative local symbol; one may take the possible exceptional index to be the second coefficient at every point because the first coefficient extends everywhere. See Kahn–Yamazaki, *Voevodsky's motives and Weil reciprocity*, Duke Math. J. 162 (2013), Definition 5.1, (5.1)–(5.2), Remark 5.2, https://webusers.imj-prg.fr/~bruno.kahn/preprints/Somekawa-Voevodsky31.pdf . Apply this to every summand in (1). Since $\{O,c\}=0$, (2) proves
$$
              \{X,H(X)\}_{k/k}=0
       \quad\text{in }K(k;E,\mathbf G_m)\otimes\mathbf Z_{(p)}.          \tag{3}
$$
The compatible Galois symbol is the corestriction of the cup of the two Kummer classes. Consequently for every $h\ge1$
$$
       \delta_{E,p^h}(X)\cup\kappa_{p^h}(H(X))=0
         \quad\text{in }H^2(k,E[p^h]\otimes\mu_{p^h}).                 \tag{4}
$$
One can also check (4) directly without an injectivity statement about the Galois symbol. The Kummer torsor of the identity morphism $E\to E$ extends over the proper curve, since $[p^h]$ is finite étale in characteristic zero. Cup it with the norm-residue class of each Milnor symbol in (1). Its residue at a closed point $P$ is precisely $\delta_{E,p^h}(P)\cup\kappa_{p^h}(\partial_P L_X)$, by compatibility of residues with cup products by unramified classes. The localization sequence for the proper smooth curve, followed by its trace to $k$, makes the sum of the corestrictions of these residues zero. Formula (2) leaves only (4), because the Kummer class of $O$ is zero. Denominators in (1) are units modulo $p^h$. The target keeps the extra Tate twist. The same relation holds after pullback to residue extensions and for all translated $P+\gamma^jQ_m$ above. No diagonal choice of a single $j$ or removal of a moving boundary is used.

## Even and odd parts on the proper curve

Our normalization gives $[-1]^*L_X=L_{-X}$, by the oddness of $f,g$ and $r_{-A}=-r_A,s_{-B}=-s_B$. For $X\ne-X$, the even sum has residues $H(X)$ at $X,-X$ and $H(X)^{-2}$ at $O$. Hence
$$
     L_X+L_{-X}-\{H(X),x(z)-x(X)\}
$$
is proper unramified and invariant under $[-1]$. The formula holds with multiplicities if $X=-X\ne O$. Its $[-1]^*=-1$ elliptic $h^1$ projection is zero, since 2 is a unit. The odd difference $L_X-L_{-X}$ has residues $H(X)$ at $X$, $H(X)^{-1}$ at $-X$. Suppose $k_0$ times this difference can be corrected to a proper unramified class by a sum of base constants times rational-function symbols $\{c_i,f_i(z)\}$, $c_i\in k^\times$ (with $p$-local coefficients). In the group of divisors tensored with $k^\times$ its two-point boundary must then be a sum of principal divisors tensored with constants. After passage to $\mathrm{Pic}^0(E)\otimes k^\times\otimes\mathbf Z_{(p)}$ this necessarily gives
$$
                  k_0(2X)\otimes H(X)=0 .                               \tag{5}
$$
Indeed, at a nonrational support point $P$ all boundary coefficients in a constant symbol still come from $k^\times$. The map $k^\times\otimes\mathbf Z_{(p)}\to k(P)^\times\otimes\mathbf Z_{(p)}$ is injective since localization is flat. Thus the cancellation equality already holds in the ordinary divisor module with coefficients $k^\times\otimes\mathbf Z_{(p)}$, proving (5) without any residue-degree cost.

For generic $X$ the simple tensor in (5) stays nonzero over $\mathbf Q$: $X$ gives the identity map on the parameter elliptic curve and is nontorsion; $H(X)$ is nonconstant by its nonzero original divisor (R15 / #16 R17 complete convolution). Thus even rational constant-symbol corrections cannot close this odd generic boundary. On an individual finite-order $X$ killed by $M$, multiplying the difference by $M$ can close the two-point boundary using a function with divisor $M([X]-[-X])$. For a general nontorsion $X$, (5) still applies without asserting nonconstancy or nontorsion of its specialized $H(X)$.

For the ordinary R24 fields $k=F_m=B(E[p^m])$ and the actual double-primitive $Q_m$, the cost in (5) is exactly $p^m$. In fact the full CM image and linear disjointness in R24 give $E(F_m)[p^\infty]=E[p^m]$: the two independent scalars $1+p^m\mathbf Z_p$ on the two CM lines fix no larger torsion. Thus $\langle2Q_m\rangle$ is a direct cyclic summand of order $p^m$ in the $p$-part of the Mordell–Weil group. Moreover $H(Q_m)\notin\mu(F_m)F_m^{\times p}$: by R24 its full norm down to $B$ is $U^4$, and the fixed fundamental-unit exponent and the quadratic degree $[B:M]=2$ make $U^4\notin\mu(B)B^{\times p}$ for the study primes. The group $F_m^\times/\mu(F_m)$ is free abelian, by the exact unit/principal-ideal sequence and freeness of subgroups of free abelian groups. The class of $H(Q_m)$ thus has a coordinate prime to $p$ in a basis. Their simple tensor has exact order $p^m$, as claimed. Conversely a function with divisor $p^m([Q_m]-[-Q_m])$ supplies the correction at that cost, and $z\mapsto-z$ can be antisymmetrized over $\mathbf Z_{(p)}$ if desired.

The class (1) therefore gives an actual integral relative representative and proves its Kummer cup (4). Its proper elliptic regulator uses $H^1_{\mathrm{et}}(\bar E,\mathbf Q_p(2))\simeq V_pE(1)$; the extra Tate twist remains. The boundary of the untwisted $K_2$ class has Kummer coefficients $\mathbf Q_p(1)$ (with the tame Artin sign upon descent). Twist down by one to make the elliptic realization $V_pE$, and that boundary instead has Artin coefficients of weight zero. Thus these operations alone do not identify either of the two separately normalized original cup primitives of #16 R31/R33, or their difference.


The last weight comparison does not assert that this Artin boundary vanishes. In particular, for $K=\mathbf Q(i)$, $\eta$ attached to $\mathbf Q(\sqrt{30003})$, and $\nu=\eta\chi_K$ attached to $J=\mathbf Q(\sqrt{-30003})$, one has $\eta|_{G_K}=\nu|_{G_K}$. The $J$-anticyclotomic line in $H^1(K,\mathbf Q_p(\eta))$ is nonzero. A statement about $H^1(\mathbf Q,\mathbf Q_p(\eta))$ cannot erase that line without a separate proof of the required descent and parity. No such erasure is used here.
