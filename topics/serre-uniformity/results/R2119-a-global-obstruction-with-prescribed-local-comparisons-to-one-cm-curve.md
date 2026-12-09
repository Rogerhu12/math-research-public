# A global obstruction with prescribed local comparisons to a single CM curve

Let $S$ be any finite list of rational primes. There are arbitrarily large primes $p$, and for each such $p$ infinitely many non-CM rational invariants $J$, with all the following properties. Write $K=\mathbf Q(\sqrt{-2})$.
1. The complete positive denominator of $J$ is $(q\ell)^p$. The prime $q$ is inert in $K$ and $q\equiv-1\bmod p$. The prime $\ell$ splits in $K$ and $\ell\equiv1\bmod p$. Both Tate parameters are actual rational local $p$-th powers.
2. At every place of $S\cup\{p,q,\ell\}$, the projective $p$-torsion representation of the curve of invariant $J$ agrees, up to conjugacy, with that of the *same* rational curve

$$
                   A:\ y^2=x^3-30x+56,\qquad j(A)=8000.

$$
At $p$ the source model has good supersingular reduction with $p\nmid J(J-1728)$. At each place of $S\cup\{p\}$ the invariant can in addition be taken arbitrarily close to 8000 in the given local topology. The local matches include the actual Galois actions, not only the traces of selected good Frobenius elements.
3. The residual representation cannot have a nonsplit Cartan-normalizer containment with rotation field $K$ at $p$. This follows from a single nonzero local pairing of Kummer classes of rational points. Every proposed nonsplit Cartan-normalizer prime greater than 37 for this invariant must equal $p$, by the order of either denominator pole. The pairing excludes precisely the indicated rotation field at $p$.

In (2) it is the projective local isomorphism or, equivalently here, equality of local representations up to quadratic twisting and choice of basis that is required at the two poles. The statement concerns comparison at *any prescribed finite list* and every actual pole, and does not assert simultaneous comparison at all rational primes. The invariants can also be chosen without any rational prime-degree isogeny, as proved in §5.

## 1. The parameters and the two rational points

Use the conic $t^2+1=2s^2$ and put

$$
 H_1=\frac{t^4+t^2+1}{t^2(1+t^2)},\quad F(X)=(2X-3)^2(X+3),\quad
 V=\frac{H_1^3}{F(H_1)},\quad A_0=\frac{8000}{6912}=\frac{125}{108}.

$$
Here $H_1+3=2((2t^2+1)/(2ts))^2$. For another rational $h$ put $H=2h^2-3,\ U=H^3/F(H)$. The quotient $F(H)/F(H_1)$ is a rational square, with either square root denoted by $\eta$. Given $Z$, set

$$
\begin{split}
 Y&=\eta\frac{1-Z}{1+Z},\qquad
 b=\frac{1-H-Y^2(1-H_1)}{H^3-Y^2 H_1^3},\\
 J&=1728\,\frac{U(1+Z)^2-V(1-Z)^2}{Z}.
\end{split}

$$
Direct substitution gives $J=6912/(4+27b)$. We always omit degenerate values. On $C:g y^2=f(x)=x^3+bx+b^2$, with $g=f(-bH_1)$, one then has the rational point $R=(-bH,Y)$. Its companion $B:-2g y^2=f(x)$ has the rational point $Q=((1+t^2)bH_1,2s^3)$. The source $E_0:y^2=f(x)$ has invariant $J$, so $C$ and $B$ have the same projective representations as $E_0$. The equation $J=8000$, with $z=(1-Z)/(1+Z)$, reduces to

$$
                       z^2=\frac{U-A_0}{V-A_0}.                              \tag{1}

$$

## 2. The coefficient primes and the local parameters on the conic

