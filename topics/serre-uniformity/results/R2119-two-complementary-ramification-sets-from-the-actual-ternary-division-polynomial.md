# Two complementary ramification sets from the actual ternary division polynomial

Let $E/\mathbf Q$ be non-CM and let $p>37$, $p\equiv1\bmod4$, be an actual nonsplit-normalizer prime with quotient field $K$ of discriminant $-D$. Assume
$$
        J=j(E)=t^3,\qquad t\in\mathbf Q,\qquad
        p=D^{\theta+o(1)},\qquad\theta>1/4,\qquad D\to\infty .
$$
No integrality of $t$ is assumed. The hypothesis uses the **attained prime** $p$ because it relies on divisibility of outer traces by $p$. Write $\varepsilon=\chi_K$, $\nu=\chi_{-3}$ and define the quadratic characters
$$
              R=[t^2+12t+144],\qquad U=\varepsilon R,
$$
where $[x]$ means the character attached to the rational squareclass of $x$, possibly trivial.

**Theorem (proved).** The conductors of $R,U$ outside $2,3$ partition the primes of $D$ outside $2,3$. There are three alternatives, after taking subsequences.

* If $R=1$, the four lines of $E[3]$ have a Galois-invariant partition into two pairs with both pairs individually stable. Their two permutation signs are exactly $\varepsilon$ and $\varepsilon\nu$ for all sufficiently large indices.
* If $U=\nu$, then $K=\mathbf Q(\sqrt{-3(t^2+12t+144)})$. Every prime $r>3$ dividing $D$ is $1\bmod3$.
* Otherwise **both** complementary sets have large prime factors. More precisely for $V=R,U$, let $\lambda_i(V)$ denote the limits along a common subsequence of the logarithms to base $D$ of the successive largest distinct prime factors of its conductor, padding with 1. Put
$$
 b(V)=\frac14\min\left\{
       \lim\log_D\operatorname{cond}(V),\
       \inf_{j\ge1}\max\left(4\lambda_{j+1}(V),
              \sum_{i\le j}\lambda_i(V)+2\lambda_{j+1}(V)\right)
                     \right\}.
$$
Then
$$
             2b(R)\ge2\theta-\tfrac12,\qquad
             2b(U)\ge2\theta-\tfrac12.
$$
In particular $\sum_i\lambda_i(V)\ge4\theta-1$ on each side and $\lambda_1(V)\ge\theta-1/4$. All primes on the $R$ side outside 2 and 3 are $1\bmod3$.

There is also a simultaneous bounded-count conclusion. Fix $\xi>0$ and $0<c<1$. Across all pairs as above with $X^c\le D\le X$ and $p\ge D^{1/4+\xi}$, there are $O_{c,\xi}(1)$ possibilities for each of $R$ and $U$. The proof below uses [the uniform quadratic bias theorem](R2119-boundedly-many-actual-fields-per-logarithmic-scale-above-the-quarter-power.md) and [the common-dilation bound](R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors.md).

## 1. The ternary sign and its ramification

Use a short equation $y^2=x^3+Ax+B$, with $\Delta=-16(4A^3+27B^2)$ and $c_4=-48A$. Since $J=c_4^3/\Delta=t^3$ and $J\ne0,1728$, we have $\Delta=v^3$ for $v=c_4/t\ne0$. The four line coordinates for $E[3]$ are the simple roots of
$$
             x^4+2Ax^2+4Bx-A^2/3.
$$
For each partition into two pairs the sums of the roots within the pairs are opposite. Their common square $u$ satisfies
$$
    u(u+2A)^2+4A^2 u/3-16B^2=0,\qquad
                  (u+4A/3)^3=-\Delta/27 .
$$
Indeed factoring the quartic as $(x^2-sx+b)(x^2+sx+d)$ gives $s^2=u$, $b+d=2A+u$, $bd=-A^2/3$ and $s(b-d)=4B$. The three resolvent values are distinct, also seen directly since equality of two pair sums up to sign forces a repeated root. The rational resolvent value
$$
                   u=-v/3-4A/3=v(t-12)/36
$$
therefore selects a rational partition. Its permutation sign on the two blocks is $[u]$. Since $(J-1728)\Delta=c_6^2$ and $[v]=[\Delta]$, this sign is exactly $R$.

