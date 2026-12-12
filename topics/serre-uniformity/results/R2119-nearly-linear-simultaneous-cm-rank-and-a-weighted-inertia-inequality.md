# A nearly linear simultaneous CM rank and a weighted inertia inequality

Let $p$ be a sufficiently large prime and put $X=p/\log p$. We use $X_{\rm ns}^+(p)$, $J_p$, $Z_D$, $z_D$ and the individual inertia labels from [the disjoint simple zero theorem](R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md). In particular $-D$ is a negative fundamental discriminant with $p$ inert and $z_D$ is its maximal-order CM orbit with degree corrected by a geometric cusp, in the rationalized Mordell–Weil space.

For $s^v\Vert p-1$ the orders $d$ and weights $c_d$ in [the individual inertia-order theorem](R2119-multiplying-rational-rank-bounds-at-each-individual-inertia-order.md) are
$$
\begin{array}{c|c|c}
 &d\in\mathcal D_s&c_d\\ \hline
s\text{ odd} &s^j,\quad 1\le j\le v&1\\
s=2,\ v\ge2& 2 &2\\
s=2,\ v\ge2& 2^j,\quad 2\le j\le v-1 &1\\
s=2,\ v=1&2^{v_2(p+1)} &1 .
\end{array}
$$
There are $D_d=\varphi(d)/2$ labels at order $d>2$, with $D_2=1$. A label fixes the trace $\zeta_d+\zeta_d^{-1}$ of the chosen tame generator. For a finite family $\mathcal A$ of discriminants write $t_d$ for the complex rank of the vectors $z_D$ with $D\in\mathcal A$ after projection to a **single** label of order $d$. This is independent of the choice of the label by coefficient conjugation.

**Theorem (proved).** There is a family $\mathcal A$ of $r\gg p/\log p$ discriminants $D\in[X/2,X]$, all squarefree and $3\bmod4$, such that
$$
 \boxed{\displaystyle
  \sum_{s^v\Vert p-1}\log s\sum_{d\in\mathcal D_s} c_d(r-t_d)
        \ \le\ r\big(\tfrac14\log X+O(1)\big)+2\log(p-1).}                  \tag{1}
$$
The same inequality holds for **every subfamily** with $r,t_d$ evaluated on that subfamily. In particular the average of $t_d$ with weights $c_d\log s$ is at least $(3/4-o(1))r$ on the full family. The constants are effective.

For each $d$, and each individual label of that order, at least $t_d$ distinct fields in the family can be assigned distinct normalized complex weight-two newforms in the spectrum of $J_p$ satisfying
$$
                         L'(f,1)L(f\otimes\chi_{-D},1)\ne0.                   \tag{2}
$$
The forms have trivial character and exact level $p^2$. In particular some label has $\gg p/\log p$ such systems. If $s^v\Vert p-1$ with $s^v\ge p^{1/4+\delta}$ for fixed $\delta>0$, some order in its own list has $\gg_\delta p/\log p$ such systems per label. For a prime $s\mid p-1$ with $s\ge p^{1/4+\delta}$ this holds at **every** order in its list and hence gives $\gg_\delta s^v p/\log p$ distinct forms there in total. For unrestricted $p$ the number of distinct forms proved this way is at least $\sum_{s,d}D_d t_d$, with the simultaneous inequality (1). We do not assert a nearly linear estimate at every small-weight label.

## 1. A family of ordinary size class numbers

Here and below only absolute implicit constants are needed. Write $\chi_{-D}$ for the Kronecker character. Among squarefree $D\in[X/2,X]$, $D\equiv3\bmod4$, $(-D/p)=-1$, there are $\gg X$ with
$$
                          c\sqrt X\le h_D\le C\sqrt X                         \tag{3}
$$
for two absolute positive constants. To verify this effectively, truncate $L(1,\chi_{-D})$ at $N=X^{3/5}$ with uniform error $O(\sqrt X\log X/N)$ by Pólya–Vinogradov. The number of the indicated $D$ is $\gg X$ by the squarefree sieve and Pólya–Vinogradov, as in the disjoint simple zero theorem.

