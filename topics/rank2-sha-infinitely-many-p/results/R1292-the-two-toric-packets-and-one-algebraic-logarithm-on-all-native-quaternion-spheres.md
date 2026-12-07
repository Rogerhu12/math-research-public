# R1292. Both toric packets and one algebraic logarithm on all native quaternion spheres

For the three fixed curves $E_{-648},E_{-72},E_{-8}$, both the numerator and the reference have a test on the definite quaternion algebra ramified at $3$ and infinity. On each even sphere the native first angular moment is a multiple of the logarithm of one norm-one element of $\mathbf Q(\sqrt{-3})$. Its depth also admits the simultaneous good-Hecke comparison (B) below. Nonvanishing of the original second signed coefficient for infinitely many study primes remains open.

Full source proofs are in the [local toric packets](../notes/2026-12-07-the-two-toric-packets-and-the-first-wild-character-on-one-fixed-quaternion-lattice.md) and the [oriented sphere calculation](../notes/2026-12-07-the-oriented-algebraic-logarithm-on-every-even-quaternion-sphere.md).

## Both toric packets and the first wild character on one fixed quaternion lattice

Use $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$ and $\delta=\sqrt{-3}$. Let $E=E_{-648}$, $A=E_{-72}$, $B=E_{-8}$. For the original rank-two numerator use $\pi_A$ and its order-three anticyclotomic tame character $\eta$ of conductor $(9)$ in the orientation for which the Rankin factors are those of $E,B$. For the reference use $\pi_B$ and trivial tame character. Each also has a wild anticyclotomic character $\theta$ of exact order $p$ in the first layer, with local conductor $p^2$, for an inert $p>3$. Use weight-two unitary normalization for $\pi$; $L(1/2,\pi_K\otimes\eta\theta)$ denotes the classical central value at one. Fixed Betti periods can be absorbed into fixed constants.

### Which quaternion algebra and which tame test

The central characters are trivial. In the normalization of Cai–Shu–Tian §1C, the sign of the local quaternion algebra for an anticyclotomic torus character $\chi_v$ is
$$
 \epsilon(B_v)=\chi_v(-1)\eta_{K_v/\mathbf Q_v}(-1)
 \epsilon_{\mathbf Q_v}\!\left(\tfrac12,\pi_v\otimes
             \operatorname{AI}_{K_v}^{\mathbf Q_v}\chi_v\right).
$$
Here $\chi_v(-1)=1$. The displayed epsilon factor is the Rankin factor over $\mathbf Q_v$. With trace-compatible additive characters its induction constant relative to $\epsilon_{K_v}(1/2,\mathrm{BC}\,\pi_v\otimes\chi_v)$ is $\lambda(K_v/\mathbf Q_v)^2=\eta_{K_v/\mathbf Q_v}(-1)$. In particular this factor must be kept at $3$ and at infinity. The negative algebra sign denotes the division algebra. At infinity the holomorphic weight-two discrete series has no trivial character of the compact rotation torus, while its definite transfer has weight zero. Thus the algebra is ramified there. At $2$ the extension is unramified quadratic, $\eta_2$ is trivial (it is unramified and $\eta((2))=1$), and the conductor exponents of both rational curves are six. The corresponding sign is $\epsilon(\pi_2)^2(-1)^6=1$, since the central character is trivial. In fact the two curves become isomorphic already over $\mathbf Q_2$: the cube map on $\mathbf Z_2^\times$ is bijective, and the ratio of their coefficients is $1/9$. Thus any torus test at two for one of them transports to the other, with the common CM embedding. An anticyclotomic $p$-power character unramified there is trivial on the local torus.

All finite places outside $2,3,p$ use the spherical vector. At $p$ neither unramified principal series has a division-algebra transfer and the integral below directly gives a nonzero test. For the numerator the global sign is positive already at $\theta=1$ since the factors are those of $E,B$ with sign $+,+$. Consequently at this base level the unique finite division place is $3$. The wild character is unramified there and trivial on the local torus: a uniformizer $\delta$ squares into $\mathbf Q_3^\times$ and its unramified value has odd order. Thus the local packet at $3$ stays fixed.

For the reference one can check $3$ directly. The Weil parameter is $\mathrm{Ind}_{K_3}^{\mathbf Q_3}\psi_{B,3}$, where the CM conductor has exponent one. Its restriction to inertia has tame conductor and the character on $\mathcal O_{K_3}^\times$ is the nontrivial character of $\mathbf F_3^\times$. Since $\bar\delta=-\delta$, $\psi_{B,3}^c/\psi_{B,3}$ takes $-1$ on $\delta$. The induction is irreducible. Twisting by $\eta_{K_3/\mathbf Q_3}$ fixes this induced representation, so the normalized Tunnell sign is $\eta_{K_3/\mathbf Q_3}(-1)=-1$. Its Jacquet–Langlands transfer is the depth-zero division-algebra representation with two different residual-character lines for $\mathbf F_9^\times$, interchanged by any division uniformizer. Indeed the conductor-two, tame, irreducible Weil parameter is of depth zero and can also be induced from the unramified quadratic extension. In the depth-zero correspondence the transfer is induced from the index-two valuation subgroup with its regular residual character; $1+\mathfrak P_D$ acts trivially. The ramified torus $K_3^\times$ has unit image $\mathbf F_3^\times$, which acts centrally and trivially. The action of $\delta$ interchanges the two lines and has square one. Given a nonzero vector $v$ on one residual line, $v+\pi^D(\delta)v$ is therefore an explicit nonzero test for the trivial $K_3^\times$ character. This verification uses the reference representation and its own old character.

