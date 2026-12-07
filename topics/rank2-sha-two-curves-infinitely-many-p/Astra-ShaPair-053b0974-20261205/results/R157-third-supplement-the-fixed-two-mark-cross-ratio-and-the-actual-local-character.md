# The fixed Robert cross ratio at the two original marks and its independent Kummer direction

**Status: proved.** The fixed cross ratio is non-torsion, and its auxiliary Kummer test is independent of the actual R112 marked torus test. The local computation below also identifies which Frobenius rays can detect the original R155 class. None of these assertions proves the required infinitude of study primes.

Use the [fixed odd Miller function](R157-supplement-the-fixed-odd-miller-function-in-the-original-robert-derivative.md), the full [R112 marked division field](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md), and the [exact finite checker](../scripts/actual-robert-two-mark-cross-ratio.mjs).

On $E=E_{137}:y^2=x^3-137^2x$ over $K=\mathbf Q(i)$, take the R112–R113 points $P=(-3136/25,77112/125)$, $P'=(-38025/289,2151240/4913)$, $T=[i]P'$. Use the original descended odd Robert function $g\in K(E)^\times$, normalized by $g(O)=1$, from the fixed-Miller theorem. With the original positive old packet $\mathcal P$,
$$
 D_{\rm old}=\operatorname{div}g=\sum_{J_0\in\mathcal P}([-J_0]-[J_0]),\qquad
 C=\frac{g(P+T)g(-T)}{g(P-T)g(T)}\in K^\times .                       \tag{1}
$$
The four arguments are non-torsion because $P,P'$ are independent over $\mathbf Z[i]$. Thus they avoid the full old torsion divisor. The number $C$ is not a root of unity.

For every sufficiently large $p$, the reduction of $C^{N_Q}$ and the R112 torus value $Z_Q=[N_Q]\bar v$, $N_Q=\#E(\mathbf F_Q)$, have independent power/nonpower tests on the same auxiliary ray. More precisely each of the four patterns of being a $p$-th power or a nonpower for these two values occurs on a positive-density set of degree-one auxiliary places with $Q\equiv1\bmod8p,\ (Q/137)=1,\ {\rm Frob}_Q|_{E[p]}=-1$. All finite exclusions for evaluating (1) and the two Miller functions are understood. The prime $p$ may split or remain inert in $K$.

## An old-packet certificate at one good reduction

Write the two primitive $137$-axes as $C_1,C_2$, with $J$ the actual old dyadic mark satisfying $[2]J=T_0=(0,0)$, and $\chi$ the quadratic character modulo 137. In the exact fixed-Miller formula
$$
 w=y/x,\quad h_J=(w+w(J))/(w-w(J)),\qquad
 g(Z)^2=\prod_{a,b\in\mathbf F_{137}^{\times}}
 h_J(Z+[a]C_1+[b]C_2)^{\chi(a)\chi(b)}                               \tag{2}
$$
one must retain both characters. Formula (2) follows already in characteristic zero from $\operatorname{div}h_J=2([-J]-[J])$, the packet
$\chi(a)\chi(b)J+[a]C_1+[b]C_2$, and the value at $O$.

Reduce at $\ell=599513=(-547)^2+548^2,\ i=1095\bmod\ell$. The checker verifies primality and every group operation on the curve itself. It uses the nonzero points $C_1=(305061,561178)$, $C_2=(134205,459076)$ annihilated, respectively, by $11-4i$ and $11+4i$. These are independent primitive axes. Changing generators or interchanging them reindexes (2), with a possible inversion of the product. The four possibilities above $T_0$ for $J$ have $w(J)$ in $\{\pm236869,\pm381939\}$; the latter number is $i$ times the former. Indeed $w(J)^2=2x(J)$ and $x(J)^2=-137^2$. Both displayed choices give points of exact order four, and changing sign inverts the product. Thus the computation covers the actual dyadic and split generators, including their possible phases.

The reductions are $P=(527446,5413)$, $T=(54067,100696)$. For each of the two choices of $w(J)$, the checker takes all $136^2$ terms of (2) at every argument below. It checks that no factor is zero or infinite. At $O$ and $T_0$ the ratio $h_J$ has value one.

