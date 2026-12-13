# R2954 — Five fixed elliptic marks at every large prime and one fixed elliptic–toric pair for the full unramified Heisenberg tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-five-fixed-elliptic-marks-at-every-large-prime-and-one-fixed-elliptic-toric-pair-for-the-full-unramified-heisenberg-tower.md)。以下保留全部证明正文。

# Five fixed elliptic marks at every large prime and one fixed elliptic–toric pair for the full unramified Heisenberg tower

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $P,Q$ be two independent rational points, and $\delta=\sqrt{-3}\in\operatorname{End}_K E$. Set $Z_t=P+(t+\delta)Q$ and $X_{t,a}=K(E[p^a],p^{-a}Z_t)$. At **every sufficiently large rational prime**, including those split in $K$, some one of the five fixed marks $0\le t\le4$ has the following property simultaneously for all $a\ge1$. There is a compatible unramified Galois extension of $X_{t,a}$ with full group $\mathrm{UT}_3(\mathbf Z/p^a)$. It splits completely at every prime over $p$, at the old bad primes, and at all primes above good rational $\ell$ inert in $K$ with $\ell\equiv-1\bmod p^a$. Its infinite counterpart over the union of the marked fields has group $\mathrm{UT}_3(\mathbf Z_p)$. At most four indices from any fixed longer list fail the test at split study primes and at most two at inert primes.

There is a version with one elliptic and one multiplicative mark, both fixed for *all* these primes. Use $Z=Z_0$ and the rational number $2$. Put
$$
 e_{\rm tor}(p)=v_p(2^{p-1}-1)-1,\qquad m=a+e_{\rm tor}(p).
$$
At an inert $p$ set $e_{\rm ell}(p)=0$. At a split $p$ let $x,y$ be the rational local logarithms of $P,Q$ with respect to a rational invariant differential, and let $\delta_+,\delta_-$ be the two $p$-adic differential eigenvalues of $\delta$. Set
$$
 e_{\rm ell}(p)=
       \max_{\pm} v_p(x+\delta_\pm y)-\min(v_p(x),v_p(y)).
$$
Then the same full-depth Heisenberg towers, with the same marked primes completely split, exist over the fields
$$
        X_{0,a+e_{\rm ell}(p)}(\mu_{p^m},2^{1/p^m}).                 \tag{1}
$$
These shifts are finite and satisfy the unconditional uniform estimates $e_{\rm tor}(p)\ll p/\log p$ and $e_{\rm ell}(p)\ll_{E,P,Q}p^2/\log p$. No assertion about the infinitude of non-Wieferich primes is used. Alternatively the multiplicative mark $1+p$ requires no toric shift. If its support is allowed to vary with $p$, it gives the same conclusion over $X_{0,a+e_{\rm ell}(p)}(\mu_{p^a},(1+p)^{1/p^a})$.

## Local torsion and saturation of the two-point field

The point $(0,15)$ is a rational flex, hence has order three. At every sufficiently large good $p$, $3\mid\#E(\mathbf F_p)$ while Hasse puts this order strictly between zero and $2p$. It cannot be a multiple of $p$. Since the formal group on $p\mathbf Z_p$ is torsion-free for $p$ odd, the pro-$p$ completion of $E(\mathbf Q_p)$ is free of rank one at *all* these primes.

Write $S=\mathcal O_K\otimes\mathbf Z_p$. The full Cartan $S^\times$ acts on $T_pE$ over $K$ for all large $p$ by CM theory. This includes $S=\mathbf Z_p\times\mathbf Z_p$ at the split primes. The fixed points $P,Q$ are CM-independent and their span remains saturated at all sufficiently large $p$ by finite generation. At inert primes R2934 proves the full two-point Kummer image over the torsion tower. At split primes its proof works on each of the two distinct scalar characters of $(\mathbf F_p^\times)^2$. A deficient residual translation submodule would yield a nonzero scalar row on at least one character, contradicting independence in the corresponding component of $E(K)/p$ by inflation and $H^1((\mathbf F_p^\times)^2,E[p])=0$. The two characters are distinct and the group order is prime to $p$, so together they give the entire residual translation group. As before, the actual scalar $-1$ acts trivially on the abelian linear-field tower and by negation on translations, so the full image persists over all torsion and compact Nakayama gives all levels.

Take the compatible rational two-mark Heisenberg lifts of R2946. The proof of their global and local normalization uses only full translations, the Weil pairing and the torsion-free rank-one group at the rational study completion. Thus it applies at split $p$ as well. In particular over the full joint translation field the three-coordinate cyclotomic center has its local decomposition at $p$ in the reductions of one lattice
$$
               M=\mathbf Z_p A^2+\mathbf Z_p k
                       \ \subset\ C=\operatorname{Sym}^2(\mathbf Z_p^2).
