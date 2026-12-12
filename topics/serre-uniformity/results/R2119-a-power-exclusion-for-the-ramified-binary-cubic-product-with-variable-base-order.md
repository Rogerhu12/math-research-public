# A power exclusion for the ramified binary cubic product with variable base order

**Theorem (proved).** Keep the [ramified binary product hypotheses](R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch.md). Write $D=|\operatorname{disc}K|$, $M=Dc^2$ for the conductor **after removing** the $p^2$ factor of the induced character. Then
$$
          MD^2\log^8(2D)\log^2(2M)\gg p/\log^4p .                    \tag{1}
$$
In particular $M\gg p^{1/3}/\log^{14/3}p$, and for fixed $K$ one has $M\gg_K p/\log^6p$. No restriction is imposed on the initial denominator, the choice of the two cubic orientations or the relative positions of their splitting fields beyond the stated hypotheses.

## 1. Short correspondences on the ordered-pair curve

We may take $M\le c_0 p/\log^2p$ with sufficiently small absolute $c_0$, since otherwise (1) follows immediately. The preceding theorem gives $J=j(E)$ integral. For every regular finite principal series $V_\alpha$ at $p$, [the period multiplicity theorem](R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md) gives at least
$$
                   t\gg (p/M)^{1/4}/\sqrt{\log(2M)}                  \tag{2}
$$
normalized systems at level $2p^2$ on which all the two integral components of all $Z_d$ from that theorem's application are torsion. The floor in the multiplicity bound costs at most an absolute factor by the choice of $c_0$. Call every system with this torsion property good, so the good set is Galois-stable by the definition on the rational simple quotients.

We use $X=X_0(2p^2)$ itself. In a fixed type $\mathrm{St}_2\boxtimes V_\alpha$ the number $s$ of systems is $O(p)$. Indeed twisting by the inverse of one inducing character gives an injection into the newforms of level $2p$ and fixed nebentypus $\alpha^{\pm2}$. One character at $p$ becomes unramified and the other is still tamely ramified. The fixed-character dimension is $O(p)$ by the valence bound. For systems new at both primes the type on the split-pair quotient has multiplicity one per system by the two local fixed-line calculations.

For detail on rational operators, fix the Galois orbit of the $p$-type. On the full marking curve take the sum of its conjugate central projectors, clear the group order, and pull and push through the forgetful map to $X$. These are rational correspondences: the marking changes on the union of all pairing components are defined over $\mathbf Q$, and the conjugate character sums are rational integers. On $X$ the resulting $B$ acts by the same positive integer on that orbit and by zero elsewhere, with norm $p^{O(1)}$ since the scalar is the group order times a covering degree.

At two a spherical representation can also contain the Steinberg finite type. Thus we use the $p$-type projector alone and **include the two-old systems among the bad coordinates**. Each old system counts just once as a system away from $2p$ since the operators $BT_n$ act with the same scalar on both copies. There are still $O(p)$ systems in a fixed $p$-type since the lower systems inject by twisting into level $p$ with fixed character.

More precisely the regular $p$-type precludes oldforms at $p$: an unramified principal series has only trivial and Steinberg finite constituents, a Steinberg representation of conductor one contributes Steinberg, and neither has the regular type. The systems considered in the whole type orbit are distinguished by their coefficients away from $2p$. The matrix of these coefficients up to $C p^2$ has full column rank. For each newform at level $p^2$ or $2p^2$ in question deplete the Euler factor at two by the ordinary linear combination of degeneracy translates with constant coefficient one, obtaining a form at level dividing $4p^2$ (at the two-new level its Euler polynomial has degree one). At $p$ the Euler polynomial is already one. The depleted forms are independent by multiplicity one for the away Hecke algebra, since they are nonzero eigenvectors with distinct systems. Apply Sturm at $4p^2$. Hence one can choose as many independent $BT_n$, $(n,2p)=1$, $n\le Cp^2$, as there are systems in the orbit. Their norms are polynomial by simultaneous diagonalization and Deligne.

Let $d_0$ be the number of conjugate types. On $s d_0$ coordinates, with the two-old systems now included in $s$, at least $t d_0$ are good. Apply the integer box argument of [R1947 §3](R1947-short-integral-hecke-operators-and-near-linear-original-height.md): coefficients from zero to $\lceil\exp(C(s/t)\log p)\rceil$ give two choices with identical bad restriction, since distinct bad restrictions have sup distance at least one by Galois stability and the algebraic integer norm. Taking the difference gives a nonzero integral correspondence $V$ killing all bad systems with
$$
                      \log(2+\|V\|)\ll(p/t)\log p .
$$
Its support meets each type in this orbit by conjugacy. Repeat for each orbit. Consequently **every** regular $\alpha$ has some surviving good system.

## 2. Killing the actual cusp differences

