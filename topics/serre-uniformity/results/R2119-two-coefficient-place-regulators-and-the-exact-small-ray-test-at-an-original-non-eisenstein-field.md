# Two separate coefficient-place regulators for every original non-Eisenstein rotation field

Let $E/\mathbf Q$ be non-CM with an original nonsplit-normalizer coefficient $p>37$ and actual rotation field $K$. Suppose that $K\ne M=\mathbf Q(\sqrt{-3})$. Put $k=KM$, $n=p+1$, $T=p^2-1$, $D_E=\mathbf Q(\mathbf P E[p])$, and $S=\{q:v_q(j(E))<0\}$. Define $A=A_1:y^2=x^3+1$, $\mathcal O=\mathbf Z[\zeta_3]$,

$$
   b=-1728\Delta_E^\epsilon,\quad \epsilon\in\{1,-1\},\
   \epsilon\equiv p\bmod6,\qquad
   L=k H_p(K) D_E(b^{1/6})\,M(A[p]),\qquad G=\operatorname{Gal}(L/k).

$$
Here $H_p(K)$ is the ring class field of conductor $p$. This $L/k$ is abelian. All tests below take place in this explicit ray-class base. No auxiliary Mordell points or their division fields are adjoined. Since $K$ is inert at $p$, there are two primes $v_+,v_-$ of $k$ above $p$, both of residue degree two: when $p$ splits in $M$ they extend its two primes, and when $p$ is inert in $M$ it splits in the compositum over either quadratic completion.

We use ordinary multiplicative notation $U_w^i=1+\mathfrak p_w^i$ for $i\ge1$. For a fixed prime $v$ of $k$ above $p$ and integer $b_0\ge1$ define the $\mathbf F_p[G]$-module and digit map

$$
 {\cal D}_v(b_0)=\bigoplus_{w\mid v} U_w^{b_0}/U_w^{b_0+1},\qquad
 d_v(x)=(x\bmod U_w^{b_0+1})_{w\mid v}\quad
       \left(x\in L^\times,\ x\in U_w^{b_0}\ \forall w\mid v\right).

$$
Each local summand is the additive group of its residue field after a choice of uniformizer. We specify two residual two-dimensional representations $V_+,V_-$ of $G$ below; they come directly from the actual rotation labeling and the CM torsion of $A$. Their coefficient endomorphism field is $\mathbf F_{p^2}$.

**Theorem.** Put

$$
\begin{array}{c|c|c|c}
& e(L_w/\mathbf Q_p)& b_0 & b_{\rm lo}\\ \hline
p=1\bmod6&T/2&(p^2+1)/2&\text{split}\\
p=5\bmod6&T&p^2-p+1&p^2-(n/3-1)(p-1)
\end{array}

$$
where $w\mid p$. For $v=v_+$ or $v_-$, use $V_v$ from the matching column of the actual representation, as in §§1–2. Then

$$
 \dim_{\mathbf F_{p^2}}
       \operatorname{Hom}_{\mathbf F_p[G]}({\cal D}_v(b_0),V_v)=1.    \tag{1}

$$
Any nonzero map $\Lambda_v$ in (1) is onto on *each separate summand*. Let $v'$ be the other prime. Suppose $x\in L^\times$ satisfies

* $x\in U_w^{b_0}$ for every $w\mid v$;
* $v_w(x)\equiv0\bmod p$ at every finite $w$ away from $p$ and the rational primes $S$;
* if $p=5\bmod6$, $x\in U_w^{b_{\rm lo}+1}$ at every $w\mid v'$. For $p=1\bmod6$, **all** valuations and units are allowed at $w\mid v'$.

There is no restriction at any prime over $S$. Both actual tests, using the respective $x$'s at their own ends, require

$$
                              \Lambda_v(d_v(x))=0.                    \tag{2}

$$
The map in (2) is obtainable by linear algebra from $L/k$, the labels, the pole list and the residual torsion type; its kernel is independent of all scalar choices. Finding one $x$ with a nonzero computed digit sum excludes this original input. The tests allow empty $S$ as well as arbitrary pole supports. No assertion is made that such an $x$ always exists.

The underlying global extensions supply a joint $(\mathbf Z/p)^4$ quotient of a ray class group of $L$, split over every place above $S$. The two summands are distinguished at the two original coefficient places on this **same** base, each with exact top break $b_0$ on its own side. The nonzero maps of the full direct sums (1), including their relative scalars across the places $w\mid v$, turn this information into the two explicit regulators. Testing only the size of a ray class group would lose the marked digit constraints.

## 1. The split case and the exact conductor at its one active side

