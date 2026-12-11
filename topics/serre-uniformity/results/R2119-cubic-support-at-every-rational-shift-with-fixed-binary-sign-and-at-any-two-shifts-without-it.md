# Cubic support at every rational shift with fixed binary sign and at any two shifts without it

Let $q$ denote rational primes. For $x\in\mathbf Q^\times$ define
$$
                 R_j(x)=\prod_{j\nmid v_qx}q,\qquad j=2,3 .
$$
For any distinct fixed rationals $a,b$ and integer $z\ne a,b$ put $H=\log(2+|z|)$. We have both effective bounds
$$
 \begin{split}
       R_3(z-a)\sqrt{R_2(z-b)}&\gg_{a,b}\frac{H}{\log^3(2+H)},\\
       R_3(z-a)R_3(z-b)&\gg_{a,b}\frac{H}{\log^3(2+H)}.                \tag{1}
 \end{split}
$$
More generally every fixed polynomial $P\in\mathbf Q[X]$ of degree two with distinct roots satisfies
$$
                    R_3(P(z))\gg_P\frac{H}{\log^3(2+H)}               \tag{2}
$$
whenever $P(z)\ne0$. All three statements permit removal of any fixed finite set of rational primes, with the constants allowed to depend on that set.

Apply these statements to $z=J$, the integral invariant of an original non-CM curve over $\mathbf Q$ with a nonsplit-normalizer prime $p>37$. In each bound one may replace $H/\log^3(2+H)$ by $p/\log^3p$, and by $p^2/\log^3p$ for rotation field $\mathbf Q(\sqrt{-3})$. In particular, **at fixed sign character of $E[2]$**, for each fixed rational $a\ne1728$ we obtain
$$
        \prod_{\substack{q\notin S\\v_q(J-a)>0\\3\nmid v_q(J-a)}}q
                  \gg_{a,S,\mathrm{sign}} \frac{p}{\log^3 p},         \tag{3}
$$
with $p$ again replaced in the numerator by $p^2$ for that rotation field. Here $S$ is any fixed finite set and $J\ne a$. This includes every rational CM target other than $1728$ simultaneously. One can remove $p$ in the latter setting with a loss of at most one factor $p$.

Without fixing either field, for a finite list of distinct rational targets at most one of their individual products on the left of (3) can fall below $c\sqrt p/\log^{3/2}p$, with an effective positive $c$ depending on the list and $S$. With the stated rotation field the threshold is $cp/\log^{3/2}p$. For these assertions take $p$ large enough to exclude equality of $J$ with any target in the list. All counted primes outside a further fixed finite set belong to just one target.

## 1. A cubic with two small roots

Let $N$ vary over rational numbers of denominator dividing a fixed positive integer $B$. We shall prove
$$
   \log(2+|N|)\ll_B X\log^3(3X),\qquad X=R_3(N)\sqrt{R_2(4N+27)},    \tag{4}
$$
for $N(4N+27)\ne0$. Consider
$$
            g(Z)=(Z-1)^3-N Z^2,\qquad
            \operatorname{disc}g=-N^2(4N+27).
$$
For $|N|$ sufficiently large in terms of $B$ this is irreducible, since a rational root would have numerator and denominator dividing $B$ by applying the rational root test to $B g$, and such a root determines $N$. A root $u$ lies in a cubic field $F$ and is a unit outside primes over $B$, by the monic equation with constant term $-1$.

The field discriminant satisfies
$$
                       \sqrt{|\operatorname{disc} F|}\ll_B X.       \tag{5}
$$
Indeed fix $q\nmid 6B$. For $v_qN>0$ each root reduces to one. If $v_qN=3r$, putting $Z=1+q^rT$ and dividing by $q^{3r}$ gives a monic equation with separable reduction $T^3-N/q^{3r}$. If $3\nmid v_qN$, the valuation of $Z-1$ is $v_qN/3$, giving total tame ramification and discriminant exponent two. At $q\mid(4N+27)$ the reduction has a double root and a distinct simple root, as one sees from $4g(Z)\equiv (Z+2)^2(4Z-1)$. After splitting off the simple root, the remaining quadratic factor has discriminant of valuation $v_q(4N+27)$ because the resultant is a unit. Thus the field discriminant exponent is one for odd valuation and zero for even valuation. At every other $q\nmid 6B$ the discriminant is a unit. The primes over $6B$ have bounded discriminant exponents in degree three by the local different bound, proving (5).

Write $H_N=\log(2+|N|)$. Every conjugate of $u$ has logarithmic height $O_B(H_N)$ by the integral polynomial $Bg$. Choose embeddings $\sigma_2,\sigma_3$ corresponding to the two small roots. With $w^2=-1/N$ put $Z=wT$. The new equation is $(wT-1)^3+T^2=0$, with two simple roots $\pm1$ at $w=0$. Consequently
$$
        \eta=\sigma_2(u)/\sigma_3(u),\qquad
                  0<|1+\eta|\ll |N|^{-1/2}.                      \tag{6}
