# Counting the exceptional quartics at each ramified prime by two real coordinates

**Theorem (proved).** Use any of the three rows of the [hyperelliptic reduction theorem](R2119-hyperelliptic-reduction-of-the-original-quartics-at-ramified-cartan-primes.md), for the actual prime $p$ and actual sign field $K$. For each $q>3$ ramified in $K$, the number of distinct binary isometry classes in that row whose principally polarized threefold has decomposable geometric special fibre at $q$ is
$$
                       \ll_\epsilon p^\epsilon(1+\sqrt{p/q}).       \tag{1}
$$
The bound is uniform in $E,K,q$. Thus for every fixed $\delta>0$, at each $q\ge p^\delta$ the exceptional classes are a power-saving proportion of the original $p^{1/2-o(1)}$ classes. The same holds simultaneously at any prescribed $p^{o(1)}$ such primes. Here the count concerns the binary classes indexing the constructions, not the number of presentations of a class. In particular it applies to the full [rational principal spectrum of the single $2p$ graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md).

For the exact $2p$ graph, outside the classes in (1), the unique rational bitangent contacts generate a quadratic field ramified at $q$. For the unglued graph they are unramified there. These conclusions follow from the [contact inertia theorem](R2119-opposite-inertia-on-the-two-rational-bitangent-contacts-with-and-without-two-gluing.md) once we prove (1).

## 1. The original Frobenius fixes the Gaussian direction up to a unit

The cited reduction theorem already deals with $q\equiv1\bmod4$ and $q>2p$. Take $q\equiv3\bmod4$, $q\le2p$, and suppose there is a decomposition. Keep its notation $E_0:y^2=x^3-x$, $i$, $\Pi$, $S$, $\Theta$, $\pi$, $P$, $d=m=\ell p$ with $\ell=1$ or $2$. Recall that $i$ acts as the order-four inertia generator and $\Pi$ is the $q$-Frobenius of this particular $\mathbf F_q$-model.

On $E_0[p]$ the endomorphism $\Pi$ lies in the original nonsplit normalizer. To verify this, identify the geometric good special fibre with the displayed model over $\overline{\mathbf F}_q$. The action of an arithmetic Frobenius lift on the potential good fibre is a semilinear isomorphism above $x\mapsto x^q$ on the residue field. Its comparison with the descent of the displayed model differs by a geometric automorphism preserving the origin. Indeed after a finite Galois good-reduction extension the descent isomorphisms of the generic elliptic curve extend uniquely to its good model, hence give these special-fibre isomorphisms. Specialization identifies prime-to-$q$ torsion with its original action. The comparison automorphism is a power of $i$, already in the normalizer, proving the claim.

Since $\Pi i=-i\Pi$, if $\Pi$ is in the Cartan then it is in its trace-zero line. Otherwise $i\Pi$ is in the Cartan and still anticommutes with $i$, hence is in that line. Thus one of $\tau=\Pi,i\Pi$ satisfies
$$
              \tau\equiv\lambda\Theta\quad\text{on } E_0[p],
                       \qquad \lambda\in\mathbf F_p^\times .        \tag{2}
$$
Here the line is the original Cartan line. In particular this uses the actual Frobenius and cannot be deduced just from anti-commutation of an arbitrary graph with $i$.

## 2. Separating the two integer maps

Let $j_0$ be the $S$-stable elliptic factor and $w=m\pi^{-1}j_0$ as in the reduction theorem. By the commuting and anti-commuting decomposition there, for $z_j\in\mathbf Z[i]$ either
$$
       w=(z_1,z_2,z_3\tau)
              \quad\text{or}\quad w=(z_1\tau,z_2\tau,z_3).
$$
Both the third coordinate and the binary block must be nonzero. A pure third line has degree $d$ and a pure binary image is a Gaussian line, also if its parametrization first uses the common surjection $\tau$, so has degree at least $\min P\ge2$.

