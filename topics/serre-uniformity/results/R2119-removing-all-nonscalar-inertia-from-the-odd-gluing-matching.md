# The odd-gluing rank is supported at good primes of one quadratic twist

Use [the odd scalar gluing](R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md) and its [norm-one product $W_r$](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md). Put $n=fp$ and $G_0=\operatorname{diag}(M,n)$ on the original elliptic cube. Keep $q>7$, $q\nmid fp$, split in the actual Cartan field $K$, and of potentially good reduction. Write $e_q$ for the order of the good geometric inertia of $E$ there and $v(q)=1$ at either place of $K$.

**Theorem (proved).** For each profile we have
$$
 \begin{aligned}
 e_q=4&\quad\Longrightarrow\quad v(W_r)=0,\\
          \sum_{e_q=3,6}|v(W_r)|\log q&\le96\log n .              \tag{1}
 \end{aligned}
$$
In the sum take one place per rational prime, with either choice. Consequently the rank and matching of [the all-height theorem](R2119-half-power-rank-in-the-actual-cartan-field-at-every-height-and-every-prime.md) persist at good primes of **one** rational quadratic twist of $E$. On the retained rows,
$$
                              v(W_r)\in16\mathbf Z .               \tag{2}
$$
The twist may be chosen independently of $p$ and of the profiles.

## 1. Two fixed Hermitian factorizations

The inertia orders in question are $1,2,3,4,6$ by the tame good-model calculation of [the auxiliary rotation theorem, §3](R2119-the-only-possible-auxiliary-twist-is-at-five-and-the-common-rotation-class-test.md). If the order is $3,6$ or $4$, the special elliptic fibre $E_0$ has invariant zero or $1728$, respectively. The action of inertia on $E[p]$ is faithful since it is the action of automorphisms of this good fibre and $p>37$. A Frobenius lift centralizes inertia because $q$ splits in $K$ and the Cartan is abelian. Thus $q\equiv1\bmod e_q$ by tame conjugation. The special elliptic curve is ordinary, with endomorphism ring $\mathcal O$ the Eisenstein or Gaussian integers, respectively. Indeed the corresponding roots of unity act, and the CM prime is split. Also $p$ is inert in this CM order since the nonscalar automorphism acts in the nonsplit Cartan. Its centralizer modulo $p$ is $\mathcal O/p$. Hence the specialized $u$ is one of the two roots of $u^2=c$ there, exchanged by conjugation. No choice of $q$ changes this unordered pair.

Let $t\in\mathcal O$ lift one of the roots at $p$ and the scalar $\lambda$ at $f$. Set $g=(0,1,t)^t$. In the Hermitian space of $G_0$ the lattice
$$
                 \Lambda=\mathcal O^3+\mathcal O g/n
$$
is integral since $c+t\bar t\equiv0\bmod n$. Its index above $\mathcal O^3$ is $n^2$ and $\det G_0=n^2$, so it is unimodular.

Every positive definite unimodular Hermitian lattice over these two rings of rank $d\le3$ is standard. Indeed these are principal ideal rings and in complex Euclidean coordinates the real covolume is at most one. If the minimum squared were at least two, for every point $x$ we would have
$$
                         \sum_{v\in\Lambda}(1-|x-v|^2)_+\le1.
$$
For $m>0$ terms with positive weight the sum of the squared distances is at least $1/m$ times the sum over unordered pairs of their mutual squared distances, hence at least $m-1$. Integrate over a fundamental domain to get covolume at least $\pi^d/(d+1)!>1$. Thus a norm-one vector exists and splits off orthogonally, proving the assertion inductively.

An isometry $\Lambda\to\mathcal O^3$ gives a matrix $F$ on $\mathcal O^3$ with
$$
                    F^\dagger F=G_0,\qquad Fg\equiv0\bmod n .
$$
As a map on $E_0^3$ it has degree $n^2$ and kills the graph, hence identifies the polarized quotient with the standard triple. The opposite graph uses $\bar F$. These matrices can be fixed once for the profile and CM order. At any prime under consideration the order of the two matrices is immaterial. Their reductions modulo two act on the special two-torsion, since the isogenies have odd degree. The characteristic vector of the original pairing is the third standard vector because $M$ is even and $n$ odd. Thus all three translations of the base odd refinement map to multiples of the last column of $F$ or $\bar F$.

## 2. The Gaussian case

Here $p\equiv3\bmod4$ by inertness, and the gluing table gives $n\equiv3\bmod8$. Write $\mathcal O/2=\mathbf F_2[\epsilon]$, $\epsilon=1+i$, $\epsilon^2=0$. The module $E_0[2]$ is free of rank one over this ring since $1+i$ has degree two and cannot kill all the two-torsion. Conjugation is trivial on the ring. Write
$$
                        F=(I+\epsilon C)A\bmod2
$$
with $A,C$ binary. Then $A^tA=G_0\bmod2$, $A$ invertible, and $C$ symmetric by the coefficient of $\epsilon$. The matrix $A$ takes the characteristic vector to $(1,1,1)^t$ and the binary plane onto its orthogonal complement. Put $d_j=\sum_{l\ne j}C_{jl}$ in $\mathbf F_2$.

For each $j$, choose an integral vector in the binary plane whose image by $A$ is one in both slots other than $j$ and zero in slot $j$. Its norm after applying $F$ is $2+2d_j\bmod4$. Each Gaussian unit residue modulo two has norm $1\bmod4$, and the remaining coordinate reduces to $\epsilon d_j$. But the original norm is $2\bmod4$. Indeed an even binary Gram matrix with entries $2a,s,2b$ of determinant $3\bmod8$ has $s,a,b$ odd, and $aX^2+sXY+bY^2$ is odd on every nonzero binary residue. Hence $d_j=0$ for each $j$.