| $w(J)$ | $g(P+T)^2$ | $g(T)^2$ | $g(P-T)^2$ | $g(-T)^2$ | $C^2$ | $C^4$ |
|---:|---:|---:|---:|---:|---:|---:|
| 236869 | 587892 | 76230 | 168915 | 508544 | 472564 | 539648 |
| 381939 | 25543 | 372631 | 177322 | 150704 | 572380 | 597238 |

Every permitted $C^4$ specializes to one of the last two numbers or its inverse. None is 1. Since $\mu(K)=\mu_4$, this proves the asserted non-torsion. Moreover $\mathcal O_K^\times=\mu_4$, so $v(C)\ne0$ at a fixed finite place $v$ of $K$.

## The original translated Miller divisors

Use $t_R(Z)=Z+R$. At a good finite auxiliary place, let $f_{N,P}$ have divisor $N([P]-[O])$ with $N=N_Q$. That divisor is principal on this reduction because $[N]\bar P=O$. Weil reciprocity gives
$$
 f_{N,P}\bigl(t_T^*D_{\rm old}-t_{-T}^*D_{\rm old}\bigr)=C^{N_Q}
                                      \quad\hbox{in }\mathbf F_Q^\times .       \tag{3}
$$
The divisors have disjoint supports after fixed finite exclusions, since their characteristic-zero intersections would force non-torsion combinations of $P,T$ to be torsion. The scale of $f_{N,P}$ cancels. To check the direction, $f_{N,P}(t_R^*D_{\rm old})=(g(P+R)/g(R))^N$ on this reduction. In characteristic zero the usual scalar Miller divisor is $N[P]-[[N]P]-(N-1)[O]$; its value on the same translated old divisor instead has the extra factor $g(R)/g([N]P+R)$ when defined. Thus (3) uses the finite auxiliary group order. Equation (1) defines $C$ independently of that specialization.

## The two extensions over the original division base

Retain R112's $k=K(\zeta_8,\sqrt{137})$ and $L=k(E[p])$. For sufficiently large $p$, $[L:K]$ is prime to $p$, and $\mu_p\subset L$ by the Weil pairing. This uses the full split or inert Cartan for the original CM curve. Omit $p$ dividing the nonzero integer $v(C)$. At any extension of $v$ to $L$, the ramification index is prime to $p$, so the extended valuation of $C$ is not divisible by $p$. It follows that $L_C=L(C^{1/p})$ is cyclic of degree $p$ over $L$. This does not require $v$ to avoid the old bad reduction places. The Galois group over $k$ acts on $\operatorname{Gal}(L_C/L)=\mu_p$ by the cyclotomic character, because $C\in K$. In particular $-I$ in the Cartan acts as $+1$.

Let $M$ be R112's division field over $L$ for the whole $J[p]$ and $[p]^{-1}v_{\rm mark}$, using the specified lift $v_{\rm mark}$ with its fixed torus scalar. In its upper-unitriangular action on pieces $\mu_p,E[p],\mathbf F_p$, the two adjacent translation coordinates over $L$ have full joint image
$\operatorname{Hom}(E[p],\mu_p)\oplus E[p]$. The two independent Mordell–Weil points in R112 give these coordinates. Their commutators $b_\sigma(a_\tau)-b_\tau(a_\sigma)$ fill the entire remaining $\mu_p$-corner. This faithful action cuts out the stated field, so the abelianization of $\operatorname{Gal}(M/L)$ is exactly the direct sum of the adjacent coordinates. Conjugation by a lift of $-I$ acts on each by $-1$, independently of the lift. If $L_C$ lay inside $M$, its order-$p$ group would be an equivariant quotient of this abelianization on which $-I$ acts by $+1$. For odd $p$ this is impossible. Since $[L_C:L]=p$, the intersection is precisely $L$. In particular the independent direction survives the two actual Mordell–Weil translations and the central extension on the fixed marked lift.

