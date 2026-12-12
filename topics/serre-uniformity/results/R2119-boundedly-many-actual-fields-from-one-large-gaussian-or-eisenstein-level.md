# Boundedly many actual quotient fields from one large Eisenstein or Gaussian level

Let $E/\mathbf Q$ be non-CM. At distinct primes $p>37$ select any finite collection of attained nonsplit-normalizer levels, at most one per prime. Group them by their actual imaginary quadratic quotient fields $K$ and denote the products by $P_K$. Write
$$
      V=\prod_{q\ge5,\ v_q(j(E)-1728)>0\ {\rm odd}}q,\qquad
      U=10+V,\qquad F=\mathbf Q(i)\ \text{or}\ \mathbf Q(\sqrt{-3}).
$$

**Theorem (proved).** For every $\kappa>0$ there is a constant $C_\kappa$ such that if $F$ occurs and
$$
                               P_F\ge U^\kappa ,
$$
then the number of **all distinct actual fields** in the collection is at most $C_\kappa$. There are no discarded small levels. The result includes rational cube invariants and arbitrary denominators.

**Corollary (proved).** If $J=j(E)$ is a noncube, $P=\prod_K P_K$ and $P_F\ge P^\kappa$ for either of these two fields, then for some $b(\kappa)>0$
$$
                    V\prod_{q\ge5,\ 3\nmid v_qJ}q\gg_\kappa P^{2+b(\kappa)} .
$$
Indeed if $V>P^3$ this is immediate with $b<1$. Otherwise $P_F\ge U^{\kappa/4}$ for large $P$, hence the theorem bounds the sign rank. Apply [continuity at the joint octahedral transition](R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank.md). No a priori bound on the sign rank or on $V$ is assumed in this corollary.

## 1. Selection of independent signs

All the conductors divide $B=24V$ by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Therefore the assertion at bounded $U$ is immediate. Put
$$
                    \eta=\min(\kappa/12,1/100),\qquad z=U^\eta .
$$
Then $4z^6<P_F$ once $U$ is sufficiently large. Suppose we have $r$ fields $K_i$ with $W_i=P_{K_i}\ge W_0$ whose characters are linearly independent modulo the character of $F$, where $r$ will be fixed in terms of $\eta$ and then $W_0$ chosen in terms of $r,\eta$. Denote by $\mathscr B$ the primes $q\le z$ coprime to $B$, split in $F$, at which at least one of these signs is negative. By [the uniform short split sieve](R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs.md), for any fixed $\epsilon>0$ we can choose $W_0$ so large that
$$
                \sum_{\substack{y<q\le y^2\\q\in\mathscr B}}\frac1q
                              \le \epsilon\qquad(y>1).                \tag{1}
$$
In fact sum the dyadic estimate over the interval for each $W_i$. The sum of $1/\log(2Y)$ over the dyadic blocks meeting it is bounded absolutely. We will take $\epsilon$ a sufficiently small absolute constant.

Work with nonzero integral ideals of $\mathcal O_F$ and set
$$
 \rho_B=\prod_{\mathfrak q\mid B}(1-(N\mathfrak q)^{-1}),\qquad
 \rho_*=\rho_B\prod_{q\in\mathscr B}(1-1/q)^2 .
$$
We will compare two bounds for harmonic mass, i.e. the sum of $1/N\mathfrak a$. We restrict to ideals with norm coprime to $B$, free of the primes of $\mathscr B$, and having all $r$ signs positive on the norm.

## 2. A lower bound at large norms

Let $k=\lceil 10/\eta\rceil$. Choose $k$ distinct split primes in $(z^{1/2},z]$ outside the exclusions. Their reciprocal sum before forming products is bounded below by an absolute positive constant. Indeed the whole split interval gives $\tfrac12\log 2+o(1)$ by the prime number theorem in the fixed progression, the primes of $B$ cost $o(1)$ by size, and (1) costs at most $\epsilon$. The mass of unordered $k$-fold products is consequently $\gg_\eta1$, since repeated entries in ordered products cost $o_\eta(1)$. Take one prime ideal over each selected prime.

Multiply by an arbitrary ideal of norm at most $z^{1/3}$ avoiding $B$ and $\mathscr B$. Its norm has all signs positive, since split primes up to $z$ with any negative sign have been excluded and inert primes occur to even exponents. The harmonic mass of such cofactors is
$$
                             \gg \rho_* \log z .
