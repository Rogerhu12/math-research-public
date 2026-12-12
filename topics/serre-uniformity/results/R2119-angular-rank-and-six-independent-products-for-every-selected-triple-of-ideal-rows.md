# Angular independence on the short ideal table and six products on every triple

Let $K$ vary through imaginary quadratic fields of absolute discriminant $D\to\infty$. Write $G=\mathrm{Cl}(K)$ and $h=|G|=D^{1/2+o(1)}$. For $x$ in a subset $S$ of $G$ fix integral ideals $I_x$ of class $x$ and norm at most $D^C$ for a fixed $C$. Take $D^{\beta+o(1)}$ distinct **primitive** integral ideals $b$ of norm $\le D^{\beta+o(1)}$ for fixed $\beta>0$. A graph on $G$ times this column set has $D^{1/2+\beta-o(1)}$ edges and $x=c/[b]\in S$ on its edges. Such a graph, or a subset of vertices of the full exponent on its side, will be called dense. Subsequences are allowed.

Choose minimal integral representatives $a_c$ of $c^{-1}$ and generators
$$
             (\alpha_{cb})=a_c b I_{c/[b]},\qquad
             g_c(b)=\alpha_{cb}/\overline{\alpha_{cb}} .
$$
The choice of sign has no effect.

**Theorem (proved).** The angular entries $g_c(b)$ do not admit a bounded-dimensional complex scalar-product factorization on any dense subgraph. For every fixed $m\ge3$ one can select $m$ distinct rows and a dense set of common columns such that on **every dense subset** of these columns, even after passing to subsequences,

* the $m$ angular functions are linearly independent,
* for each pair $u,v$ of these functions the four functions $1,u,v,uv$ are independent,
* for each triple $u,v,w$ the eight squarefree products including $1$ have rank at least six.

The same product ranks hold for the integral tensor coordinates of the corresponding pairs or triples of generators, written in any integral basis of $a_c$ for each row. If the row basis is $(\xi_c,\eta_c)$ the selection can additionally ensure that on every ordered triple of distinct selected rows no nonzero integral trilinear form of coefficient sup norm at most $D^{1/25}$ vanishes on the three basis pairs $(\xi_c,\eta_c)$.

## 1. The angular table

Use $\lambda$ of [the full table theorem](R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md) and set $\Lambda=\lambda/\bar\lambda$. Then
$$
            \Lambda((z))=z/\bar z,\qquad
            g_c(b)=\Lambda(a_c)\Lambda(b)\Lambda(I_{c/[b]}).
$$
The same full table obstruction holds for $f(x)=\Lambda(I_x)$. We spell out the changes to the proof, especially to the ideal class used in the energy estimate.

Sections 1–2 there are pure linear algebra and counting. If a bounded-rank dense factorization exists on $G\times G$, they supply the same matrices $M_x,T_d$ satisfying the commuting law on dense tuples. In §3 the entries after extracting the row, column and common factors with $\Lambda$ instead of $\lambda$ are $z/\bar z$ for the same signed generators $z$ of the principal fractional ideals there. They still lie in $K$ and have polynomial height. In the displayed law (4) of that section replace the ideal of the scalar by
$$
               \mathfrak c/\bar{\mathfrak c},
         \qquad \mathfrak c=U_{tde}U_t/(U_{td}U_{te}),
$$
since the scalar is now $\Lambda(\mathfrak c)$. The common eigenline argument gives the fractional ideals
$$
          J_d=(\alpha_d)\,
              \frac{U_{td}/U_t}{\overline{U_{td}/U_t}}\mathcal O_L
$$
in a bounded-degree extension of $K$, with polynomial numerator and denominator norms and the same product law on $h^2D^{-o(1)}$ pairs. Here $\alpha_d$ denotes an eigenvalue as in that proof. Their classes are the extensions of $d^2$. The extension map has bounded kernel by the unit cohomology argument there. Also $|G[2]|=D^{o(1)}$. Indeed if an ideal $J$ represents a two-torsion class then $J/\bar J=(z)$ with $z\bar z=1$. Write $z=y/\bar y$ using $y=1+z$ unless $z=-1$, when one takes $y=\sqrt{-D}$. Thus $J/(y)$ is invariant, and modulo rational ideals is a product of distinct ramified primes. There are at most $2^{\omega(D)}$ such products. So the repetition bound for $J_d$ is $D^{o(1)}$, enough for the same energy contradiction in §4, since the fourth power of the multiplicity still costs only $D^{o(1)}$.

Now [tensoring and the energy comparison](R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent.md) give the assertion on the short table. Indeed their arguments use only the full table obstruction and the column labels and norms, and column inversion leaves ratio energy unchanged.

## 2. Two required projective points

We may thin the graph so that uniformly on its edges
$$
                   \gcd(Nb,D\,Na_c\,NI_{c/[b]})=D^{o(1)}.             \tag{1}
