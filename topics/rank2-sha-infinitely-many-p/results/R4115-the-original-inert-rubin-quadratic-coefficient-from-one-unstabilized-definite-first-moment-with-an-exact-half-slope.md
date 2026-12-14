# R4115 — The original inert Rubin quadratic coefficient from one unstabilized definite first moment with an exact half slope

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md)。以下保留全部证明正文。

# The original inert Rubin quadratic coefficient from one unstabilized definite first moment with an exact half slope

Let $E_q$ be the rank-two Fermat cubic of parameter $q=19$ or $37$, with CM character $D\nu$ as in the [split definite tables](../notes/2026-12-14-the-complete-split-fermat-product-table-is-an-exact-difference-of-definite-norms-with-all-lower-character-layers-retained.md). Its inverse-cubic companion has character $D\nu^{-1}$ and rank zero. Let $\ell$ be a sufficiently large good prime inert in $K=\mathbf Q(\sqrt{-3})$. The local coefficient field is the unramified quadratic extension $K_\ell$. The proper ring class tower has a cyclic wild quotient $C_{\ell^n}$ at conductor $\ell^{n+1}$. Choose a generator $Y$ and write $X=Y-1$ in the Iwasawa algebra. For nontrivial interpolation in Rubin's positive-root-number branch the **conductor exponent is even** and the **wild order exponent is odd**. We index by $n=2h-1$.

Use the same fixed level-$27$ definite automorphic vector as in the split calculation. At the old prime $q$ use a fixed vertex of conductor $q$. Weight its old toric class by $\nu$. At $\ell$ choose one outward path from the nonsplit torus vertex and take its vertex at depth $n+1$. Summing over the actual ring class group of conductor $q\ell^{n+1}$ and recording the wild projection gives $T_{q,n}\in\mathcal O_K[C_{\ell^n}]$; we keep the integral scaling of the fixed vector. There is also a passive table $T_{0,n}$ with no old conductor $q$ and no old character. We take the primitive old level in these definitions. Additional deletions use the fixed Artin multipliers described for the split tables. Their values at augmentation are nonzero outside a fixed finite set.

There is a bounded series $B_q(X)\in\mathcal O_{K,\ell}[[X]]$ such that, for the original positive-sign Rubin function $\mathscr L_q$,
$$
 \operatorname{ord}_{X=0}\mathscr L_q=2\operatorname{ord}_{X=0}B_q,
 \qquad B_q(0)=0.                                                       \tag{1}
$$
For every odd $n=2h-1$ the actual centered first moment of the raw definite period satisfies
$$
 D_{q,n}=\sum_{j\bmod\ell^n}[j]_{\ell^n}\,T_{q,n}(j),\qquad
 D_{q,n}\equiv(-1)^{h-1}\ell^{h-1} B'_q(0)\pmod {\ell^n}.
 \tag{2}
$$
In particular, if the original quadratic coefficient is nonzero then
$v_\ell(D_{q,2h-1})=h-1+v_\ell(B_q'(0))$ for every $h>v_\ell(B_q'(0))$. If it vanishes then $D_{q,2h-1}$ is divisible by $\ell^{2h-1}$ for every $h$. A single failure of this divisibility proves finiteness of the entire usual $\ell$-primary group for that original target.

### Exact parity factors in the integral tables

At a character of exact wild order $\ell^k$, passage from its conductor $k+1$ to $n+1$ multiplies the toric period by $h_{n-k}$, where $h_{2d}=(-\ell)^d$ and $h_{2d+1}=0$. Indeed the spherical adjacency eigenvalue is $a_\ell(\theta(D))=0$. The first extension of a primitive character kills the incoming parent. At subsequent steps the incoming term has $\ell$ lifts. At the base the nonsplit torus is transitive on the whole sphere: its unit quotient by the units of the order of conductor $\ell^b$ has $(\ell+1)\ell^{b-1}$ elements. In particular the same recurrence holds after the fixed old projection.

This parity is visible before passing to limits also in the products of primitive weight-one values. The explicit [Cai–Shu–Tian Waldspurger formula, Theorem 1.10](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), with coprime conductor $q\ell^{k+1}$, gives a fixed positive constant times the squared absolute value of $T_{q,k}(\chi)$ equal to $\ell^{k+1}$ times the product of the two Hecke values in a fixed common weight-one CM period normalization. The local factors at the old primes and the unit index are independent of $k,\ell$. The product in the classical normalization is
$$
       L(D\nu\chi,1)L(D\nu^{-1}\chi^{-1},1)
