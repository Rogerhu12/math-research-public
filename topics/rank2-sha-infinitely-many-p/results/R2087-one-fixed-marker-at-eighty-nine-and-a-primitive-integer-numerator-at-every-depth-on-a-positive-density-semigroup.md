# R2087 — One fixed marker at eighty-nine and a primitive integer numerator at every depth on a positive-density semigroup

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-fixed-marker-at-eighty-nine-and-a-primitive-integer-numerator-at-every-depth-on-a-positive-density-semigroup.md)。以下保留全部证明正文。

# One fixed marker at eighty-nine and a primitive integer numerator at every depth on a positive-density semigroup

Use $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, and $A=E_{225}$, $B=E_{2025}$. Use the fixed norm-one sequence $Q_n$ on the complete norm shell, and its squared second multiplicative difference $G_n$, from [the global sequence, Sections 1–3](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). Its table is zero outside index $1\bmod720$. Define the **unsquared** difference, its denominator ideal and two ordinary integers by
$$
 H_j=\prod_{d\mid j}Q_{j/d}^{(\mu*\mu)(d)},\qquad
 \mathfrak d_j=\{a\in\mathcal O_K:aH_j\in\mathcal O_K\},\qquad
 D_j=N\mathfrak d_j,
$$
$$
 X_j=D_j(H_j+H_j^{-1}),\qquad
 Y_j=D_j(H_j-H_j^{-1})/\lambda.                                       \tag{1}
$$
In particular $G_j=H_j^2$, with this global square root given before reduction. The statement uses the actual previously fixed table, including its fixed integer denominator. Sections 4–5 give an oriented twelfth root of $G_j$ before reduction, with exponent exactly $b(m)$ in each primitive unit-line product, and further strengthen (3) to the bounds in (8).

There is a **single** split prime $s_0$ with primary generator congruent to one modulo $720\mathcal O_K$, and a fixed ray of ordinary split primes $q\ne s_0$, on which one has the unconditional assertion
$$
 Y_{s_0 n}\ne0\qquad\text{for every }n\ge1
                  \text{ supported on that ray}.                       \tag{2}
$$
All exponents of the primes in $n$ are allowed. If the set of study primes at which the whole usual primary of $A/\mathbf Q$ is finite is finite, the ray contains a subset $\mathscr P$ of positive natural prime density such that, for every $\mathscr P$-supported $n$,
$$
           n\mid Y_{s_0n},\qquad
           D_{s_0 n}\ge\frac{\sqrt3}2\,n,\qquad
           N\mathfrak d(G_{s_0n})\ge\frac34\,n^2.                       \tag{3}
$$
Here $\mathfrak d(G)$ denotes the denominator ideal of the displayed element of $K$. A fixed primary generator condition on degree-one primes over $K$ may be replaced by the union with its conjugate to count rational primes. Formula (3) uses one power of the genuine unsquared global difference. The potentially ineffective size of the density does not depend on the exponents or on the number of distinct factors used subsequently.

## Lowest terms on the rational conic

Since $\bar H=H^{-1}$, both $H$ and $H^{-1}$ are units at the inert and ramified places. At a rational split prime $l$, write $v=v_{\mathfrak l}(H)$, so $v_{\bar{\mathfrak l}}(H)=-v$. The exponent of $l$ in $N\mathfrak d(H)$ is $|v|$. Hence $DH$ and $DH^{-1}$ are conjugate algebraic integers. Every difference $u-\bar u$ in the Eisenstein integers is in $\lambda\mathbf Z$ (write $u=a+b(-1+\lambda)/2$). This proves that (1) gives integers and
$$
                         X_j^2+3Y_j^2=4D_j^2.
