# All cusp moments of the two original tangents and their zero node

Work on the simultaneous split ray of the fixed Gaussian cusp series, at all sufficiently large study primes. Let $X=X_1(N)$, $N=4\cdot137\cdot73$, and $Y=X\setminus\{\text{cusps}\}$. Use the common weight-one meromorphic section $h$ of the two-small-prime supersingular calculation. For $i=1,2$ write $d_i=137,219$ and $b=(2\sqrt2\,i)^{-1}$. Fix embeddings of the tame algebraic data. A bar on a number at a study place below denotes reduction there.

There is one fixed integer polynomial $P$ and a fixed finite list of regular functions $Z_0=1,Z_1,\ldots,Z_e$ on $Y$ over a number field, with the following properties. Set $y=P(j)$, let $S_p$ be the geometric supersingular points of $X$ and write $k=\overline{\mathbf F}_p$. For the actual mod-$p$ tangents $D_i$ form the cusp moments
$$
 F_{i,m,t}=\sum_{c}w_c\,\operatorname{CT}\big(h_c(D_i)_c(Z_t)_c\,y_c^m\big)
 \quad(m\ge0,\ 0\le t\le e).                                        \tag{1}
$$
All expansions are in the Tate differential at the chosen cusp scalings. The $w_c$ are the effective widths on this common fine curve. Fixed poles of $Z_t$ or $y$ at cusps are allowed in the constant terms. Define $B_i=\overline{M'_{d_i}(0)/b}$.

**The full sequence.** Write $R_i(s)=\operatorname{Res}_s\operatorname{KS}(hD_i)$ for $s\in S_p$. All the $y(s)$ are nonzero and belong to $\mathbf F_{p^2}$. With the convention $0^0=1$, one has, for every $m$ and every listed test,
$$
 F_{i,m,t}=-B_i\,0^m-
   \sum_{u\in y(S_p)}u^m
        \sum_{\substack{s\in S_p\\y(s)=u}}Z_t(s)R_i(s).                \tag{2}
$$
For any $u\ne0$ the vector of its coefficients as $t$ runs through the one fixed list recovers all the individual residues in that fiber over $k$. In particular no cancellation between level marks over a common $j$ or between distinct $j$ with equal $P(j)$ loses their support. Every test gives precisely the same original zero-node coefficient in (2).

**The construction over the integers.** Take a fixed field $F$ containing the coefficients of $h$ and the marked section data. The ordinary poles of $h$ are simple. Indeed the original section prescribes simple principal parts, the prime-to-level Hecke correspondences used for these parts are étale at the smooth fine moduli in characteristic zero, and the forgetful maps from $X$ are étale on the noncuspidal locus of the target fine modular curves. The finite diamond sums and the optional holomorphic summand preserve this pole bound. All these poles lie above fixed Gaussian CM $j$-invariants. Take a nonempty Galois-stable multiset of these algebraic integers and let $P(J)$ be the product of $J-j_0$ over it. If necessary include $1728$. Then $P\in\mathbf Z[J]$ is monic. Every zero of $P(j)$ at good split primes is ordinary, since the original CM field is $\mathbf Q(i)$, all the conjugate CM curves have the same CM field, and the primes may avoid the finitely many conductors. The added Gaussian point has the same property. Supersingular $j$-invariants belong to $\mathbf F_{p^2}$; this assertion about $y$ imposes no splitting condition on the geometric fine level labels.

The proper finite nonconstant map $j:X_F\to\mathbf P^1_F$ has exactly the cusps over $\infty$. Its restriction $Y_F\to\mathbf A^1_y$ is finite, by composition with the finite polynomial $P$. The coordinate ring of $Y_F$ is a finite torsion-free $F[y]$-module, hence free of rank $e=\deg(y:X_F\to\mathbf P^1_F)$. Choose a basis $u_1,\ldots,u_e$, and put
$$
                         Z_0=1,\qquad Z_t=1+y u_t,\quad 1\le t\le e.  \tag{3}
$$
After inverting finitely many fixed primes this basis works on every special fiber. To see this, use the ordinary compactified fine modular curve over the localized ring of integers with its finite $j$-map, invert the level and the fixed primes needed for smooth reduction and the cuspidal divisor, and remove the cusps. The resulting coordinate ring is finite over $\mathcal O_F[1/L][y]$. Enlarge $L$ to define the chosen basis elements there. The kernel and cokernel of the map from the free module on the $u_t$ vanish after tensoring with $F$ and are finitely generated over $\mathcal O_F[1/L][y]$. A single nonzero element of $\mathcal O_F$ kills their finite sets of generators; invert its rational norm. The assertions then survive arbitrary base change. Also enlarge $L$ to spread the polar divisors and their principal parts with the stated orders; all interior poles of $h$ remain simple and occur at $y=0$.

For $u\in k^\times$ the images of the $u_t$ span the coordinate algebra of the fiber $y=u$. Passing to its reduced geometric points is a surjection onto a product of copies of $k$, even for a ramified fiber. In that quotient $\{Z_0,Z_1,\ldots,Z_e\}$ spans, since $Z_t-Z_0=u u_t$. This proves the recovery statement by ordinary duality with the vector of point weights. At every original ordinary pole $Z_t=1$, and these functions have no interior poles.

**The differential giving (2).** At precision one use $N_i=(H_{i,-,p-1}-H_{i,+,p-1})/((1+p)^{p-1}-1)\bmod p$, of weight $p$, and the Hasse invariant $A$. By the original ordinary specialization $D_i=N_i/A$ on the ordinary locus. Thus it is a meromorphic weight-one section with at most simple poles at the supersingular points; $A$ has simple zeros on the common smooth fine curve. It is holomorphic at ordinary marks and its Fourier expansion at every cusp is the actual stabilized tangent. The sum of ordinary residues of $\operatorname{KS}(hD_i)$ is $B_i$, by the fixed meromorphic test and its degree-normalized diamond pullback. Possible cancellation at repeated ordinary points is already included in that equality. Multiplication by $Z_t y^m$ multiplies each simple ordinary residue by $0^m$, and the supersingular residues by $Z_t(s)y(s)^m$. Elsewhere on $Y$ the differential is regular. At a cusp the Kodaira–Spencer factor for the square of the Tate differential is $w_c\,dq_c/q_c$. The residue theorem now gives (2), with its indicated sign. Only the first digit of the original derivatives is used.

**Ranks and the full recurrence.** For $\mathbf a=(a_1,a_2)\in k^2$, put $R_{\mathbf a}=a_1R_1+a_2R_2$, $B_{\mathbf a}=a_1B_1+a_2B_2$, and $F_{\mathbf a,m}=(\sum_i a_iF_{i,m,t})_{0\le t\le e}$. Let
$$
    U_{\mathbf a}=\{u\in y(S_p): R_{\mathbf a}(s)\ne0
                            \text{ for some }s\text{ with }y(s)=u\}.
$$
The support theorem for the original two small prime tests gives $|U_{\mathbf a}|\gg p/(\log p)^2$ for every nonzero $\mathbf a$, since each geometric $y$-fiber has at most $e$ distinct points. This uses the two original residue arrays of the common $h$, with the same old marking for both. The implied constant absorbs $e$.

Let $S$ be forward shift of an infinite sequence in $m$. Its monic minimal recurrence on $F_{\mathbf a}$ is exactly
$$
         S^{\mathbf1_{B_{\mathbf a}\ne0}}
                      \prod_{u\in U_{\mathbf a}}(S-u).                  \tag{4}
$$
Indeed (3) ensures that every indicated nonzero node has a nonzero coefficient vector. The node $0$ has coefficient $-B_{\mathbf a}(1,\ldots,1)$. For distinct nodes the sequences $u^m$ are independent even for vector-valued coefficients: ordinary interpolation in the shift separates each node, or one can invert the finite Vandermonde matrix starting at $m=0$. This proves (4), including the zero sequence with empty product. In particular the same polynomial $Q_p(S)=\prod_{u\in y(S_p)}(S-u)$ works on the shifted sequence for every row. Applied at $m=0$ without a preliminary shift it gives
$$
                     (Q_p(S)F_{\mathbf a})_0
                              =-Q_p(0) B_{\mathbf a}(1,\ldots,1).        \tag{5}
$$
It follows also that $F_{\mathbf a,m+p^2-1}=F_{\mathbf a,m}$ at $m\ge1$ and $F_{\mathbf a,p^2-1}-F_{\mathbf a,0}=B_{\mathbf a}(1,\ldots,1)$. These formulas preserve the old markings in their zero-node term.

For a finite rank test choose $L\ge1+|y(S_p)|$ and put the vectors $F_{\mathbf a,j+k}$ in a block matrix with scalar row index $(j,t)$, $0\le j<L$, and column $0\le k<L$. Its rank is $|U_{\mathbf a}|+\mathbf1_{B_{\mathbf a}\ne0}$. Shifting every entry forward once gives rank $|U_{\mathbf a}|$. To verify this, factor through the nodes as the column of their coefficient vectors tensored with $(1,u,\ldots,u^{L-1})$ and the ordinary Vandermonde matrix in $k$. The first factor is injective by interpolation and nonzero coefficient vectors, and the second is surjective. Shifting removes exactly the possible zero node. Thus both derivatives vanishing in their first digit is equivalent to absence of the zero node from the two original vector sequences. The many nonzero supersingular nodes alone decide neither case.

**Its fixed symbolic coefficients.** The same comparison uses the fixed Gaussian symbols, not a new ordinary test vector. At a common cusp use the level-specific finite Weil row $U_{i,c}$ with its exponents written in the common parameter $t=q^{1/N}$. The earlier formula pulls back to $(D_i)_c=\overline{\ell_p((1-V_p)U_{i,c})}$. In applying $V_p$ replace $t$ by $t^p$. For each $m$ and each fixed test $Z_\nu$ the constant term in (1) is therefore a linear combination of the same norm-one Gaussian logarithms. With $m\le C p$ for fixed $C$, the ordinary correction uses only a fixed finite set of symbols: the pole order in the common parameter of $h_c (Z_\nu)_c P(j)^m$ is at most $N\,m\deg P+O(1)$, while the exponents of $V_pU_{i,c}$ are multiples of $p$ and start at a positive multiple of $p$. This bound is uniform in the geometric cusps and in the fixed list (3). The logarithmic vector and the polynomial $Q_p$ both depend on the study prime. Formula (5) supplies a common recurrence for all its moments, including the original endpoint when $B_{\mathbf a}=0$. Divisibility of a fixed characteristic-zero determinant simultaneously by many study primes remains open.
