# The actual mixed quotient has no geometric elliptic factor of CM type Q(i)

Let $K=\mathbf Q(i)$ and retain the exact polynomials $A,B,C$ of [R148](R148-the-fixed-mixed-curve-of-the-original-angular-section.md), with $C=\overline B$. Thus
$$
 D:\quad F(X,Y)=A(Y)C(X)-A(X)B(Y)=0
$$
is the smooth geometrically integral curve of bidegree $(34,34)$ and genus $g=1089$ in the original mixed theta section. Write $E:y^2=x^3-x$.

**Theorem.** One has
$$
 \operatorname{Hom}_{\overline K}(E,\operatorname{Jac}D)=0. \tag{1}
$$
In fact, at the place $73,\ i\mapsto27$, both varieties have good reduction and
$$
 \operatorname{Hom}_{\overline{\mathbf F}_{73}}
       (E_{73},\operatorname{Jac}D_{73})=0. \tag{2}
$$
Since every congruent-number twist of $E$ is geometrically isomorphic to $E$, (1) excludes all such geometric factors of this particular Jacobian. The result concerns the proper $\mu_4^2$ invariant quotient of R148. It makes no assertion about the other character components of the normalized lift or the original relative, marked, framed angular functional.

## 1. The good fibre and its complete Hasse–Witt matrix

All computations below are reproduced from the exact Gaussian integer coefficients by [the certificate](../scripts/r148-original-mixed-cm-factor.mjs). It reads the coefficient construction in [R136](../scripts/r136-isogeny-pencil.mjs); no precomputed matrix, characteristic polynomial or eigenvalues are supplied to it.

Work over $\mathbf F_{73}$ with $i=27$. The leading coefficients of $A,B,C$ are $41,24,27$, all nonzero. For $h=B,C$ put
$$
 W_h=\operatorname{monic}(A'h-Ah'),\qquad
 D_h(T)=\operatorname{Res}_X(W_h(X),A(X)-Th(X)).
