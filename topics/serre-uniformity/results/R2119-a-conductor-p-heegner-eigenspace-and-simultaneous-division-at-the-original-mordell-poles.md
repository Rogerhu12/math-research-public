# A conductor-$p$ Heegner eigenspace and simultaneous division at the poles of the four prime-index Mordell sequences

Status: proved with the stated original-input conditions. The unrestricted perfect-power and Serre-uniformity problems remain unresolved.

Fix $d\in\{19,43,67,163\}$, put $k=\mathbf Q(\sqrt{-d})$, and take the fixed rational CM comparison curve $A=A_d$, with complex multiplication by $\mathcal O_k$ and a rational Weierstrass equation of discriminant $-d^3$. Write $M_d:y^2=x^3+(3d)^3$, and let $G_d$ be its integral generator in [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md). Define $B_r$ by writing $x([r]G_d)$ with denominator $B_r^2$ in lowest terms. In the large prime range of [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md), suppose
$$
                    B_r=Z^p>1,\qquad p\equiv5\pmod6.                     \tag{1}
$$
Here $r$ and $p$ are primes and may be equal. Increase the fixed thresholds so that $p>d$. R1336 supplies a non-CM curve $F=F_r$ with the **same** $F[6]\simeq A[6]$ and $F[p]\simeq A[p]$, the former symplectic. Its invariant is $J=(-4x([r]G_d)/d)^3$, and $p$ is inert in $k$. The following conclusions use this actual $F$, even when (1) is the only initial input. [R1335](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md) sends any unbounded family in the original four-field branch to these prime indices without asserting $p=r$.

Let $H=k_{\mathcal O_p}$ be the ring class field of the order $\mathcal O_p=\mathbf Z+p\mathcal O_k$. Its rotation group $C=\operatorname{Gal}(H/k)$ is cyclic of order $p+1$. Write $a=v_3(p+1)$ and let $D_i$ be the dihedral subfield above $k$ with rotation group of order $3^i$. Fix a complex conjugation $c$, and put $L_i=D_i^{\langle c\rangle}$, $L_0=\mathbf Q$. For $i=1$ this gives a nonnormal cubic field. We specify actual points $S_{A,i},S_{F,i}\in M_d(L_i)$ below. The reference $S_{A,i}$ is determined by $d,p$, the choice of conjugation and a common sign, independently of $r$. The reference-point construction and the reference rank assertions in §§1–3 require only a sufficiently large $p\equiv5\pmod6$ inert in $k$; they do not require (1). The comparisons with $S_{F,i}$ and the simultaneous denominator conclusions use the actual input (1).

* Some first level $j\in[1,a]$ has $S_{A,j}$ of infinite order. At this level, **each** primitive character $\chi:C\to\mu_{3^j}$ has multiplicity exactly one in $M_d(H)\otimes\mathbf C$. The $\chi$ and $\chi^{-1}$ components of the Tate–Shafarevich group of $E_0:y^2=x^3+1$ over $H$, with coefficients in $\mathbf Z[\chi]$, are finite. The primitive part of $M_d(L_j)\otimes\mathbf Q$ has dimension $\varphi(3^j)/2$. The character order is a power of three, while its ring class conductor is the variable prime $p$.
* Suppose $3\parallel(p+1)$. Put $L=L_1$, $S=S_{A,1}$, and $S'=S_{F,1}$. The trace-zero part of $M_d(L)\otimes\mathbf Q$ has dimension **one**. Both $S$ and $S'$ have infinite order and are indivisible by three modulo torsion. There is a nonzero integer $n$, prime to three, with
$$
              |n|\ll_d p\left(1+\frac{r}{\sqrt{\log(2p)}}\right),\qquad
              [n]S\in M_{d,e_q}(L_v)
              \quad(q\mid Z,\ v\mid q),\qquad e_q=v_qZ.              \tag{2}
