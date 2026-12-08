# Ordinary trace rigidity and the size of the cubic contact divisor for a whole Cartan modulus

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。height_recover 冻结源 blob `4e330f781292acfb504b1bb2830549ef2c3c1a35`（24717 字符）；root 与 global 全文复核，kummer_recover 复核原角色、共同迹、多角范数及格筛关键项。下述支撑均为同一原曲线的实际正接触支撑；未获得绝对原素数界。


Let $E/\mathbf Q$ be non-CM, let $J=j(E)$, and suppose $k$ is an **actual** nonsplit Cartan quotient field of $E$ among the seven imaginary quadratic fields of class number one with units $\{\pm1\}$. Select any nonempty set of the original exceptional primes $p>37$ with quotient $k$. At each choose a genuine normalizer layer $W_p=p^{h_p}$. Put $P=\prod W_p$ and $W=\max W_p$. No divisibility hypothesis on any pole, other than what the original representations force, is imposed. In particular $J$ may be integral. Define two rational squarefree integers
$$
 U=\prod_{\substack{q\ge5,\ v_q(J)>0\\3\nmid v_q(J)}}q,\qquad
 V=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q .
$$
These products include the coefficient primes themselves when appropriate. All constants below are effective and uniform over the seven fields. Powers of $\mathrm e$ denote powers of $\exp(1)$.

There are three alternatives, determined by the actual relative CM characters defined below.

1. There is one rational maximal-order CM comparison curve $A'$ for which $E[m]\cong A'[m]$ exactly when $m$ divides the gcd of all pole orders of $J$. In this case there is a pole, and the seven-field exact theorem applies including all the original exceptional primes and all their depths.
2. The quartic obstruction $\theta$ is trivial and the cubic characters are nontrivial. For every $\epsilon>0$,
$$
 U\gg_\epsilon
 \max\left\{P^{(8/9)\mathrm e^{2/3}-\epsilon},
                  W^{(4/3)\mathrm e^{2/3}-\epsilon}\right\}.             \tag{1}
$$
One may replace $W$ in the second term by the product of the layers in any class of equal cubic kernels. The classes do not need to have the same kernel for the first term. There is one rational quadratic twist $E'$ on which, at every split $q$ outside a specified finite set of fixed primes and the divisors of $U$, with $36q^{3/2}<P$, the reduction is good and has **the same integer trace** as the fixed CM curve $A$. At a single layer or within a class of equal cubic kernels, the matching window improves to $9q<\prod W_p$ in that class.
3. The common quadratic character $\theta$ is nontrivial. Its real extension $F/\mathbf Q$ has
$$
 V,\ |\operatorname{disc}F| \gg_\epsilon
 \max\left\{P^{2\sqrt{\mathrm e}/3-\epsilon},
                    W^{\sqrt{\mathrm e}-\epsilon}\right\}.              \tag{2}
$$
If a cubic character at a layer $W_p$ is nontrivial, then also
$$
                   U\gg_\epsilon W_p^{(2/3)\mathrm e^{2/3}-\epsilon}. \tag{3}
$$
If all cubic characters are trivial, the stronger $V\gg_\epsilon P^{2\sqrt{\mathrm e}-\epsilon}$ follows either by the two-root calculation below or from the [common squared-character theorem](R2119-the-common-squared-ideal-character-and-quartic-support-at-an-isolated-prime.md).

In particular an isolated $p=5\bmod12$ is in case 1 or 2 irrespective of its coefficient inertia index or any class group of a division field. An isolated $p=11\bmod12$ is included in the three-way alternative. For any number of primes including a $p=1\bmod4$ **in the selected field**, case 3 is impossible. We give a proof of (1) in which the number of coefficient primes produces no loss. An estimate for each separate exceptional prime would not imply the power of $P$ in (1).

## 1. Characters at the complete layers and their actual conductors

Take the rational CM reference $A$ for $k$ of the seven-field theorem. Write $\lambda_{W_p},\psi_{W_p}$ for the scalar characters of $G_k$ of $E[W_p],A[W_p]$ respectively, taking the orientations matching the own-coefficient Lubin–Tate character. The full-layer ray theorem gives
$$
 \nu_p=\lambda_{W_p}/\psi_{W_p},\qquad
 \nu_p^{12}=1,\qquad \nu_p^{\mathsf c}=\nu_p^{-1}.
