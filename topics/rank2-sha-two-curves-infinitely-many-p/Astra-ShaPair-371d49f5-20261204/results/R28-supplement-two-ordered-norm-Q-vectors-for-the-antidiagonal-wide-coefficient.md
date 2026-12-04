# R28 supplement — Two ordered norm-$Q$ sums for the actual wide coefficient

**Status: proved, intermediate result.** This retains both endpoint characters and the entire prescribed finite test. It determines the zeroth coefficients and the stated symmetric part of the first coefficient, without proving the original fourth coefficient nonzero.

Fix a study prime $p>3$ on the R28 ordinary branch. Use the antidiagonal, the actual outside tests, and a nontrivial character $\epsilon$ on the $p$-part of the ratio at the split auxiliary $Q$. Fix a coefficient precision, an old Fourier index $n$, and one of the finitely many surviving positive binary norm components in the antidiagonal trace. The discriminant screening applies after the narrow and wide pieces of that component have been added. The fixed old theta projection and the sum over the actual old tests are retained. We give a formula for that component of the wide term. All finite tables below may depend on the precision, $p,n$, the test and, in positive weight, the fixed weight. They are independent of how large $Q$ becomes in its fixed congruence class. The two vectors of norm-$Q$ elements which are evaluated in those tables still depend on $Q$.

## The coefficient away from $Q$

The wide term before the fixed old projection is the sum at $A'+B'=nQ^2$ with $Q\nmid A'B'$. Keep its outside translations by $a(Q^{-2})$, its factor $Q^{2-k}$ and its Rankin–Cohen polynomial or equivalent ordinary unit-mass multiplier. As in the antidiagonal trace, only the complete contributions of discriminant $3$ can survive the positive dominant projection. We treat such a complete binary component separately. The definite norm algebra $B$ is isomorphic to $(-1,-3)$, contains $I=\mathbf Q(i)$, and has a maximal order $\mathscr O$ of right and left ideal class number one. There is an elementary choice of order. With $i^2=-1,\ j^2=-3,\ ij=-ji$, put $\omega=(-1+j)/2$ and $\mathscr O=\mathbf Z[\omega]\oplus\mathbf Z[\omega]i$. Multiplication is integral since $iz=\bar z i$ on $\mathbf Q(j)$, and $\operatorname{nrd}(a+bi)=N(a)+N(b)$ there. On $(1,\omega,i,\omega i)$ the reduced-trace-of-product Gram matrix has diagonal blocks $\bigl(\begin{smallmatrix}2&-1\\-1&-1\end{smallmatrix}\bigr)$ and $\bigl(\begin{smallmatrix}-2&1\\1&-2\end{smallmatrix}\bigr)$; the cross blocks vanish. Its determinant is $-9$, so the reduced discriminant is $3$, equal to that of $B$, and the order is maximal. The covering radius squared of the unit Eisenstein lattice in the complex plane is $1/3$ (tile by unit equilateral triangles). Rounding the two coordinates independently gives reduced-norm error at most $2/3<1$. Right and left division with remainder by any nonzero element follows by rounding the corresponding quotient. Taking an element of smallest positive norm in each integral ideal proves that every right and every left ideal is principal. Norm-one elements have one coordinate zero and the other an Eisenstein unit, hence $w=12$. In particular $\mathbf Z[i]\subset\mathscr O$. We may fix an identification carrying the given Gaussian torus to $I$ by conjugation. The two binary coordinates then have the form $\alpha+\beta j$, after a fixed scaling on the second axis, with $jz=\bar z j$. Retain the old finite factors from these changes of variables.

Choose an integer $D$ clearing the support lattice and the norm scale, so the quaternion corresponding to a summand can be written $X\in\mathscr O$ with $\operatorname{nrd} X=NQ^2$, for a fixed positive integer $N$. Conditions defining the original sublattice are included in its weight. Here and below $Q$ is coprime to all these fixed divisors. In a splitting $B\otimes I\simeq M_2(I)$ diagonalizing $I^\times$, the two diagonal entries of $X$ are fixed multiples of $\alpha,\bar\alpha$, and the off-diagonal entries are fixed multiples of $\beta,\bar\beta$. Choose the place of $I$ over $Q$ as in the original torus isomorphism; all these multiples are $Q$-units for sufficiently large $Q$. Thus $Q\nmid A'B'$ means that every entry of the reduction of $X$ is nonzero. In particular $X\bmod Q$ has rank one.