Let $r>3$ ramify in $R$. A negative $v_r(t)$ gives valuation $2v_r(t)$ for the defining radicand, so cannot occur here. Otherwise $t^2+12t+144$ has positive odd valuation and $t-12$ is a unit since substitution of 12 gives 432. Thus $J$ is integral at $r$ with $v_r(J-1728)$ positive odd. In particular $r\ne p$: the coefficient prime has potentially supersingular reduction by [the actual local classification](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md), whereas $1728$ is ordinary for $p\equiv1\bmod4$.

At $r$ the good geometric fibre has $j=1728$ and the binary permutation sign $[\Delta]=[J-1728]$ is ramified. Its nontrivial inertia requires an automorphism of order four, since the central signs act trivially on the binary labels. On $E[p]$ its polynomial is $X^2+1$ with distinct rational roots modulo $p$, so it cannot lie in the nonsplit Cartan. Hence $r$ ramifies in $K$. In addition $r\equiv1\bmod3$ since
$$
               t^2+12t+144=(t+6)^2+3\cdot6^2
$$
vanishes modulo $r$. This proves the partition statement: at every odd prime a product of quadratic characters has ramified parity given by the sum of the two parities. At 2 and 3 the quadratic conductors divide 8 and 3 locally. In particular $\operatorname{cond}(R)\operatorname{cond}(U)\ll D$, with an absolute constant. Here $R$ is even since its radicand is positive, and $U$ is odd since $K$ is imaginary.

## 2. A half of the forced gap

Fix any closed exponent interval strictly inside $(1/2,2\theta)$. By [§8 of the common-ideal theorem](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) and the attained bound on the enhanced product, the split primes in it are power sparse. Precisely, on every dyadic interval in this range they number $O(TD^{-\kappa})$ for some fixed $\kappa>0$. One may first pass to a subsequence with limiting enhanced exponent, which is at least $\theta$. Dyadic boundaries can be treated by slightly enlarging the exponent interval. Primes ramified in $K$ cost $O(\log D)$ in number. The true poles lie in the two residue classes $\pm1\bmod p$ by the actual pole theorem, hence are also power sparse. Omit $2,3,p$.

For each remaining inert prime $q$, take the Frobenius lift of a totally ramified good model as in [the simultaneous trace construction, §4](R2118-effective-same-class-primes-and-all-original-Cartan-depths.md). Its trace is one integer of absolute value at most $2\sqrt q$ simultaneously on all prime-to-$q$ Tate modules. The lift belongs to the outer coset at $p$ and its trace is divisible by $p$. Since $2\sqrt q<p$ eventually, it has trace zero. For $q\equiv-1\bmod3$ its polynomial on $E[3]$ is $X^2-1$, so on the four lines it induces a transposition. A transposition preserving a two-block partition must fix each block. The two signs $R,U$ are unramified here by §1. We obtain
$$
           \nu(q)=-1 \quad\Longrightarrow\quad
                      R(q)=1,\qquad U(q)=-1                        \tag{1}
$$
apart from power-sparse exceptions in every such interval.

For the bounded-count claim take a fixed closed interval strictly inside $(1/2,1/2+2\xi)$. The harmonic prime mass weighted by $\log q/\log D$ of the primes with $\nu(q)=-1$ tends to half its length. The fixed-character assertion follows for example from the prime number theorem in the two reduced classes mod 3, or from the elementary harmonic argument at the end of §3. By (1), the bias of $V-V\nu$ for $V=R,U$ therefore has absolute value bounded below on this interval, since $1-\nu$ vanishes on the other class. Either $V$ or $V\nu$ has a bias bounded away from zero. If one is trivial the possibilities are already fixed. Otherwise apply [the uniform quadratic bias theorem](R2119-boundedly-many-actual-fields-per-logarithmic-scale-above-the-quarter-power.md) with scale a fixed constant times $X$, using §1 and $D\ge X^c$ to bound the moving endpoints and normalize the mass. Recovering $V$ from either character costs a factor at most two.

## 3. Primes of a prescribed multiquadratic sign

