# The oriented algebraic logarithm on every even quaternion sphere

Put $K=\mathbf Q(\sqrt{-3})$, let $p>3$ be inert, and take $A:y^2=x^3-72$ with its old cubic torus test $\eta$. Use the fixed algebra $D=K+Kj$, $j^2=-1$, $ja=\bar a j$, the maximal order $\mathcal O_K+\mathcal O_Kj$, and the fixed tame-level function $c_A$ constructed in the [two-packet calculation](2026-12-07-the-two-toric-packets-and-the-first-wild-character-on-one-fixed-quaternion-lattice.md). Enlarge the finite exceptional set so the old test has coefficients integral in $\mathcal O_{K,p}$. Its old toric period at the center is zero: the squared period is proportional to the product of the central values for $y^2=x^3-648$ and $y^2=x^3-8$, the first of which is zero. Summing over any complete sphere still gives zero by the spherical Hecke action.

Choose a unit $\gamma\in\mathcal O_{K_p}^{\times}$ representing a generator of the pro-$p$ quotient of $K_p^\times/\mathbf Q_p^\times$, and use the $p$-adic logarithm which vanishes on Teichmüller units. For every even $m=2r\ge2$, sum over
$$
 \mathcal V_m=\{(a,b)\in\mathcal O_K^2: N(a)+N(b)=p^m,\ p\nmid ab\}.
$$
Define
$$
 J_p(a,b)=-\frac{\log_p(a\bar b/(\bar a b))}
                  {2\log_p(\gamma/\bar\gamma)},\qquad
 S_m=\frac1{12}\sum_{\mathcal V_m}c_A(a,b)J_p(a,b).
 \tag{1}
$$
The numerator and denominator before division by $2$ are in the trace-zero line of $p\mathcal O_{K_p}$, and the denominator generates it over $\mathbf Z_p$. Thus $J_p(a,b)\in\mathbf Z_p$. Its argument is the specific norm-one number $a\bar b/(\bar a b)\in K^\times$. Left multiplication by a unit of $\mathcal O_K$ or by $j$ preserves this quotient, since the latter sends $(a,b)$ to $(-\bar b,\bar a)$. This accounts for the order twelve in (1).

## The logarithm is the actual vertex coordinate

Let $\lambda$ be a Teichmüller unit in $\mathcal O_{K_p}$ of norm $-1$. On the local lattice let $j(z)=\lambda\bar z$. A generator $z$ of the primitive kernel line of $a+bj$ modulo $p^m$ satisfies $\bar z/z\equiv H=-a/(\lambda b)\pmod{p^m}$. Every vertex at radius $m$ arises once modulo the twelve left units, by the norm-ideal argument used for $m=2$. The pro-$p$ exponent $i$ of the line relative to $\gamma$ is determined by
$$
 i\log_p(\gamma/\bar\gamma)\equiv\log_p(z/\bar z)
       \equiv-\tfrac12\log_p(H/\bar H)\pmod{p^m}.
$$
The factor $\bar\lambda/\lambda$ is Teichmüller, so $i\equiv J_p(a,b)\pmod{p^{m-1}}$. This records both sides of Hilbert 90, the kernel rather than the cokernel of the marked adjugate matrix, and the induced minus sign. It proves that $S_m$ is the exact algebraic-logarithmic lift of the first angular moment of the entire torus sum in $\mathcal O[\Gamma/\Gamma^{p^{m-1}}]$. Changing the base vertex of the torus parametrization adds a constant to the exponents. Its contribution vanishes by the old toric mass equality; inversion changes the overall sign.

## Division on successive even shells

