# Simultaneously exact preselection degree and polynomial root discriminant for one row or a supersingular target

Use the all-types notation of [bounded overhead](R2119-nested-preselection-at-bounded-degree-overhead-and-root-discriminant-polynomial-in-the-torsion-level.md) and, at an anomalous ordinary prime, [the anomalous modification](R2119-nested-preselection-at-an-anomalous-ordinary-target-with-bounded-loss-in-depth.md). Thus $A=X_0(r)$, $r=17,19$, and
$$
           N_n=p^{2n+2h(n-1)},\qquad
           h=\mathbf1_{p\equiv3\bmod4}+2\mathbf1_{p\equiv2\bmod3}.
$$
Write $T_n^*$ for the corresponding starting field, namely the one-row or full target torsion field in the nonanomalous case, and its replacement (1) of the anomalous modification otherwise.

**Theorem.** For a single row, or for all coordinates at a supersingular target, one can take nested preselected fields $M_n$ with
$$
     [M_n:T_n^*]=N_n,\qquad
     \log\operatorname{rd}(\widetilde M_n)\ll n\log p .              \tag{1}
$$
All class quotients of the two cited results persist over $M_n L_u(E[a])$, compatibly with norms. In particular for $r=17$ the one-row preselection at depth one has degree exactly $p^2(p^2-1)$ and the root discriminant of its normal closure is polynomial in $p$.

For all coordinates at an ordinary target, (1) holds with $T_n^*$ replaced by $D T_n^*$ for one multiquadratic field $D$ of degree at most $2^{1+h}\le16$. No bound on the degree of the normal closure as small as the one for $M_n$ is asserted.

## 1. Input orbits defined over the ground field

We replace the earlier local bases by signed points and triples summing to zero. The field of definition of all these inputs will only be used in the proof. Take a fixed short integral equation $y^2=x^3+cx+d_0$ and choose $\theta=\sqrt d$ with $d$ a positive quadratic nonresidue below $p$.

For exponent $1$ and also exponent $1/2$ when needed, use the same pair of points with parameters $t=p^\alpha,\theta p^\alpha$ as in bounded overhead. In both cases $x=t^{-2}$ is rational, so Galois acts on each point by a sign. The local leading coefficients in the parameter $-x/y$ are independent modulo $p$ after scaling off $p^\alpha$. In the supersingular all-coordinate construction take just the first point in each pair.

In the anomalous case with $A(\mathbf Q_{p^2})[p]=0$, use the replacement pair $P,Q$ of the anomalous modification at exponent one. Here the lift $P$ can also be chosen with rational $x$. Indeed arithmetic $p$-Frobenius acts on the order-$p$ residue subgroup by a sign since its square acts trivially, so the residue abscissa belongs to $\mathbf F_p$. Lift it to an integer below $p$. The proof using $pP,Q$ in the formal group applies unchanged. In the anomalous case with rational local $p$-torsion keep the formal pair and the same separate treatment of the torsion point.

It remains to obtain stable orbits for both fractional exponents of denominator three when $p\equiv2\bmod3$. Put $u_*=p^{1/3}$ and let $\xi$ be a primitive cube root of unity in $K_0=\mathbf Q_{p^2}$.

For the one-row or ordinary all-coordinate construction take the three intersections of $A$ with each of
$$
                          y=p^{-m},\qquad m=1,2.
$$
Each triple is Galois-stable and sums to zero. Write $x=u_*^{-2m}X$. The resulting equation is $X^3+cu_*^{4m}X+d_0u_*^{6m}=1$. Its three Hensel roots reduce to $1,\xi,\xi^2$, and the formal parameters are $-u_*^m X$. The logarithms have the same leading terms. Thus any two points in the first triple and any two in the second give a triangular basis in the two fractional summands, modulo the unramified part. In each summand the two leading coefficients are independent over $\mathbf F_p$ because $\xi\notin\mathbf F_p$. The triples realize exactly the four $\mathbf Z_p$-directions required. They are defined locally over $K_0(u_*)$.

For a supersingular target with all coordinates take instead the single triple cut out by
$$
                              y=p^{-1}+x .
$$
For $x=u_*^{-2}X$ its equation becomes
$$
               X^3+c u_*^4 X+d_0u_*^6=(1+u_* X)^2.
$$
The root reducing to $\xi^i$ is $\xi^i+(2/3)\xi^{2i}u_*+O(u_*^2)$. Hence the logarithm of the point, using the normalized differential, is
$$
                   -\xi^i u_*+\tfrac13\xi^{2i}u_*^2+O(u_*^3).
$$
Indeed $-x/y=-u_*X/(1+u_*X)$, the short equation makes the logarithm odd, and denominators in the integral of the differential do not affect the indicated error for large $p$. The two coefficient rows at any two distinct indices have determinant a unit in $O=\mathcal O_{K_0}$. Thus the projections of these two logarithms give an $O$-basis in the two fractional directions. The entire triple is again Galois-stable and sums to zero.