$$
To verify this, take the Euler product with all powers for allowed prime ideals of norm at most $z^\gamma$, where $\gamma>0$ is a sufficiently small absolute constant. Before deletion this product is $\gg\log(z^\gamma)$ by the fixed split progression. Deletion leaves at least the factor $\rho_*$. Under the resulting harmonic probability weights the expected logarithm of the ideal norm is at most
$$
               \sum_{N\mathfrak q\le z^\gamma}
                   \frac{\log N\mathfrak q}{N\mathfrak q-1}
                        \le 2\gamma\log z+O(1).
$$
Here each rational prime contributes at most twice the ordinary prime term. Markov's inequality gives the assertion by choosing $\gamma$ small.

The large prime ideals in the products are recoverable by their norms, so there is no extra multiplicity. The total norms lie in $(U^5,U^{11}]$. This gives the lower bound
$$
                          \gg_\eta \rho_*\log U                         \tag{2}
$$
for the restricted mass there, with constant independent of $r$.

## 3. Upper bound with the same local factors

First work in $X<N\mathfrak a\le2X$ with $X\ge U^5/2$. The two rings are principal, so count generators modulo their fixed finite unit groups. At modulus $B$ the fraction of all residues satisfying the norm conditions is exactly $\rho_B/2^r$. Indeed the units have fraction $\rho_B$ by the Chinese remainder theorem. Their norms are distributed uniformly on the kernel of the character of $F$ in $(\mathbf Z/B)^\times$. At unramified primes the norm on units is surjective by the finite-field norm and lifting by the surjective residue trace, or by the split description. At three in the Eisenstein case the modulus there is three and the image is $\{1\}$ modulo three. At two in the Gaussian case the image modulo eight is $\{1,5\}$ by sums of squares. These are exactly the stated local conditions. Independence now gives the fraction.

For a squarefree $d$ made of primes of $\mathscr B$, further requiring $d\mid N\mathfrak a$ multiplies this fraction by
$$
                            g(d)=\prod_{q\mid d}(2/q-1/q^2)
$$
because each prime splits. Thus the number with these conditions, before excluding the primes of $\mathscr B$, is
$$
             c_F X\,\frac{\rho_B}{2^r}g(d)
                      \left(1+O(Bd/\sqrt X)\right)                   \tag{3}
$$
for $Bd\le\sqrt X$. Here $c_F>0$ is fixed. Indeed in each residue class of the planar lattice modulo $Bd$ the norm annulus has main term its area divided by the fundamental area and by $(Bd)^2$, and error $O(1+\sqrt X/(Bd))$ by boundary squares. Summing the same relative estimate over the allowed classes proves (3).

Divide $\mathscr B$ into blocks $\mathscr B_j$ in $(z^{2^{-j-1}},z^{2^{-j}}]$, $j\ge0$. For each block majorize its exclusion indicator by the even truncation
$$
              \sum_{\substack{d\mid N\mathfrak a,\ q\mid d\Rightarrow q\in\mathscr B_j\\
                             d\ {\rm squarefree},\ \omega(d)\le 2j+2}}\mu(d).
$$
These bounds are nonnegative by the alternating binomial identity. Multiply them and use (3), since every resulting $d$ satisfies $d\le z^{\sum_{j\ge0}(2j+2)2^{-j}}=z^8$.

The main-term multiplier in block $j$ exceeds the exact product $\prod_{q\in\mathscr B_j}(1-g(q))$ by at most $(2\epsilon)^{2j+3}/(2j+3)!$, by the next inclusion-exclusion term and (1). The exact product is at least $1-2\epsilon$. Hence the product of all main-term multipliers is at most an absolute constant times $\rho_*/\rho_B$. The summed error in units of $c_F X\rho_B/2^r$ is at most
$$
          O\left(\frac{B z^8}{\sqrt X}\prod_{q\in\mathscr B}(1+g(q))\right)
                 \ll U^{-1}(\log U)^2=o(\rho_*/\rho_B).
$$
Here the ordinary Mertens bounds give also $\rho_*/\rho_B\gg(\log U)^{-2}$. This proves the upper bound $O(X\rho_*2^{-r})$ in the annulus. Summing dyadically yields restricted mass $O(2^{-r}\rho_*\log U)$ in $(U^5,U^{11}]$ with absolute constant.

## 4. All fields

Comparison with (2) is impossible if $r$ is chosen sufficiently large in terms of $\eta$. Thus for the corresponding fixed $W_0$ the fields of product at least $W_0$ span dimension less than $r$ modulo the character of $F$. There are at most $2^r$ such fields. Every remaining field uses at least one distinct coefficient prime below $W_0$. This proves the theorem and its corollary.