Put $T_*=(-1+3/\sqrt2)/2>0,\ t_*=\sqrt{T_*}>0,\ s_*=\sqrt{(1+T_*)/2}>0$. Then $H_1(t_*)=15/7$ and $6912V(t_*)=8000$. In the compositum of the normal closure of these numbers and $\mathbf Q(\mu_8)$, take rational primes with Frobenius conjugate to complex conjugation. By Chebotarev there are infinitely many. They satisfy $p\equiv7\bmod8$; choosing a prime with the specified complex conjugation itself as its Frobenius gives $t_*,s_*\in\mathbf Q_p$, since those real algebraic numbers are fixed and the completion is unramified. Take $p>\max(2000,S)$, omitting all ramified primes. On the rational conic we will prescribe $t,s$ arbitrarily close to these two values at $p$, and use $Z$ arbitrarily close to $-1$ there. As a result $J$ is arbitrarily close to $6912V(t_*)=8000$ at $p$. The parameter $h$ used below stays near a fixed nonsingular value at $p$.

At all places of $S\cup\{2,3,5,7,11,17\}$, choose conic and $h$ conditions that give a solution of (1) with $Z=(1-z)/(1+z)$ a local unit. The dyadic solution will have $Z\equiv-1\bmod8$. Here are the details, which also ensure the conditions needed to prescribe $h$ by choosing a prime. Use $t,s$ sufficiently close to $7,5$ at $2,3,5,7,11,17$. At these central values

$$
 H_1=2451/2450,\qquad V=2451^3/(2448^2\,99^2).

$$
Set $L=2^p$, and from now on set $h=3(q+L)/(2(q-L))$ with $q$ an odd prime to be chosen.

* At 2 write $m=2h$. For every odd $q$, $m=3(q+L)/(q-L)$ is odd, is arbitrarily 2-adically close to 3 as $p$ grows, and $v_2(m^2-9)=p+2$. Since $2H=m^2-6\equiv3\bmod8$ and $F(H)=2h^2(2H-3)^2$, $U$ has even valuation with unit squareclass 3, and $v_2U=-2-2v_2(m^2-9)$. For $t,s$ close to $7,5$, $v_2V=-8$ and $2^8V\equiv3\bmod8$. Subtracting $A_0$, of valuation $-2$, changes neither squareclass. Equation (1) has a solution with $v_2z$ large negative. Thus $Z=(1-z)/(1+z)\equiv-1\bmod8$.
* At $3,11,17$ take $q$ sufficiently close to $L$, making $h$ large locally and $U$ close to $1/4$. At 3 the quotient in (1) has valuation two and unit residue 1: $3^3(1/4-A_0)=-49/2\equiv1\bmod3$, $3^5V\equiv1\bmod3$. At 11 and 17, $v(V)=-2$; the residue of $(1/4-A_0)/(v^2V)$ is respectively $9\bmod11$ and $1\bmod17$, using $1/4-A_0=-49/54$. Each ratio is a nonzero square. In all three cases the root gives a unit $Z$.
* At 5 impose $q$ sufficiently close to $-L$. Then $h$ is small, $h^2U\to-1/6\equiv4\bmod5$, and $V-A_0\equiv4\bmod5$. The ratio is a square of large negative valuation, giving a unit $Z$.
* At 7 one has $v_7(V-A_0)=2$: $V-1/4=27(H_1-1)/(4F(H_1))$ has valuation four, and $v_7(1/4-A_0)=2$. Near $h=\sqrt2\in\mathbf Q_7$, $H=1$ and $U=1/4$; $dU/dh$ is a unit there since $4U-1=27(H-1)/F(H)$. Hensel's lemma gives $h$ for which $U=A_0+4(V-A_0)$. Values sufficiently close give (1) with $z\equiv2\bmod7$ and $Z$ a unit. Here $h\bmod7$ avoids $0,\pm3/2$.
* At the remaining primes $v\in S$, we need solutions modulo $v$ with $h\ne0,\pm3/2$, finite nonzero $V-A_0$, $U$ finite, $z\ne0,\pm1$. At $v\notin\{2,3,5,7,11,17,71,311,1823\}$ set $(t,s)=(7,5)$ locally. The numerator of $V-A_0$ at this parameter, before cancelling, is

