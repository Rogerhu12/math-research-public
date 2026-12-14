# The saturated affine lattice of genuine quadratic modular-symbol origins and one fixed full-rank CM product matrix with the original reduction at simultaneous study primes

Keep $E:y^2=x^3+225$, $N=24300$ and the fixed integrally normalized even modular symbol $F(x)$ from the [original prime-conductor integer](2026-12-13-one-integer-at-each-split-prime-reads-all-usual-primary-lengths-to-the-full-first-invariant-factor-of-the-reduction.md). For a good prime $q$, $n=q-1$, generator $g$ and $j\in\mathbf Z/n$, put $m_j=F((g^j\bmod q)/q)$ and $w(j)=\binom{[j]_n}{2}$, where $[j]_n$ is the representative from $0$ to $n-1$. Define integers
$$
 h_{\epsilon,s}=\sum_{j\bmod n}m_j w(\epsilon j+s),\qquad
    \epsilon\in\{1,-1\},\quad s\in\mathbf Z/n,\qquad H_q=h_{+,0}.
$$
These are changes of generator orientation and origin on the original Dirichlet ray. They keep the elliptic argument and the original curve.

**Theorem.** There is a fixed reduced progression of primes $q$ split in $K=\mathbf Q(\sqrt{-3})$, with $q\equiv3\bmod4$, and a fixed nonzero integer $c$, such that
$$
     0<D'_q:=\gcd_{\epsilon,s}(h_{\epsilon,s}-H_q)\mid |c|(q-1)/2.
                                                                    \tag{1}