$$
These finite-order values are the unique Teichmüller lifts of the values modulo $p$. In particular evaluating a finite angle introduces no loss of $p$-adic depth. Its order divides $p+1$, since it has norm one. Set $\theta_p=\nu_p^6$, $\beta_p=\nu_p^4$. The latter has order one or three. 
[Full-layer ray theorem](../results/R2118-one-ray-ideal-for-all-depths-in-each-class-number-one-field.md). [Local criterion](../results/R2119-a-local-criterion-for-exact-unmarked-cm-torsion-and-complementary-original-primes.md).

We verify the uniform character and support needed below. At a potentially good place of $k$ away from $p$ the restricted finite geometric inertia of $E$ is cyclic: the prime-to-residue characteristic geometric action injects into the $p$-Cartan and the group has order supported on $2,3$. Its elements have orders $1,2,3,4,6$, from their integral trace and determinant one. On any one such inertia element the sixth power of an eigenvalue equals $-1$ for order four and $1$ otherwise, independently of the eigenvalue chosen. The CM reference has scalar geometric units $\{\pm1\}$. At potentially multiplicative places all the selected Tate unipotent parts vanish on the given layers: the entire normalizer has order prime to $p$ on the first layer, and at higher layers a nontrivial unipotent with nonzero nilpotent leading grade cannot belong to the nonsplit Cartan, or to its other coset. Equivalently use the actual Tate divisibility of every pole order by the attained layer. Only the quadratic sign remains on inertia.

