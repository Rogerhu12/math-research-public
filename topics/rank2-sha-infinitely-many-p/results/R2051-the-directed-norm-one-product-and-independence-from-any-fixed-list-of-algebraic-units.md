# R2051 — The directed norm-one product and independence from any fixed list of algebraic units

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md)。以下保留全部证明正文。

# The directed norm-one product and independence from any fixed list of algebraic units

Use $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, $\mathcal O=\mathcal O_K$, and the curves $A,B,C$ with coefficients $225,2025,25$. Keep the primary generator $\pi$ of $\mathfrak s\mid s$ and the integer table $w$ of [the product of residue directions](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). Thus $s$ is split, prime to $30$, and with $N$ denoting the norm of $K$,
$$
     w(a,b;\pi)=w_s(b/a\bmod\mathfrak s),\qquad
             N(a)+N(b)=s,\qquad ab\ne0 .
$$
Recall $Z_s=\prod_{j\ne0}j^{w_s(j)}$ and $Z_s^*=Z_s^{a_s(A)-\delta-\bar\delta}$, where $\delta$ is the cubic multiplier at $\mathfrak s$. We give the single global norm-one lift of a fixed power of these residue products and a restriction on attempts to replace them by fixed algebraic numbers.

## 1. A directed product in the original CM field

Put
$$
            Q_s=\prod_{\substack{a,b\in\mathcal O\\
                                  N(a)+N(b)=s,\ ab\ne0}}
                               b^{w(a,b;\pi)}\quad\in K^\times .
$$
Then
$$
                    Q_s\bar Q_s=1,\qquad
                Q_s^2\equiv Z_s^{12}\pmod{\mathfrak s}.           \tag{1}
$$
In particular the two residues of $Q_s$ at the places over $s$ are inverses. The congruence uses the actual $K$-conjugation in the product, with the **same** old parameter $\pi$ on every matrix.

Indeed both $a,b$ are nonzero modulo $\mathfrak s$, since their positive norms are strictly less than $s$. On imposing the norm equation, the slope for $(\bar a,\bar b)$ is $-a/b\bmod\mathfrak s$. Thus the weight changes sign by the symmetries of the integer table. Conjugating the product and reindexing by this bijection gives the norm assertion. Interchanging $a,b$ likewise negates the weight, so
$$
                   Q_s^2=\prod_{a,b}(b/a)^{w(a,b;\pi)} .
$$
Each nonaxial direction has exactly twelve representatives by the right ideal count of the integer table. Reducing this identity gives (1).

There is also a literal divisor formula. For a residue $c\in\mathcal O/720$ put
$$
            \theta_c(q)=\sum_{a\in\mathcal O,\ a\equiv c(720)}
                                      q^{N(a)},\qquad
                          \theta_c^+(q)=\theta_c(q)-[c=0] .
$$
For a split prime ideal $\mathfrak l=(\varpi)$, $N(\varpi)=l$, write $v_{\mathfrak l}$ for its normalized valuation. Then
$$
   v_{\mathfrak l}(Q_s)
      =\sum_{i\ge1}\,[q^s]\!
       \sum_{c,d\bmod720} w(c,\varpi^i d;\pi)\,
                           \theta_c^+(q)\theta_d^+(q^{l^i}).       \tag{2}
$$
All exponents with $l^i\ge s$ give zero. Equivalently for $l^i<s$ one can use the full binary theta series in (2) and subtract exactly the $a=0$ term if present; in fact $l^i\nmid s$, so it is absent, and the $b=0$ term would have to be removed. The source of (2) is just
$v_{\mathfrak l}(b)=\sum_{i\ge1}[\varpi^i\mid b]$, followed by $b=\varpi^i b'$. The full products before axis removal are theta series of positive definite quaternary lattices with residue classes, hence weight-two forms at finite level for each fixed $l^i$. The displayed coefficient identity itself only needs the norm count. Equation (1) gives $v_{\bar{\mathfrak l}}(Q_s)=-v_{\mathfrak l}(Q_s)$ and zero at inert and ramified primes. Thus even the support of the principal divisor lies on pairs of split primes strictly below $s$. Choosing generators of one prime from each pair, the remaining ambiguity in the product of $(\varpi/\bar\varpi)^{v_{\mathfrak l}(Q_s)}$ is a sixth root of unity. This formula does not bound the support by a fixed set of primes.

## 2. The independent finite-field tests

Fix **any** finite set $z_1,\ldots,z_d$ of nonzero algebraic numbers which are not roots of unity. Take a fixed finite Galois field $F/\mathbf Q$ containing these elements with all conjugates, $K$ and the old cubic field. Enlarge the list by the conjugates. We avoid the finite set where these elements are not units. We prove the following two assertions.

