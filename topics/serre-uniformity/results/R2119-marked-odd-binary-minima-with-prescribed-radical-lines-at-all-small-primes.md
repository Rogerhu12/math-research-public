# Odd binary minima with prescribed radical lines and reduced shape

Fix an odd squarefree $f>1$ and let $p\nmid f$ run through odd primes with $n=fp\equiv3\bmod4$. At each $l\mid f$ prescribe any nonzero rank-one binary quadratic form $Q_l$ over $\mathbf F_l$. Fix a nonempty open region with compact closure in $0<u<1/2,\ v>1$.

**Theorem (proved).** There are $p^{1/2+o(1)}$ even positive binary matrices
$$
          B=\begin{pmatrix}r&-s\\-s&t\end{pmatrix},\qquad
          rt-s^2=n,\qquad (s/r,\sqrt n/r)\text{ in the region},
          \qquad B[x,y]\equiv Q_l(x,y)\pmod l\quad(l\mid f).
$$
One may choose them so that each of the four lists
$$
                   r,\quad s,\quad N_-=r+t+2s,\quad N_+=r+t-2s
$$
is separately repetition-free. Here $r$ is the minimum. The estimates are for fixed data, so one may use any fixed finite collection of such choices.

For the gluing application partition the prime divisors of $f$ into three nonempty sets and prescribe
$$
             -y^2,\qquad -x^2,\qquad -(x-y)^2/4
$$
on these sets respectively. Then the three directions $(1,0),(0,1),(1,1)$ are radical on their assigned sets and $N_-\equiv-1\bmod f$. If $(2/n)=-(-1/f)$ in Jacobi notation, the nonzero squareclass of $B$ modulo $p$ is nonsquare. Thus all scalar sign choices at $f$ are available simultaneously with the same nonsplit rotation at $p$. The region may in particular impose $\sqrt p/50<r<\sqrt p/25$ and $1/5<s/r<2/5$.

## 1. Marking the ideal packet

We give details of the component issue since fixing just the shape of unmarked classes does not by itself guarantee the congruences. Put $C=\mathbf Q(\sqrt{-n})$ of fundamental discriminant $-n$ and $\mathcal O=\mathcal O_C$. Fix a positively oriented integral basis of $\mathcal O$ in the complex plane. Use column vectors in it and let $A$ be its real basis matrix. Embed $C^\times$ by multiplication matrices $m_x$. In $G=\mathrm{PGL}_2$ take the projective torus of $C^\times$ and its adelic orbit translated by $A^{-1}$ at infinity and by one at all finite places. We use the invariant probability measure on this single orbit in $G(\mathbf Q)\backslash G(\mathbf A)$.