$$
 108\cdot2451^3-125\cdot2448^2\,99^2
    =-2^2\,3^6\,7^2\,71\cdot311\cdot1823 .

$$
For $v\ge97$ the square-root cover (1) as a function of $h$ has genus two. The square factors in $108F(H)$ may be removed, leaving the degree-six polynomial $-392H^3+3375H-3375$ with $H=2h^2-3$. The cubic discriminant is $2^5 3^{12}5^6 7^2$, and its value at $-3$ is $-2916$, so the sextic is separable here. At most 26 points are lost above $h=0,\pm3/2,\infty$, the six zeros of the polynomial, and $z=\pm1$ (the equation $U=V$ has degree at most six). The Weil bound $v+1-4\sqrt v>26$ supplies an allowed point. The following table gives $(t,s,h,z)$ for the remaining good residues, including the three primes where the displayed numerator vanishes. Entries are residues modulo the prime.

$$
\begin{array}{c|rrrrrrrrrr}
v&13&19&23&29&31&37&41&43&47&53\\
h&2&1&3&2&3&8&3&2&1&1\\
z&4&8&3&13&14&14&14&17&8&23\\ \hline
v&59&61&67&73&79&83&89\\
h&6&3&1&3&2&2&3\\
z&20&7&32&23&13&9&37
\end{array}

$$
In this table $t=7,s=5$. At $71,311,1823$ take respectively $(2,40,8,57),(2,182,3,177),(4,1616,3,1058)$. A simple square root $z$ lifts after any sufficiently accurate lift of $(t,s,h)$. In every one of these cases $q=L(2h+3)/(2h-3)$ is a unit at $v$, so a congruence on $q$ enforces the requisite $h$-neighborhood.

Weak approximation on the rational conic gives a single rational $t,s$ satisfying the specified conditions, choosing $t,s$ as close to $7,5$ at 11 as necessary below. We can and do avoid the finitely many bad rational parameters. Conditions on the prime $q$ at this stage are all nonzero residue progressions at fixed places.

## 3. Choosing the two denominator primes

Fix the conic parameter from §2. Require $q\equiv5\bmod8$, $q\equiv-1\bmod p^k$ with $k\ge2$ arbitrarily large, and the local progressions of §2 at all other prescribed places. At every odd denominator prime of $V$ outside those places, require $q$ sufficiently close to $L$ so that $U$ is integral there. The prime $p$ is not one of these since $H_1(t)$ is sufficiently close to $15/7$ there. All requirements are compatible unit progressions. We also require

$$
 w=\frac{\sqrt{-2}(t^2-1)-3t}{\sqrt{-2}(t^2-1)+3t}\in K^\times

$$
to be a non-$p$-th-power in the norm-one torus over $\mathbf F_q$. At $t=7$ this fraction becomes $(16\sqrt{-2}-7)/(16\sqrt{-2}+7)$. The two terms have norm $561=3\cdot11\cdot17$, with no common prime above 11. Thus $v_{\mathfrak l}(w)=1$ at one place above 11 for all $t$ sufficiently close to 7 there. In particular $w$ is not a $p$-th power in $K$ or in its prime-to-$p$ extension $K_0=K(\mu_p)$.

Let $T=K_0(w^{1/p})$. Its cyclic translation subgroup of order $p$ is normal over $\mathbf Q$, with conjugation character $\omega_p\chi_K$, since conjugation in $K$ takes $w$ to its inverse. The character is nontrivial, giving $T\cap\mathbf Q^{\rm ab}=K_0$ by commutators. Our abelian progressions on $q$ restrict to the involution on $K_0$ negating $\sqrt{-2}$ and inverting $\mu_p$. This acts trivially on translations. Its lifts can be chosen with nonidentity square, since their squares differ by twice any chosen translation. Chebotarev in the compositum of $T$ with the cyclotomic field of the progressions now gives arbitrarily large $q$. Frobenius squared is nontrivial on $w^{1/p}$; the residual $w$ is not a $p$-th power even in $\mathbf F_{q^2}^\times$. Omit the finitely many degenerate residues of $t$ and bad reduction primes of the fixed constants.

