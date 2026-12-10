# Two global Kummer functions for the ordinary horizontal coefficient on the original Shimura curve

Use the smooth old marked compact Shimura curve $X$ of discriminant ten, its CM point $x$, and its projected morphism $\phi:X\to C=E_{225}$, translated so $\phi(x)=O$. We work at sufficiently large good ordinary study primes, over the algebraic closure $k$ of the residue field. All finite extensions needed to define the fixed marked data have already been made. The morphism has ramification index seven at $x$. Take the algebraic local parameter $T$ and horizontal coordinate $Z=T+O(T^2)$ of [the horizontal residue formula](2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md), and put $G=\log_C\phi$ for the Néron differential $\omega_C$. That formula reads
$$
 H_p=[Z^p]G\equiv [T^{p-1}]\bigl(G\,d\log Z/dT\bigr)\pmod p.
$$
The coefficient uses only the truncations there, including the coefficient of $T^p$ in the order-seven primitive. We give a model for this value by rational functions on proper curves in characteristic $p$. In particular the denominators in the horizontal period quotient can all be removed in this model.

Write
$$
         L(z)=\sum_{j=1}^{p-1}(-1)^{j+1}(z-1)^j/j\in k[z].
$$
There are explicit Kummer classes $u$ on the first Igusa curve over $X$ and $v$ on $C$. Normalize their representatives as below and set $R=N_{I/X}L(u)$. Write $e=p-1$ for the full degree of the Igusa marking and $\beta\in k^\times$ for the constant $d\log v/\omega_C$. Then
$$
 \bigl(\mathop{\rm Cart}_X(L(v\circ\phi)\,d\log R)_x
                      (\partial/\partial T)\bigr)^p=e\beta H_p.       \tag{1}
$$
The right hand side uses reduction modulo the marked prime. The left hand side is the value of a rational differential on the same fixed curve $X_k$ that carries $\phi$. Only its local value in (1) is claimed independent of the permitted Kummer representatives. The invariant on the right is the original ordinary coefficient.

## The two marked classes

At the generic ordinary point of $X_k$ the quaternionic idempotent gives a one-dimensional, height-two ordinary $p$-divisible group. The prime-to-$p$ polarization gives the dual framing. On the first Igusa cover choose the multiplicative framing and its dual étale generator, so its $p$-torsion has the extension
$$
                  0\longrightarrow\mu_p\longrightarrow\mathcal G[p]
                         \longrightarrow\mathbf Z/p\longrightarrow0.
$$
The fiber of $1$ is a $\mu_p$-torsor. Take its class $u\in k(I)^\times/k(I)^{\times p}$ by fppf Kummer theory, component by component if necessary. The compact $I$ is the normalization of $X$ in the ordinary covering. For any lift $y$ over $x$, choose its full ordinary Tate bases compatibly. Over $k[[T]]$ the completed torsor has class the Serre–Tate parameter $q_y$, normalized to $q_y(x)=1$. Indeed in the Serre–Tate extension for the two framed rank-one Tate modules the lifts of the generator at $p$-torsion are the $p$-th roots of its extension parameter. Reducing this moduli description modulo $p$ gives the same class in $k[[T]]^\times/k[[T]]^{\times p}$. Changes of the full Tate bases above the same first marking change the parameter by an exponent congruent to one modulo $p$. Changing the first marking acts by a nonzero scalar exponent modulo $p$, since the extension is bilinear in the two bases. This argument uses the actual connected and étale factors of the false elliptic curve. [Quaternionic Serre–Tate parameters](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/71870BECD1EC18DCD84377479E26DA67/S0010437X0310070Xa.pdf).

The rational differential $d\log u$ on $I$ is everywhere regular. On the ordinary locus it equals the Kodaira–Spencer image of the product of the two dual framed invariant differentials, with the polarization identifying them up to the fixed unit of the framing. This follows already on completed ordinary disks from $d\log u=d\log q_y$ and the Gauss–Manin formula for Serre–Tate deformation. The identity of rational differentials extends from these disks. On the normalization of $I$, the framed Hodge section $a$ extends across the supersingular points: $a^{p-1}$ is the pullback of the Hasse invariant, as follows from normalization of Verschiebung on the framed invariant differential. Thus the Kodaira–Spencer image of $a^2$, pulled to $I$, has no pole, and this compact curve has no cusps. At an ordinary marked point it is nonzero. See also the [Hasse invariant for false elliptic curves](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5FE60D3EF225EB546911A263372EF23D/S0010437X04000351a.pdf).

It follows that $\operatorname{div}(u)=pD$ and $[D]$ is a nontrivial class in $\operatorname{Pic}^0(I)[p]$ on each component containing these disks. Regularity gives the divisibility at each point by the residue of $d\log u$; triviality of $[D]$ would make $u$ a $p$-th power up to a constant in $k^\times$, and $d\log u$ would be zero. We may choose $u$ to be a unit with value one at every lift over $x$, simultaneously, by multiplying by a $p$-th power. Indeed one can prescribe the requisite valuations and leading terms of a rational function at this finite set by weak approximation, and $k$ is perfect. The local torsor comparison now gives $u=q_y h_y^p$ with $h_y(0)=1$.