We use the quaternionic form of Duke's theorem as stated by M. Einsiedler, E. Lindenstrauss, P. Michel and A. Venkatesh, [*Distribution of periodic torus orbits and Duke's theorem for cubic fields* (2011), Theorem 4.6](https://arxiv.org/pdf/0708.1113), applied to the **split quaternion algebra** $M_2(\mathbf Q)$. Every weak limit is a probability invariant under the image of $\mathrm{SL}_2(\mathbf A)$ as the discriminant grows. Here the local multiplier order of the finite lattice is the maximal order $\mathcal O$ everywhere, the translated real torus is compact standard, and the discriminant tends to infinity. Directly in the Lie-line definition of their §4.2 the multiplication matrix of $\sqrt{-n}$ has trace zero, is primitive at $p$ since multiplication by $\sqrt{-n}$ on $\mathcal O/p$ is nonzero, and its trace square pairing is $-2n$. Thus the normalized tensor of this line has a denominator at $p$ (up to fixed small constants), already forcing growth.

Take the finite compact open $U$ equal to the usual integral subgroup away from $f$, and at each $l\mid f$ use the kernel of projective reduction modulo $l$. Quotient also by real rotations. In representatives with positive real determinant and integral finite components $k_l$, the component labels are
$$
                     ((\det k_l/l))_{l\mid f}.
$$
In fact global rational change of basis makes the finite lattice standard, and we can arrange positive orientation. The remaining integral determinant-one changes act by the full product of the projective special linear groups at $l\mid f$, by elementary matrices and the Chinese remainder theorem. These are exactly the component labels, and each component is a connected congruence quotient of the upper half-plane.

The orbit has equal mass in all components. To verify surjectivity, choose a rational prime $a\nmid 2n$ split in $C$ with prescribed $(a/l)$ for all $l\mid f$. This is possible by choosing $(a/p)$ to make $(a/n)=1$, then applying Dirichlet's theorem on primes in progressions and quadratic reciprocity. A finite idele defining one prime ideal of norm $a$ gives precisely these determinant signs after standardizing the lattice, since the global change of basis then has determinant $1/a$ and the local components at $l\mid f$ can be taken trivial. The signs form a homomorphism on the torus orbit parameters, proving equal mass. Thus every limit gives positive invariant area on every component. Indeed the projected measure on each component comes from real $\mathrm{PSL}_2$-invariant measure before dividing by rotations, which is unique up to normalization. There is no loss of mass by the stated theorem, so the component weights pass to the limit.

## 2. Reading the quadratic form on a marked chart

For a torus idele $x$ let $I$ be its fractional ideal, locally $x_l\mathcal O_l$. Choose $\gamma\in\mathrm{GL}_2^+(\mathbf Q)$ taking $I$ to the standard lattice. Thus $\det\gamma=1/N(I)$ and $k_l=\gamma m_{x_l}$ is integral unimodular at every finite place. In the corresponding basis of $I$ the Gram form is
$$
                       B[w]=2 N_{C/\mathbf Q}(\gamma^{-1}w)/N(I).
$$
It is even integral of determinant $n$ by the index formula (one may first scale $I$ to be integral). The real matrix of the inverse of the archimedean representative is $A m_{x_\infty}^{-1}\gamma^{-1}$. Its shape up to rotation and scalar is precisely that of this ordered basis of $I$. Therefore the specified region is a real open condition on this chart: in normalized coordinates the second basis vector divided by the first is $-s/r+\mathrm i\sqrt n/r$.

For $l\mid f$ let $L_l$ be the nonzero linear form of reduction of $\mathcal O$ modulo the ramified prime over $l$ in our standard coordinates. Then locally
$$
                      B[w]\equiv2\det(k_l)\, L_l(k_l^{-1}w)^2
                                      \pmod l .                     \tag{1}
$$
Indeed $\gamma^{-1}=m_{x_l}k_l^{-1}$ and norms of integral elements at a ramified prime reduce to squares of residues. Scaling $k_l$ projectively does not change (1). Its right side takes every nonzero rank-one form as $k_l$ varies. In coordinates $L_l(w)=w_1$ this follows by choosing the first row of $k_l^{-1}$ in the desired direction and the second row to give any nonzero determinant. We may fix the integral basis initially as $1,(1+\sqrt{-n})/2$, so $L_l(w)=w_1+w_2/2$ is independent of $p$. Thus choose fixed projective residues realizing all the $Q_l$.

The corresponding chart with these finite residues and the indicated real region has positive limiting measure by §1. Forgetting the marking, the idele distribution gives the uniform ideal class distribution since all classes have equal Haar fibres. Hence a positive proportion of classes have at least one such ordered basis. Two classes giving the same Gram matrix would be homothetic by an orientation-preserving similarity, whose complex multiplier is in $C^\times$ by taking the ratio of corresponding nonzero vectors. Thus the number of matrices is at least a constant times the class number $p^{1/2+o(1)}$ by the imaginary quadratic class number formula and Siegel's lower bound. Here one can take just one matrix per such class.

## 3. Multiplicities and the graph condition

The conditions imply $r,s,t\asymp_f\sqrt p$ with constants also depending on the region, and $r$ is the unique minimum up to sign by square completion. For fixed $s$ the possible $r$ divide $n+s^2$, hence have subpower multiplicity. For fixed $r$ the possible $s$ are roots of $-n$ modulo $r$ in the reduced interval. The number is $O(2^{\omega(r)})$ since $n$ is odd squarefree. For either $N_\pm$ complete the corresponding primitive vector to an integral oriented basis. The mixed entry modulo the norm is again a square root of $-n$, and up to shearing, that entry and the determinant fix the matrix. There is at most one chosen representative per oriented class. Greedy deletion therefore separates all four lists with only a subpower loss.

Finally take any odd represented value $m=B[w]/2$ prime to $n$, choosing the vector locally at two and the divisors of $n$ by primitivity and the Chinese remainder theorem. The value is the norm of an integral ideal $(\gamma^{-1}w)I^{-1}$, so inert prime factors occur to even powers and $(m/n)=1$ by reciprocity. Thus the nonzero Gram squareclasses have product $(2/n)$ over primes dividing $n$. The prescribed small classes have product $(-1/f)$, proving the assertion at $p$. Changing the binary basis to put a primitive radical vector modulo $n$ last gives a matrix with entries $a,nb,nc'$ and $ac'-nb^2=1$ as in [the two small gluings](R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings.md). Its adjugate is integrally equivalent by signed interchange. Since $-c'$ is a nonzero square at every $l\mid f$ and $c'$ a nonsquare modulo $p$, the isotropy equations have the claimed simultaneous solutions.