At this precision each remaining weight away from the horizontal character has the form $F(X\bmod L\mathscr O)$ for a fixed integer $L$, up to the common factor just retained. Here are the details of this finite reduction.

* In the binary theta realization, the weight-two Gaussian character has infinity harmonic a fixed degree-one polynomial in $\alpha$ or its conjugate. The other harmonic is constant. Fixed adelic lattice cosets and components may be listed separately. For a fixed integral binary test one can also see this from the ray theta series: the Gaussian character on a principal ideal is its generator or conjugate times a fixed residue character; its chosen conductor coprimality is included in the residue test. Fixed translates act on Schwartz functions by the Weil representation, taking compact locally constant tests to compact locally constant tests. The integral on each of the two compact Gaussian idele class tori can be split using fixed away-$Q$ open stabilizers. Since $I$ has class number one, a principal generator carries the variable ideal label. Its horizontal character is the indicated ratio of its two components at $Q$, times the horizontal value of a fixed component representative. The latter values, including old changes of gauge, are retained as coefficients outside the sum. Equivalently, after tracing the finite linear combination of fixed binary Schwartz models, keep the old component labels as a separate finite index. No old valuation of a varying $\beta$ is discarded: its principal ideal is evaluated before its variable horizontal factor is transferred to $\beta/\bar\beta$ at $Q$ by the character's triviality on $I^\times$. A fixed unramified old test translation at $Q^{-2}$ is constant on a fixed congruence class of $Q$ modulo an integer depending on the test.
* For a fixed positive weight, the archimedean coefficient multiplier is a polynomial in $A',B'$ divided by a fixed integer in the classical holomorphic realization. The finite loss from this division can be included in the working precision. For the ordinary product one simply uses $(B')^{m-1}$. At the center, $B'\mapsto (B')^{-1}$ on $p$-unit indices, extended by zero elsewhere, is locally constant modulo any fixed $p$-power: test whether $B'$ is a unit and invert it in the finite residue ring. The linear harmonic and $A',B'$ are polynomials in the coordinates of $X$ with fixed denominators. Increasing the power of $p$ in $L$ absorbs all fixed scale denominators. Away from $p$, compact locally constant functions on a compact support lattice factor through a finite lattice quotient. These facts construct the table $F$ on all of $\mathscr O/L\mathscr O$, with zero off the required support as needed. Values assigned on Frobenius-excluded $Q$-singular inputs will cancel below.
* The projection to the fixed dominant eigenspace is linear. For fixed positive weight and chosen precision it can be computed from finitely many old-level coefficients, with a fixed denominator: restriction of the $q$-expansion map to its finite-dimensional classical space is injective, hence a finite set of coordinates suffices. The antidiagonal trace goes to the full old level before this projection. The uniform-normalization supplement gives its ordinary comparison near the center and the bounded loss of the primitive old factor. Equivalently one may choose a sufficiently high positive weight for the required central precision and then use the finite old-level coordinates there. Choose $Q$ larger than the resulting finite list of Fourier indices. This step asserts neither an a priori $p$-independent modulus $L$ nor a common bound on these indices through all precisions. Fixed outside scalar coefficients or known finite-precision functions of old horizontal labels may be kept outside each expression below.

On rank-one matrices write $X=cxy^t$ over $\mathbf F_Q$, with column image $x$ and row $y^t$. Set $s(z)=z_1/z_2$ for either projective coordinate, with weights extended by zero when either entry is zero. The variable factor in the antidiagonal trace is $\epsilon(s(x))\epsilon(s(y))^{-1}$ up to the same fixed component scalar. If the original ordering is reversed replace $\epsilon$ by $\epsilon^{-1}$ throughout. Denote by $W_F$ the resulting sum before its outside multiplier. All factors that do not depend on $X$ need to be restored on the original summand.

## Ordered multiplication and its diagonal correction

Write $Y_j=\{u\in\mathscr O:\operatorname{nrd}u=j\}$, $U=\mathscr O^\times$, $w=|U|$, and $G_L=(\mathscr O/L\mathscr O)^\times$. Conjugation $\bar u$ now denotes the quaternionic standard involution. For $a\in Y_N$ define the vector on this fixed finite group by

$$
 S_{a,Q}(g)=
 \sum_{\substack{u\in Y_Q\\u\bmod L=g}}
 \epsilon\bigl(s(a\operatorname{im}_Q(u))\bigr).
 \tag{1}
$$

Use the identical definition with $a=1$ irrespective of $N$. Elements of $Y_Q$ are units mod $L$. Vectors at slopes zero or infinity contribute zero. Then

$$
\begin{aligned}
 W_F={1\over w^2}\sum_{a\in Y_N}\sum_{g,h\in G_L}
 &S_{a,Q}(g)\,S_{1,Q}(h)\,F(a\,g\,Qh^{-1})\\
 -{1\over w}\sum_{a\in Y_N}\sum_{e\in U}
 &F(aQe)
   \sum_{x\in\mathbf P^1(\mathbf F_Q)}
       \epsilon\bigl(s(ax)\bigr)\epsilon\bigl(s(e^{-1}x)\bigr).
 \tag{2}
\end{aligned}
$$

In the second line enforce the original exclusions separately for the two factors even if the resulting rational function simplifies. The order of the factors in $G_L$ is part of (2). No cyclic trace or full-flag averaging is involved.

To prove (2), factor a primitive $X\in Y_{NQ^2}$ as $a u v$ with $a\in Y_N$ and $u,v\in Y_Q$. The row line of $X\bmod Q$ determines a unique maximal left ideal over $Q$, namely the inverse image of all matrices with row space contained in that line. Its norm is $Q$ and its generator $v$ is unique up to multiplication on the left by $U$. Thus $Xv^{-1}$ is integral with reduced norm $NQ$. This element has rank one modulo $Q$ since the $Q$-valuation of its norm is exactly one. Apply the same argument to obtain $u$ and then $a$. Every such $X$ therefore occurs exactly $w^2$ times in the sum over triples.

Extend temporarily to all triples and put $v=\bar z$ with $z\in Y_Q$. When $u\bar z$ has rank one modulo $Q$, its image is $\operatorname{im}u$ and its row line is that of $\bar z$. The latter annihilates $\operatorname{im}z$, since $\bar z z=QI$. The slope of an annihilator to a column of slope $t$ is $-1/t$. The ratio character has odd order and kills $-1$. Its inverse on the final row therefore becomes the same positive character on $\operatorname{im}z$. Moreover $\bar z\equiv Qh^{-1}\pmod L$ when $z\equiv h$. Extend these factored weights to all triples by this prescription. Summing all triples yields the first line of (2) with its order as displayed.

The added triples are exactly $uv=Qe$ for $e\in U$: $a\bmod Q$ is invertible and divisibility by the central $Q$ leaves integral norm one. Then $v=\bar u e,\ z=e^{-1}u$. The endpoint factors at $x=\operatorname{im}u$ are precisely those in the second line. Each $x\in\mathbf P^1(\mathbf F_Q)$ is the image of $w$ elements of $Y_Q$: the corresponding right ideal is the inverse image of the matrices with column space contained in $x$ and is generated uniquely up to right units. This proves the correction and (2). The fixed integer $w$ is prime to all sufficiently large study primes. If the component has $N=1$, multiplication $u\mapsto au$ also gives $S_{a,Q}(g)=S_{1,Q}(ag)$.

As a counting check take $N=1$ and $F=1$. First discard the two endpoint exclusions and give every slope weight one. There are $w^3(Q+1)^2$ triples in the unrestricted product. Exactly $w^3(Q+1)$ have $uv\in Q\mathscr O$, leaving $wQ(Q+1)$ primitive norm-$Q^2$ elements after division by $w^2$. Independently, a primitive principal right ideal of norm $Q^2$ has at $Q$ a cyclic index-$Q^2$ lattice, and there are $|\mathbf P^1(\mathbf Z/Q^2)|=Q(Q+1)$ such lattices and $w$ generators each. Adding the $w$ central multiples of norm-one elements gives $|Y_{Q^2}|=w(Q^2+Q+1)$. If instead the trivial character is extended by zero at $D_0=\{0,\infty\}$ as in the actual depletion, the first line of (2) gives $w(Q-1)^2$; the correction subtracts

$$
 w^{-1}\sum_{a,e\in U}\bigl(Q+1-|a^{-1}D_0\cup eD_0|\bigr).
$$

Indeed these are exactly the allowed initial lines in the diagonal $v=\bar u e$. This is a check of the finite multiplicities and zero extension, without assuming that the raw automorphic comparison at the exceptional trivial horizontal character has the same scalar as at nontrivial characters.

## The augmentation of each one-step vector

For the augmentation of (1), every permitted finite nonzero slope has weight one. Write $Q=\lambda\bar\lambda$ in $\mathbf Z[i]$, with a fixed primary choice relative to the chosen place over $Q$. Modulo $Q$ the two embedded Gaussian elements $\lambda,\bar\lambda$ have the two different coordinate axes as their images. For $a\in Y_N$, define

$$
 H_{\lambda,a}(g)=\#\{a'\in Y_N:\bar a\lambda a'\in N\mathscr O,\quad
           (\bar a\lambda a'/N)\bmod L=g\}.
$$

The corresponding definition uses $\bar\lambda$. Then the full permitted augmentation is

$$
    S^{(0)}_{a,Q}(g)= [q^Q]\Theta_{g,L}
                         -H_{\lambda,a}(g)-H_{\bar\lambda,a}(g),\qquad
    \Theta_{g,L}=\sum_{u\in g+L\mathscr O}q^{\operatorname{nrd}u}.
    \tag{3}
$$

Indeed, if $\operatorname{im}(au)=\operatorname{im}\lambda$ modulo $Q$, then $\bar\lambda a u$ is zero modulo $Q$, so $a'=\lambda^{-1}au$ is integral and has norm $N$. Conversely the displayed conditions give $u=a^{-1}\lambda a'\in Y_Q$ in the required congruence class, with the indicated image because $a$ is a unit mod $Q$ and $u$ has rank one there. These are inverse bijections. The two discarded axes are disjoint. The two finite correction counts depend only on $\lambda,\bar\lambda\bmod NL$ and $a,g$. No principality in the order cut out by the rotated torus $a^{-1} I a$ is required.

For clarity, (3) modulo any specified $p$-power is a function of Frobenius in a fixed finite Galois extension (with the Gaussian place labelled), for all sufficiently large split $Q$. The weight-two coset theta series of the positive quaternary lattice has fixed congruence level; see [Goren–Love, §6.4.1, Example 6.4.1](https://www.math.mcgill.ca/goren/PAPERSpublic/RISAT.pdf) for precisely this norm-coset theta transformation. Its integral Fourier exponents give invariance under translation by one; together with its principal congruence invariance this gives level $\Gamma_1(M)$ for a fixed $M$. Decompose the finite-dimensional characteristic-zero space into newforms and their degeneracy translates and Eisenstein series, over a common number field. The prime $Q$ is coprime to $Mp$. A nonidentity degeneracy $f(tz)$, $t\mid M$, has zero $Q$-th coefficient. For the nondegenerate cuspidal constituents the coefficient is the trace of the weight-two Galois representation at $Q$; this is the usual Eichler–Shimura/Deligne realization, see [Deligne, *Formes modulaires et représentations ℓ-adiques*, Exposé 355](https://www.numdam.org/item/SB_1968-1969__11__139_0/). For the Eisenstein constituents it is a linear combination of Dirichlet character values and those values times $Q$, including the usual weight-two Eisenstein difference. All fixed change-of-basis denominators are cleared by taking the finite reductions of the Galois representations to correspondingly higher precision. Their common finite splitting field and the relevant cyclotomic fields therefore give the required coefficient. Over $I$, choose the primary modulus at $1+i$ together with $NL$; the Gaussian ray class of the prime over $Q$ determines its primary generator modulo $NL$, since the class number of $I$ is one and the dyadic primary condition fixes its unit. Taking the common normal closure over $\mathbf Q$ keeps both choices of place if necessary. This describes all zeroth coefficients, without asserting that any particular joint Frobenius choices occur beyond their actual intersection conditions.

The backtracking sum in (2) is on a fixed rational curve over $I$ with at most four distinct deleted geometric points, the inverse images of $0,\infty$ under $s(ax)$ and $s(e^{-1}x)$. Its remaining character is that of their product. For a fixed order $p^M$ it is read by the compactly supported cohomology of the cyclic Kummer cover of this open curve and the chosen residue character; extra deleted points are retained when zeros cancel poles. The data range over finitely many $a,e$ for fixed $N$. The unknown terms in the first line are the actual norm-$Q$ vectors (1), or correlations among their ordered products after the prescribed old projection. Even at fixed modulus $L$, finiteness of the index set $G_L$ does not realize these vectors as Frobenius classes in a fixed finite extension. This calculation by itself gives no nonzero original mixed coefficient.

## The symmetric part of the first logarithmic coefficient

Use the splitting

$$
  \alpha+\beta j\ \longmapsto\
   \begin{pmatrix}\alpha&-3\beta\\ \bar\beta&\bar\alpha\end{pmatrix}
 \quad\text{over }I.
$$

In this display the conjugates of Gaussian coordinates are Gaussian conjugates. Fixed scales from the original component remain outside the chosen slope variable. Write $a^j=jaj^{-1},\,g^j=jgj^{-1}$. This action preserves the entire maximal order: on $a_0+b_0i$ for Eisenstein $a_0,b_0$ it sends $a_0+b_0i$ to $a_0-b_0i$. It thus acts on every $Y_N$ and on $G_L$, even when $3\mid L$. In the split model $j$ sends a slope $t$ to $-3/t$, interchanging the two excluded axes. Replace $u$ by $u^j$ in (1), keeping the same ratio quotient and the same place over $Q$. If brackets denote group-like labels in that quotient and $\iota$ inverts them, the resulting equality of marked vectors is exactly

$$
                  S_{a^j,Q}(g^j)=[-3]\,\iota S_{a,Q}(g).
                  \tag{4}
$$

It holds in the full group ring for the zero-extended definition in (1). A reversal of the ratio convention in the original term applies $\iota$ to this whole equality.

Fix a generator of the cyclic ratio quotient of order $p^M$ and its corresponding logarithm $\operatorname{ind}_Q:\mathbf F_Q^\times\to\mathbf Z/p^M$. Denote by $S^{(1)}$ the sum of those logarithms over the actual permitted elements. Equivalently it is the coefficient of $T$ modulo $(p^M,T^2)$ with the generator mapped to $1+T$. Equation (4) and (3) give

$$
 S^{(1)}_{a,Q}(g)+S^{(1)}_{a^j,Q}(g^j)
              =\operatorname{ind}_Q(-3)\,S^{(0)}_{a,Q}(g)
                  \pmod {p^M}.                         \tag{5}
$$

For a stable pair $(a,g)$ this determines its entire first coefficient, since $p$ is odd. For a two-element orbit it determines the displayed sum and leaves its antisymmetric part. The extra logarithm at fixed $p,M$ is the power-residue symbol in $\mathbf Q(\mu_{p^M},(-3)^{1/p^M})$ with the residue character chosen compatibly. This last assertion means that one uses an isomorphism from the $p^M$-power residue roots to the chosen cyclic label group; changing its generator scales all logarithms together. The same $[-3]^{1/2}$ exists uniquely in the odd quotient; translating both vectors by its inverse makes (4) a pure inversion identity. Equation (5) does not determine the fourth coefficient of the ordered products in (2); in particular products of two antisymmetric parts can survive the simultaneous involution.


The complete local trace and the positive-weight discriminant screening are proved in the [antidiagonal full-trace supplement](R28-supplement-the-antidiagonal-trace-to-the-full-old-level.md). The [uniform ordinary normalization](R28-supplement-uniform-ordinary-normalization-near-the-central-weight.md) retains all fixed study-prime losses used here.