For clarity, for nonsquare $m$ the sum of $(-D/m)$ over the squarefree progression without the inertness constraint is $O_\epsilon(X^{1/2}m^{1/4}(Xm)^\epsilon)$. Expand $\mu^2(D)$ over square divisors and apply the minimum of the trivial bound $O(X/a^2)$ and the progression character bound $O_\epsilon(m^{1/2+\epsilon})$ at each square divisor $a^2$. The character in the remaining odd variable is nonprincipal even on the progression, since the squarefree kernel of $m$ either contains an odd prime or supplies the character modulo eight. Removed imprimitive primes cost only divisor factors by inclusion-exclusion. For the inertness term the same estimate applies with $m$ replaced by $pm$ when $pm$ is nonsquare.

Thus the first moment of the truncated sum with inertness is $\gg X$, since the square-index terms are nonnegative, the index one supplies the count, and the nonsquare errors are $O_\epsilon(X^{1/2}(pN)^{1/4}p^\epsilon)=o(X)$ for small $\epsilon$. For the second moment bound drop the inertness condition before expanding the square. The square-product terms cost $O(X)$ since $\sum_{ij\ {\rm square}}(ij)^{-1}<\infty$ by writing $i,j$ as the same squarefree integer times squares. The remaining cost is $O_\epsilon(X^{1/2} N^{1/2}p^\epsilon)=o(X)$. Cauchy–Schwarz and removal of a sufficiently large fixed upper tail now give two-sided constant bounds on $L(1,\chi_{-D})$ for $\gg X$ fields. The class number formula proves (3).

## 2. The off-diagonal intersection count

For each such $D$ let $v_D$ be the integral column of its CM reductions in the free module on geometric supersingular invariants. Within a column all invariants are distinct and nonelliptic. In fact the collision argument of §1 of [the disjoint simple zero theorem](R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md) would give $|t|<D$ and $t\equiv\pm D\bmod p$ for a repeated class, impossible since $2D<p$. For an elliptic contact the positive quantity $3D-t^2$ or $4D-t^2$ would be divisible by $p$, also impossible. We prove
$$
                   \sum_{D\ne d}(v_D^t v_d)^2\ll X^3(\log p)/p .              \tag{4}
$$
No division by class numbers is included in these columns.

For a collision use the pure elements $v,w$ with squares $-D,-d$ and $t=-\operatorname{trd}(vw)/2$ as there. Write
$$
             Dd-t^2=pz,\qquad 1\le z\le Z=X^2/p .
$$
There are at most two choices of $t$ for fixed $D,d$, by $|t|\le X<p/2$. For fixed $D,d,t$ we sharpen the local order count to
$$
       O\big(2^{\omega((D,z))}R_D(z)\big),\qquad
                R_D(z)=\sum_{j\mid z}\chi_{-D}(j).                            \tag{5}
$$
At $r\nmid Dp$ split in the quadratic field the number of possible local maximal orders is at most $1+v_r(z)$. At an inert $r\ne p$ there is just one possibility and $v_r(z)$ must be even. Indeed $w-(t/D)v$ anticommutes with $v$ and has norm $pz/D$. In the split matrix algebra over $\mathbf Q_r$ every such nonzero operator is multiplication by a field element followed by quadratic conjugation on the unramified field, so its determinant has even valuation. This includes $r=2$ when inert. These are precisely the corresponding factors of the ideal count $R_D(z)$. At $p$ there is a unique local maximal order and $p\nmid z$.

At an odd ramified prime $r\mid D$ there are at most two lattice classes, represented by the maximal quadratic order and its maximal ideal. If both are stable under $w$, then $w$ preserves the unique invariant line of the nonzero nilpotent reduction of $v$ on the maximal-order lattice. In an adapted basis this gives $\operatorname{tr}(vw)=0\bmod r$, hence $r\mid t$ and $r\mid z$. This proves the ramified factor in (5). The bounded global marking multiplicity is the one in the disjoint simple zero theorem, by simultaneous conjugacy and the fixed-lift argument.

