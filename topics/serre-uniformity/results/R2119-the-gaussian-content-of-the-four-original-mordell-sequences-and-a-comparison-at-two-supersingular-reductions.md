# The Gaussian content of the four original Mordell sequences and a comparison at two supersingular reductions

Write $M=\mathbf Q(\sqrt{-3}), I=\mathbf Q(i)$. For the two actual rational marked pairs of [the inherited-contact theorem](R2119-inherited-contacts-and-simultaneous-kummer-extensions-for-two-rational-cm-marks.md) let $z=J/1728$. On fixed good characteristic-zero normalizations the two quotient functions are $z=-x_M^3$ on $y^2=x^3+1$ and $z=x_I^2$ on $y^2=x^3-x$. On rational twists $B_M:y^2=x^3+c$ and $B_I:y^2=x^3-d'x$, respectively, they are $z=-x^3/c$ and $z=x^2/d'$. Write $R_M,R_I$ for the actual points. The order of the pole at the origin is six or four, respectively. For a nontorsion rational point its rational content is the largest positive integer $m$ for which it is an $m$-multiple of a rational point. This exists by Mordell–Weil; all assertions on $m$ also apply to any exact divisor of the point in this sense.

* On **any one fixed rational sextic twist and fixed nontorsion rational point** $G$, take $J_r=1728z_M([r]G)$, with $r$ any positive integer. At every nonspecial invariant use its actual rational Gaussian marked pair. Its rational content satisfies $m_I(J_r)=o_G(r)$ as $r\longrightarrow\infty$. The finiteness proof is ineffective. It requires neither an exceptional prime nor a missing rotation character.
* In particular, for all four original perfect powers $B_r(G_d)=Z^p>1,\ d=19,43,67,163$, with $r,p$ prime, if $r\le Dp$ for fixed $D$, their actual Gaussian mark is $p$-primitive for all sufficiently large $r,p$. This includes $r=p\equiv11\bmod12$, with both CM fields inert, and uses no conditional height bound. In this last row the Gaussian conclusion is already effective for $p>2^{128}$. The numerical estimate has a different proof using both supersingular reductions and two exact rational doublings.
* For arbitrary varying original rational $J$, if both marked points are globally divisible by $m_M,m_I$, and $J$ ranges over a sequence of distinct nonspecial values, then

$$
                h(J)/\min(m_M^2,m_I^2)\longrightarrow\infty .
\tag{1}

$$
The assertion means that each bounded-ratio alternative contains only finitely many $J$. It does not supply a logarithmic rate. The last section gives the division-field consequences for the four original curves including all their true poles.

## 1. Three classes on the same invariant

Let $\widehat h_L(z)$ be the canonical height of the Lattès doubling on the indicated quotient line, normalized to differ by a bounded absolute amount from $h(z)$. Equivalently it is $6\widehat h_{\rm ell}(P)$ or $4\widehat h_{\rm ell}(P)$, respectively. This follows from the fixed $x$-height comparison and doubling, and is independent of the twist by transport over its isomorphism field. It scales by $m^2$ for the corresponding multiplication-by-$m$ rational map on the quotient. In particular, if $R_L=[m]S$ then $z_0=z_L(S)$ is rational and

$$
                     h(z_0)\le h(z)/m^2+C .
\tag{2}

$$
Quotient branch points correspond to torsion. Torsion marks on rational twists give only finitely many $z$ since fixed normalized points have degree at most six and canonical height zero. They cause no difficulty for a sequence of distinct invariants.