$$
The script checks $\gcd(A,h)=\gcd(h,h')=1$, $\deg W_h=\deg D_h=66$ and
$$
 \gcd(D_B,D_C)=1.
$$
As additional reproducible coefficients,
$$
 (D_B(0),\operatorname{lc}D_B,D_C(0),\operatorname{lc}D_C)
       =(12,63,53,32).
$$
The degree of $W_h$ shows that infinity in the source is unramified, and the simple poles of $A/h$ show that infinity in the target is unramified. Thus these two resultants include every branch value, and their coprimality proves branch disjointness. The two degree34 maps extend to finite maps of the projective lines over the local integer ring: their leading coefficients and resultants are units. Their fibre product is smooth in the special fibre, since at any point at least one of the two maps is unramified. The same disjointness argument for their geometric normal closures as in R148 proves geometric connectedness. The displayed projective equation therefore gives a smooth proper model of $D$ at this place.

The exact sequence of the divisor of bidegree $(34,34)$ gives
$$
 H^1(D,\mathcal O_D)
 \simeq H^2(\mathbf P^1\times\mathbf P^1,\mathcal O(-34,-34)).
$$
Use the Čech classes $X^{-u}Y^{-v}$, $1\le u,v\le33$, on the right. Frobenius first raises a representative to the 73rd power and then multiplies by $F^{72}$ in this description. Hence its matrix, or its transpose according to the row convention, is
$$
 W_{(i,j),(u,v)}
   =[X^{73i-u}Y^{73j-v}]F(X,Y)^{72}. \tag{3}
$$
Transposition does not affect any characteristic polynomial or determinant used here. The important simplification is the exact equality
$$
 F^{72}=\sum_{k=0}^{72}
   A(X)^kC(X)^{72-k}A(Y)^{72-k}B(Y)^k
       \quad\text{in }\mathbf F_{73}[X,Y], \tag{4}
$$
because $\binom{72}{k}(-1)^k=1$ in this field. Formula (4), followed by (3), constructs all $1089^2$ entries.

The independent point count by the two projective fibre distributions and the matrix trace give
$$
 \#D(\mathbf F_{73})=92,\qquad \operatorname{tr}W=55
    \equiv1+73-92\pmod{73}. \tag{5}
$$
A direct count of $E(\mathbf F_{73})$ gives $a_E=-6$. Thus $E$ is ordinary; its two Frobenius roots are $-3\pm8i$. For the chosen embedding, $\alpha=-3+8i$ is the unit root and reduces to $67=-6$.

The certificate constructs the entire polynomial $\det(TI-W)$ by similarity transformations to upper Hessenberg form and the characteristic-polynomial recurrence for its principal blocks. Four separate Gaussian-elimination computations also give
$$
 \begin{array}{c|rrrr}
 s&67&57&6&16\\ \hline
 \det(W-sI)&30&62&6&60 .
 \end{array} \tag{6}
$$
These are the values at $a_E$ times the four fourth roots of unity. The independently formed polynomial is evaluated at the same four values with the correct sign $(-1)^{1089}$.

We use the Hasse–Witt congruence in its characteristic-polynomial form:
$$
 \chi_{\operatorname{Jac}D_{73}}(T)
       \equiv T^g\det(TI-W)\pmod{73}. \tag{7}
$$
Here $W$ is Frobenius on $H^1(\mathcal O)$, rather than an iterated semilinear matrix over a larger field. The conventions and this precise formula are given in Achter–Howe, *Hasse–Witt and Cartier–Manin matrices: A warning and a request*, §2.5 ([author's text](https://www.math.colostate.edu/~achter/math/hwcm0618.pdf)), citing [Manin, Theorem 1](https://www.mathnet.ru/eng/im3370).

## 2. Why an elliptic factor gives roots of bounded cyclotomic degree

Set
$$
 V=\operatorname{Hom}^0_{\overline{\mathbf F}_{73}}
       (E_{73},\operatorname{Jac}D_{73}),\qquad
 m=\dim_K V\le1089.
$$
For this ordinary elliptic curve its geometric endomorphism algebra is exactly $K$, and all its endomorphisms are defined over $\mathbf F_{73}$. Indeed $i=27$ already defines the automorphism of order four, and the ordinary endomorphism algebra is the quadratic field generated by $-3+8i$. Consequently arithmetic Frobenius acts $K$-linearly on $V$. A finite basis of geometric homomorphisms is defined over some finite extension, so this action has finite order.

Let its eigenvalues be roots of unity $\zeta_1,\ldots,\zeta_m$, counted with multiplicity. The evaluation map from the $E$-isotypic summand, after passing to an isogeny decomposition or an auxiliary-adic Tate module, shows that
$$
 \alpha\zeta_1,\ldots,\alpha\zeta_m
$$
are among the Frobenius roots of $\operatorname{Jac}D_{73}$. Since $\alpha$ is a unit at the chosen place above73, their reductions must occur in the nonzero-root part of (7), with these multiplicities. Hence all $\overline\zeta_j$ are roots, with multiplicity, of the monic degree1089 polynomial
$$
 H(T)=\operatorname{monic}\det(a_E T I-W)\in\mathbf F_{73}[T]. \tag{8}
$$

If $\overline\zeta_j$ has order $n$, then $73\nmid n$. The order of $\zeta_j$ has prime-to-73 part $n$, so a characteristic-zero primitive $n$th root belongs to $K(\zeta_j)$. Since $\zeta_j$ is an eigenvalue of an $m$-dimensional $K$-matrix,
$$
 [K(\mu_n):K]\le [K(\zeta_j):K]\le m. \tag{9}
$$
The left side is $\varphi(n)/2$ when $4\mid n$ and is $\varphi(n)$ otherwise. This is exactly the cyclotomic degree bound used in the computation, including possible 73-power orders before reduction.

For an available upper bound $b\ge m$, all possible $n$ can be enumerated finitely. Indeed
$$
 \frac{\varphi(n)^2}{n}
    =\prod_{\ell^a\parallel n}\ell^{a-2}(\ell-1)^2
       \ge\frac12,
$$
because the factor for an odd prime is at least one and only the prime2 can give the factor $1/2$. Thus (9) implies $n\le8b^2$.

## 3. The two exact multiplicity bounds

For a given $b$, enumerate $n\le8b^2$ satisfying $73\nmid n$ and
$$
 \varphi(n)\le
 \begin{cases}
 2b,&4\mid n,\\
 b,&4\nmid n.
 \end{cases}
$$
Keep only orders maximal under divisibility. This does not remove any possible root, since roots of $T^n-1$ are contained in those of $T^N-1$ whenever $n\mid N$. Compute
$$
 G_b=\gcd\left(H,\prod_{n\text{ maximal}}(T^n-1)\right).
$$
The product is computed modulo $H$, using successive multiplication by $T$ and ordinary polynomial division, so this is an exact finite-field calculation.

It is essential to count the multiplicity in $H$, not just the degree of $G_b$. Starting with $R=H$ and $G=G_b$, repeatedly divide $R$ by $G$ and replace $G$ by $\gcd(R,G)$ until $G=1$. The sum of the degrees removed is exactly the total multiplicity in $H$ of the roots allowed by the order list: each such root persists in the gcd until its entire multiplicity has been removed.

The certificate returns:
$$
 \begin{array}{c|r|r|l|r}
 b&\text{largest retained order}&\text{number of orders}
   &G_b\text{ (coefficients ascending)}&\text{total multiplicity}\\ \hline
 1089&9660&701&(38,22,45,71,1)&4\\
 4&24&3&(1)&0 .
 \end{array} \tag{10}
$$
The three maximal orders in the second row are $16,20,24$. Thus first $m\le4$, and then $m=0$. This proves (2). Specialization of homomorphisms at good reduction is injective, and so (1) follows.

## 4. Consequences and exact limits

For every fixed positive integer $f$, the Frobenius polynomials of $E_{73}$ and $\operatorname{Jac}D_{73}$ after extension to $\mathbf F_{73^f}$ have no common root. Otherwise semisimplicity and the finite-field Tate theorem would give a geometric $E$ factor, contrary to (2). Thus their integer resultant is nonzero. For any fixed integer $d$, taking the product of these resultants for $1\le f\le d$ excludes common residual spectra for every rational prime outside the finite set dividing that product. The bound $d$ is fixed before this assertion; it is not a uniform statement over all extension degrees.

The original angular coefficient of order $Q-1$ in R148 includes the full theta frame and moving marked data. It is not identified with a proper Frobenius eigenvector by this proof. In particular, neither (1), (2), nor the bounded-degree spectral consequence proves a nonzero compatible scalar $c_p$.

## Verification record

The author supplied the exact coefficient construction and complete proof; the root executed the full JavaScript certificate in an independent V8 run, obtaining (5), (6), and both rows of (10) exactly. The designated global reviewer independently constructed the matrix and checked the characteristic-polynomial and multiplicity arguments, including the finite-field strengthening. The root run took 177.479 seconds. Arithmetic uses integer residues throughout: the accumulated typed-array entries and polynomial convolutions remain within signed32-bit range, and the largest temporary similarity-transformation sums remain below $2^{53}$. No floating-point approximation to an eigenvalue or complex period enters the certificate.
