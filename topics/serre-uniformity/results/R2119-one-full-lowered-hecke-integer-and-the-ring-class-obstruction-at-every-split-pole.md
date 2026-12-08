# One lowered-level Hecke obstruction for the full available modulus, and a ring class bound at the split poles

**Status and original quantifiers.** Proven for the actual five-field curve and all its indicated original prime powers. The common Hecke integer and companion curve in §§1–2 retain the coefficient-prime hypothesis (2); the pointwise residual inequality (5) allows $D_p$ to vary. Neither finite support nor a distribution assumption on the true poles is imposed in (5). Source e405c2b744bd094951c86d46d532296556450adc, 25376 characters, was read completely by root, global and height. Root independently read the exact primary results cited below. Session Astra-serre-272e3495-20261206, 2026-12-08 UTC.

Retain the actual five-field record, its rational curve $B=B_\xi$, its positive norm $V=Q^*$ and integer $I$, and the squarefree $D_m$ of the auxiliary two-isogeny theorem [with its full local and modular proof](R2119-a-rational-two-isogeny-at-the-original-poles-and-mandatory-residual-conductor-primes.md). Thus $D_m$ is the product of the odd $\ell$ for which $m\nmid v_\ell(dI^2V^2)$, and the integral equation $B:y^2=x^3-Tx^2+Vx$ is semistable at every odd prime. Its minimal discriminant valuation at such a prime is $v_\ell(dI^2V^2)$. Fix any finite set $S$ of odd rational primes and write $D_S=\prod_{s\in S}s$, $L_S=2^{10}D_S^2$. The original modulus $N$ and the modulus below have different meanings. Let

$$

                     M=\prod_{p\in\mathcal P}p^{h_p},                       \tag{1}

$$

where $\mathcal P$ is nonempty, the $p$'s are distinct original exceptional primes $>37$ with $p^{h_p}\mid N$, and impose

$$

             D_{p^{h_p}}\mid D_S,\qquad p\nmid D_{p^{h_p}}\quad
                                         \text{for every }p\in\mathcal P. \tag{2}

$$

If $p\notin S$, the second condition follows from the first. If $p\in S$, it still allows multiplicative reduction at $p$ provided the valuation of the minimal discriminant is divisible by $p^{h_p}$. A lower sublevel meeting (2) can be retained even when the top sublevel is unavailable. For example the full large-prime product has no coefficient-prime exceptions whenever none of its underlying $p$'s belongs to the fixed container.

For a prime $q\nmid 2D_S$ define the integral monic polynomial

$$

        H_{q,S}(X)=\det(X-T_q\mid S_2(\Gamma_0(L_S))).                 \tag{3}

$$

The character is trivial. For zero-dimensional space this polynomial is one. Suppose the actual $B$ is multiplicative at $q$, and $q\notin\mathcal P$. This includes the fixed prime $d$, since $v_d(\Delta_{\min})=1+2v_d(I)>0$ and $B$ is semistable there. It also includes $q=(d+9)/4$ and all the full-$N$ odd-$v$ probes for which $q\mid IV$. The coefficient primes are inert in $k$, hence distinct from $d$ and from those split probes. Then the *entire* $M$ divides one nonzero integer,

$$

             M\ \mid\ H_{q,S}\big(\epsilon_q(q+1)\big),\qquad
             M\le(q+1+2\sqrt q)^{\dim S_2(\Gamma_0(L_S))}.            \tag{4}

$$

Here $\epsilon_q$ is the multiplicative splitting sign of the one actual $B$ at $q$, the same for every factor of $M$. One can take the gcd of the integers in (4) over any nonempty selection of probes outside $2S$. This gives effective bounds for prime powers of any depth and for their product, simultaneously; an argument which merely excludes all sufficiently large underlying primes would leave this effectivity step untreated.

A second conclusion applies even if $S$ contains every stipulated probe. For every single original $p>37$, with $D=D_p$ allowed to vary with the original curve and $p$, and **every true original pole $r$ split in $k=\mathbf Q(\sqrt{-d})$**, one has effectively, for any fixed $\epsilon>0$,

