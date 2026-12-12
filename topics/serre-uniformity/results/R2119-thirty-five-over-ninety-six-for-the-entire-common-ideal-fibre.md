# A $35/96$ bound for the entire common ideal fibre

Let $K$ have fundamental discriminant $-D$ with $D\to\infty$, and $G=\mathrm{Cl}(K)$. Use the setup of the [common ideal obstruction, §1](R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md). Thus $P=D^{\theta+o(1)}$ with $\theta>0$ fixed, supported on inert primes greater than 37. There is a multiplicative map $\Phi$ on ideals prime to $P$ with unit values modulo $P\mathcal O_K$, all twelfth powers, satisfying $\Phi((z))=z^{12}\bmod P$ for $P$-units. For $D^{1/2-o(1)}$ classes $x$ there are integral ideals $I_x$ in class $x$ of norm at most $D^{1+o(1)}$ with
$$
 I_x=(z_x)\mathfrak b_x,\qquad z_x\equiv R\lambda_x\bmod P,\qquad
     \lambda_x^{12}=\Phi(\mathfrak b_x)^{-1},
$$
where $\mathfrak b_x$ is prime to $P$, $\lambda_x$ is a unit and $R$ is a single arbitrary residue, possibly a nonunit.

**Theorem (proved).** These hypotheses imply
$$
                        \boxed{\ \theta\le 35/96\ }.                 \tag{1}
$$
Moreover for any fixed $\beta>0$ with $D^{\beta-o(1)}$ split prime ideal columns of norm $D^{\beta+o(1)}$ they imply
$$
          \theta\le \min\left(\frac14+\frac\beta2,\
                           \frac14+\frac\beta6+\frac7{96}\right).   \tag{2}
$$

## 1. Passing to a short prime table

Fix such a supply at $\beta$. For $c\in G$ let $a_c$ be an integral ideal of minimal norm in $c^{-1}$, hence primitive and prime to $P$. Retain $Na_c=D^{1/2+o(1)}$ by discarding classes with smaller norm as in §1 of the common ideal obstruction. On a dense graph we have $x=c/[b]$ among our classes, where $b$ runs through the distinct split prime columns. Choose generators $(\alpha_{cb})=a_c b I_x$. In reduced bases $(\xi_c,\eta_c)$ of $a_c$ write
$$
   \alpha_{cb}=\xi_c x_{cb}+\eta_c y_{cb},\qquad
      |x_{cb}|, |y_{cb}|\le D^{A+o(1)},\qquad A=\frac14+\frac\beta2 .
$$
This follows by the norm bound and the shortest length of $a_c$, which is $Na_c$. Exactly as in that obstruction, fix the common twelfth-root phase on a dense subgraph and obtain a factorization modulo $P$ in dimension two of the entire coordinate matrix on each complete rectangle. The row conversion to integral coordinates is invertible modulo $P$ since $Na_c$ is prime to $P$. No division by $R$ is used.

There is no bounded-rank complex scalar-product assignment to $\alpha_{cb}$ on any dense subgraph by the [short-column tensoring argument](R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent.md) and the row and column scalings in the common ideal obstruction, keeping a single sign if needed. Therefore $\theta\le A$ already, by the short relation proof there for any $\beta$ with $\theta>A$. Equivalently every $l$-square scalar coordinate minor is divisible by $P^{l-2}$, forcing rank bounded on complete rectangles if $\theta>A$, contrary to the tensoring argument after recombining the pairs.

## 2. The two rank bounds

Fix any $0<\rho<1/16$, and put
$$
                        \lambda=(1-2\rho)/4 .
$$
On each triple of selected rows take the three short forms of [the trilinear form theorem](R2119-a-strict-quarter-power-saving-in-every-selected-trilinear-ideal-block.md), now using coefficient exponent $\lambda$ instead of $23/100$. More precisely require that no nonzero integral trilinear relation of height at most $D^\rho$ hold on the three basis pairs. This excludes a power-small fraction of all triples: each of the $O(D^{8\rho})$ nonzero coefficient arrays vanishes on at most $3h^2$ choices by the polynomial grid bound on the distinct projective basis ratios, where $h=|G|$. The basis ratios are finite as the basis entries are nonzero. By §1 of that theorem the product of the six minima is at most $D^{1+o(1)}$, and the first two are at least $D^\rho$. Thus three independent forms with coefficient size at most $D^{\lambda+o(1)}$ exist. Each vanishes at the three directions $(-\eta_i,\xi_i)$.

Take $\rho$ sufficiently close to $1/16$ so that $\lambda<23/100$. Impose also the good tuple conditions of [the proportional direction theorem](R2119-proportional-angular-directions-cannot-annihilate-all-short-trilinear-forms.md) on every eight positions, meaning no short clique as in §2 there. The exceptional fraction is power-small and the chosen ideals meet the balance requirements. These and the preceding exclusions can all be imposed during selection, by §1 of [the conditional independence theorem](R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table.md).

Assume
$$
                        \theta>A+(\lambda-\beta)/3 .                \tag{3}
$$
For every fixed $m$ and $m$ selected rows satisfying the conditions, the joint rank of all the evaluated forms on any common columns avoiding $Nb\mid Na_i$ is $O(1+m^2)$ with constant independent of $m$. This is exactly §§2–3 of the trilinear form theorem with the new coefficient exponent, using the strict margin in (3). Discarding columns incident to $Nb\mid DNa_i$ costs only bounded degree per row.