Assume $p=1\bmod6$. Fix the prime $\alpha\mid p$ of $\mathcal O$ whose action on $A$ has connected reduction kernel at $v_+$, writing $\alpha$ also for a generator. Its conjugate has étale reduction kernel at that prime. Let $\rho$ be the two-dimensional $\mathbf F_p$-representation on the two primitive rotation characters $\bar\theta,\bar\theta^{-1}$ over $\mathbf F_{p^2}$; here $\theta$ is the actual rotation obtained in the good tangent coordinate of $E[p]$. Fix $u^6=b$, let $\kappa(g)=g(u)/u$ on $G_k$, and write $\lambda_\alpha,\lambda_{\bar\alpha}$ for the two residual characters of $A[p]$ over $M$. Set

$$
 V_+=\rho^\vee\otimes\lambda_\alpha\kappa_\alpha^{-1},\qquad
 V_-=\rho^\vee\otimes\lambda_{\bar\alpha}\kappa_{\bar\alpha}^{-1}.

$$
In these formulas $\kappa$ is evaluated in the indicated CM residue component. Characters are restricted to $G_k$ and factor through $G$. Changing the initial line does not change their isomorphism classes.

We recall precisely the genuine points used in the four-direction ordinary-class theorem; its auxiliary field does **not** enter here. The $p+1$ actual normalized neighbors on $A$ belong to $kD_E(u)$ and have common reduction at $p$. Apply the integral lifts of the symmetric two-dimensional idempotent for $\{\theta,\theta^{-1}\}$ and its translate by a generator. The two resulting rows $W_0,W_1$ are formal at every $p$-place. At $v_+$, in the chosen orientation, the first coefficients of $W_0,W_1$ in depth $1/n$ are a nonzero common scalar times $1,\bar\theta(s)$. These elements are independent over $\mathbf F_p$. All embeddings above $v_+$ preserve the assertion: $G_k$ permutes the genuine labels by rotations, acts through scalar CM deck units, and preserves the span of the two rows by invertible coefficient matrices modulo $p$. A $p$-multiple of another good formal row cannot alter the first coefficient at depth $1/n$: the possible minimum after multiplication is at least $p/n>1/n$ in the local marked field of ramification index $n$. Alternatively conjugate the two division characters themselves, using normality. Complex conjugation interchanges the two primes and conjugates the row span by the integral substitution $s\mapsto s^{-1}$ and a common unit, as in the cited theorem. At each true $q\in S$ all original scaled points are good formal points, from the negative valuation of $x^3=-j(E/U)/1728$, so their divisions are split there.

Over $L$ the two $\alpha$-division translations of these rows give $V_+$, and the two $\bar\alpha$-divisions give $V_-$, jointly $V_+\oplus V_-$. For reference, fullness holds first over the prime-to-$p$ torsion base by the true depth at each connected side, and the two constituents are nonisomorphic: on the $6n$-th power of a tame inertia generator the two scalar factors are cyclotomic to power $6n$ and trivial, respectively, whereas the rotations and deck units are trivial. A rotation of order at least $n/2$ has no $\mathbf F_p$ eigenvalue even after either scalar twist. Its difference from one generates both translation modules by commutators. Thus extending by $H_p(K)$, abelian over $k$, preserves the full four translations. This works even if the class number of $K$ is divisible by $p$. The extension at other primes away from $p$ is unramified: $L$ includes $A[p]$, so its finite potentially good inertia at such primes is trivial, and divisions are finite étale on the good model.

At $p$, $D_E/k$ has tame inertia of order $n$, since the potential index three on the original tangent cannot reduce the projective inertia when $3\nmid n$. The ring class field has prime-to-$p$ inertia dividing $n$, and the sixth root of $b$ has ramification degree at most two since $3\mid v_p\Delta_E$ (the supersingular reduction cannot have $j=0$). The torsion of $A[p]$ has tame inertia of exact order $p-1$, from its ordinary connected and étale factors. In a compositum of these tame fields the order of inertia is the least common multiple of the orders, since tame inertia is procyclic. This gives $e=T/2$, regardless of unramified degrees. The field $H_p(K)$ contributes no unramified $p$-part locally: a Frobenius lift at inert $p$ is a reflection and squares to one. This last observation is not needed for the digit linear algebra of §3.

Over $l=L_w$ for $w\mid v_+$ take any nonzero $\mathbf F_p$-linear combination $W$ of the two rows at level one. A primitive $\alpha$-preimage is formal with absolute parameter valuation $1/(np)$, by the purely inseparable degree-$p$ special isogeny and the unit linear coefficient divided by $p$ on the unramified good model. This holds for all representatives of the combination obtained from integral rows with those divided first coefficients. Its field $l(Z)/l$ is cyclic of degree $p$, totally ramified, because $l$ contains the $\alpha$-torsion and $p\nmid e$. Normalize $v_{l(Z)}$ by giving its uniformizer valuation one. The parameter $z=t(Z)$ then has value $e/n=(p-1)/2$. For $\sigma\ne1$ of the local cyclic group, the formal difference $\sigma Z-Z$ is a nonzero $\alpha$-torsion point, of absolute parameter valuation $1/(p-1)$. The formal group difference from the ordinary difference of the two coordinates is a unit multiple, and hence