Fix this $q$ and the associated $h,H,U$. Then $v_q(2H-3)=1$, since $2H-3=(2h-3)(2h+3)$, with $2h-3=6L/(q-L)$, $2h+3=6q/(q-L)$. Hence $v_qU=-2$. Away from $2,3,q$ its denominator primes lie among the divisors of $q+L$. Indeed writing $h=a/b_1$ gives

$$
 U=\frac{(2a^2-3b_1^2)^3}{2a^2(2a-3b_1)^2(2a+3b_1)^2},
 \qquad a=3(q+L),\quad b_1=2(q-L),

$$
and $L=2^p$. The containment does not require this pair to be primitive. At $p$, $q\equiv-1,\ L\equiv2$ give $h\equiv-1/2$ and $U$ integral. By taking $q$ large we also ensure $U\ne V$, because for fixed $p$ and $t$ one has $h\to3/2,\ H\to3/2,\ U\to+\infty$ as rational $q\to+\infty$.

Put $Z=q^{p-2}\ell^p$. At each $v\in S\cup\{2,3,5,7,11,17\}$, the open conditions of §2 give a local unit solution $Z_v$ of (1) for the now fixed $t,h$. The map $x\mapsto x^p$ is bijective on $\mathbf Z_v^\times$ since $p>v$. Choose the progressions on $\ell$ so that $Z$ is as close to $Z_v$ as desired; this makes $J$ arbitrarily close to 8000. At 2 this forces $\ell\equiv3\bmod8$, compatible with splitting in $K$. At $p$, arrange $Z$ arbitrarily close to $-1$ with $\ell\equiv1\bmod p$. This is possible because $-q^{2-p}\in1+p^2\mathbf Z_p$ is a $p$-th power there. The target precision at $p$ was first used to choose $t,s$ close to $t_*,s_*$. All approximations can be arbitrarily strengthened; the facts $U\in\mathbf Z_p$, $p>2000$ keep the estimate at $Z=-1$ uniform in $q$.

At every remaining odd prime $v\ne p,q$ in the denominator of $V$ take $Z$ sufficiently close to 1 to cancel the pole of the term $V(1-Z)^2$. There $q$ was chosen close to $L=2^p$, $U$ is integral, and $q\bmod v$ is a $p$-th power, so the desired progression on $\ell$ exists by Hensel. At each remaining odd denominator prime of $U$, take $Z$ sufficiently close to $-1$. Such primes divide $q+L$, hence $q\equiv-2^p\bmod v$ is again a nonzero $p$-th power. These last two sets of places are disjoint by the imposed integrality of $U$ at the remaining poles of $V$. This explains the cancellation even when $p\mid v-1$. The conditions give one unit progression on $\ell$.

We require two additional Frobenius conditions on $\ell$: complete splitting in $\mathbf Q(A[p])$ and in $\mathbf Q(\mu_p,X^{1/p})$, where $X=q^{p-2}/(1728(U-V))\in\mathbf Q^\times$. They are compatible with all the progressions. Translation by the rational 2-torsion abscissa $4$ gives $A:y^2=x^3+12x^2+18x$; quotienting by $(0,0)$ gives $y^2=x^3-24x^2+72x=A^{(-2)}$. Hence $A$ has CM by $\mathbf Z[\sqrt{-2}]$: composition with the twist isomorphism over $K$ gives an endomorphism of degree two, negated by complex conjugation, of trace zero and norm two. This order is maximal. At $p\equiv7\bmod8$ the curve has good supersingular reduction: its 2-isogenous twist has opposite trace. The fundamental-character description of tame inertia for good supersingular reduction at an unramified prime gives all of $(\mathcal O_K/p)^\times$ on inertia. Conjugation on the CM endomorphisms gives the other coset. Thus the image on $A[p]$ is $C\rtimes\langle c\rangle,\ C=\mathbf F_{p^2}^\times,\ cxc^{-1}=x^p$. Its commutator is $C^{p-1}$, the norm-one group. The maximal abelian subfield of $F_A=\mathbf Q(A[p])$ is exactly $K(\mu_p)$, by sign and determinant and the coprime conductors of $K$ and $\mathbf Q(\mu_p)$. In the cyclotomic field $M$ of all the prescribed progressions (including $8p$ in its modulus), the progression on $\ell$ fixes $K(\mu_p)$; it therefore extends to the identity on $F_A$. If $X$ is not a $p$-th power, the rational Kummer field $T_X=\mathbf Q(\mu_p,X^{1/p})$ has entire translation group in its commutator by the nontrivial cyclotomic action. Hence $[MT_X:M]=p$, while $[MF_A:M]$ is prime to $p$. The restrictions prescribing identity on $T_X,F_A$ and the required Frobenius on $M$ agree on all intersections. If $X$ is a $p$-th power there is only the first splitting condition. Chebotarev gives infinitely many suitable $\ell$, outside every fixed exceptional support, including the primes with $U-V\equiv0$.

