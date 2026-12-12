# Simultaneous three-pair images from the depth of the original denominator

Let $j(E)$ be nonintegral and keep the unmodified three curves $A_i$ with $d=1$ of [the two-root nonisogeny theorem](R2119-the-three-conjugate-two-root-curves-are-never-geometrically-isogenous.md). Use $L=K\mathbf Q(E[2],\mu_3)$. Fix any finite nonempty set $\mathcal P$ of primes $l\ge5$, independent of the exceptional $p$. Put
$$
            d_q=-v_q(j(E))/p,\qquad h_l=\min_{q\ \mathrm{true\ pole}} v_l(d_q).
$$
Write $C_l(0)=\mathrm{SL}_2(\mathbf Z_l)$ and let $C_l(h)$ for $h>0$ be its principal congruence kernel at level $l^h$.

**Theorem (proved).** There are $p^{1/2+o(1)}$ profiles for which the simultaneous image on **all three pairs** over $L\mathbf Q^{\rm ab}$ contains
$$
                              \prod_{l\in\mathcal P} C_l(h_l)^3 .
$$
In particular the full special linear product occurs if every $h_l=0$. In this case the product remains full after adjoining the torsion of every elliptic curve over $\mathbf Q$. The $h_l$ need not be bounded for the first assertion.

## 1. Prescribing the shallow depth

Let $M=\prod_{l\in\mathcal P} l$. In [the odd scalar gluing](R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md) choose
$$
                           r\equiv f-1\bmod fM .
$$
Then $\mu=1$, $g_r=1$ and $2b_r=(r+1-f)/f$ is a multiple of $M$. This congruence also works for $l=f$ since it then imposes the necessary condition modulo $f^2$. It is an invertible progression for $r$ modulo $fM$: in the four cases $f=7,17,3,5$ the divisors of $f-1$ are supported on two and three.

Here are details of the count. For $r=2m$ we impose the corresponding invertible progression for odd $m$ modulo $2fM$. In (2) of the scalar gluing replace the two weights by the Dirichlet characters $\rho$ of this fixed modulus. In the convolution the weights become $\rho$ and $\rho\chi_{-fp}$. The second is a fixed-period function times $(\cdot/p)$, so the identical Burgess estimate there applies after splitting residue classes. Below the cutoff $p^{5/16}$ for the second variable, every nonprincipal first character has bounded partial sums. The principal term gives $Y$ times $L(1,\chi_{-fp})$ with the fixed Euler factors removed and multiplied by the positive density of the coprime integers. Those factors are uniformly bounded above and below by positive constants. Thus only the principal term contributes to the main term after character orthogonality. Removing rational content uses the same Möbius truncation, with weights $\rho(e^2)$ of modulus at most one. This gives the original lower bound with a different fixed constant by the same Siegel estimate. The congruence enforces both required genus conditions as in §1 there. We keep one choice per distinct $r$.

## 2. Isolating one pair at the first possible layer

Work first over $L$. At a true pole $q$ and a place over it the three curves are multiplicative with possibly a quadratic twist. Indeed the parameters $t_i$ of the Legendre models approach one with $q>3$, and $L$ contains the square roots needed for the models. By §1 of the nonisogeny theorem their positive pole depths in rational normalization are
$$
                   (2b_r+1)d_q,\qquad 2b_r d_q,\qquad 2b_r d_q .
$$
The ramification index of $L$ divides a power of two here by the binary Tate action, since $K$ and the third roots of unity are unramified. Also $q$ avoids $\mathcal P$ for large $p$.

For each $l$ choose $q$ attaining $h_l$. Tate uniformization in simultaneous tame inertia gives unipotents whose upper entries in adapted bases are the three displayed numbers multiplied by a common $l$-adic unit, allowing individual unit changes of basis. Indeed adjoining all $l$-power roots of a local unit is unramified, and inertia on roots of a uniformizer gives the surjective tame character. One can square an inertia generator to kill all quadratic twists. Thus for $h_l=0$ this gives a nonidentity unipotent mod $l$ in one factor and identity in the two others. For $h_l>0$ its class in the depth-$h_l$ graded piece is a nonzero nilpotent in one factor and zero in the others. By a binary three-cycle with positive Cartan sign the three curves are permuted, and $L/\mathbf Q$ is normal. Conjugating gives all three placements.

