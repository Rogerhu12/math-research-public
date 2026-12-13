# R3019 — Genuine newforms on a fixed physical CM slope and unit readings at short conductors for many distinct order primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-genuine-newforms-on-a-fixed-physical-cm-slope-and-unit-readings-at-short-conductors-for-many-distinct-order-primes.md)。以下保留全部证明正文。

# Genuine newforms on a fixed physical CM slope and unit readings at short conductors for many distinct order primes

Use the actual complete ring class correlations $T_j=q\operatorname{Tr}(b\sigma^j c)$ and $t_q(\alpha)=[\alpha/\bar\alpha]$ of [the fixed-slope weight-two theorem](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md). The cyclic group is $D_q=\mathbf F_q^\times/\mu_3$. There is a *fixed* principal prime ideal $(\alpha)$ above a split prime $r$, and a fixed choice of real or imaginary rational coordinate of
$$
                             T_{t_q(\alpha)}-T_0                         \tag{1}
$$
with its fixed old denominator clearing, giving an integer $Y(q)$ with the following properties. Its weight-two Hecke expansion has a nonzero $r$-new contribution at a good split witness prime. The contributing new forms are Steinberg at $r$, hence non-CM. There is a reduced arithmetic progression of split $q$ in which the zero set of $Y(q)$ has density zero. In that progression, for all sufficiently large $X$, there are $\gg X/\log X$ primes $X/2<q\le X$ with
$$
       p=P^+(q-1)>X^{3/5},\qquad p\nmid Y(q),\qquad
           t_q(\alpha)\text{ generates the order-}p\text{ quotient}.    \tag{2}
$$
All can be taken regular for $A,B,C$. They give $\gg X^{3/5}/\log X$ different study primes. Here (1) reads the original Artin–Eisenstein correlation at a fixed old CM slope and subtracts its value at the identity. Its integral size is $O_\alpha(\sqrt q)$. The last part of (2) locates the actual full-group reading above a nonzero order-$p$ label. Projecting the table to the order-$p$ quotient also adds the other entries over this label.

## Forcing genuinely new cuspidal systems by independent physical labels

Let $\epsilon$ be the fixed sign in $\overline{T_j}=\epsilon T_{-j}$. The two rational coordinates of $T_x-T_0$ are fixed old multiples of
$$
                   (T_x-T_0)+\epsilon(T_{-x}-T_0),\qquad
          \sqrt{-3}\big((T_x-T_0)-\epsilon(T_{-x}-T_0)\big).
$$
All entries are $K$-integral after the same old clearing. On infinitely many [retained conductor orbits](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md), $T$ is nonconstant because its projected primitive spectrum is $qB_\chi C_{\chi^{-1}}\ne0$. One of the two coordinates is consequently nonconstant at infinitely many of these conductors. Fix this choice.

For $(\alpha)$ of split prime norm $r$ away from the fixed old level $N$, the pullback construction in the fixed-slope theorem requires at $r$ only a cyclic subgroup, with **no marked generator**. At the old source the second map is the degree-$r$ isogeny with kernel the CM ideal subgroup, followed by the fixed old comparison and the old isogenies. On a variable source, quotient by the cyclic subgroup and transport all the prime-to-$r$ old level to define the second weight-one section. The differential is transported by the quotient; the scalar comparing the fixed source and target differentials at the old point can be absorbed in its algebraic evaluation factor. Thus the product is at $\Gamma_0(r)$ at $r$, with unramified central character there. For the conjugate slope one takes the other horizontal degree-$r$ isogeny, with the same level. A fixed enlargement of $N$ handles all other data, independently of $r$. Consequently every $r$-old eigenvalue function is in the one finite-dimensional space spanned by good eigenvalues at level dividing the fixed old level. Every $r$-new system has conductor exponent one and unramified central character at $r$; its local representation is an unramified twist of Steinberg. In particular it cannot be the induction of a Hecke character of an imaginary quadratic field, which has zero monodromy operator.

Let $d$ bound the dimension of that fixed old space over $\overline{\mathbf Q}$. Choose $d+1$ distinct retained primes $q_i$ at which the chosen rational coordinate is nonconstant, and at each choose a label where its difference from the identity is nonzero. For each $i$ choose a split prime generator $\alpha_i$ attaining that label at $q_i$ and the identity at every other $q_j$. The split Chinese remainder theorem in $\mathcal O_K$, followed by degree-one primes in the resulting ray class, gives these generators, with distinct rational prime norms outside all the old and marked primes. The matrix of the coordinate differences at the $q_j$ is diagonal with nonzero diagonal. Thus for at least one $\alpha_i$ the values on this finite set already lie outside the restrictions of the fixed old space. In its weight-two expansion the total $r$-new contribution is nonzero at some one of the $q_j$, denoted $q_0$. Fix $(\alpha)$ from now on. This argument can avoid any previously prescribed finite set of $r$. Systems Steinberg at the fresh prime cannot be twists of systems unramified there, since twisting preserves the vanishing of monodromy.

## A progression on which the trace rarely vanishes

Group the irreducible two-dimensional eigenform representations in the expansion of $Y$ over a fixed algebraically closed coefficient field of characteristic zero. Fix one $r$-new twist class with nonzero total contribution at $\operatorname{Frob}_{q_0}$. For a chosen member $\rho$ of this class the contribution is
$$
               k(g)\operatorname{tr}\rho(g),\qquad
                    k(g)=\sum_i c_i\chi_i(g),
