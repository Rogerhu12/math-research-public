# The two-variable global Robert class as a cofactor vector, with its one-prime quadratic product

Let $K=\mathbf Q(i)$, $d=137$ or $219$, and $E_d:y^2=x^3-d^2x$. Use both original markings $R_d$ on $E_1$ and the full ray-system comparison (6) of [the integral Robert theorem](R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md). Fix a sufficiently large $p=\pi\bar\pi$, with primary generators and $\pi\bar\pi=p$, of good ordinary reduction. Write $T=T_\pi E_d,\ T'=T_{\bar\pi}E_d,\ W'=T'\otimes\mathbf Q_p/\mathbf Z_p$, $K_\infty/K$ for the Gaussian $\mathbf Z_p^2$-extension, $\Lambda=\mathbf Z_p[[X,Y]]$ and $I=(X,Y)$. Later the two generators are the independent principal-unit directions at $\pi,\bar\pi$. For the usual group put $\delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$ and $s=\dim_{\mathbf F_p}\Sha(E_d/\mathbf Q)[p]$.

For the **original two-variable cohomology class** $Z_d^R$ twisted by $\psi_{d,\bar\pi}^{-1}$, there is an integral two-term global complex in which its coordinate vector equals the vector of signed maximal minors of the differential, up to one unit of $\Lambda$. In particular this class becomes zero in the cohomology with coefficients modulo $I^{1+\delta}$. Its residual class becomes zero modulo $(p,I^{1+s})$. These are assertions on the cochains of the actual global relaxed complex; the coordinate ideal of a primitive generator of its first cohomology need not be the unit ideal.

## The integral complex and its two fibers

Let $S$ consist of the primes dividing $2dp$ and the complex place, and take
$$
 C=\mathbf R\Gamma(G_{K,S},T\otimes_{\mathbf Z_p}\Lambda^\sharp).
$$
The inverse tautological action is the Shapiro convention. Finite group-ring quotients of this complex are the finite-layer global complexes with corestriction transition. Nekovář, *Selmer complexes*, Proposition 4.2.9 gives perfectness with amplitude contained in $[0,2]$: the coefficient is finite free, the number-field group satisfies the finiteness condition (F) for finite coefficients, and $p$ is odd with $p$-cohomological dimension two. For the base changes below one can successively use the exact coefficient triangles for $p,X,Y$, or $(1+X)^{p^n}-1,(1+Y)^{p^n}-1$ for finite group layers. The same computation for any finite free coefficient resolution, termwise, gives derived base change: applying continuous cochains to the coefficient resolution is exact in its coefficient direction. Indeed continuous maps into a quotient of compact metrizable modules lift continuously using a continuous set-theoretic section (choose coherent lifts at successive finite partitions). Bounded finite free resolutions suffice because $\Lambda$ is regular. For the characteristic-zero augmentation fiber first specialize integrally to $\mathbf Z_p$ and then tensor with $\mathbf Q_p$.

The residual $H^0$ vanishes. At $\pi$ the ordinary formal line of $T$ has nontrivial residual inertia. Consequently a minimal free model over $\Lambda$ has no term in degree zero; the upper degree is already two. Put $N=\dim_{\mathbf F_p}H^1(G_{K,S},T/p)$. Agboola–Howard (AH), Remarks 2.4.1, 1.1.8 and Theorem 2.4.7, identify $H^1(C)=S_{\rm rel}(K_\infty,T)$ of rank one. Also
$$
                  H^2(C)=X_{\rm str}^*(K_\infty).