$$
Here $M_{d,e}$ denotes the formal group neighborhood of the origin of depth at least $e$ for the good model at $q$, with $v(q)=1$. The **same integer** works for every place and every denominator prime. In particular the reduction of $S$ has order prime to three at all these places, and $S\in[3^b]M_d(L_v)$ for every $b\ge1$.
* More explicitly, let $o_v$ be the order of $\bar S$ at $v$, and $t_v$ the depth of $[o_v]S$. The actual datum
$$
      \operatorname{lcm}_{q\mid Z,\ v\mid q}
          \left(o_v\, q^{\max(0,e_q-t_v)}\right)                     \tag{3}
$$
divides $n$. Thus for sufficiently large $r,p$, $\sum_{q\mid Z}\max_{v\mid q}(e_q-t_v)_+\le 1$, without a condition on their ratio. Section 5 gives additional splitting and size restrictions on the possible single defect, and a whole transition range where every defect is zero. Both $S$ and the individual return depths in (3) come from the CM curve. The target valuations $e_q$ come from the non-CM curve.

## 1. The common marking and the ring class field

For each $X=A,F$ use its Galois-equivariant $p$-lines $U$ and quotient with pulled-back invariant differential. Both discriminants have sixth class $-d^3$: for $F$, the two-division sign is $[-d]$ and $J=c_4^3/\Delta$ is a nonzero rational cube. The square and cube conditions together give $\Delta_X=-d^3 w_X^6$ with $w_X\in\mathbf Q^\times$. Set $\epsilon=-1$. The rational eta section and the resulting point from [the marked-neighbor construction](../notes/2026-12-08-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md) are
$$
 a_U^6=\Delta_{X/U}\Delta_X,\qquad
 (x_U,y_U)=(a_U^{-2}c_{4,X/U},a_U^{-3}c_{6,X/U})
       \in B_{-1728/\Delta_X}(\mathbf Q(U)).
$$
Multiply these coordinates by $(dw_X/2)^2,(dw_X/2)^3$, respectively, to define $Y_U(X)$ on $M_d$. Thus
$$
                  j(X/U)=(-4x(Y_U(X))/d)^3.                         \tag{4}
$$
A sign choice of $w_X$ reverses all points together. The eta section, not the assignment of arbitrary sixth roots to individual $U$, ensures equivariance on each set. Use the actual isomorphism of $p$-torsion to identify the two sets of lines. All color computations below are on that same projective representation.

For $A$, every cyclic $p$-isogeny descends from the maximal order to $\mathcal O_p$, since $p$ is inert. The line fields over $k$ give precisely $H$. Indeed the $p+1$ index-$p$ neighbors of the $\mathcal O_k$ lattice, up to homothety, are the $\mathcal O_p$ ideal classes: their extension to $\mathcal O_k$ has the single ordinary ideal class, and their residual parameters are $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. The maximal order units are $\{\pm1\}$. The class group exact sequence and the main theorem of complex multiplication give $p+1$ distinct invariants, acted on simply transitively by $C$. In particular the action on the lines is the same as on these invariants, and over $k$ each marked neighbor belongs to $H$. This ring class field is totally ramified over $k$ at $p$ by the same local unit quotient and class number one. Thus $H\cap k(\zeta_3)=k$. Complex conjugation acts on $C$ by inversion.

Identify the lines with a torsor for $C$. On their quotient colors modulo $3^i$ choose the unique origin fixed by $c$, compatibly as $i$ varies. A reflection of an odd cyclic set has one fixed point. Set $S_{X,i}$ equal to the sum of the $Y_U(X)$ in the zero color, and use rotation translates for other colors. The color field and the points are independent of relabeling by an isomorphism of the two line representations commuting with Galois: the unique fixed color for $c$ at each odd quotient and the fibers are preserved.

