# Density of moving odd shifted prime supports in every fixed noncubic class

Fix $a\in\mathbf Q^\times/\mathbf Q^{\times3}$, $a\ne1$, and choose its positive cube-free integer representative. Fix any finite set $S$ of rational primes containing all divisors of $6a$, and an integer $n\ge1$. For $J\in a\mathbf Q^{\times3}$ define

$$
             V_S(J)=\{q\notin S:v_q(J-1728)>0\text{ is odd}\}.

$$
Call an unordered $n$-element set $V$ exceptional if there exist a non-CM elliptic curve $E/\mathbf Q$ and a prime $p>37$ with $j(E)\in a\mathbf Q^{\times3}$, $V_S(j(E))=V$, and $\bar\rho_{E,p}$ nonsurjective.

**Theorem.** The proportion of exceptional $V$ among all $n$-element sets of primes outside $S$ with $\max V\le X$ tends to zero as $X\to\infty$. Thus the complementary assertion holds simultaneously for every curve, denominator, rotation field and prime on each nonexceptional support. The same density-zero conclusion holds within any subcollection of positive lower proportion. In particular one may fix arbitrarily many shifted primes beforehand in $S$, leave their actual behavior unrestricted, and vary a single additional prime. For every fixed $a,S$, a positive density of rational primes $q$ occur as the *exact* set $V_S(J)=\{q\}$ for infinitely many non-CM rational $J$ of class $a$.

Write $F=\mathbf Q(b)$ with $b=\sqrt[3]a>0$. There is a finite constant $B=B(a,S)$ such that for any number $m$ of suitable fixed auxiliary primes the upper proportion of the exceptional sets is at most

$$
                             B\,2^n(3/4)^m.                                      \tag{1}

$$
The proof takes the limit in $X$ for each fixed $m$ first. The density is on supports; no height weighting of their rational $j$-invariants is used.

## The true four lines and the finite list of squareclasses

For $J=at^3$, let $s=bt$, and take $d$ to represent the signed rational squareclass of $J-1728$. The squareclass $w=d(s-12)\in F^\times/F^{\times2}$ is the class of the squared block sum for the real pairing of the four three-division lines. Explicitly, on $y^2=x^3+Ax+B_0$ these four roots are those of $Z^4+2AZ^2+4B_0Z-A^2/3$. Their three opposite pair-sums have squares $T$ satisfying $(T+4A/3)^3=-\Delta/27$. Since $s=c_4/\sqrt[3]\Delta$ and $[d]=[\Delta]$, the real square $T=\sqrt[3]\Delta(s-12)/36$ has precisely the asserted squareclass. Its norm representative satisfies $Nw=d^3(J-1728)>0$ and is a square. The splitting field of the three partitions is the normal closure of $F$, and over it adjoining the square roots of the three conjugate $T$'s recovers the four individual roots by addition and division by two. This is the same block calculation as in [the two four-cycle tests](R2119-two-four-cycle-tests-for-moving-odd-valuations-of-the-original-j-minus-1728.md).

Away from $S$, $X^3-a$ defines an étale maximal order. If $v_q(t)<0$, all valuations of $s-12$ equal $v_q(t)$, and $v_q(d)\equiv3v_q(t)\bmod2$, so $w$ has even valuations. If $v_q(t)>0$, $w$ is a unit. If $t$ is a unit and $J\equiv1728\bmod q$, the distinct roots of $X^3-J$ include 12. The condition $s\equiv12$ singles out one degree-one prime $\mathfrak p_q$ above $q$. There $v(s-12)=v_q(J-1728)$, and it is zero at the other primes above $q$. Thus if $q\notin V_S(J)$ all valuations of $w$ above it are even. If $q\in V_S(J)$, the valuations are odd exactly at the factors other than $\mathfrak p_q$. This statement includes splitting type $(1,1,1)$; the actual $t$ supplies the marking in that case.

Choose an integral representative $\mathfrak a_c$ for each narrow ideal class $c$ of $F$, once and for all. Let $S'$ be the primes of $F$ over $S$ and those dividing some $\mathfrak a_c$. The group

$$
 H=\{\beta\in F^\times/F^{\times2}: v(\beta)\equiv0\bmod2\text{ outside }S'\}

$$
is finite, by the $S'$-unit theorem and finiteness of $\mathrm{Cl}(\mathcal O_{F,S'})[2]$. Set $B=|H|$. In densities one may omit tuples meeting any fixed finite set, since $n\ge1$ is fixed. For a true tuple $q_1,\ldots,q_n$, mark the actual $\mathfrak p_j=\mathfrak p_{q_j}$; let $c_j$ be its narrow class. Choose any positive generator

$$
                  (\pi_j)=\mathfrak p_j\mathfrak a_{c_j}^{-1}.

$$
Then $N\pi_j=q_j/N\mathfrak a_{c_j}$. The preceding parity calculation gives a single global class $\beta\in H$ with

$$
                         [w]=[\beta\prod_{j=1}^n q_j/\pi_j].                     \tag{2}