At $q$ the bracket in the formula for $J$ has valuation $-2$ and $v_q Z=p-2$. At $\ell$ the bracket is a unit and $v_\ell Z=p$. All other denominator primes were removed, so the denominator is exactly $(q\ell)^p$. At $q$ all units are $p$-th powers. At $\ell$, the unit of $J^{-1}$ after division by $\ell^p$ has residue $X$, a $p$-th power by the splitting condition. The Tate parameter has the same class as $J^{-1}$, since their quotient is $1+O(J^{-1})$ and $v\ne p$. At the two poles any multiplicative twist contributes at most a scalar quadratic character. At $q$ the residual eigenvalues from the Tate sequence are $-1,1$, matching those of $A$ because $q$ is inert, $a_q(A)=0$ and $q\equiv-1\bmod p$. At $\ell$ both projective actions are trivial. At each $v\in S\cup\{p\}$, the construction can match $J$ to any prescribed $v$-adic precision. For a fixed $p$, the $p$-torsion on the smooth family $y^2=x^3+b(J)x+b(J)^2$ over $\mathbf Q_v$ is finite étale even for $v=p$, in characteristic zero. Its local Galois module is constant on some $v$-adic neighborhood of $8000$. For example take a finite splitting field of the reference fiber; étale Hensel lifting gives all its points on a nearby fiber with the same permutation action, and the addition table is locally constant by separation. The reference fiber is a fixed rational quadratic twist of $A$, hence projectively equivalent at every place. This justifies the exact local matches. Distinct sufficiently large $\ell$ give distinct nonintegral $J$, excluding CM.

## 4. The nonzero local pairing

At $q$, use the nodal formulas at the good conic residue. The source $C$ is split multiplicative, $B$ is nonsplit multiplicative, and $Q$ has smooth reduction represented up to inversion by $w$; thus its local unramified Kummer class has order $p$. At $\ell$, $Q$ and $R$ both have smooth identity-torus reductions: the finite exceptional support, including $2H-3$, was omitted, and the residues of the abscissas avoid the double root. Their classes there are unramified.

The component index of $R$ at $q$ is $1$ up to sign. Indeed $v_q(4+27b)=p$, and Hensel lifts the simple root of the residue cubic to give

$$
 f(x)=(x-\rho_0)((x-\rho_1)^2-M_q),\qquad \rho_1=-\rho_0/2.

$$
Here $\rho_0-\rho_1$ is a unit and the discriminant gives $v_qM_q=p$. The element $x_c=-3b/2$ reduces to the double root with $v_q f'(x_c)=p$, while $f'(\rho_1)=-M_q$. As $f''$ is a unit there, $v_q(x_c-\rho_1)\ge p$. Therefore $v_q(x(R)-\rho_1)=1$ by $v_q(2H-3)=1$. At the split node $(x-\rho_0)/g$ is a square unit in the completed local ring. The coordinates $x-\rho_1\pm y/\sqrt{(x-\rho_0)/g}$ have product $M_q$, reduce to zero, and have sum of valuation one. Their valuations are $1,p-1$. In the resolution of the split node $uv=M_q$, a section with valuations $i,p-i$ meets component $i$, up to sign; this follows successively on the charts with coordinate $u/q$ until it is a unit. The claimed component follows.