At the own coefficient $p$ the original local formula (294.4)–(294.5) evaluates the oriented finite ratio on tame inertia as $\omega_2^{-\delta(p^2-1)/12}$, up to compatible conjugation, with $\delta=v_p(\Delta_{\min})$, so its exact order is $12/(12,\delta)$. The CM reference is good there. This finite factor kills just the same inertia subgroup as the action of the geometric good-reduction group of $E$ on a prime-to-$p$ module: wild inertia is trivial on the finite factor, tame inertia is procyclic, and the quotient orders agree. Its sixth power is consequently the same sign as at the other coefficients. For each finite place and each inertia element, the values of all the $\theta_p$ thus agree. Since $h(k)=1$, an everywhere unramified ordinary character is trivial, proving that these characters on $G_k$ are one character $\theta$. [Own-coefficient inertia](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

On odd primes $q\ge5$ unramified in $k$, inertia of order four can occur exactly at a positive odd valuation of $J-1728$: use the tame defect $12/(12,v_q\Delta_{\min})$ and $J-1728=c_6^2/\Delta$. This includes the own coefficient by the finite-factor calculation. The rational real extension of $\theta$, when nontrivial, is defined by $\widetilde\theta(\mathsf c)=1$ on a complex conjugation and $\widetilde\theta|_{G_k}=\theta$. Its discriminant is at most $24|\operatorname{disc}k| V$, because its odd ramified primes must divide $3\operatorname{disc}(k)V$ and its dyadic exponent is at most three. The condition that the rational prime splits in $k$ will identify its trace test with $\widetilde\theta(q)$.

At all odd $q\ge5$ the geometric order at a potentially good prime contains a factor three exactly when $3\nmid v_q(J)$, necessarily a positive valuation. Quadratic base change preserves this factor, including at primes ramified in $k$. The finite comparison at the own coefficient again gives the same criterion. Away from potentially good primes the geometric sign gives no cubic inertia. The reference units have no cubic part. Thus all primes of the conductor of $\beta_p$ outside $2,3$ lie above $U$, each with exponent at most one (tameness at residue characteristic different from three). At two a cubic character is tame, and at three the completions of these seven $k$ are unramified over $\mathbf Q_3$, and $(1+3\mathcal O)^3=1+9\mathcal O$ by the logarithm. Hence even wild conductor exponents at three are bounded. For every $\beta_p$ its analytic conductor parameter and a single set $\mathcal B$ of all prime ideals above $2,3$, the fixed bad primes of $A$, the field discriminant and the divisors of $U$ satisfy
$$
 |\operatorname{disc}k|\,N\mathfrak f_{\beta_p}\ll U^2,\qquad
                 \prod_{\mathfrak l\in\mathcal B}N\mathfrak l\ll U^2. \tag{4}
$$
A large prime is not adjoined to $\mathcal B$ merely because it is a coefficient; such primes are inert in $k$, and any unramified anticyclotomic cubic character already has value one at an inert prime ideal. At all finite places the existence of a nontrivial cubic inertia character is the same for every $\beta_p$, including the own-coefficient cases just treated. Since $h(k)=1$, either all $\beta_p$ are nontrivial or all are trivial.

If $\theta=1$, no restricted good-reduction inertia element at a finite place has order four, by the local test and the own-coefficient case. Thus every $\nu_p$ globally has order dividing six. The signs $\nu_p^3$ agree on all inertia groups: in a cyclic geometric group of order dividing six the cubed eigenvalue distinguishes the two-part independently of orientation, and the CM scalar sign is fixed across levels. At multiplicative places only the splitting sign occurs. At a coefficient prime its finite ratio has the same tame order and kernel as above, so its cubed sign equals the one read at any other coefficient. By class number one these are one global quadratic character $\kappa$ of $G_k$, invariant under conjugation; extend it to a rational sign with value $+1$ on $\mathsf c$. On replacing $E$ by its rational quadratic twist $E'$ by this character, the remaining ratio on $G_k$ is exactly $\beta_p=\nu_p^4$ at each selected layer. If all $\beta_p$ are trivial and $\theta=1$, the original $\nu_p$ are quadratic, hence give a rational quadratic comparison on the full linear residual module (the outside coset acts by conjugation, and the remaining unit cocycle of norm one is removed by Hilbert 90). The exact seven-field theorem in the stated local-criterion form gives case 1. Conversely a rational comparison implies $\theta=1,\ \beta_p=1$ with the unique matched orientation: on open coefficient inertia multiplication by Lubin–Tate agrees directly and not with its conjugate. In particular no class-number assumption on $k(E[2])$ or on the fields of the three-lines is used.

## 2. A single integral trace polynomial and its interval of equality

Suppose $\theta=1$ and the cubic characters are nontrivial. Let $q$ be a rational split prime outside $\mathcal B$ with $q<P$. It cannot be a pole. Indeed the split decomposition group is interior at every selected layer. The primitive Tate line then gives a scalar Frobenius (the matrix in the Cartan fixing a primitive vector up to scalar must be that scalar), and comparison of its two eigenvalues gives $q=1\bmod P$. None of the selected coefficient primes splits in $k$. Since all $\beta_p$ are unramified here and $A$ is good, $E'$ has unramified residual inertia. It is potentially good by exclusion of poles, so its finite group of geometric inertia, of order prime to every selected $p$, acts faithfully on $E'[p]$. Thus $E'$ is good already over $\mathbf Q_q$. Put $a=a_q(E')$, and let $\pi$ be the Frobenius of $A$ at the chosen place, $t=\pi+\bar\pi$, $\pi\bar\pi=q$. It is a generator of the actual prime ideal, up to the undetermined choice of conjugate. Write $\pi-\bar\pi=y\sqrt{\Delta_k}$ with $\Delta_k=\operatorname{disc}k$, so $t^2-4q=\Delta_k y^2$ and $y\ne0$. The same integer $a$, and the same characteristic-zero $t$, work for every coefficient.

For the layers where $\beta_p(\mathfrak q)=1$, $a=t\bmod W_p$. For every other layer the two possible trace values before reduction are $\zeta_3\pi+\zeta_3^{-1}\bar\pi$ and $\zeta_3^{-1}\pi+\zeta_3\bar\pi$. Their sum is $-t$ and their product is $t^2-3q$. Consequently the entire product of the nontrivial layers divides the one integer $F_q=a^2+ta+t^2-3q$, and
$$
                P\mid(a-t)F_q,\qquad 0<|F_q|<9q.                     \tag{5}
