# Full rotation rank and a two-sum basis for the marked neighbors of any original rational curve

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, $H_J=\operatorname{den}(J)>0$, and $h(J)=\log H_J+\log^+|J|$. Suppose $p>37$ is an actual nonsplit-normalizer prime, with rotation field $K$. Write $\Delta$ for the discriminant of a rational Weierstrass model, $\epsilon\in\{1,-1\}$ for the sign congruent to $p\bmod6$, and $B:y^2=x^3-1728\Delta^\epsilon$. For each line $U\subset E[p]$ let $Y_U\in B(\mathbf Q(U))$ be its actual eta-normalized marked neighbor. These are the $p+1$ points of the rational marked-neighbor theorem (see §1 below). Let $D$ be the actual projective $p$-division field, $C=\operatorname{Gal}(D/K)$, and $V\subset B(D)\otimes\mathbf Q$ the span of this orbit. All quadratic quotient fields, discriminants, positive contact supports and denominators are allowed; the integral invariants are included in the height assertion.

**Theorem.** If any nontrivial character of $C$ of order $n$ is missing from $V$, then there is a positive integer $N_{p,n}$, defined below solely by $p,n$, such that
$$
 H_J^{\varphi(n)/p}\mid N_{p,n},\qquad
 N_{p,n}\le(p+1)^{(p-1)\varphi(n)/4}.                                \tag{1}
$$
Here the left side is the integer $(H_J^{1/p})^{\varphi(n)}$. Moreover, with an absolute effective constant,
$$
 h(J)\le \frac{p(p-3)}4\log\!\left(\frac{p^2-1}{p-3}\right)
                               +O(p\log(2p)).                          \tag{2}
$$
Thus either $4\log H_J>p(p-1)\log(p+1)$ or violation of the absolute-height bound (2) forces all $p$ nontrivial rotations on the one actual $B(D)$. The actual line field fixed by the stabilizer of a complex-conjugation-fixed line has rank at least $(p+1)/2$ on $B$. More generally the rational color field of degree $m$ inside it has rank at least $\lfloor m/2\rfloor$ for every $m\mid p+1$.

For all sufficiently large $p$ these rank assertions hold whenever the original curve attains three prime factors counted with multiplicity at primes $\ge p$, in addition to the stated residual containment at $p$ (the three may include $p$). In particular they hold at an attained $p^3$, also for integral $J$. At a nonintegral $J$ one pole order divisible by $p^2$ already suffices, even if the other pole orders are shallow. In the four original Mordell sequences, the finite threshold becomes $24\log Z>(p-1)\log(p+1)$ for $H_J$ with pole orders $6p\,v_qZ$ and $B_r=Z^p$. These statements do not assume six-level or other common CM markings on $E$.

At every nonintegral input there is also a conclusion with no height threshold: the actual rotation-character support $\mathcal S$ satisfies $\mathcal S+\mathcal S=\widehat C$, so the orbit rank is at least $\lceil\sqrt{2p}\rceil$. Section 5 proves this at any one genuine pole, including a shallow one.

## 1. The true orbit and a real cyclotomic integer

