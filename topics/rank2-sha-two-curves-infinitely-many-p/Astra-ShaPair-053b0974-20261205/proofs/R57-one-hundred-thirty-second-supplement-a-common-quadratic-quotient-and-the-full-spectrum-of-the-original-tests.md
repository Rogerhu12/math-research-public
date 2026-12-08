# A common quadratic quotient for the original two products and the full spectrum of their quadratic tests

Let $q=13\bmod24$ be on the common good ray of R57.126, 128 and 130, $d=219$, $k=\mathbf F_q$ and $I^2=-1$ in $k$. Write $\chi$ for the quadratic character of $k$, with $\chi(0)=0$. In particular $\chi(2)=\chi(d)=-1$. Use the original set $\mathcal T_q$ of $n=\#E_1(k)/8$ values of $t$ and its rational function
$$
 R(t)=\frac{t+1}{3(3-t)}\,\frac{(t-22)^2+219}{t^2+219}.
$$
The integer $n$ is odd on this ray. The fixed bad-prime exclusions below only concern denominators and collisions of fixed algebraic marks. We compare the complete products on one affine line. The expressions retain the specified factors of the original four-colour and chord products.

## The same involution on the two sides

Put $\Delta(t)=(t-1)^2+288$, $\Omega=\{t\in k:\chi(\Delta(t))=1\}$ and $h=(q-1)/2$. There are no rational roots of $\Delta$ since $\chi(-2)=-1$. On the original supersingular lines the coordinate from R57.126 gives
$$
 t=1+6(z-2/z),\qquad z\in k^\times,\qquad z\longleftrightarrow -2/z .
$$
Each $t\in\Omega$ occurs twice. The involution is the original half turn about the Hamilton axis $v=i+j$. In particular $\mathcal T_q\subset\Omega$ and $|\Omega|=h$.

On $E:y^2=x^3-d^2x$ let $T_+=(d,0)$. Outside $E[2]$, use the abscissa $x$ of an anti-rational point in $G_-=\ker(1+\Phi_E)$. The following change of coordinate brings the translation by $T_+$ to exactly the same involution:
$$
 z=\frac{x/d-1}{I},\qquad x(V+T_+)=d+\frac{2d^2}{x(V)-d},\qquad
 X=3+\frac{I(t-1)}6 .
$$
Indeed the normalized difference $(x-d)/d=Iz$ goes to $2/(Iz)$, and the abscissa of the actual two-isogeny with kernel $\{O,T_+\}$ is
$$
             \left(\frac y{x-d}\right)^2
                =\frac{x(x+d)}{x-d}=dX.                              \tag{1}
$$
For a rational abscissa outside the branch points, the ordinate is anti-rational precisely when this last quantity is a nonsquare. Conversely, for each $t\in\Omega$ with $\chi(dX)=-1$, the two abscissas supplied by the two $z$'s have two opposite anti-rational ordinates. These are one four-point orbit under negation and translation by $T_+$. The four points of $E[2]$ account for all short contributions. Thus the indicated set of $t$ has size $(8n-4)/4=2n-1$.

For $D=[I]P$, $S=Q+D$ and $a_R=x(R)$, $R=Q,D,S$, put
$$
 X_R=\frac{a_R(a_R+d)}{d(a_R-d)},\qquad
 k_+=\frac{d(d-a_Q)(d-a_D)}{d-a_S},\qquad
 J(X)= k_+\frac{(X-X_Q)(X-X_D)}{X-X_S}.
$$
The normalized chord of R57.128 is $c=-(y-mx-b)/(x-a_S)$, where $y=mx+b$ passes through $Q,D,-S$. Its leading coefficient at $O$ in $-x/y$ is one. The other three two-torsion values multiply to
$$
 c_{\rm fin}=-b(b^2-m^2d^2)/(a_S(a_S^2-d^2)).
$$
On the orbit over $X$ the product of the four chord values is $J(X)$. In fact the product of the numerator line at $V,-V$ is $-\prod_R(x-a_R)$, and
$$
 (x-a_R)(x(V+T_+)-a_R)=d(d-a_R)(X-X_R).
$$
This proves the exact multiplicative formula
$$
 A_-=c_{\rm fin}\prod_{\substack{t\in\Omega\\\chi(dX(t))=-1}}J(X(t)).  \tag{2}
$$
In particular $dX_Q=(143/4)^2$, $dX_D=(132I/5)^2$ and $dX_S=(y(S)/(a_S-d))^2$. All are nonzero squares, so no factor in (2) is singular.