In the first assertion $h(z_M([r]G))=6r^2\widehat h_{\rm ell}(G)+O(1)$. If $m\ge\epsilon r$, (2) leaves a finite list of rational $z_0=z_I(S)$. The squareclass of nonzero $z$ on this very same Gaussian twist equals $[1/d']_2=[z_0]_2$; this holds even for even $m$. On the fixed Mordell twist the two identities

$$
                    z=-x^3/c,\qquad z-1=-y^2/c
\tag{3}

$$
fix $[z]_3$ and $[z-1]_2$. Conversely, for (1), (2) bounds both preimages. The values $z_{M,0}$ and $z_{M,0}-1$ determine precisely the two classes in (3) for their own twist. Thus both arguments give only finitely many triples $([z]_2,[z]_3,[z-1]_2)$.

Choose a representative $a$ of the simultaneous classes modulo sixth powers. Such a representative exists for each compatible pair, since the map from $\mathbf Q^\times/\mathbf Q^{\times6}$ to the square and cube quotients is an isomorphism by coprimality. For example with square and cube representatives $s,c_0$ one can take $a=s^3c_0^4$. Choose a representative $b$ of the squareclass of $z-1$. All these rational invariants yield rational points on

$$
                     b v^2=a u^6-1,\qquad z=a u^6 .
\tag{4}

$$
The polynomial on the right has six distinct roots in characteristic zero and leading coefficient $a\ne0$. Its smooth projective double cover is geometrically connected, ramifies at those six finite points and has genus two. Faltings' finiteness theorem for rational points gives finitely many $z$ for each triple. See [G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, Invent. Math. 73 (1983), 349–366](https://doi.org/10.1007/BF01388432). Since $h(z_M([r]G))$ tends to infinity this proves the first assertion and (1). The earlier [R1327](R1327-original-fixed-two-division-sign-and-cube-class-genus-two.md) used a different genus-two curve, arising from failure of surjectivity at four. Here the third class is obtained from a genuine small Gaussian division point, with no defect of the mod-four representation required.

For the four original sequences [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) and [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) identify the actual $R_M$ with $\pm[r]G_d$ on $M_d:y^2=x^3+(3d)^3$ up to the rational change of scale. In terms of $J$ the two fixed classes are $J\in\mathbf Q^{\times3}$ and $J-1728\in-d\,\mathbf Q^{\times2}$, since $J=(-4x([r]G_d)/d)^3$ and $J-1728=-64y([r]G_d)^2/d^3$. For $r\le Dp$, take $\epsilon=1/D$. A bounded nonzero $r$ and $Z>1$ allow only finitely many $p$. This proves the asserted Gaussian primitiveness at every coefficient-prime congruence. In particular it does not rely on the split endomorphism in the [independent split-index theorem](R2119-the-exact-pole-multiplicity-and-an-independent-split-index-on-the-two-rational-cm-marks.md).

## 2. An effective same-index estimate in the doubly inert case

In the rational coordinate $z$ the two degree-four maps, by the ordinary elliptic duplication formulas, are

$$
 F_M(z)=\frac{z(z+8)^3}{64(z-1)^3},\qquad
 F_I(z)=\frac{(z+1)^4}{16z(z-1)^2}.

$$
Represent $z=X/Y$ with primitive integer coordinates. The homogeneous pairs have the numerators displayed and second entries $64Y(X-Y)^3,\ 16XY(X-Y)^2$, with their first entries $X(X+8Y)^3,\ (X+Y)^4$. The absolute homogeneous resultants are $2^{24}3^{18}$ and $2^{24}$. Indeed the first numerator is monic with roots $0,-8,-8,-8$ and the second is monic with all roots $-1$. Substitution in the corresponding denominator at $Y=1$ gives these products, and no numerator has a root at infinity. The gcd of the two polynomial values on a primitive pair divides the resultant: the two homogeneous Bézout identities give resultant multiples of pure powers of $X$ and $Y$, which are coprime at each prime.

At the real place normalize $\max(|X|,|Y|)=1$. For $M$, if $|Y|<1/16$ then $|X(X+8Y)^3|\ge1/8$. If $|Y|\ge1/16$ and $|X-Y|\ge1/32$, the second coordinate has size at least $1/8192$. In the remaining case both $|X|,|Y|> 15/16$ and $|X+8Y|\ge9|Y|-|X-Y|>1$. For $I$, either $|X+Y|\ge1/4$, or both $|X|,|Y|\ge3/4$ and $|X-Y|\ge3/2$. The lower bound is $1/256$. Upper bounds on the coordinate norms are $729$ and $64$. Consequently

$$
 |h(F_L z)-4h(z)|<C_L,\qquad C_M=47,\quad C_I=23.

$$
For every $j\ge0$,

$$
 \left|\widehat h_L(z)-4^{-j}h(F_L^{j}z)\right|
 \le C_L/(3\cdot4^j),\qquad
              |\widehat h_M(z)-\widehat h_I(z)|<24 .
\tag{5}

$$

At the four original fixed generators $z_d=-X_d^3$, where $X_d=8,80,440,53360$ from R1337. For $j=2$ the bit lengths of the larger absolute primitive homogeneous coordinate are

$$
\begin{array}{c|rrrr}
X_d&8&80&440&53360\\ \hline
F_M^2&80&236&354&686\\
F_I^2&144&304&422&754
\end{array}

$$
A reproducible integer procedure starts with $(X,Y)=(-X_d^3,1)$; on each of the two steps apply the homogeneous pair above and divide both entries by their positive gcd. For the maximum $v$ the tabulated integer $b$ is characterized by $2^{b-1}\le v<2^b$. Thus (5) gives, uniformly in these four cases,

$$
        \widehat h_M(z_d)<686\log(2)/16+47/48<31,\qquad
        \widehat h_I(z_d)-\widehat h_M(z_d)>
                  63\log(2)/16-70/48>1 .
\tag{6}

$$

Suppose now $r=p\equiv11\bmod12,\ p>2^{128}$. At the original field of definition $M_d$ is good supersingular with trace zero. Every rational reduction there is sent by $[p]$ to its negative. Hence $z=z_M([p]G_d)\equiv z_d\bmod p$, and $z,z-1$ are units: the fixed integers $X_d$, $X_d^3+1$, and $6d$ are all positive and smaller than $p$. In a minimal equation for the original curve the equality $v_pJ=v_p(J-1728)=0$ gives $v_p\Delta=3v_pc_4=2v_pc_6$, so $v_p(\Delta/c_4)$ is a multiple of four. The actual Gaussian twist therefore has a good rational model at $p$, as in the local-digit theorem. Since $p\equiv3\bmod4$, its trace is zero: in the quadratic-character sum for $x^3-d'x$ the terms at $x,-x$ cancel. On the Mordell side trace zero also follows from the bijective cube map. These arguments apply to the actual twists without any choice of a global common marking.

If $R_I=[p]S$, put $z'=z_I(S)$. In the good Gaussian model the quotient map is defined at the integral reduction, including its projective value at $O$; its value on $[p]\bar S=-\bar S$ equals its value on $\bar S$. Thus $z'\equiv z_d\bmod p$ in $\mathbf P^1$. Moreover

$$
       |\widehat h_I(z')-\widehat h_M(z_d)|<24/p^2,
       \qquad h(z')<31+23/3+24/p^2<40 .

$$
Two distinct rational points of $\mathbf P^1$ with the same reduction at $p$ satisfy $\log p\le h(z')+h(z_d)+\log2$, by their nonzero integral cross determinant. Here $h(z_d)\le3\log53360<33$, so $p>2^{128}$ forces $z'=z_d$. Inequality (6) contradicts the displayed bound. This effective threshold concerns rational division of the Gaussian mark and does not require a numerical conductor or a search over exceptional primes.

## 3. Both true poles and the coefficient prime in the division fields

Throughout this section $r,p$ are primes from the original prime-index reduction, and $r\le Dp$ for a fixed $D$.

At each rational prime $q$ of the true denominator $D_J=\operatorname{den}J$, the fixed $M_d$ is good and $\bar G_d$ has exact order $r$, by the original denominator criterion and the integral generator. Here $q\nmid6dp$; the true Tate congruence gives $q\ge2p-1$ and the finitely many bad primes of the fixed curves may be removed at the outset. The actual Gaussian marked curve is potentially good at every prime; in any good normalization its mark is formal at such $q$. Indeed $z=x_I^2$ has a pole on the fixed model only at $O$.

Take $F=\mathbf Q(\zeta_{12})$. When $r\ne p$ use the two actual marks $P_M=R_M=\pm[r]G_d,\ P_I=R_I$, both globally $p$-primitive by §1 and the generator theorem. When $r=p$, use $P_M=G_d,\ P_I=R_I$, both again globally $p$-primitive. With $e=0$ in the first case and $e=1$ in the second, put

$$
     F_b=F(M_d[p^{b+e}],B_I[p^b]), \qquad b\ge1.

$$
Over $F_b$ adjoining $p^b$-divisions of the two points gives Galois group $(\mathbf Z/p^b)^4$, unramified outside $p$, split at every prime above $D_J$. Indeed the two independent residual translation modules and their full higher lifts are the ones proved in §4 of the inherited-contact theorem, using the two inequivalent residual rational CM representations and rational $p$-primitiveness. Enlarging the torsion bottom by one prescribed layer preserves the full first translations: over $F$ the entire torsion bottom is abelian, whereas neither translation module admits a trivial quotient for $G_F$. Equivalently their commutators with a nontrivial Cartan scalar are surjective. Nakayama gives the indicated full higher translations as in the parent proof. Over this torsion bottom the potential good model at primes away from $p$ is good; finite inertia acts faithfully on residual prime-to-residue-characteristic torsion for $p>37$, and prime-to-residue-characteristic division of an integral section is finite étale.

For the splitting assertion, the Gaussian formal mark has a unique formal $p^b$-division locally at $q\ne p$. In the first case $R_M$ is also formal. In the second, $\bar G_d$ has order $p$; the extra $p^{b+1}$-torsion in the bottom contains rational residue preimages under $[p^b]$ of every point of order $p$. Lift such a torsion point and apply formal $[p^b]$-invertibility to the remaining difference. This pays the extra layer when switching from the original mark to its fixed generator. A local full split of $G_d$-division over the unaugmented bottom has not been assumed.

At $p\equiv11\bmod12$ in the unit branch $v_pJ=v_p(J-1728)=0$, the ordinary conclusions of [the local-digit theorem](R2119-the-two-local-digits-and-ordinary-division-extensions-at-an-original-unit-invariant.md) now apply at every $b$, with the above enlarged $F_b$ if $r=p$. That paper proves strict integral formal-group comparison over $\mathbf Z_p$ for the two trace-zero CM good curves using the same Lubin–Tate uniformizer $-p$; both rational residue group orders are $p+1$. Thus the first point with the smaller local division depth can be adjoined to $F_b$ to kill all local ramification of the other division extension. Over this first field the resulting ordinary class quotient $(\mathbf Z/p^b)^2$ splits over $pD_J$. When $r=p$, the branch is automatically a unit for all sufficiently large $p$ as in §2; moreover the [supersingular residual-prime theorem](R2119-the-supersingular-residual-prime-and-the-elliptic-wieferich-alternative.md) gives $v_p(B_{p+1}(G_d))=1$. Since $[p+1]G_d$ then has formal parameter of exact depth one, $G_d$ itself may always be taken first.

Alternatively adjoin to $F_b$ the $p^b$-torsion and one $p^b$-division of the reference $S_c$ in (2) of the local-digit theorem. Choose $c=1$ or $2$ with cube class different from that of the coefficient $(3d)^3$ of $M_d$, so $c=2$ always works. Its residual module is independent of the two actual ones by the proof there, and the local depth-one reference contains both local division fields. The resulting ordinary class quotient has full group $(\mathbf Z/p^b)^4$, split above $pD_J$. None of these class groups is assumed to vanish. When $r\ne p$, the local unit premise was only needed for the ordinary assertions; the first field statement and global Gaussian primitiveness require no such premise.

## Exact integer certificate for the four fixed inputs

This Python 3 code reproduces the two rows using only integer arithmetic; it does not enumerate coefficient primes. The same eight bit lengths were independently evaluated with arbitrary-precision integers during the derivation.

```python
from math import gcd

def bits(source, family):
    x, y = -source**3, 1
    for _ in range(2):
        if family == "M":
            a, b = x * (x + 8*y)**3, 64*y*(x-y)**3
        else:
            a, b = (x+y)**4, 16*x*y*(x-y)**2
        g = gcd(a, b)
        x, y = a//g, b//g
    return max(abs(x), abs(y)).bit_length()

sources = (8, 80, 440, 53360)
assert [bits(s, "M") for s in sources] == [80, 236, 354, 686]
assert [bits(s, "I") for s in sources] == [144, 304, 422, 754]
```
