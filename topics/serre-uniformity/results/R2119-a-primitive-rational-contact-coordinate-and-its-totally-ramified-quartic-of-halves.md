# A primitive rational contact coordinate and its totally ramified quartic of halves

**Theorem (proved).** Take any polarization of the [exact $2p$ spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md). Keep the notation $E,p,K,A,C$ there and denote its scalar Torelli character by $\psi$, so $\operatorname{Jac} C\simeq A^\psi$. Suppose at least one $q>3$ ramified in $K$ gives an indecomposable geometric principally polarized special fibre after potential good reduction. This holds under either uniform condition in [the hyperelliptic reduction theorem](R2119-hyperelliptic-reduction-of-the-original-quartics-at-ramified-cartan-primes.md), with an additional class count in [the two real coordinates theorem](R2119-counting-the-exceptional-quartics-at-each-ramified-prime-by-two-real-coordinates.md).

Let $U,V$ be the two contacts of the unique rational bitangent, and $\gamma$ the character permuting them. They are distinct by that reduction theorem. Since $A=E\times B$ over $\mathbf Q$ in the defining product presentation, the projection of $[U-V]$ gives, up to sign, a rational point
$$
                       R\in E^{\psi\gamma}(\mathbf Q).
$$
Then $R$ has infinite order and is not in $2E^{\psi\gamma}(\mathbf Q_q)$ at **every** such $q$. The four halves of $R$ give a Galois extension with group $S_4$ over $\mathbf Q$, containing $\mathbf Q(E[2])$ as its normal Klein-four fixed field. The field of any one half has degree four and is totally and tamely ramified at each of these $q$, with discriminant exponent three there.

## 1. An intrinsic binary vector at the special curve

Use the coordinates of the [contact inertia theorem, §5](R2119-opposite-inertia-on-the-two-rational-bitangent-contacts-with-and-without-two-gluing.md). The pullback of the binary block before either quotient has matrix
$$
       M=\begin{pmatrix}a&2pb\\2pb&2pc\end{pmatrix},\qquad
       ac-2pb^2=1,\qquad a,c\text{ odd}.
$$
After the two-quotient use the basis $e_1,(e_2+e_3)/2,(e_2-e_3)/2$ and then the odd isogeny, which is an isomorphism on two-torsion. Write $V_2=E_0[2]$, where $E_0$ is the elliptic good special fibre of invariant $1728$. Write $\langle\ ,\ \rangle$ for the alternating Weil pairing in $\mathbf F_2$. On $V_2\otimes\mathbf F_2^3$ the Jacobian pairing is the elliptic pairing tensored with
$$
   H=\begin{pmatrix}1&u&u\\u&v&w\\u&w&v\end{pmatrix},\qquad
   u=b,\quad v=(c+1)/2,\quad w=(c-1)/2\quad\bmod 2.
$$
Indeed this is the reduction of the pulled-back matrix in that basis and $v+w=1$. The inertia generator acts here by $I=i\otimes S$ with $S$ the swap of the last two coordinates. On $V_2$ the order-four elliptic automorphism is the transvection $i(x)=x+\langle x,T\rangle T$, where $T$ is its unique nonzero fixed binary point. This follows directly on the roots $0,1,-1$ of $x^3-x$.

For this symplectic involution let $c_I$ be the unique vector satisfying
$$
                       \langle z,c_I\rangle=\langle z,Iz\rangle
                                      \quad \text{for all }z .
$$
The right side is linear since $I$ is self-adjoint in characteristic two. In the model of the hyperelliptic Jacobian two-torsion by even subsets of the eight Weierstrass points modulo complement, the pairing is intersection parity. For recall, the class of a pair is its effective divisor minus the hyperelliptic pencil $g^1_2$. Pair classes generate, and their pairings agree with intersection parity: disjoint pairs have trivial multiplicative pairing by the Weil formula with the ratios $(x-a)/(x-b)$ for the branch coordinates (move infinity away from them). Pairs sharing one point have a common pairing value by bilinearity and the disjoint-pair rule, necessarily nontrivial by nondegeneracy. The model follows also by taking the even-subset sums of branch points modulo the pencil: the full set is twice the canonical class, and no proper nonempty subset of size two or four is equivalent to the corresponding multiple of the pencil, since the linear systems of the first two multiples are pulled back from the line. This gives the $2^6$ classes.

Inertia permutes these eight points with two fixed and three transposed pairs by the contact inertia theorem. In an intersection of a subset and its translate, each transposed pair contributes an even number. It follows that $c_I$ is exactly the class of the two fixed points minus the pencil. In product coordinates
$$
                             c_I=(T,(u+w)T,(u+w)T).
$$
Indeed for $z=x\otimes l$ the right side of the defining equation is $\langle x,T\rangle l^t HS l$. The diagonal of $HS$ is $(1,w,w)$ and $H(1,u+w,u+w)^t=(1,w,w)^t$. Pure tensors span.

## 2. The specified contact difference

By §5 of the contact inertia theorem the fixed pair corresponds to the rational odd characteristic translated by $(0,T,T)$. On the other hand the specialization of $[U-V]$ is the rational characteristic minus the pencil because $2\bar V$ belongs to the pencil. Combining these identifications gives
$$
           \overline{[U-V]}=(T,eT,eT),\qquad
                       e=1+b+(c-1)/2\bmod2 .                       \tag{1}
$$
The first projection is unchanged by both graphs. In particular the reduction of $R$ after trivializing its twists is $T\ne0$. The point is rational on the asserted twist since swapping the contacts negates their difference. All identifications on two-torsion are unaffected by the choices of signs.

## 3. Local indivisibility and the Galois action on halves

Let $\sigma$ be an inertia element acting on the elliptic good special fibre by $i$ before twisting. On the good reduction of $E^{\psi\gamma}$ it acts by $\pm i$, and its square acts by $-1$. If a half of $R$ were rational over $\mathbf Q_q$, its reduction would be fixed by this square and therefore killed by two, contradicting (1). Thus $R$ is locally indivisible by two. The curve $E$ has no rational prime-degree isogeny by P. Lemos, *Some cases of Serre's uniformity problem*, 2019, Theorem 1.3, as used in [R1887](R1887-original-cubic-compositum-torsion-and-bitangent-hyperflex-exclusion.md). Neither does a quadratic twist. This excludes nonzero rational torsion on the twist, proving infinite order.

Every half reduces to a point of exact order four, and reduction is injective on the four halves since their differences are two-torsion at an odd prime of potential good reduction. Thus $\sigma^2$ acts by translation by $T$ on the four halves. The generator $\sigma$ acts by a four-cycle. The whole inertia action on these reductions factors through the order-four automorphism group, so inertia has order four in this permutation representation. Its transitivity gives a quartic field totally ramified there, tamely since $q>3$, hence with different and discriminant exponent three. The Galois permutation group contains a four-cycle and surjects on the binary group, which contains a three-cycle by irreducibility. A subgroup of $S_4$ with these properties has order divisible by twelve and cannot equal $A_4$, so is $S_4$. The linear action on differences is the binary action, with kernel the four translations. This proves the field assertions.

Equation (1) concerns the original first projection. Multiplying it by $p$ would preserve the binary conclusion but would not test divisibility by $p$ in the $p$-graph direction.