Let $D_j(Y,2)$ be the Dickson polynomial specified by $D_0=2,D_1=Y,D_j=YD_{j-1}-2D_{j-2}$. The complete monic polynomial of the $X$'s in the common set $\Omega$ is $D_h(X-3,2)$. Indeed for $w=Iz$ one has $X-3=w+2/w$, and $D_h(w+2/w,2)=w^h+(2/w)^h=0$ because $\chi(2)=-1$. The involution $w\mapsto2/w$ has no rational fixed point. The $h$ resulting roots therefore exhaust this degree-$h$ polynomial and are simple. The original colour polynomial after the affine coordinate change belongs to this one fixed factorization. The monic polynomial for the other product is exactly
$$
 P_-(X)=\gcd(D_h(X-3,2),\,X^h-1),\qquad
 A_-=-c_{\rm fin} k_+^{2n-1}\frac{P_-(X_Q)P_-(X_D)}{P_-(X_S)}.       \tag{3}
$$
Here $\chi(d)=-1$ and $2n-1$ is odd. The supports in (3) and in the colour factor are distinct prescriptions. For example the rational zero $t=-1$ and pole $t=3$ of $R$ both have $\Delta(t)=292$, a nonsquare on this packet. The rational chord marks instead have square discriminant in the first isogeny and square value in (1).

## The target test on the original torsion

Use the Hamilton units of the supersingular curve $S_0:y^2+y=x^3$ and set $u=i-j-k$, $v=i+j$, $w=uv$ as in R57.126. In these formulas $I$ is the central scalar in $\operatorname{End}(S_0[q])$, whereas $i$ is a Hamilton axis. Write $W_M(C)$ for the determinant or Weil exponent of $(P_C,MP_C)$ in one symplectic basis. A change of generator of $C$ multiplies it by a square. On the lines parametrized by $z\in k^\times$ we have $W_u\ne0$ and
$$
        X=3+2I W_w/W_u.
$$
The endomorphism $g=2-Iv$ of the $q$-torsion has determinant $2$. Its inverse is $(2+Iv)/2$ since $v^2=-2$. Anticommutation with $u$ gives $gug^{-1}=3u+2I w$. Hence, away from $X=0$,
$$
          \chi(dX)=\chi(W_u(C))\,\chi(W_u(g^{-1}C)).                   \tag{4}
$$
The determinant factor and $d$ have quadratic characters with product one. The use of $g$ in (4) is on the actual $q$-torsion and does not assume a degree-two endomorphism of $S_0$ in characteristic two with that central scalar.

There is a direct test in characteristic two with the very same half of the nonzero points used for the old colour. Use the geometric Weil pairing to define
$$
             H(C)=\sum_{T\in C^\times/\{\pm1\}} e_q(T,uT)
                              \quad\text{in }\overline{\mathbf F}_2 .
$$
For $W_u(C)\ne0$ the exponents in the sum are $W_u(C)$ times all nonzero squares in $k$, each once. Since 2 is a nonsquare, squaring takes this sum to the complementary sum and $H(C)^2+H(C)=1$. Its two distinct values in $\mathbf F_4$ correspond to the two square classes of the exponent; the assignment to the named roots is immaterial. Consequently the selector of (2) on the common lines $X\ne0$ is exactly $H(C)+H(g^{-1}C)=1$. The original selector uses $\Sigma(C)=\sum_{T\in C^\times/\{\pm1\}}x(T)$ and its indicated colour. Both can equivalently be written as full sums over $C\setminus\{O\}$ by inserting $y(T)$ in the summand, since $y(T)+y(-T)=1$ while $x(T)$ and $e_q(T,uT)$ are even. The exceptional $X=0$ is excluded in (2) and was accounted for in $c_{\rm fin}$.

## An invertible calculation with every quadratic test

Extend $\rho(t)=R(t)$ from $\Omega$ by one on $k\setminus\Omega$. On $\Omega$ the original function has no zero or pole: $t=-1,3$ are outside, and the remaining four roots are nonrational since $\chi(-219)=-1$. Put
$$
 B_*=\prod_{t\in\mathcal T_q}R(t),\qquad B_{\rm all}=\prod_{t\in\Omega}R(t),
 \qquad d_\lambda=\sum_{s\in\mathcal T_q}\chi(s-\lambda),\qquad
 K_\lambda=\prod_{t\in\Omega}R(t)^{\chi(t-\lambda)} .