$$
Outside the finite set of exceptions in the [original semiabelian comparison](2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md) and the primes of $2c$ one has simultaneously for all primes $p$
$$
        v_p(D'_q)=v_p(q-1),\qquad
  v_p(\gcd_{\epsilon,s}h_{\epsilon,s})
                           =\min(v_p H_q,v_p(q-1)).                    \tag{2}
$$
The smallest positive representative of $H_q$ in this affine lattice is an integral combination of the actual $h_{\epsilon,s}$ whose coefficients add to one. It has size at most $|c|(q-1)/2$ and preserves every retained original prime-power reading. This is a bound on genuine changes of origin, in addition to the formal possibility of reducing an arbitrary integer modulo a chosen modulus.

There also exist, for every sufficiently large $m$, a single such $q=q_m$, $\log q=O_E(m)$, and a fixed rational matrix of size $m+1$ with nonzero determinant of logarithmic height $O_E(m^2)$, on which the original $c_p=0$ forces reduction of the whole matrix to zero modulo $p^{v_p(q-1)}$ for every retained $p\le m$ outside a fixed finite set. This matrix evaluates the [two rank-zero CM products](2026-12-14-the-untraced-rank-zero-product-closes-in-the-original-dilations-and-its-full-ideal-matrix-is-diagonalized-by-mobius-differences-at-a-fixed-rational-point.md) on the *original Dirichlet modular symbol*. The prime-power information shared by these evaluations is quantified below, including its saturation threshold.

## Two fixed entries on a compatible progression

Fix the complex modular integral giving $F$. For $\gamma\in\Gamma_0(N)$ the difference $F(\gamma x)-F(x)$ is independent of $x$: for the complex integral it is its period from infinity to $\gamma\infty$, and the conjugate or real even part has the same additive period property, with the fixed sign convention. The resulting group homomorphism to the real period lattice has a nonzero image; the even part of a nonzero weight-two newform is a nonzero real cohomology class. Every finite-index subgroup retains nonzero image.

Choose $\gamma_0\in\Gamma_0(N)$ with first column $(u_0,v_0)$, $v_0\ne0$, and $u_0\equiv-1\bmod4$, $u_0\equiv1\bmod3$. One can take $v_0=N$ and complete any such primitive column to determinant one. Choose $\gamma_1=\eta\gamma_0$ with $\eta$ in the principal congruence subgroup of level $|v_0|$, having nonzero even period and $v_1\ne0$. Powers allow avoiding the zero denominator (or the cusp stabilizer, on which the period vanishes). Thus $u_1\equiv u_0\bmod |v_0|$, $v_0\mid v_1$, and $c=F(u_1/v_1)-F(u_0/v_0)\ne0$ in the chosen integral normalization. For all primes $q\equiv u_1^{-1}\bmod |v_1|$, one also has $q\equiv u_i^{-1}\bmod |v_i|$ for both columns. Put $a_i=(u_iq-1)/v_i$. The matrix with columns $(u_i,v_i)$, $(a_i,q)$ belongs to $\Gamma_0(N)$. Consequently
$$
                    F(a_1/q)-F(a_0/q)=c.
$$
The $a_i$ are nonzero modulo $q$ outside fixed exceptions, so the actual cyclic table has two entries with this fixed difference. It is even: $m_{j+n/2}=m_j$. This progression is $1\bmod3$ and $3\bmod4$, as required.

## The exact affine content

Write $b=n/2$, an odd integer. The first cyclic difference of $w$ is $[j]_n-\binom n2{\bf1}_{j=n-1}$. Its third difference divided by $b$ is supported on $n-3,n-2,n-1$, with coefficients $-(n-1),2(n-2),3-n$. The polynomial of these three successive coefficients factors as
$$
               (T-1)A(T),\qquad A(T)=(3-n)T+n-1.                     \tag{3}
$$
Unit monomial shifts and reversals preserve all the assertions about cyclic sequences below. If every shift and both orientations of the quadratic moment have the same residue modulo $l^e$, all their third differences vanish there. For $e>v_l(b)$ put $k=e-v_l(b)$. In the group ring for the period-$b$ sequence $m$ over $\mathbf Z/l^k$, this gives the two identities
$$
            A(T)(T-1)m=0,\qquad T A(T^{-1})(T-1)m=0.                \tag{4}
$$
Using both orientations here is essential.

For $l$ odd the two linear polynomials multiplying $(T-1)m$ in (4) have no common zero on $T^b=1$ in $\overline{\mathbf F}_l$. If a coefficient degenerates, one of the polynomials is an invertible monomial or constant. Otherwise a common root must equal its inverse. At $1$ the value is $2$; the other possibility $-1$ is outside $T^b=1$ since $b$ is odd. Thus the two multipliers generate the unit ideal on this group ring modulo $l$, and after lifting also modulo $l^k$. We conclude $(T-1)m=0\bmod l^k$. At $l=2$ the constant and augmentation parts split integrally because $b$ is odd. The reduction $A(T)=T+1$ acts invertibly on the augmentation part: $T^b-1$ is separable modulo two. Since $(T-1)m$ lies there, the same conclusion holds. The fixed difference of the two entries proves $l^k\mid c$. The same argument in characteristic zero rules out all the moments being constant across shifts and orientations. This proves (1).

For every retained odd $p^a\mid n$, the original cyclic modular-symbol element has constant and linear coefficients zero modulo $p^a$ at the augmentation by the [comparison on all good auxiliary primes](2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md). Multiplying by a group monomial or replacing the generator by its inverse preserves the quadratic coefficient there: the scale from inversion at degree two is $(-1)^2$. Equivalently expand $\binom{\epsilon j+s}{2}$ modulo $p^a$; wrapping changes no residue as $p$ is odd. Thus $h_{\epsilon,s}\equiv H_q\bmod p^a$. Together with (1) and $\gcd_{\epsilon,s} h_{\epsilon,s}=\gcd(H_q,D'_q)$ this gives (2), also for $p\nmid n$. The affine lattice of all integral combinations with coefficient sum one is exactly $H_q+D'_q\mathbf Z$, by the definition of gcd.

## A common rational matrix of original readings

Choose $q$ in the fixed progression and additionally $q\equiv1$ modulo all primes up to $m$ outside the fixed primes dividing $6v_1$. The Chinese remainder theorem and [Linnik's polynomial bound for the least prime in a progression](https://www.impan.pl/shop/en/publication/transaction/download/product/83078) allow $\log q=O_E(m)$, using the usual $\sum_{p\le m}\log p=O(m)$. Choose an orientation and $s_*$ with $h_*=h_{\epsilon,s_*}\ne0$, possible by (1). Replacing the generator by its inverse identifies this with the positive orientation for the remainder.

The original Dirichlet projection gives the modular-symbol reading on the basis of original dilations $V_{\mathfrak d}$ of the preceding result, for $(N\mathfrak d,qf)=1$:
$$
 x_{\mathfrak d}
    =\psi_{225}(\mathfrak d)\,
              h_{+,\,s_*-\operatorname{ind}_g(N\mathfrak d)}.          \tag{5}
$$
Here the minus sign corresponds to writing the group element with coefficient at the input rather than its inverse. Indeed in the complete primitive $q$-table of $G([d]Z)$ the change of labels $T\mapsto[d]T$ is a permutation and multiplies the two-sided norm label by $N\mathfrak d$. Evaluation with the input label therefore shifts its exponent by $-\operatorname{ind}_g N\mathfrak d$. The prefactor in $V_{\mathfrak d}$ is $d/\chi(d)=\psi_{225}(\mathfrak d)$. Equivalently (5) directly defines the reading by applying that same norm-label permutation to the actual even modular-symbol group ring of $E$. One first keeps the even Dirichlet part, since the modular symbol in use is even. At every nontrivial even character of prime conductor the Birch--Stevens formula supplies the same Dirichlet Gauss convolution and fixed period normalization for all the dilations. At the trivial character both augmentations vanish since $L(E,1)=0$. Fourier inversion on the even group therefore gives the corresponding comparison in characteristic zero, and the common convolution commutes with monomial translations. Inversion of the character convention reverses all the shifts together. No multiplicativity of the quadratic moment itself is asserted.

Use the divisor-closed index set consisting of the unit ideal and $m$ distinct inert rational primes $(l_j)$ away from $f$. They can be chosen to satisfy
$$
 l_j\equiv2\bmod b,\qquad
         -\operatorname{ind}_g(l_j^2)=s_j-s_* \pmod n,
             \qquad |h_*|<l_j,\qquad
                       \log l_j=O_E(\log q+\log(2m)),                \tag{6}
$$
for any prescribed $m$ offsets $s_j-s_*$ in $2\mathbf Z/n$. Indeed $3\mid b$, so this forces inertness and the prescribed class is a unit modulo $b$. Choose an appropriate nonzero residue for $l_j$ modulo $q$ and lift it to a class modulo $q^6$ whose least nonnegative member exceeds $q^5$. For all large $q$ this exceeds $|h_*|$: each original modular symbol with denominator $q$ is $O_E(\log q)$ by decomposing its continued-fraction path into $O(\log q)$ translates of edges from a fixed finite Manin-symbol list. There are $n$ terms with quadratic weights $O(q^2)$. To ensure distinct primes include different nonzero residues at a further prime $r$ of polynomial size in $q+m$, coprime to $bq$, with $r>m+1$ (for example take $r$ between $2(q+m+1)$ and $4(q+m+1)$). Linnik applied to the combined progression proves (6). All finite exceptional primes can be excluded by size.

At such an inert ideal, $\psi_{225}((l_j))=\nu((l_j))=-l_j$ by the trivial nebentype and CM. The Möbius differences and triangular pivots appearing in the preceding product matrix now have the explicit values
$$
      y_1=h_*,\qquad y_{(l_j)}=-l_j h_{+,s_j}-h_*,
       \qquad 1-L((l_j))=\frac{l_j^2+l_j}{l_j^2-1}.
$$
They are nonzero over $\mathbf Q$: if $h_{+,s_j}=0$ the middle expression is $-h_*$, and otherwise $l_j>|h_*|$. The normalized matrix of the old projected rank-zero products in this reading is therefore rational with nonzero determinant
$$
             h_* \prod_{j=1}^{m}
                        \frac{l_j}{l_j-1}(-l_j h_{+,s_j}-h_*).       \tag{7}
$$
Using (6), the displayed bound on all $h_{+,s}$, and $\log q=O_E(m)$ gives logarithmic height $O_E(m^2)$ for (7). The normalized entries here include the two triangular changes of basis from the preceding result if desired. There is also a common denominator independent of study primes dividing $b$ in the retained range: each of the denominators $l_j^2-1$ in the original evaluation matrix is a unit there, since $l_j\equiv2$ and those primes exceed three.

For every retained $p>3$ dividing $n$, all moments in (7) have the same residue $H_q\bmod p^a$ with $a=v_p(n)$. The rational factors $l_j/(l_j-1)$ and $l_j+1$ are units at $p$. The normalized matrix modulo $p^a$ consequently is $H_q$ times an invertible matrix over $\mathbf Z/p^a$ by the same Möbius decomposition, including the columns at $1$ and all the $(l_j)$. In particular the entire common matrix vanishes at each such modulus if the original usual primary is infinite at $p$. If $v_p(H_q)<a$, its determinant has exact valuation $(m+1)v_p(H_q)$. The shift lattice bound (1) and this literal common matrix leave open a strict upper bound saving an unbounded factor over the full product of the bad prime powers: repeating this scalar in (7) also repeats the cost of the scalar in the archimedean estimate.