In dot coordinates the base refinement on $x+\epsilon y$ is $\sum_j(x_j+y_j+x_j y_j)$ since the odd elliptic refinement is one at every nonzero vector. Applying $I+\epsilon C$ changes it by $\sum_j d_j x_j=0$. The map $A$ already transports the original base refinement to this one by definition. The entries of $(I+\epsilon C)(1,1,1)^t$ are all units. Translating by any of the three nonzero elliptic labels therefore gives three even elliptic restrictions. No theta-null in the orbit vanishes on either product. This proves the first line of (1).

## 3. The Eisenstein case

Here $\mathcal O/2=\mathbf F_4$. The base refinement is invariant by the scalar cube root of unity on the three elliptic slots. As this automorphism has no nonzero fixed vector on two-torsion, the invariant refinement is unique and so becomes the sum of the three odd refinements on the product. The last column $h$ of $F$ modulo two has either one or three nonzero entries by its odd norm. In the latter case there is again no vanishing. Otherwise put its nonzero entry first. In this case all three marks are odd on factors two and three and even on the first. Their valuations on each quotient are equal by the transitive inertia action on the three labels. This uses splitting of $q$ in $K$ so that each quotient is preserved.

Multiplying rows by units and permuting if necessary, the last, first and second columns of $F$ modulo two can be taken to be
$$
                 (1,0,0)^t,\quad(0,1,1)^t,\quad(0,\omega,\omega^2)^t
$$
where $\omega$ is a primitive cube root. Indeed the last two indicated columns are perpendicular to the first displayed one, isotropic with mutual pairing one, and independent. The row operations can be made over $\mathcal O$ because its units surject onto $\mathbf F_4^\times$. Put
$$
                S=F\bar F^{-1}=F G_0^{-1} F^t .
$$
This symmetric unitary matrix reduces modulo two to the transposition of slots two and three. Thus $S_{23}\ne0$, $|S_{23}|\le1$ in the complex absolute value, and $n S_{23}$ is an Eisenstein integer by the formula for $G_0$.

Take the good model over the strict unramified base extended with ramification index $e_q\le6$. Let $l$ be the logarithm of the elliptic Serre–Tate parameter and $L_A$ the symmetric matrix of the target logarithms in the product model. These logarithms preserve valuations of parameters minus one, since $1/6>1/(q-1)$. We have $l\ne0$ as the canonical lift would have CM. Use the embedding of $\mathcal O$ on the étale Tate line. Functoriality of the Serre–Tate pairing for the isogeny and its dual gives
$$
           F^t L_A=l\,\bar F^t,\qquad L_A=l\,\bar S ,
$$
and the conjugate matrix for the other graph. Indeed the dual map under the product polarizations on source and target is $\bar F^t$. The pairing evaluates on an image in the first variable by applying the dual to the second variable.

Use [the joint two-null ideal](R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple.md) on factors two and three, before taking the sixteenth powers. By equality of all three valuations, the common order on the quotient with matrix $lS$ is exactly
$$
            \min\{v(l)+v(S_{23}),\,2v(l)+v(S_{12}S_{13})\}.
$$
It lies between $v(l)$ and $v(l)+v(S_{23})$ since $q\nmid n$. The conjugate bound holds for the other quotient. All differential and discriminant normalizations are units in good frames here. Thus
$$
                |v(W_r)|\le 48\,v_q\!\left(
                         |N_{\mathcal O/\mathbf Z}(nS_{23})|\right).
$$
The integer on the right inside the valuation is fixed for this profile and lies between one and $n^2$. This proves the second line of (1).

## 4. Retaining the rank

Globally twist by the squarefree product of primes $q>3$ at which $E$ has potentially good reduction of inertia order two. At each such prime the quadratic inertia becomes trivial, since the unique quadratic tame character there cancels the scalar action. Already good places with $q>3$ stay good, as the twisting character is unramified there. Thus all retained potentially good primes with $e_q=1,2$ are good for this one twist. Twisting all slots simultaneously does not change the values. Geometrically the graph identifications transport the marking and a common change of elliptic differential cancels. At such a prime the isogeny degree is a unit, the marks are defined over an unramified extension by prime-to-$q$ torsion, and in a primitive frame $s_m$ is a unit times the sixteenth power of the raw evaluation, by the individual evaluation construction. This proves (2).

To see that discarding the other rows preserves the rank, use the $m$ separated parameters of §3 of the all-height theorem. On the discarded nonscalar rows each column has total integral absolute value $O(\log n)$ by (1). Thus the rank of those rows alone need not be small, but their effect on the separation argument is controlled as follows. Use **binary** digit products, thinning first to $m'\ge M p^{-o(1)}$ parameters with $m'\le \sqrt p/(\log p)^3$ if needed. Each nontrivial difference $U$ is distinct from one and satisfies
$$
                             h(U)\gg H/\sqrt p .
$$
At the real place carrying at least half the height this follows by (5) there and the first active logarithm, using $b_r\gg\sqrt p$ and $h(U-1)=h(1/(U-1))$. Otherwise the first active depth gives that same lower bound by summing over the true poles. On the discarded nonscalar rows the entire difference has weighted norm $O(m'\log n)=o(\sqrt p)$, while $H\gg p$. All archimedean logarithms of absolute values vanish. Thus in the remaining weighted valuation space, temporarily keeping the bounded number of small primes and those dividing $2fp$, the $2^{m'}$ vectors are mutually separated by $\gg H/\sqrt p$ and lie in a ball of radius $O(m'H)$. Volume comparison gives dimension $\gg m'/\log p$. Removing the bounded number of temporary rows preserves the claimed $M p^{-o(1)}$ bound. As in the all-height theorem, a nonzero term in a maximal minor gives the matching.