$$
The discriminant of the quadratic in $a$ is $3|\Delta_k|y^2$, nonsquare for these seven fields, proving nonvanishing. With $|a|\le2\sqrt q$ and $|t|<2\sqrt q$ the quadratic form $a^2+at+t^2$ is nonnegative and less than $12q$. This proves the strict upper bound. If $36q^{3/2}<P$, (5) and $|a-t|\le4\sqrt q$ force $a=t$. In particular, when a coefficient $W_p$ nevertheless has nontrivial cubic value at such a prime,
$$
        W_p\mid t^2-q,\qquad (\pi/\bar\pi)^2+\pi/\bar\pi+1=0
                              \pmod{W_p\mathcal O_k}.                 \tag{6}
$$
Here $F_q=3(t^2-q)$ and $q$ is a $p$-unit. For a class of equal cubic kernels, let $M$ be the product of its layers. At every split prime outside $\mathcal B$ with $9q<M$, all the characters in the class are trivial there by $M\mid F_q$ in the opposite case. Now $M\mid a-t$ gives $a=t$. The stated intervals automatically have $q<P$.

For a single such class, choose any one $\beta_p$ representing its kernel. The Hecke Burgess estimate for a fixed imaginary quadratic field in [R229, §§2–5](../results/R229-cubic-hecke-burgess-and-stronger-conductor-growth.md) applies with the upper parameter $\mathcal Q=C U^2$ for a fixed sufficiently large $C$; both inequalities (4) hold with that parameter. Indeed the finite Euler product at $\mathcal B$ on $\Re s=1/2$ costs at most $O_\eta(\mathcal Q^\eta)$ by comparing each factor with $(N\mathfrak q)^\eta$, as in (229.7); the actual primitive conductor in the central value is at most $\mathcal Q$. Setting the filled character $\widetilde\beta(\mathfrak q)=1$ on $\mathcal B$ gives (229.8)
$$
 \left|\sum_{\mathfrak a}\widetilde\beta(\mathfrak a)
       e^{-N\mathfrak a/X}\right|
       \ll_\eta \mathcal Q^{3/16+\eta} X^{1/2}.                      \tag{7}
$$
The sum is over nonzero integral ideals. At an inert unramified prime ideal conjugation fixes that ideal and inverts the cubic character, giving value one. All the ramified rational primes lie in $\mathcal B$. Thus the character is one on all prime ideals up to $M/10$. The smooth ideal estimate (229.11)–(229.13), or R229.1 with the same enlarged parameter, gives
$$
 M\ll_\eta (C U^2)^{3/(8\mathrm e^{2/3})+\eta}.
$$
This proves the second term of (1) with the whole class product, including the largest single layer. It does not require that the coefficient prime contribute a conductor prime. We next prove the uniform first term of (1).

## 3. Removing the sparse exceptional primes for one growing coefficient

Take $W=p^h=\max W_p$, put $\beta=\beta_p$, and let $Y=P^{2/3}/20$, so $36q^{3/2}<P$ for $q\le Y$. Discard bounded $P$ by adjusting constants. For every split rational prime $q\le Y$ outside $\mathcal B$ where $\beta$ is nontrivial, (6) holds. The two roots of $z^2+z+1=0$ belong to the unramified quadratic ring $\mathcal O_{k,p}$; they are distinct and both have norm one, since $\beta\ne1$ implies $3\mid p+1$. For either root $z$ define a rank-two integral lattice
$$
       \Lambda_z=\{b\in\mathcal O_k:b=z\bar b\bmod W\mathcal O_k\}.
$$
The solution set mod $W$ is a free rank-one $\mathbf Z/W$-line (for example lift $z$ to an actual norm-one root and use integral Hilbert 90, or choose the unit $1+z$ with $(1+z)/(1+\bar z)=z$). Each nonzero $b\in\Lambda_z$ has
$$
        0\ne b^2+b\bar b+\bar b^2
        =(\operatorname{Tr} b)^2-Nb=0\bmod W,\qquad
        |(\operatorname{Tr}b)^2-Nb|\le3Nb.                           \tag{8}