Write $P_m$ for the complete radius $m$ toric element, with the finite tame subgroup summed out. Trace from $m$ to $m-1$ on the tree is multiplication by the unramified adjacency eigenvalue $a_p(A)=0$, less the inward edge. In the group ring, for $m\ge4$, projection of $P_m$ to $\mathcal O[\Gamma/\Gamma^{p^{m-2}}]$ equals minus the transfer of $P_{m-2}$ to that group from $\Gamma/\Gamma^{p^{m-3}}$. Indeed every radius $m-1$ vertex has one predecessor and $p$ successors, and its successors' test values sum to minus its predecessor's value. The $p+1$ tame vertices in a fibre of the wild quotient have been summed on both sides. The exponent sum of the $p$ lifts of $i$ is $pi+p^{m-3}p(p-1)/2\equiv pi\bmod p^{m-2}$. Thus
$$
 S_m+pS_{m-2}\in p^{m-2}\mathcal O.
$$
Consequently $D_r=(-p)^{1-r} S_{2r}$ is integral, has $D_r-D_{r-1}\in p^{r-1}\mathcal O$ for $r\ge2$, and converges to an element $D$ with $D-D_r\in p^r\mathcal O$. In particular
$$
 D\ne0\quad\Longleftrightarrow\quad
        S_{2r}\notin p^{2r-1}\mathcal O\ \text{for some }r\ge1. \tag{2}
$$
The reverse follows by taking $r>v_p(D)$. This equivalence has no upper cutoff on $r$.

If $Q_A(1+t)$ denotes the bounded signed theta element with the finite-layer normalization
$$
 P_{2r}=(-1)^{r-1}\prod_{j=1}^{r-1}\Phi_{p^{2j}}(1+t)\,Q_A(1+t)
         \quad\bmod (1+t)^{p^{2r-1}}-1 ,
$$
then the zero-mass equality gives $Q_A(1)=0$. Taking a first derivative at $t=0$ proves $S_{2r}\equiv(-p)^{r-1}Q_A'(1)\bmod p^{2r-1}$, so $D=Q_A'(1)$. This last assertion specifies which signed interpolation is being used. The finite recurrence and (1)–(2) apply directly to the unnormalized integer toric sums.

Each argument in (1) has a factorization over split primes of $K$. If $(a)$ or $(b)$ contains a rational inert or ramified prime ideal, that ideal's generator can be taken rational or of argument a root of unity, contributing zero. Since $h_K=1$, selecting a generator $\varpi$ for each of a pair of split conjugate primes gives the exact finite expansion with coefficients
$$
 \sum_{(a,b)\in\mathcal V_m}c_A(a,b)\,
 \big(v_{\varpi}(a)-v_{\bar\varpi}(a)-v_{\varpi}(b)+v_{\bar\varpi}(b)\big)
$$
multiplying $-\log_p(\varpi/\bar\varpi)/(24\log_p(\gamma/\bar\gamma))$. The finite set of split primes here can grow with $m$ and $p$. Neither the growth bound in (2) nor the exact factorization supplies a value at a chosen $r$ or a fixed logarithm that survives for infinitely many $p$.

## One rational-valued universal series of divisors

Let $\mathcal D_K^-=\bigoplus_{\ell\ {\rm split}}\mathbf Z e_\ell$, choosing one of the two prime ideals over each $\ell$. For $a\ne0$ put $\mathrm d(a)=\sum_\ell(v_{\varpi_\ell}(a)-v_{\bar\varpi_\ell}(a))e_\ell$. Introduce the group-valued series
$$
 \mathcal G(q)=\frac1{12}
 \sum_{\substack{a,b\in\mathcal O_K\\ab\ne0\\(Na+Nb,M)=1}}
      c_A(a,b)\big(\mathrm d(a)-\mathrm d(b)\big)q^{Na+Nb},
$$
where $M$ contains the old level. Its coefficients are finite sums in $\mathcal D_K^-\otimes K$ independent of the study prime. No logarithm or variable prime modulus appears in this definition. For each split $\ell$ send $e_\ell$ to
$-\log_p(\varpi_\ell/\bar\varpi_\ell)/(2\log_p(\gamma/\bar\gamma))$, extending $K_p$-linearly in the coefficients; denote this functional by $\lambda_p$.