For the second Kummer class choose nonzero $P\in C[p]^{\rm et}(k)$. Choose a fixed nonzero prime-to-$p$ torsion point $Q$ of $C$ with $P+Q\ne O$. Take the Miller function $v$ with divisor $p([P+Q]-[Q])$, normalized by $v(O)=1$. The degree is $p$, its logarithmic differential is regular everywhere, and it cannot be a $p$-th power, since $[P+Q]-[Q]$ is not principal. Therefore $d\log v=\beta\omega_C$ for a nonzero constant $\beta$. The two logarithmic differentials on the Igusa curve are linearly independent: $d\log u$ has order zero at $y$, whereas $(\phi\circ\pi)^*d\log v$ has order six there, where $\pi:I\to X$ is the projection. The latter is nonzero since the ramification index seven is prime to $p$.

## Calculation on the original component

Let $z$ be an integral algebraic uniformizer at $O$ of $C$. As a series through degree $p-1$ in $z$, the ordinary elliptic logarithm is integral and
$$
                       L(v(z))=\beta\log_C(z)\pmod{z^p,p}.
$$
Its verification uses $dL(v)\equiv d\log v\bmod z^{p-1}dz$, equality at zero and division only by $1,\ldots,p-1$. Since $z(\phi(T))$ has order seven, the coefficients through degree $p$ in the source use only degrees at most $\lfloor p/7\rfloor$ in $z$. Consequently $L(v\circ\phi)$ is the correct reduction of $\beta G$ through degree $p$, including degree $p$ itself. This order-seven margin avoids any assertion of termwise reduction of an entire elliptic logarithm.

On an ordinary disk the horizontal coordinate is $Z=c\log q_y$ in characteristic zero for a nonzero unit $c$ depending on the framing. This is the [connected CM return and horizontal comparison](2026-12-10-the-serre-tate-hecke-depletion-and-the-integral-mellin-square-of-the-original-ordinary-katz-branch.md). Through degree $p-1$ its reduction is $cL(u)$: replacing $q_y$ by $u=q_y h_y^p$ changes the argument by $O(T^p)$ and the constant is one. Two such series of order one agreeing up to $O(T^p)$ have logarithmic derivatives agreeing up to $O(T^{p-2})dT$ in the range that uses integral coefficients. More precisely the coefficient of degree $p-1$ after multiplication by $G$ of order seven uses only the coefficients of $Z$ through degree $p-6$. Thus the local expression $L(v\circ\phi)\,d\log L(u)$ has the same $T^{p-1}dT$ coefficient at every lift, namely $\beta H_p$. Taking the sum over the $e$ lifts commutes with the base parameter since $I/X$ is étale here. Trace sends $d\log L(u)$ to $d\log R$. Also $L(u)$ has a simple zero at each lift, so $R$ has order $e$ at $x$ and the differential in (1) is regular there. The local Cartier coefficient rule proves (1).

## Degree and pole bounds

The normalized Kummer representative can be chosen with $\deg(u)=O_X(p^3)$ over all components together. The Igusa covering is tame, of degree $p-1$, and its ramification is supported over the Hasse divisor on $X$. The degree of that divisor is $O_X(p)$ since the Hodge line has fixed degree and the weight is $p-1$. Riemann–Hurwitz bounds the sum of the genera of the components by $O_X(p^2)$. For an explicit Riemann–Roch bound on each component of genus $g$, choose an effective divisor $D_0$ of degree $2g+s+1$ away from the $s$ marked lifts. The line bundle $\mathcal O(D_0)\otimes[D]$ has a section giving an effective divisor $D_1$ disjoint from all those lifts by base-point freeness over $k$. Using $D_1-D_0$ as representative gives degree at most $p(2g+s+1)$ before imposing the values one. A rational function with poles of total degree at most $2g+s+1$ away from the lifts can interpolate all required nonzero scalars there, again by Riemann–Roch. Multiplication by its $p$-th power then imposes the claimed normalization with the same order of growth. Taking the field norm pushes divisors forward without an extra degree factor over $k$. Thus $\deg R=O_X(p^4)$.

One can compress the same local Cartier evaluation to polynomial degree $O_X(p)$ in a fixed parameter, while retaining the preceding Kummer formula for its coefficients. Take $T$ to be the fixed rational local parameter at $x$. In $k[[T]]$ write $R=c T^e U$, $U(0)=1$, and put $B(T)$ equal to the truncation of $U^{1/e}$ through degree $p-2$. Here $e$ is a unit. The rational function $S=T B(T)$ has degree at most $(p-1)\deg(T)$ on $X$ and
$$
                 d\log S=e^{-1}d\log R+O(T^{p-2})\,dT .
$$
In (1) one may use $d\log S$ and remove the factor $e$. Its zeros and poles give at most $2(p-1)\deg(T)$ possible simple poles of $d\log S$. In the Cartier output the remaining poles lie above the fixed $Q$. Before Cartier the factor $L(v\circ\phi)$ has pole divisor at most $p(p-1)\phi^*[Q]$; Cartier sends a pole of order $d\ge1$ to one of order at most $1+\lfloor(d-1)/p\rfloor$. Thus the total pole degree of this last rational Cartier output on the fixed $X$ is $O_X(p)$, and poles of order above one can occur only on the fixed support of $\phi^*[Q]$.

These are degree bounds in characteristic $p$. Neither the two nonzero $p$-torsion classes nor the bound on the pole divisor forces the value of the resulting differential at the specified CM point to be nonzero. Comparing these rational representatives across different primes still requires an arithmetic estimate or compatibility beyond their degrees.