Now $R_D(z)^2\le\tau(z)R_D(z)$. For fixed $D,z$, the interval of possible $t$ covers boundedly many periods modulo $D$ and each $t$ determines $d$. For squarefree odd $D$ the number of roots of $t^2\equiv-pz\bmod D$ is
$$
                         \sum_{u\mid D}\chi_z^*(u),\qquad
                      \chi_z^*(u)=\left(\frac{-pz}{u}\right)
                           \quad(u\text{ odd}).
$$
Thus (4) will follow from the bound $O(XZ\log p)$ on
$$
 \sum_{z\le Z}\tau(z)
 \sum_{\substack{D\le X\\D\ {\rm odd}}}
        4^{\omega((D,z))}
        \left(\sum_{j\mid z}\left(\frac{-D}j\right)\right)
        \left(\sum_{u\mid D}\chi_z^*(u)\right).                              \tag{6}
$$
In enlarging the set of $D$ we use Kronecker symbols. Each of the last two divisor sums is nonnegative by multiplicativity even for the extra indices.

## 3. Averaging the local multiplicities

We use Pólya–Vinogradov and the ordinary Burgess estimate at $r=2$. In the latter, sums on an interval of length $H$ for a nonprincipal character induced from conductor $Q$ are $\ll_\epsilon H^{1/2} Q^{3/16+\epsilon}p^\epsilon$ for the moduli of polynomial size here. This is the classical theorem of D. A. Burgess, *On character sums and L-series. II* (1963), also summarized in [E. Treviño, Theorem 2.6](https://campus.lakeforest.edu/trevino/SurveyLeastNonResidue.pdf). An imprimitive character is handled by inclusion-exclusion on extra primes, at a divisor-factor cost. Restrictions to odd integers have the same bounds. All small powers below can be made arbitrarily small.

Expand the first weight in (6) as $\sum_{b\mid(D,z),\, b\ {\rm squarefree}}3^{\omega(b)}$. Write $D=buv$ where $u$ is the last divisor in (6). This works since every nonzero term has $(u,z)=1$. For a fixed $b,j,z$ the sum over $u,v$ becomes
$$
       \left(\frac{-b}{j}\right)
       \sum_{\substack{uv\le X/b\\u,v\ {\rm odd}}}
            \chi_z^*(u)\xi_j(u)\xi_j(v),\qquad
                              \xi_j(v)=\left(\frac vj\right).
$$
The contribution from $b>p^{1/100}$ is negligible by the trivial $O((X/b)\log p)$ bound on the double sum and $p^{o(1)}$ for all divisor factors, since $b\mid z$.

For $j$ nonsquare both characters $\xi_j$ and $\chi_z^*\xi_j$ on odd inputs are nonprincipal. Their conductors are $\ll j$ and $\ll pz/j$ respectively. For the latter, quadratic reciprocity replaces $(u/j)$ by $(j/u)$ times a character modulo four for the odd part of $j$, with the supplementary law at two. Removing $j^2$ from $zj$ gives the asserted bound, and the factor $p$ remains. Split the hyperbola at
$$
                           U=(pz/j)^{3/8} p^{1/20}.
$$
For $u\ge U$ sum first on $u$ up to $X/(bv)$, using the difference of initial sums when needed. The Burgess bound saves a fixed power of $p$ relative to this upper length. For $u<U$ the upper length $X/(bu)$ for $v$ is at least $j^{3/8}p^{1/20}$ for large $p$ since $b\le p^{1/100}$ and $pz\le X^2$. Thus summing on $v$ saves a fixed power here as well. Harmonic and divisor factors preserve a power saving, so the nonsquares cost $o(XZ)$.

For $j$ square the nonzero twist factors just delete primes. To justify dropping these restrictions first return to the divisor-sum expression of the inner double sum. Its terms in $D/b$ are $(1*\chi_z^*)(D/b)\ge0$ on odd arguments. Thus dropping the coprimality restriction with $j$ gives an upper bound. Uniformly for $b\le p^{1/100}$ we have
$$
   \sum_{\substack{uv\le X/b\\u,v\ {\rm odd}}}\chi_z^*(u)
       =\frac{X}{2b}\sum_{\substack{u\le p^{9/10}\\u\ {\rm odd}}}
                      \frac{\chi_z^*(u)}{u}+O(X/b).
$$
For $u\le p^{9/10}$ count the odd $v$, with total rounding error $O(p^{9/10})$. For larger $u$ sum first on $u$ by Burgess with conductor $\ll pz\ll p^2$, saving a fixed power. In particular the displayed truncated character sum is bounded below by an absolute negative constant, by nonnegativity of the left side with $b=1$. Increasing the absolute error in the parenthesis to make it nonnegative, we may extend the weights to all squarefree $b\mid z$.

Consequently it is enough to prove
$$
        \sum_{z\le Z}w(z)\left(1+
             \sum_{\substack{u\le p^{9/10}\\u\ {\rm odd}}}
                         \frac{\chi_z^*(u)}u\right)\ll Z\log p,
\quad
        w(z)=\tau(z)\left(\sum_{a^2\mid z}1\right)\prod_{r\mid z,\ r\ {\rm prime}}(1+3/r),  \tag{7}
$$
and the same bound on $\sum w(z)$. Write $w=\tau*h$ by Dirichlet convolution. Then $h(r)=6/r$ and $h(r^a)=O((a+1)^2)$ for $a\ge2$ at primes $r$, so $\sum |h(n)|n^{-3/4}<\infty$. This gives $\sum_{z\le Z}w(z)\ll Z\log p$ and handles square $u$ by summability of their reciprocal weights.

For nonsquare $u\le p^{1/10}$ the character in $z$ is nonprincipal. Splitting the $\tau$ convolution at the square root and applying Pólya–Vinogradov gives
$$
          \left|\sum_{z\le Z} w(z)\left(\frac zu\right)\right|
          \ll p^{o(1)}\sqrt u
               \sum_{n\le Z}|h(n)|\sqrt{Z/n}
          \ll p^{o(1)} Z^{3/4}\sqrt u .
$$
After the $1/u$ weights this costs $o(Z)$. For the remaining nonsquares take dyadic $u\asymp V$ and use Cauchy on $z$, with coefficients of absolute value at most one to include the factor $V/u$. Uniformly in those coefficients,
$$
   \sum_{z\le Z}\left|\sum_{u\asymp V,\ u\ {\rm odd}}
                         e_u\left(\frac zu\right)\right|^2
                 \ll p^{o(1)}(Z V+V^3).
$$
Indeed there are $O(V\log(2V))$ pairs with square product and at all other pairs the inner character sum costs at most $V p^{o(1)}$ by Pólya–Vinogradov. Since $\sum_{z\le Z}w(z)^2\le Zp^{o(1)}$, the contribution per interval to (7) is at most $p^{o(1)}(Z/\sqrt V+\sqrt{ZV})=o(Z)$ with a fixed power saving throughout $p^{1/10}\ll V\le p^{9/10}$. This proves (7), hence (6) and (4).

## 4. One integer minor for all places

Normalize the real columns $v_D$ from (3) to norm one by dividing by $\sqrt{h_D}$. The Gram matrix of these columns has trace $\asymp X$ and sum of squares of entries $O(X)$ by (3), (4) and $X=p/\log p$. Cauchy on its nonnegative eigenvalues gives rank $\gg X$. The columns are supported on nonspecial coordinates. Passing to differences of these coordinates has kernel of dimension one, so we can choose a subfamily $\mathcal A$ of size $r\gg X$ still linearly independent after taking the differences. This holds also for every subfamily. For each such choice let $\Delta_0$ be a nonzero size-$(r+1)$ minor of the unnormalized columns with the all-ones column adjoined on the nonspecial rows. Subtract its last row from every other row and expand on the all-ones column. This gives a size-$r$ determinant of coordinate differences, which kill the supersingular component relation since its coefficients at the nonspecial vertices coincide. The original determinant and Hadamard give
$$
                        \log|\Delta_0|\le r(\tfrac14\log X+O(1)),              \tag{8}
$$
where the additional $\tfrac12\log(r+1)$ is absorbed in $O(r)$.

Let $\mathscr L$ be the good-Hecke submodule of $J_p(\mathbf Q)/{\rm tors}$ generated by the integral degree-zero combinations of the $Z_D$ in this family. Write $\Phi_p$ for the geometric component group at $p$. Specialization takes values in $\Phi_p$ modulo the specialization of rational torsion, a well-defined map on the free module. By [the full rational torsion theorem](R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md), §1, the whole component group is the good-Hecke module
$$
                C_p=(B^0/(p-1)B^0)/\langle u\rangle ,
$$
where $B^0$ is the degree-zero supersingular lattice. Moreover the rational torsion group is cyclic. Before the relation and the torsion quotient, the integral degree-zero combinations specialize by the same combinations of the $v_D$. This is the full component formula on tame CM targets from §1 of [the inert CM trace theorem](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md). The prime-to-$p$ torsion ambiguity is removed here by the quotient instead of an auxiliary Hecke multiplier. As usual $B^0/s^v B^0$ embeds into the full supersingular lattice modulo $s^v$ because degree has a section.

For $s^v\Vert p-1$, take the $\mathbf Z_s$-span of the degree-zero combinations and its image $M_s$ in the $s$-primary target just described. Write $\ell_s$ for length over $\mathbf Z_s$. Then
$$
                       \ell_s(M_s)\ \ge\ vr-v_s(\Delta_0)-2v .               \tag{9}
$$
Indeed Smith normal form on the chosen difference rows gives $vr-v_s(\Delta_0)$ before imposing degree zero or passing to the torsion quotient. Imposing degree zero loses at most $v$ since the kernel of degree in the free domain has corank one with a free quotient. The component relation already vanishes in the differences. The image of cyclic rational torsion costs at most $v$ more.

## 5. The weighted rank inequality

Let $Z$ now denote the simultaneous tame trace of the individual inertia-order theorem. On $\mathscr L\otimes\mathbf Z_s$ it acts integrally by the completed good-Hecke algebra, and on the entire target component quotient it acts by two. The simultaneous approximation applies also after the torsion quotient by Hecke equivariance. Retain the summand where $Z$ reduces to two in the residue field, since the other summands have zero image. Inside it take just the $\mathbf Z_s[Z]$-module $W_s$ generated by the projected integral degree-zero combinations. It maps onto $M_s$ since $Z$ acts as two. The full Hecke span is not needed in forming $W_s$.

By the local type restriction in the individual inertia-order theorem, the possible orders on $W_s$ lie in $\mathcal D_s$. In characteristic zero the operator $Z$ is semisimple. On each eigenspace its powers add no directions to the projected span of the degree-zero combinations. That span has dimension at most $t_d$ at every label of order $d$, by the cusp correction and algebraic base change. The valuation of $Z-2$ at each such label is $c_d/D_d$ with $D_d$ conjugates. Consequently
$$
 \ell_s(M_s)\le\ell_s\big(W_s/(Z-2)W_s\big)
       =v_s\!\left(\det(Z-2\mid W_s)\right)
       \le\sum_{d\in\mathcal D_s}c_d t_d .
$$
The determinant is nonzero since no label equals two. Combine with (9), multiply by $\log s$ and sum over $s\mid p-1$. The single determinant costs at most (8) by the integer product formula. This proves (1).

Finally the same Gross–Zagier and Kolyvagin–Logachev implications as in §5 of the disjoint simple zero theorem give rank one per normalized form on the occurring spectrum and (2) whenever $z_D(f)\ne0$. An invertible $t_d$-minor of the coordinate matrix gives the asserted disjoint matching by a nonzero determinant term. All the stated numerical conclusions follow since $\sum_{d\in\mathcal D_s}c_d=v$ and the weighted deficits in (1) are nonnegative.