$$
If $v\ne0$, then $l\ne3$ and $v_{\mathfrak l}(H-H^{-1})=-|v|$, since the two summands have different valuations. Thus $\gcd(Y_j,D_j)=1$. It follows in particular that the rational coordinate $(H_j-H_j^{-1})/\lambda$ already has denominator exactly $D_j$, and that $|Y_j|\le 2D_j/\sqrt3$. We also have $N\mathfrak d(G_j)=D_j^2$. Thus every external split-place cost in (3) is an actual retained denominator, with no hidden cancellation on projection to this rational coordinate. Finally at every sufficiently large prime in the strong ray, $Q_j$ is a unit at both primes for **all** indices $j$, as proved in the global sequence. There (1) gives exactly
$$
                     v_q(Y_j)=v_{\mathfrak q}(G_j-1),                 \tag{4}
$$
with both sides infinite when $G_j=1$, because $H_j-H_j^{-1}=H_j^{-1}(G_j-1)$.

## The fixed marker and the condition at eighty-nine

Fix $l=89$, inert in $K$. We need a prime satisfying the **actual** large-order result at this particular $l$ together with the full $720$-ray requirement, so we verify compatibility. Use [the fixed linear symbol at eighty-nine, Sections 3–4](../notes/2026-12-11-the-fixed-linear-symbol-at-eighty-nine-and-its-full-distribution-on-the-central-galois-group.md). Take its additional prescribed field to be the ray class field of modulus $720\mathcal O_K$ (or any fixed abelian enlargement over $K$ containing it and the old cubic). Its compositum with the torsion field is abelian over that torsion field. It therefore satisfies the noncontainment condition (6) of that proof: the actual $89$-primary compact-point division image over the infinite torsion field is the nonabelian Heisenberg group (5). This part uses the independently certified usual-primary calculation at the supersingular **study** prime $89$, as used in the fixed linear symbol, and does not insert $89$ in a sufficiently-large-prime corollary.

At the level $m=89^h$, impose the identity on the $720$-ray field and on the old cubic, and the scalar $-1$ on $A[m]$. The determinant is one modulo $m$. For precision one can also require $v_{89}(s_0-1)=h$. These requirements are compatible in the abelian torsion data by the CM character of conductor $90\mathcal O_K$ and the ray class theorem. Namely take a primary class one on the old ray (enlarge the fixed old modulus if necessary, still prime to $89$), and equal to $-1+89^h t$ modulo $89^{h+1}\mathcal O_K$ with $\operatorname{Tr}_{K/\mathbf Q}t\equiv-1\bmod89$. Its norm is $1+89^h\bmod89^{h+1}$ and its CM multiplier modulo $m$ is $-1$. This also gives the unit conditions in Section 4 of the fixed linear symbol: the cubic factor is trivial, $\alpha_{s_0}-1\equiv-2\bmod89$, and $a_{s_0}(B)-2\equiv-4\bmod89$. Take any compatible elliptic division data lifting this prescription. The distribution (8) there for the *actual* $Z_{s_0}$ gives, for $h$ above the fixed index losses, a positive-density choice with
$$
                              89\mid\operatorname{ord}(Z_{s_0}).
$$
Indeed the permitted coset in $\mu_{89^h}$ contains more than one value, so choose a nonidentity value for $Z_{s_0}^{(s_0-1)/89^h}$. Fixed enlargements of the table clearing scalar only increase a fixed loss, absorbed by $h$. Fix one such $s_0$ away from all fixed exclusions. The $720$ ray makes it an eligible *direction prime* for the global sequence formula.

Now take ordinary primes $q=(\gamma)\overline{(\gamma)}$ with primary $\gamma\equiv1\bmod720\mathcal O_K$ and $\gamma\equiv\lambda\bmod89\mathcal O_K$. At conjugate primes the second residue may be $-\lambda$, which gives the same trace and norm. The CM character of $B$ on this ray is $\gamma$, hence
$$
                  q\equiv3,\qquad a_q(B)\equiv0\pmod {89}.
$$
Let $a^*(m)=a_m(B)$ for $m\equiv1\bmod720$, zero otherwise, normalized by $a^*(1)=1$, and put $b=\mu*\mu*a^*$. On the semigroup generated by strong-ray primes every divisor is one modulo $720$; there $b$ is the multiplicative convolution of multiplicative functions, and is multiplicative. For $q$ in the new ray the good Hecke recurrence gives, modulo $89$,
$$
 b(q^{2i+1})=-2(-3)^i\quad(i\ge0),\qquad
 b(q^{2i})=(1-3)(-3)^{i-1}\quad(i\ge1).