Marginally each image over $L$ contains $\mathrm{SL}_2(\mathbf Z_l)$ by [the odd-level theorem](R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves.md). We can work in the joint image with all determinants one, which contains the inertia elements just used in its $l$-projection, since the local $l$-adic cyclotomic character is unramified there. In the following argument take one $l$ at a time. For $h_l>0$ conjugation by a full marginal image and addition in the graded piece give all three copies of $\mathfrak{sl}_2(\mathbf F_l)$. Indeed the conjugates of the upper elementary nilpotent span the Lie algebra, by interchanging axes and conjugating by a lower unipotent. Taking $l$th powers supplies every higher layer. For $h_l=0$ conjugating and powering first gives the full product modulo $l$ by elementary matrices. Moreover taking the $l$th power of the actual unipotent gives the same isolation at depth one. Thus in both cases the closed image over $L$ at $l$ contains $C_l(h_l)^3$.

These subgroups survive restriction to $L\mathbf Q^{\rm ab}$. For $h_l=0$ use perfectness. For $h_l>0$ the commutators of $C_l(h_l)$ supported in a single slot with the entire joint image generate this subgroup topologically in that slot. Indeed on the first graded layer the differences of conjugates span the whole Lie algebra: a diagonal with entries $2,1/2$ scales the upper nilpotent by four, and we can conjugate again. Lift by powering. All such commutators die in the abelian restriction quotient.

For simultaneity first project onto the factors with $h_l=0$. The perfect groups for distinct primes have no common nontrivial simple continuous quotients since the only possibilities are the distinct $\mathrm{PSL}_2(\mathbf F_l)$ by the pro-$l$ kernels, centers and simplicity. Hence the product is full by the subdirect product lemma. For the other primes, to isolate a given deep factor one may use the original simultaneous inertia, taking its pro-$l$ part on the tame side. All the other Tate-module coordinates are trivial there (the chosen $q$ avoids $\mathcal P$, and we kill the quadratic twists). Thus the conjugation and commutator argument actually produces elements supported in the single prime $l$, also when $h_l=0$. This proves the full displayed inclusion.

## 3. Adjoining all rational elliptic torsion when the image is full

Suppose every $h_l=0$ and put $B=L\mathbf Q^{\rm ab}$. If restriction to the compositum of $B$ and all rational elliptic torsion lowers the full product image, the resulting nontrivial profinite quotient has a finite simple quotient. By perfectness, the congruence filtration and simplicity of the projective groups this is a $\mathrm{PSL}_2(\mathbf F_l)$ quotient from a single slot. Its kernel on $G_B$ is not stable under $G_{\mathbf Q}$, since the three independent kernels are permuted cyclically by a lift fixing $K$.

On the other hand every such simple quotient of the rational torsion image over $B$ has stable kernel. By compactness it factors through finitely many prime-power coordinates. A simple nonabelian quotient of a subdirect product factors through one coordinate: for two projections the two kernels commute, and their images in a nonabelian simple group cannot both be nontrivial. Apply induction. In a single rational prime-power coordinate at $t$, the solvable congruence kernel and the scalar center are killed. For completeness let $U$ be the projective image over $B$ in $\mathrm{PGL}_2(\mathbf F_t)$. If $t\mid |U|$, either all order-$t$ subgroups have the same fixed point, making $U$ solvable, or two different ones generate $\mathrm{PSL}_2(\mathbf F_t)$ by moving their fixed points to zero and infinity and using that $t$ is prime. In the latter case a nonabelian simple quotient requires $t\ge5$ and $U=\mathrm{PSL}_2(\mathbf F_t)$: otherwise $U=\mathrm{PGL}_2(\mathbf F_t)$ and a kernel of order two would centralize the special linear image, impossible. Thus the quotient kernel on $U$ must be trivial.

If $t\nmid|U|$, count the exceptional orbits on the geometric projective line. Every nonidentity element fixes exactly two points and each stabilizer of a point is cyclic (the translation kernel has characteristic order). For the orders $e_j>1$ of representatives the count is $\sum_j(1-1/e_j)=2-2/|U|$. There are at most three. Two orbits force cyclicity, and in the three-orbit case, ordering the $e_j$, either the first two are two, giving a cyclic subgroup of index two, or the only possibilities are $(2,3,3),(2,3,4),(2,3,5)$ and $|U|\le60$. For a nonabelian simple quotient of the indicated size, at least $60$, the quotient must again be an isomorphism on $U$. Consequently in every case the kernel on $G_B$ is the kernel of the entire projective coordinate, stable under $G_{\mathbf Q}$ because that coordinate is rational and $B$ is Galois. This contradiction proves the final assertion.