$$
The first inequality follows because otherwise $b/\bar b$ would be a primitive cube root in $k$, impossible here. This applies to all lattice points, not just prime generators. The covolume of $\Lambda_z$ in the complex plane is $W$ times that of $\mathcal O_k$, and its shortest nonzero vector has Euclidean length at least $\sqrt{W/3}$.

We prove that the reciprocal-prime sum for these exceptions tends effectively to zero as $P$ grows. Let $L$ be a squarefree product of any fixed split rational primes in $k$, prime to $p$; if constructing $L$ before $p$ is selected, delete $p$ itself, which in fact is inert. For ideals of prime norm away from $L$, count only $b\in\Lambda_z$ with $(Nb,L)=1$. The Chinese remainder theorem on $\Lambda_z/L\Lambda_z$ identifies it with $\mathcal O_k/L\mathcal O_k$. For a split factor $\ell\mid L$, both coordinates in $\mathbf F_\ell^2$ must be units. The proportion of admissible cosets is
$$
                  c_L=\prod_{\ell\mid L}(1-1/\ell)^2 .
$$
A fundamental parallelogram of $\Lambda_z$ has diameter $O_k(\sqrt W)$: a shortest vector has lower bound from (8) and upper bound $O_k(\sqrt W)$ by planar Minkowski, and a shortest complementary vector can have parallel component at most half the first vector and perpendicular component equal to the covolume divided by its length. Counting whole translates of this parallelogram in a disk, with the boundary annulus, therefore gives for each coset of $L\Lambda_z$, uniformly in its translation,
$$
 \#\{b:|b|^2\le x\}=
       {\pi x\over L^2\operatorname{covol}(\Lambda_z)}
       +O_k\!\left(1+{\sqrt x\over L\sqrt W}\right).
$$
For $x<W/3$ there are no nonzero vectors. After summing admissible cosets and the two choices of $z$, counting prime generators by all retained lattice points only increases the count. Prime factors of the fixed $L$ are absent once $W>3\max(\ell\mid L)$. Partial summation from $W/3$ to $Y$ gives
$$
 \sum_{\substack{N\mathfrak q\le Y\\
             \widetilde\beta(\mathfrak q)\ne1}}\frac1{N\mathfrak q}
 \ll_k c_L\,{\log(2Y)\over W}+O_{k,L}(1/W).                          \tag{9}
$$
If $Y<W/3$ the sum is empty. Each prime ideal on the left has a generator $\pi$ counted here; signs and conjugates cost only an absolute factor. The proof of (9) counts primes by an upper sieve with fixed modulus, without any unproved distribution of primes in lines modulo the growing $W$.

Now $\log P\le\sum_{r^j\le W}\log r\ll W$ by the elementary Chebyshev bound, and $W\to\infty$ whenever $P\to\infty$. For any prescribed positive error, choose $L$ first so that $c_L$ is small enough: the reciprocal sum of split primes of each fixed $k$ diverges, and the product can be found effectively by actual prime enumeration. Next make $W$ sufficiently large that the second error in (9) is below the same tolerance. Thus (9) is $o(1)$, effectively and uniformly over the seven fields, regardless of the number of true primes dividing $P$. Without the fixed rational-prime sieve the elementary lattice leading term need only be bounded, which would not suffice at the claimed endpoint.

Fix $1<s<\mathrm e^{2/3}$ and put $X=Y^s$. The total exponential weight of all $Y$-smooth ideals on which $\widetilde\beta\ne1$ is $o(X)$: each has a prime ideal from (9), and the weight of all ideals divisible by $\mathfrak q$ is at most $C_k X/N\mathfrak q$ by the fixed-field count (229.9). This estimate holds here because $N\mathfrak q\le Y<X$. On other smooth ideals the filled character equals one, and everywhere else its real part is at least $-1/2$. The smooth ideal estimate (229.11) thus gives
$$
 \Re \sum_{\mathfrak a}\widetilde\beta(\mathfrak a)e^{-N\mathfrak a/X}
 \ \ge\ \operatorname*{Res}_{z=1}\zeta_k(z)\,X
       (1-\tfrac32\log s)+o(X)\gg_s X.