The unsigned sum over all $p+1$ neighbors is zero for $p=5\bmod6$, by the universal correspondence in [the divided-neighbor theorem](R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md). Its formula on the smooth generic elliptic curve specializes at both inputs, including the CM reference. At the terminal color the number of lines is $m=(p+1)/3^a$, prime to three. For completeness apply the universal incoming three-isogeny lifts in [the marked three-isogeny theorem](R2119-the-marked-three-isogeny-and-the-virtual-unit-of-the-actual-neighbor.md). For a neighbor in short form $y^2=x^3+Ax+B$ and a root $z$ of its two-division cubic, the three unscaled lifts are $(144(3z^2+A),2592z(3z^2+A))$ on $B_{46656\Delta_{X/U}}$. Their ordinate-to-abscissa ratio $18z$ recovers the label. Apply the same eta scaling and rational sixth-class scaling as on the target; the dual three-isogeny commutes with this scaling. Thus each $Y_U$ has equivariantly three preimages indexed, via the odd-degree isogeny, by the nonzero points of $X[2]$. The differences of the corresponding preimages use the same common identification of the order-three kernel for every line. Summing the lifts indexed by the same label over the terminal color yields three distinct preimages, since $3\nmid m$. Over $L_a$, these preimages are permuted as the three original labels. The splitting field of $X[2]=A[2]$ is $S_3$, unramified at $p$ and ramified cubically at 2 by the explicit two-division polynomial in R1336 §4. The only cubic subfield of $L_a$ is $L_1$: a subgroup of index three of the dihedral group containing $c$ must contain its unique rotation subgroup of index three and the chosen reflection. Its closure $D_1$ ramifies cubically at $p$. Thus none of the three labels is defined over $L_a$. This proves nonzero Kummer class for the incoming three-isogeny on $S_{X,a}$, for both inputs separately. In particular it is not divisible by $[3]$ over $L_a$.

The polynomial $3x(x^3+4(3d)^3)$ shows that a nonzero point of order three on $M_d$ requires either $\sqrt{3d}$ or $\sqrt{-d}$. Neither lies in the odd-degree field $L_a$. Every torsion point over $L_a$ is therefore divisible by three within the torsion group. Consequently $S_{X,a}$ has infinite order and its free class is not divisible by three. The argument uses the genuine two-division field of the CM reference and so also proves the reference assertion directly. At $a=1$, the two first-level points themselves have these properties.

## 2. The reference points are conductor-$p$ Heegner points on a common quotient

Use the connected modular curve $X_k(36)$ of Cai–Chen–Liu. For the regular lattice $\mathcal O_k$, the level is the preimage of $(\mathcal O_k/6)^\times$ in $\mathrm{GL}_2(\widehat{\mathbf Z})$. Its geometric image in $\mathrm{SL}_2(\mathbf Z/6)/\{\pm1\}=S_3\times A_4$ is $C_3\times C_2$ and lies in the commutator $C_3\times V_4$. The level-six quotient calculation in [R1336 §1](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) then gives a map $g$ of degree two from this curve over $\overline{\mathbf Q}$ to $M_d$ with $j=(-4x/d)^3$. Both curves have genus one by the maps from $X(6)$. The $j$-map on $M_d$ is geometrically Galois with deck group $\mu_6$. The conductor-one Heegner point $P_1$ for the lattice $\mathcal O_k$ is $k$-rational and its $j$-invariant is $j(A)$. Its six lifts on $M_d$ are $[\mu]G_d$, $\mu\in\mu_6$. Choose $g$ so that $g(P_1)=G_d$. For $\sigma\in G_k$, $g^\sigma$ is another $j$-compatible map and hence differs from $g$ by one constant deck transformation. This follows already from (4)'s cubic coordinate and the corresponding square ordinate in the geometric function field. Since $j(A)\ne0,1728$ the deck action is free over $P_1$. Its value at $P_1$ shows $g^\sigma=g$, so $g$ is defined over $k$.

