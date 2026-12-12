# At least nine nontorsion contact pairs on every actual plane quartic

**Theorem (proved).** Let $(E,p)$ be an actual sufficiently large exceptional pair and take the rational quartics $C$ of the [common bitangent theorem](R2119-one-rational-bitangent-and-the-full-bitangent-field-on-every-actual-quartic.md). Write $L=\mathbf Q(E[2])$, $K$ for the actual quadratic Cartan field and $F=LK$. Write $A$ for the same rational threefold for all the quartics.

For a bitangent with divisor $2P+2Q$ take the unordered signed class of $[P-Q]$ in $\operatorname{Jac}(C)/\{\pm1\}$. The Torelli twist disappears on this quotient, giving a point of $(A/\{\pm1\})(F)$. **At least nine distinct such points per quartic have nontorsion lifts.** Except possibly when
$$
                    K=\mathbf Q(i),\qquad
       \mathbf Q(E[4]/\{\pm1\})=L\mathbf Q(i),                    \tag{1}
$$
every genuine pair $P\ne Q$ has nontorsion difference and the lower bound is sixteen. The field on the left of the second equality means the fixed field of the kernel of the action on all four-torsion points up to sign.

The unique rational bitangent either has a rational hyperflex, giving a rational point of $C$ with $4P$ canonical, or gives a rational Kummer point with nontorsion lifts. Distinctness is asserted on each individual curve.

## 1. Torsion on the common quotient

By [R2065 (12)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md), $L$ has group $S_3$ and its quadratic field $k$ is different from $\mathbf Q(i)$. The group of $F$ is $S_3$ or $S_3\times C_2$. By [prime-level transitivity](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md) all the $E[\ell]$ are irreducible, and the lines form a single orbit for every prime $\ell$.

There is no nonzero torsion point of $A$ rational up to sign over $\mathbf Q$. Indeed its prime-order multiple would give a one-dimensional submodule, whereas $A[\ell]$ has the same semisimplification as $E[\ell]^2\oplus E^\varepsilon[\ell]$, where $\varepsilon$ cuts out $K$. This is isogeny invariance of semisimplification, including primes dividing the isogeny degree: two stable lattices in the same rational Tate module give the same residual composition factors by comparing their finite quotient under multiplication by $\ell$. The same argument excludes the $p$-part over $F$, since $E[p]$ remains irreducible there. A fixed line over $F$ would have orbit size at most $[F:\mathbf Q]\le12$, less than $p+1$.

Away from $p$ the isogeny of odd degree $p^2$ in §1 of the bitangent theorem identifies $A[\ell^a]$ over $F$ with three copies of $E[\ell^a]$. A projectively rational point of order $\ell^a$ therefore gives a point $v$ of that order on $E$ rational up to sign over $F$. The normal subgroup $G_F$ also preserves every conjugate of $v$ up to sign. Choose three conjugates with distinct directions modulo $\ell$ by transitivity, using a Tate basis to view primitive columns modulo $\ell^a$. Two give a basis and the third has both coordinates units. Hence each element of $G_F$ acts by a common scalar $\pm I$ on the entire module. In particular $\mu_{\ell^a}\subset F$ by determinant. The abelianization of $\operatorname{Gal}(F/\mathbf Q)$ has exponent two and degree at most four, so only the prime powers $2,4,8,3$ need be considered.

For $\ell=3$ the projective image would be a transitive subgroup of $S_4$ and a quotient of $S_3$ or $S_3\times C_2$. Its order is divisible by four and divides twelve. Order twelve would require the quotient $A_4$, impossible for these groups. Order four would give the transitive Klein group (a cyclic group of order four is not a quotient), which consists of even permutations. This contradicts the mod-three determinant, the permutation sign on the four lines. Thus there is no odd part.

If four occurs, $i\in F$ and the action on $E[4]$ modulo signs cuts out precisely $F=L(i)$, since it sees $E[2]$ and the determinant, and $i\notin L$. We show $k$ is imaginary. Otherwise complex conjugation acts trivially on $E[2]$ and nontrivially on $i$. Modulo four it is then $I+2U$ with $\operatorname{tr}(U)=1$ in $\mathbf F_2$, by determinant. Its projective class is central in the image since it lies in $\operatorname{Gal}(L(i)/L)$. Thus every conjugate of $U$ under $\mathrm{GL}_2(\mathbf F_2)$ differs from $U$ by a scalar, and preserves the unordered set of its eigenlines. Trace one means the characteristic polynomial is separable, so rational eigenlines would give an invariant two-element subset of a transitive three-element set. There can be no rational eigenline. But complex conjugation has a primitive fixed vector on $T_2 E$ (intersect the fixed rational line with the lattice), yielding a nonzero vector killed by $U$. This contradiction proves that $k$ is imaginary. Since $K$ is imaginary too and the third quadratic field of $kK$ is real, $i\in F$ requires $K=\mathbf Q(i)$. In particular (1) is necessary. The remaining possible order eight would require $\sqrt2\in F$, so $k=\mathbf Q(\sqrt{-2})$ by the three quadratic fields just found. We next exclude eight directly from the projective action, without a list of two-adic images.

## 2. The obstruction at level eight

If eight occurs, every element of $G_F$ is scalar $\pm I$ on $E[8]$. The group modulo signs at eight is thus again $S_3\times C_2$, since it already sees $F$ at four. Its central element fixing $L$ and moving $i$ is represented by $T=I+2U$ modulo eight, with $U\bmod2$ as in §1, trace one and no rational eigenline. The argument establishing that last property used only centrality and determinant. In particular $U$ is not scalar modulo two. The projective image of an element of order two must satisfy $T^2=\pm I\bmod8$. Here
$$
              T^2=I+4(U+U^2)\equiv5I\bmod8
$$
since $U^2+U+I=0$ modulo two. This is neither allowed sign. This proves that all the torsion under consideration is killed by four.

## 3. Counting contacts by two canonical series

The unordered pair of contacts is defined over $F$ since the line is. Each difference is thus rational up to sign, including after undoing the Torelli twist. A genuine pair cannot give zero or order two: a linear equivalence between distinct effective degree-two divisors would give a pencil of degree at most two on a smooth plane quartic. The same fact gives distinct Kummer points for different genuine pairs. Indeed an equality of differences up to sign gives such an equivalence after ordering, unless the ordered pairs agree. A tangent at a fixed smooth point is unique.

Let $h$ count the hyperflexes and $t$ the genuine bitangents with torsion difference. The canonical series has total ramification weight $3(4+2\cdot2)=24$ by the Plücker formula. Each hyperflex contributes two, hence $h\le12$. Outside (1) this already proves the bound $28-h\ge16$.

In general a torsion difference gives $4P\sim4Q$, so $8P\sim8Q\sim2K_C$ by the bitangent identity. In the complete series $|2K_C|$ of dimension five and degree eight, each such point has weight at least $8-5=3$. A hyperflex has weight at least five: the canonical vanishing sequence $0,1,4$ gives six products of distinct orders $0,1,2,4,5,8$, already a basis. All these points are distinct. The total ramification formula gives
$$
                    6t+5h\le6(8+5\cdot2)=108 .
$$
Consequently $28-h-t\ge10-h/6\ge8$. The nontorsion pairs are Galois invariant as a set. In both orbit lists of the bitangent theorem all lengths except the unique singleton are multiples of three. Thus the count is zero or one modulo three, excluding eight and proving the stated nine. The assertion for the rational line follows from the rational torsion exclusion in §1.

These Kummer points need not lift over the same quadratic extension. Nor does the count compare points under identifications between different polarizations.
