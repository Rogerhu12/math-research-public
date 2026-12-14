# R3454 — The old additive components of the actual moving CM product cancel every pairwise pole in a full determinant quotient

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-old-additive-components-of-the-actual-moving-cm-product-cancel-every-pairwise-pole-in-a-full-determinant-quotient.md)。以下保留全部证明正文。

# The old additive components of the actual moving CM product cancel every pairwise pole in a full determinant quotient

Use the two fixed rank-zero elliptic functions $A=G_{5625}^{[90]}$ and $B=G_{32400}^{[90]}$, the rank-two function $G=G_{225}^{[90]}$, and $H=E[90]$ on the common CM lattice. Fix the invariant differential and take residues of functions against this differential. All elliptic functions and old torsion points below live over one fixed number field after the Néron normalization. The [moving projection](../notes/2026-12-14-a-moving-addition-formula-for-the-two-rank-zero-cm-sources-and-the-complete-differential-product-module-of-the-original-rank-two-function.md) identifies the surviving simple pole part of $A(z+X)B(z+Y)$ with $K(X-Y)G(z+Y)$. This note projects only the difference $X-Y$ by old torsion translations. Translating the elliptic variable back by $-Y$ keeps the original prime-conductor reading of $G$. The [transverse unit graph](../notes/2026-12-14-one-transverse-cm-unit-graph-of-the-two-rank-zero-functions-gives-the-entire-original-prime-conductor-modular-symbol.md) gives a full-table realization of that original reading.

For an additive character $\xi$ of $H$, write
$$
 K_\xi(D)=|H|^{-1}\sum_{T\in H}\xi(T)^{-1}K(D+T),\qquad
 r_\xi=\operatorname{res}_{D=0}K_\xi(D).
$$
Call $\xi$ primitive when its parameter in the CM dual of $\mathcal O/(90)$ is a unit. Then $r_\xi\ne0$ precisely for the primitive characters. Every imprimitive projection, including the trivial one, vanishes identically. Put $k_\xi=K_\xi/r_\xi$ for the primitive characters. Given two such characters and arbitrary points $X_i,Y_j$, let $S=\sum_{i=1}^m(X_i-Y_i)$. The exact rational function identity is
$$
 \frac{\det(k_\xi(X_i-Y_j))}{\det(k_\eta(X_i-Y_j))}
                      =\frac{k_\xi(S)}{k_\eta(S)}.                    \tag{1}
$$
In particular the entire dependence of the projective vector of these determinants is on the one point $S$. If $S=T\in H$, all its coordinates relative to the $\eta$ coordinate are $(\xi/\eta)(T)$. At $S=0$ the quotient is one. On these fibers the determinants themselves are nonzero whenever different rows are distinct modulo $H$, different columns are distinct modulo $H$, and no row equals a column modulo $H$.

## The exact Fourier support of the moving pole

By the actual residue computation of the moving projection, the residue function of $K$ on $H$, in Chinese remainder coordinates at $45$ and $2$, is a fixed nonzero constant times
$$
              (y_0,y_2)\longmapsto \rho(y_0)
                                      (4\mathbf1_{y_2=0}-1).          \tag{2}
$$
Here $\rho$ is the primitive multiplicative residue weight for the rank-zero curve $E_{810000}$, extended by zero at nonunits of $\mathcal O/(45)$. The change between the $45$-coordinate and its old label at level $90$ multiplies the fixed constant by a root of unity. The additive transform of the second factor is zero at the trivial character of $\mathbb F_4$ and four at each other character. For a primitive local multiplicative weight on a finite quotient of a DVR, its additive transform at a nonprimitive additive character is zero. Indeed one can multiply the variable by a unit preserving its additive character but moving the multiplicative weight. At every primitive additive character the transform is a character multiple of the same Gauss sum. This sum is nonzero by Fourier inversion since the weight is nonzero and all remaining coefficients vanished. The argument includes the finite-field factor at five with its nontrivial multiplicative weight. Applying it to all the factors at $45$ proves the assertion on $r_\xi$.

The only possible poles of every $K_\xi$ lie above $H$, and they are simple. Its value after translating by $T$ is $\xi(T)K_\xi$. Thus its residue there is $\xi(T)r_\xi$. If these residues all vanish the function is constant, which kills every nontrivial character. For the trivial character take the actual full translation sum in the formula $K(D)\propto 4\rho(2)U(D)-2U(2D)$. The trace of $U(D)$ over $H$ vanishes since it is a sum of translates of the same completed zeta at points of $E[45]\subset H$ with weights summing to zero. The trace of $U(2D)$ vanishes for the same reason, since $[2]H=E[45]$ with constant fiber size. All the scalars used in constructing the surviving functions and in normalizing their residues are units outside a fixed finite set, independent of point markings, conductor and matrix size.

## The one-pole section and the full quotient

Let $E'=E/H$ with quotient isogeny $j$. Pullback-trivial degree-zero line bundles under $j$ are identified, with one consistent choice of sign, with the characters of $H$. The equivariant meromorphic function $k_\xi$ descends to a meromorphic section of the bundle for $\xi$ with one simple pole at the origin of $E'$. There is precisely one such section after normalizing the principal coefficient. Indeed the bundle has degree zero and is nontrivial, so it has no global nonzero holomorphic section. Its twist by the origin has degree one and dimension one. In additive uniformization the lattice of $E'$ is $\Lambda'=\tfrac1{90}\Lambda$, and the coordinate for $j$ can be taken to be the original $z$, locally of derivative one. With the sigma function $\sigma$ of $\Lambda'$ normalized by $\sigma'(0)=1$, each pulled-back section is therefore
$$
 k_\xi(z)=e^{b_\xi z}\,
        \frac{\sigma(z+a_\xi)}
             {\sigma(a_\xi)\sigma(z)}.                               \tag{3}
