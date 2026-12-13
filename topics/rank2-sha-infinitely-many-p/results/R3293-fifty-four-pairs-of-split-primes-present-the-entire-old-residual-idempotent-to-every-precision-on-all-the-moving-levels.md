# R3293 — Fifty-four pairs of split primes present the entire old residual idempotent to every precision on all the moving levels

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-fifty-four-pairs-of-split-primes-present-the-entire-old-residual-idempotent-to-every-precision-on-all-the-moving-levels.md)。以下保留全部证明正文。

# Fifty-four pairs of split primes present the entire old residual idempotent to every precision on all the moving levels

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300=3\cdot90^2$. Fix a sufficiently large split study prime $p$. Take **any finite list** of levels $ND$ with $D$ squarefree prime to $Np$. Write $e_E$ for the entire integral idempotent for the residual system of $E$ away from the bad primes. For every $b\ge1$ and every positive integer $A$ there exist $54$ pairs of distinct good primes $u_h,v_h$, all distinct, split in $K$, as large as desired, with
$$
 u_h\equiv v_h\bmod A,\qquad u_h\equiv v_h\equiv1\bmod p^b,\qquad
 a_{u_h}(E)\equiv 2,\quad a_{v_h}(E)\equiv-1\bmod p^b,
$$
such that in the actual integral good Hecke algebras of weight two, trivial character, simultaneously on the listed levels,
$$
           \sum_{h=1}^{54}(T_{u_h}-T_{v_h})\equiv162 e_E\bmod p^b.
                                                                  \tag{1}
$$
The algebra may include Eisenstein series. In particular (1) holds on arbitrary stable integral lattices, and accesses the entire residual block in the presence of nilpotents or congruence indices of unbounded size. The number of terms, coefficients and denominator in (1) are absolute. Only the primes need change. Each can independently be taken in a positive-density Chebotarev set.

For the [four inert level and principal norm theta](../notes/2026-12-13-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md) use $D=\prod_{q\in Q}q$, $d_S=\prod_{q\in S}q$, and
$$
 r_S(n)=\#\{(x,y)\in\mathcal O_K^2:
           d_SN_K(x)+(8100D/d_S)N_K(y)=n\}.
$$
With the notation of that theorem, for all sixteen signs **using the same primes** one gets
$$
       5184 c_\epsilon\equiv
       \sum_{\substack{S\subseteq Q\\ |S|\ {\rm even}}}\epsilon_S
       \sum_{h=1}^{54}\big(r_S(u_h)-r_S(v_h)\big)\pmod{p^b}.             \tag{2}
$$
In particular a unit on the right for a two-positive sign proves the vanishing of the original $\Sha(E/\mathbf Q)[p]$. These are prime arguments of eight fixed binary norm convolutions for the given level. No matrix powering or multiplicative combinations of the auxiliary primes enter the expression.

## Residual representations to be separated

Consider the finite list of characteristic-zero systems in these algebras with a place over $p$, using a common sufficiently large coefficient field locally. For the cuspidal systems take the associated $p$-adic representations, and for the Eisenstein systems the sums of characters giving their good traces. Work first with their residual semisimplifications.

