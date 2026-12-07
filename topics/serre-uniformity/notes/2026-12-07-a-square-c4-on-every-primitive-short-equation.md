# A square $c_4$ on every primitive short equation

Let $w,B$ be nonzero integers with $(3w,B)=1$. Every nonsingular non-CM curve
$$
                       E:\quad y^2=x^3-3w^2x+B
$$
and every rational quadratic twist has full mod-$p$ image for each prime $p>37$. Equivalently this holds on the entire positive-square $c_4$ locus among twist classes admitting a primitive integral short model. Indeed $-48A$ is a rational square for integral $A$ exactly when $A=-3w^2$ for an integer $w$. Both original coefficients may have arbitrarily large prime factors, with unrestricted exponents.

The [earlier square-$c_4$ theorem](2026-12-07-the-positive-square-c4-locus-and-the-frey-curve-at-three.md) proves the result for every rational curve if the reduced numerator of $J$ is a signed cube. Here an odd $B$ gives $v_2(J)=8+6v_2(w)$, so its numerator is never a cube. R15 would force a cube numerator if an exceptional prime were $1\bmod3$. The added exclusion is at primes $2\bmod3$ when the numerator fails to be a cube. No perfect-power condition is imposed on either coefficient in the theorem.

## The odd constant term

Assume $p>37$ is exceptional. The [primitive short-model reduction](2026-12-07-primitive-short-equations-with-an-odd-perfect-power-constant-term.md) gives $K=\mathbf Q(\sqrt{-3})$ in the odd case. With $A=3u$ and $u=-w^2$, its actual denominator equation and odd discriminant sign at three give
$$
                (B+2w^3)(B-2w^3)=3^j Z^p,\qquad j=0,2,\quad (Z,6)=1 .
$$
The two factors are odd and coprime. They are also coprime to $w$. Taking their difference, with signs and order chosen at three, gives
$$
                      X^p+3^jY^p=\pm4 w^3,\qquad (X,Y)=(XY,w)=1 .