$$
For any $c_0<(8/9)\mathrm e^{2/3}$, choose $1<s<\mathrm e^{2/3}$ with $3c_0/8<s/3$. If $U\le P^{c_0}$ then (7), divided by $X$, is $O(P^{3c_0/8+O_{c_0}(\eta)-s/3})$, tending effectively to zero on taking $\eta$ small. This proves the first term of (1). The elementary lattice sieve only uses the largest true layer, while the exact small trace interval to which it applies uses the whole $P$.

## 4. The branch with true relative order four

Suppose $\theta\ne1$. Its discriminant control was proved in §1. Apply [R224, Theorem 224.1](../results/R224-smooth-ideal-detection-and-integral-j-conductor-growth.md) to the fixed imaginary field $k$ and the **nontrivial real** field $F$ cut out by the real extension of $\theta$. With a fixed exclusion product of $2,3,\operatorname{disc}k$ and the bad primes of $A$, that theorem produces an unramified rational prime
$$
 \chi_k(q)=1,\quad\chi_F(q)=-1,\quad
                q\ll_\eta |\operatorname{disc}F|^{1/(2\sqrt{\mathrm e})+\eta}.
                                                                    \tag{10}
$$
The fixed exclusion product is admissible after fixing the exponent in R224; no prime of $U$ has been excluded merely for being in $U$. If $q\ge P$ the needed inequalities $P\ll q^3,\ W\ll q^2$ both hold. Otherwise a pole is excluded by $q=1\bmod P$ at a split pole. At a potentially good split place choose an arithmetic Frobenius lift $\phi$ whose action on a good model supplies an integer trace $a$ over $\mathbf F_q$. One can do this without making different choices for different $p$: start with any finite Galois extension giving good reduction, take an unramified compositum of degree divisible by the order of the chosen Frobenius in the original finite extension, and fix the graph of its action together with the generator of the enlarged unramified part. The new extension over the fixed field is unramified, so good reduction descends there by Néron–Ogg–Shafarevich. The fixed field has residual degree one. A Frobenius of that field has a single characteristic polynomial on all prime-to-$q$ Tate modules, with $|a|\le2\sqrt q$. One may also use the explicit totally ramified good-reduction construction of [R233, §3](../results/R233-quadratic-difference-character-and-common-conductor-growth.md). The CM reference already has good reduction with characteristic-zero Frobenius $\pi$, $t=\pi+\bar\pi$, $N\pi=q$. The sixth-power value for this same lift is $-1$ at every selected coefficient, even when there is nontrivial cubic inertia at $q$.

The six possible characteristic-zero root-of-unity phases are $z\in\mu_{12}$ with $z^6=-1$. In a compatible embedding into the unramified quadratic coefficient field,
$$
                   a=z\pi+z^{-1}\bar\pi\bmod W_p
$$
for one such $z$ at each coefficient. If $k=\mathbf Q(\sqrt{-2})$ or one of the other six fields, $k\cap\mathbf Q(\zeta_{12})=\mathbf Q$: the three quadratic subfields of the latter are $\mathbf Q(i),\mathbf Q(\sqrt3),\mathbf Q(\sqrt{-3})$. The six displayed traces form a Galois-stable multiset because both $z\mapsto z^u$, $(u,12)=1$, and $z\mapsto z^{-1}$ permute the allowed phases. No trace is rational. If $T=z\pi+z^{-1}\bar\pi$ were rational, the nonreal algebraic integer $z\pi$ would generate an imaginary quadratic field by its trace and norm. Its twelfth power $\pi^{12}$ generates $k$, since the two ideals over the split $q$ are distinct. Thus $z\pi\in k$ would give $z\in k$, impossible. Each real trace has absolute value at most $2\sqrt q$. The product of $a-T$ over all six phases is therefore a nonzero rational integer of absolute value at most $(4\sqrt q)^6$ and it is divisible by the **whole** $P$. The two phases $z=\pm i$ give one rational polynomial of degree two; the four phases of order twelve give one of degree four. The corresponding individual polynomials are likewise nonzero at $a$, so every $W_p\le (4\sqrt q)^4$. If every $\beta_p$ is trivial all phases belong to the first pair, giving $P\le 16q$. Substituting (10) proves (2) and the asserted stronger special case.

