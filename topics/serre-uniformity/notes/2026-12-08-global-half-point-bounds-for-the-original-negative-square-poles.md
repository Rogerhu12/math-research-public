# Divisibility by two of the individual points at negative-square poles

Use the original negative-square data of R2112. Set $P=p^h$ with $p>37$, let $u,v$ be coprime positive integers prime to $6$, and write $S=u^2-v^2\ne0$, $D=u^2+v^2$, $U=u+v$, $V=u-v$, $w=v_2(S)$. In the applications $u,v$ are actual $P$th powers, including the value one. The bounds on individual half-points below also hold without this assumption. On
$$
 C:\ y^2=x^3-3S^2x+2S^2D
$$
use $P_+=(S,2vS)$ and $P_-=(-S,2uS)$.

## A necessary size condition for a rational half

If $P_-\in 2C(\mathbf Q)$, then $u$ is a square and every exact prime power $\ell^e\Vert v$ satisfies
$$
              \ell^e\le \sqrt6\, \delta\sqrt u+
                         \sqrt3\,\delta^2(v/\ell^e)
              \le 15\sqrt u+63(v/\ell^e),
              \qquad\delta\in\{1,2,3,6\}.                 \tag{1}
$$
One $\delta$ works for every such prime. The corresponding necessary condition for $P_+$ interchanges $u,v$.

To derive (1), a rational half gives a rational tangent slope $m$ whose tangent contains $-P_-$. On an elliptic curve $y^2=x^3+c x+d$, substitution of the line through $(x_0,-y_0)$ into the cubic and cancellation of the factor $x-x_0$ gives the quadratic for the other two intersections. On setting its discriminant to zero one obtains
$$
       (m^2-3x_0)^2-4(3x_0^2+c)\pm8my_0=0.
$$
Changing $m$ to $-m$ absorbs the sign. For $P_-$ put $k=m/u$, $t=v/u$. This yields
$$
        (k^2-3(t^2-1))^2=16k(t^2-1).
$$
As $t^2\ne1$ we have $k\ne0$. Set $s=(k^2-3(t^2-1))/(4k)$. Then $k=4s+3s^2$ and $t^2=(s+1)^2(3s^2-2s+1)$. Here $s=0$ would force $k=0$, while $s=-1$ would give $t=0$. Intersect $l^2=3s^2-2s+1$ with $l=1+(a/b)s$, where $a,b$ are relatively prime and $b\ne0$. One gets $s=-2b(a+b)/(a^2-3b^2)$ and hence
$$
         t=\left|\frac{A B}{d^2}\right|,\qquad
         A=a^2+2ab+3b^2,\quad B=a^2-2ab-5b^2,\quad d=a^2-3b^2.       \tag{2}
$$
For $P_+$ replace $u$ by $v$ and $S$ by $-S$, changing the point by its negative if necessary.

Outside $2,3$, each pair in $A,B,d$ is coprime. For a common prime, $b$ is a unit. The three differences $A-B=4b(a+2b)$, $A-d=2b(a+3b)$, $B-d=-2b(a+b)$ reduce the remaining form at respectively $a=-2b,-3b,-b$ to a unit times $3,6,-2$. Also $2\mid d$ implies $d\equiv6\bmod8$, and $3\mid d$ implies $v_3(d)=1$. Consequently the reduced denominator of (2) is $u=(|d|/\delta)^2$ with $\delta=2^{v_2(d)}3^{v_3(d)}\mid 6$. We have $|AB|=\delta^2v$. If $\ell^e\Vert v$, one factor is divisible by $\ell^e$, and the other has absolute value at most $\delta^2(v/\ell^e)$. With $x=a+b$ and $y=b$ there are exact identities
$$
     A=x^2+2y^2,\qquad d-B=2xy,\qquad
     A^2=(2d-B)^2+2(d-B)^2.
$$
They give $|B|\le |d|+A/\sqrt2$ and $A\le\sqrt6\,|d|+\sqrt3\,|B|$. The larger bound applies in both cases and is at least $\ell^e$, as required.

## The original cubic field and its units

Let $F_C=\mathbf Q(z)$ with $z^3=U/V$ and assume $[F_C:\mathbf Q]=3$. This is necessary for an original exceptional curve, since a rational two-isogeny is excluded by Lemos. When $u=1$ it is also automatic for $v>1$: the consecutive positive and coprime integers $(v+1)/2,(v-1)/2$ cannot both be cubes. In $F_C$, put $\xi_-=z^2-z+1$, $\xi_+=z^2+z+1$. The root $e=-S(z+z^{-1})$ of the two-division polynomial belongs to this field and generates it. In fact $S/z=V^2 z^2$, and therefore $x(P_\pm)-e=(Vz)^2\xi_\pm$. Ordinary two-descent identifies vanishing of $[\xi_\pm]$ in $F_C^\times/F_C^{\times 2}$ with $P_\pm\in2C(\mathbf Q)$.