For each $U\subset A[p]$ take the quotient of the underlying conductor-one elliptic curve, transporting the level-six orbit through the isogeny. In the complex lattice picture these are precisely the conductor-$p$ Heegner points $P_U$ on the same curve: the $p$-local lattice is changed by an index-$p$ inclusion, the other local lattices and in particular the optimal level structure at 2 and 3 remain as before. Because $p$ is prime to six this transports exactly the full local Cartan orbit. At each of the two level primes the order action in a basis is the regular one. Conjugating these two residue bases, if needed, gives the same modular curve: every invertible matrix modulo six has determinant $\pm1$ modulo six and lifts to $\mathrm{GL}_2(\mathbf Z)$ after the usual $\mathrm{SL}_2$ reduction. The stabilizer in $\widehat{k}^{\,\times}$ at $p$ is $\mathbf Q_p^\times\mathcal O_{p,p}^\times$ modulo rational local scalars, with maximal unit stabilizer $\mathcal O_{p,p}^\times$; the other unit stabilizers are the full $\mathcal O_{k,\ell}^\times$. Equivalently this is the inert Hecke orbit of $P_1$ in Cai–Chen–Liu, §2.2, their conductor-raising formula. Each is defined over $H$, and its underlying invariant already generates $H/k$. The transported points are equivariant over $k$. Since $j(A/U)$ is neither zero nor 1728, the two points $g(P_U)$ and $Y_U(A)$ differ by exactly one $\mu\in\mu_6$. Both points lie over $H$ and the fiber is free, so $\mu\in H\cap\mu_6=\{\pm1\}$. Transitivity under $C$ proves that the sign is the same for every $U$.

The rational level-36 newform for $E_0:y^2=x^3+1$ has weight two and trivial central character. Cai–Chen–Liu supply the modular parametrization $f:X_k(36)\to E_0$ over $\mathbf Q$ and the associated Hecke-linear nonzero quotient of its Jacobian. Over $k$, the twist $E_0^{(-d)}:y^2=x^3-d^3$ is isomorphic to $E_0$ and has a rational three-isogeny to $M_d$. Fix any resulting $k$-isogeny $\psi:M_d\to E_0$. Since $k\ne\mathbf Q(\zeta_3)$, $\operatorname{End}_k(E_0)=\mathbf Z$. Thus the two nonzero $k$-homomorphisms from the Jacobian induced by $f$ and $\psi g$ are proportional over $\mathbf Q$. Clearing denominators gives a difference of their maps that is constant over $k$. Every nontrivial character projector kills this constant. This also applies to the Abel–Jacobi map chosen in Nekovář, whose nonzero Hecke-linear quotient differs on the genus-one Jacobian only by an isogeny and choice of divisor base. No formula interchanging $g$ with a rational complex conjugation is required for this comparison. The restriction to $k$ is essential.

## 3. Rank exactly one at the first nonzero reference character

Work first in $M_d(H)\otimes\mathbf Q$. For the least $j$ with $S_{A,j}$ nontorsion all its depth-$j-1$ parents, being conjugate to the zero parent, vanish in this vector space. The sum over the three children of each parent is zero. Thus the cyclic module generated by $S_{A,j}$ is a nonzero quotient of the rational representation of $C_{3^j}$ killed by $\Phi_{3^j}(\sigma)$, where $\sigma$ is a generator. This cyclotomic polynomial is irreducible, so its orbit generates one copy of $\mathbf Q(\zeta_{3^j})$. In particular, **for every** character $\chi$ of exact order $3^j$, the unnormalized projector
$$
                      e_\chi=\sum_{s\in C}\chi(s)^{-1}s
$$
does not kill $Y_U(A)\otimes1$. Indeed summing first over the kernel of $\chi$ gives a translate of $S_{A,j}$. Coefficients here belong to a character coefficient field and are not complex multiplication endomorphisms of the curve. Section 2 now gives nonzero $e_\chi f(P_U)$ in $E_0(H)\otimes\mathbf C$.