For both curves one may choose a fixed algebraic tame vector with all indicated local projections nonzero. On the definite double quotient the Hecke operators away from the fixed level are rational. The simultaneous eigenspace for the rational newform is defined over $\mathbf Q$; strong multiplicity one identifies the representation in it. At a sufficiently deep fixed principal level, average over the finite action of each compact local torus modulo its center against the desired character. Tunnell–Saito and smoothness ensure that some vector has nonzero projection. In the numerator the projector belongs to $K$, in the reference to $\mathbf Q$. Equivalently choose the tensor of the projected local test vectors, then choose an algebraic vector with nonzero projected functional. No tame factor depends on $p$ or $\theta$.

[File–Martin–Pitale, §1 on local dichotomy and the global toric formula](https://msp.org/ant/2017/11-2/ant-v11-n2-p01-p.pdf). [Explicit depth-zero division-algebra model](https://math.stanford.edu/~conrad/JLseminar/Notes/L20.pdf). [Yuan–Zhang–Zhang, §§1.4,2, Waldspurger formula](https://doi.org/10.1515/9781400845644).

### The wild test on the sphere of radius two

Put $T=K_p^\times/\mathbf Q_p^\times$ with total Haar mass one. Its orbit on vertices at distance two from the fixed maximal-order vertex is transitive, of cardinality $p(p+1)$; this is also the action of $\mathcal O_{K_p}^\times$ on the primitive lines of $(\mathbf Z/p^2)^2$. For a chosen vertex $w$, let $H_1,H_2$ fix its first edge and the vertex itself. In each representation use the translate of its own spherical unit vector to $w$. Its normalized matrix coefficient on an element of $T$ is the radial coefficient $\phi(d(w,tw))$. Since $a_p(A)=a_p(B)=0$ separately by CM, the actual adjacency recurrence gives $\phi(0)=1,\phi(1)=0,\phi(2)=-1/p$. The distances on $H_2,H_1\setminus H_2,T\setminus H_1$ are $0,2,4$. The exact conductor makes the integrals of $\theta$ on $H_1$ and on $T$ zero. Hence the full matrix-coefficient integral is
$$
               \frac{1-\phi(2)}{p(p+1)}=\frac1{p^2}.
$$
With spherical normalization the Euler ratio $L(1,\eta_K)L(1,\pi,\mathrm{Ad})/(\zeta_p(2)L(1/2,\pi_K\theta))$ is $(1+1/p)^{-2}$. Indeed the unramified Satake ratio is $-1$ and both twisted Rankin characters are ramified. Thus the normalized local factor is $(p+1)^{-2}$. The finite torus sum at this place before dividing by its local orbit size $p(p+1)$ therefore satisfies
$$
              |W_\pi(\theta)|^2=c_\pi p^2 L(1/2,\pi_K\eta\theta),       \tag{1}
$$
where $\eta=1$ for the reference. The nonzero positive constant contains all tame, archimedean, period and scalar normalizations. The tame torus coordinates can be taken in their local unit groups independent of $p$: remove ideal classes by $h_K=1$, leaving the fixed global unit group and denominators. An unramified anticyclotomic character is trivial at all these units. Formula (1) does not require either central value to be nonzero.

### A lattice sum and its divided polynomial

The algebra is $D=K+Kj$, $j^2=-1$, $ja=\bar a j$. The order $\mathcal R=\mathcal O_K+\mathcal O_K j$ has reduced discriminant 3 by the trace form; $-1$ is not a norm from $K_3$ since its unit residue is nonsquare. Thus $\mathcal R$ is maximal. The group $\mathcal R^\times$ consists of the twelve pairs with one entry zero and the other in $\mu_6$. The single principal class has mass $1/6$, exhausting the Eichler total mass $(3-1)/12$. Hence the order has class number one although the actual test has additional tame level. [Voight, Theorem 25.3.15](https://jvoight.github.io/quat-book.pdf).

Choose a Teichmüller unit $\lambda\in\mathcal O_{K_p}$ of norm $-1$. Identify the split algebra at $p$ with endomorphisms of $K_p$ by $j(v)=\lambda\bar v$. For the standard column-lattice convention each vertex in the sphere is the local image of the generator $\beta$ of a right ideal of norm $p^2$, determined up to right multiplication by $\mathcal R^\times$. Set $\alpha=\beta^\#=a+bj$ using the quaternion adjugate. Its kernel modulo $p^2$ is the image of $\beta$ by Smith form. Thus the sphere is indexed by all $a,b\in\mathcal O_K$ satisfying
$$
                    N a+N b=p^2,\qquad p\nmid ab,                      \tag{2}
$$
modulo left multiplication by the twelve units. If $p$ divides one of $a,b$ it divides both, and these are the backtracking points. For (2), the primitive line generated by $z$ satisfies $\bar z/z=-a/(\lambda b)\bmod p^2$. At the old places the value of the test is read at $\beta^{-1}=\alpha/p^2$, equal to the value at $\alpha$ since the center acts trivially. The exact old torus sum and these fixed tame-level evaluations give a function $c_\pi(a,b)$ of the two residues modulo a fixed modulus. Denominators and coefficients can be kept in a fixed lattice in $K$. The primitive sum has $12p(p+1)$ terms. With the convention $\widetilde\theta(\bar z/z)=\theta(z)$, the wild summand is $\widetilde\theta(-a/(\lambda b))$. Inverting this convention negates the first additive moment. Hilbert 90 on the anticyclotomic pro-$p$ quotient uses the factor two.

The first angular moment now has an integral expression without choosing discrete logarithms. On $h=-a/(\lambda b)$ the nontrivial additive functional is a nonzero scalar multiple of $(h^{p+1}-1)/p\bmod p$ in the trace-zero line. By the Teichmüller condition $\lambda^{p+1}=-1$. Consequently its $c_\pi$-weighted sum equals a fixed nonzero normalization modulo $p$ times
$$
 \frac1{12p}\sum_{Na+Nb=p^2} c_\pi(a,b)
           (a^{p+1}+b^{p+1})(Nb)^{p-2}.                               \tag{3}
$$
Indeed the parenthesis is divisible by $p$ termwise since $a^p\equiv\bar a$; for a primitive pair $1/b^{p+1}\equiv (Nb)^{p-2}$. The backtracking pairs may be assigned weight zero, or any fixed integral extension since they contribute zero after division by $p$. The overall scalar may depend on the choice of generator of the wild quotient, but is a unit. Equivalently (3) is the coefficient of $q^{p^2}$ in the sum over all $a,b$ with the same polynomial weight and the same fixed old function, divided by $12p$, reducing this one coefficient modulo $p$. One may subtract $(Na+Nb)(Nb)^{p-2}$ inside because the extracted index is exactly $p^2$. The resulting numerator is divisible by $p$ at every index. This gives a genuine divided theta expression with the original two angular readings. Their nonvanishing as $p$ varies, or nonvanishing of the full second coefficient at higher integral depths, still requires a horizontal computation.

## The oriented algebraic logarithm on every even quaternion sphere

Put $K=\mathbf Q(\sqrt{-3})$, let $p>3$ be inert, and take $A:y^2=x^3-72$ with its old cubic torus test $\eta$. Use the fixed algebra $D=K+Kj$, $j^2=-1$, $ja=\bar a j$, the maximal order $\mathcal O_K+\mathcal O_Kj$, and the fixed tame-level function $c_A$ constructed in the [two-packet calculation](../notes/2026-12-07-the-two-toric-packets-and-the-first-wild-character-on-one-fixed-quaternion-lattice.md). Enlarge the finite exceptional set so the old test has coefficients integral in $\mathcal O_{K,p}$. Its old toric period at the center is zero: the squared period is proportional to the product of the central values for $y^2=x^3-648$ and $y^2=x^3-8$, the first of which is zero. Summing over any complete sphere still gives zero by the spherical Hecke action.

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

### The logarithm is the actual vertex coordinate

Let $\lambda$ be a Teichmüller unit in $\mathcal O_{K_p}$ of norm $-1$. On the local lattice let $j(z)=\lambda\bar z$. A generator $z$ of the primitive kernel line of $a+bj$ modulo $p^m$ satisfies $\bar z/z\equiv H=-a/(\lambda b)\pmod{p^m}$. Every vertex at radius $m$ arises once modulo the twelve left units, by the norm-ideal argument used for $m=2$. The pro-$p$ exponent $i$ of the line relative to $\gamma$ is determined by
$$
 i\log_p(\gamma/\bar\gamma)\equiv\log_p(z/\bar z)
       \equiv-\tfrac12\log_p(H/\bar H)\pmod{p^m}.
$$
The factor $\bar\lambda/\lambda$ is Teichmüller, so $i\equiv J_p(a,b)\pmod{p^{m-1}}$. This records both sides of Hilbert 90, the kernel rather than the cokernel of the marked adjugate matrix, and the induced minus sign. It proves that $S_m$ is the exact algebraic-logarithmic lift of the first angular moment of the entire torus sum in $\mathcal O[\Gamma/\Gamma^{p^{m-1}}]$. Changing the base vertex of the torus parametrization adds a constant to the exponents. Its contribution vanishes by the old toric mass equality; inversion changes the overall sign.

### Division on successive even shells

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

### One rational-valued universal series of divisors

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

### The original moment is one algebraic logarithm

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

### Simultaneous Hecke compatibility for several study primes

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