* For every sufficiently large $p$ there is a positive-density set of $s$ completely split in $F$, with $p\mid s-1$, such that $Z_s$, $Z_s^*$ and the residue of $Q_s$ are all $p$-th powers in $\mathbf F_s^\times$, but none of the $z_i$ reduce to a $p$-th power at **any** prime over $s$.
* For every sufficiently large $p$ and every $h\ge1$, there is a positive-density set of $s$ completely split in $F$, with $m=p^h\mid s-1$, on which all $z_i$ reduce to $m$-th powers at all places. At either CM marking the three products satisfy
$$
        \min\{h,v_p(\ell_s(Z_s))\}
       =\min\{h,v_p(\ell_s(Z_s^*))\}
       =\min\{h,v_p(\ell_s(Q_s\bmod\mathfrak s))\}
       =\min\{h,v_p c(p)\}.                                      \tag{3}
$$
Here $\ell_s$ is the auxiliary logarithm in the fixed generator, and an identically zero reading modulo $m$ has truncated valuation $h$.

In particular no selection from any fixed finite list of non-torsion algebraic numbers, even with varying choices of reduction primes, gives any of these three residues at every sufficiently large split $s$. For (3) one can allow arbitrary additional fixed torsion elements in the list, by excluding primes dividing their orders. If the usual primary at this $p$ is finite, then the classes of the three products in the quotient by the reductions of the entire fixed multiplicative group generated by the list have unbounded $p$-power order as $s$ varies.

## 3. The actual Heisenberg extension

Use the everywhere compact lift of [the integral marked pairing](../notes/2026-12-11-the-everywhere-integral-marked-one-motive-that-reads-the-original-tame-pairing-and-its-whole-flat-selmer-group.md) in the orientation of [the split point derivative](../notes/2026-12-11-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md). Take
$$
               X=P_2,\quad Y=\lambda P_1,\quad
                V=A[m],\quad W=G_Y[m],\qquad
                        \widetilde X_Y\in G_Y(F)\otimes\mathbf Q .
$$
Clear the fixed denominator by a positive integer $d_1$, a unit at every retained $p$. Replace $X$ in this section by $d_1P_2$ and the lift by $d_1\widetilde X_Y$, an actual point denoted by $D$. The points $X,Y$ are independent over $\mathcal O$ modulo torsion by rational independence of $P_1,P_2$ and complex conjugation. Their reductions in $A(F)/p$ remain independent over $\mathcal O/p$ for all sufficiently large $p$, since $A(F)$ is finitely generated.

Put $F_m=F(A[m])$, containing $\mu_m$. We use the CM element $-1$ in ${\rm Gal}(F_m/F)$. In fact this group is the full $(\mathcal O/m)^\times$ at all sufficiently large $p$. To see this, at a prime of $K$ over $p$ the CM reciprocity action of local units on the torsion has full image on that factor, and is trivial on the other factor when $p$ splits. This follows directly by the principal ideal formula with the character trivialized on generators at the fixed old modulus: an element prescribed modulo $m$ and congruent to one at the old modulus realizes its CM residue. Equivalently apply reciprocity first to the idele of units at $p$; moving it by such a principal element leaves the inverse residue on the torsion, the same full image. Thus the inertia groups at $p$ generate the full CM extension over $K$. The fixed field $F$ is unramified there, so the image remains full over $F$.

The two Kummer coordinates on $X,Y$ have full image $V^2$ on $G_{F_m}$. At depth one this follows by restriction to $F(A[p])$ and the action of $-1$, which kills the first cohomology of the abelian quotient. More explicitly the image is an $\mathcal O/p$-submodule by CM equivariance, since the units span that algebra. A proper submodule would give a nontrivial linear relation on one of the residual fields, hence a zero Kummer class of a nonzero residual linear combination of $X,Y$ by injectivity of restriction. This contradicts independence. Passing from $F(A[p])$ to $F_m$ leaves the same mod $p$ image: any lost quotient would be a quotient of the abelian ${\rm Gal}(F_m/F(A[p]))$, with trivial conjugation by $-1$, and at the same time would have the negative action on the Kummer coordinates. Finally the image at level $m$ is an additive subgroup of $V^2$ surjecting after reduction, hence is full.

Over $F_m$ choose $mY'=Y$ in the algebraic closure, and split $W$ by the trivialization of $\mathcal P(mx,Y')$ of Section 1 of the split point derivative. Choose a division of $D$ by $m$ in the semiabelian group. For $g\in G_{F_m}$, let $x_g,y_g$ denote the two Kummer coordinates on $X,Y$ and let $z_g\in\mu_m$ denote the torus coordinate of the Kummer class of $D$ in the chosen splitting. In additive notation the action on $W$ is
$$
                  (z,x)\longmapsto (z+e_m(x,y_g),x).
