# A finite ordinary-class obstruction to lifting the original two-division line through full three-descent

**Proved.** Use [the compulsory line theorem](R2119-every-width-six-target-contains-the-original-two-division-class-at-a-prime-congruent-to-one-modulo-three.md). Here and throughout the application $p>37$ is any actual exceptional prime congruent to one modulo three. We impose no conditions on the rotation field, the two-division sign, the support or the height. The invariant may be integral. Write $J=a^3/b^p$, $b>0$, and
$$
 s\in\begin{cases}\{p,p^2\}&p\equiv1\bmod9,\\
                  \{2p\}&p\equiv4\bmod9,\\
                  \{2p^2\}&p\equiv7\bmod9.\end{cases}
$$
Write $T$ for the cubic field of a nonzero point of $E[2]$, $D$ for the signed quadratic discriminant of its normal closure, $t=s/b$, $k=D^3t^2$, and
$$
 B:y^2=x^3+k,\qquad B':y^2=x^3-27k,\qquad \phi:B\to B'.
$$
Let $\mathcal R_\phi$ denote the radical of the alternating Cassels–Tate pairing on $\operatorname{Sel}_\phi(B)$, equivalently the image of $\operatorname{Sel}_3(B')$ under $\hat\phi$. It contains the rational Kummer image but can be larger.

## 1. A test on the actual fields

For any cubic field $L$ write $G_L=\operatorname{Cl}(L)/3\operatorname{Cl}(L)$ additively. For a prime $q$ define $P_q(L)\subseteq G_L$ as follows.

* In the completely split case use the set of all three prime classes.
* For $\mathbf Q_q$ times a quadratic field use just the prime of the $\mathbf Q_q$ factor.
* In the totally ramified cubic case use the unique prime.
* In the unramified cubic field case use the empty set.

Define a finite sum of sets by
$$
 Q_L(n)=\sum_{3\nmid v_q n}v_q(n)P_q(L).
$$
This means one choice in each set, multiplied by the stated integer, with empty sum $\{0\}$. An empty summand gives an empty test set.

For the original line $l_E$ the following implication holds:
$$
 0\notin Q_T(2s/b)
 \quad\Longrightarrow\quad
 l_E\not\subset\mathcal R_\phi,\quad
 \dim\mathrm{Sha}(B)[\phi]\ge2,\quad
 \dim\operatorname{Sel}_3(B')\le d+d'-2,                                  \tag{1}
$$
where $d,d'$ are the first and dual isogeny Selmer dimensions. In particular the displayed two-dimensional lower bound needs no finiteness of any Tate–Shafarevich group. Even the image of $l_E$ modulo the divisible subgroup of $\mathrm{Sha}(B)$ is nonzero.

For an integral $J$ and $p\equiv1\bmod9$, suppose 2 and $p$ are nonsplit in the quadratic sign field. In this formulation $T$ has a linear and a quadratic local factor at $p$ by the compulsory line theorem. The class at the linear factor at $p$, if nonzero in $G_T$, gives (1) for **both** actual targets. More generally for any denominator, quotient $G_T$ by the differences of prime classes above completely split $q\mid 2b$ with $3\nmid v_q(2/b)$. For $p\equiv1\bmod9$ it suffices that **none** of the classes in $P_p(T)$ vanish in this quotient. Indeed $0\in Q_T(2/b)$ by the base representation in [the ordinary-class theorem](R2119-ordinary-cubic-ideal-classes-detecting-the-actual-rational-kummer-subspaces-at-width-six.md) (its roots-of-the-cubic proof uses only $[J]=[1/b]$). All choices for $2/b$ coincide in the quotient, and the additional contribution is one or two times a class at $p$.

Every nonzero line $l$ of $\operatorname{Sel}_\phi(B)$ defines a cubic field $L_l$ by its affine action on three letters with sign $\chi_D$. Indeed the extension over the quadratic field is nontrivial by inflation-restriction. The same applies to the dual group with sign $\chi_{-3D}$. On either side, every radical line satisfies
$$
                         0\in Q_{L_l}(2s/b).                                \tag{2}
$$
Let $a,a'$ count the lines passing (2) on the respective sides. Let $u$ be the largest nonnegative integer of parity $d\bmod2$ with $3^u\le1+2a$, and similarly $u'$ for $d',a'$. Such integers necessarily exist. Then
$$
 \dim\operatorname{Sel}_3(B')\le d'+u,\quad
 \dim\operatorname{Sel}_3(B)\le d+u',\quad
 \operatorname{rank}B(\mathbf Q)\le u+u'.                                  \tag{3}
$$
In particular $u=u'=0$ forces $\log\operatorname{den}J\le L(p)/2$ by [the squared local norm bound](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md). These inequalities can be used without deciding global solubility of a single genus-one torsor.

## 2. The exact second descent in the trace plane

We give the details making the ordinary ideal test apply to the radical rather than only the rational subspace. For the general second descent framework see B. Creutz and R. Miller, [*Second isogeny descents and the Birch and Swinnerton-Dyer conjectural formula* (2012)](https://arxiv.org/abs/1105.4018). The identification of the radical is [M. van Beek and T. Fisher, *Computing the Cassels–Tate pairing on 3-isogeny Selmer groups via cubic norm equations* (2018), Introduction, (2)](https://arxiv.org/pdf/1711.02432#page=2) with the two curves interchanged.

Fix a nonzero Selmer line with associated cubic field $L$. We prove the exact equivalence
$$
 l\subseteq\mathcal R_\phi
 \iff
 \exists\,a\in L^\times,\ N a=2t:\quad
     \operatorname{Tr}(a v^3)=0\ \text{in }\mathbf P(L)
             \text{ has points everywhere locally}.                        \tag{4}
$$
Here $\mathbf P(L)$ is the projective plane of the three-dimensional rational vector space $L$.

The first covering is the smooth plane cubic
$$
 C:\quad \operatorname{Tr}U=0,\qquad N U=2t Z^3
$$
in the projectivization of the trace plane plus a scalar coordinate $Z$. Over the splitting field write $u_i$ for the three conjugate linear forms on the trace plane. They sum to zero, and $u_1u_2u_3=2t Z^3$ on $C$. The points $F_i$ at $Z=u_i=0$ are distinct flexes. Smoothness follows at $Z=0$ from the three distinct factors and otherwise from the partial derivative in $Z$.

Indeed put $x_i=-2DtZ/u_i$. Their polynomial is $x^3-Xx^2+4k$ with $X=\sum x_i$. Its Vandermonde divided by $4Dt\sqrt D$ is rational as a function on $C$ since the ordering sign is $\chi_D$. This quotient $Y$ satisfies $Y^2=X^3-27k$. The map to $B'$ has geometric degree three: a general $(X,Y)$ specifies the unordered roots and their orientation, leaving exactly three cyclic labelings. Over the algebraic closure choosing one root identifies the covering with $\phi$, since $x=x_i$, $y=Yx^3/(x^3-8k)$ recover a preimage on $B$ by the isogeny formula. These rational maps extend on the smooth complete curves. The three identifications are permuted by the action on the embeddings of $L$. Their affine torsor therefore has precisely the indicated cohomology line, up to the harmless choice of orientation. The fiber over infinity is the three flexes, since $X$ has its poles there (at $F_i$, $u_i$ vanishes to order three and $Z$ to order one). Their differences generate $B[\phi]$ on the geometric Jacobian of $C$.

A lift to $\operatorname{Sel}_3(B')$ supplies an everywhere locally soluble covering $\pi:Y_0\to C$ geometrically given by $\hat\phi$. To see this directly, twist the factorization $[3]=\phi\hat\phi$ on $B'$ by a cocycle in $B'[3]$. The middle curve is twisted by its image in $B[\phi]$, so it identifies with $C$ over the base. The pullbacks of the three divisors $F_i$ are linearly equivalent over the algebraic closure since $\hat\phi^*$ on the degree-zero Picard group is $\phi$. The common degree-three class is Galois invariant and has a divisor $D_0$ over $\mathbf Q$. Indeed its obstruction in $\operatorname{Br}(\mathbf Q)$ vanishes at every place by the local points on $Y_0$, hence vanishes by Brauer–Hasse–Noether. A line bundle over the base has a rational meromorphic section.

Choose $h_i$ with $\operatorname{div}h_i=\pi^*F_i-D_0$, choosing the first over $L$ by descent of a principal divisor and then taking conjugates. For instance the descent follows by Hilbert 90 applied to the constant ratios. The function $u_i/Z$ on $C$ has divisor $3F_i-\sum_j F_j$. Consequently
$$
                 \pi^*(u_i/Z)=a_i\frac{h_i^3}{h_1h_2h_3}.
$$
The three constants are conjugates of $a\in L^\times$. Multiplying gives $N a=2t$ and adding gives $\operatorname{Tr}(a h^3)=0$. The three functions define a rational map over $\mathbf Q$ to the projective cubic in (4), which extends everywhere since the source is a smooth curve and the target projective. Thus the diagonal cubic has points at all completions.

Conversely the plane cubic $Y_a:\operatorname{Tr}(a v^3)=0$ is smooth, being diagonal with nonzero coefficients over the splitting field. The map
$$
                  [v]\longmapsto [a v^3:Nv]\in C
$$
has no base point and degree three, since it pulls back a hyperplane to three times a hyperplane. It is étale by Riemann–Hurwitz. The pullbacks of the $F_i$ are the hyperplane sections $v_i=0$ as seen by pulling back the tangent sections $3F_i$. Thus the dual of the induced isogeny has kernel generated by the $F_i-F_j$, since its degree is three. After choosing origins geometrically this identifies the isogeny with $\hat\phi$ up to isomorphism on the source. Its composite to $B'$ is geometrically multiplication by three. Consequently this is a three-covering with the prescribed intermediate covering. Explicitly, choose an identification of $C$ with $B$ over $B'$ and identify $Y_a$ with $B'$ over that $B$ using the dual isogeny. The resulting descent cocycle on $Y_a$ is a translation by three-torsion and on $C$ its image under $\hat\phi$. Local solubility gives membership in $\operatorname{Sel}_3(B')$. This proves (4).

## 3. From a lift to ordinary classes

At any finite $q$ choose a local point on $Y_a$ away from the coordinate hyperplanes. This is possible since a smooth local point has infinitely many neighbors and each hyperplane meets the cubic in finitely many geometric points. In $L\otimes\mathbf Q_q$ the element $w=a v^3$ has trace zero. Its component valuations agree with those of $a$ modulo three.

If $q$ splits completely, the least valuation of $w$ occurs at least twice. Hence modulo three the valuation vector of $a$ equals a scalar vector plus $v_q(2t)$ times one coordinate vector. In the linear times quadratic case the vector has the same description with the rational scalar vector $(1,e)$ and the coordinate of the linear factor, as in [the ordinary-class theorem](R2119-ordinary-cubic-ideal-classes-detecting-the-actual-rational-kummer-subspaces-at-width-six.md). At a totally ramified prime its single valuation equals $v_q(2t)$, and at an unramified cubic field prime this norm exponent is divisible by three and the valuation comes from a scalar. Thus passing from $(a)$ to the ordinary class group modulo cubes gives (2). The dual isogeny uses the same argument with $-3D$ in place of $D$, with no change to $2t$.

By the alternating pairing its radical has codimension even. A line outside it pairs nontrivially with another class and both classes survive independently in the Tate–Shafarevich group modulo divisible elements, since rational Kummer classes and divisible elements pair trivially. This proves the assertions about $\mathrm{Sha}$ in (1). The number of lines in a radical of dimension $j$ is $(3^j-1)/2$. Thus the two radical dimensions are bounded by $u,u'$. The isogeny exact sequences in the cited pairing formula, with both rational kernels zero, identify the two full Selmer dimensions with the opposite isogeny dimension plus the corresponding radical dimension. Finally rank is the sum of the dimensions of the rational Kummer images, which are contained in the radicals. This proves (1) and (3).

## 4. Finiteness of the exact test

One can also use (4) as a finite descent. Work modulo $\mathbf Q^\times L^{\times3}$ and retain norm class $[2t]$. This suffices since a rational scalar makes the norm exactly $2t$, and neither scalar multiplication nor multiplication by a cube changes the rational isomorphism class of $Y_a$. For each choice of prime ideals passing (2), let $\mathfrak b$ be their product with exponents $v_q(2t)$. The calculation in §3 gives
$$
                       (a)=c\mathfrak b\mathfrak d^3
$$
for a rational scalar $c$ and a fractional ideal $\mathfrak d$. Indeed one can take products of rational prime powers to remove all scalar valuation vectors. Choose representatives for the finitely many classes of $\mathfrak d$ solving $3[\mathfrak d]=-[\mathfrak b]$ in the full class group. Generators of $\mathfrak b\mathfrak d^3$ need only be varied by units modulo cubes. This exhausts all possible $a$ up to the stated equivalence. Away from 3, the discriminant of $L$ and the support of $2t$, each retained cubic admits a locally unit coefficient after removing scalars and local cubes. It then has smooth reduction by étale diagonalization. The finite-field genus-one bound gives a point, lifting by smoothness. Thus (4) requires only the remaining finite set of local tests and the real place. There is no assertion that a lift to the radical guarantees rational solubility.