For inert $p\nmid M$, among the pairs of norm sum $p^{2r}$ failing primitivity, $p$ divides both entries. Their simultaneous division by $p$ preserves $\mathrm d(a)-\mathrm d(b)$. It also preserves the old test, since the quaternion entries are simultaneously multiplied by the rational central element $p$, acting trivially on the test. It bijects them with the whole sum at $p^{2r-2}$; points with a zero entry have been excluded at both indices. Therefore the exact equalities
$$
 S_{2r}=\lambda_p\big([q^{p^{2r}}]\mathcal G-[q^{p^{2r-2}}]\mathcal G\big)
$$
hold at every depth without any primitive filtering after coefficient extraction. The values $\lambda_p(e_\ell)$ for distinct split primes are linearly independent over $\overline{\mathbf Q}$ for any fixed finite subset, by the $p$-adic Baker–Brumer theorem: after raising all $\varpi_\ell/\bar\varpi_\ell$ to the common exponent $p^2-1$ their logarithms lie in the convergence range, and any multiplicative relation has all exponents zero by the distinct prime ideals. Thus the *exact vanishing in characteristic zero of a finite $S_{2r}$* is tested before applying $\lambda_p$. The required mod-$p^{2r-1}$ nonvanishing in (2) is stronger.

## The original moment is one algebraic logarithm

The rationality of the Hecke eigenvalues permits a fixed test with a stronger reality property. At the finite old places use a compact open subgroup invariant under conjugation by $j$ (intersect with its $j$-conjugate if necessary). Right translation by the finite adele $j$ acts with square one on the rational eigenmodule since $j^2=-1$ and the central character is trivial. At the infinite place the definite representation has weight zero, and all good spherical vectors are fixed by the local unit $j$. The fixed old toric functional is nonzero on the old eigenspace by the local test criterion. Its kernel is proper. Rational vectors span the eigenspace after scalar extension, and every rational vector is the sum of its two rational $j$-projections. Thus one can select a rational vector $f$ of parity $\epsilon\in\{1,-1\}$ on which this functional is nonzero. Both choices and the old lattice are independent of the study prime. This changes the raw numerator normalization by a nonzero fixed tame scalar.

In the column-kernel convention of (1) the old average is $c_A(\alpha)=\int f(\alpha t)\eta(t)\,dt$ with the same finite tame classes and common scalar as before. We can use a rational measure on this finite average. The left action of the rational unit $j$ is trivial (at the study place it is absorbed by the unimodular local lattice), $j^{-1}t=\bar t j^{-1}$, and $\eta(\bar t)=\overline{\eta(t)}$. The rational values of $f$ and its right parity give
$$
       c_A(\bar a,\bar b)=c_A(j\alpha j^{-1})
                    =\epsilon\,\overline{c_A(a,b)} .
$$
On swapping $(a,b)$ with $(\bar a,\bar b)$ the log in (1) is negated. Let $\Delta_\epsilon=\sqrt{-3}$ for $\epsilon=1$ and $\Delta_\epsilon=1$ for $\epsilon=-1$. The coefficient
$$
 d(a,b)=\frac{c_A(a,b)-\epsilon\overline{c_A(a,b)}}{2\Delta_\epsilon}
$$
is rational and takes only finitely many values. Choose a positive integer $H$ clearing all their denominators, discard study primes dividing $H$, and form the single algebraic number
$$
 U_{p,r}=\prod_{(a,b)\in\mathcal V_{2r}}
          \left(\frac{a\bar b}{\bar a b}\right)^{H d(a,b)}\in K^\times .
$$
Then $N_{K/\mathbf Q}U_{p,r}=1$, it is a $p$-unit, and the equality over $K_p$ is
$$
 S_{2r}=-\frac{\Delta_\epsilon}{24H\log_p(\gamma/\bar\gamma)}
                    \log_p U_{p,r}.
$$
In particular the finite-depth test in (2) is exactly
$$
                    U_{p,r}^{\,p+1}\not\equiv1\pmod{p^{2r}\mathcal O_{K,p}}.
