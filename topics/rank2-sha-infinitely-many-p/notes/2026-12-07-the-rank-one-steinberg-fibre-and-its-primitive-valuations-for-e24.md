# A rank-one fibre of the original $E_{24}$ unit and its primitive divisors

Let $E':y^2=x^3-648$ and use $U,W,h$ and the signed primitive multiplicities $m_T$ of [the level-eighteen return](2026-12-07-the-positive-return-from-a-primitive-level-eighteen-function-for-e24.md). For any rotation-invariant $F$ write $[F](P)=\prod_T F(P-T)^{m_T}$. This operation keeps all $2592$ primitive marks. Write $U_R(P)=\prod_{\epsilon\in\mu_6}U(P-\epsilon R)$.

## The exact Steinberg fibre

Set $h=(9-8W)(1-W)/W$. For $E_{108}:y^2=x^3+108$, let $R_0=(6,18)$, and transport $R_0$ to $R$ on $E'$ by any fixed scaling of ratio $\eta$, $\eta^6=-6$. The whole orbit $\mu_6R$ is independent of this choice. The two identities of rational functions on the original curve are
$$
 [h]=U^{12},\qquad [1-h]=U^5 U_R.                                  \tag{1}
$$
Indeed $1-h=-(4W-3)(2W-3)/W$. The points with $W=3/4$ are the six points of $E'[3]\setminus E'[\delta]$, and their six translates of $U$ have product $1$ by the $\delta$ norm. The other root $W=3/2$ is $W(R_0)=18^2/6^3$. The poles of $1-h$ consist of the three nonzero binary points with order two and the two nonzero $\delta$-division points with order three. Convolution against $m$ gives $5m$ from these pole terms, by the two small vanishing divisor sums. This proves the second equality up to a scalar, which is $1$ at $O$ because $m_{-T}=-m_T$ and $U(-P)=1/U(P)$. The first follows from the Lattès identities [in (9)](2026-12-07-one-rational-elliptic-unit-for-both-e24-tame-angles.md). The curve carrying $R_0$ has rank one and no rational torsion, as recorded in the rows $432\,b\,1$ for $x^3-4$ and $432\,b\,2$ for $x^3+108$ in [Cremona's curve data](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.00000-09999).

There is also a fibre with two fixed higher-rank markings. At $A=(9,9)$ on $E'$ one has $W=1/9$, and at $(2,9)$ on $E_{73}$ one has $W=81/8$. The product of these two $W$ values is $9/8$, so their common $h$ value is $584/9$. If $B$ is the transported second point, the same divisor calculation gives
$$
 [h-584/9]= U^5 U_A U_B.                                           \tag{2}
$$
For a self-contained rank lower bound on $E_{73}$, take $P=(2,9)$ and $Q=(-4,3)$. At $5$ and $11$ the roots $r=3,5$ of $x^3+73$ give the usual two-descent characters on the good reductions, evaluating the square class of $x-r$ off the rational two-torsion point. The two sign-bit rows on $(P,Q)$ are $(0,1)$ and $(1,1)$. Thus any integral relation has even coefficients; dividing by two and repeating is valid since $E_{73}(\mathbf Q)[2]=0$. The points are independent. Equation (2) concerns the given marked functions; it does not supply a new usual Selmer inequality on either curve.

## A complete torsion-fibre test

No nonzero finite $c\in K=\mathbf Q(\sqrt{-3})$ has a wholly torsion fibre under $h$. Indeed $h=8W-17+9/W$; its two $W$ values have product $9/8$ and each has degree at most two over $K$. For a torsion point with annihilator ideal $\mathfrak f$, the Weber ray theorem gives $[K(W):K]\ge\varphi(\mathfrak f)/6$ since $K$ has class number one and six units. Here $W$ differs by a rational fractional linear change from the usual Weber coordinate on the sextic twist. See [Bourdon–Clark, Theorem 2.8](https://msp.org/pjm/2020/305-1/pjm-v305-n1-s.pdf#page=53). Consequently $\varphi(\mathfrak f)\le12$. The possible prime factors are $2,\delta$, primes above $7$ and primes above $13$. The allowed powers have binary exponent at most two, $\delta$ exponent at most two, and split exponents at most one. Combining the factors with $\varphi(\mathfrak f)\le12$ gives rational orders dividing at least one of $4,6,7,13,21$.

In the untwisted model $y^2=x^3+1$, remove powers of $x$ and $2y$ from the division polynomials for these five integers and transform the remaining polynomials in $x^3$ by $x^3=1/(W-1)$. Include $W(W-1)$ for the binary values and $O$. The [exact finite-field certificate](../scripts/e24-radial-unit-torsion-fibres.js) gives degree $118$ for the product $D$ modulo $71$ and
$$
 \gcd\big(D(w),w^{118}D(9/(8w))\big)=(w-1)(w-9/8)\quad\bmod71.
$$
Both roots are simple in this gcd. The finite $W$-values in the five division sets have good integral reduction at $71$, as all torsion orders in the computation are prime to $71$ and the $\delta$-poles stay disjoint. The leading coefficients in the substitution are $71$-units (equivalently check them in the division recurrence). A common characteristic-zero root must thus lie in the displayed pair: both already have characteristic-zero lifts $1,9/8$ in the common product, and the gcd has degree at most two in characteristic zero. They lie over $h=0$. In particular a multiplicative positive trace of $1-c h$ with $c\in K^\times$ must retain a non-torsion zero. Its primitive torsion shifts cannot cancel such a zero against a pole.

## Global valuation on the moving factor

For every sufficiently large inert prime $p$, both tame characters $a=1,p$ of the **translated factor** $U_R(S)$ are nondivisible by $p^2$ in the global multiplicative group with the unramified quadratic coefficient ring. Here $S$ is any generator of $E'[p]$ over $\mathcal O_K/(p)$, and $e_a=(p^2-1)^{-1}\sum_\alpha\widetilde\alpha^{-a}\sigma_\alpha$ with $\sigma_\alpha S=[\alpha]S$, $\widetilde\alpha$ the Teichmüller lift. One fixed number field suffices for the entire assertion before adjoining $E'[p]$.

Take $F=K(E'[72],\eta)$. Its elliptic curve $E'$ has integral equation, endomorphism ring $\mathcal O_K$ over $F$ and the point $R\in E'(F)$ is of infinite order. Streng defines $B_\beta$ by $x([\beta]R)\mathcal O_F=A_\beta B_\beta^{-2}$, and the ideal-indexed $B_\mathfrak a$ agrees with this for principal ideals. His Main Theorem supplies a primitive prime ideal $\mathfrak l$ of $F$ for each sufficiently large index $(72p)$: it divides $B_{(72p)}$ and no $B_\mathfrak b$ unless $(72p)$ divides $\mathfrak b$. All these index ideals are invertible in the maximal order. At good reduction this says precisely $\operatorname{Ann}_{\mathcal O_K}(\bar R)=(72p)$. The finite set of bad primes and primes where the marked functions have bad vertical reduction may be excluded, since a fixed prime has at most one primitive index. Also $\mathfrak l\nmid p$: the inert good reduction in characteristic $p$ is supersingular and has no nontrivial geometric $p$-division point. See [Streng, Algebra & Number Theory 2 (2008), pp. 183–184, Main Theorem](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf).

Use the integral valuation $\nu=v_\mathfrak l(B_{(72p)})>0$. Its bound is normalized in the fixed ground field $F$. The logarithmic height of $x([72p]R)$ is $2(72p)^2\widehat h(R)+O_{E'}(1)$; hence $2\nu\log N\mathfrak l\le [F:\mathbf Q]\, h(x([72p]R))=O_F(p^2)$. All endomorphisms are defined over $F$, so $\mathcal O_K\bar R\subset E'(\mathcal O_F/\mathfrak l)$ has $5184p^2$ elements. The Hasse bound gives $\log N\mathfrak l\ge 2\log p+O(1)$, whence $0<\nu<p^2$ for every sufficiently large $p$.

Write $\bar R=J+\bar S$ in its $72$-primary and $p$-primary components. The former is primitive as an $\mathcal O_K/(72)$-generator; the latter is nonzero. After a choice of place over $\mathfrak l$, lift $\bar S$ to $S$. Changing $S$ only changes either projected coordinate by a unit. The extension $F(E'[p])/F$ is unramified at $\mathfrak l$ and has group $(\mathcal O_K/(p))^\times$: away from a finite set $F$ is unramified above $p$ and the full tame group already acts on $E'[p]$ by inertia. For $\alpha\in(\mathcal O_K/(p))^\times$ the valuation of $U_R([\alpha]S)$ can be nonzero only if $\alpha=\epsilon$ for some $\epsilon\in\mu_6$, by comparing the $p$ components of $[\alpha]\bar S-\epsilon\bar R$. For $\alpha=\epsilon$ exactly one factor meets a primitive mark, namely $-\epsilon J$. Its valuation is $m_{-\epsilon J}\nu$. Indeed $[72p]$ is étale at this place, and multiplying the difference from the marked lift by $[72p]$ gives $-\epsilon[72p]R$ without changing the order of the formal parameter. It follows that
$$
 v_{\mathfrak l}\big(e_a U_R(S)\big)=
 \frac{\nu}{p^2-1}\sum_{\epsilon\in\mu_6}\epsilon^{-a}m_{-\epsilon J}
 \quad(a=1,p).                                                     \tag{3}
$$
Each sum is $6$ times a sixth root of unity, since $m$ consists of the two primitive sixth characters with coefficients one. This proves the asserted global nondivisibility for both characters. The valuations in (3) are also **exactly** the valuations for $e_a[1-h](S)$: in (1) the factor $U(S)^5$ is a unit at this good prime, because a nonzero $p$-division point stays disjoint from the primitive $72$-marks. Thus the new ramified factor occurs on both sides of (1). Detecting $U(S)$ itself at this place would require its power residue, which (3) does not determine.

Finally, for the actual $p$-local Frobenius quotient $\mathcal V_F(P)=p^{-1}\log(F([-p]P)/F(P)^{p^2})$, logarithmic additivity gives
$$
 \mathcal V_{U_R}(P)=\sum_{\epsilon\in\mu_6}\mathcal V_U(P-\epsilon R)
 +p^{-1}\log\frac{U_R([-p]P)}{U_{[-p]R}([-p]P)} .
$$
At the $p$-division point $S$ the last ratio equals $1$, because $U_R(O)=U_{[-p]R}(O)=1$. For all sufficiently large inert $p$, $R$ stays disjoint modulo $p$ from the fixed primitive $72$-marks (exclude the finitely many divisors of the appropriate fixed differences). Consequently the same complete original Frobenius quotient, including every Faber term to the given precision, computes the fixed shifted sum here. The second-order nondivisibility in (3) is at a place away from $p$. Neither this local identity nor (3) proves nondivisibility of the original global unit.