Here is a general elementary variant of the positive convolution argument. Let $\mathcal C$ be the character group of a multiquadratic extension of $\mathbf Q$ of bounded degree with conductors $D^{O(1)}$. Give each nonprincipal primitive character $\chi$ in it a fixed cutoff $b_\chi\ge0$ such that for every fixed $\tau>b_\chi$ the sums up to $y\ge D^\tau$ save a fixed power of $D$ relative to $y$. Put $B_*=\sum_{\chi\ne1} b_\chi$. For any $\alpha>0$, $\beta>\alpha+B_*$ and specified Galois element $g$, the rational primes with Frobenius $g$ in $[D^\alpha,D^\beta]$ have reciprocal sum at least $D^{-o(1)}$.

To prove it, induce all characters to the same modulus $M$, the least common multiple of the conductors, and denote the principal character by $\chi_0$. For $a$ the Dirichlet convolution of all the characters and
$$
              \Lambda_g(n)=\Lambda(n)\sum_{\chi\in\mathcal C}
                                           \chi(g)\chi(n)
$$
one has $a,\Lambda_g\ge0$. For $a$ this follows from the Euler factor $(1-z)^{-|\mathcal C|}$ at a totally split prime, $(1-z^2)^{-|\mathcal C|/2}$ at another unramified prime and 1 at the deleted primes. For $\Lambda_g$ use character orthogonality. Logarithmic differentiation of the individual factors gives
$$
       a*\Lambda_g=\sum_{\chi\in\mathcal C}\chi(g)
                          (\chi\log)*\!\!\!\!
                                \bigast_{\psi\in\mathcal C,\ \psi\ne\chi}\psi .
$$

Uniformly for $D^{B_*+\epsilon}\le x\le D^{O(1)}$ with fixed $\epsilon>0$, there are constants $H=D^{o(1)}$ in the two-sided sense and $C_g$ independent of $x$ such that
$$
 \frac1x\sum_{n\le x}a(n)=H+O(D^{-\delta}),\qquad
 \frac1x\sum_{n\le x}(a*\Lambda_g)(n)
                 =H\log x+C_g+O(D^{-\delta})                        \tag{2}
$$
for some fixed $\delta>0$. Here and below the constants $H,C_g$ may depend on the field. To see this, cut each nonprincipal variable at $Y_\chi=D^{b_\chi+\epsilon/(3|\mathcal C|)}$. For a variable above its cutoff use the assumed character-sum bound, also with a logarithm by partial summation. Removing Euler factors keeps the bound by inclusion-exclusion, using the saving at a slightly smaller exponent for small divisors and $2^{\omega(M)}=D^{o(1)}$ for the remaining divisors with their reciprocal factors. Partition the complement of the short box by the first long variable. Sum that variable last between its cutoff and the hyperbola endpoint, and the other variables with harmonic weights. All powers of logarithms can be absorbed into the power saving.

Inside the short box the principal variable is summed to $x/u$, where $u$ is the product of the nonprincipal variables. Its count is $(\varphi(M)/M)x/u+O(2^{\omega(M)})$, and its logarithmic sum is $(\varphi(M)/M)(x/u)(\log(x/u)-1)+O(2^{\omega(M)}\log(2x))$. The product of the cutoffs is $\le D^{B_*+\epsilon/3}$, so rounding errors are harmless. Complete the harmonic character sums, also with one logarithm, using partial summation and the power savings above their cutoffs, then periodicity beyond $D^{O(1)}$ taken sufficiently large. The coefficient in (2) is
$$
            H=\frac{\varphi(M)}M
                 \prod_{\chi\ne\chi_0} L^{(M)}(1,\chi).
$$
It has the stated size by Siegel's lower bound for real quadratic characters and the logarithmic upper bound, with removed Euler factors costing $D^{o(1)}$. The only term contributing $\log x$ is the one in which the principal variable carries the logarithm, with sign $\chi_0(g)=1$. This verifies (2).

Choose fixed $\epsilon>0$ so small that $\alpha+B_*+2\epsilon<\beta$. Subtract the second estimates in (2) at $x_1=D^{\alpha+B_*+2\epsilon}$ and $x_2=D^\beta$. All terms with $\Lambda_g$-variable $\le D^\alpha$ cancel up to a power saving by the first estimates. By positivity the remaining terms at $x_2$ alone give $\gg H\log D$. The elementary coefficient bound $a(n)\le\tau_{|\mathcal C|}(n)$ gives $\sum_{n\le y}a(n)\ll y(1+\log y)^{|\mathcal C|-1}$ by summing over the first $|\mathcal C|-1$ variables. Thus higher powers above $D^\alpha$ are negligible by their reciprocal tail, and the asserted reciprocal prime sum follows.