$$
These are full products for each $\lambda\in k$, and $\mathcal B_q=B_*^{96}$. Also $B_{\rm all}^2=9$. For this last assertion take the two preimages $z$ of every $t$ and the unmasked three-ratio formula of R57.126. The three products on all $z\in k^\times$ are $1,3,3$ because $\prod (Az+B+C/z)=73/(AC)$ for its four columns with $AC=-18,-18,-6,-6$. The $\zeta,\zeta^2$ rotations permute the complete set of $z$.

Explicitly the four quadratics in that chart have $(A,B,C)=(-3,1,6),(3,1,-6),(-j_3,7,-2j_3),(j_3,7,2j_3)$, with $j_3^2=-3$. Each has discriminant $73$, which is nonsquare on the ray. If its two conjugate roots are $r_1,r_2$, then $\prod_{z\in k^\times}(Az+B+C/z)=-(r_1^{q-1}-1)(r_2^{q-1}-1)=73/(AC)$. This also fixes the constants in the three ratios.

For $s,t\in k$, the identity $\sum_\lambda\chi(s-\lambda)\chi(t-\lambda)=q\,{\bf1}_{s=t}-1$ follows for $s=t$ by counting units, and otherwise by summing $\chi((s-\lambda)/(t-\lambda))$ over $\lambda\ne t$. The omitted ratio is one. It follows first over the integers and then in $k^\times$ that
$$
 q{\bf1}_{\mathcal T_q}(t)=n+\sum_\lambda d_\lambda\chi(t-\lambda),
 \qquad B_*=B_{\rm all}^{\,n}\prod_{\lambda\in k}K_\lambda^{\,d_\lambda}. \tag{5}
$$
Here the unshortened left side in the product identity is $B_*^q=B_*$. Similarly
$$
             \prod_\lambda K_\lambda^{\chi(s-\lambda)}
                  =\rho(s)^q/B_{\rm all}.                             \tag{6}
$$
In particular the subgroup generated by all $K_\lambda$ equals that generated by the individual $R(t)$ on $\Omega$: take the ratio of (6) at $s\in\Omega$ and at one $s_0\notin\Omega$. This inversion has no denominator $q-1$ at a study prime.