$$

                    D(1+\sqrt r/p)\gg_\epsilon
                               (\log p)^{1-\epsilon}.                 \tag{5}

$$

No comparison among the number, support, or sizes of the different poles is assumed here. In particular, if one split pole has $r\le C p^2$ for fixed $C$, then $D\gg_{C,\epsilon}(\log p)^{1-\epsilon}$. For fixed $S$ there is also an effective $p_0(S)$ with the following property. If all $p$ in (1) exceed $p_0(S)$, those full prime powers use a single non-CM rational $F/\mathbf Q$ from a finite list depending only on $S$:

$$

                               B[M]\simeq F[M].                        \tag{6}

$$

For every true split pole, (6) gives

$$

                   r\gg_{S,\epsilon} M^2(\log(2M))^{2-\epsilon}.      \tag{7}

$$

For $4\sqrt r<M^2$ set $c_r=\big|(\pi_r-\bar\pi_r)/\sqrt{-d}\big|/M$, where $\pi_r$ is the actual CM Frobenius on $\mathcal A_d$. This is a positive integer. At those poles the more precise joint assertion is

$$

 \prod_{\substack{r\ {\rm true,\ split}\\ 4\sqrt r<M^2,\ c_r\le y}}r
             \quad\bigg|\quad
             \prod_{1\le f\le y}\big|\,b_F^{h_f}\mathcal H_{-df^2}
                                                        (a_F/b_F)\,\big|
                        \qquad(y\ge1).                                \tag{8}

$$

Here $j(F)=a_F/b_F$ in lowest terms with $b_F>0$, $\mathcal H_{-df^2}$ is the monic ring class polynomial, and $h_f=\deg\mathcal H_{-df^2}$. Each individual prime divides a factor with $f\mid c_r$. The right side is nonzero. If $r$ is inert and $2\sqrt r<M$, the same $F$ is supersingular at $r$ and $a_r(F)=0$ exactly. The arithmetic restrictions on split and inert poles in these sentences are pointwise, with no assumption on the distribution of prime divisors of an individual $Y$.

## 1. The Artinian torsion representation at the full power

Fix $P=p^h$ from (1), $\Sigma=(\{2\}\cup S)\setminus\{p\}$, and take the contragredient of the covariant representation, $\rho_h=(B[P])^\vee$, where the dual is the linear dual. We use M. Dimitrov, *On Ihara's lemma for Hilbert modular varieties*, Compositio Math. 145 (2009), arXiv:math/0503134v2, §1.2, Def. 4.2–4.5 and Th. 6.6, with the totally real field here equal to $\mathbf Q$. [Primary source](https://arxiv.org/pdf/math/0503134). The residual representation is the absolutely irreducible dual of a full ${\rm GL}_2(\mathbf F_p)$-representation by Lemos's theorem applied to the genuinely non-CM $B$ with its rational two-isogeny. The tensor-induction condition over $\mathbf Q$ is immediate: this representation itself is absolutely irreducible and its order is divisible by $p$. The prime is unramified in the base and $p-1>1$ for weight two. Its residual modularity with weight two at prime-to-$p$ level follows from the auxiliary theorem; $p\nmid D_P$ implies $p\nmid D_p$. The set $P_{\bar\rho}$ of Def. 4.2 is contained in the set of ramified non-$p$ places: if the representation is unramified there, it admits the trivial unramified twist. Thus $\Sigma\supset P_{\bar\rho}$. The fixed determinant on our duals is $\chi_p^{-1}$; the finite characters $\phi,\psi$ in that definition are trivial. The characteristic-zero form witnessing modularity has trivial character. We may enlarge the coefficient DVR $\mathcal O$ as in the paper and initially work with $\rho_h\otimes\mathcal O$.