$$
These residues are units in every power. Therefore $89\nmid b(n)$ for every $n$ as in (2). The global sequence formula (2) at $s_0$ reads
$$
                   G_{s_0 n}\equiv Z_{s_0}^{12b(n)}
                                        \pmod{\mathfrak s_0}.
$$
Its $89$-part has exactly the same nontrivial order as that of $Z_{s_0}$. In particular $G_{s_0n}\ne1$ in characteristic zero. This proves (2).

## The simultaneous divisibility and the density

Under the finite-support hypothesis include $89$, $s_0$, the three fixed small primes and the original finite exclusions among the finite set of primes in Section 4 of the global sequence. Impose the sieve conditions (9) there on $q$, along with the residue $\gamma\equiv\lambda\bmod89$. The extra condition is consistent since its norm is $3\bmod89$ and so $89\nmid q-1$. At other fixed primes $l>5$ choose $\gamma\equiv2\bmod l$ to avoid $l\mid q-1$. At $2,3,5$ use $\gamma\equiv1+720\zeta\bmod 30\cdot720$ with $\zeta$ a primitive cube root, which gives precisely the desired fixed valuations. Chinese remaindering and the ray class theorem give a nonempty starting ray. For primes outside the finite set the remaining condition is $l^2\nmid q-1$; the independent local densities and the upper bounds for the large-square tail in Section 4 of the global sequence are unaffected by this fixed additional ray. This gives $\mathscr P$ of positive natural density and, by the conclusion there,
$$
               Z_{q^r}^{720}=1\bmod q^r \qquad(q\in\mathscr P,\ r\ge1).
$$
We use this on precisely the original repeated-prime products.

For a prime $q^r\Vert n$, the cofactor $s_0 n/q^r$ is coprime to $q$. Its $b$ coefficient contains the factor $b(s_0)=a_{s_0}(B)-2\equiv0\bmod720$, since the two CM roots at $s_0$ are each one modulo $720$. This last congruence has no condition at $89$. Indeed $b(s_0)$ can even vanish as an integer without affecting the argument. Thus the true global-sequence formula at $q$ gives $G_{s_0 n}\equiv1\bmod\mathfrak q^r$ itself. By (4) every $q^r$ divides the **same** rational integer $Y_{s_0n}$. Formula (2) shows that this integer is nonzero, so its absolute value is at least $n$. The conic identity now gives both bounds in (3).

## The oriented common-unit quotient and the smaller integer

On each full nonaxial norm shell, let $\mu_6$ act by $(a,b)\mapsto(ea,eb)$. This acts freely and preserves the matrix weight: on $D(a,b)$ it is right multiplication by $\operatorname{diag}(e,\bar e)$, one of the twelve right units. Define the algebraic numbers
$$
 I_j=\prod_{(a,b)/\mu_6,\;N(a)+N(b)=j,\;ab\ne0}(b/a)^{w(a,b)},
    \qquad T_j=\prod_{d\mid j} I_{j/d}^{(\mu*\mu)(d)} ,
$$
with $I_j=1$ for positive nonintegral indices. Since the ratio $b/a$ itself is fixed on each unit orbit, no section of that orbit and no root is chosen. Simultaneous conjugation gives $\bar I_j=I_j^{-1}$. In fact $Q_j=I_j^3$ in $K$. To see this first replace $\mu_6$ by its common sign subgroup. Group also by the swap $(a,b)\mapsto(b,a)$; it negates $w$. On a four-element orbit the contribution to $Q_j$ is
$$
 b^w(-b)^w a^{-w}(-a)^{-w}=(b/a)^{2w};
$$
this is also the product of the ratios with their weights on the two sign classes. If swapping fixes a sign class, the weight is zero, since it is both negated and unchanged. This proves the common-sign formula exactly. Each full-unit orbit has three common-sign classes with the same ratio and weight. Consequently $H_j=T_j^3$ and $G_j=T_j^6$.