$$
                   v_{l(Z)}(\sigma z-z)=pe/(p-1)=p(p+1)/2 .

$$
Choose $j,t\in\mathbf Z$ with $j(p-1)/2+pt=1$; $z^j\pi_l^t$ is a uniformizer and $j$ is prime to $p$. Therefore the lower and upper cyclic break agrees with $v_{l(Z)}(\sigma z/z-1)$, which is

$$
                              b_0=(p^2+1)/2=e+1 .

$$
The nonzero combinations run over all nontrivial cyclic quotients of the local $V_+$-extension. They all have this same break, so its upper ramification group at $b_0$ is all $V_+$ and immediately afterwards is zero. In particular the $b_0$-digit maps onto $V_+$. At every $w\mid v_-$, $[\alpha]$ has unit derivative on the formal group, where both rows lie. It is an automorphism on that group, and its torsion is already in $L$. Thus $V_+$ splits completely there. The conjugate assertion holds for $V_-$. This proves the active/inactive statement, with an exact single active break for each plane.

## 2. Two different breaks at the same place in the inert case

Now $p=5\bmod6,\ K\ne M$. Let $\chi=\operatorname{Teich}(\lambda_{1,p}^{p-1})$ be the projective character of $A$ over $M$ in the chosen tangent orientation. At $v_+$ take the original $\theta$ in the matching good tangent orientation and write

$$
 \Xi_+=\theta\kappa,\qquad \Xi_-=\theta^{-1}\kappa,\qquad
 V_+=\mathbf F_{p^2}(\lambda_{1,p}\bar\Xi_+^{-1}),\
 V_-=\mathbf F_{p^2}(\lambda_{1,p}\bar\Xi_-^{-1}).

$$
The group on $D_E$ reflects $\theta$ over the other place of $k$ above $p$. The two residual modules are nonisomorphic: the two projectors are exchanged over $G_M$ by a reflection on the source, keeping the CM coefficient embedding. Their different scalar characters over $G_k$ cannot be exchanged by Frobenius on coefficients since on $i^{12}$ that would require $p+1\mid12$. Both are irreducible, with $i^{12}$-exponents $12(2-p)$ and $12p$, neither an $\mathbf F_p$-scalar for $p>37$. The same genuine residual divisions and commutator argument as in the four-direction theorem give a joint quotient $V_+\oplus V_-$ over $L$, split at every true pole, unramified away from $p$.

Here each $l=L_w$ at $p$ equals $m(A[p])$, $m=\mathbf Q_{p^2}$, with absolute ramification index $T$ and residue field $\mathbf F_{p^2}$. On the good unramified target $A[p]$ has full tame CM inertia $\mathbf F_{p^2}^\times$, which is already the whole local linear image over $m$. The projective fields of $E$ and its ring class field contribution lie locally in $d_0=m(p^{1/n})$: their tame inertia divides $n$ and the square of a Frobenius lift fixing $p^{1/n}$ is trivial, since $K$ is inert. A sixth root of the rational $b$ is in $d_0$, since $6\mid n$ and rational units are sixth powers in $m$. Finally $d_0\subset m(A[p])$ by the full projective inertia computation for $A$. These facts prove the local assertions without an unramified twist ambiguity.

On $G_m$ at $v_+$ we have $\Xi_+=\chi$. Indeed the difference of the tame exponents on inertia is $-\delta n T/12$, a multiple of $T$, since the only odd minimal discriminant valuations $3,9$ force $p=3\bmod4$ and then $12\mid n$. On a square of Frobenius fixing $d_0$ all the factors are trivial. Thus the other local source character is $\Xi_-=\chi^{-1}\kappa^2$. In the cyclic field $d_0/m$ it has order component $\chi^a$ with

$$
           a\in\{n-1,\ n/3-1,\ 2n/3-1\},
           \qquad 1\le a<n.                                           \tag{3}

$$
Indeed on inertia $\kappa^2$ has exponent $v_pb\cdot T/3$ in $\omega_2$, so its $\chi$-exponent is $v_pb\cdot n/3$. Notice that $a>1$ throughout. At the other place the roles of the two global characters are exchanged, since $K\ne M$ grants a reflection fixing $M$.