All these calculations apply at every place of the input field over $p$. The local generation proof of bounded overhead now applies, using all the points of a pair and two of a triple as independent inputs, with the indicated smaller selection in the supersingular all-coordinate case. For the latter the $O$-independence also gives $\mathbf F_p$-independence modulo $p$. As before the inputs of exponent one are used at depth $n$, and every other input at depth $n-1$.

Take $F'/\mathbf Q$ Galois containing all inputs and the preliminary radicals for the local calculation. It can be chosen solvable of bounded degree with all completions at $p$ equal to $K_0(p^{1/b})$ as in bounded overhead. Indeed the cubic splitting fields are solvable with the specified local containment, and their ramified primes have logarithmic sum $O(\log p)$ by the discriminants of the displayed rational line intersections after clearing denominators in the original $x$-coordinate. The remaining quadratic and preliminary radical fields satisfy the same estimate as before.

## 2. Descending by affine actions on the selected divisions

For each single signed input use a rank-one integral module carrying the corresponding sign. For each triple use its three-label permutation module modulo the sum of the labels. Denote their sum by $\Lambda=\Lambda_0\oplus\Lambda_1$, separating the inputs used at depths $n$ and $n-1$ respectively. Mapping the distinguished generators to their points gives a Galois-equivariant homomorphism $\Lambda\to A(\overline{\mathbf Q})$. For each free basis choose compatible divisions of its images and extend additively. On $\Lambda_j$ let $q$ denote this division map at depth $k=n-j$. The differences
$$
                     x\longmapsto
              \sigma q(\sigma^{-1}x)-q(x)
                 \quad (x\in\Lambda_j)
$$
form a cocycle with values in $\operatorname{Hom}(\Lambda_j,A[p^k])$. The depth-zero term is zero. Treat the two summands together.

In the one-row case apply the fixed row at each indicated depth. In the supersingular all-coordinate case keep both coordinates. These operations are equivariant over $T_n^*$, since that field fixes the requisite row or the full torsion. Denote the resulting module of values by $U_n$ and the cocycle by $z_n$. Its value module has order $N_n$ by the ranks in §1.

For the ordinary all-coordinate case choose $D$ to contain, for each pair of signed points, the field of the product of their two signs, and for each triple the field of the sign of its permutation. There are $1+h$ pairs or triples, so $[D:\mathbf Q]\le2^{1+h}$. Take $D\subseteq F'$. On the two input coordinates of a signed pair the action over $D$ is scalar. On the dual of a triple module it factors through a cyclic permutation of order three. On each of these rank-two duals choose an integral endomorphism $C$ with irreducible characteristic polynomial modulo $p$ commuting with this action. For a signed pair take any companion matrix of an irreducible quadratic, and for a triple take the action of a three-cycle, with polynomial $X^2+X+1$. This last polynomial is irreducible because the triple is used only for $p\equiv2\bmod3$. The usual projection $x+Cy$ on the two target columns is therefore equivariant over $D T_n^*$. Use it to define $U_n,z_n$ in this case, again with $|U_n|=N_n$.

Put $D=\mathbf Q$ in the first two cases. Let $M_n$ be the fixed field of the zero stabilizer for the affine action of $G_{D T_n^*}$ on $U_n$ given by $\sigma\cdot u=\sigma u+z_n(\sigma)$. This is a subgroup even though $z_n$ need not be a homomorphism. Over $F'$ and the entire target torsion tower it becomes the kernel of the indicated projected Kummer homomorphisms. By the global independence proof of bounded overhead these homomorphisms are jointly onto even on restriction to the subgroup fixing $F'$, the original line fields through any specified level and both torsion towers. The full orbit of zero therefore has size $N_n$, giving the degree in (1) with the indicated $D$. The fields are nested by compatibility of the divisions and projections and inclusion of the starting fields.

## 3. Local vanishing and discriminant

Over $F'M_n$ the selected divisions have exactly the vanishing of translations used in bounded overhead and its anomalous modification. In particular all the original marking characters over $M_n L_u(E[a])$ vanish locally over $p$ upon adjoining $F'$. They are homomorphisms already before that adjunction, since the requisite row or target torsion is fixed and the labels are defined. Thus local vanishing descends immediately by the prime-to-$p$ degree. Global surjectivity also holds by restriction to the enlarged field, since the original marking translations were independent of all selected translations. The remaining splitting, unramifiedness and norm-compatibility arguments are unchanged.

Finally all normal closures are contained in the field generated by $F'$, the target torsion through depth $n+1$ and depth-$n$ divisions of the bounded set of inputs. The degree of this containing Galois field is at most $p^{O(n)}$ and the logarithmic sum of its ramified primes is $O(\log p)$ by §1 and good reduction away from $p,r$ for the division steps. The different estimate of bounded overhead proves (1).