$$
Here $A$ is the column expressing the two local marks in a generator chosen among them, and $k$ is the column of unit Kummer classes after the rational global central normalization. The column $A$ has a unit entry. Both columns and the global lifts may be fixed for the entire tower, as in R2946.

At an inert $p$, every mark $Z_t$ generates the full $\mathcal O_p$-span of the local $P,Q$ because the residue of $t+\delta$ is outside $\mathbf F_p$. At a split $p$, the two completions of $K$ are both $\mathbf Q_p$. Divide $x,y$ by their minimum power of $p$, giving $(x_0,y_0)\in\mathbf F_p^2\setminus0$. The exceptional indices are those satisfying
$$
                  x_0+(t+\delta_\pm)y_0=0\bmod p.
$$
There are at most two. Every other $t$ generates the local span at both completions, so the full joint point field at level $a$ has the same completions as $X_{t,a}$ above $p$, at every depth.

## The five marks and the reflection primes

Let $l$ be a primitive integral functional killing $M$. On the relative translation line of $Z_t$ the commutator center is generated by
$$
                  c_t=(t^2+N(\delta))X^2-2tXY+Y^2 .
$$
The reduction of $l(c_t)$ is a nonzero polynomial of degree at most two, since the three coefficients of this vector polynomial span the center. Apart from at most two further residues this commutator remains primitive in the quotient by $\ker l$. Together with the two possible local failures this leaves a good mark in the five-element list at every split $p>5$. The perfect scaled Weil commutator gives exactly $\mathrm{UT}_3(\mathbf Z/p^a)$ at every level and its integral group in the limit. At an inert $p$ there are only the two central exclusions.

For the asserted auxiliary splitting one may use the reflection-square computation also at a split study prime. In either quadratic étale algebra $S/p^a$, a semilinear Frobenius with norm one has an invariant real line generated by a unit. In the split algebra $F=(u,u^{-1})c$ interchanges the two factors up to units and this is immediate. Its anti-invariant line is obtained by multiplying by $\delta$. The square of a rational reflection lift has translations $2v x$ and center a polynomial multiple of the product of the real plus vector $x$ and the real minus vector, as in R2946. The two coefficients $1,t+\delta$ form a real integral basis also at split $p$, since the two components of $\delta$ differ by a unit. A power fixing the marked affine field thus kills the plus vector coordinatewise and the center simultaneously. The full relative extension already splits at these reflection primes, before applying the functional. Old bad primes and the study prime split by the normalization and by local point saturation. Among any fixed $M_0>4$ mark indices, averaging the success indicators even gives one index with natural upper relative density at least $1-4/M_0$ among all sufficiently large primes.

## One fixed elliptic mark with one fixed rational unit

At an inert study prime the argument above requires no extra elliptic depth. At each split completion the logarithm of $Z$ is nonzero since the kernel of the good-reduction local logarithm is torsion and the algebraic point $Z$ is nontorsion. In the free pro-$p$ local line, its closed span has index $p^{e_\pm}$ in the span of $P,Q$, with $e_\pm$ the corresponding difference of valuations in the definition of $e_{\rm ell}$. Consequently a full set of $p^{a+e_{\rm ell}}$ divisions of $Z$ kills the Kummer classes of $P,Q$ at level $a$. More explicitly, choose a generator $G$ of their common span. In each split completion $Z=p^{e_\pm}uG$ in the completion for a unit $u$. Work modulo $p^{a+e_\pm}$, choose an integral representative for $u^{-1}$ there, and use the local Kummer map. Over the higher level field, including all the higher torsion, one obtains every $p^a$ division of $G$ and hence of the two original points. For the formal manipulation with a pro-$p$ generator one can also take $G$ equal to whichever original point has the smaller logarithmic valuation. The conclusion holds at both primes and every conjugate lying above them.

At the rational study completion the pro-$p$ part of the unit group is a free line. In this line $2$ is exactly $p^{e_{\rm tor}}$ times a primitive generator, by the logarithm or the isometry $1+p\mathbf Z_p\simeq p\mathbf Z_p$. The full field of its $p^m$ divisions therefore kills the level-$a$ local Kummer classes of the entire rational unit group. One may choose an actual primitive local unit $u$ with $u^{p^{e_{\rm tor}}}=2$: solve in the principal units and then in the Teichmüller subgroup of order prime to $p$. The assertion follows also for every prime over $p$ by restriction. For the alternative $1+p$, the same proof applies with zero shift. In particular for (1) the reference translations and the independent local unit contribution $k$ have both disappeared at the depth under consideration. The only remaining local center lies in the line generated by $A^2$.