We prove that the subgroup is **all of $k^\times$ for every sufficiently large $q$ on the ray**. We use the classical multiplicative character bound of Weil, in its rational-function form. For a character of order $e>1$ and a rational function that is not a constant times an $e$-th power over $\bar k$, the affine complete sum with zeros and poles omitted has absolute value at most $(r-1)\sqrt q+O(r)$ when the number of distinct finite zeros and poles is at most $r$. The weaker version with the indicated $O(r)$ also allows deletion of at most $r$ additional terms. See A. Weil, *On some exponential sums*, [PNAS 34 (1948), 204–207](https://doi.org/10.1073/pnas.34.5.204), and the pure case $f=0$ in (1.2), (1.3), (1.8) and (1.9) of [Cochrane–Pinner](https://www.math.ksu.edu/~cochrane/research/stepmix.pdf).

Let $\nu$ have prime order $\ell\mid q-1$. The two complete sums with functions $\nu(R)$ and $\nu(R)\chi(\Delta)$ are $O(\sqrt q)$ with one absolute bound independent of $\ell$. The first function has nontrivial character at the simple zero $-1$. For odd $\ell$ choose $\nu_0$ of order $2\ell$ with $\nu_0^2=\nu$. The product character is $\nu_0(R^2\Delta^\ell)$, whose order test at $-1$ uses the valuation $2$, not divisible by $2\ell$. For $\ell=2$ the product is $\chi(R\Delta)$, again with a simple zero at $-1$. There are at most eight finite zeros and poles and only a bounded number of removed points. Since $\Delta$ has no $k$-root and $\Omega$ contains none of the singular points of $R$, this proves
$$
                  \left|\sum_{t\in\Omega}\nu(R(t))\right|=O(\sqrt q)
$$
uniformly. A proper subgroup of the cyclic $k^\times$ is annihilated by a nontrivial prime-order character; its sum here would be $h$. This proves the full-group assertion.

## How many tests survive reduction

Fix a prime $\ell\mid q-1$ and a surjective logarithm $j_\ell:k^\times\to\mathbf F_\ell$. Write $v(t)=j_\ell(\rho(t))$ and $b_\lambda=j_\ell(K_\lambda)$. Then $b_\lambda=\sum_t v(t)\chi(t-\lambda)$ and the same inversion gives
$$
                   q v(t)=\sum_s v(s)+\sum_\lambda b_\lambda\chi(t-\lambda).
$$
The support of each of the two vectors $(b_\lambda)_\lambda$ and $(d_\lambda\bmod\ell)_\lambda$ has size at least $(\tfrac12-o(1))\log_2q$ for every odd $\ell\mid q-1$, uniformly. Here is a quantitative bound. For any specified $k_0$ distinct rational points and any prescribed signs there exists $t\notin\Omega$ off these points giving those signs of the $k_0$ linear characters whenever
$$
                \frac{q}{2^{k_0+1}}>(k_0+1)\sqrt q+k_0+2.              \tag{7}
$$
Expand $2^{-k_0-1}(1-\chi(\Delta(t)))\prod_i(1+\epsilon_i\chi(t-\lambda_i))$, and delete the at most $k_0$ marked points. Every nonconstant term is a character of a squarefree polynomial with at most $k_0+2$ distinct geometric roots: the irreducible quadratic $\Delta$ is disjoint from the linear factors. The quadratic bound is at most $(k_0+1)\sqrt q$; the constant term contributes $q/2^{k_0+1}$. This proves (7), including the case of an empty list. For example $k_0=\lfloor\tfrac12\log_2 q-2\log_2\log_2 q\rfloor$ satisfies it for all sufficiently large $q$.

If the support in either inversion were that small, its affine linear expression in the signs would vanish for every sign vector, since the original vector vanishes off $\Omega$. Changing one sign would give twice a nonzero coefficient equal to zero in $\mathbf F_\ell$. The expression with empty support would likewise vanish everywhere. Both original vectors are nonzero: $\mathcal T_q$ has $n>0$, and the full-group assertion supplies a nonzero $v(t)$. This proves the two support bounds. Thus deleting any fixed finite number of labels still leaves generators of every odd primary part of $k^\times$, even if the deleted labels vary with $q$. A nonzero value in the order-$\ell$ logarithm means a full-order projection to the cyclic $\ell$-primary component.

For $\ell=2$ the sign-changing argument is unnecessary. Here $b_\lambda=\sum_s v(s)-v(\lambda)$ because a nonzero sign reduces to one. If the sum is one, every label outside $\Omega$ survives. If the sum is zero, the surviving labels are exactly the nonsquare $R(t)$ with $t\in\Omega$. The preceding character-sum estimate gives $h/2+O(\sqrt q)$ of them. This establishes the corresponding deletion statement at two by a separate calculation; passage to the 96th power in the original Brandt product has its own dyadic effect.

The source vector also has an integer second moment and a stronger bound for large study primes:
$$
        \sum_\lambda d_\lambda^2=n(q-n),\qquad
 \#\{\lambda\notin\mathcal T_q:p\nmid d_\lambda\}
       \ \ge\ (q-n)(1-n/p^2).
$$
In fact $d_\lambda$ is odd and nonzero for every $\lambda\notin\mathcal T_q$ because $n$ is odd. A multiple of $p$ at such a label uses at least $p^2$ of the exact second moment. The identity follows from the same two-sign correlation. For $p>\sqrt q$ the bound is at least $(49/64+o(1))q$, using Hasse's estimate $n=q/8+O(\sqrt q)$ for the fixed elliptic curve.

The original comparison keeps the integer coefficients $d_\lambda$ in (5). The distinguished filter of (2) is the affine quadratic character at $\lambda=1+18I$, up to its fixed multiplier, and (2) uses its own chord $J$. The generation and support results concern the complete family of $R$-products. They supply no nonvanishing of the specified weighted product in (5), nor an equality of that product with the chord at the distinguished filter.


## Independent audit and finite normalization certificate

The root and original-cycle readers independently checked the complete proof. The root also read the primary Cochrane–Pinner text, including (1.2), (1.3), (1.8), (1.9) and Theorem 1.2 for the pure multiplicative case. The functions used here have a nontrivial local character at the explicitly identified simple zero; the root count in the bound is independent of the study prime.

The exact certificate [r132-independent-common-quadratic-spectrum-check.mjs](../scripts/r132-independent-common-quadratic-spectrum-check.mjs) independently builds every anti-Lang point at $q=157$, verifies all $33$ four-point orbits, the entire $78$-root Dickson factor and the three original chord evaluations. It then checks every one of the $157$ integer and multiplicative Paley inverses, including the specified original colour subset registered in R57.126, rather than only a single summand. The exact values are $A_-=113$, $B_{\rm all}=3$, $B_*=88$ and $\sum d_\lambda^2=2380$. The spectral supports at $2,3,13$ have respectively $48,102,141$ entries for the full products; the original source has $140$ unit entries outside $\mathcal T_q$ at $13$. These finite checks verify constants and conventions. The uniform generation and support assertions follow from the proofs above and still do not prove nonvanishing of the specified weighted product.