For (3), take any one nontrivial $\beta_p$. Apply the cubic filled-character estimate of §2 with (4), to obtain a split prime outside $\mathcal B$ with $\beta_p(\mathfrak q)\ne1$ and $q\ll_\eta (C U^2)^{3/(8\mathrm e^{2/3})+\eta}$. If $q<W_p$, it is not a pole. Choose the degree-one good Frobenius lift just described; $\beta_p$ is unramified at $q$, so the phase $z$ has nontrivial cubic part. If it has order three or six, its trace is in the real quadratic subfield of $k(\zeta_3)$. If it has order twelve, its trace lies in the real subfield of $k(\zeta_{12})$, of degree four. In either case the same nonrationality proof gives $W_p\le(4\sqrt q)^4$ by the integer norm of $a-T$. This inequality also holds when $q\ge W_p$. The bound for $q$ and inversion now give (3).

The single-layer estimates on the strict index-three own-inertia branch recover the corresponding earlier Hecke norm arguments once its exact $p$-factor in the cubic conductor is included. [R229](../results/R229-cubic-hecke-burgess-and-stronger-conductor-growth.md), [R232](../results/R232-quadratic-trace-field-and-linear-prime-obstruction.md), and [R233](../results/R233-quadratic-difference-character-and-common-conductor-growth.md) state their applications under that strict inertia hypothesis. Here the own-coefficient support in (4) is tested on $J$ itself at every depth. The new whole-modulus trace identity, removal of the sparse order-three norm lines and effective lower bound (1) allow the cubic characters to vary across arbitrarily many coefficient layers. No corresponding absolute upper bound for $U$ or $V$ has been deduced, so unrestricted original exceptional primes remain open.

## 5. Explicit norm polynomials and analytic audit

The phase norm calculations in §4 can be written entirely in integers. Put $d=|\Delta_k|$, so $d y^2=4q-t^2$. The two phases $\pm i$ give
$$
 f_2(a)=a^2-dy^2=a^2+t^2-4q.
$$
The four primitive twelfth-root phases give
$$
 f_4(a)=\prod_{\epsilon,\delta\in\{1,-1\}}
 \left(a-\frac{\epsilon\sqrt3\,t+\delta\sqrt d\,y}{2}\right)
 =a^4-(t^2+2q)a^2+(t^2-q)^2.
$$
Consequently the six-phase polynomial is $f_2f_4$. These formulas also show directly that each selected layer divides its applicable integer factor and that the product of all distinct coefficient layers divides the six-phase integer. The nonvanishing proof in §4 is essential and is retained; an integer norm is not assumed nonzero merely because it has bounded degree. In §2 the identity is $(a-t)F_q=a^3-3qa-t^3+3qt$.

The root reread all of [R229](R229-cubic-hecke-burgess-and-stronger-conductor-growth.md), checked R232's strict original-inertia setup, and had already read all of R233. It checked the primary [Yang manuscript](https://arxiv.org/pdf/2305.10719), Corollary 1.2 (1.3), the introduction's $t$-twist and $\mathbf1\boxplus\mathbf1$ specialization, and §§3.6.4 and 7.1.2 for the deformation and amplifier input used in R229's effectivity argument. The published source is [Compositio Mathematica, DOI 10.1017/S0010437X26103327](https://doi.org/10.1017/S0010437X26103327). These are fixed-field estimates; the maximum over seven fields is finite, and no constant is asserted uniform over arbitrary quadratic discriminants.

For §3, every nonzero lattice vector has the lower bound (8), so a uniformly short basis exists before any translated lattice count is used. The order of choices in (9) is fixed $L$ first, followed by growing $W$. Effective divergence of reciprocal split primes follows also from [Garcia–Lee, Theorem 1 (B1), (B2)](https://arxiv.org/pdf/2007.10313), subtracting the bounded inert-degree-two and ramified contributions. Thus the fixed sieve can be selected effectively, and the subsequent constants are allowed to depend on this already fixed $L$. The inequality $\log P\le\psi(W)$ then removes dependence on the number of coefficient primes. These checks are specific to the new whole-product estimate; the earlier single-prime conductor bounds are not counted again.
