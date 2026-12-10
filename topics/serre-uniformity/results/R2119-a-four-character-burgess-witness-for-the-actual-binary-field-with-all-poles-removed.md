# A four-character Burgess witness for the actual binary field, with all poles removed

**Proved.** For a non-CM elliptic curve $E/\mathbf Q$ put $F$ equal to the sign field of $E[2]$, possibly trivial, $D=|\operatorname{disc}F|$ (one in the trivial case), and $T=F(i)$. Choose any attained nonsplit-normalizer levels $W_j=p_j^{h_j}$ at distinct primes above 37, with actual quotient fields $K_j$. Write $B$ for their compositum with $T$. Then for every $\sigma\in\operatorname{Gal}(B/T)$
$$
  \prod_{\sigma|_{K_j}\ne1}W_j\ll_\epsilon D^{1/4+\epsilon}.                   \tag{1}
$$
In particular
$$
  \prod_{K_j\not\subset T}W_j\ll_\epsilon D^{1/2+\epsilon},\qquad
  K_j\not\subset T\quad\Longrightarrow\quad D\gg_\epsilon W_j^{4-\epsilon}.   \tag{2}
$$
The stronger exponent $1/4$ applies to the entire product whenever the restrictions allow simultaneous negative signs, for example for independent nontrivial restrictions or one repeated nontrivial restriction. No bound on the number, sizes or widths of the poles of $J=j(E)$ is imposed. Constants are ineffective. The witness is an ideal, whose prime factors need not individually realize the desired pattern.

## 1. All signs over a moving field

More generally let $B$ be obtained by adjoining to $T$ any rational quadratic fields unramified outside $6D$. Let $Z\ge 2D$, $6D\mid R$ and $\operatorname{rad}R\le Z^A$ with $A$ fixed. For fixed $0<\eta<1$ put $X=D^{1/2}Z^\eta$. For every $\sigma$ there are $\gg_{\epsilon,\eta,A} X Z^{-\epsilon}$ integral ideals of $T$ of norm at most $X$, prime to $R$, with Artin symbol $\sigma$, for every fixed $\epsilon>0$ and sufficiently large $Z$.

Indeed let $\mathcal C$ be the rational character group of $T$. Every quadratic character of $\operatorname{Gal}(B/T)$ extends by linear algebra over $\mathbf F_2$ to a rational character $\psi$ of $B$, the restriction being evaluated by $\psi\circ N$. Its ideal series with the indicated deletion is
$$
              \prod_{\chi\in\mathcal C}L^{(R)}(s,\psi\chi),\qquad
              \prod_{\chi\in\mathcal C}\operatorname{cond}(\psi\chi)\ll D^2. \tag{3}
$$
Use the primitive characters before deletion. The identity follows at each prime by the splitting law. For the bound, every odd prime dividing $D$ occurs in exactly two of the four conductors for $[T:\mathbf Q]=4$, since the binary character ramifies and the Gaussian character does not. The factors at two and three are bounded. In degree two all conductors are bounded. There are at most $2^{\omega(6D)+2}=Z^{o(1)}$ characters of the relative group.

For every nonprincipal primitive factor $\xi$ of conductor $f$ set $Y_\xi=f^{1/4}Z^{\eta/12}$. We have some $c>0$ such that
$$
            \sum_{m\le Y,\ (m,R)=1}\xi(m)\ll_{\eta,A} YZ^{-c}
                            \qquad(Y\ge Y_\xi).                     \tag{4}