Outside $p,\Sigma$ the whole representation is unramified. This is immediate at good primes. At a multiplicative prime away from $p$ the Tate inertia entry has image generated by $v_\ell(\Delta_{\min})$ modulo $P$, and (2) makes it zero. A nonsplit splitting sign is unramified. Unramified is the required minimal deformation at every such place. At the places in $\Sigma$, Def. 4.5 allows ramification. This is why no classification of dyadic minimally ramified elliptic deformations is required.

At $p$, a good model has crystalline dual Tate lattice of weights $0,1$ in Dimitrov's convention. For multiplicative reduction, the Tate parameter is $q_B=p^a u$ with $a=v_p(\Delta_{\min})$, $u\in\mathbf Z_p^\times$, and $P\mid a$. The exact $P$-torsion Kummer representation is therefore that of $u$, up to unramified quadratic twist, since $p^a$ is an actual $P$th power. To give an integral crystalline lift, at each degree $p^j$ take the finite flat extension of the constant $\mathbf Z/p^j$ by $\mu_{p^j}$ whose component indexed by $0\le i<p^j$ has equation $x^{p^j}=u^i$. The product of $(i,x),(i',x')$ has index $i+i'\bmod p^j$, coordinate $xx'/u^{\lfloor(i+i')/p^j\rfloor}$. The inclusion into the next layer is $(i,x)\mapsto(pi,x)$. The successive $p$-multiplication maps are fppf surjective by extracting a $p$th root of a unit after a finite flat extension. These groups give an ordinary height-two $p$-divisible group over $\mathbf Z_p$ whose generic Tate lattice is the extension corresponding to $u$; it has dimension one since its connected multiplicative part is $\mu_{p^\infty}$. Its contragredient Tate lattice is crystalline of weights $0,1$. Reduction modulo $P$ realizes the actual torsion representation; unramified quadratic twisting preserves crystallinity and the weights. This proves the low-weight torsion condition as reduction of an actual integral crystalline lift even when the original elliptic Tate curve itself has multiplicative reduction. Over the unramified base $p>2$ this also places the representation with its lattice in the Fontaine–Laffaille category in that interval.

We have verified that $\rho_h$ is a $\Sigma$-ramified deformation to a finite local Artinian ring. Dimitrov Th. 6.6 gives $R_\Sigma\simeq\mathbb T^\Sigma$ as complete local $\mathcal O$-algebras. In §1.2 the latter is the reduced subalgebra of a product of coefficient DVRs indexed by the characteristic-zero newforms that lift the same residual eigensystem with these deformation conditions. The $\Sigma$-ramified condition includes unrestricted local lifts at these specified auxiliary primes, as just checked. We use the map from this ring to $\mathcal O/P\mathcal O$ supplied by the actual $\rho_h$, without asserting that every such map lifts to a single characteristic-zero point.

All forms in that product have weight two, trivial character, prime-to-$p$ conductor and level dividing **the one fixed $L_S$**. Outside $\Sigma,p$ they are unramified by their defining condition. At each $\ell\in\Sigma$ the Swan conductor is unchanged upon reducing a characteristic-zero Galois lift modulo the coefficient prime. Indeed the image of wild inertia, a pro-$\ell$ group, is finite of order prime to $p$, since the congruence kernel in the $p$-adic matrix group is pro-$p$. For every wild ramification subgroup the invariants commute with reduction by the averaging projector. Their codimensions, and therefore the Swan contributions, are identical for the actual elliptic lift, the residual representation, and any of the modular lifts. At an odd $\ell$ the elliptic lift is semistable, so the Swan conductor vanishes. The total conductor exponent of any other lift there is at most two, the dimension of the representation. At two the elliptic conductor exponent is at most 8, so the common Swan conductor is at most 8 and the total conductor exponent of any lift is at most 10. These local conductor bounds use the Artin conductor of the actual characteristic-zero representation, which at $\ell\ne p$ is the exponent of its newform level by local-global compatibility. This gives the asserted $L_S$ bound simultaneously for every coefficient prime and every $h$.