Let $j$ be the active binary axis of the graph and $j'$ the other. The condition $w(E_0[p])\subseteq\ker\pi[p]$ gives $z_{j'}\equiv0\bmod p$. By (2) and $\Theta z=\bar z\Theta$ on this torsion, the remaining condition is respectively
$$
       \lambda z_3=\bar z_j
         \quad\text{or}\quad z_3=\lambda\Theta^2\bar z_j
                                      \pmod{p\mathbf Z[i]} .       \tag{3}
$$
The coefficient $\Theta^2$ is a nonzero rational scalar modulo $p$. The Gaussian ring modulo $p$ acts faithfully, as verified in the reduction theorem.

Write $z_j=x_j+i y_j$ for all three coordinates. Let $w_x,w_y$ be obtained in the respective displayed expression for $w$ by replacing every $z_j$ by $x_j$ or by $i y_j$, respectively. The congruences (3) hold for each of these maps separately, because the scalars in (3) lie in $\mathbf F_p$ and conjugation just negates the imaginary coordinate. Thus $\pi w_x$ and $\pi w_y$ each kill $E_0[p]$ and factor through $[p]$. Consequently each of $Q[w_x],Q[w_y]$ is a nonnegative multiple of $p^2$, where $Q=P\oplus d$ is the original polarization. This follows by pulling the degree of a line bundle on the elliptic source back by $[p]$. The two numbers sum to $Q[w]=\ell^2p^2$ by orthogonality of the real and imaginary parts in the degree forms.

Choose a part with nonzero third integer coordinate $t$. Its binary integer vector $v$ belongs to
$$
               L_P=\{v\in\mathbf Z^2:Pv\equiv0\bmod p\}.
$$
The vector $v$ cannot be zero. Otherwise (3) forces $p\mid t$, whereas $d t^2\le\ell^2 p^2$ gives $t^2\le\ell p<p^2$. Put $P^*=P/p$ on $L_P$. Dividing the selected degree by $p$ gives one of the two necessary conditions
$$
        P^*[v]=kp-\ell q t^2>0
        \quad\text{or}\quad
        P^*[v]=\frac{kp-\ell t^2}{q}>0,\qquad
              1\le k\le\ell^2,\quad t\ne0 .                         \tag{4}
$$

## 3. Counting the binary classes

In the first condition (4) there are $O(1+\sqrt{p/q})$ choices of $t$. In the second, $|t|\ll\sqrt p$ and $t^2\equiv kp/\ell\bmod q$ gives at most two residue classes. This costs $O(1+\sqrt p/q)$ choices. The integer represented in either case is at most $4p$.

The operation $P\mapsto P^*$ preserves the determinant $d$ and is injective on integral isometry classes. In a basis with radical modulo $p$ the first axis, write
$$
             P=\begin{pmatrix}pA&pB\\pB&C\end{pmatrix}.
$$
Then in the basis $e_1,p e_2$ the matrix of $P^*$ is $\bigl(\begin{smallmatrix}A&pB\\pB&pC\end{smallmatrix}\bigr)$ with $A$ a unit modulo $p$ since $p\parallel d$. Its radical is the second axis. Applying the operation twice returns the lattice $p\mathbf Z^2$ with the original form divided by $p^2$, isometric to $P$.

Finally a positive integer $n\le4p$ is represented by at most $p^{o(1)}$ integral binary isometry classes of determinant $\ell p$. Indeed divide out the square of the content of a representing vector, at most a divisor count of choices. Complete the primitive vector to a basis with first value $n'$. The off-diagonal entry $b$ can be reduced modulo $n'$ and satisfies
$$
                   b^2\equiv-\ell p\pmod{n'} .
$$
There are at most $2^{\omega(n')+2}$ solutions by the elementary square-root bounds at prime powers: at odd primes not dividing $\ell p$ there are at most two, at two with odd right side at most four, and at primes of valuation one in $\ell p$ at most one. The last diagonal entry is then determined. This proves (1). The stated proportions follow from the original genus counts and Siegel's class-number lower bound, also after the indicated union bound.