At every strong-ray prime $p$, set $j=p^rm$ with $p\nmid m$. We have the **oriented** local equalities
$$
 \frac{I_{p^rm}I_{p^{r-2}m}}{I_{p^{r-1}m}^{\,2}}
       \equiv Z_{p^r}^{2a^*(m)}\pmod{\mathfrak p^r},\qquad
 T_{p^rm}\equiv Z_{p^r}^{2b(m)}\pmod{\mathfrak p^r}.                 \tag{5}
$$
We give the orbit calculation because taking a sixth root of the congruence for $G_j$ would leave a varying residue in $\mu_6$. In the image-line product of Section 3 of the global sequence, divide the norm matrices by the **common-unit action** above. Every integral matrix contributing a given unit line has the same weight and line as its six right multiples by these common units. The sum of the weights on that line, previously $12a^*(m)w_{p^r}(j')$ for unit slope $j'$, becomes exactly $2a^*(m)w_{p^r}(j')$ as an integer; hence the product is $Z_{p^r}^{2a^*(m)}$. This uses the summed line identity for the fixed old vector at cofactor $m$, including its zero when the norm support is empty.

To match the full difference of $I$ with this product, write $a=\pi^h\bar\pi^{i-h}a_1$, $b=\pi^k\bar\pi^{l-k}b_1$, with $a_1,b_1$ prime to both primes over $p$, just as in the proof of (1) of the global sequence. Then $p^iNa_1+p^lNb_1=p^r m$. Index each such stratum by the **simultaneous $\mu_6$-orbits** of $(a_1,b_1)$. These orbits are carried bijectively to the original orbits by multiplying the two fixed local powers. Both powers are one modulo $720$, so the old weight stays $w(a_1,b_1)$. Simultaneous conjugation preserves the quotient and negates the weight, giving total weight zero at each pair of exponents $i,l$. Thus all constant scalar factors from the powers of $\pi,\bar\pi$ disappear in the product of ratios. Define the local unit
$$
 P_{i,l}=\prod_{(a_1,b_1)/\mu_6}(b_1/a_1)^{w(a_1,b_1)}.
$$
Again $\bar P_{i,l}=P_{i,l}^{-1}$. The contribution to $I_{p^r m}$ is $P_{i,l}^{(i+1)(l+1)}$. Shifting one or two powers from both indices as in the global-sequence proof leaves exactly one copy of $P_{0,0}$, and two copies of $P_{i,l}$ when $i,l\ge1$; if either is zero then both are zero since $p\mid p^r m$. This follows from $(i+1)(l+1)-2il+(i-1)(l-1)=2$ for $i,l\ge1$, where the last term is zero when one index is one.

For $i=l=0$ the primitive unit line slope from the first column is $b_1/a_1$. For $i,l\ge1$ the two events giving a unit column are $h=k=0$ and $h=i,k=l$. They contribute respectively the first-column slope $\bar\pi^{l-i}b_1/a_1$ and second-column slope $-\bar\pi^{i-l}\bar a_1/\bar b_1$. The second expression is invariant under the common unit action just as the first is. Its minus sign and its scalar power have exponent the zero total weight on precisely this quotient, leaving $\bar P_{i,l}^{-1}=P_{i,l}$. The first event gives $P_{i,l}$ as well. These are every primitive unit-line term, including when both contents are positive. This proves the first formula of (5); multiplying it over the divisors of $m$ with the weights $(\mu*\mu)(d)$ proves the second. In particular (5) uses no sign lost in passage from characteristic zero to a residue field.

Apply (5) at $s_0$ and at each $q\mid n$ from the positive-density set. At the marker, $T_{s_0n}$ has nontrivial $89$-part after reduction since $2b(n)$ is an $89$-unit. At each $q^r\Vert n$ we have $T_{s_0n}\equiv1\bmod\mathfrak q^r$ because $720\mid b(s_0n/q^r)$. It follows that there is a smaller nonzero ordinary integer divisible by $n$. For any $T=T_{s_0n}$, choose an integral generator $u$ of the numerator ideal of $T$ in reduced ideal form, using class number one. Its conjugate ideal is the denominator ideal, and they are relatively prime. Therefore $T=\varepsilon u/\bar u$ with $\varepsilon\in\mu_6$, and $N u=N\mathfrak d(T)$. If $\varepsilon=\eta^2$ choose $\eta\in\mu_6$ and put
$$
 k=(\eta u-\overline{\eta u})/\lambda .
$$
If $\varepsilon=-\eta^2$ put $k=\eta u+\overline{\eta u}$. These are ordinary integers; changing the choices only changes the sign in the construction. In the two cases $\varepsilon u-\bar u$ is respectively $\eta\lambda k$ and $-\eta k$. Hence $k\ne0$ by the marker, and $q^r\mid k$ by (5), since $u,\bar u$ are units at both places. The bound $|k|\le2\sqrt{N u}$ gives
$$
 n\mid k,\qquad N\mathfrak d(T_{s_0n})\ge n^2/4,\qquad
 D_{s_0 n}\ge n^6/64,\qquad N\mathfrak d(G_{s_0n})\ge n^{12}/4096.     \tag{6}
$$
The second and third powers here follow from the actual algebraic identities $H=T^3$, $G=T^6$ and multiplication of the ideal valuations. The height bound concerns one globally chosen numerator direction, rather than a product over six possible reductions.

## A single representative of the twelve right units

There is one further exact division preserving orientation. Only odd norms contribute, since $w$ is zero outside norm $1\bmod720$. On an active shell $N(a)\ne N(b)$. Set
$$
 L_j=\prod_{\substack{(a,b)/\mu_6,\;N(a)+N(b)=j\\0<N(a)<N(b)}}
                (b/a)^{w(a,b)},\qquad
 V_j=\prod_{d\mid j}L_{j/d}^{(\mu*\mu)(d)} ,
$$
again using one at nonintegral positive indices. These are fixed $K$-numbers. On common-unit orbits, multiplication on the right by the quaternion unit with columns $(0,1),(-1,0)$ interchanges the two norm inequalities. It sends the ratio $r=b/a$ to $-1/\bar r$ and leaves the weight unchanged. Simultaneous conjugation on the selected half negates the weight, hence its total is zero and $\bar L_j=L_j^{-1}$. The complementary product is therefore $(-1)^0\bar L_j^{-1}=L_j$. We obtain exactly $I_j=L_j^2$, $Q_j=L_j^6$, $H_j=V_j^6$ and $G_j=V_j^{12}$. There is no choice of ordering at tied active norms.

In the proof of (5), retain precisely the common-unit orbit with $Na<Nb$ inside each orbit under all twelve right units. This gives each matrix ideal exactly once in the unit-line product: its new exponent is $a^*(m)w_{p^r}(j')$. In the content calculation restrict the product $P_{i,l}$ to the pairs with $p^iNa_1<p^lNb_1$. This condition is independent of the two choices $h,k$ of the local factor exponents. It is unchanged when the calculation shifts both $i,l$ down by one or by two, because both sides are divided by the same power of $p$. The orbit set in each such shifted stratum is therefore identical. It is also preserved by simultaneous conjugation, so the zero total weight and conjugate-inverse product, including the exact second-column sign, hold on this very half. Exactly the same first and second primitive events as in Section 4 now give the first congruence of (5) with $I$ replaced by $L$ and exponent $a^*(m)$. All inactive shells contribute one on both sides; in particular no even norm introduces a tie. After the two divisor differences the full formula is
$$
                         V_{p^r m}\equiv Z_{p^r}^{b(m)}
                                         \pmod{\mathfrak p^r}.          \tag{7}
$$
It directly reads the unpowered original unit-line product at $m=1$.

At the fixed marker the value $V_{s_0n}$ still has nontrivial $89$-part, while $q^r\Vert n$ gives $V_{s_0n}\equiv1\bmod\mathfrak q^r$ because $720\mid b(s_0n/q^r)$. Use $T=V_{s_0n}=\varepsilon u/\bar u$ in the primitive integer construction following (5). It now gives a nonzero integer of absolute value at most $2\sqrt{N\mathfrak d(V_{s_0n})}$ and divisible by $n$. In particular
$$
 N\mathfrak d(V_{s_0n})\ge n^2/4,\qquad
 D_{s_0n}\ge n^{12}/4^6,\qquad
 N\mathfrak d(G_{s_0n})\ge n^{24}/4^{12}.                             \tag{8}
$$
Here the last two estimates are for the originally defined $H,G$ with their full exponents. To contradict finite support by (8) it would suffice to bound the actual divisor of $V_{s_0n}$ more sharply on suitable indices, or to give a nonzero remainder modulo $n$ for its primitive integer. The marker ensures that this integer is nonzero in characteristic zero throughout the semigroup. The local norm sums give (7) at every original index; they do not bound all external divisors of $V_j$.

## Variation after fixing the rational norm of the moving prime

The marker can be chosen with $v_{89}(\operatorname{ord}Z_{s_0})=e$ arbitrarily large. Indeed in the fixed-linear-symbol proof the possible high-depth values contain a coset of a subgroup of index bounded independently of $h$. Fix $s_0$ with $e\ge2$, and use its actual projection $z$ of $Z_{s_0}$ to the $89$-primary cyclic subgroup of $\mathbf F_{s_0}^\times$. Then for $n=q$ on the indicated ray the exact marked value is
$$
                (V_{s_0q}\bmod\mathfrak s_0)_{89}
                            =z^{\,a_q(B)-2}.                           \tag{9}
$$
Even after fixing the rational prime $q$ in any further compatible invertible rational progression, the right side takes all the $89^{e-1}$ values with exponent congruent to $-2\bmod89$, each at positive prime density. This is also true with the finite-support sieve if the progression is locally compatible with that sieve. In particular this statement concerns the moving *prime* $q$, with the marker held fixed; a condition fixing the full nonrational CM ray at $89$ would be a different restriction.

Here are the local and density details. Keep the prescribed old ray at $2,3,5$. Write the primary generator as $\gamma=x+y\lambda$ in $\mathcal O_K\otimes\mathbf Z_{89}$. Impose $x\equiv0,\ y\equiv1\bmod89$. The norm $x^2+3y^2$ can be fixed at every finite precision demanded by the rational progression while $2x$ takes all residues in $89\mathbf Z/89^e$. Indeed for each such $x$ choose any lift to the larger precision. For a chosen norm lift congruent to $3\bmod89$, the equation for $y$ has exactly one solution near $1$ by Hensel, since $6y$ is a unit. The old CM multiplier is one, so $a_q(B)=2x$. At the rational primes away from $89$ retain any compatible fixed ray lifts, including the rational $q\bmod s_0^a$ if required. The Chinese remainder theorem and the prime-ideal ray class theorem give positive density for each choice at $89$. The optional squarefree sieve retains positive density by the same tail estimate as above, since the added conditions are over a fixed finite modulus. Marking the conjugate generator changes the sign of $y$ and preserves $2x$.

As one application, fix any desired positive integer $J$ and choose the marker with $89^{e-1}>J$. No list of $J$ predictions on these primes, each locally constant when the rational integer $q$ is restricted to a suitable common nonempty compatible invertible progression, can cover (9) throughout that progression. In particular one can test $J$ rational functions of $q$ with fixed coefficients at the marker by reducing their values in $\mathbf P^1(\mathbf F_{s_0})$. Shrink the $s_0$-adic ball away from their finitely many poles and zeros so each reduction is constant, and retain all other fixed congruences. Whenever their reductions lie in $\mathbf F_{s_0}^\times$ take the $89$-part; the others cannot equal the actual nonzero residue. Formula (9) then excludes all $J$ predictions on positive-density classes. This use of the distribution does not impose a height bound on the actual reciprocal numerator ideal in (8).
