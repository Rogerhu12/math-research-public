# A quartic residue at the other endpoint of an original half point

Use the original curve
$$
 C:y^2=x^3-3S^2x+2S^2D,\qquad S=u^2-v^2,\quad D=u^2+v^2,
$$
with $u,v$ positive, unequal, coprime and prime to $6$. Write $P_-=(-S,2uS)$ and $P_+=(S,2vS)$. Put $E:Y^2=X^3+3X$, $G=(1,2)$. All assertions about rational halves below concern these actual rational points. The two endpoint tests use opposite roles for $u$ and $v$.

## The residue at a prime of the square endpoint

For any $q\mid u$ with $q\equiv1\pmod4$, a rational half of $P_-$ requires
$$
 (3/q)=1,\qquad (v/q)=(3/q)_4,\qquad
 (3/q)_4=3^{(q-1)/4}\pmod q\in\{1,-1\}.                        \tag{1}
$$
A rational half of $P_+$ requires the switched conditions at $q\mid v$. In particular a prime $q\mid v$ with $q\equiv1\bmod4$ at which $3$ is a square but not a fourth power excludes a half of $P_+$ whenever $u$ is a square. The test at $q\mid u$ also works for nonsquare $v$, using its true quadratic character as in (1).

Indeed the [rational half-point calculation](2026-12-08-global-half-point-bounds-for-the-original-negative-square-poles.md) supplies
$$
 A=c^2+2cd+3d^2,\quad B=c^2-2cd-5d^2,\quad L=c^2-3d^2,
 \qquad u=(L/\delta)^2,\quad v=|AB|/\delta^2,
$$
where $(c,d)=1$ and $\delta$ divides $6$. At $q\mid u$, $d$ is a unit. For $s=c/d\bmod q$ we have $s^2=3$ and
$$
  AB/d^4=(6+2s)(-2-2s)=-4s(s+1)^2 \pmod q.
$$
Here $s+1\ne0$. Since $-1$ is a square, the sign of $AB$ and the choice of either square root of $3$ both give (1). If $u$ is square, $v$ is nonsquare, and a prime of $u$ fails (1), the class of $P_-$ is nonzero. When $F_C$ is cubic and $w=v_2(S)\ge8$, its positive cubic-field descent element $\xi_-=z^2-z+1$, $z^3=(u+v)/(u-v)$, gives an everywhere unramified quadratic extension of the actual cubic field. This uses the [local calculation for the individual point](2026-12-07-the-two-individual-descent-classes-in-the-matched-pure-cubic-field.md). Its possible odd valuations at odd primes come from the $u$ endpoint, whose valuations are even. When both endpoints are squares, failure of the respective tests on both sides gives two independent classes, using the established nondivisibility of $P_-+P_+$.

## The exact elliptic divisibility sequence

For square endpoints a half of $P_-$ gives one odd integer $N$ with
$$
 X(NG)=\frac{(c^2+4cd+d^2)^2}{AB},\qquad
 d_q=\operatorname{ord}_{E(\mathbf F_q)}G\mid N \quad(q\mid v).
$$
Choose the parametrization with $AB/L^2=v/u$. At $q\ge5$ a factor of $A$ common to $c^2+4cd+d^2$ must divide $2d(c-d)$, which is impossible. For $B$ use $6d(c+d)$ instead. If $c,d$ are odd, the numerator before squaring has $2$-adic valuation one, precisely $v_2(\delta)$. In the other parity cases both are $2$-adic units. If $3\mid\delta$ then $3\mid c$ and $3\nmid d$, and the numerator before squaring is a $3$-adic unit. Thus in the displayed integral model the positive square root of the reduced denominator of $X(NG)$ is exactly $3^{v_3(\delta)}\sqrt v$.

After the rational change $(X,Y)\mapsto(9X,27Y)$ to the integral model
$$
 E_*:Y_*^2=X_*^3+243X_*,\qquad G_*=(9,54),
$$
the denominator square root is exactly $\sqrt v$. In particular $\sqrt v=b^P$ is an actual perfect power term of the fixed elliptic divisibility sequence of $G_*$ for every input $v=b^{2P}$. The nonintegral-generator hypothesis in Alfaraj's finiteness theorem does apply on a fixed subsequence $m\mid N$ if $mG_*$ is nonintegral, by taking $mG_*$ as generator. The formula for the full sequence has integral generator $G_*$. [Alfaraj, JTNB 35 (2023), 247–258](https://doi.org/10.5802/jtnb.1244)