$$
by conjugating ideals in the second base-change factor. For the passive row the same calculation uses conductor $\ell^{k+1}$ and $L(D\chi,1)L(D\chi^{-1},1)$. Both products are positive real multiples of the corresponding squared period for nonzero values. Writing $*$ for conjugation on $\mathcal O_K$ and inversion on the group, $T_{q,n}T_{q,n}^*$ therefore realizes the full lower-character extension of this table. In fact $|h_{n-k}|^2$ equals the genuine coefficient $a_{\ell^{n-k}}(\theta(D^2))$ for every $k$: the weight-three CM eigenform has trace zero and determinant $-\ell^2$ at this inert prime. Thus there is no adjacent norm correction in the inert table. Its trivial component on the target is zero because the global $\nu$-toric functional vanishes by the zero central value. The passive trivial component is computed separately below.

The signed automorphic construction in general is due to [Burungale, He, Kobayashi and Ota, *Hecke $L$-values, definite Shimura sets and mod $\ell$ non-vanishing*, Proposition 4.7 and Theorem 4.9](https://pure.mpg.de/rest/items/item_3644727_2/component/file_3644728/content). We give the finite polynomial normalization here to compare two specific cubic rows to the same passive period, retaining the order and base-point information needed for (2). The automorphic sign called minus for odd wild order exponents corresponds here to the positive-root-number Rubin interpolation.

For $n=2h-1$ take the unique representative of $T_{q,n}$ in powers $0,\ldots,\ell^n-1$ of $Y$ and put
$$
 Q_n(Y)=\prod_{\substack{1\le k\le n\\ k\ {\rm even}}}
              \Phi_{\ell^k}(Y),\qquad H_n(Y)=(Y^{\ell^n}-1)/Q_n(Y).
$$
The spherical vanishing just proved makes $Q_n$ divide this polynomial integrally, since its monic factors have disjoint roots and all their complete character orbits vanish. The same divisibility holds for the passive row. Define the integral class
$$
                   B_{q,n}=(-1)^{h-1}T_{q,n}/Q_n\bmod H_n .
$$
It is independent of the polynomial lift. At a nontrivial root of $H_n$, moving to $n+2$ multiplies the undivided old period by $-\ell$ and the added cyclotomic divisor by $\ell$. The same relation holds at $Y=1$: on the target both values vanish, and on the passive row it follows from the full-sphere calculation in the next paragraph. Since $H_n$ is monic and squarefree in characteristic zero, these checks prove exact compatibility modulo $H_n$ at every step. The classes give an integral bounded power series $B_q(X)$. Indeed $H_n(1+X)$ is distinguished and tends to zero in the $(\ell,X)$-adic topology, having one increasing cyclotomic factor per two layers and an additional $X$. Compatible integral representatives converge in the complete local ring, and each principal ideal $(H_n)$ is closed. The same proof gives $B_0$. As a polynomial lift equation (2) follows by differentiating: $T_{q,n}(1)=B_{q,n}(1)=0$, $Q_n(1)=\ell^{h-1}$ and $H_n'(1)=\ell^h$. Changing exponents to centered representatives changes the raw derivative only by $\ell^n\mathcal O_K$.

For the passive table let $P_0$ be the maximal-order untwisted toric sum. It is nonzero since $L(D,1)\ne0$ and the vector is a test vector there. In the tree the sum over the full sphere of radius $2h$ equals $-(\ell+1)(-\ell)^{h-1}$ times the value at its center. This uses the $\ell+1$ initial neighbors and the $\ell$ subsequent outward directions. Passage to the proper class group divides the count by $[\mathcal O_K^\times:\mathbf Z^\times]=3$ for every positive depth; there is no class number factor. Thus
$$
                       B_0(0)=-(\ell+1)P_0/3\ne0.                      \tag{3}
$$

### Comparing complete bounded functions

For $\xi=1,\nu,\nu^{-1}$ let $\mathscr L_\xi$ denote the positive-sign Rubin measure for $D\xi$. At an inert $\ell>3$ the rational cubic twists are all locally isomorphic: cubing is an automorphism on the residue-field units and on the principal units in $\mathbf Q_\ell$. Choose the same local generator for the signed module under these identifications. Allow the fixed differential scales and the three complex CM periods. For primitive $\chi$ of even conductor exponent, [Burungale, Kobayashi and Ota, *$p$-adic $L$-functions and rational points on CM elliptic curves at inert primes*, Lemma 3.14](https://doi.org/10.1017/S147474802300021X) expresses their specializations as the corresponding Hecke values divided by the complex CM period and the common local functional $\delta_{\chi^{-1}}$. Conjugation of ideals identifies the complex conjugated Hecke character in this statement with the same central value. Fix a common geometric Artin convention for all the rows. A simultaneous reversal replaces every group variable by its inverse. The local generator may be transported with an old differential scalar; absorb such a scalar into the period normalization for that row. The same finite angular values occur in the [supersingular deformation-disc comparison](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md).

Write $\iota F(X)=F((1+X)^{-1}-1)$. At a primitive root of order $\ell^n$, $n$ odd, the signed absolute square $B_q B_q^*$ contributes the denominator $Q_n(\zeta)Q_n(\zeta^{-1})$ in the raw definite norm and the numerator factor $\ell^{n+1}$ relative to the central product. The Rubin product $\mathscr L_\nu\,\iota\mathscr L_{\nu^{-1}}$ contributes the denominator $\delta_{\chi^{-1}}\delta_\chi$. Both of these character-dependent factors are identical for the corresponding passive product. Consequently for some fixed nonzero local scalar $c_\ell$ independent of the wild character and its depth one has the identity of bounded series
$$
 (B_q B_q^*)\,(\mathscr L_0\,\iota\mathscr L_0)
    = c_\ell (B_0 B_0^*)\,(\mathscr L_\nu\,\iota\mathscr L_{\nu^{-1}}).
 \tag{4}
$$
Here $*$ on series conjugates coefficients in $K_\ell$ and inverts $Y$. Complex period ratios in $c_\ell$ are algebraic after the same fixed algebraic differential normalization, since cubic-twist curves are isomorphic over their fixed radical field; alternatively calibrate at any common nonzero finite specialization after both sides have been made algebraic by their displayed period normalizations. The explicit formula and local identifications show that the scalar before calibration is independent of the specialization. All primitive angles of every odd wild order satisfy the cross-multiplied equality, even when a central value vanishes. Uniqueness of bounded series gives (4). For example, over a complete discretely valued coefficient ring a nonzero bounded series has only finitely many zeros in the open unit disk by Weierstrass preparation. More generally a nonzero bounded series cannot vanish on infinitely many complete cyclotomic layers: after removing a possible zero at the origin, each complete layer contributes $v_\ell(\Phi_{\ell^k}(1))=1$ to the upper bound $v_\ell(f(0))-\inf_i v_\ell(f_i)$ obtained by successive power-series division by its linear zero factors. This argument keeps the possible local period scalar outside the bounded-series construction.

In Rubin's convention the trivial local character also belongs to the positive sign. Lemma 3.14 at the trivial character has a nonzero local denominator and the nonzero Euler factor for the removed inert prime. Therefore $\mathscr L_0(0)$ and $\mathscr L_{\nu^{-1}}(0)$ are both nonzero. Combining (3) and (4) gives (1), since conjugation on the inert local field and inversion of $Y$ preserve the order at $X=0$. Up to a specified nonzero local scalar from (4) and the three reference values, the genuine original quadratic coefficient is $-B'_q(0)\overline{B'_q(0)}$. This proof uses no identification of $\delta_{\chi^{-1}}$ with a group-ring unit.

### The usual primary at the base

For completeness, [Agboola and Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves II*, §2, Theorems 4.2, 4.3 and 5.2](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf) put the trivial character in their $\Xi^-$. For original root number $+1$, their torsion signed module $X_-$ has characteristic ideal generated by the positive-root-number Rubin function; the local direct sum used there is Rubin's conjecture, proved in the work cited by Burungale, Kobayashi and Ota. The base signed discrete local condition with this sign contains the whole local Kummer group, by §2 at level zero, and is equal to it. Their control theorem therefore bounds the $\mathcal O_{K,\ell}$-corank of the usual Selmer group over $K$ by the order of this Rubin function at the origin. Indeed the dimension of the augmentation quotient of a torsion module after tensoring with $K_\ell$ is at most its length at the augmentation prime.

The $\mathcal O_{K,\ell}$-corank over $K$ is the $\mathbf Z_\ell$-corank over $\mathbf Q$: restriction identifies the plus eigenspace up to finite groups (in fact $\ell$ is odd), and multiplication by $\sqrt{-3}$ interchanges the two eigenspaces and is an $\ell$-unit. For a curve of rational rank two an upper bound of two leaves the usual $\ell$-primary group finite by the Selmer exact sequence and cofiniteness. This proves the assertion after (2). No infinitude of study primes meeting the nonvanishing test is asserted.
