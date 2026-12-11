# All simultaneous quadratic lifts from the Sylow two quotient still have one rational cusp orbit

**Theorem (proved).** Take $p>37$, $p\equiv1\bmod4$, $s=(p-1)/2=Nm$ with $N$ a power of two and $m$ odd, $F=\mathbf Q(\zeta_p)^+$, and $T\subset F$ of degree $N$. Write $X=X_{\rm ns}^+(p)$. Let $P$ be an actual noncuspidal rational point, and use the adjacent signed ratio $R$ of [signed descent](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md), indexed by a primitive root $a$. On $X_F$ put
$$
       f_i=\frac{\sigma_a^i N_{F/T}R}{(\sigma_a^i N_{F/T}R)(P)}
                                         \qquad(i\bmod N).
$$
Consider the connected extension adjoining **all** $\sqrt{f_i}$, choosing the lifts with value one at $P$. It descends to $\mathbf Q$ with that lift rational. Its geometric degree and its number of rational Galois orbits above the cusps are respectively
$$
      \boxed{\quad
       \begin{cases}
          2 & N=2,\\
          2^{N-2} & N\ge4 ,
       \end{cases}
       \qquad\qquad 1 .\quad}                                            \tag{1}
$$
In particular a subcover obtained from any stable collection of these square roots and retaining a rational lift cannot create two rational cusp orbits. This identifies a limitation of Runge's method even for simultaneous lifting and arbitrary pole multiplicities of the point used for normalization. The theorem only deals with the indicated two-power quotient of the label group.

## 1. The cusp coefficients

Index the conjugates of $R$ by $j\bmod s$ and write $\sigma=\sigma_a$. At any fixed geometric cusp choose the Tate frame with variable $w=Q^{1/p}$, where $Q$ is the usual Tate parameter. The cusp has field $F$, and one can take this parameter over $F$ up to multiplying by a $p$-th root of unity. Indeed in the cyclotomic field the full-level cusp expansion uses this parameter and the width on $X$ is still $p$. The series $Q$ is rational in the completed field as a series in $1/j$ (here $j$ denotes the modular invariant). Complex conjugation on the coefficient field over $F$ thus acts on $w$ by a $p$-th root, and adjustment by another such root makes it fixed as $p$ is odd.

The colors at the distinguished line $x=0$ in that frame are $[4h y^2]$, $h\ne0$. Shift the indices by a common translation so the active colors are precisely the even indices, and call the two opposite pairs at index zero $\{\pm y\},\{\pm i_0 y\}$ in the half coordinates, with $i_0^2=-1$ modulo $p$. Define
$$
                 Z=(\zeta^y-\zeta^{-y})
                         (\zeta^{i_0y}-\zeta^{-i_0y})\in F,\qquad
                                \zeta=\zeta_p .
$$
Then $Z$ has valuation one at the unique prime of $F$ over $p$, and
$$
                             \sigma^{s/2}Z=-Z .                          \tag{2}
$$
The latter follows because multiplication by $a^{s/2}=\pm i_0$ interchanges the two pairs and reverses the sign on one of them.

Up to separate rational signs the leading coefficients of the adjacent ratios are
$$
 \begin{array}{c|cc}
        j &2b-1 & 2b \\ \hline
       {\rm leading}(\sigma^j R) & \sigma^b Z &(\sigma^b Z)^{-1}.
 \end{array}                                                            \tag{3}
$$
In this display the indexing incorporates the common shift. Indeed take the $p$-th powers $Y_j$ of signed descent. The even lifts in the half product give $\zeta^y-\zeta^{-y}$ up to sign for a pair on the distinguished line. The other vectors give leading phases of modulus one whose $p$-th powers are signs times $p$-th roots of unity. The coefficients of the products $Y_j$ are in $F$ in the adjusted parameter. The phase left after division by the indicated real $p$-th powers must therefore be a sign. Taking odd $p$-th roots in the real field gives (3). Replacing $y$ by $a^b y$ transports the distinguished pairs as required.

## 2. Detecting every combination except the last two dimensions

For exponents $c_j\in\mathbf F_2$ periodic modulo $N$ consider the product of individual adjacent ratios with these exponents, normalized by its value at $P$. This is precisely a product of the $f_i$. Use
$$
                 C(z)=\sum_{j=0}^{s-1}c_jz^j
                           \quad\bmod(1+z^s),\qquad
                 r_0=\operatorname{ord}_{z=1} C
$$
with order truncated at $N$. Translation of labels does not change this order. For a nonzero periodic vector $r_0<N$ since $C$ is its length-$N$ polynomial multiplied by $\sum_{j=0}^{m-1}z^{jN}$, a unit at one.

The signature polynomial of the normalizing value has order exactly $r_0$ at one. In fact the signature of $R(P)$ has odd weight by norm $-1$, and the polynomial of the product is a translate of its product with $C(z^{-1})$ in the group ring. This uses all embeddings of $F$.