For $u$ square, every odd valuation of $\xi_-$ is even. If $v_\mathfrak q(z)\ne0$, use $Z=z$ or $1/z$ of positive valuation and $\xi_-\sim Z^2-Z+1$ up to squares. Suppose $z$ is a unit at an odd prime. Outside $3$, a positive valuation requires $z^3\equiv-1,\ z\not\equiv-1$, hence $\xi_-=(1+z^3)/(1+z)$ has valuation that of $2u/V$. The prime divides $u$, is unramified in the local root algebra (the derivative of $X^3-U/V$ is a unit), and $v_q u$ is even. At $3$ we have $3\mid S$ and exactly one of $U,V$ is divisible by $3$; thus $v_\mathfrak q(z)\ne0$. The class is positive at the real embedding. For $w\ge8$, one of $Z=z,1/z$ has $v_2(Z)=(w-2)/3\ge2$ in the normalization $v_2(2)=1$. Then $Z^2-Z+1\in1+4\mathcal O_{F_{C,\mathfrak q}}$, giving an unramified quadratic extension by the integral polynomial $T^2+T-(Z^2-Z)/4$ of unit derivative. For $w\ge9$ the reduction has a root and the dyadic extension splits. Consequently whenever (1) fails, $w\ge8$ and $u$ is square, $F_C(\sqrt{\xi_-})/F_C$ is a nontrivial everywhere-unramified quadratic extension. The switched assertion holds for $\xi_+$ if $v$ is square.

At each odd $q\mid S$ the preceding positive-valuation normalization yields a square by Hensel. If $u=1$, $\xi_-$ at each $r\mid v$ reduces to $1$ or $-2\zeta_3^{\pm1}$ in the corresponding residue field: there $z^3=1$ after reduction. Thus if $(-2/r)=1$ that place splits as well. Moreover
$$
              \varepsilon=\frac{(1+z)^3}{1+z^3}
                          =\frac{(1+z)^2}{\xi_-}
$$
is a totally positive global unit when $u=1$: at primes above $2,3,S$ its symmetric positive-valuation normalization tends to $1$, and an additional odd prime dividing $1+z^3$ would divide $u$. Its norm is one. The non-square class found here is therefore the class of a positive fundamental unit modulo squares.

For two square endpoints, if an exact prime power on each side violates (1) for its corresponding half, both classes are nonzero. Their product is nontrivial by the independent half-point theorem for $P_++P_-$ in R2095 (the rational 2-isogenous curve $Y^2=X(X-1)(X+8)$ has rank zero, and the exceptional ratios force $3\mid uv$). Thus the two quadratic unramified extensions are independent if $w\ge8$. This includes balanced powers of two arbitrary primes. More generally either side can contain any number of additional prime factors allowed by (1).

One sufficient marking for both classes is $w\ge9$ and every pole divisor $q\mid uv$ split completely in $\mathbf Q(\zeta_{24},\sqrt[4]{3})$. At $q\mid v$, the three $z$ residues are $1,\zeta_3,\bar\zeta_3$. At $z=1$ one reads $1,3$, while at a nontrivial cube root one reads $-2z$ for $\xi_-$ and the square class $2/(z-1)$ for $\xi_+$, using $\xi_+=(z^3-1)/(z-1)$ and the two square endpoints. Here $2,-1$ are squares, and $1-z$ is a square since $(1-z)^2=-3z$ is a fourth power and $-1$ is square. The same calculation at $q\mid u$ uses $-z$ and exchanges the signs. All these places and the places above $2,3,S$ split in the two unramified extensions.

## Consequences for the comparison curve

Let $A_b$ be the actual CM curve in R2112 and put $F_A=\mathbf Q(\sqrt[3]{b})$. Matching the two actual two-division fields identifies these cubic fields up to conjugacy. Under the one-class hypotheses just established, odd class number of $F_A$ rules out that match; under the two-class hypotheses the match requires $2$-class rank at least two. One can instead test the corresponding ordinary class group after quotient by all prime ideals above the places proved to split. In particular $u=1$, $v=r^P$, $r\ge5$, gives $v>15+63$ for the first exceptional $p>37$. It gives a compulsory ordinary unramified quadratic extension for every $w\ge8$. If also $w\ge9$, $(-2/r)=1$, it splits at all original poles, $2$, $3$ and all positive contacts. These conclusions impose no additional cubic residue prescriptions at $r$.