To see that the prescribed roots and higher marked layers preserve the global relative group, first pass to the full CM division base $D_\infty=K(E[p^\infty])$. The integral two-mark Heisenberg field over it has group $H_2$ and commutator exactly the full three-coordinate center, by surjectivity of the integral Weil pairing on a basis. For a positive rational mark $b$ equal to $2$ or $1+p$, the extension $D_\infty(b^{1/p^\infty})/D_\infty$ has abelian group contained in $\mathbf Z_p(1)$, with Cartan action by the norm. Its intersection with the Heisenberg field must therefore come from the abelianization of $H_2$. The Cartan scalar $-1$ acts there by $-1$ and acts on the multiplicative Kummer group by $+1$; both assertions are independent of lifts, since these quotients are abelian. A common quotient is killed by two and hence is zero. After adjoining the whole toric field the Heisenberg group is still full. Over the additional full division field of $Z$ its relative subgroup is the full inverse image of $\ker(1,\delta)$ on the integral translations. This relative integral subgroup maps onto its level-$a$ counterpart, since a vector in the kernel is $(-\delta v,v)$ and lifts integrally. The finite level-$a$ relative group after base change to (1) is contained in the same finite subgroup and contains this surjective image of the integral group; hence they agree. This also proves fullness over the union of the bases in (1).

The primitive vector $A^2\bmod p$ is a square binary quadratic form, while $c_0=N(\delta)X^2+Y^2$ is nondegenerate, also at split study primes. They are linearly independent modulo all sufficiently large $p$. Complete $A^2$ to an integral basis and select an integral functional $l$ with $l(A^2)=0$ and $l(c_0)$ a unit. The relative central quotient by $\ker l$ has the same full Heisenberg group at each depth by the commutator calculation. It kills the last study-prime decomposition subgroup after the two saturations. At every other prime base change preserves the unramified relative extension and preserves the specified complete splitting, including if the added toric field ramifies at additional primes.

For the uniform size estimates, $p^{e_{\rm tor}+1}$ divides the nonzero integer $2^{p-1}-1$, giving the first bound. For split $p$, put $M_p=\#E(\mathbf F_p)$, a $p$-unit of size $O(p)$. At either completion $[M_p]Z$ is a nonzero formal point, with $v_p(\log Z)=v_p(t([M_p]Z))$ for a minimal formal parameter and a minimal invariant differential. A fixed rational differential can differ by a unit at all sufficiently large $p$. The usual integral formal parameter satisfies $v_p(x([M_p]Z))=-2v_p(t([M_p]Z))$. The single-place summand of the absolute logarithmic Weil height and $[K:\mathbf Q]=2$ now give
$$
 v_p(t([M_p]Z))\log p
     \le h(x([M_p]Z))
     =2M_p^2\widehat h(Z)+O_E(1).
$$
The minimum logarithmic valuation of the original two rational points is at least one. This proves the stated bound for the elliptic shift without a horizontal assumption on either local logarithm.

## Two marks on an explicit positive-density set

There is also an unshifted two-mark conclusion without any toric base change. Restrict to large inert $p$ with $(13/p)=-1$. These have absolute density $1/4$ by the distinct quadratic fields $\mathbf Q(\sqrt{-3})$ and $\mathbf Q(\sqrt{13})$. In coordinates $X^2,XY,Y^2$ the two commutator vectors are
$$
            c_0=(3,0,1),\qquad c_1=(4,-2,1).
$$
Their span is the kernel of $(1,1/2,-3)$. A nonzero square $(uX+vY)^2$ lies in it only if $u^2+uv-3v^2=0$, impossible over $\mathbf F_p$ for the displayed inertness condition. Thus the two-dimensional plane cannot contain $A^2$. Any primitive $l$ killing $M$ already kills $A^2$, so it cannot kill both $c_0,c_1$ modulo $p$. At such a prime one of the original two fixed fields $X_{0,a}$, $X_{1,a}$ consequently has the full unramified tower through all depths with all the marked splitting, with no shifts and no additional base field.

R2946 treats three fixed rows at inert study primes by computing the reflection subgroup and the two-column local center. Here good reduction with rational three-torsion gives the rational line at all large primes, the two split differential embeddings give the finite list bound, and separating out one global multiplicative mark leaves a single square local center. All quotients constructed are lower bounds on the relevant unramified extension groups. An upper bound for the original usual primary group would require additional arithmetic input.