$$
Bennett–Vatsal–Yazdani Theorem 1.5, with $C=2$ and $\beta=2$, gives $|XY|=1$ since the possible coefficient exception here would require $j=1$. The absolute difference of the two original units times their coefficients is among $0,2,8,10$. It cannot be $4|w|^3$ with $w\ne0$. [BVY, Theorem 1.5](https://doi.org/10.1112/S0010437X04000983)

## Even constant term and the two fixed original Frobenius elements

Write $B=2v$. Now $w$ is odd, $3\nmid v$, and $(w,v)=1$. Put $i=v_2(v^2-w^6)$. The same primitive classification gives
$$
        v^2-w^6=2^i3^jZ^p,\qquad (Z,6wv)=1,\qquad 0\le j\le3.
                                                                    \tag{1}
$$
If $v$ is odd then $v^2-w^6$ is divisible by eight. The classification permits only $i=3$ in this case. If $v$ is even, it permits only $4\mid v$, $i=0$. In both rows the actual Cartan quotient is $K=\mathbf Q(i_{\rm G})$, $i_{\rm G}^2=-1$.

Seven and nineteen are inert in this field, and the original curve has good reduction at both. In fact a bad prime $q\ge5$ would be a true pole by primitivity, whereas $7,19\not\equiv\pm1\bmod p$. The Cartan normalizer forces the trace of the corresponding original Frobenius to vanish modulo $p$, hence over the integers by Hasse. For $q=7$ the Hasse coefficient of $x^{q-1}$ in $(x^3-3w^2x+2v)^{(q-1)/2}$ is $6v$. For $q=19$ it is
$$
                          v(11w^6+7v^2)\pmod {19}.
$$
Indeed the two multinomial indices for the power nine are $(5,3,1)$ and $(6,0,3)$. Since $-11/7=12\bmod19$ is a nonsquare, both vanishings give
$$
                           133\mid v,\qquad (133,wZ)=1.                \tag{2}
$$

For later use, if the signed terms in a BVY equation $Aa^p+D_0b^p=Cc^3$ agree at $q=7$ or $19$, then $D_0b^p\equiv Cc^3/2$. Assume $Cc$ is a unit at $q$. Its true BVY curve $y^2+3Ccxy+C^2D_0b^p y=x^3$ reduces after scaling by $Cc$ to the fixed model
$$
                   H:\quad y^2+3xy+\tfrac12 y=x^3.                   \tag{3}
$$
Exchanging the two power terms or changing both signs along with $c$ has the same effect. The model (3) has $12$ points over each of $\mathbf F_7$ and $\mathbf F_{19}$. In particular its respective traces are $-4,8$. The count follows by summing the quadratic character of $(3x+1/2)^2+4x^3$ and adding the point at infinity.

## The two branches at two

If $i=0$, the odd coprime integers $w^3+v,w^3-v$ sum to $2w^3$. By (1) their product, with its sign, is $-3^j Z^p$. For $j\ne1$, BVY Theorem 1.5 with $C=2,\beta=1$ gives the unit boundary. For $j=1$, give the summand divisible by three the second position in the BVY equation, as in their §2. Its valuation at three is exactly one. The cube coefficient is $2$, so Corollary 3.3 gives the exact residual level $2^2 3^4=324$. Lemma 3.4 applies for $|XY|>1$ with $p>37$, since $p$ divides none of the three coefficients. The four weight-two trivial-character newforms at level $324$ have $a_7=-1,2,-1,2$. But the two summands are both $w^3$ at seven by (2), so their true auxiliary trace is $-4$ by (3), impossible modulo $p$. If both power variables have absolute value one then $2|v|\le1+3^j\le28$, contrary to (2). [BVY, Corollary 3.3 and Lemma 3.4](https://doi.org/10.1112/S0010437X04000983) · [Level 324 newspace, Fourier expansions](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/324/2/a/)

If $i=3$, use the coprime integers $L=(w^3+v)/2$ and $R=(w^3-v)/2$. They sum to $w^3$ and $LR=-2\cdot3^j Z^p$. The even member has valuation exactly one since $Z$ is odd. Give the summand divisible by three the second position when $j>0$. Their BVY equation has $C=1$ and the radical of the coefficients away from three is exactly two, regardless of which term contains it. The exact new level is $18$ or $54$ for $j=0$, $162$ for $j=1$, $54$ for $j=2$, and $2$ for $j=3$. This uses $3\nmid Z$ in every row. At levels $2,18$ there are no weight-two cuspforms. At level $54$ both trivial-character newforms have $a_7=-1$. At level $162$ their four eigenvalues at nineteen are $-4,-1,-1,-4$ in LMFDB label order. These lists differ from the two traces of (3), which apply since both summands are $w^3/2$ at seven and nineteen. There is no congruence at any $p>37$. In the unit boundary $|v|=|L-R|\le1+2\cdot3^j\le55$, again contradicting (2). This completes the proof. [Level 54 newforms](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/54/2/a/) · [Conductor 162 models](https://www.lmfdb.org/EllipticCurve/Q/162/) · [Bugeaud–Mignotte–Siksek, §6, completeness at level 162](https://doi.org/10.4153/CJM-2008-024-9)

The level-$162$ trace list can be checked directly on the four models with coefficient tuples $[1,-1,0,-6,8]$, $[1,-1,0,-1077,13877]$, $[1,-1,1,-9695,-364985]$, $[1,-1,1,-56,-161]$. For a tuple $(a_1,a_2,a_3,a_4,a_6)$ the integer trace is the negative sum over $x\in\mathbf F_q$ of the quadratic character of $(a_1x+a_3)^2+4(x^3+a_2x^2+a_4x+a_6)$. These are fixed good-reduction tests at seven and nineteen.