## Two independent obstructions from the same pole

Fix any prime $p>37$ with $p\equiv2\bmod3$. Set
$$
 e=-\tfrac12v_p(X(d_pG))\ge1,\qquad
 d_p=\operatorname{ord}_{E(\mathbf F_p)}G .
$$
Suppose $u=a^{2p},v=b^{2p}$, and every prime factor of $ab$ is $1$ or $-1\bmod p^e$. If a single $q\mid v$ satisfies
$$
 q\equiv1\bmod 4,\qquad (3/q)_4=-1,\qquad p\mid d_q,              \tag{2}
$$
with $3$ a quadratic residue, both $P_+$ and $P_-$ lack rational halves. This includes $u=1$. The value of $e$ is the actual depth for $G$ at the designated $p$, without any hypothesis that it be one.

The quartic test excludes a half of $P_+$. For $P_-$ the same $q$ in the elliptic divisibility sequence requires $p\mid N$. On the other hand, in the [three-form calculation](2026-12-08-the-three-quadratic-forms-at-an-original-half-point.md) each of the three roots outside $6$ has prime support in $ab$. Their signed $p$th powers therefore equal $1$ or $-1\bmod p^{e+1}$. The [exceptional-prime lifting calculation](2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) with $k=e+1$ yields
$$
 \operatorname{ord}_{E(\mathbf Z/p^k\mathbf Z)}G\mid N\pm 1
 \quad\hbox{or}\quad
 \operatorname{ord}_{E(\mathbf Z/p^k\mathbf Z)}G\mid N\pm 3 .
$$
For clarity, at $j=v_3(\delta)=0$ the chosen positive $v/u\equiv1$ requires $d\equiv0\bmod p^k$ and hence $NG=\pm G\bmod p^k$. At $j=1$ it requires $c/d=-3/2\bmod p^k$, yielding $NG=\pm3G\bmod p^k$. The order in either display equals $p d_p$, by the formal group at $p$. This contradicts $p\mid N$ already at the first original exceptional layer. The higher congruences here are assumptions on the rational endpoints themselves.

For a cubic $F_C$ at $w\ge8$ these two obstructions give $4\mid h(F_C)$ for the actual cubic two-division field, using the two positive unramified elements and their nonsquare product. In the matched two-division case at $w\ge9$ the individual local descent gives two independent classes in the true $\operatorname{Sel}_2(A_b/\mathbf Q)$ of the rational three-kernel CM model. Thus a class number or a Selmer dimension too small for these conclusions excludes the corresponding input.

## Simultaneous realization for every fixed prime

There is a positive-density set of possible primes $q$ in (2) for every designated $p$ above, with all the following additional requirements. We may take
$$
 q\equiv1\bmod24p^e,\quad 432\in\mathbf F_q^{\times p},\quad
 d_q\text{ odd},\quad
 \operatorname{Fr}_q(A_M[p])=1,\quad \operatorname{Fr}_q(A_I[p])=-1 ,
$$
where $A_M:y^2=x^3+1$, $A_I:y^2=x^3-x$ denote the two fixed CM models. The Gaussian value is the indicated scalar $-1$. In particular the root-of-unity condition at both old CM comparisons and the split Tate and $432$ requirements are preserved.

Write $B_0=\mathbf Q(i,\sqrt{-3})$. First prescribe the class of $73$ in the finite Galois extension
$$
 L=B_0(\zeta_{24},\sqrt[4]3,E[8],[4]^{-1}G)/\mathbf Q.
$$
It has $2$-power degree since the two-torsion is rational over $B_0$. It is unramified away from $2,3$. At $73$, $3^{18}=-1\bmod73$, $\#E(\mathbf F_{73})=68$ and $G$ has order $17$. For example doubling successively gives $(55,63),(72,54),(18,22),(1,71)=-G$; the group order follows from the finite sum $74+\sum_{x\bmod73}( (x^3+3x)/73)=68$. The class thus fixes a fourth preimage of $G$ and has $\det(1-\operatorname{Fr})=4\bmod8$. At every prime in this class the $2$-primary part of the finite group has order four and $G$ is divisible by four, so its order is odd.

