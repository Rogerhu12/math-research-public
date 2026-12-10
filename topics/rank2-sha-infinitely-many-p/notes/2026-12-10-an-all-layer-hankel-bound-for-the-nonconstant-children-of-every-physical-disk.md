# An all-layer Hankel bound for the nonconstant children of every physical disk

For the two fixed sections $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ on $E_1$, fix a sufficiently large inert prime $p$ outside the old exclusions and use the bounded measure with Amice transform $F_p=D_C/D_V$. The [ordinary auxiliary-prime separation theorem](2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) gives full support on $\mathbf Z_p$. The arguments below also apply to its restriction to any *fixed* disk, sent to $\mathbf Z_p$ by $t\mapsto(t-a)/p^k$. Write $\mu$ for the resulting measure or for the original one, $F$ for its transform, and $\mathcal O$ for its unramified local coefficient ring.

On layer $n\ge1$ put $q=p^{n-1}$. A parent $u+q\mathbf Z_p$ has $p$ children $u+qj+p^n\mathbf Z_p$. For each child record its mass and its first moment in the current coordinate $t$. Let $s_n$ count the parents on which at least one of those two lists is nonconstant. This is a lower bound on the number of parents having a child with a nonzero endpoint. Let $s_n[B]$ count the parents on which the *mass* list is nonconstant modulo $p^B$. This second count is defined on both conductor parities without assuming an algebraic interpolation formula for the intermediate conductor.

For fixed $p$ and every fixed initial disk, every $m$ occurs as a lower bound for $s_n[B]$ on every sufficiently high layer, with a single precision $B$ depending on $m$ and the disk. We give a bound on the number of exceptional layers and a separate weighted sum of the exact rank deficiencies. For the original disk one nonzero algebraic moment determinant gives these bounds simultaneously at any prescribed finite set of study primes.

## The integral determinant and its forced factor

Take positive integers $b,d$ with $p\nmid b$ and $p\mid d$. For two lists $I,J$ of $m$ distinct nonnegative integers, use the integral series in $X-1$
$$
    D(X)=\det_{i\in I,\,j\in J}F(X^{b+d(i+j)}-1).
$$
Choose $x_0$ with $v_p(x_0-1)\ge1$ in the coefficient field, $x_0$ of infinite order. We can choose $I,J$ so that $D(x_0)\ne0$. In fact the entries there are the moments of the pushforward of $x_0^{bt}\mu$ by the continuous injection $t\mapsto x_0^{dt}$. Polynomials in the latter coordinate are uniformly dense in the continuous functions on its image. The logarithm recovers $t$ by a uniformly convergent power series divided by the fixed nonzero $d\log x_0$; polynomials in $t$ are dense by Mahler interpolation. If the infinite Hankel matrix had finite rank, a nonzero polynomial in that coordinate would annihilate the pushed measure, by the dependence among its first sufficiently many columns and this density. It would be supported on finitely many roots, contradicting full support.

For $Y=X^d-1$ put $[t]_{1+Y}=((1+Y)^t-1)/Y$. Its coefficients $\binom{t}{l+1}$ are bounded continuous functions of $t\in\mathbf Z_p$. The moment matrix factors on the two sides by expanding
$$
     X^{dit}=\sum_{e=0}^i\binom i e Y^e[t]_{1+Y}^{e}.
$$
The middle matrix has entries $\int X^{bt}[t]_{1+Y}^{e+f}\,d\mu(t)$ and lies in $\mathcal O[[X-1]]$. In every Cauchy–Binet term for the determinant, the two sets of $m$ distinct nonnegative exponents have combined sum at least $m(m-1)$. Thus
$$
  U(X)=D(X)/(X^d-1)^{m(m-1)}\in\mathcal O[[X-1]],\quad
  A=v_p U(x_0)=v_pD(x_0)-m(m-1)v_p(x_0^d-1)\ge0.                 \tag{1}
$$
The original rows and columns may be nonconsecutive. The proof introduces no factorial denominator.

## The full deficiency sum

With $v=v_p(d)$ the exact inequality is
$$
                       2\sum_{n>v}(m-s_n)_+\ \le\ A .              \tag{2}