The two components of $Z_d$ are defined over the degree-six splitting field of $\theta$. After applying $V$ they are torsion. The limiting cusp components are degree zero and are torsion by Manin–Drinfeld, but are only known to be defined over $\mathbf Q(\zeta_{2p^2})$ by the moduli description. Choose two distinct primes $l$ congruent to one modulo $2p^2$ of polynomial size in $p$. For instance prescribe two different reduced classes modulo three as well and apply [Linnik's theorem, e.g. Heath-Brown (1992)](https://ora.ox.ac.uk/objects/uuid%3Ab63b8b4f-ad21-4de4-a86b-c82fdfc87997). At both primes the cusps have residue degree one and the degree-six field has residue degree dividing six. Use the product over these primes of
$$
           Q_l(T_l)=\prod_{\nu^6=1}(T_l-\nu-l/\nu)
$$
after $V$. It kills the torsion separately on both fields, by good reduction, prime-to-$l$ injection and Eichler–Shimura as in [the prime-level period proof, §2](R2119-archimedean-elimination-with-many-cubic-frequencies-and-the-integral-discriminant-product.md). No complex eigenline is killed, and the operator norm increases by only $p^{O(1)}$. Denote the result by $V'$.

At the real place use a fundamental representative $z$ for the original curve and $x=\exp(2\pi iz/(2p))$. The logarithm of each integral component from its actual cusps has dual Petersson norm $\ll p^{O(1)}|x|$ when $|x|\le p^{-C}$ for large absolute $C$. To verify the uniform disc estimate, pull back to the full marking cover with a further fixed torsion-free level if needed. In the full level $2p$ chart the cusp at infinity contains a fixed-radius disc in $x$ by the horoball criterion ($c$ in the lower left is a multiple of $2p$). The same holds for every translated chart. The pullback norm changes by at most a polynomial covering degree factor. Apply the disc mean-value inequality on the full chart to each summand and sum $O(p)$ paths. Nonzero integral periods of $X$ have norm $\gg p^{-C_1}$ by the same Schreier-generator proof as for prime level: the torsion-free intersection with $\Gamma(3)$ covers the fixed punctured surface with degree $O(p^2)$, with bounded degree over $X$.

It follows that if
$$
                       -\log|x|>C_2(p/t)\log p,                       \tag{3}
$$
all these acted-on logarithms are zero vectors, since they are integral periods of smaller norm. Thus for every regular $\alpha$ and one surviving system $F$ the original weighted primitives for every ordered-pair orbit vanish on this same physical chart.

## 3. A polynomially large first coefficient at that chart

In the notation of §3 of the integrality proof, let $S_\alpha=\sum_r\alpha(r^2-u)\kappa(r+\tau)\zeta^r$ over $\mathbf C$, with the single fixed physical frequency. Some regular $\alpha$ has $|S_\alpha|\ge1/3$. Otherwise multiplicative inversion writes $B(s)$ within $1/3$ of $b_0+b_1(\frac sp)$ everywhere. Each sign has a zero of $B$, so $|B(-u)|<2/3$, whereas $B(-u)=1$.

For this $\alpha$ choose a surviving $F$. In unitary norms the first-coefficient functional on its translated type has norm at least one if the vector of one ordered marking is normalized to norm one: one translated chart has coefficient $\pm1$ as in the integrality proof. It is a tensor of the two unit unipotent functionals times a scalar of absolute value at least one. The binary weighted sum pairs with the first by a quantity bounded below absolutely, by the two distinct cube roots. On the $p$-side the unit cubic vector pairs with the unit unipotent functional with absolute value $|S_\alpha|/\sqrt{p(p+1)}$. For a unit split-fixed vector $w$ the mean square over $g\in G=\operatorname{PGL}_2(\mathbf F_p)$ of the projection of $g w$ on that cubic line is $1/(p+1)$ by Schur orthogonality. The weighted sum over any split-pair orbit is the cubic projection times $p+1$ up to phase. Thus some actual $Z_d$ has first coefficient of absolute value at least $p^{-C_3}$.

The tail of that primitive is $O(p^{C_4}|x|^2)$. Here is one elementary justification of the polynomial norm used in this assertion. For a normalized differential at level $L=2p^2$, take standard fundamental tiles for $\Gamma_0(L)$ with translating matrices of polynomial size in $L$. Such representatives follow by lifting primitive bottom rows modulo $L$: choose $1\le c\le L$ representing the first entry, then adjust $d$ by multiples of $L$ to avoid the primes of $c$ not dividing $L$, using a modulus at most $c$, and complete by Bézout. Truncate each tile at source height $2L$. The omitted part is bounded in squared integral by an absolute constant times the part between heights $L$ and $2L$ after grouping the tiles by cusps, by Parseval since each width is at most $L$. Representatives within a cusp can be taken as one matrix times translations through the width, still of polynomial size. The images of the truncated tiles have imaginary part at least $L^{-C_5}$ and polynomially bounded horizontal range. The original Fourier expansion and $|a_n(F)|\le\tau(n)\sqrt n$ now give a polynomial norm bound. Pullback to the full chart and the fixed-disc estimate give the asserted tail uniformly for the bounded weights and polynomially many summands.

For $C_2$ large this contradicts (3). Hence
$$
                     \log^+|J|\ll p^2(\log p)/t .
$$
Finally use integrality and [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) to obtain $t\ll\sqrt D\log^2(2D)\log p$. Inserting (2) and taking fourth powers at this last step gives the result.