$$
Indeed the residue of the norm-one number has order dividing $p+1$, and the logarithm on $1+p\mathcal O_{K,p}$ preserves valuation. The denominator logarithm has valuation one. This gives one quadratic-field congruence, with one integral old exponent table and no choice of embeddings at split primes.

The split divisors that can occur have an additional restriction. For $\ell\nmid M$ split as $(\varpi\bar\varpi)$, the term from $v_\varpi(a)$ at multiplicity $j\ge1$ is obtained by writing $a=\varpi^j a'$; the term from $v_{\bar\varpi}(a)$ uses $\bar\varpi^j$ instead. If $\varpi^j$ and $\bar\varpi^j$ represent the same class in $(\mathcal O_K/M)^\times/\mu_6$, reindex $a'$ by the relevant sixth root of unity. The entire coefficient for this multiplicity cancels, with the $q$-exponent and all fixed weights intact. The same argument applies in the $b$-slot. Thus a split prime with trivial anticyclotomic class in that finite ray quotient never occurs in $U_{p,r}$, and for other split primes the multiples of the order of that class give zero contribution to the valuation expansion. The remaining $U_{p,r}$ still vary with both parameters. No conclusion on the infinitude of the resulting noncongruences is implicit in the fixed table.

## Simultaneous Hecke compatibility for several study primes

Let $C$ be divisible by the old level and all fixed denominators. Only study primes prime to $6C$ are used.

Let $M=\prod_{p\in S}p^{r_p}$ be a product of powers of distinct study primes. In $\mathcal O_K^2$ take **all** solutions of
$$
                 Na+Nb=M^2,\qquad
                 (a,b)\not\equiv(0,0)\pmod q\quad(q\mid M).
$$
The last conditions force both entries to be nonzero and units at all $q\mid M$. Define
$$
       U^\star(M^2)=
       \prod_{(a,b)}
       \left(\frac{a\bar b}{\bar a b}\right)^{H d(a,b)}\in K^\times.
       \tag{A}
$$
For $M=p^r$ this is precisely $U_{p,r}$. For all $p\in S$ simultaneously one has
$$
 \log_p U^\star(M^2)\equiv
  \left(\prod_{\substack{q\in S\\q\ne p}}(-q)^{r_q-1}(-q-1)\right)
                                  \log_p U_{p,r_p}
              \pmod {p^{2r_p}\mathcal O_{K,p}}.                         \tag{B}
$$

To verify (B), identify the family of right ideals of the fixed maximal order with the product of the local lattice sets. At $q\mid M$ local primitivity means that the elementary divisors are $1,q^{2r_q}$; it is exactly the sphere of radius $2r_q$. There are no additional choices elsewhere. The local lattices glue by intersection with the rational quaternion algebra; the order has class number one, so a global generator exists, unique up to one group of twelve units. Its adjugate $\alpha=a+bj$ gives the displayed pairs, with **one** global factor twelve. The local image line of a right-ideal generator is the kernel of $\alpha$ modulo $p^{2r_p}$. Thus the exponent derived from its normalized logarithm agrees with the local torus exponent modulo $p^{2r_p-1}$ and depends on the vertex at $p$ alone to that precision.

Hold that vertex fixed and perform the sums at $q\ne p$. Each local sphere sum is the action of its unnormalized spherical Hecke operator on the same global test, with the remaining coordinates unchanged. This is the elementary action of a sum over right $K_q$-cosets on the vector: the test is spherical at $q$, its old torus averages commute with this action at the other places, and the evaluation of $\alpha$ at the old places is its adjugate evaluation just as for one sphere. Equivalently evaluate the automorphic function with the old torus coordinates and all local vertex representatives, then use the global right-ideal generator to put these representatives back into the fixed maximal-order chart. The discarded finite rational center acts trivially. Therefore the calculation takes place in the same Hecke eigenspace. There are no independent character projections at the newly added primes. The operator summing all integral ideals of norm $q^e$ has eigenvalue $a_{q^e}(A)$ in the weight-two unnormalized convention: this follows from $T_0=1$, $T_1$ equal to the adjacency sum, and $T_e=T_1T_{e-1}-qT_{e-2}$. Removing the nonprimitive ideals amounts to subtracting $T_{e-2}$, as central multiplication by $q$ acts trivially. For $e=2r_q$ use $a_q(A)=0$ to obtain $a_{q^e}-a_{q^{e-2}}=(-q)^{r_q-1}(-q-1)$. These integers are rational, so the same argument holds after passing to the single rational component $d$.