The reducible representations kill commutators. The irreducible ones with projective order divisible by $p$ have projective group of type $\mathrm{PSL}_2$ or $\mathrm{PGL}_2$ by Dickson, with commutator image a nonabelian simple group, as in the [one-prime separation proof](../notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md). Every remaining irreducible representation is dihedral. Indeed the good-prime inertia description for weight two gives projective inertia containing an element of order $p-1$ or $p+1$, excluding the exceptional groups. Here we use the Deligne and Fontaine theorems as in B. Edixhoven, [The weight in Serre's conjectures on modular forms](https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/weight.html), Invent. Math. 109 (1992), §2: the two tame characters are $1,\bar\chi_{\rm cyc}$ or the two conjugate fundamental characters of niveau two. For a dihedral representation inertia at $p$ lies in the rotation group since its image is cyclic of order prime to $p$ with projective order greater than two. Here wild inertia is trivial, since the projective group and the scalars have order prime to $p$. At each prime of $D$ inertia is trivial or unipotent before semisimplifying the reduction, hence trivial in this dihedral case. Thus the inducing quadratic field is unramified outside $30$.

If the inducing field is $K$, write the two residual characters on $G_K$ as $\bar\psi\nu,\bar\psi^c\nu^{-1}$, where $\bar\psi$ is one of the two characters of $E[p]$ there. Indeed $p$ is split, so the local representation is a sum of characters and has the first inertia type above. Choose the inducing character matching $\bar\psi$ at one prime over $p$. The determinant and conjugacy then give matching inertia also at the other. Thus $\nu$ is unramified above $p$ and $\nu^c=\nu^{-1}$. The conductor away from $p$ of the inducing character divides $90\mathcal O_K$: the Artin conductor of the induction is $3$ times its norm, and divides $N$ by the preceding description at $D$ and the conductor bound under reduction. Explicitly, wild fixed dimensions are preserved for primes away from $p$ because finite wild image has order prime to $p$, and tame conductor cannot increase upon reduction or semisimplification. Both $2,5$ are inert and $3$ ramifies, so the separate exponent bounds are $1,1,4$ at the primes over $2,5,3$. The same bound holds for $\bar\psi$. Finally $\nu$ is trivial on the rational ideles: the determinant of an induction is the quadratic character times the inducing character restricted to rational ideles, by transfer. Comparing with $E$ gives the assertion.

Consequently every such $\nu$ is a character of the **fixed** group
$$
  H=\operatorname{Pic}(\mathbf Z+90\mathcal O_K)
    =(\mathcal O_K/90)^\times/
          ((\mathbf Z/90)^\times\mathcal O_K^\times),\qquad
  |H|=\frac{90}3(1+1/2)(1+1/5)=54 .
$$
This follows also directly from the idele class description and class number one. The trivial character gives precisely the original system. Interchanging the inducing lines cannot identify any other such character with the original, by their different inertia at the selected prime over $p$.

## A commutator acting only on the required dihedral family

There is an element $\sigma\in G_{\mathbf Q}'$ acting trivially on every residual system except possibly the dihedral systems induced from $K$, fixing the ring class field for $H$, and acting on $E[p]$ as $\operatorname{diag}(\zeta,\zeta^{-1})$ for a primitive cube root in $\mathbf F_p$. Start with the commutator of an inertia element at $p$ and complex conjugation. The two different ordinary characters give the prescribed primitive cubic ratio. The ring class field is fixed since it is unramified at $p$. For each other inducing quadratic field $F$ replace the current commutator element $s$ by $[s,g_F]$ with
$$
                       g_F\in G_F,\qquad g_F|_K\ne1 .
$$
Then $s$ and $g_F$ commute on the $F$ system, and on $E[p]$ the operation squares the primitive ratio. Such $g_F$ exists since the two quadratic fields differ. The previously killed systems stay trivial and the ring class field stays fixed by normality.

Finally remove the residual large images. On the product of their projective groups the image of the commutator subgroup is perfect by the simple diagonal argument in the one-prime proof. A sufficiently late derived subgroup still maps onto this image and acts trivially on the finitely many solvable residual systems and on the ring class field. Multiply $s$ by an element of this subgroup to get scalar signs in all the large images (the determinants are one), then square. This gives $\sigma$ as claimed, since squaring preserves order three. The construction applies also when the large-image list is empty.

For each $h\in H$ choose $\gamma_h\in G_K$ giving $h$ under reciprocity and acting trivially on $E[p]$. Indeed inertia at the two primes over $p$ fixes the ring class field and supplies both diagonal factors independently. In every system outside the $K$ family the two elements
$$
                        \gamma_h,\quad \sigma\gamma_h                 \tag{3}
$$
have identical residual eigenvalue multisets. In the $K$ family these multisets are respectively
$$
       \{\nu(h),\nu(h)^{-1}\},\qquad
       \{\zeta\nu(h),\zeta^{-1}\nu(h)^{-1}\}.                           \tag{4}
$$
The same root $\zeta$ works throughout after orienting by the original inertia.

## Lifting the identity to the full integral algebra

For a finite collection of invertible integral matrices over local coefficient fields above $p$, there are arbitrarily large powers $m=p^j$ for which the trace of each $m$-th power agrees to any desired precision with the sum of the Teichmüller lifts of its residual eigenvalues. To see this, split all characteristic polynomials in one finite local extension and take $j$ a sufficiently large multiple of its residue degree. Then raising to $p^j$ fixes the Teichmüller factors and contracts every principal unit to one. Trace sees the eigenvalue multiset even for a nondiagonalizable matrix.

Apply this observation simultaneously to the matrices at (3) in every characteristic-zero system. In the sum of trace differences at these powered elements the first group of systems cancels to arbitrary precision. In (4), summing the lifted characters over $H$ gives zero for every nontrivial $\nu$ and $54(2-(-1))=162$ for the trivial one. This step uses multiplicativity of the Teichmüller lift; it does not lift an additive trace identity termwise.

To pass from scalar congruences to the algebra let $\mathbb T$ be the image of the integral good Hecke algebra in the simultaneous product of its characteristic-zero coefficient rings. The embedding is faithful since good operators are simultaneously semisimple in characteristic zero (including on old multiplicity spaces and the Eisenstein span). Inside its rational span $\mathbb T$ has finite index in the intersection with the product lattice. Choose the scalar precision to be $b$ plus the $p$-exponent of that index, increasing it if necessary. Include the old curve in the choice of powers. The powered pair still has equal image in every abelian quotient since $\sigma$ is a commutator element. Its determinants are one to the required $p$-adic precision by the same powering argument. Chebotarev applied to all the finite representations at this precision, $K$ and the cyclotomic field for $A$, realizes each member by independent primes $u_h,v_h$ with the indicated properties. The scalar congruences give (1) in $\mathbb T$ by the chosen index bound. This also shows why the argument is insensitive to growing congruence modules.

Apply (1) to $H_\epsilon$ of the principal norm theorem and take the first Fourier coefficient. At a good prime this extracts the coefficient of that prime. Odd subsets have zero contribution at split primes by reduction of the norm equation modulo three. Since $32\cdot162=5184$, this proves (2), including all powers of $p$. The remaining question is to force a nonzero signed difference in (2) modulo $p$ at an unbounded set of study primes. The prime sets here depend on the level and the precision.