$$
Consequently the triples take values in the group with law
$$
    (x,y,z)(x',y',z')=(x+x',y+y',z+z'+e_m(x',y)).
$$
The image is the **whole** group. Indeed the projection to $V^2$ is full, and commutators give the entire center $\mu_m$ by perfection of the Weil form. Denote this extension of $F_m$ by $H_m$; it is Galois over $F$, since it is equivalently obtained by adjoining the torsion of $G_Y$, a division of $D$, and the two elliptic divisions. Its abelianization over $F_m$ is $V^2$. Conjugation by any lift of the scalar $-1$ acts by $-1$ on that abelianization, and by $+1$ on the center.

Now put $T_m=F_m(z_i^{1/m}:1\le i\le d)$. The relative Galois group is abelian and $-1$ acts on it by $+1$, since it has determinant one and the $z_i$ are in $F$. Thus
$$
                              H_m\cap T_m=F_m.                    \tag{4}
$$
Indeed a common quotient would have both actions and odd exponent. At $m=p$ each individual Kummer coordinate on the $z_i$ is nonzero for sufficiently large $p$: each element belongs to the finitely generated group of units outside a fixed finite set and is not torsion, so is not a $p$-th power in $F$ outside finitely many primes. The degree of $F(A[p])/F$ is prime to $p$, so the same holds there. No independence of the $z_i$ among themselves is needed.

## 4. Two Frobenius choices

Lift $-1\in{\rm Gal}(F_m/F)$ to $H_m T_m$ and take a sufficiently large odd $p$-power of the lift, obtaining an element $\tau_0$ of order two. Its action on $\mu_m$ is trivial. It fixes the chosen $m$-th roots of all $z_i$, since it fixes the $z_i,\mu_m$ and has order prime to $m$. The Kummer cocycle of $D$ on the cyclic group generated by $\tau_0$ is a coboundary by averaging.

For the first assertion take $m=p$. In ${\rm Gal}(T_p/F_p)$ choose an element having nonzero value at each $z_i$, possible since fewer than $p$ proper hyperplanes cannot cover the space. Here $F_p$ denotes $F(A[p])$, as in Section 3. Lift this element to the identity on $H_p$ by (4) and multiply $\tau_0$ by it. For the second assertion take any $m=p^h$. Choose an element acting trivially on $T_m$ and by a generator of the central $\mu_m$ on $H_m$, and multiply $\tau_0$ by it. This latter element added to $\tau_0$ changes its Kummer value on $D$ by a primitive torus coordinate, while leaving its action on the whole $W$ unchanged. Indeed a central element has $x=y=0$ and acts trivially on $W$.

For each of the two elements, Chebotarev gives a positive-density set of degree-one primes of $F$ with that specified Frobenius at a chosen prolongation. Their underlying $s$ are split completely in $F$ since $F/\mathbf Q$ is Galois. Equivalently use a lift of the element over $F$ in the normal closure over $\mathbf Q$ and choose the indicated prime over each rational prime. At the selected $\mathfrak s$,
$$
      s\equiv1\bmod m,\qquad \delta=1,\qquad
          \alpha_A\equiv\alpha_B\equiv\alpha_C\equiv -1\bmod m .
$$
All three elliptic groups are nonanomalous. In particular the torus $m$-torsion maps isomorphically onto $W/({\rm Fr}_s-1)W$, since Frobenius minus one is invertible on $V$. The local Kummer evaluation of $D$ in this quotient is zero in the first construction and primitive in the second. By reduction and the finite-field Kummer map it follows that $H_s=H_{{\rm int},s}(P_2,\lambda P_1)$ is respectively zero modulo $p$ or a unit modulo $m$, since $d_1$ is invertible. This also holds at the opposite CM marking: conjugation acts by minus one on $Y=\lambda P_1$, the lift is equivariant by uniqueness, and changing the index only scales by a unit.

The Frobenius test on $z_i^{1/m}$ is the ordinary $m$-th power test in the residue field because $s\equiv1\bmod m$. The choice of all conjugates ensures the desired test at every prime over $s$. Finally (8) of the integer table has $a_s(B)-2\equiv-4\bmod m$, and the star exponent is also $-4\bmod m$. These two factors and the fixed scalar are units at the retained primes. Formula (1) transfers the same valuations to $Q_s$. This proves both assertions and (3).

If $v_p c(p)<\infty$, choose $h>v_p c(p)$ in the second construction. Every generator of the fixed multiplicative group reduces to an $m$-th power, while each of the three residue products has order $p^{h-v_p c(p)}$ modulo the subgroup of all $m$-th powers. This proves the quotient assertion. It would be insufficient to use only linear disjointness of constant Kummer fields and the elliptic torsion fields in this argument; (4) keeps the central coordinate of the actual compact lift. The assertions leave open the possibility of a torsion value on the primes where all the indicated exterior logarithms vanish. In particular they do not by themselves prove infinite prime support of the orders in the integer table.