The products of the finite torus exponent with the full old weight can thus be compared modulo $p^{2r_p-1}$ at once for all other spheres; no characteristic-zero comparison of the individual chosen logarithm lifts was used. Multiplication by $24H\log_p(\gamma_p/\bar\gamma_p)/\Delta$ gives (B); the logarithm of the generator has value one at $p$. If all $p\in S$ lie in $(X,2X)$ with $X>5$, none divides $q+1$ for a distinct prime $q$ in that interval. Indeed $p\mid q+1$ would imply $q+1=p$ or $2p$. The former has the wrong parity. In the latter case $q=2p-1$ is divisible by $3$ since $p\equiv2\bmod3$. Hence the factors in (B) are $p$-units for these sets. The original finite-depth test at each $p$ is then equivalent to
$$
             U^\star(M^2)^{p+1}\not\equiv1\pmod{p^{2r_p}}.
$$
The reference curve and positive real constants have already been accounted for by the normalization of the signed theta element; this congruence concerns the test of the selected original signed derivative.

There is also an all-coefficient version. For $n$ prime to $C$, write $U(n)$ for (A) over all pairs $Na+Nb=n$, $ab\ne0$, omitting the local primitivity conditions. In particular $U(1)=1$. The norm-one arguments are $p$-units even when $a$ or $b$ is divisible by the inert prime: a common rational power of $p$ cancels from $a/\bar a$ or $b/\bar b$. For $(n,pC)=1$,
$$
 \log_p\!\left(\frac{U(np^{2r})}{U(np^{2r-2})}\right)
             \equiv a_n(A)\log_p U(p^r)_{\rm prim}
                    \pmod {p^{2r}\mathcal O_{K,p}},
 \qquad U(p^r)_{\rm prim}=U_{p,r}.                                   \tag{C}
$$
The quotient removes the pairs with $p\mid a,b$ by exact rational central scaling. All remaining local conditions at primes dividing $n$ are unrestricted integral ideals of the prescribed norm and so act by $T_n$ rather than the primitive sphere. Equation (C) follows by the same local argument, and the definition does not single out one eigenvalue at a new prime as an extra nonvanishing input.

For a split prime $\ell=\varpi\bar\varpi$ away from $MC$, the exponents of (A) have exact divisor sums. For example, the contribution at multiplicity $k$ in the $a$-slot, before the factor from taking the conjugate quotient, is the coefficient at $q^{M^2}$ of
$$
 \sum_{a',b}\big(d(\varpi^k a',b)-d(\bar\varpi^k a',b)\big)
                q^{\ell^kNa'+Nb},
$$
with $a'b\ne0$ and with the primitivity at each $p\mid M$ imposed. Subtract the corresponding $b$-slot expression and sum over $k\ge1$, a finite range for the specified coefficient. This verifies exact cancellation whenever $\varpi^k$ and $\bar\varpi^k$ give the same old ray class modulo the global units. No conclusion on the other split primes is needed for (B).

For scale, the total number of pairs in (A) is exactly $12\prod_{p\mid M}p^{2r_p-1}(p+1)$, the product of all the sphere sizes times the unit group. Every factor's logarithmic Weil height is $O(\log(2M))$; the finitely valued exponents are bounded by a fixed constant. The direct height bound is therefore $O(M^2\prod_{p\mid M}(1+1/p)\log(2M))$. Equation (B) gives one actual algebraic number for a prescribed finite collection of study primes. This height estimate by itself leaves the simultaneous deep congruences possible, and (B) does not establish nonvanishing at infinitely many primes.