$$
For the strict inequality, opposite roots would force the third root to be $3+N$ by their sum, their product to be $3$ by the pairwise sum, and the total product to be $1$. This is impossible for $|N|$ large. Also $\eta$ cannot be torsion then, since the degree of the normal closure is at most six and the roots of unity of degree at most six other than $-1$ stay a fixed positive distance from $-1$.

## 2. Handling the fixed possible denominators

Use the log lattice of units of $F$ outside the primes in $\mathcal S=\{\mathfrak q:\mathfrak q\mid B\}$. The coordinates at infinity are $\log|\sigma x|$, doubled for a complex pair, and those at $\mathcal S$ are $-v_{\mathfrak q}(x)\log\operatorname{Norm}\mathfrak q$. They sum to zero, and on this multiplicative group the sum of absolute coordinate values is $6h(x)$ for absolute logarithmic height $h$. The lattice has rank $r+|\mathcal S|$, where $r$ is the ordinary unit rank, and kernel the roots of unity.

Write $R_F,h_F$ for the ordinary regulator and class number. Delete one archimedean row of the lattice. Its covolume in the remaining coordinates is
$$
 R_F\, I_{\mathcal S}\prod_{\mathfrak q\in\mathcal S}
                       \log\operatorname{Norm}\mathfrak q,
$$
where $I_{\mathcal S}$ is the size of the subgroup of the ordinary ideal class group generated by $\mathcal S$. In fact the image of the finite valuations is exactly the kernel of the map from the free group on $\mathcal S$ to the ideal class group, and the remaining kernel of the valuation map consists of ordinary units. Taking lifts of a basis of the finite image lattice gives the formula by block determinants. Deleting one row changes Euclidean covolume only by a factor bounded in terms of $B$. The full covolume is therefore
$$
           \ll_B h_F R_F\ll_B X\log^2(3X),
$$
by (5) and the [effective cubic class number and regulator estimate, §3](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md). One can retain the divisor $h_F/I_{\mathcal S}$ in this last upper bound.

Take independent vectors at the successive minima and multiplicative lifts $\beta_i$. The shortest nonzero vector is bounded below absolutely by the positive height gap in degree at most three. Minkowski's second theorem and Hadamard give an index $d\ll_B1$ and
$$
       \prod_i\max(1,h(\beta_i))\ll_B X\log^2(3X).
$$
By Cramer's rule express the log vector of $u^d$ with integral coefficients $b_i\ll_B H_N$ in these vectors, exactly as in [§2 of the same estimate](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md). Squaring removes the possible sign and gives
$$
             \eta^{2d}=\prod_i
               \left(\frac{\sigma_2\beta_i}{\sigma_3\beta_i}\right)^{2b_i}.
$$
This is different from one. The degree is at most six, and the number of factors is bounded in terms of $B$. Apply the [Baker–Wüstholz bound](https://doi.org/10.1515/crll.1993.442.19) in that same §2 to principal complex logarithms of the ratios, allowing one extra multiple of $\log(-1)$ of size $O_B(1+H_N)$ to obtain the logarithm near zero. Each ratio has height at most $2h(\beta_i)$. By (6) and $d\ll_B1$,
$$
       H_N\ll_B 1-\log|1-\eta^{2d}|
                       \ll_B X\log^2(3X)\log(2+H_N).
$$
First using $\log(2+H_N)\ll\sqrt{H_N}$ gives $\log(2+H_N)\ll_B\log(3X)$. Substitution proves (4).

## 3. The two choices of parameter and the original levels

For the first part of (1) use
$$
                  N=\frac{27(z-a)}{4(a-b)},\qquad
                4N+27=\frac{27(z-b)}{a-b}.
$$
For (2) write $P(z)=A((z-u_0)^2-d)$ with $A,d\ne0$ rational, and take
$$
                  N=\frac{27P(z)}{4Ad},\qquad
                4N+27=\frac{27(z-u_0)^2}{d}.
$$
The special value $z=u_0$ is bounded and can be treated separately. In the second choice $R_2(4N+27)$ is bounded. Both choices have bounded denominator and $\log(2+|N|)\asymp H$ with constants allowed to depend on the fixed data. Multiplication by fixed rational numbers affects support products only by bounded factors. If $X\ge H$ the desired lower bound follows directly, while if $X<H$ it follows from (4) with $\log(3X)\ll\log(2+H)$. Taking $P(z)=(z-a)(z-b)$ in (2) proves the second part of (1).

For integral $J$ we have $H\asymp1+h(J)$. Apply [R1838, (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) at a single prime, and [R2061, Part A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) for the indicated rotation field. They give $p\ll H$ and $p^2\ll H$, respectively. The function $H/\log^3(2+H)$ is eventually increasing. Finally the binary sign field is $\mathbf Q(\sqrt{J-1728})$ by $J-1728=c_6^2/\Delta$, so fixing it fixes $R_2(J-1728)$. Use $b=1728$ in the first bound to obtain (3). The last assertion about the list follows by applying the second bound to every pair and removing the primes of all numerators and denominators of nonzero target differences and all target denominators.