Let $q\nmid pL_S$. The $T_q$-coordinate in $\mathbb T^\Sigma$ is the common tuple of the good eigenvalues. If a prime is temporarily excluded in the presentation of the Hecke algebra, use the corresponding universal Frobenius trace; §1.2 establishes independence of this exclusion by Chebotarev. On the dual representation evaluated at arithmetic Frobenius the covariant trace is $q\,\operatorname{tr}\rho_h({\rm Frob}_q)$, since a covariant matrix has determinant $q$. Thus the Artinian map sends $T_q$ to the actual trace on $B[P]$. The polynomial (3), with integral coefficients from the integral Hecke action, annihilates $T_q$ in $\mathbb T^\Sigma$: every component newform occurs at a divisor level of $L_S$ and hence in its old/new space with this same good eigenvalue. Componentwise vanishing holds in the reduced product, not only on residual eigensystems. The auxiliary elliptic curve is multiplicative at every compulsory $q$ used in (4). As $D_P$ misses $q$, the local Tate action is unramified modulo $P$, with trace $\epsilon_q(q+1)$. We get $P\mid H_{q,S}(\epsilon_q(q+1))$; divisibility in $\mathcal O/P\mathcal O$ for this rational integer implies divisibility by $P$ over $\mathbf Z$. Distinct $P$'s in (1) are coprime. The sign is the original split multiplicative sign at $q$ of the same rational model $B$, not a sign depending on $p$. All eigenvalues of $T_q$, including with their oldspace multiplicities, have absolute value at most $2\sqrt q<q+1$. This proves (4). In fact every integral polynomial relation satisfied by a tuple of the good Hecke operators on that same space gives its corresponding simultaneous divisibility at the probes.

## 2. A single lowered rational curve at every large underlying prime

Fix $S$. At residual level the auxiliary theorem supplies for each sufficiently large $p$ a non-CM rational elliptic curve $F$ of conductor dividing $256 D_S$ with $B[p]\simeq F[p]$. Use one representative per rational isogeny class; finitely many fixed isogeny degrees can be excluded when replacing the representatives. All thresholds are effective: the finite newform spaces are computable, and a witness of unequal good Hecke eigenvalues of distinct eigenforms is found by search which terminates by strong multiplicity one. The same method yields the finite threshold to exclude mod-$p$ coincidences of distinct normalized newforms of any divisor levels of $L_S$, including all conjugates of coefficient fields. For two distinct embedded eigensystems take a good prime $\ell$ at which their eigenvalues differ, exclude $\ell$ itself and all rational primes dividing the norm of that nonzero difference in a common coefficient field. There are only finitely many pairs of distinct embedded eigensystems to separate. Hence, for every $p$ beyond one effective threshold, $\mathbb T^\Sigma$ localized at $F[p]^\vee$ in §1 has just the one characteristic-zero system $f_F$. This system does occur: $F$ is good at $p$, unramified outside $\Sigma,p$, has the fixed determinant and satisfies the required conditions. Therefore $\mathbb T^\Sigma=\mathcal O$, as an $\mathcal O$-subalgebra of a single copy of $\mathcal O$ containing its constants. The actual Artinian representation and $F[P]^\vee$ are consequently isomorphic, and dualizing back gives $B[P]\simeq F[P]$.

One can see descent to $\mathbf Z/P$ without assuming a descent of any chosen matrix. Equality of the two traces after coefficient extension implies equality for all group elements over $\mathbf Z/P$. The residual absolute irreducibility gives four group elements whose matrices form a basis of $M_2(\mathbf F_p)$; lifting them gives bases of $M_2(\mathbf Z/P)$ in both representations, since the common trace Gram matrix is invertible and matrix trace pairing is perfect. All coefficients in products of basis elements agree by their pairings with the basis, using the equal traces of triple products. Likewise the images of every group element agree under the resulting algebra isomorphism, by the same pairings. Every automorphism of a full matrix algebra over this local ring is inner (one may first conjugate the standard two complementary rank-one idempotents, then the off-diagonal units). This gives the integral pseudorepresentation assertion here.