$$
In fact AH, proof of Proposition 2.4.15, gives at finite layers $L$ the exact sequence $0\to X_{\rm str}^*(L)\to H^2(G_{L,S},T)\to\bigoplus_{v\in S_L}H^0(L_v,W')^\vee$. Each finite-place last term vanishes. At a bad place the CM character has nontrivial finite tame-to-$p$ inertia action on the residual line, including at 2 where its conductor is $(1+i)^3$. At $\bar\pi$ the ordinary formal character has nontrivial prime-to-$p$ inertia image. At $\pi$ the other line is unramified and a residual eigenvalue one would require $p\mid\#E_d(\mathbf F_p)$; this cannot occur for large $p$, since that order is divisible by four and the Hasse interval admits only the multiple $p$ of $p$. No nontrivial residual character of prime-to-$p$ order becomes trivial over a pro-$p$ extension. Complex places contribute zero in Tate local cohomology. Passage to inverse limits gives the displayed identification with the same $\Lambda$-action as AH. The module is torsion by AH, Theorem 2.4.7. It follows that the minimal complex is
$$
                  C=[\,\Lambda^N\xrightarrow{B}\Lambda^{N-1}\,]          \tag{1}
$$
in degrees one and two.

At the characteristic-zero origin the ordinary group for the $\pi$-line over $K$ has dimension $2+\delta$. Induction of the line gives $V_pE_d$ over $\mathbf Q$, with the Kummer local conditions by Shapiro and the two CM idempotents; the usual Kummer sequence and the known rational rank two give the dimension. Relaxation adds no dimension: its sole new local quotient is the one-dimensional $H^1(K_{\bar\pi},V_\pi)$. In Poitou–Tate the map from this quotient is dual to localization of the dual ordinary group at $\bar\pi$. The latter contains the corresponding projection of the Kummer class of an infinite-order rational point, whose formal logarithm is nonzero. Indeed in $E_d(K)\otimes\mathbf Q_p$ the idempotent for the ordinary formal line at $\bar\pi$ acts as one after applying the $\bar\pi$-adic elliptic logarithm, and the logarithm kills only local torsion. This proves the claimed injection. The characteristic-zero $H^1,H^2$ dimensions of (1) at the origin are therefore exactly $2+\delta,1+\delta$; its $H^0,H^3$ vanish. At the residual origin ordinary Selmer injects into relaxed cohomology by the same CM induction, with unramified conditions outside $S$. The mod-$p$ Kummer sequence gives $N\ge 2+s$; no surjectivity of mod-$p$ Mordell–Weil localization is required.

## Actual class and maximal minors

Let $z_{\mathfrak a}$ be AH's full twisted elliptic-unit class for the single smoothing $\mathfrak a=(2+i)$. All smoothings generate the same module as $z_{\mathfrak a}$. More precisely for any allowed $\mathfrak b$, AH Proposition 2.3.4 at $\bar\pi$ gives
$$
 \lambda_{\mathfrak a}z_{\mathfrak b}=\lambda_{\mathfrak b}z_{\mathfrak a},\qquad
 \lambda_{\mathfrak b}=\psi_{d,\bar\pi}(\sigma_{\mathfrak b})[\sigma_{\mathfrak b}]-N\mathfrak b .
$$
The equality first holds after local Coleman evaluation on the common Katz measure. Localization is injective on the torsion-free rank-one global module, because the $\bar\pi$-local image of the fixed smoothing already has nonzero anticyclotomic restriction as established in the integral Robert theorem. The Coleman coefficient extension is faithful for this equality. The augmentation of $\lambda_{\mathfrak a}$ is an integral unit for $p>5$: the norms to $\mathbf Q$ of $\pm(-1+2i)-5$ are 20 or 40. Thus $C(K_\infty)=\Lambda z_{\mathfrak a}=\Lambda Z_d^R$, the second equality by the integral two-variable Robert comparison (6).

Write $n=( (-1)^j\det B_{\widehat j})_j$ for the signed cofactor vector of (1), with one common sign arbitrary. Let $g$ be a greatest common divisor of its coordinates in the unique factorization domain $\Lambda$. At least one minor is nonzero. Over the fraction field $n$ spans the kernel. Since $n/g$ has minimum valuation zero at every height-one prime, any multiple of this vector lying in $\Lambda^N$ has multiplier in $\Lambda$. Hence $H^1(C)=\Lambda(n/g)$. At each height-one prime the DVR Smith form of $B$ gives $\operatorname{length}\operatorname{coker}B=\operatorname{ord}(g)$. Consequently $\operatorname{char}H^2(C)=(g)$, including at the prime $(p)$. AH Theorem 2.4.7, which is Rubin's integral two-variable main conjecture in precisely these twists, gives
$$
       \operatorname{char}H^2(C)
               =\operatorname{char}\bigl(H^1(C)/\Lambda Z_d^R\bigr).
$$
If $Z_d^R=f(n/g)$, this says $(f)=(g)$ in the UFD, so $Z_d^R=u n$ in (1) for an integral unit $u$. This proves the cochain assertion irrespective of the higher-codimension part of $H^2(C)$.

Over $\mathbf Q_p[[X,Y]]$ use row and column operations to split off the pivots nonzero at the origin. The remaining block has $1+\delta$ rows of entries in $I$, by the characteristic-zero fiber calculation. All maximal minors belong to $I^{1+\delta}$, a statement invariant under the basis operations (Cauchy–Binet). Since they were integral to begin with, their low-degree Taylor coefficients vanish in $\mathbf Z_p$ as well. In the residual ring every entry of the **integrally minimal** matrix lies in $(X,Y)$; hence every minor there belongs to $I^{N-1}\subset I^{1+s}$. This proves both asserted cohomological vanishing statements and their compatibility with finite-level projections. In particular even the bidegrees $(1,1)$, $(2,0)$, and $(0,2)$ vanish separately on the actual residual class if $s\ge2$.

## A single prime, a single original function, and a quadratic weight

Let $P$ generate $E_1[\bar\pi^2]$ over $\mathcal O_K/\bar\pi^2=\mathbf Z/p^2$; fix the identification which sends integers to their own residues. Let $H=K(\sqrt d,E_1[\bar\pi^2])$. For $v\in(\mathbf Z/p^2)^\times$ write $v=\omega(v)(1+pq(v))$ modulo $p^2$, with $\omega(v)$ the Teichmüller lift and $q(v)\in\mathbf F_p$. For each polynomial $P_2\in\mathbf F_p[j]$ of degree at most two put
$$
       A_d(P_2)=
       \prod_{v\in(\mathbf Z/p^2)^\times}
           R_d([v]P)^{\,\bar v^{-1}P_2(q(v))}
                     \quad\text{in }H^\times/(H^\times)^p.              \tag{2}
$$
The exponents are residue classes, so arbitrary integer lifts give the same answer. If $s>0$, then $A_d(P_2)=1$ for every such polynomial. In particular each quadratic uses only $p(p-1)$ evaluations on a *single* primary torsion subgroup. If one of (2) is nontrivial at a study prime, the whole usual $\Sha(E_d/\mathbf Q)[p^\infty]$ is zero there.

Here is the proof with the original Euler and tame factors. First $s$ is even: the divisible part has even corank by the unconditional $p$-parity theorem over $\mathbf Q$, the two curves having sign $+1$ and rational rank two; the finite quotient by that part has a perfect alternating Cassels–Tate pairing for odd $p$. The divisible subgroup splits as an abelian group, so its contribution and that of the finite quotient to the $p$-torsion both have even dimension. Thus $s>0$ implies $s\ge2$.

Specialize away the whole $\pi$ principal-unit variable and go to the degree-$p$ layer on the $\bar\pi$ axis. In its residual group algebra $\mathbf F_p[Y]/Y^p$, the specializing vector from (1) belongs to $Y^3C^1$. It is killed by $Y^{p-3}$, and by all higher powers. For $\gamma=1+Y$ the coefficients of $Y^{p-3}$ on $\gamma^j$ are $\binom{j+2}{2}$ modulo $p$; its first and second differences give a linear polynomial and a constant. They span the three polynomials of degree at most two for $p>3$. This gives vanishing in reduced finite-layer cohomology for all those weights, without a division inside $H^1$.

To untwist, take the product with the full tame $\bar\pi$-torsion field and $K(\sqrt d)$. The resulting field is $H$: the $\bar\pi$ ray image is the full $(\mathbf Z/p^2)^\times$ by the primary Gaussian Artin description used in the integral Robert theorem. The quadratic field is disjoint from that tower over $K$, since it ramifies at the odd primes dividing $d$, whereas the torsion field can ramify only at $2,\bar\pi$. The degree from the principal degree-$p$ layer is prime to $p$. On the full $p^2$-division tower the primary coordinates $u,v$ act independently on generators $P'\in E_1[\pi^2]$, $P\in E_1[\bar\pi^2]$. The untwisted norm in the omitted $\pi$ variable is unweighted because $\psi_{d,\bar\pi}$ on that coordinate is trivial after fixing the tame field. Restriction of corestriction on the $\bar\pi$ tame part gives exactly weight $\bar v^{-1}$; the additional quadratic tame idempotent acts as an invertible scalar because $R_d$ already has character $\chi_d$ on its field of definition. The uniform base generator $(1+p)$ in the principal coordinate gives precisely $q(v)$. Generator inversion or a different primitive $P$ changes the set of quadratic tests by an invertible affine substitution and a nonzero scalar.

It remains to remove the omitted prime's Euler factor, since the just-computed product has $\prod_{u\in(\mathbf Z/p^2)^\times}R_d([u]P'+Z)$ as its input. For primary $\pi$, its pushforward on the marked divisor is multiplication by $\chi_d(p)=(p/d)$: the tame permutation is multiplication by $\pi\bmod d$ and its norm is $p$. The signs at the fixed $(1+i)^3$-mark are preserved by primariness. Thus
$$
 \prod_{u\in(\mathbf Z/p^2)^\times} R_d([u]P'+Z)
          =R_d([\pi^2]Z)\,R_d([\pi]Z)^{-\chi_d(p)} .                   \tag{3}
$$
Indeed the left side is the product over the kernel of $[\pi^2]$ with the kernel of $[\pi]$ removed. The divisor gives the norm identity for each kernel; the constants are one by evaluating at $Z=0$, pairing $S,-S$ and using $R_d(-S)=R_d(S)^{-1}$, $R_d(0)=1$. Conjugate Gaussian generators give the same argument.

On $E_1[\bar\pi^2]$ let $c_\pi=\pi\bmod\bar\pi^2\in(\mathbf Z/p^2)^\times$. Substituting (3) into (2) acts on the weight polynomial by
$$
     P_2(j)\longmapsto
       \bar c_\pi^2 P_2(j-2q(c_\pi))
       -\chi_d(p)\bar c_\pi P_2(j-q(c_\pi)).
$$
This operator preserves the degree filtration and acts on every homogeneous leading coefficient by $\bar c_\pi(\bar c_\pi-\chi_d(p))\ne0$. Indeed $\pi\bmod\bar\pi$ is congruent to the integer $\pi+\bar\pi$. If this integer is congruent to $1$ or $-1$ modulo $p$, Hasse's bound forces it to be precisely $1$ or $-1$ for sufficiently large $p$, whereas it is even. The operator on polynomials of degree at most two is therefore invertible, proving (2) for $R_d([v]P)$ without the omitted Euler factor. Conjugating the construction yields the conjugate-axis formula with the conjugate Tate marking.

At present no argument here shows that (2) is nontrivial on infinitely many study primes. The marked mixed two-variable coefficient is constrained independently by the cofactor theorem above. The one-prime elimination (3) applies to the genuine pure term.

**Published inputs.** [Agboola–Howard, Ann. Inst. Fourier 56 (2006), especially Theorem 2.4.7 and the proof of Proposition 2.4.15](https://doi.org/10.5802/aif.2206). [Nekovář, Selmer complexes, Astérisque 310 (2006), Proposition 4.2.9](https://www.numdam.org/item/AST_2006__310__R1_0/). [Dokchitser–Dokchitser, Ann. of Math. 172 (2010), Theorem 1.4](https://annals.math.princeton.edu/2010/172-1/p11).