Apply Jan Nekovář, *The Euler system method for CM points on Shimura curves*, §§3.1–3.4, in particular Theorem 3.2, [author's paper, pp. 18–19](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf#page=19). More explicitly the base is $\mathbf Q$, the quaternion algebra $M_2(\mathbf Q)$ has empty finite ramification set, the compact level is the above order-unit subgroup, and the Hecke-linear simple quotient is $E_0$ with $\operatorname{End}_{\mathbf Q}E_0=\mathbf Z$. Use the embedding of the imaginary quadratic $k$ for $P_U$ and the actual field of definition $k(P_U)=H$. The coefficient ring is $\mathbf Z[\zeta_{3^j}]$, the integers of its cyclotomic field. The fixed field $H^{\ker\chi}=D_j$ has dihedral group of order $2\cdot3^j$ over $\mathbf Q$; its only quadratic subfield is $k$. The only quadratic field giving CM to $E_0$ is $\mathbf Q(\zeta_3)\ne k$. Thus Nekovář's condition on quadratic subfields of the character field holds, even though the modular quotient itself has geometric CM. His Abel–Jacobi quotient and $f$ agree up to nonzero rational multiplication and a constant for these projections. We have verified the theorem's nontorsion hypothesis, rather than presuming it from a root number.

Writing $\mathcal O=\mathbf Z[\zeta_{3^j}]$, the $\chi$-eigenspace in $E_0(H)\otimes\mathcal O$ modulo the $\mathcal O$-span of the projected Abel–Jacobi point is finite. The inverse-character statement uses the conjugate point. The $\chi$ and $\chi^{-1}$ eigengroups in $\Sha(E_0/H)\otimes\mathcal O$ are finite. In particular each characteristic-zero eigenspace has dimension exactly one. This last statement transfers to $M_d$ via the $k$-isogeny. The corresponding Gross–Zagier formula also gives $L'(E_0/k,\chi,1)\ne0$: the character has conductor exactly $p$ since $h(k)=1$, $(p,36)=1$, and $2,3$ are inert with both exponents in $36$ even. There are no ramified primes dividing the level. These are condition $(*)$ in Cai–Chen–Liu, *Heegner points on modular curves*, [Theorem 1.1 and the Gross–Zagier formula in §2.2 of the authors' preprint](https://arxiv.org/pdf/1601.04415#page=7). All remaining factors in that formula are nonzero, and the Hermitian Néron–Tate pairing of the nonzero character vector with its inverse-character conjugate is positive. Here $p$ is the CM order conductor, not one of the auxiliary Kolyvagin primes.

On the sum of the primitive character spaces, $c$ interchanges $\chi$ and $\chi^{-1}$, by the actual dihedral Galois action on $M_d$ **over $\mathbf Q$**. These characters are distinct. There is one fixed dimension per pair, establishing the claimed primitive dimension in $M_d(L_j)$. When $j=1$, the only other rational rotation constituent is trivial and its trace to $\mathbf Q$ on $c$-invariants is multiplication by three. Thus the trace-zero space in $M_d(L_1)\otimes\mathbf Q$ has dimension precisely one. For $a>1$, the first nonzero level for $F$ may differ from that for $A$; no rank-one comparison between two nonzero marks at different levels is asserted. The full primitive fixed space has dimension $3^{j-1}$ at the reference level, not one when $j>1$.

## 4. A single integer for all true local orders and depths

Assume henceforth $a=1$. Let $\Lambda$ be the subgroup of the torsion-free quotient of $M_d(L)$ whose rational span is trace zero, i.e. its intersection with the preceding one-dimensional trace-zero space. It is free of rank one. Let $W$ generate it, and write $S=[u_A]W,\ S'=[u_F]W$ in the torsion-free quotient. The zero unsigned sums give zero traces, so both points lie on this line. Both coefficients are nonzero and prime to three by §1: if either were divisible by three in this lattice, the torsion error, having order prime to three, could also be divided by three. That would contradict its nonzero incoming isogeny class.

All torsion orders in degree at most three on the fixed $M_d$ have a common bound independent of $p$, by Northcott applied to the fixed curve and its bounded difference between $h(x)/2$ and canonical height. There is likewise $c_d>0$ such that $\widehat h(W)\ge c_d$ for every infinite-order point of degree at most three. One can get $c_d$ by enclosing points of canonical height at most one in a fixed Weil-height bound and enumerating the associated finite set of algebraic coordinates. A lift of $W$ belongs to $M_d(L)$ itself, so the degree bound applies to that generator. Let $T_d$ be a common multiple of the prime-to-three parts of the torsion exponents in this finite set. It is prime to three and kills the whole torsion subgroup in every field $L$ at hand because each such field has no 3-torsion. Thus in the actual group
$$
                      [T_d u_F]\,S=[T_d u_A]\,S'.                  \tag{5}
$$

The generating point satisfies the stronger lower bound
$$
                 \widehat h(W)\ge \frac{\log p}{12}-O_d(1).       \tag{5a}
$$
Here and below $W$ denotes any lift in $M_d(L)$ of the chosen free generator; torsion does not change its canonical height. Its free class has trace zero and is nonzero, so $W\notin M_d(\mathbf Q)$. If $x(W)$ were rational, its ordinate would have degree at most two; since it belongs to a field of degree three, it too would be rational. Thus $\mathbf Q(x(W))=L$.

There is a unique place of $L$ over $p$, of ramification degree three. The ramification is tame and its local discriminant exponent is two. Choose $\alpha=x(W)$ or $1/x(W)$ so that it is integral at this place; $x(W)\ne0$ by its degree. All conjugates of $\alpha$ are then $p$-integral. Let $F(X)=b\prod_{i=1}^3(X-\alpha_i)\in\mathbf Z[X]$ be its primitive integral minimal polynomial. Its leading coefficient is a $p$-adic unit: if $p\mid b$, integrality of all elementary symmetric functions of the $\alpha_i$ over $\mathbf Q_p$ would make every coefficient of $F$ divisible by $p$. Hence the discriminant of the local order $\mathbf Z_p[\alpha]$ differs from $\operatorname{Disc}F$ by a $p$-adic unit, and $p^2\mid\operatorname{Disc}F$. The root-difference estimate gives
$$
 p^2\le|\operatorname{Disc}F|
 \le 2^6\left(|b|\prod_i\max(1,|\alpha_i|)\right)^4
 =64\exp(12h(\alpha)).
$$
Since $h(\alpha)=h(x(W))$ and the canonical-height comparison is on the single fixed curve $M_d$, this proves (5a). In particular $\widehat h(W)\gg_d\log(2p)$ after increasing the fixed threshold. This argument does not assume an integral global generator for $L$ or a uniform lower bound for arbitrary elliptic curves.

To bound the coefficients uniformly, the absolute logarithmic height of the invariant of any cyclic $p$-isogenous neighbor of $X$ is bounded by $h(j(X))+9.204+12\log p$ by F. Pazuki, *Modular invariants and isogenies*, [Theorem 1.1, inequality (1)](https://arxiv.org/pdf/1611.01094#page=1). Equation (4) and canonical/Weil height comparison on $M_d$ therefore give $\widehat h(Y_U(X))\ll_d 1+h(j(X))+\log p$. The norm triangle inequality for the square root of canonical height, applied to $(p+1)/3$ terms, and (5a) now show
$$
        |u_A|\ll_d p,\qquad
        |u_F|\ll_d p\left(1+\frac{r}{\sqrt{\log(2p)}}\right).                 \tag{6}
$$
Indeed $h(j(A))$ is fixed and $h(J)\le 3h(x([r]G_d))+O_d(1)\ll_d r^2$. There is no uniform bound on an Euler system index being used in (6).

For every $q\mid Z$ in the large range, $q>r$, $q\ge2p-1$ and $q\nmid6dp$ by R1335 and R1336. Consequently $M_d$ has good reduction at $q$ and $H/k$ and $L/\mathbf Q$ are unramified there. The pole order of $J$ is $6p\,v_q Z$ by (1) and the reduced fraction for $x([r]G_d)$. Over the Tate splitting field of $F$, the $p$ étale neighbor parameters have $q$-valuations $6v_q Z$, and the single multiplicative neighbor parameter has valuation $6p^2v_q Z$. The associated $j$-invariants have exactly the negatives of these valuations; here $v(q)=1$. Relation (4) gives respectively
$$
     v(x(Y_U(F)))=-2v_q Z\quad\hbox{or}\quad -2p^2v_q Z.
$$
This calculation does not depend on the differential or any local root phase. On the fixed good model it puts each neighbor in the formal subgroup of depth at least $e_q=v_qZ$. That subgroup is closed under addition. Summing over the actual color gives $S'\in M_{d,e_q}(L_v)$ at **every** $v\mid q$, since the argument works over any choice of place of the line field above $v$. Now (5) proves (2) with $n=T_d u_F$. Since $n$ is prime to three, $\bar S$ has order prime to three at every such place. Conversely on a good formal group at $q\ne3$, multiplication by three is invertible. Thus $\bar S$ has order prime to three exactly when $S$ is locally divisible by arbitrarily high powers of three.

For the sharper simultaneous integer (3), $[o_v]S$ is a nonzero formal point as $S$ is nontorsion. Since $q>3$ and $L_v/\mathbf Q_q$ is unramified, the formal logarithm is an isometry at every positive integral depth. Multiplication of a formal point by an integer $b\ne0$ increases its depth by $v_q(b)$. Hence (2) implies $o_v\mid n$ and $v_q(n/o_v)+t_v\ge e_q$, proving (3). In particular the product $\prod_{q\mid Z}q^{\max_{v\mid q}(e_q-t_v)_+}$ divides $n$. The improved bound (6) gives
$$
 \frac{|n|}{pr}\ll_d \frac1r+\frac1{\sqrt{\log(2p)}}\longrightarrow0
 \quad\text{as both }r,p\longrightarrow\infty.
$$
Two prime factors, counted with multiplicities, in the preceding product would contribute at least $\max(r,p)^2\ge pr$, contradicting this estimate. Therefore the total defect is at most one for all sufficiently large $r,p$, without a ratio hypothesis. When one prime has a positive defect it has defect exactly one and divides $n$, so in particular $q\le |n|=o(pr)$. These assertions require no distribution hypothesis on the actual denominator primes. As usual, bounded $r$ cannot yield unbounded $p$ in (1), because each nontrivial fixed integer $B_r$ has only finitely many possible perfect-power exponents.

## 5. Splitting restrictions on the single possible return-depth defect

Put $M=\mathbf Q(\sqrt{-3})$, the CM field of $M_d$, and let
$$
                   \delta_q=\max_{v\mid q}(e_q-t_v)_+.
$$
All statements in this section concern the same actual primes $q\mid Z$, with $q\nmid6dpr$ except that $r$ and $p$ themselves are allowed to be equal to each other. The primitive-index property in R1335 gives exact order $r$ for the reduction of $G_d$ at $q$.

First, if $q$ splits in $k$, the Frobenius of the reference curve $A_d$ is a scalar modulo $p$. To see this directly on the original input, the Tate twist of $F$ at $q$ has Frobenius eigenvalues $\pm1,\pm q$ modulo $p$. Its projective Frobenius belongs to the Cartan when $q$ splits in $k$. An element of a nonsplit Cartan with eigenvalues in $\mathbf F_p$ is scalar, so $q\equiv1\pmod p$ and the identified representation of $A_d$ is scalar. Ordinary CM reduction gives
$$
                 4q=a_q(A_d)^2+d b_q^2,\qquad b_q\in\mathbf Z.
$$
Here $b_q\ne0$, since $q$ is a prime and the Frobenius cannot be a rational integer. The action of $\mathcal O_k/p$ on $A_d[p]$ is faithful, and scalar Frobenius forces $p\mid b_q$. Thus
$$
                         q\ge d p^2/4.                            \tag{7}
$$
If $\delta_q>0$, then $q\le|n|$; combining (6) and (7), and increasing the fixed threshold, forces
$$
                         r\gg_d p\sqrt{\log(2p)}.                  \tag{8}
$$

If $q$ is inert in $k$, the original projective Frobenius is outside the Cartan, hence has trace zero. The same Tate eigenvalues give $q\equiv-1\pmod p$. If $q$ is also inert in $M$, the good reduction of $M_d$ is supersingular with trace zero, so $r\mid q+1$. For $r\ne p$ the distinct odd primes $r,p$, and also 2, divide $q+1$. Consequently
$$
                         q\ge 2pr-1.                              \tag{9}
$$
This is larger than $|n|$ for all sufficiently large $r,p$. Hence every such $q$ has $\delta_q=0$. The hypothesis $r\ne p$ is retained in this argument.

There is a second quadratic lower bound when $r\equiv2\pmod3$ and $q$ splits in $M$. All geometric CM endomorphisms of the good ordinary reduction of $M_d$ are defined over $\mathbf F_q$. Its Frobenius $\pi_q$ belongs to $\mathcal O_M$, and $\mathcal O_M/r$ is a field. The nonzero vector $\overline G_d\in M_d[r](\mathbf F_q)$ is killed by $\pi_q-1$. A nonzero element of the field $\mathcal O_M/r$ would act invertibly, so $\pi_q-1\in r\mathcal O_M$. Thus the entire geometric $r$-torsion is rational over $\mathbf F_q$, and
$$
            r^2\mid \#M_d(\mathbf F_q),\qquad q\ge(r-1)^2.         \tag{10}
$$
If $\delta_q>0$, (6) and (10) imply, for all sufficiently large $p$,
$$
                           r\ll_d \frac{p}{\sqrt{\log(2p)}}.       \tag{11}
$$
For detail, $r^2\ll_d p+pr/\sqrt{\log(2p)}$ gives
$r\ll_d\sqrt p+p/\sqrt{\log(2p)}\ll_d p/\sqrt{\log(2p)}$.

Choose constants $C_d,c_d>0$ large and small enough, respectively, for (8) and (11). When $r\ne p$, $r\equiv2\pmod3$, and
$$
       C_d\,\frac{p}{\sqrt{\log(2p)}}<r
                 <c_d\,p\sqrt{\log(2p)},                          \tag{12}
$$
every true denominator prime satisfies $\delta_q=0$. Indeed (7) excludes the split-$k$ case, (10) excludes the split-$M$ case, and (9) excludes the remaining case inert in both fields. In particular this applies along every family of distinct $r,p$ in this residue class whose ratio stays between two fixed positive constants. If $r=p$, (7) and (10) still exclude their respective cases for large $p$, so only primes inert in both $k$ and $M$ can carry the one possible defect.

These conclusions say $e_q\le t_v$ at all the specified places when no defect remains. They do not prove that such true denominator primes cannot occur: even depth one can be a reference return depth. The local orders and the simultaneous integer (3) remain part of the necessary conditions.

The conductor-one calculation in R1369 concerns the rational point $G_d$ and the analytic rank of $M_d/\mathbf Q$. The earlier three-color and ternary-tower results gave lower ranks, including marks generated from the CM curve alone. Here the nontrivial conductor-$p$ Heegner eigenspace has a proved upper rank, allowing the two actual families of marks to give (5) and the original denominator constraint (3). A uniform contradiction from (3) still requires control of the reference reductions at the primes dividing the varying $B_r$. The bounds proved here do not exclude all such prime powers or cover $p=1\bmod6$.


## Verification and boundary

The complete source is Git blob e248532c0407f8fc3a12cfe33d2c7bae9c7b8e34 (22338 characters). Root and the global reviewer independently read the entire proof. Root directly checked Nekovář §§3.1–3.4 and Theorem 3.2, Cai–Chen–Liu's hypothesis (*) and Theorems 1.1, 2.12 and 2.13 in the cited preprint, and Pazuki's Theorem 1.1(1). The fixed model and conductor-one comparison in R1369, the rational eta section, the common incoming-three-isogeny differences and the universal unsigned correspondence were also checked at their actual inputs. The CM reference's nonzero projection follows from its own terminal Kummer class; no non-CM nonvanishing premise substitutes for it. At higher ternary levels only the first nonzero reference character has the stated multiplicity, and its real primitive dimension is retained. No uniform Euler-system index or control of all the varying reference reductions is assumed.


The strengthened height and defect conclusions (5a)–(12) were derived independently by the root, global and height reviewers from the same rank-one lattice. The ramified cubic generator, the local minimal-polynomial discriminant, both ordinary CM scalar arguments, the distinction between $r=p$ and $r\ne p$, and the retained zero-defect possibility were checked explicitly.