On the active side the original $p$-preimage parameter has absolute valuation $1/(np^2)$, because the projected mark on $A$ is formal of depth $1/n$. The local field thus has degree and ramification index $p^2$ over $l$, gives all of $V_+$, and its group is the translations. In its normalized valuation a preimage parameter $z$ has value $p-1$; its difference under a nonzero translation has value $p^2$, since nonzero torsion on the unramified supersingular model has absolute depth $1/T$. Forming a uniformizer $z^j\pi_l^t$ with $j(p-1)+p^2t=1$ gives break $b_0=p^2-p+1$ for every nontrivial element. Thus upper and lower breaks agree, and the local $b_0$-digit maps onto the plane.

For the other plane at that same place, the source row modulo $p$ belongs to the $\chi^a$-part of $A(d_0)/p$. This is a statement in the actual local field because the raw label coordinates and the sixth root are there. In $A(d_0)^\wedge_p$ this integral idempotent part is free of rank one over $\mathcal O_p$, by the open formal logarithm, the normal basis theorem, $n$ prime to $p$, and the absence of $p$-torsion at index $n$. The reduction group has prime-to-$p$ order. A generator of this component has depth $a/n$. Indeed all formal points of $d_0$ have depth at least $1/n>1/T$, so multiplication by $p$ increases depth by exactly one. Projecting a formal parameter $(p^{1/n})^a$ onto the integral character component preserves its nonzero first term (the tame first character on the uniformizer is $\chi$); all multiples by $p$ have depth $>1$. This projected point is a generator, and any other primitive vector differs by a CM $p$-adic unit, preserving that depth. These assertions may be interpreted in the compact formal group; acting on it by $\mathcal O_p$ is the continuous extension of the integral CM action. Representatives modulo $p$ do not change any existing depth $<1$.

Consequently the other local row is either $p$-divisible, giving the split class, or has a representative of depth exactly $a/n$. In the latter case any division parameter has absolute valuation $a/(np^2)$. This forces ramification even when $a=n-1=p$. Local inertia in the translation group is invariant under $G_m$; the character there is $\omega_2^{1-a(p-1)}$ on inertia of the lower field. It is irreducible over $\mathbf F_p$: its exponent is $1-a(p-1)\equiv1+2a\bmod n$, an odd number, whereas $n$ is even; thus $n$ cannot divide it. The full two-dimensional translation group is therefore inertia, and all its ramification groups are either zero or that full group. For any nonidentity $\sigma$ in it the integer valuations of a preimage parameter $z$ and difference $\sigma z-z$ are $a(p-1)$ and $p^2$, respectively. If $B$ is its unique break, $v(\sigma z/z-1)\ge B$ for any $z\ne0$: express $z$ as a power of a uniformizer times a unit and use the definition of the lower filtration. This yields

$$
               B\le p^2-a(p-1)\le b_{\rm lo}<b_0 .                    \tag{4}

$$
This proof does not invert $a$ modulo $p$. It therefore includes the order-$n$ component $a=p$, which would invalidate the naïve uniformizer calculation. Swapping the primes proves the same bound on the inactive side for the other plane.
There is a sharper, directly usable choice of the wrong-side cutoff. In (4), if $a\ne p$, one can use $B_a=p^2-a(p-1)$, with equality whenever the row is nondivisible: $a(p-1)$ is then prime to $p$ and the same uniformizer construction works. If $a=p$, use $B_p=1$. To see this last exact value in the nonsplit local case, write $z=\Pi^{p(p-1)}u$ with $u$ a unit in the translation field. For every nonidentity $\sigma$, the contribution of the first factor to $\sigma z/z-1$ has valuation $>B$ since the $B$-th unit graded piece is killed by $p$. The unit factor also has valuation of its quotient minus one $\ge B+1$, by the defining lower filtration. Thus $B<p$, since the true valuation of $\sigma z/z-1$ is $p$. The tame action of $\operatorname{Gal}(l/m)$ on the $B$-th unit digit of $l$ is $\omega_2^B$: one may use as uniformizer a nonzero formal $p$-torsion parameter, on whose first digit the tame action is $\omega_2$. Local Artin reciprocity maps this digit onto the wrong-side translation group. Its character is $\omega_2^{1-p(p-1)}=\omega_2^p$; an isomorphic two-dimensional $\mathbf F_p$-module on the residue field has exponent congruent to $1$ or $p\bmod T$. Since $1\le B<p$, $B=1$. If the row is already divisible the split extension meets every one of the proposed bounds. Hence whenever $3\mid v_pb$, including all good original coefficient primes, the second-side local requirement in (2) reduces to $x\equiv1\bmod\mathfrak p_w^2$ at that side. Neither a strict inequality between the two conductors nor this last exact weak conductor follows from a ray-class rank count alone.

## 3. The unique weighted digit functional