Over $B_0$, the two good CM $p$-characters have equal determinants. The product of the inertia groups at the two primes above $p$ maps onto the entire group of pairs with equal norm. For $p\equiv11\bmod12$, after choosing the two residue identifications, its map on Teichmüller units is $(x,y)\mapsto(xy,xy^p)$ with $x,y\in\mathbf F_{p^2}^{\times}$. The image consists of all pairs with the same norm, since every norm-one element is $y^{p-1}$. For $p\equiv5\bmod12$ the map is $(x,y)\mapsto(xy,Nx,Ny)$, with the last two coordinates at the Gaussian split places. For any triple $(m,a,b)$ with $N(m)=ab$, choose $Nx=a$ then set $y=m/x$. Changing the two reciprocity conventions simultaneously by inversion leaves the assertions unchanged. These are the local CM reciprocity maps of the two fixed good models; see the [oriented pole calculation](../results/R2109-oriented-cubic-pole-consumers.md). In particular the two-character $p$-division extension over $B_0$ has trivial intersection with $L$ over $B_0$. We may prescribe values $1,-1$ independently subject to the displayed norm relation together with the class of $73$ on $L$.

The curve $E$ is the quartic twist of $A_I$ by $-3$. Over a prime in the prescribed class, $q=1\bmod8$ and $3$ is square but not fourth power, so the quartic character of $-3$ is exactly $-1$. Hence this Frobenius acts trivially on $V=E[p]$. Take as bottom field $L_0=L(A_I[p],A_M[p])$, which contains $E[p]$ by the twist and $-1\in\mathbf Q(\zeta_8)^{\times4}$. Its degree is prime to $p$.

The group of $L_0([p]^{-1}G)/L_0$ is the full translation module $V$. Indeed $G$ is primitive in the rational free group by the height calculation. If it became divisible by $p$ over $L_0$, taking trace and using $p\nmid [L_0:\mathbf Q]$ would make it divisible over $\mathbf Q$. The nonzero image inside $V$ is normal over $\mathbf Q$. The CM representation on $V$ is irreducible: at an inert $p$ its inertia contains the multiplicative group of $\mathbf F_{p^2}$, while at a split $p$ the two distinct local characters give two axes exchanged by complex conjugation. Consequently the image is all of $V$.

Finally $L_0$ contains $\zeta_p$. Above it adjoin $\zeta_{p^e}$ and $\sqrt[p]{432}$. The two added Galois groups embed in a product of a cyclic $p$-group with trivial conjugation and the one-dimensional cyclotomic module, respectively. All their composition factors have dimension one. Thus their compositum over $L_0$ is disjoint from the full translation extension with its irreducible two-dimensional conjugation module. The previously selected Frobenius on $L_0$ restricts trivially to $\mathbf Q(\zeta_p)$ and has $2$-power order, since it acts by $1,-1$ on the two CM modules and belongs to the $73$ class on $L$. On the intersection of $L_0$ with $\mathbf Q(\zeta_{p^e},\sqrt[p]{432})$ it therefore acts trivially: this intersection over $\mathbf Q(\zeta_p)$ has $p$-power degree whereas $[L_0:\mathbf Q(\zeta_p)]$ is prime to $p$. It admits a lift acting trivially on both newly adjoined elements. Independently choose a lift acting on $[p]^{-1}G$ by a nonzero translation, which is possible because the bottom element is trivial on $V$. Chebotarev supplies the asserted positive density of rational primes. At good such primes the reduction of the preimage torsor has no rational fixed point, proving $p\mid d_q$.

For instance take $u,v$ as products of $2p$th powers of disjoint primes from this set, with a prime in $v$. The two finite sets of primes can have arbitrarily many elements. To ensure a genuine cubic field and $w\ge9$ at once, let $T\ge9$ be sufficiently large, with $3\nmid T$. In the finite Galois field prescribing all these conditions the intersection with the full $2$-power cyclotomic tower stabilizes. Thus both lifts modulo $2^{T+1}$ of some allowed class modulo $2^T$ occur with positive density. Take equally many primes on the two sides, all with the same lift except one on the second side with the other lift. Then $v_2(a-b)=T$ for the positive base products and $w=v_2(a^{4p}-b^{4p})=T+2$. The valuation of $(u+v)/(u-v)$ is $2-w=-T$, so this ratio is not a cube. Each nontrivial endpoint then gives a genuine pole of reduced denominator $(uv)^2$, with valuation $4p$ at every chosen prime. These valuations allow only the designated prime $p>37$ as an exceptional prime. The class number and Selmer conclusions concern the actual fields and curves above; the construction itself establishes the stated local compatibilities and rational nondivisibility of the two points.