A Cartan containment with field $K$ therefore contradicts the [individual-point reciprocity criterion](R2119-a-localization-of-the-original-selmer-group-at-an-inert-denominator-prime.md). Away from the two poles the source point class and the transported companion point class satisfy the same finite local conditions; at $\ell$ both classes are unramified. At $q$ the component index $\pm1$ pairs nontrivially with the unramified order-$p$ companion class. These invariants cannot sum to zero. No condition on the rational ranks or on the orders of the Tate–Shafarevich groups of these curves enters.

## 5. The same examples without a rational cyclic isogeny

The infinite set for each $p,S,t,q$ can be chosen to avoid every rational prime-degree isogeny. In fact only finitely many of the parameters in this fixed set have such an isogeny. Keep $U,V$ fixed and consider the full rational $Z$-line before imposing $Z=q^{p-2}\ell^p$. Its degree-two map

$$
 J=1728\big((U-V)(Z+Z^{-1})+2(U+V)\big)

$$
has its two branch values at $6912U,6912V$, the images of $Z=1,-1$. They are distinct and belong to $\mathbf P^1\setminus\{0,1728,\infty\}$. Indeed $H_1>0,\ H\ne0$ since $h^2=3/2$ has no rational solution, $H\ne1$ since $h^2=2$ has no rational solution, and $H_1=1+1/(t^2(1+t^2))\ne1$. The identity $4X^3-F(X)=27(X-1)$ rules out either value being 1728. The chosen parameters avoid poles of $U,V$.

For each rational prime $r$, the map $X_0(r)\to X(1)$ has degree $r+1$ and is unramified outside $0,1728,\infty$ in characteristic zero. Pull back the $Z$-line along this map and take its smooth projective normalization. Its projection to $X_0(r)$ is a geometrically connected double cover: at each preimage of either branch value the quadratic parameter has odd valuation, so it is not a square over the geometric function field. The cover has precisely $2(r+1)$ simple ramification points. Riemann–Hurwitz gives its genus as $2g(X_0(r))+r\ge2$. [Faltings' finiteness theorem, with the author's account in §§2 and 5](https://www.math.uni-bielefeld.de/jb_dmv/JB_DMV_086_1.pdf#page=7), therefore gives only finitely many rational points on each of these curves. A rational $r$-isogeny of a member of the family produces such a rational point; the finitely many branch parameters themselves can be omitted. By [Mazur, *Rational isogenies of prime degree*, Inventiones 44 (1978), Theorem 1](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf#page=2) only finitely many $r$ need be considered. Deleting this finite union preserves infinitely many primes $\ell$ in §3. In particular the exclusion in §4 applies to curves outside the entire rational prime-isogeny locus. This finiteness argument is applied with $p,t,q$ fixed and asserts no effective height cutoff.

## 6. Scope relative to the previously registered branches

These examples do not belong to the deleted simultaneous two- and Cartan-level CM branches of [R2118](R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md). For sufficiently large positive $q,\ell$ the formula has $U>V$ and $J>1728$. The two-division sign field $\mathbf Q(\sqrt{J-1728})$ is therefore real or trivial, whereas the proposed rotation field here is imaginary. Also both denominator pole orders are the odd number $p$, whereas the deleted full $E[2P]\simeq A[2P]$ branches have even pole orders. The old polynomial estimate in the varying supports $D,U$ still applies and is not an absolute bound on this family. Finite local comparison with $A[ p]$ never replaces the global simultaneous-level premise. The present exclusion is by the rational-point reciprocity calculation above; other rotation fields and local tests depending on all subsequently occurring positive-contact primes are not asserted to be excluded.