$$
Here $a_\xi$ represents the nonzero dual point determined by the bundle; the exponential corrects the factor of automorphy to the prescribed character. To see the exponential normalization, compare with the meromorphic function with the same pole and zero on the universal cover given by the sigma quotient. Their ratio has no zeros, and its logarithmic derivative is elliptic and holomorphic, hence constant. The residual constant is one by the residue at zero.

Frobenius' elliptic Cauchy determinant, applied to (3), gives
$$
 \det(k_\xi(x_i-y_j))=
 e^{b_\xi s}\frac{\sigma(s+a_\xi)}{\sigma(a_\xi)}
 \frac{\prod_{i<j}\sigma(x_i-x_j)\sigma(y_j-y_i)}
      {\prod_{i,j}\sigma(x_i-y_j)},\qquad s=\sum_i(x_i-y_i).         \tag{4}
$$
All pair factors use the same $\Lambda'$ for every character. Dividing the two versions proves (1), including the exponential and the residue normalization. The formula is independent of the chosen lifts with the correct translation characters on both sides. One reference with a proof in multiplicative variables is [Rosengren and Schlosser, Corollary 4.7](https://mat.univie.ac.at/~schlosse/pdf/determinants-new.pdf). For $S=T\in H$, taking the ratio at the common simple pole gives $\xi(T)/\eta(T)$. In (4), $s$ is then a period of $\Lambda'$, so $\sigma(s+a_\xi)\ne0$. This also proves the separate nonvanishing assertions under the three indicated separation conditions. For example take two disjoint finite sets of pairs of opposite multiples of a fixed nontorsion point, of equal size and with distinct indices in their union. They have total difference zero and fulfill those conditions in every even size.

Since (1) is the value of one fixed rational function of $S$ on $E$, its absolute logarithmic height is $O(1+\widehat h(S))$ at all finite defined values. This follows by representing the fixed function as a rational map of projective curves and using any fixed symmetric ample height. In particular the common pairwise poles of the individual determinants need incur no height cost in their quotient. The equality of algebraic numbers implies exact cancellation of valuations wherever both determinants specialize to nonzero finite numbers. This includes primes at which separate reduction of those two numbers would give an indeterminate expression.

## The original prime-conductor marking and a rank-one difference

Apply the same character translation only in $X$ in the moving product, and recenter its elliptic argument separately by $-Y$. At every entry the surviving function is $K_\xi(X-Y)G(z)$. Let $H_q$ be the original integrally normalized second Dirichlet coefficient and extend its reading linearly over the field of the markings. After division by $r_\xi$, compare this marked full matrix to the unmarked reference of character $\eta$. Its exact quotient is
$$
   \frac{\det(H_q k_\xi(X_i-Y_j))}{\det(k_\eta(X_i-Y_j))}
                   =H_q^m\,\frac{k_\xi(S)}{k_\eta(S)}.               \tag{5}
$$
Thus at $S\in H$ the quotient of the actual marked and reference determinants has valuation precisely $m v(H_q)$ at every finite place for $H_q\ne0$. If $H_q=0$ the marked matrix is zero. The raw pairwise pole cancellation and this scalar multiplicity both hold before any study-prime reduction.

There is also a two-character identity among the very same moving products, with three primitive old components. Choose $\xi,\eta$ with $\nu=\eta/\xi$ also primitive and set $s=k_\nu$. Such choices exist: at each prime of $90$ choose two unit additive parameters having different nonzero reductions in the residue field, and use Chinese remaindering. Even the smallest residue field here has three elements. Then
$$
   s(x)k_\xi(x-y)-s(y)k_\eta(x-y)=k_\eta(x)k_\xi(-y).               \tag{6}
$$
As a function of $x$, both sides have the character $\eta$. The principal parts at $x=y$ cancel on the left. The remaining pole orbit $x=0\bmod H$ has coefficient $k_\xi(-y)$ at zero. Subtraction of the right side gives an everywhere holomorphic function with a nontrivial character and hence zero. This argument first takes general $y$, then extends meromorphically.

In matrix form let $L_{ij}=s(X_i)k_\xi(X_i-Y_j)$ and $R_{ij}=s(Y_j)k_\eta(X_i-Y_j)$. Equation (6) makes $L-R$ a single outer product. Consequently, with $t$ an indeterminate,
$$
             \det(tL-R)=(t-1)^{m-1}(t\det L-\det R).                 \tag{7}
$$
Indeed each term of the determinant of $(t-1)L+(L-R)$ using two columns of the second summand vanishes. Interpolating the two coefficients, or specializing the constant and leading terms, gives (7). When the terms are defined, (1) evaluates the final determinant ratio as
$$
       \frac{\det L}{\det R}=
        \left(\prod_i\frac{s(X_i)}{s(Y_i)}\right)
                           \frac{k_\xi(S)}{k_\eta(S)}.                 \tag{8}
$$
For instance $t=1+H_q$ leaves an exact factor $H_q^{m-1}$ and the explicitly linear remaining cofactor. This genuine mixed determinant accounts for which part of a large reduction of rank comes from repeated copies of the original second scalar. Equations (5) and (7) supply no cross-prime nonvanishing of that scalar on their own.