## Effective uniformity for an endpoint equal to one

There is an absolute, effectively computable finite set of values $v$ with the following property. If $v>1$ is any perfect power $v=Y^m$, $m\ge3$, $(6,v)=1$, and $P_-$ on $C_{1,v}$ has a rational half, then $v$ belongs to the set. This assertion places no restriction on the number or the relative sizes of the primes in $Y$. The same statement holds with the endpoints and points interchanged.

In (2), $d$ belongs to $\{\pm1,\pm2,\pm3,\pm6\}$. Coprimality of $A,B$ outside $6$ gives $A=c X^m$, with $1\le c\mid36$ and $X$ a positive integer. If $X=1$, then $A\le36$ and $|B|\le6+36/\sqrt2$, which bounds $v$. Otherwise the integer pair $(B,X)$ satisfies
$
       X^{2m}=\frac{3 B^2-8d B+6d^2}{c^2}.
$
For each of the finitely many $(d,c)$ the polynomial on the right has rational coefficients and two simple roots: its discriminant is $-8d^2/c^4$. By A. Schinzel and R. Tijdeman, *On the equation $y^m=P(x)$*, Acta Arithmetica 31 (1976), 199–204, Corollary 1, all the solutions with $X>1$ and exponent $2m>2$ can be found effectively. They give only finitely many $A,B,d$ and hence finitely many $v$. [Primary paper, p. 199](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1).

It follows that the one-class and marked-class conclusions above apply to $u=1$ and every sufficiently large perfect-power endpoint $v$ in their respective dyadic ranges. They also apply for every sufficiently large prime exponent, independently of the support of $v$. The first assertion includes a fixed exceptional prime and varying conductor. The second is an effective asymptotic statement; the finite exceptional set from the polynomial theorem has not been enumerated. Bound (1) independently gives the stated explicit prime-power and dominant-factor cases for every $p>37$.

There is also a direct test on $\mathrm{Sel}_2(A_b/\mathbf Q)$ in the two-square-endpoint matched case, by R2112's local identification. At primes dividing $S$ the classes just obtained are local squares. At poles the comparison curve has good reduction, and the even-valued classes give unramified local Kummer classes. If $w\ge9$ they vanish at $2$, and they vanish at the real place. The standard unramified condition applies at all other primes. Thus a $2$-Selmer group of dimension below two rules out the match whenever both half-point inequalities fail. With $R=\prod_{q\ge5,\ 3\nmid v_q(S)}q$, each exclusion of a match here implies the genuine conductor lower bound $R\gg_\epsilon (p^h)^{4-\epsilon}$ of R2114 and removes the corresponding original points from every $R\le(p^h)^{4-\epsilon}$ window for sufficiently large $p^h$, without a bound on the number of positive contacts or a test depending on a fixed auxiliary Frobenius prime. It makes no conclusion on unrestricted $R$ when the match is excluded.

## A fixed rational point whose reductions detect the two halves

Suppose now that both endpoints are squares. Put $E_0:Y^2=X^3+3X$ and $G=(1,2)$. A half of $P_-$ over $\mathbf Q$ forces $G\bmod q$ to have odd order for **every** $q\mid v$. A half of $P_+$ forces the same condition at every $q\mid u$. This gives a test at a pole of any size, including split poles meeting any specified finite list of complete splitting conditions.

Write
$$
 F(a)=a^4-6a^2-16a-15,\qquad
 f(a)=\frac{F(a)}{(a^2-3)^2}.
$$
In affine notation (2) gives $v/u=|f(a)|$. The involution $a\mapsto -(a+3)/(a+1)$ sends $f$ to $-f$. Both $a=-1$ and $a=\infty$ yield absolute value one and cannot occur. We can therefore choose $f(a)=v/u$ and, since this ratio is square, a rational $y$ with $y^2=F(a)$. The line
$$
         Y=2+(1-X)a
$$
through $G$ meets $E_0$ at two further points. After the root $X=1$ is removed their equation is
$$
            X^2+(1-a^2)X+(a+2)^2=0.