For the same $B$ all eligible sufficiently large underlying primes yield the same rational isogeny class of $F$. For each pair in the finite list of distinct classes choose a prime $\ell\nmid2D_S$ of unequal good traces, and take the threshold above the witness primes and $2(\ell+1+2\sqrt\ell)$. For $p$ that large, a removable multiplicative reduction of $B$ at $\ell$ would give $a_\ell(F)\equiv\pm(\ell+1)\bmod p$, impossible by Hasse and the threshold. If $B$ is good the same bound makes $a_\ell(F)=a_\ell(B)$. Two unequal fixed witness traces therefore cannot both occur from the same actual model. This proves the common-class assertion, and the Chinese remainder theorem gives (6). The argument only needs a single corresponding representative; no assertion of an isogeny between $B$ and $F$ is needed.

## 3. Squaring the available scalar congruence and the finite class values

Let $x$ be an odd modulus prime to a true pole $r$ for which $B[x]\simeq F[x]$ and $x\mid N$ consists of the original primes in use. The following argument applies to $x=M$ in §2 and to $x=p$ for a single rational companion. At split $r$ the actual $B$ has good ordinary reduction with geometric invariant $j_d$ by the auxiliary theorem. Over $\mathbf F_r$ its model is an at most quadratic twist of the CM reference, so $a_r(B)=\pm a_r(\mathcal A_d)$. On every tested primary factor the original CM Frobenius is a scalar $\pm1$; hence the action on $B[x]$ and on $F[x]$ is **the same scalar** $s\in\mathbf Z/x$, with $s^2=1\bmod x$. The prime $r$ is away from $2D_S$ in applying (6) whenever $S$ is the exact union of the $D_P$. If a larger $S$ was allowed, an actual $r$ could belong to that larger container. Nevertheless $r\nmid D_p$ for every true pole by the auxiliary theorem, and the **individual** rational companions were chosen at levels dividing $256D_p$, not merely $256D_S$. In the common rational isogeny class conductors coincide, so for the representative $F$ from §2 the prime $r$ is still good. For the single-$p$ assertion its exact-level construction gives goodness directly.

For an arbitrary integer $s_0$ lifting $s$, the matrices $s_0-\rho_B({\rm Frob}_r)$ and $s_0-\rho_F({\rm Frob}_r)$ have entries divisible by each $p^{h_p}$ in the corresponding Tate lattices. Their determinants are therefore divisible by $x^2$ as rational integers. Subtracting the two determinant identities gives

$$

        s_0\,\big(a_r(F)-a_r(B)\big)\equiv0\bmod x^2 .

$$

Since $(s_0,x)=1$, it follows that $a_r(F)\equiv a_r(B)\bmod x^2$. This argument needs no common choice of the signs at different coefficient primes. If $4\sqrt r<x^2$, the true integer traces are equal. In particular $F_r$ is ordinary with geometric endomorphism field $k$. Identify its Frobenius inside $k$ with the same Frobenius as that of $B_r$, which is $\pm\pi_r$ or its conjugate. Its order is $\mathcal O_f=\mathbf Z+f\mathcal O_k$, and set $v=|(\pi_r-\bar\pi_r)/\sqrt{-d}|$. For each $\ell^a\parallel x$, the Frobenius minus its scalar $s_0$ kills $F_r[\ell^a]$. By the finite étale quotient $[\ell^a]$ it factors as $[\ell^a]u$ with $u$ an actual endomorphism. Comparing coefficients of $(1+\sqrt{-d})/2$ in the chosen quadratic order gives $\ell^a f\mid v$. Taking every $\ell\mid x$ yields $xf\mid v$: this last assertion also uses $f\mid v$ for primes outside $x$, which already follows from $\pi_r\in\mathcal O_f$. Consequently

$$

                    f\mid v/x,\qquad f\le 2\sqrt r/(x\sqrt d).            \tag{9}

$$

The arguments with actual étale quotients do not require inferring a scalar from its characteristic polynomial.

Write $j(F)=a_F/b_F$ as above. Define the nonzero integers