Furiò–Lombardo, Theorem 1.5, gives the **full** nonsplit normalizer for every such non-CM curve and $p>37$. Its projective quotient is dihedral of order $2(p+1)$; $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ is cyclic, simply transitive on the actual lines. A choice of an identification of the underlying vector space and of a reference line identifies this action with multiplication on the lines of $\mathbf F_{p^2}$. This group assertion is stronger than mere containment in a nonsplit normalizer. [Furiò–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780#page=3).

For $\phi_U:E\to E/U$ choose the quotient differential pulling back to the original one. The rational eta section $a_U$ on $X_0(p)$ has $a_U^6=\Delta_U/\Delta^\epsilon$ and gives $Y_U=(c_{4,U}/a_U^2,c_{6,U}/a_U^3)$. The section is $p^2\eta(p\tau)^4/\eta(\tau)^{4\epsilon}$, of even weight $2(1-\epsilon)$ and trivial character. Thus all $Y_U$ live on $B$, and $gY_U=Y_{gU}$ over the line fields themselves. In particular scalars on $E[p]$ fix *every* $Y_U$; the containing field $D$ is the projective field. We use the genuine marking, not a different choice of sixth root at each line. [Marked-neighbor theorem, §§1,3](../notes/2026-12-08-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md).

Fix $\theta\in\mathbf F_{p^2}^\times$ with $\bar\theta=-\theta$, use $\infty=\mathbf F_p1$ and $x=\mathbf F_p(x+\theta)$ as the affine chart, and choose a character $\chi$ of exact order $n>1$. Write $h(x)=\chi([x+\theta])$, $h(\infty)=1$. Then
$$
                 h(-x)=h(x)^{-1}
$$
because $-x+\theta$ represents $\overline{x+\theta}$ and the norm is a nonzero scalar. For $a\in\mathbf F_p^\times$ and $j\in(\mathbf Z/n)^\times$ set
$$
  S_{a,j}=\sum_{x\in\mathbf F_p}h(x)^j\zeta_p^{ax},
   \qquad N_{p,n}=
    \left|N_{\mathbf Q(\zeta_{np})^+/\mathbf Q} S_{1,1}\right|.
$$
In particular $S_{a,j}=S_{-a,-j}=\overline{S_{a,j}}$ in the complex embedding. The sum of the affine weights is $-1$, so the coefficient vector is nonconstant, including for $n=p+1$. Coprimality $(n,p)=1$ makes the constant relation the only one among the $p$ powers of $\zeta_p$ over $\mathbf Q(\zeta_n)$. All $S_{a,j}$ are nonzero algebraic integers. The real norm multiplies over pairs $(a,j)$ modulo simultaneous negation, whether or not there are further equalities among the conjugates. For each $j$ Parseval gives $\sum_{a\ne0}|S_{a,j}|^2=p^2-1$, since the zero frequency is $-1$ and all $p$ weights have modulus one. The average of the absolute squares over the real norm's $(p-1)\varphi(n)/2$ factors is therefore $p+1$. This proves the upper bound in (1).

In any other projective chart, first multiply the lines by the torus element carrying the omitted line to the canonical omitted line. This changes the weight only by one scalar root of unity. Now the two charts differ by $x\mapsto a x+b$. Thus translating and scaling the additive parameter incurs roots of unity and one frequency common to all $j$. Changing generator of the torus permutes $j$; changing nonsplit-torus realization conjugates it by a projective linear map. The real norm above uses the canonical chart, in which the symmetry is literal.

## 2. All finite places in one norm

If $\chi$ is missing, in $(B(D)\otimes\mathbf Q)\otimes\mathbf Q(\zeta_n)$ all the sums with coefficients $h^j$ vanish, for every primitive $j$. Let $q$ be a true pole, $d_q=v_q(H_J)$, $s=d_q/(6p)$. The original Tate criterion gives $p\mid d_q$ and $q\equiv\pm1\bmod p$, hence $q\ge2p-1$ and $s\ge1/6$. Choose $z^{6p}=q_T$, the Tate parameter. Over a local splitting extension divide the coordinates on $B$ by the square and cube of $\Delta^{\epsilon/6}$ to reach the fixed good curve $B_{-1728}$. This is a group isomorphism over the extension even if the original model was not good. For the $p$ étale lines their normalized logarithms are given by a common expansion
$$
 L(\zeta_p^{x/6}z)=
   \sum_{m\equiv1\bmod6,\ m\ge1} c_m(\zeta_p^{x/6}z)^m/m,\qquad
       v_q(c_m)\ge0,\ v_q(c_1)=0 ,
$$
up to a common unit, with $1/6$ taken in $\mathbf F_p$. The multiplicative line contributes at depth $p^2s$. In the universal Tate series the source discriminant sixth root $z^p\prod_{l\ge1}(1-q_T^l)^4$ is fixed by $z\mapsto\zeta_p^b z$, which permutes the étale neighbors transitively. Their normalized sixth roots differ from $\zeta_p^{x/6}z\prod_l(1-(\zeta_p^x z^6)^l)^4$ by one common sixth root of unity. The factor coming from a change of source differential cancels on the normalized good curve. These are the marked-neighbor theorem's formulas for both $\epsilon$, with no requirement that a Kummer automorphism of the specialized parameter exist.

For the higher terms $m\ge7$, $ms-v_q(m)\ge7s$: if $v_q(m)=b>0$, then $m\ge q^b\ge7+6b$. All logarithms converge. Applying them to the vanishing sums at the *same* local embedding and dividing by the leading unit times $z$ gives
$$
                  v_q(S_{a_q,j})\ge 6s=d_q/p
                       \quad\hbox{for every primitive }j .
$$
There is one nonzero frequency $a_q$ at this place. In the real norm the $\varphi(n)$ factors $(a_q,j)$ comprise distinct pairs modulo simultaneous negation, because $a_q\ne-a_q$. Their opposite frequencies give the same factors with $j$ inverted. Every remaining factor is integral. This proves (1) simultaneously at all $q$. No second copy of the norm is needed at a new denominator prime.

## 3. Absolute torsion control and the complex place

There is an absolute effective upper bound $T$ for the order of every torsion point of $B(D)$, independent of $E,p,K,\Delta$. We give the proof to cover the whole complex orbit as well as quadratic character sums which descend to rational curves.

Put $M_0=\mathbf Q(\sqrt{-3})$. All torsion of the $j=0$ curve $B$ is defined over $M_0^{\rm ab}$. Indeed its full endomorphism ring is $\mathcal O_{M_0}$ over $M_0$, and its Tate modules are rank one over the completed order, so the Galois image over $M_0$ is abelian. If $K\ne M_0$, the group of $DM_0/M_0$ is either the full dihedral group or an index-two subgroup different from the rotations. Such a subgroup contains a reflection and has cyclic rotation subgroup acted on by inversion. Its abelianization has order at most four. Hence all the torsion in $B(D)$ is defined over one field of absolute degree at most eight.

If $K=M_0$, then $p$ is inert in $M_0$ and the image $I$ of inertia at $p$ in $D$ is cyclic of order $(p+1)/e$ with $e\mid3$, by the actual own-prime inertia calculation. [R2118, full-depth inertia](../results/R2118-full-depth-inertia-and-principal-ideals.md). The sextic twist $B$ acquires good reduction by the extension to $B_1:y^2=x^3+1$ of degree at most six. Therefore the image of the absolute inertia kernel for that change, in $I$, has index at most six and fixes all prime-to-$p$ torsion in $B(D)$. Its fixed field in $D$ has absolute degree at most $2e\cdot6\le36$. There is no nonzero $p$-point in $B(D)$ in this case. Indeed $B_1$ has good supersingular reduction over $\mathbf Q_p$ at $p=2\bmod3$, so every nonzero $p$-point is formal and has parameter valuation $1/(p^2-1)$. The formal multiplication-by-$p$ series has linear coefficient $p$, first unit in degree $p^2$, and earlier nonlinear coefficients divisible by $p$, giving this valuation by the Newton polygon. After compositing the completion of $D$ with the sextic change its ramification index is at most $6(p+1)<p^2-1$. It cannot supply the indicated valuation.

In both cases pass from the resulting degree-at-most-36 field to a field of degree at most $216$ over $\mathbf Q$ on which $B\simeq B_1$. The order of a point of $B_1$ over such a field is bounded effectively: at any place over 5 or 7 its prime-to-residue-characteristic part injects under good reduction; use the Hasse upper bounds $(1+s^{108})^2$ for $s=5,7$. Their product bounds its order. The integer part of any larger absolute bound can be used for $T$ below. We require only individual orders bounded by $T$, not that arbitrary torsion have common order $T$.

For large $|J|$, choose the small complex cusp parameter $q_\infty$ of $J$ and $z^{6p}=q_\infty$. Then $\log^+|J|=\log|q_\infty|^{-1}+O(1)$. Transfer $B$ over $\mathbf C$ to $B_{-1728}$ as in §2. On a disk independent of all data its normalized eta logarithms on this one complex torus are $L(\zeta_p^{x/6}z)$ at the affine points and $L(z^{p^2})$ at infinity, up to sixth-root units, with a common affine phase. The uniform analytic estimates $L(t)=c_1t+O(|t|^7)$, $|c_1|=1$, hold on a reduced fixed disk by the convergent products and the invariant differential on the fixed good model. The multiplicative phase, if retained separately, has absolute value one. Both the lattice and the coefficient constants are absolute. [The complex marked-neighbor calculation, §1](../notes/2026-12-08-the-complex-disk-and-total-height-in-the-quadratic-marked-neighbor-test.md).

Index the lines by their color $i(U)\in\mathbf Z/n$, so that $h(U)=\zeta_n^{i(U)}$. Use the integer Ramanujan sums $c_n(t)=\sum_{j\in(\mathbf Z/n)^\times}\zeta_n^{jt}$ and define actual group-law combinations $T_i=\sum_U c_n(i(U)-i)Y_U$, $i\in\mathbf Z/n$. Missing the primitive order implies each $T_i$ is torsion, since the corresponding combination is zero in the rational Mordell–Weil space. The coefficient magnitudes are at most $\varphi(n)$ and $T_i\in B(D)$. If $\log^+|J|>A p\log(2p)$ for an absolute sufficiently large $A$, then $|z|$ is smaller than $c/(T(p+1)\varphi(n))$. Thus the corresponding integer sum of the chosen small complex logarithms has modulus less than the shortest nonzero period divided by $T$. Multiplication by the actual order of $T_i$ maps this sum into the period lattice, hence the sum is exactly zero. Ordinary finite Fourier inversion in $i$ now gives exact vanishing of each complex weighted log with coefficients $h^j$, simultaneously for all primitive $j$. This argument works also for nonreal characters: it only tests integral group-law points against a discrete lattice.

Extracting the common affine first term of these vanishing sums gives, in one fixed embedding with one nonzero frequency $a$,
$$
                      |S_{a,j}|\le C p |z|^6
                      \qquad(j\in(\mathbf Z/n)^\times).
$$
Among all factors of the real norm, remove these $\varphi(n)$ factors, that is, the two frequencies $\pm a$ with the simultaneous-negation identification. The sum of squares over the remaining factors is at most $(p^2-1)\varphi(n)/2$, so their average is at most $(p^2-1)/(p-3)$. The arithmetic–geometric mean gives
$$
 \frac{\log N_{p,n}}{\varphi(n)}
 \le \log(Cp)+6\log|z|
          +\frac{p-3}4\log\!\left(\frac{p^2-1}{p-3}\right).
$$
Adding the finite bound $\log H_J\le(p/\varphi(n))\log N_{p,n}$ in its rearranged form cancels the norm against the term $6p\log|z|=-\log^+|J|+O(1)$. This proves (2) on the large complex disk. On its complement use (1) and $\log^+|J|\le A p\log(2p)$; replacing the leading expression $p(p-1)\log(p+1)/4$ by the leading expression in (2) changes only $O(p\log(2p))$.

## 4. Rank at the attained field, and independent contributions from different primes

Choose a complex-conjugation-fixed line of $E[p]$ as origin. There are two such lines over $\mathbf F_p$ since complex conjugation has eigenvalues $1,-1$. In this indexing the dihedral reflection acts by $i\mapsto-i$. The linear map from the permutation module of the $p+1$ lines into $V$ is equivariant, and the augmentation restricted to $C$ has each nontrivial character exactly once. When all these characters occur, its restriction to the augmentation is injective. For $m\mid p+1$ let $D_m$ be the rotation-degree-$m$ subfield over $K$ and let $L_m=D_m^{\langle c\rangle}$. The orbit sums for $m$ colors and the reflection action identify inside $B(L_m)\otimes\mathbf Q$ the $c$-fixed part of the $m$-cycle augmentation. It has dimension $\lfloor m/2\rfloor$: each inverse pair grants one dimension and, for even $m$, the self-inverse nontrivial character is fixed. This also proves the degree-$p+1$ line-field assertion, without assuming the line field itself is Galois.

The three-factor conclusion uses [R1838, §1, (1)](../results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md). For at most three distinct coefficient primes attaining at least the three indicated factors, their quadratic-field compositum has degree at most eight. The period-lattice inequality gives
$$
   p^3\le\sqrt{10^7}\cdot8\,
        \big(\max\{h_F(E),985\}+4\log8\big),\qquad
          h_F(E)\le h(J)/12+2.38 .
$$
This contradicts (2) for all sufficiently large $p$. The finite assertion for $p^2\mid d_q$ follows directly from (1) since $d_q\log q\ge p^2\log(2p-1)$. In particular a positive proportion of the large-height range is not being used as a substitute for a bound on any original small-height input.

There is also an additive lower bound on one common marked Mordell curve if several actual primes force all characters as above. Put $F_0=\mathbf Q(\mu_3,\sqrt[3]\Delta)$ and $B_*=B_{-1728\Delta}$. For any finite set $S$ of such primes let $D^{(p)}$ be the actual projective field for $p$. We have
$$
 \operatorname{rank} B_*\!\left(F_0\prod_{p\in S}D^{(p)}\right)
   \ \ge\ \sum_{p\in S}
       \ \sum_{\substack{n\mid p+1\\ n>27}}\varphi(n).               \tag{3}
$$
Indeed over $F_0$ both base exponents $\epsilon$ are transported to $B_*$, the change of short model for $\epsilon=-1$ using the scale $\sqrt[3]\Delta$. This is an isomorphism equivariant under $G_{F_0}$. At its own $p$, inertia in the projective field has index at most three in the rotations. Passing to $F_0$ further shrinks this image by an index at most three: $p>3$ and the splitting field of a pure cubic over the unramified local $\mu_3$-extension has inertia of order at most three. Thus at every character of order $n>27$ the remaining inertia image has order at least $n/9>3$.

At the same $p$ the original elliptic curve is potentially good: a potentially multiplicative residual own-prime representation would have a rational stable inertia line and the cyclotomic ratio of order $p-1$, incompatible with a nonsplit normalizer for $p>37$ (also the original own-prime inertia theorem). For $p>3$ a potentially good curve has cyclic geometric inertia on every prime-to-$p$ Tate module of order dividing $2,3,4$ or $6$; this follows, for example, by passing to a good model and its prime-to-$p$ special-fiber automorphisms. Its projective order on any other actual slot is at most three. Passing to $F_0$ cannot enlarge this order. For fixed $p\in S$ choose an inertia element over $F_0$ generating the rotation inertia on its $p$ slot; on every other slot its eigenvalues have order at most three. The order-$n>27$ modes on the $p$ slot all have eigenvalue order greater than three. They intersect the sum of the other slots trivially, by diagonalizing this finite-order operator in characteristic zero. Applying this separately to each $p$ proves (3). The field degrees need not multiply and the various $K$ may coincide. Thus, in particular, on a curve with several distinct attained large primes, (3) applies simultaneously at each prime for which three attained factors at least as large are available, including at every distinct prime except possibly the two largest.

The quadratic order-$2$ real norm and its absolute-height bound were already obtained for the genuine quadratic signed sum. The older superpolynomial-denominator estimates concern principal-series Hecke eigensystems from maps using small level kernels. The new assertion uses every order dividing $p+1$ in the original Mordell orbit, the real symmetry at both frequencies, the whole-orbit torsion bound and an integral projector at infinity. No fixed CM companion, perfect-power index, class-number condition or bound on the number of positive contact primes was used. A large rank over these particular varying fields is compatible with Serre's conjecture and does not exclude all residual exceptions.

## 5. An additive basis of characters at every genuine pole, with no height threshold

For every **nonintegral** $J$ in the theorem, even at one residual prime of depth one and with a shallow pole, write $\mathcal S\subset\widehat C$ for the complex rotation characters actually present in $V$. Then
$$
                    \mathcal S+\mathcal S=\widehat C,\qquad
       \big(\operatorname{rank}_{\mathbf Z}\langle Y_U:U\rangle\big)^2
                   \ge 2p+|\mathcal S\cap\widehat C[2]| .              \tag{4}
$$
Additive notation on characters means multiplication. In particular the rank is at least $\lceil\sqrt{2p}\rceil$ independently of $K$, $\Delta$, the denominator size, the number of true poles, and the positive contact supports. Two actual character orders have least common multiple $p+1$: apply (4) to any generator of $\widehat C$. In particular some occurring character has order at least $\sqrt{p+1}$. Over the stabilizer field of a complex-conjugation-fixed line the same orbit gives rank at least half its rational rank, rounded up.

Fix just one true pole $q$ and the basis of lines whose infinity line is its multiplicative line. Apply the good Tate logarithm of §2 locally to each actual point, divide by the common $c_1z$, and reduce in the algebraic residue field $\overline{\mathbf F}_q$. Index the actual lines by $t\in C$ with the multiplicative line at $t=1$. The resulting function $f$ has $f(1)=0$, and for $t\ne1$ has $f(t)=\zeta_p^{x(t)/6}$ with $x(t)\in\mathbf F_p$ the affine Tate coordinate, using the reduced root of unity. All higher terms vanish in this reduction even when $s=1/6$. The finite-field Fourier support $\mathcal S_q$ of $f$ is contained in the reduction of $\mathcal S$, identifying complex roots of unity through the chosen place. Indeed a missing character gives an exact vanishing weighted logarithm, and its reduction after the same division forces its Fourier coefficient to vanish. The order $p+1$ is invertible at $q$, so Fourier transform and inversion are valid. Equivalently one may apply the principal idempotents with denominators dividing $p+1$.

On the torsor for the nonsplit torus there is a geometric projective reflection $t\mapsto t^{-1}$ fixing the specified line: use field conjugation on $\mathbf F_{p^2}$ after taking the line as origin. It acts affinely on the complementary $x$ chart. Its linear coefficient is $-1$ because it is a nonidentity order-two transformation on $\mathbf P^1$ fixing infinity and $p$ is odd. Hence $x(t^{-1})=-x(t)+b$. It follows in the residue field that
$$
                f(t)f(t^{-1})=\zeta_p^{b/6}(1-\delta_1(t)).
$$
The transform of the right side is nonzero on every character, including the trivial character whose unnormalized value is a unit times $p$. On the left the support of the transform is contained in $\mathcal S_q-\mathcal S_q$ by convolution. Hence $\mathcal S-\mathcal S=\widehat C$, and $\mathcal S=-\mathcal S$ by rationality of the global orbit. In particular $\mathcal S+\mathcal S=\widehat C$. This does not require that any of the individual reduced sums at the chosen $q$ be nonzero just because its algebraic lift is nonzero.

The single orbit is a quotient of the rational regular representation of $C$. Each complex character appears at most once, so its rational rank is $R=|\mathcal S|$. There are $R(R+1)/2$ unordered pairs allowing a repetition. Exactly $(R+e)/2$ of these sum to zero, with $e=|\mathcal S\cap\widehat C[2]|$. Therefore $p+1\le1+(R^2-e)/2$, proving (4). For the fixed-field assertion index the lines from a $c$-fixed line instead. The reflection acts on this rational permutation quotient by interchanging inverse modes and by the identity on each self-inverse mode. Its fixed dimension is $(R+e)/2\ge\lceil R/2\rceil$.

For a subgroup $C'\subset C$ of order $m>1$, the same argument on its suborbit through the chosen multiplicative line gives rank at least $\lceil\sqrt{2(m-1)}\rceil$, since the trivial Fourier coefficient becomes a unit times $m-1$ and $q>p+1\ge m$. These suborbits remain in $B(D)$. This restriction statement does not infer that the trace to a degree-$m$ color field retains the same modes.

Finally (4) itself supplies a positive rank in (3) without any height condition at a nonintegral input: the number of character orders at most 27 is bounded in dimension by the absolute constant $C_0=\sum_{j=1}^{27}\varphi(j)$. By the same inertia separation, for any finite set of true residual primes,
$$
  \operatorname{rank} B_*(F_0\prod_{p\in S}D^{(p)})
      \ \ge\ \sum_{p\in S}\max(0,\lceil\sqrt{2p}\rceil-C_0).
$$
The large-height criterion can be used at any eligible prime to replace its summand by the exact sum in (3). No bound on the rank over these varying fields is being assumed.

## Bibliographic reference

L. Furiò and D. Lombardo, *Serre's uniformity question and proper subgroups of $C_{\rm ns}^{+}(p)$*, arXiv:2305.17780 (2023, revised 2025), Theorem 1.5. The local and period arguments used here are proved in the linked repository results, with their primary references.