$$
Its discriminant is $F(a)$. Thus one further point $Q$ has $X=(a^2-1-y)/2$. Fix $q\mid v$, so $q\ge5$. The projective value of $f$ at infinity is $1$, and the numerator and denominator are relatively prime away from $2,3$. Hence $a$ is integral at $q$, $a^2-3$ is a unit and $y$ vanishes modulo $q$. The two further intersections coincide and have $X\ne1$, since a double root equal to $1$ would give $a^2=3$. The group law on the smooth reduction consequently gives $2Q=-G$ at $q$.

The global rank and the rational torsion sharpen this division relation. For the two-isogeny on $E_0$ the usual square-class images on $E_0$ and on $E'_0:Y^2=X^3-12X$ are respectively $\{1,3\}$ and $\{1,-3,-2,6\}$. On $E_0$ the real coordinate is nonnegative and the rational two-torsion represents $3$. On $E'_0$ the two-torsion represents $-3$, the point $(-2,4)$ represents $-2$, and a class $2$ would give $n^2=2a^4-6b^4$ with coprime integers $a,b$, impossible modulo $16$. The two-isogeny rank formula gives rank one. The groups modulo $5,7$ have orders $10,8$, giving rational torsion $\{O,(0,0)\}$. Write $T=(0,0)$. Over $\mathbf F_7$ all three nonzero two-torsion points are rational, so the group has exponent at most four. Both $G$ and $G+T$ reduce to points of order four, since $2G=(1/4,-7/8)$ reduces to $(2,0)$. Hence the free coefficient $n_0$ of $G$ in any basis is odd.

Write $G=n_0G_0+T_0$ and $Q=mG_0+T'$ in that basis with $T_0,T'$ of order dividing two. At $q$ the relation $2Q=-G$ yields $2(2m+n_0)G_0=0$. Since $2m+n_0$ is odd, the two-primary part of the order of $G_0\bmod q$ is at most two. Now $G=-2mG_0\bmod q$ has odd order. Interchanging the endpoints proves the other assertion.

For every fixed finite Galois extension $K/\mathbf Q$, there is a positive Dirichlet density of rational primes which split completely in $K$ and for which $G$ has even order. Indeed $G$ has infinite order and is Zariski dense in $E_0$ under taking multiples. Apply Perucca's Main Theorem 1 over $K$ with $S=\{2\}$ and prescribed order valuation $1$. Prime ideals of residue degree greater than one contribute density zero. On the degree-one primes the order agrees at all conjugate places, so passage to the rational primes divides the density by $[K:\mathbf Q]$. [A. Perucca, J. Number Theory 129 (2009), 469–476, Main Theorem 1](https://arxiv.org/pdf/0712.2812).

Thus a single even-order pole on each side forces two independent classes in the ordinary unramified quadratic extensions of $F_C$ if $w\ge8$, by the preceding two-descent and the result for the sum of the points. Complete splitting in $\mathbf Q(\zeta_{24},\sqrt[4]3)$ can be imposed simultaneously, as can the congruences $q\equiv1\bmod 2^9P$ to arrange $w\ge9$ for examples with endpoints powers of such primes. The statements concern the actual classes for those curves and the necessary conditions for any exceptional image. In a matched case with $w\ge9$, a comparison curve with $\dim_{\mathbf F_2}\operatorname{Sel}_2(A_b/\mathbf Q)\le1$ rules out these inputs. A fixed finite list of complete-splitting prescriptions does not force the reduction order to be odd.

## Finiteness at a fixed exceptional prime

For each fixed $p>37$ there are only finitely many pairs of coprime positive $p$th-power endpoints $u\ne v$ for which either original point has a rational half. Indeed the smooth projective model of $Y^p=f(a)$ is geometrically connected, since $F$ has simple zeros. Its four simple zeros and two distinct double poles are the only branch points of the cyclic cover over $\overline{\mathbf Q}$; infinity has value $1$. Riemann–Hurwitz gives genus $2(p-1)$. By Faltings's theorem there are only finitely many rational points. Formula (2) then yields finitely many positive ratios and their reciprocals, and coprimality determines the endpoints. This conclusion is ineffective and allows the bound to depend on $p$.

There are also two fixed covers which work uniformly in $p$ for their respective subfamilies. If both endpoints are fourth powers, take $Y^4=f(a)$ after choosing the positive sign as above. Its genus is five, since a double pole contributes two to the ramification divisor. If both endpoints are cubes, use $Y^3=f(a)$, of genus four. Each gives an absolute finite set of possible endpoint pairs with a rational half within that subfamily. These finiteness results concern divisibility of the individual original points. The matched-field and class-group conclusions require their stated square-endpoint and local hypotheses.