$$
If a generator changes, the product changes by a positive unit and the same finite group $H$ absorbs it.

## The probe primes and the obstruction for an original $E$

Choose $m$ distinct rational primes $r_i\equiv-1\bmod 24\prod_{\ell\in S,\ \ell\ge5}\ell$, omitting the finitely many divisors of the norms of the representatives $\mathfrak a_c$, and of numerators and denominators of chosen representatives for $H$. Dirichlet's theorem supplies these primes with no upper constraint as $m$ grows. Each $r_i$ factors $(1,2)$ in $F$, since $r_i\equiv2\bmod3$ and $r_i\nmid3a$. Write $\mathfrak r_i,\mathfrak s_i$ for its factors of degrees one and two. All rational primes in $S$ are quadratic residues at $r_i$, by quadratic reciprocity and the supplementary laws at 2 and 3; $-1$ is a nonresidue.

Suppose $p>37$ is exceptional on this curve. By [R1](R1-exact-remaining-image.md), [R5](R5-quadratic-self-twist-and-inertness.md) and [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), its nonsplit rotation field is imaginary, unramified at $p$, and away from $2,3,p$ can ramify only at positive odd valuations of $J-1728$. Consequently

$$
                   K=\mathbf Q\left(\sqrt{-u\prod_{j\in I}q_j}\right)

$$
for some subset $I\subseteq\{1,\ldots,n\}$ and a positive squarefree $u$ supported in $S$. At $r_i$ outside the tuple, $K$ is inert precisely when $\prod_{j\in I}(q_j/r_i)=+1$.

At such $r_i$, the partition field is unramified, and the four-line field is unramified by (2) and its conjugates. Frobenius on the three partitions is a transposition. It exchanges the blocks of the fixed partition if and only if $w$ is a nonsquare at $\mathfrak r_i$, in which case it is a four-cycle on the original four lines and has nonzero trace modulo 3. At potential multiplicative reduction the trace would be $\pm(1+r_i)=0\bmod3$, which excludes that case. At potentially good reduction projective unramifiedness leaves only scalar finite inertia: the level-three principal congruence kernel is torsion-free, also after adjoining the central sign. A local quadratic twist has good reduction, with an integer trace $a_i$ satisfying $0<|a_i|\le2\sqrt{r_i}$. If $p\ne r_i$ and $K$ is inert, that trace is zero modulo $p$ because the outer coset has zero trace. If $p=r_i$, good ordinary reduction is incompatible with the nonsplit normalizer by the split projective inertia of order $p-1$; supersingular reduction gives $p\mid a_i$. Thus for $p>2\sqrt{\max r_i}$ it is impossible for even one probe to satisfy both the inertness test and the nonsquare block test.

## Counting the possible markings and generators

Use ordered tuples first; removing repeated rational primes and any fixed finite set changes their asymptotic proportion by zero. Count ordered tuples of degree-one prime ideals $\mathfrak p_j$ of $F$ of norms at most $X$. Every exceptional ordered rational tuple has at least one lift to such a marked tuple. Counting **all** ideal tuples provides an upper bound without choosing one marking arbitrarily or assuming uniqueness for split $q$. By the prime ideal theorem the number of degree-one prime ideals of norm at most $X$ is asymptotic to $\mathrm{Li}(X)$, as is the number of rational primes at most $X$; ideals of higher residue degree contribute $O_F(\sqrt X)$. Distinctness exclusions affect lower order terms because at most three marked primes lie over a given rational prime.