$$
where the $\chi_i$ are finite Dirichlet characters. All the representations have weight two, so there is no nonzero cyclotomic power in a twist between them. Choose a fixed reduced progression $q=q_0\bmod M$ preserving the values of these characters and splitting in $K$. Thus $k$ is a nonzero constant on this entire progression.

We recall why the trace zero set has density zero there even in the presence of old CM constituents. At a fixed good coefficient prime away from the witness and the levels, the connected derived algebraic monodromy for the chosen non-CM form contains $\mathrm{SL}_2$. In the joint group with the finitely many other constituents one can vary this derived factor independently of all inequivalent twist classes. This is the characteristic-zero joint large-image theorem of Ribet and [Loeffler, §§3.2–3.4](https://arxiv.org/pdf/1411.1789); equivalently, use the simple $\mathfrak{sl}_2$ factors and Goursat. For the latter argument a diagonal identification of two simple factors makes their two-dimensional representations projectively equivalent on an open normal subgroup. Their determinants agree there, after killing finite nebentypes; after a further open restriction the representations are equivalent. The intertwiner line is stable under the full Galois group by irreducibility on that subgroup, so the two original systems differ by a character, finite by their determinants. Such terms have already been grouped. CM constituents have commutative connected monodromy and introduce no identification with this derived factor.

On any connected component lying over the progression, the trace function restricted to a translate of this $\mathrm{SL}_2$ factor is the constant contribution of the other constituents plus a nonzero multiple of $\operatorname{tr}(G h)$ for $h\in\mathrm{SL}_2$ and invertible $G$. This latter trace is nonconstant: diagonal and upper and lower unipotent elements test all four entries of $G$. Hence its zero set is a proper algebraic subset on every such component. It has Haar measure zero in the compact Galois image; a nonempty open subset is Zariski dense in its component, and zeros of a nonidentically zero analytic function have measure zero on the corresponding analytic chart. Chebotarev on finite quotients, by bounding the upper density with the measures of the trace-zero congruences of increasing precision, gives $o(X/\log X)$ zero primes in the progression. This uses no equidistribution assertion about the nonabelian splitting fields of the old CM characters.

## A large factor in the same fixed progression

Here only an exponent larger than $1/2$ is needed, so the progression can have any fixed reduced residue. Write $y=X/2$ and let $\mathcal P$ consist of primes $q$ in $(X/2,X]$ in the chosen class modulo $M$. The prime number theorem in progressions gives
$$
                \sum_{q\in\mathcal P}\log(q-1)
                          =(1+o(1))y/\varphi(M).
$$
Prime powers beyond their first exponent contribute $o_M(X)$. For example, for $l^j\le X^{3/4}$, $j\ge2$, Brun–Titchmarsh on the compatible combined progression bounds their log-weighted sum by $O_M(X/\log X)$ using $\sum_{l,j\ge2}\log l/\varphi(l^j)<\infty$. For powers above $X^{3/4}$ the elementary count of multiples, summed with their log weights, is $o(X)$ (for squares the tail is $O(X^{5/8}\log X)$, and higher powers have smaller order). Primes dividing the fixed modulus contribute $o_M(X)$ as well.

For $l\le X^{1/2}/\log^B X$ away from $M$, Bombieri–Vinogradov for the moduli $Ml$ bounds the first-power contribution by $(1/2+o(1))y/\varphi(M)$ after taking $B$ large. The error is uniform over the one reduced residue specifying $q=1\bmod l$ and the fixed progression. Above that threshold through $X^{3/5}$ use the interval Brun–Titchmarsh bound $2y/(\varphi(M)(l-1)\log(y/(Ml)))$. By partial summation the total of the latter first powers is at most
$$
      \left(2\int_{1/2}^{3/5}\frac{dt}{1-t}+o(1)\right)
                                  \frac{y}{\varphi(M)} .
$$
The cost $1/2+2\log(5/4)$ is strictly less than one. Hence $\gg_M X/\log X$ primes in $\mathcal P$ have $p=P^+(q-1)>X^{3/5}$. There is only one such factor and its exponent is one. The zero set established above can be discarded. Deligne's bound on the fixed finite sum gives $0<|Y(q)|\le C_\alpha\sqrt q<p$ for all sufficiently large remaining primes. Therefore the same *actual rational directional reading* is a $p$-unit.

For $m=(q-1)/p\le X^{2/5}$, a trivial order-$p$ label for $t_q(\alpha)$ would force a prime above $q$ to divide $\alpha^m-\bar\alpha^m$. These are nonzero algebraic integers, since $(\alpha)$ and $(\bar\alpha)$ are distinct prime ideals. Their absolute norms have logarithms $O_\alpha(m)$. Summing for $m\le X^{2/5}$ leaves only $O_\alpha(X^{4/5})$ exceptions. Finally $p>2\sqrt q+2$ for the remaining large pairs, so nonregularity requires $a_q(W)=2$ for $W=A,B$ or $C$. The CM norm representation then gives only $O(\sqrt X)$ such $q$, since the corresponding algebraic integer has fixed trace two and norm $q$. Each $p>X^{3/5}$ accounts for $O(X^{2/5})$ conductors through $q=1\bmod p$. This proves all the counts.

A proof that the full first angular moment is nonzero for infinitely many study primes would require control of the remaining coefficient sum. The short-conductor result above applies to the indicated genuine physical entry difference before that sum.