$$
For any fixed positive $\delta$, pairs with $\gcd(Nb,Na_c)\ge D^\delta$ number at most $hD^{\beta-\delta+o(1)}$, by fixing $c$, choosing a divisor of $Na_c$ and counting ideal norms divisible by this divisor. The number of ideals of each norm has the divisor bound. For $NI_{c/[b]}$ fix $x=c/[b]$ instead. For $D$ itself choose a divisor of $D$ and count the column norms in exactly the same way, with a free choice of row. Combining the three counts and letting $\delta$ decrease sufficiently slowly proves (1).

Fix finitely many rows on a dense common column set. Any multilinear polynomial relation over $K$ among their $g_c$ with integral coefficients of polynomial size must have zero constant coefficient and zero full-product coefficient. In fact multiply through by the product of the conjugate generators. Modulo $b$ every term except the constant vanishes. Each conjugate generator has ideal gcd with $b$ of norm $D^{o(1)}$ by (1). Indeed primitivity implies that only ramified primes can divide both $b$ and $\bar b$, and each occurs at most once in $b$, so the extra norm from their ideal gcd is at most $\gcd(Nb,D)$. If the constant coefficient is nonzero then each $b$ is the product of a divisor ideal of this fixed coefficient and an ideal of norm $D^{o(1)}$. This allows only $D^{o(1)}$ columns, a contradiction. Modulo $\bar b$ the same argument treats the full-product coefficient. In particular the homogenized relations vanish at the two simultaneous points zero and infinity.

This conclusion holds for the whole complex vector space of relations. Its defining evaluation matrix can be cleared by the indicated products so that it has integral entries in $K$ of polynomial size, since $Na_c\ll\sqrt D$ and the number of rows is fixed. By maximal minors its kernel has a basis of the stipulated height and integrality. The argument also shows that no one angular function can be constant on any dense subset.

## 3. Choosing rows

Remove low-degree columns so all remaining columns have $D^{1/2-o(1)}$ incident rows and still have a dense set of edges. Choose one row at a time as in [the persistent rank selection, §1](R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale.md), using complex rank. Explicitly, after a fixed prefix take a row of dense degree into the current dense common columns. If every admissible such row has a dense subset with a dependence on the prefix along some subsequence, the maximum size of such a dependence set has full exponent uniformly on these rows. Otherwise choose the rows on which that maximum has a fixed exponent loss, obtaining persistence for the next row. In the former case the prefix column vectors and the coefficients in these dependences would give a forbidden dense bounded-rank factorization by §1. Here one may restrict to $D^{1/2-o(1)}$ rows of degree $D^{\beta-o(1)}$ by counting incidences. The fixed rank requirement on earlier prefixes persists by restriction. This argument allows discarding any $O(D^{1/2-\nu})$ rows at each step for fixed $\nu>0$.

In particular, keep all current tuples of up to three basis pairs free from nonzero integral multilinear relations of coefficient bound $D^{1/25}$. At the next step fix previous slots and such a nonzero coefficient array. Its specialization to the last pair is nonzero by the conditions for shorter tuples, applied to a nonzero slice. Thus it forbids at most one additional class, as the projective ratio of a basis determines its ideal up to multiplication by $K^\times$. All orders and choices together exclude only $O_m(D^{8/25})$ rows. This proves the extra assertion.

For a chosen pair the two excluded coefficients of §2 leave only a linear combination of $u,v$. Persistence excludes it. This proves the rank-four assertion.

## 4. The third row

Let $W$ be the span of $1,u,v,uv$ on any dense subset of the chosen columns. Suppose $\dim(W+wW)\le5$. Put
$$
                 H_j=\{a\in W:w^i a\in W\ (0\le i\le j)\}.
$$
Then $\dim H_1\ge3$ since $w$ never vanishes. The map $a\mapsto wa$ injects $H_j/H_{j+1}$ into $H_{j-1}/H_j$ for $j\ge1$. Thus $H_3$ contains a nonzero $a$. Its support is dense, since otherwise $a$ vanishes on a dense subset, contrary to persistent rank four. On this support $w$ takes an unbounded number of distinct values, by §2 and pigeonhole. Hence $a,wa,w^2a,w^3a$ are independent and form a basis of $W$ for large $D$.

Write $1,u,v,uv$ as $a$ times polynomials $P_0,P_1,P_2,P_3$ in $w$ of degree at most three. As $w$ takes more than six values on the support, $P_0P_3=P_1P_2$ identically. The map given by the four polynomials, homogenized and with common factors removed, has degree at most three in the Segre embedding. Equivalently, if $P_1/P_0=A/B$ and $P_2/P_0=C/E$ in reduced form, the four polynomials are a common rational multiple of $(BE,AE,BC,AC)$, whose gcd is one. The multiple must be polynomial, so the sum of the two rational-function degrees is at most three. Neither function is constant by §2. One has degree one, giving a nonzero bilinear relation between $w$ and $u$ or $v$ on a dense subset, impossible. This proves rank at least six.

Finally passing from $(1,g_c)$ to $(\overline{\alpha_{cb}},\alpha_{cb})$ multiplies each value by a nonzero scalar. In a product tensor the whole column is thereby scaled by a nonzero scalar. The change to the two integral coordinates is an invertible linear map for each row since its basis is real-linearly independent. This proves the integral-coordinate assertion. Ranks on distinct triples have not been added together.