Let $v$ be one of the two active ends, $w\mid v$, $l=L_w$, $D_w=\operatorname{Gal}(l/k_v)$, $F=\kappa_w$. Here $k_v=m=\mathbf Q_{p^2}$. The tame inertia has order $e=T/2$ or $T$; it is the full inertia in $l/m$ and its map $i\mapsto\overline{i(\pi_l)/\pi_l}$ identifies it with the subgroup of order $e$ in $\mathbf F_{p^2}^\times$. This identification uses the tame character on the uniformizer; changing the uniformizer by a unit does not change its inertia reduction. On $U^{b_0}_w/U^{b_0+1}_w\simeq F$ the character is its $b_0$-th power. Its image generates $\mathbf F_{p^2}$ as an algebra over $\mathbf F_p$. In the split case $b_0=e+1$. In the inert case $b_0=T-p+2$, and $n\nmid b_0$ since $b_0\equiv3\bmod n$. In particular the inertia element has a nonrational eigenvalue in both cases.

The actual top local Artin map already exhibits a nonzero $D_w$-homomorphism from $F$ to $V_v$, onto $V_v$. Fix the identification of the target field $\mathbf F_{p^2}$ such that this comparison with the local inertia is linear. Any inertia-equivariant competing map is then $\mathbf F_{p^2}$-linear: the multiplication operators from this tame character generate the whole coefficient field. Since $L/k$ is abelian, a residue Frobenius lift $\phi\in D_w$ acts on the target by a scalar $d\in\mathbf F_{p^2}^\times$. On the source it acts, in the chosen uniformizer coordinate, by $y\mapsto c\,y^{p^2}$ where $c=\overline{\phi(\pi_l)/\pi_l}^{\,b_0}\in F^\times$. Every $\mathbf F_{p^2}$-linear functional on $F$ is $y\mapsto\operatorname{Tr}_{F/\mathbf F_{p^2}}(z y)$. Commuting with $\phi$ gives

$$
                       zc=(dz)^{p^2}.

$$
The ratio of any two nonzero solutions lies in $\mathbf F_{p^2}^\times$; existence is given by the actual local Artin map, or can first be checked directly as a norm condition on $c/d$. This proves local Hom dimension one. It also gives a finite residue-field algorithm for its kernel, including arbitrary unramified residue degree. Equivalently one can solve the finite matrices defining $D_w$-equivariance over $\mathbf F_p$, without naming a coefficient embedding.