$$
Use D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524), the cube-free estimate
$O_{r,\epsilon'}(Y^{1-1/r}f^{(r+1)/(4r^2)+\epsilon'})$ on intervals. Split into classes modulo eight and invert eight in the odd component, using periodicity for bounded conductors. Since $f\ll Z^2$, choose $r$ sufficiently large and then $\epsilon'$ sufficiently small to save a power already at length $f^{1/4}Z^{\eta/24}$. Inclusion-exclusion for $R$ retains this saving for divisors up to $Z^{\eta/24}$ and larger divisors save trivially, since $2^{\omega(R)}=Z^{o(1)}$. Partial summation up to $Z^{10}$ and the periodic bound $f2^{\omega(R)}$ thereafter give
$$
   \sum_{m\le Y_\xi,\ (m,R)=1}\xi(m)/m
                   =L^{(R)}(1,\xi)+O_{\eta,A}(Z^{-c'})
$$
for some $c'>0$.

In the convolution (3) cut each nonprincipal variable at $Y_\xi$. Partition the complement by the first long variable and sum that variable last up to the hyperbola cutoff. Applying (4) at both ends and bounding the remaining harmonic sums by logarithms gives $O(XZ^{-c''})$ there. For a nontrivial relative character the entire short box has volume at most $O(\sqrt D Z^{\eta/3})$ by (3), so saves a power as well. In the trivial case there is exactly one principal variable. At product $u$ of the other short variables it gives
$(X/u)\varphi(R)/R+O(2^{\omega(R)})$. The short box bound controls the total error as before. Thus only the trivial character has a main term, equal to
$$
             X\frac{\varphi(R)}R
              \prod_{1\ne\chi\in\mathcal C}L^{(R)}(1,\chi).
$$
The coefficient of $X$ is $\gg_{\epsilon'} Z^{-\epsilon'}$ for every $\epsilon'>0$ by Siegel's lower bound for quadratic $L(1,\chi)$ and the elementary reciprocal bound $Z^{o(1)}$ for deleted Euler factors. Orthogonality and the group size prove the assertion.

## 2. Removing all poles at once

Discard the levels with $K_j\subset T$, which affect neither (1) nor $B$, and put $P=\prod W_j$ over those retained. All $K_j$ are unramified outside $6D$. At their own prime they are unramified by the coefficient-prime classification. At other primes outside six a ramified quotient requires reflected projective inertia. A Tate prime has trivial projective inertia at the residual level here by the prime-to-$p_j$ image order. Hence this reflection comes from an order-four automorphism, transposing two binary roots. See [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md).

Suppose $P>D^{1/4}$, the complementary case being immediate. Take $Z=2DP$ and $R=6DP$. Every pole $q$ satisfies $q\nmid 6P$ and
$$
                          q\equiv\pm1\bmod W_j\quad\text{for all }j.
$$
The coefficient primes are potentially supersingular. At a pole the Tate line is primitive. A line-stabilizing element of a nonsplit Cartan over $\mathbf Z/W_j$ is scalar since a primitive generator corresponds to a unit of the unramified quadratic algebra. An outer element has trace zero. The two Tate eigenvalues of a Frobenius lift have ratio $q$ up to inversion, proving the congruences and excluding two and three.

At most $2^{\omega(P)}$ classes modulo $P$ occur, and $P\mid q^2-1$ implies $q\ge\sqrt{P+1}$. Thus the sum of reciprocals of all possible such $q\le X$ is
$$
             \ll 2^{\omega(P)}(P^{-1/2}+P^{-1}\log(2X)).
$$
Here $Z\le 2P^5$. At most four prime ideals lie over each $q$. The number of ideals divisible by any one of them is $\ll (X/q)(1+\log(2X))^3$ by coefficient domination by $\zeta(s)^4$. The deletion therefore costs $O(XZ^{-c_1})$ for an absolute $c_1>0$. This leaves an ideal $\mathfrak a$ with the desired symbol by §1.

## 3. Charging every negative sign at a prime to the same integer

Prime factors of residue degree two contribute trivial symbol, since the rational Galois group has exponent two. For a degree-one factor above $q$ choose one rational Frobenius lift. Then $q\equiv1\bmod4$ and the lift acts evenly on the binary roots. The curve is potentially good. The trace of this lift on all prime-to-$q$ Tate modules is one integer $a$, with $|a|\le 2\sqrt q$. Indeed specialize a good model over a finite local extension and descend its geometric special fibre by the isomorphism from its Frobenius conjugate induced by this lift. The descent datum is continuous since an iterate fixing the model and its finite automorphism group differs from the standard descent by a finite-order automorphism. Good specialization identifies the actions on prime-to-$q$ torsion.

If the binary action is a three-cycle then $a$ is odd. For the identity, full rational two-torsion on the descended fibre gives $4\mid q+1-a$, so $a\equiv2\bmod4$. In particular $a\ne0$. Every level with negative sign at this lift divides $a$, since the outer coset has trace zero over the entire residue ring. Their product is thus at most $2\sqrt q$.

Use each distinct prime ideal factor of odd valuation once. Each index negative on $\sigma$ is charged at least once, so the left side of (1) is at most
$$
                  2^{4\omega(N\mathfrak a)}\sqrt{N\mathfrak a}
                    \le X^{1/2+o(1)}.
$$
The maximum logarithm of that left side is at least $\tfrac12\log P$ by averaging, as all retained restrictions are nontrivial. Hence $P^{1/2}\ll_\eta D^{1/4}(2DP)^\eta$ for arbitrarily small $\eta$. This first gives $P\ll_\epsilon D^{1/2+\epsilon}$ and then gives (1) by substitution. Bounded $Z$ is absorbed in the constants.