Condition on any list of narrow classes $c_j$. Write $\mathfrak m=\prod_i r_i\mathcal O_F$, $G_{\mathfrak m}=(\mathcal O_F/\mathfrak m)^\times$, and $U^+$ for the positive units. In each narrow class, the residues of the positive generator of $\mathfrak p_j/\mathfrak a_{c_j}$ are equidistributed in $G_{\mathfrak m}/\operatorname{im}U^+$. Indeed the exact sequence of narrow ray classes identifies this quotient with the kernel of forgetting the finite modulus. Every ray class contains the same asymptotic number of prime ideals by the prime ideal theorem in ray classes, or Chebotarev for the narrow ray class field; the degree-one restriction discards only lower order terms. For ordered tuples these distributions are independent in the fixed finite quotient by direct counting in boxes. See [Milne, Class Field Theory, Chapter V, Theorem 3.23](https://www.jmilne.org/math/CourseNotes/CFTc.pdf).

The necessary event that **there is some** $\beta\in H$ and some $I$ for which all probes fail is invariant under separate multiplication of the generators by positive units. These have rational norm one, and the change of (2) is absorbed by $\beta$. Its proportion in the quotient is therefore its proportion for uniformly distributed independent lifts to $G_{\mathfrak m}$. This permits counting with independent variables before making the finite union over $(\beta,I)$.

For a uniform lift at $r_i$, let $x_{ij}$ be the quadratic sign of $\pi_j$ at $\mathfrak r_i$ and let $y_{ij}$ be the quadratic sign in $\mathbf F_{r_i}$ of the finite-field norm of $\pi_j\bmod\mathfrak s_i$. For each pair $(i,j)$ these are two independent fair signs, since

$$
             (\mathcal O_F/r_i)^\times=\mathbf F_{r_i}^\times
                                      \times\mathbf F_{r_i^2}^\times

$$
and the second factor has surjective norm. They are mutually independent across pairs by CRT and tuple independence. With $e_{ij}=(N\mathfrak a_{c_j}/r_i)$, the two signs supplied by the $j$-th prime are exactly

$$
 \left(\frac{q_j}{r_i}\right)=e_{ij}x_{ij}y_{ij},\qquad
 \left(\frac{q_j/\pi_j}{\mathfrak r_i}\right)=e_{ij}y_{ij}.                   \tag{3}

$$
For fixed $(\beta,I)$, the block sign in (2) is a fixed sign times the product of all $y_{ij}$. It is fair because $n\ge1$. If $I\ne\varnothing$, the inertness sign uses at least one $x_{ij}$ independent of that block sign. The probability of detecting this pair of tests at $r_i$ is exactly $1/4$. For $I=\varnothing$ inertness is automatic and the probability is $1/2$. The probability of no detection over all $m$ probes is thus at most $(3/4)^m$. The finite union over $|H|\,2^n$ possible pairs and averaging over the original narrow classes give (1) for $p>2\sqrt{\max r_i}$. Division by $n!$ for unordered tuples changes neither proportion.

For each of the finitely many $37<p\le2\sqrt{\max r_i}$, the modular curve $X_{\rm ns}^+(p)$ has genus greater than one. Indeed its congruence index is $p(p-1)/2$, so [Abramovich, Theorem 0.1](https://arxiv.org/pdf/alg-geom/9609012) gives complex gonality at least $7p(p-1)/1600>2$. A smooth projective curve of genus zero or one has complex gonality at most two. [Faltings's finiteness theorem](https://doi.org/10.1007/BF01388432) therefore gives only finitely many rational points, hence finitely many rational $J$ and finitely many $V_S(J)$. Arbitrary twists do not change a support. This adds zero to the upper limiting proportion at the fixed window. Thus (1) holds for the **existence of any** exceptional prime $p>37$. Taking $m\to\infty$ proves the theorem.

## Actual singleton supports on every fixed cubic class

We verify that for $n=1$ the family of realized supports itself has positive proportion. Write $\ell$ for the rational linear functional on $F$ taking the coefficient of $b^2$ in the basis $1,b,b^2$, so $\ell(y)=\mathrm{Tr}(y/(3b^2))$. Select positive generators $\pi$ of degree-one principal primes satisfying $\pi\equiv-1\bmod M\mathcal O_F$, where $M$ is a sufficiently high power of $6\prod_{v\in S}v$. This fixed narrow ray class has positive density among prime ideals, and the norms $q=N\pi\equiv-1\bmod M$ are $2\bmod3$, so have just one degree-one prime above them. In particular the rational norms form a set of positive prime density. For $W=q/\pi$, $NW=q^2$, $W$ is positive at the real place, and $W$ is a local square everywhere above $S$. The only prime ideal factors of $W$ are those in the complementary degree-two prime over $q$.

The smooth conic $\ell(Wx^2)=0$ in $\mathbf P(F)$ has a rational point. Indeed at $S$ and infinity it is equivalent to $\ell(x^2)=0$, with point $x=1$. At finite places outside $S\cup\{q\}$ the integral trace form is unimodular, because $1,b,b^2$ is an étale basis and $1/(3b^2)$ and $W$ are units. A nondegenerate ternary quadratic form over the odd residue field has a nonzero isotropic vector, which lifts by smoothness. The only remaining potential obstruction is $q$; Hilbert reciprocity for the quaternion algebra of the conic removes a sole obstructed place. Hasse–Minkowski now gives a rational point. For these conic facts see [Milne, Class Field Theory, Chapter VIII, §3](https://www.jmilne.org/math/CourseNotes/CFTc.pdf).

Consequently there are infinitely many rational points on this $\mathbf P^1$. Writing $Wx^2=u+vb$, with $uv\ne0$, set $t=-12v/u,\ D=-u/12$. Then $Wx^2=D(tb-12)$; taking norms shows that for $J=at^3\ne1728$ one has $[D]=[J-1728]$. The parity computation in the first section now gives $V_S(J)=\{q\}$ exactly. The function $t$ is nonconstant: over $\overline{\mathbf Q}$ the map $x\mapsto Wx^2$ is the finite coordinatewise squaring map on $\mathbf P^2$ followed by a diagonal automorphism, restricted to the conic over the line spanned by $1,b$. Deleting $J=0,1728$ and the finitely many rational CM invariants leaves infinitely many non-CM values. Together with the theorem, density one among these realized primes excludes every exceptional $p>37$ throughout each corresponding family of curves.

The constant and the counting limit keep the cubic class and $n$ fixed. Isolated exceptional supports, varying cubic class, the rational-cube branch, and the unrestricted pointwise uniformity problem remain open.