$$

             W_f(F)=\prod_{\alpha:\,\mathrm{disc}(\alpha)=-df^2}
                               (a_F-b_F\alpha)
                        =b_F^{h_f}\mathcal H_{-df^2}(a_F/b_F).

$$

They are nonzero since $F$ has no CM. Ordinary Deuring lifting, or the ordinary ring-class-polynomial reduction theorem, gives $r\mid W_f(F)$: $r>3$ is a good prime of $F$; here $r\nmid f$, since $f\le2\sqrt r/\sqrt d<r$. Frobenius has norm $r$ in the order $\mathcal O_f$ and the reduced invariant is one of the corresponding ring class roots. The denominator $b_F$ is a unit there by good reduction. For an explicit source for this reduction theorem see Sutherland, *On the evaluation of modular polynomials*, §2, on $\mathrm{Ell}_{\mathcal O}(\mathbf F_r)$ and the ordinary norm equation. [Source, §2](https://mathweb.ucsd.edu/~kedlaya/ants10/sutherland/paper.pdf#page=4). This proves (8) for distinct primes regardless of how several of them choose the same conductor.

For clarity there is an absolute bound, uniform in all five $d$,

$$

 \log|W_f(F)|\ll
       f\prod_{\ell\mid f}(1+1/\ell)\big(1+h(j(F))+\log(2f)\big).    \tag{10}

$$

In fact the class-number formula for a quadratic order gives $h_f=f\prod_{\ell\mid f}(1-(\frac{-d}{\ell})/\ell)$, since $h(k)=1$ and both unit groups are $\{\pm1\}$. Each $\alpha$ is the invariant of an elliptic curve linked by an isogeny of degree $f$ to the curve of invariant $j_d$: for a proper invertible fractional $\mathcal O_f$-ideal $\mathfrak a$, the inclusion $\mathfrak a\subset\mathcal O_k\mathfrak a$ has index $f$, checked locally on generators of the invertible ideal, and $\mathcal O_k\mathfrak a$ is principal. Pazuki, *Modular invariants and isogenies*, Th. 1.1 (1), gives $h(\alpha)\le h(j_d)+9.204+12\log f$ for absolute logarithmic Weil heights. [Primary source](https://arxiv.org/pdf/1611.01094#page=1). All conjugates of $\alpha$ are integral and form the $h_f$ roots of the ring class polynomial. In each complex absolute value use $|a_F-b_F\alpha|\le2\max(|a_F|,b_F)\max(1,|\alpha|)$ and sum over the roots. This proves (10). It bounds also the logarithm of the joint integer in (8) by $O_{S,\epsilon}(y^{2+\epsilon})$ for fixed $S$. The exact divisors in (8) are often more restrictive than a size estimate.

To derive (7), it is automatic after adjustment of a constant when $4\sqrt r\ge M^2$. Otherwise (9),(10) and $r\mid W_f(F)$ imply $\log r\ll_{S,\delta}(\sqrt r/M)^{1+\delta}$ for every $\delta>0$, since $F$ is in a finite list and $f\ge1$. The original scalar norm bound gives $r\ge (N-1)^2\ge(M-1)^2$. Thus $\sqrt r/M\gg_{S,\delta}(\log(2M))^{1/(1+\delta)}$, proving (7) on decreasing $\delta$. All constants in this eligible-large-prime assertion are effective. At an inert pole we have instead $a_r(B)=0$ and so $M\mid a_r(F)$; the stated inert criterion follows by Hasse.

## 4. The single-prime inequality with the residual support free to vary

Here $D=D_p$ is allowed to vary. If $p\mid D$ then (5) follows at once. Otherwise let $f_0$ be a lowered normalized newform of level $L\mid256D$ at residual precision for the original $B[p]$. There is a dichotomy

$$

          \log p\ll_\delta D^{1+\delta}
           \quad\hbox{or}\quad
 B[p]\simeq F[p]\ \text{for a non-CM rational }F
               \text{ of conductor dividing }256D .                  \tag{11}

$$

Indeed if $f_0$ has nonrational coefficients, compare it with a distinct field conjugate by the characteristic-zero Sturm bound. Their Fourier expansions differ at some index at most $K=\max(1,\lceil L\prod_{\ell\mid L}(1+1/\ell)/6\rceil)$. The Hecke relations then give a prime $\ell\le K$ whose eigenvalue is nonrational. It is a good prime of this newform: for weight two trivial character the eigenvalue at a prime of level is $0$ or $\pm1$, and the bad-power coefficients are generated by those. If $\ell=p$ use $p\le K$. Otherwise, since $B$ is semistable at every odd prime and the residual representation is unramified at $\ell\nmid Lp$, the residual trace is an integer $u$ either with $|u|\le2\sqrt\ell$, or else $u=\pm(\ell+1)$ in the multiplicative case. This remains true at $\ell=2$ if $2\nmid L$: for potentially good reduction any nontrivial finite inertia remains visible modulo $p>37$, since the pro-$p$ congruence kernel is torsion-free; for potentially multiplicative additive reduction a nontrivial ramified quadratic sign remains visible. Thus an unramified residual at two means good or multiplicative reduction there. Hence $p$ divides the nonzero norm of $a_\ell(f_0)-u$. Its absolute value is at most $(\ell+1+2\sqrt\ell)^{\dim S_2(\Gamma_0(L))}$, by Ramanujan. This gives the first alternative in (11), since $\dim S_2(\Gamma_0(L))\ll1+L\prod_{\ell\mid L}(1+1/\ell)$ and both the logarithm and Euler factor can be absorbed in $D^\delta$. If $f_0$ is rational, Eichler–Shimura gives $F$ with the indicated conductor and residual comparison, and its CM case is impossible by full ${\rm GL}_2(\mathbf F_p)$ on $B[p]$.

In this second case $h(j(F))\ll 1+D\log(2D)$ with an effective absolute constant. Murty–Pasten, *Modular forms and effective Diophantine approximation*, Th. 7.1, give the explicit upper bound $0.1N_F\log N_F+11$ for their relative Faltings height over $\mathbf Q$, also an upper bound up to an absolute normalization constant for the stable height. The explicit Silverman comparison in Pazuki, equation (50), $h(j)-12h_F^{\mathrm{st}}\le6\log(1+h(j))+O(1)$ then yields the stated upper bound for $h(j(F))$. [Murty–Pasten, §7](https://people.math.harvard.edu/~hpasten/preprints/modabcJNT.pdf). If $4\sqrt r\ge p^2$, (5) follows already from $\sqrt r/p\ge p/4$. Otherwise (9),(10) with $x=p$ give for $Z=1+\sqrt r/p$

$$

       \log p\ll \log r
           \ll_\delta Z^{1+\delta}\big(1+D\log(2D)+\log(2Z)\big)
           \ll_\delta (D Z)^{1+2\delta}.

$$

Here $r\ge (N-1)^2$ controls the first inequality, and in the last estimate $D\ge1,Z\ge1$. This also subsumes the first alternative of (11). Decreasing $\delta$ proves (5). The argument uses the same genuine split pole, rather than producing some unspecified large prime. It gives no comparable lower bound from (9) at an inert pole, where the geometric endomorphism algebra is supersingular quaternionic.


## Original inputs and remaining scope

The full-$N$ probe list used above is supplied by [the maximal ordinary reduction theorem](R2119-maximal-ordinary-reduction-from-all-prime-power-factors-of-the-original-level.md). It requires the actual full torsion comparison and its stated conductor and Hasse inequalities. The statements here keep the single true auxiliary curve $B$, its actual reduction signs and its residual or full-power conductor sets throughout. The full-power argument uses a map from the complete Hecke algebra to an Artinian coefficient ring; before §2 no lift to one characteristic-zero eigenform is asserted. A fixed set $S$ and a bound depending on $S$ do not provide an absolute bound as that support varies. At inert original poles the ordinary ring-class argument is unavailable.