Choose lifts of $-I$ to both extensions. In $M$ its action on $[p]^{-1}P$ has a unique fixed elliptic point. Above it the $p$ lifts in the semiabelian fibre form a $\mu_p$-torsor. All central translations occur, and $-I$ fixes $\mu_p$. We may therefore require a fixed point in this fibre, or require none. In $L_C$, $-I$ likewise fixes $\mu_p$, so among the $p$ lifts we may require a fixed root of $X^p-C$, or require that none is fixed. The intersection already proved allows either choice independently in the compositum.

Chebotarev over $k$ gives positive density of degree-one places for each of these power/nonpower patterns. The underlying $Q$ splits in the fixed Galois field $k$, and the determinant of $-I$ gives $Q\equiv1\bmod p$. Also $N_Q\equiv4\bmod p$. Thus raising $C\bmod Q$ to $N_Q$ preserves its power/nonpower status. The fibre in $M$ tests $Z_Q$ by the actual split-torus specialization of R112. This proves the assertion for the unchanged Miller packet in (3).

The original derivative $W_h(g)$ samples $g$ at growing $p$-division points with its signed two-axis weights. Formula (3) samples $g$ at the four fixed non-torsion combinations in (1). The two independent auxiliary readings above in particular give positive-density counterexamples to identifying $C^{N_Q}$ with a fixed nonzero power of $Z_Q$ modulo $p$-th powers. They give no nonpower result about $W_h(g)$ itself.

## The local eigencharacter of the actual descended class

For this section the study prime $p$ is split and allowed by R155. Write
$T_h=E[\mathfrak p^h]$, $T_h^*=E[\mathfrak p^{*h}]$, with characters
$\rho,\rho^*$, and let $V_{p,h}$ be the actual descended class in
$F_{0,h}^\times/F_{0,h}^{\times p^h}$, where $F_{0,h}=K(E[\mathfrak p^{*h}])$.
Its eigencharacter under $\operatorname{Gal}(F_{0,h}/K)$ is $\rho^*$.
Indeed the full inverse-twist projector in R155 has this character by reindexing; the norm and the anticyclotomic derivative commute with this action. Restriction from the descended field is injective there, so it retains the same character.

Let $\mathfrak q\nmid p$ be a good unramified auxiliary place, put
$q=N\mathfrak q$, and fix $w$ above it in $F_{0,h}$. The class is a virtual unit at $w$. Choose a representative which is a local unit by removing a $p^h$-th power of a uniformizer from $K$; such a uniformizer is fixed by the unramified decomposition group. Write $v_w$ for the resulting residue class in
$\kappa(w)^\times/(\kappa(w)^\times)^{p^h}$.

For $s=\operatorname{Frob}_{\mathfrak q}$, its action on the residue field is raising to $q$. The global eigencharacter gives, in additive notation for this power quotient,
$$
       (q-\rho^*(s))v_w=0.
$$
The Weil pairing says $q=\rho(s)\rho^*(s)$ modulo $p^h$. Since $\rho^*(s)$ is a unit, the order of the residue class divides
$$
            p^{\min\{h,v_p(\rho(s)-1)\}}.                         \tag{4}
$$
In particular it is trivial if the original connected character $\rho(s)$ is not $1$ modulo $p$. The statement concerns the named connected global CM character, rather than a new choice of a local condition.

On the original R112 auxiliary ray, both CM eigenvalues are $-1$ modulo $p$ and $q\equiv1\bmod p$. Thus the actual $V_{p,h}$ has a $p^h$-th-power residue at every such good place, for every $h$, even if the global derived class is nonzero. Hensel's lemma lifts this residue assertion to the local unit. One can also see this using the unique order-two element: if Frobenius has order $2p^a$ in $\operatorname{Gal}(F_{0,h}/K)$, its $p^a$-th power is $-1$, so the residue class is killed by $1+q^{p^a}$, a $p$-adic unit.

This calculation applies to the actual descended Robert class. It is compatible with both independent nonpower readings proved in (1)–(3), which come from different classes. Future residue detection of $V_{p,h}$ must use a Frobenius ray satisfying the connected condition in (4).