$$
To see the multiplicity, fix any primitive $p^n$th root $\zeta$ and put $\eta=\zeta^q$. In $F((\zeta(1+Z))^{b+d(i+j)}-1)$ the constant term is a sum over the $q$ parents. Its term for $u$ equals
$$
 \zeta^{bu}(\zeta^{du})^{i+j}
                 \sum_{j'=0}^{p-1}\eta^{bj'}\mu(u+qj'+p^n\mathbf Z_p).
$$
The first derivative at $Z=0$ replaces each mass by its $t$-moment and multiplies by $b+d(i+j)$. Both terms vanish on every parent outside the $s_n$ counted ones, because $\eta^b$ is primitive and $p\mid d$. In the row and column spaces take the spans of the vectors $((\zeta^{du})^i)_{i\in I}$ and $((\zeta^{du})^j)_{j\in J}$ from the counted parents. Their dimensions are at most $\min(s_n,m)$. The constant matrix belongs to the tensor product of those spans. In the first derivative, multiplication by $b+di+dj$ changes at most one of the two vectors in each term. After two invertible constant changes of bases over the splitting field, the complementary rows and complementary columns therefore vanish to order at least one, and their intersection block to order at least two. Factoring one $Z$ from each such row and each such column gives order at least $2(m-s_n)_+$ at $\zeta$.

For $n>v$, $\zeta^d-1\ne0$, so this is also a zero with the same lower multiplicity of $U$. For any finite selection of these levels the product of their cyclotomic factors with these multiplicities divides $U$ over the integer ring. Weierstrass division by the entire monic distinguished product in $X-1$ has zero remainder because of the distinct roots and their multiplicities in characteristic zero. No assertion of integral comaximality of different cyclotomic factors is required. At $x_0$, each $\Phi_{p^n}(x_0)$ has valuation one, by lifting the exponent. Evaluation now gives (2).

## A bound at one fixed residue precision

With $B=A+2$, among the indices satisfying
$$
                    n>v,\qquad \varphi(p^{n-v})>m(m-1),             \tag{3}
$$
at most $A$ have $s_n[B]<m$. Here the rank calculation uses the constant matrix alone. On a parent with all masses equal modulo $p^B$, its constant contribution above is in $p^B$ times the integral splitting ring. The remaining parents contribute a sum of $s_n[B]$ integral matrices of rank one. If there are fewer than $m$ of them then $v_pD(\zeta)\ge B$, as follows from multilinearity. Since $v_p(\zeta^d-1)=1/\varphi(p^{n-v})$, (3) yields $v_p U(\zeta)>A+1$.

For the counting step, if an integral series $W$ has values of valuation at least the integer $e$ on a primitive layer, its remainder modulo $\Phi_{p^n}(X)$ has coefficients in $p^e\mathcal O$. Indeed the powers of $\zeta-1$ through degree $\varphi(p^n)-1$ form an integral basis over the unramified base. If $n<n'$ then $v_p(\Phi_{p^n}(\zeta_{p^{n'}}))=p^{n-n'}<1$. Successive monic divisions in increasing order now show that a series taking values of valuation at least $e$ at $t\le e$ chosen levels has valuation at least $t$ at $x_0$. At the first step subtract a remainder in $p^e\mathcal O[[X-1]]$ and divide by $\Phi_{p^n}$; the quotient has valuation at least $e-1$ at all remaining levels. Evaluation of the first factor at $x_0$ restores one power. Taking $e=t=A+1$ would contradict (1), proving the bound. In particular the growth of $s_n$ and the bounded-precision assertion hold in every fixed disk. Formula (3) bounds the *number* of late exceptions and does not locate the last one.

## One algebraic determinant for several primes

For a nonempty finite set $\mathcal P$ of permitted inert primes take $M$ divisible by all $p+1$ (and by the fixed old stride if desired), $d$ divisible by every $p\in\mathcal P$, and $b$ prime to every $p\in\mathcal P$. Use the original whole measure at each prime and $x_{0,p}=g_p^M$, with $g_p=(1+p\sqrt{-3})/(1-p\sqrt{-3})$ in its marking. Then the nonzero determinant in (1) can be chosen to be the same algebraic number
$$
 H=\det_{i\in I,\,j\in J}
       \frac{h_{M(b+d(i+j))}(C)}{h_{M(b+d(i+j))}(V)} .            \tag{4}
$$
Here $h$ denotes the physical additive Taylor derivative, or its coefficient with the common factorial removed. In these weights the evaluation of the original bounded ratio is exactly $F_p(g_p^{M(b+d(i+j))}-1)$; the reference does not vanish, by cyclicity and the nonzero coefficient functional in the tame-invariant line. This is the horizontal specialization of the [integral angular comparison](2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). Choose $I,J$ at any one of the primes by the full-support argument. The resulting algebraic value in (4) is then nonzero in every marked completion, and (2) gives there
$$
  2\sum_{n>v_p(d)}(m-s_{p,n})_+
       \ \le\ v_{\mathfrak p}H-m(m-1)(1+v_p(Md)).                 \tag{5}
$$
The precision and the bound in (3) use this same residual valuation at each prime. The estimates in a proper subdisk use the actual restricted transform, for which a common algebraic value across primes is not asserted.

## Arithmetic size if an odd layer has few nonconstant parents

The powers in the [cyclotomic basis of the child differences](2026-12-10-the-cyclotomic-power-basis-of-the-physical-child-masses-and-their-auxiliary-poles.md) give an additional characteristic-zero bound for the whole original disk. If an odd layer has only $s$ parents with nonconstant mass list, the primitive value $\alpha=F_p(\zeta-1)$ is a sum of at most $w=(p-1)s$ distinct powers of $\zeta$ with nonzero coefficients from the fixed old field. For fixed $p$ the projective tuple consisting of $1$ and all these coefficients has logarithmic height at most
$$
                           O_p(w\log(2+w)).                         \tag{6}
$$
In particular when $w$ is bounded its entries belong to one finite set independent of the conductor. To prove this, use the *unreduced raw* marked reference–reference and target–reference rows $B_n,A_n$ in the [all-depth finite old matrix alphabet](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). The finite-alphabet assertion there is for every fixed pair of old sections; take the actual $C,V$ and use the inverse cyclic labels as in the one-prime face construction. At the primitive argument multiplication by $B_n(\zeta)\ne0$ takes $\alpha$ to $A_n(\zeta)$, since the common signed factor cancels. Its matrix on the selected $w$ distinct power-basis columns has rank $w$ over the coefficient field. Each column is the reduction of a single cyclic shift of $B_n$, whose power-basis coefficients are differences of two entries of that raw row. The right side has the same description using $A_n$. All entries so obtained are from a fixed finite alphabet for this $p$, including a fixed common integer denominator. Some $w$-row minor is invertible. Cramer's rule gives the projective tuple as the determinants of this matrix and its single-column replacements. After clearing the fixed entry denominators, Hadamard's inequality at the finitely many embeddings gives (6); every other finite-place contribution is nonpositive. The rows need not be divided by characteristic values of the reference separately.

There is an alternate explanation of qualitative growth which applies to any fixed subdisk, even without the old alphabet. An unbounded sequence of levels having at most $D$ parents with a nonconstant list modulo precisions tending to infinity would express the values of $F$ at primitive roots, up to errors tending to zero, as sums of at most $(p-1)D$ root powers with coefficients in the compact local integer ring. Pass to a subsequence on which these coefficients converge to fixed $c_j$. Apply the torsion-distance theorem to the integral series $F(X-1)-\sum_j c_jY_j$ on the formal multiplicative torus in the coordinates $X-1,Y_j-1$. Its sufficiently close torsion points lie in finitely many torsion translates of formal subtori contained in its zero set. Since the first coordinates have unbounded order, one of these subtori has a nonconstant projection there. A one-parameter subgroup then gives $F(\epsilon_0 X^{b_0}-1)=\sum_j c_j\epsilon_jX^{b_j}$ with $b_i\in\mathbf Z_p$, $b_0\ne0$ and torsion $\epsilon_i$. Translating the parameter by torsion removes $\epsilon_0$. Averaging over the kernel $\mu_{p^{v_p(b_0)}}$ retains only the terms with $b_i/b_0\in\mathbf Z_p$. In characteristic zero, substitution by $X^{b_0}$ is injective, so $F(X-1)$ is a finite sum of $X^a$ with $a\in\mathbf Z_p$. Uniqueness of the measure would give finite support. This contradicts full support. The integral one-variable argument above additionally gives the numerical defect and exceptional-level bounds. [Vlad Serban, *An infinitesimal $p$-adic multiplicative Manin–Mumford conjecture*, Proposition 2.8 and Definition 2.4](https://jtnb.centre-mersenne.org/article/JTNB_2018__30_2_393_0.pdf#page=5).

The determinant (4) uses the undivided original ratio. Dividing each entry by $(b+d(i+j))^2$ makes a different determinant. In particular (5) cannot be transferred to the double-primitive Hankel numerator ideal by replacing entries without accounting for that factor. The estimates establish growth on each fixed disk and a common marked arithmetic bound for every size tested. A positive proportion uniform as the initial disk moves, or an estimate for the global height of (4) strong enough to rule out infinitely many bad primes, remains open.