We now prove a lower bound $\gg m^3$ on a selected rectangle for arbitrarily large fixed $m$, which will contradict (3). Apply the conditional independence theorem with final supports of size three. Its interpolation alternative gives $\theta\le A-\beta$, impossible by (3). In the case of independent multiaffine products, any choice of one nonzero form per triple gives rank $\binom m3$. It remains to use its leading directions $v_i=(V_i,-U_i)$ on common columns. With the notation here their angular functions are
$$
               g_i=\frac{l_i(v_i)}{\bar l_i(v_i)},
                     \qquad l_i(X,Y)=\xi_i X+\eta_i Y .
$$
They are nonzero with numerators zero and denominators nonzero modulo $b$. All identities are on the chosen dense columns, and we make the finitely many coefficient evaluation spaces persistent by further dense restriction as in §5 there. In particular all products of angular functions on triples can be treated this way, clearing the three fixed denominators for each triple. Each $g_i$ takes unboundedly many values, since a constant on a dense subset would reduce to zero at too many distinct prime ideals. More explicitly the constant, if it exists, has polynomial height from any one evaluation, and its numerator ideal has only boundedly many divisors of the specified prime size.

## 3. Separating the two angular cases

Partition the $m$ rows by proportionality of the angular functions. If every class has size less than $m/4$, a positive fraction of triples have three pairwise nonproportional functions, by choosing successively outside the previous classes. For every such triple the eight squarefree products have rank at least six. Indeed for each pair every bilinear relation has zero constant and zero full-product coefficient by the simultaneous zero and pole in §5 of the conditional theorem. Nonproportionality therefore gives rank four for each pair, persistently. Apply [§4 of the angular rank theorem](R2119-angular-rank-and-six-independent-products-for-every-selected-triple-of-ideal-rows.md) to get rank six or more. That proof requires only the pair ranks on dense subsets and the absence of constant angular functions there. The invertible changes $v_i\mapsto (\bar l_i(v_i),l_i(v_i))$ and column scaling give the same rank on the trilinear tensor. Consequently at least one of our three forms has nonzero leading evaluation on each such triple.

Otherwise take a class of size $\ge m/4$. Its projective directions on all the columns are related by rational projective isomorphisms sending each CM direction $(-\eta_i:\xi_i)$ to the next one. Indeed over $K$ the angular coordinate gives a projective isomorphism and the transitions are multiplications by fixed nonzero constants there. The transitions in the original coordinates carry at least three distinct rational points to rational points, hence are defined over $\mathbf Q$ by uniqueness of projective interpolation. They preserve the indicated CM directions since these have angular coordinate zero. Apply the proportional direction theorem to this class, of size at least 36 for large $m$. It gives a positive fraction of its triples on which one of the forms does not vanish identically on the diagonal parameter. The restriction is a binary cubic, so the unbounded number of parameter values gives nonzero evaluation on the columns as well.

In both cases choose one such form on each of $\gg m^3$ triples. Persistence makes the nonzero leading evaluations nonzero on dense subsets. By §5 of the conditional independence theorem the evaluated forms are jointly independent across these different supports. This contradiction proves $\theta\le A+(\lambda-\beta)/3$. Letting $\rho$ tend to $1/16$ yields (2).

## 4. Unconditional column supply for (1)

By the Burgess ideal count used in the common ideal obstruction, for each fixed exponent $u>1/4$ there are $D^{u-o(1)}$ primitive ideals of norm $\le D^u$. Let $u_*$ be the infimum of all positive exponents with full-exponent primitive supply on subsequences, allowing $D^{o(1)}$ slack in the cutoff. Thus $u_*\le1/4$. If it is zero, the tensoring theorem with arbitrarily small fixed positive exponents gives $\theta\le1/4$. Otherwise [the least-exponent argument, §3](R2119-the-full-column-exponent-from-high-order-interpolation-at-the-ideal-of-each-column.md) gives full-exponent split prime supply at $\beta=u_*$ along a further subsequence. Formula (2) then gives
$$
                   \theta\le\frac14+\frac1{24}+\frac7{96}
                         =\frac{35}{96}.
$$

## 5. The implication for actual curves

Use $P$ now for the actual enhanced product for one actual Cartan field of ordinary class number $>1$, as in [the fixed-saving theorem](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md). If on an exceptional sequence $P=D^{\theta+o(1)}$ with $\theta>35/96$, every sequence of dyadic intervals of split primes of size $T$ with
$$
               1/2+\epsilon\le \log_D T\le 2\theta-\epsilon
$$
for fixed $\epsilon>0$ must have a power saving relative to $T$ in the count of those primes. Otherwise take a subsequence of full-exponent supply. The split true poles cost $O(1+T/\sqrt P)$ as in §1 of the fixed-saving theorem. Prime ideals of distinct rational norms in a class satisfy the angular separation count there, so one gets $D^{1/2-o(1)}$ classes each having $(T/\sqrt D)D^{-o(1)}$ such primes. The trace and dual-ideal argument of that section applies with the same strict margin $\sqrt T\le P D^{-\epsilon/2}$ up to a subpower factor. It gives exactly the common ideal data excluded above. This proves the assertion. The shorter-interval theorem used previously gives some fixed saving below $3/4$ in the supply endpoint. By itself it does not give the endpoint $35/48$ required to infer the same $35/96$ bound for all actual products.