For the fixed character $\nu=\chi_{-3}$ used in §2, one can obtain its vanishing harmonic bias without any uniform prime theorem. Its bounded partial sums imply that $L(s,\nu)$ and its derivative are continuous at 1, and $L(1,\nu)=\sum_{n\ge0}((3n+1)^{-1}-(3n+2)^{-1})>0$. Thus for each fixed $s>0$, the Laplace transform of its prime measure with $Z=\log D$ is $-L'(1+s/Z,\nu)/(ZL(1+s/Z,\nu))+O(1/Z)=o(1)$. The harmonic prime upper bound controls the tail uniformly after the exponential weight. Every vague limit therefore has zero Laplace transform, hence is zero, for instance by density of polynomials after the variable change $u=e^{-t}$ and weighting by $e^{-t}$.

## 4. Applying the two independent sign tests

If $R\ne1$ and $U\ne\nu$, then for either $V=R$ or $V=U$ the pair $V,\nu$ is independent, by their parities and nontriviality. The cutoffs for both $V,V\nu$ are $b(V)$ by [the common-dilation bound](R2119-a-common-burgess-dilation-and-the-total-mass-of-large-discriminant-factors.md), since the fundamental conductors differ only at 2 and 3. Here the normalization is $\log D$ rather than the logarithm of the individual conductor, so one multiplies the cutoff in that theorem by its limiting conductor exponent. If the exponent is zero, periodicity suffices directly. The third nonprincipal character $\nu$ has cutoff zero.

Apply §3 with signs $(V,\nu)=(-1,-1)$ for $R$ and $(1,-1)$ for $U$. Both are forbidden by (1) apart from a power-sparse set. Thus no closed subinterval of $(1/2,2\theta)$ can have width greater than $2b(V)$, as claimed. The total large-prime mass bound follows by letting $j$ tend to infinity. For the first-prime bound observe that the $j=1$ contribution gives $b(V)\le\lambda_1(V)$, so $\lambda_1(V)\ge (2\theta-1/2)/2$.

If $U=\nu$ the formula for $K$ follows immediately and the support assertion follows from §1.

## 5. When the rational partition has both blocks stable

Suppose $R=1$. Let $V_1,V_2$ be the permutation signs on the two blocks. Their product is the sign on the four lines, which is the determinant on $\mathrm{GL}_2(\mathbf F_3)$, namely $\nu$. Indeed projectivization identifies $\mathrm{PGL}_2(\mathbf F_3)$ with $S_4$, and the determinant to $\mathbf F_3^\times$ is a nontrivial quadratic character there.

At any $r>3$ ramified in $K$, an inertia element acts by an order-four automorphism on the good geometric fibre as in [the order-four inertia theorem](R2119-hyperelliptic-reduction-of-the-original-quartics-at-ramified-cartan-primes.md). On the four lines of $E[3]$ this has no fixed point, since $X^2+1$ is irreducible over $\mathbf F_3$. Thus both blocks have ramified permutation signs. Conversely, at a true pole the projective inertia on the four lines is unipotent of order dividing three by the Tate description, hence trivial because it preserves both blocks. At any other $r>3$ with $r\ne p$, nontrivial inertia on the blocks would be a double transposition, since the product $\nu$ is unramified. On $E[3]$ a determinant-one lift of a double transposition has order four. The cyclic good inertia at $r>3$ has order dividing 4 or 6, so this forces order four and therefore reflection at $p$ by §1. At $p$ itself the potentially supersingular fibre cannot have $j=1728$ and thus cannot give order-four inertia on $E[3]$. It follows that both $V_i\varepsilon$ are unramified away from $2,3$.

On the trace-zero sample of §2 with $q\equiv1\bmod3$, the polynomial $X^2+1$ is irreducible over $\mathbf F_3$, so again both blocks are interchanged internally. Hence $V_i(q)=\varepsilon(q)=-1$ outside a power-sparse set on this half of the gap. If $V_i\varepsilon$ were independent of $\nu$, §3 with cutoffs zero would supply primes with $V_i\varepsilon=-1$ and $\nu=1$, impossible. Thus both products lie in $\{1,\nu\}$. Since $V_1V_2=\nu$, the two signs are exactly $\varepsilon$ and $\varepsilon\nu$.