For $N\ge4$ let $S(z)$ be the signature polynomial of $Z$. By (2),
$$
              (1+z^{s/2})S(z)=1+\cdots+z^{s-1}\pmod{1+z^s},
                     \qquad \operatorname{ord}_1 S=N/2-1 .
$$
By (3) the signature of the unnormalized leading coefficient is the product of $S$ with $D(z^{-1})$ up to a constant signature, where
$$
                         D(z)=\sum_{b=0}^{s/2-1}(c_{2b-1}+c_{2b})z^b .
$$
We have $\operatorname{ord}_1 D\ge\lceil r_0/2\rceil$. Indeed modulo $1+z^s$,
$$
           D(z^2)=C(z)+(1+z)\!\!\sum_{j\ {\rm odd}}c_j z^j
                 =C(z)+(1+z)z C'(z).
$$
If $r_0$ is odd the leading terms on the right cancel, and otherwise the order is at least $r_0$. This proves the inequality by doubling orders. A constant signature has order at least $N-1$. Hence for $r_0\le N-3$ the unnormalized leading signature has order at least
$$
                 \min\{N-1,\ N/2-1+\lceil r_0/2\rceil\}>r_0 .
$$
The leading coefficient **after normalization** thus has a negative embedding, so cannot be a square in $F$. This applies at every cusp and proves nonsquareness in each completed cusp field, whether or not the order there is even.

When $N=2$ the only order to test here is $r_0=0$. Then the number of selected factors is odd. By (3) their leading coefficient has odd valuation at $p$, whereas the normalizing value is a unit there by signed descent. The same local conclusion follows.

## 3. The entire kernel

For $N=2$ the all-ones vector gives the normalized norm, identically one. For $N\ge4$ the vectors with $r_0\ge N-2$ are spanned by the indicators of the even and odd indices: modulo $1+z^N$ their polynomials are $(1+z)^{N-2}$ and $z(1+z)^{N-2}$. It suffices to check the even indicator, since the product of all factors is one after normalization.

The even product before normalization equals, up to a constant and inversion, the line product of [the odd index theorem](R2119-the-large-odd-pell-index-on-the-original-curve-at-every-prime-one-modulo-four.md). This follows by raising to $24p$ and matching every opposite pair as in §2 of [the two-isogeny calculation](R2119-an-exact-two-isogeny-calibration-and-logarithmic-dyadic-contact-with-both-ordinary-cm-points.md); the matching itself only uses $p\equiv1\bmod4$. For $N\ge4$ that line product is a **geometric square on $X$**. Here are details verifying descent of its square root.

Let $H_+$ be the product of the Siegel functions over one vector from each opposite pair whose norm is square, with the even line lifts of the line product. There are $(p^2-1)/4$ factors, divisible by twelve since $p\equiv1\bmod8$. The quadratic sums vanish modulo $p$ on every line. Thus it is a full-level function by the same Siegel criterion as for the line product, and the common transformation multiplier cancels. Under a change of lifts along each line the residual phases cancel by the sum of squares, so its sign under a stabilizer is the signed permutation on the pairs. Equivalently one can test this sign on $H_+^p$ using even lifts: the $p$-th power kills all lift phases and $H_+$ itself is mapped up to sign by the line formulas. The norm-one Cartan generator has $(p-1)/2$ cycles of pairs, each with one total negation. The combined sign is positive. A determinant-one outer element squares to $-I$, so it acts in $(p^2-1)/8$ transpositions of pairs, each of total sign negative. This number too is even. These elements preserve the square-norm half since $-1$ is square. Hence $H_+$ descends geometrically to $X$. The product over *all* pairs is constant: its cusp orders vanish by the line orders in §2 of [the oriented norm calculation](R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md) and it has no other divisor. Therefore the line ratio is a constant times $H_+^2$.

A geometric square among the normalized products is a square over $F(X)$: the two square roots have values $\pm1$ at $P$, and the one taking value one is Galois-fixed over $F$. This also proves that the local tests in §2 detect geometric independence, and completes the kernel calculation.

## 4. The orbit count

The resulting multiquadratic extension of $F(X)$ has the indicated geometric degree by the kernel calculation. The Galois action on the constants permutes the $f_i$ cyclically. Lifting it by permuting square roots with value one in the chosen local branch at $P$ preserves all relations by uniqueness of the normalized roots. This gives the descent to $\mathbf Q$ with the prescribed rational lift.

At each cusp over $F$ the rank of the square classes in the completed local field equals the global rank, by §§2–3. Thus the local degree is the entire degree, and there is just one closed point above that cusp over $F$, allowing both ramification and residue extension. Since the cusps of $X$ have field $F$ and are conjugate over $\mathbf Q$, their inverse image is a single rational orbit. The same holds after taking a quotient cover. Other choices of rational lift, when available, give the same conclusion by normalizing at that lift.

This rules out the extra cusp orbit on this family of covers. It leaves other components of the full label group and covers involving other divisors.