Now ${\cal D}_v(b_0)$ is the induction of that single local summand from $D_w$ to $G$. Any $G$-map on it is obtained by transporting the local map $\lambda_w$ to all summands and adding: in a fixed identification its value at $(y_{w'})_{w'\mid v}$ is

$$
              \sum_{g\in G/D_w} g \lambda_w(g^{-1}y_{gw}).

$$
This expression is independent of the chosen coset representatives. It proves (1) by induction-restriction, even when $p\mid |G|$. Only one overall scalar remains free. In particular the relative weights across the $w$'s cannot be chosen independently to make (2) hold. The actual global reciprocity map on the $b_0$-th principal-unit ideles has these weights: it is $G$-equivariant, and its restriction at $w$ is the nonzero local Artin map already proved. A principal idele of $L$ maps to zero. For an $x$ as in the theorem, all places outside $p,S$ contribute a multiple of $p$ times an unramified Frobenius; $S$ splits, and at the other coefficient prime the allowed inputs map to zero by the splitting or the conductor bound there. The complex places contribute nothing. The remaining term is exactly the displayed sum of local digits, proving (2).

Here is a finite way to perform the global part of this test, including ordinary class-group contributions to potential relations. Start with the multiplicative group of classes of $L^\times/L^{\times p}$ with valuations divisible by $p$ outside the finite set of primes above $S\cup\{p\}$. It is obtained from units with these primes inverted and the $p$-torsion of their ideal class group: send such an element to the class of its valuation divisor divided by $p$ away from this set. The kernel consists of units with these primes inverted modulo $p$-th powers, and lifting representatives of the $p$-torsion gives the remaining classes. At the specified $p$-places impose membership in the indicated local unit levels modulo $p$-th powers, by arithmetic of the finite local Kummer quotients. A simultaneous global representative in the required unit levels exists for each surviving class, by local solutions and weak approximation applied to the correcting $p$-th powers. If two such representatives differ by a $p$-th power, their total digit has the same value under $\Lambda_v$. This can also be checked locally before invoking an original curve: if $y^p$ has depth $b_0$ in $l$, then $y$ is congruent to one in its residue field. For $j=v_l(y-1)$, the possible depths of $y^p-1$ are $pj$ when $j<e/(p-1)$, $e+j$ when $j>e/(p-1)$, and at least $pe/(p-1)$ when equality holds. In either residue class above, $p\nmid b_0$ and $b_0<pe/(p-1)$. For $j>e/(p-1)$ also $e+j>pe/(p-1)>b_0$. Hence no $p$-th power has exact depth $b_0$, and two such representatives even have identical individual $b_0$-digits. This makes (2) a finite test with the stated data, without presuming the true marked points known to the tester.

The tests concern the genuine denominator primes on a single original curve. Passing all the digit tests can occur and is not a proof of existence of that curve, nor does the construction ensure that an arbitrary chosen rational prime occurs among its poles.
## 4. Exact extension criterion using the smaller, prime-to-$p$ base

All preceding assertions also hold with

$$
                     L_{\min}= kD_E(b^{1/6})\,M(A[p])

$$
in place of $L$. The construction of the two residual degrees needs only this torsion base. Its $p$-ramification indices and active/deeper breaks are the same, by the local calculations without the ring class factor. Its full Galois group $G_{\min}$ over $k$ has order prime to $p$. This base gives a converse for the purely class-field question and a smaller finite computation.

Fix a candidate rotation module and deck character giving the tame comparison and Hom line of §3 (the latter can be checked first). At an end $v$, form the elementary abelian quotient $R_v$ of the ray class group on $L_{\min}$, with exponent $b_0+1$ at all the primes above $v$. In the split case delete the primes above $v'$, imposing complete splitting there. In the inert case prescribe the wrong-side modulus of exponent $b_{\rm lo}+1$, or its sharper value in §2, at each prime over $v'$. In both cases delete the classes of all primes above $S$ and take the quotient by $p$. There is a natural map $j_v:{\cal D}_v(b_0)\to R_v$ from the top principal-unit ideles. Then (2) for all the indicated $x$ is equivalent to the existence of a $G_{\min}$-equivariant surjection $R_v\to V_v$ whose composite with $j_v$ is the prescribed $\Lambda_v$.

Indeed $\ker j_v$ consists precisely of the digit vectors coming from the principal elements in (2), up to inversion, which does not change their span. In the idelic presentation, a relation in the elementary ray quotient is a principal idele times a $p$-th power idele and the allowed local factors: full multiplicative groups at the split primes, units at unramified primes, and prescribed higher units at the modulus primes. At the finitely many modulus places approximate the $p$-th-power correcting idele's local roots simultaneously by one element of $L_{\min}^\times$ as closely as the moduli require. Multiplying the principal element by this global $p$-th power makes it have the claimed top digit and wrong-side unit depths, and preserves all other valuation congruences. Conversely its divisor and its actual digits give such a relation; away from the modulus and split primes a valuation multiple of $p$ is removed by an idele $p$-th power and an integral unit. This proves the kernel assertion. Thus (2) is exactly factorization of $\Lambda_v$ through the image of $j_v$. An $\mathbf F_p$-linear extension of the resulting map to all of $R_v$ exists by elementary linear algebra. Average it $G_{\min}$-equivariantly, dividing by the prime-to-$p$ group order. The average preserves its prescribed value on the invariant subspace $\operatorname{im}j_v$, so is surjective. This proves the converse. No averaging over a group of order divisible by $p$ is being used for the larger field $L$.

If both tests pass on the smaller base, the two equivariant class-field quotients they provide are simultaneous. Pull them to the common ray group with exponent $b_0+1$ on both sides and the same deletion at $S$; the restrictions and splitting conditions are surjective quotients of this group. Their joint image is the direct sum because $V_+$ and $V_-$ are nonisomorphic simple modules. Conversely any joint class-field realization with the prescribed digits and opposite-side conditions requires both tests. This is an exact realization test for those local reciprocity quotients. It is not a converse to the existence of a nonsplit-normalizer representation of an elliptic curve.

## 5. The complete local Kummer symbols on arbitrary elements supported at the poles and coefficient

The preceding digit regulators admit a two-column form with no congruence hypothesis at any place above $p$. Retain $L_{\min},G_{\min}$ and the true set $S$. Write

$$
 {\cal T}_{p,S}(L)=
 \{x\in L^\times/L^{\times p}:\ v_w(x)=0\bmod p
                         \text{ for all finite }w\nmid pS\}

$$
for either ground field of the preceding theorem. This group includes arbitrary units with the primes over $p,S$ inverted and the additional valuations coming from ordinary $p$-ideal classes. Below a pair of maps $\Phi_0,\Phi_1:{\cal T}_{p,S}(L)\to\mathbf F_{p^2}$ is calculated from finite **local** division symbols, transported over the whole $G$-orbit of all places above each indicated prime of $k$. For either choice of the active end the original array requires one scalar $z\in\mathbf F_{p^2}$ such that, on **all** of this group,

$$
                       \Phi_0(x)+z\Phi_1(x)=0 .                       \tag{7}

$$
Here $\Phi_0$ has nonzero normalized top digit at its active side; $\Phi_1$ vanishes on that same top digit. At the inert Eisenstein primes, the first column only uses the active end and the second only uses the opposite end. At the split Eisenstein primes both columns use only the one active end; the opposite end is wholly split. This is a simultaneous restriction on the actual pole list, not a condition in which a scalar can be reselected for every pole or unit. For example, any two elements with nonzero determinant of their column vectors exclude the proposed input; an element with $\Phi_1=0,\Phi_0\ne0$ already excludes it alone. If $\Phi_1(x_0)\ne0$ for one element, that one element fixes the value of $z$ on all the others. The test remains meaningful when one or both columns vanish identically on the tested global elements.

We describe the local computation. If $l=L_w$ contains the torsion of a chosen isogeny $\beta$ of $A$ of $p$-power degree, a point $P\in A(l)/\beta A(l)$ defines an additive homomorphism

$$
 l^\times/l^{\times p}\longrightarrow A[\beta],\qquad
 x\longmapsto \operatorname{Art}_l(x)(Z)-Z,\quad[\beta]Z=P,          \tag{8}

$$
when $A[\beta]$ has exponent $p$. The splitting field is abelian because its translations lie in $A[\beta]$; all signs of local and global reciprocity are taken consistently. The map is independent of the chosen division point and depends only on the class of $P$. It is nonzero for each nondivisible class, by the Kummer injection and the surjectivity of local reciprocity on every finite abelian extension. The needed functions can be computed by local class field arithmetic in the finite splitting field of the division polynomial, or by its cyclic local Kummer pairings. We use $\beta=p$ in the inert case and one of $\alpha,\bar\alpha$ in the split case.

At an inert Eisenstein prime, at either $w$, let $d=m(p^{1/n})\subset l$ as in §2. The local source character for a fixed plane is $\chi$ at one end and $\chi^a$ from (3) at the other. Choose a generator $P_j$ of the corresponding integral rank-one character lattice modulo $p$ in $A(d)^\wedge_p$, $j=1$ or $a$. One can take the integral character projection of a formal parameter $(p^{1/n})^j$ modulo the finite formal quotient. The class in $A(d)/p$ lies in the required character and stays nonzero in $A(l)/p$ because $l/d$ has prime-to-$p$ degree. Apply (8) to it and identify its translation group with $V_v$ in the prescribed CM type. This local $D_w$-equivariant map, with the source character incorporated in the translation action, is uniquely defined up to a nonzero $\mathbf F_{p^2}$-scalar by the choice of generator. To see equivariance directly, choose for each group element its CM scalar on the source class modulo $p$, use the resulting division-by-$p$ coboundary over $d$, and evaluate the usual Kummer pairing. This gives conjugation by $\lambda_{1,p}/\Xi$ on its translations. Any class of the genuine projected row in this local character lattice is a scalar times $P_j$, including possibly zero at the wrong end. Thus the actual Artin restrictions on **all** of $l^\times$, including a uniformizer, are scalar multiples of the displayed functions, with a nonzero scalar on the active side. Use a single chosen $w$ on each side and transport by $G$ as in §3. The two sums thereby obtained are $\Phi_0,\Phi_1$ on the $p$-adic components of $x$. Normalizing at the active place leaves exactly the one scalar in (7).

At a split Eisenstein prime it suffices to compute at the connected end for $\beta$. Let $d\subset l$ be the local compositum of $k_v=m,\ D_E$ and $b^{1/6}$ there. It is tame abelian of prime-to-$p$ degree over $m$, with absolute ramification index $n$ and residue degree dividing six over $\mathbf Q_p$. Let $D_0=\operatorname{Gal}(d/m)$. The prescribed integral row action after reduction modulo $\beta$ is the two-dimensional representation

$$
                  T_0=(\rho\otimes\kappa_\beta)|_{D_0}.

$$
It is simple over $\mathbf F_p$ with endomorphism field $\mathbf F_{p^2}$: a generator of the order-$n$ rotation inertia is nonrational on $\rho$, and the deck twist acts by an $\mathbf F_p^\times$-scalar. Let ${\mathcal F}(d)$ denote the actual good formal group of $A$. There is an exact dimension computation

$$
 \dim_{\mathbf F_{p^2}}
    \operatorname{Hom}_{\mathbf F_p[D_0]}(T_0,{\mathcal F}(d)/\beta{\mathcal F}(d))
                   =2.                                               \tag{9}

$$
Indeed the group ${\mathcal F}(d)$ is compact, $p$-torsion-free (its absolute ramification index $n$ excludes valuation $1/(p-1)$), and the rational formal logarithm identifies it with $d$ after tensoring with $\mathbf Q_p$. The connected local CM action is through $\mathcal O_\beta=\mathbf Z_p$; $\beta/p$ is a $\mathbf Z_p$-unit there, so $\beta{\mathcal F}(d)=p{\mathcal F}(d)$. This follows on the full lattice by the continuous $\mathbf Z_p$-action and the equality on the rational logarithm. Over $m$, $d$ is the regular representation of $D_0$ by the normal basis theorem. Over $\mathbf Q_p$ this gives **two** copies of its regular representation. The order of $D_0$ is prime to $p$ and $D_0$ is abelian, so $\mathbf Z_p[D_0]$ is a product of integer rings of unramified fields: finite abelian roots of unity of order prime to $p$ are unramified and their distinct reductions stay distinct. Each idempotent summand of the torsion-free formal lattice has integral rank determined by its rational rank. Modulo $p$ this gives two copies of every simple constituent, proving (9).

Each $f$ in (9) gives a local map $l^\times/l^{\times p}\to V_v=\operatorname{Hom}_{\mathbf F_p}(T_0,A[\beta])$, using the underlying vector space of the chosen global $V_v$ with its actual $D_w$-action. Namely evaluate (8) on $f(t)$ for every $t\in T_0$. The finite local group ${\mathcal F}(d)/\beta{\mathcal F}(d)$ injects into $A(l)/\beta A(l)$: at $d$ a $\beta$-preimage of a formal point is formal since the special kernel is connected, and the further local extension $l/d$ has prime-to-$p$ degree and so is injective on this quotient by trace. For the latter assertion, $D_E$, the sixth root and $A[p]$ all have prime-to-$p$ degree, and $H_p(K)$ at this place has tame inertia dividing $n$ and Frobenius square one. Thus $f\mapsto$ local symbol is injective. It is equivariant in $D_w$, by the pairing construction, and respects the $\mathbf F_{p^2}$-structure given by precomposing with endomorphisms of $T_0$.

The true global pair of rows supplies one $f$ of (9): modulo $\beta$, its classes transform as $T_0$, and the actual points are formal in this $d$. In this last assertion, congruences of rotated coefficient vectors modulo $p$ initially have correction points among local raw marked points, which can have nonzero common reduction. They are sufficient in $A(d)/\beta A(d)$; since the formal quotient injects there by connected reduction, they give the claimed equivariant map into the formal quotient itself. Its symbol has nonzero top at $b_0$ by §1. Hence restricting the two-dimensional span (9) to that top gives a surjection onto the one-dimensional Hom-line in (1), with kernel of dimension one. Choose one $f_0$ mapping to the normalized nonzero top and a nonzero $f_1$ in the kernel. Transport the two resulting local maps at $w$ through all $w\mid v$ using the specified action of $G$ on the global row and target representations. These are the two functions in (7); set both to zero at the opposite end since the original $\beta$-division there is completely split. Every genuine restriction, after scaling its nonzero top to the normalization, is obtained with one $z$ as in (7). All these linear choices are finite: besides the known class and unit operations they require arithmetic only in formal groups modulo $p$, finite representation spaces and local fields specified by the input.

For a global $x\in{\cal T}_{p,S}(L)$, every place off $p,S$ contributes a multiple of $p$ times an unramified Frobenius, and every $q\in S$ splits in the genuine extension. Hence principal reciprocity with the foregoing full local symbols gives (7). The same argument as in §4 shows an exact **class-field** converse over $L_{\min}$ for these full local prescriptions. Given $z$, form the $G_{\min}$-map on $\bigoplus_{w\mid p}L_w^\times/L_w^{\times p}$ by the two columns. Mod out global ideles by principal ideles, $p$-th powers, local units at $w\nmid pS$, and the full local factors at $w\mid S$. The target is finite by class field theory (or by the finite local Kummer quotients and the ordinary ideal class group). The kernel of the map from the indicated $p$-local direct sum consists precisely of the local classes of the elements of ${\cal T}_{p,S}(L_{\min})$, up to inversion: away from $p,S$ the only remaining datum of a local component is its valuation modulo $p$. Thus (7) for all $x$ is exactly factorization of the prescribed functional through the image of this local direct sum. Linear extension and averaging over $G_{\min}$ as in §4 give the desired equivariant global quotient with the *entire* specified local maps and splitting at $S$. It is surjective by its normalized top. With the full maps and scalar fixed, the ambiguity among equivariant extensions is precisely a homomorphism from the ordinary elementary class group with all primes above $p,S$ deleted, since the difference is zero on each local multiplicative factor at $p$. This converse concerns class-field realizability with the two permitted columns; it does not assert that the original points or curve exist whenever the equations pass.