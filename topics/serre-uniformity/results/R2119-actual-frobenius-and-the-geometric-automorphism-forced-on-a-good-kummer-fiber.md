# Actual Frobenius and the geometric automorphism forced on a good Kummer fiber

**Status.** Proved. Let the image of the original residual representation at $p>37$ be the full nonsplit Cartan normalizer. Suppose its own-prime type is nonquadratic and its original depth is $\nu\ge2$. Put
$$
 L=\mathbf Q(E[p]),\qquad K=L^{C_{\rm ns}},\qquad
 C_S=\operatorname{Cl}(L)/\langle[\mathfrak v]:\mathfrak v\mid p\rangle .
$$
Let $g$ be multiplication on the compatibly marked plane $\mathbf F_{p^2}$ by a primitive fourth root in the quartic case or a primitive sixth root in either cubic case. Its determinant is one; on nonzero labels modulo sign its order is two or three respectively. Assume
$$
 p^2\mid -v_q(j(E))\quad\text{at every true pole }q.                  \tag{1}
$$
This includes integral $j(E)$ and all attained global layers $h\ge2$.

Take any actual good prime $\ell\ge5$, $\ell\ne p$, or a good local quadratic twist there, and a prime $\mathfrak w$ of the original $L$ above $\ell$. Use the same marking to write $A$ for arithmetic Frobenius on the good $p$-torsion, and put
$$
 t=\min\{u>0:A^u=\pm I\},\qquad Q=\ell^t,\qquad n=(Q-1)/p.
$$
Suppose
$$
                       4(Q-1)<p(p^2-1).                            \tag{2}
$$
If the **specified original ideal class**
$$
                 (g-1)[\mathfrak w]=0\quad\text{in }C_S/pC_S,       \tag{3}
$$
there are $0\le i<t$ and an origin-preserving geometric automorphism $\alpha$ of the good fiber such that
$$
              \ell^i=1\bmod p,\qquad \alpha[p]=\pm gA^{-i}.          \tag{4}
$$
The sign in (4) is one sign on the whole marked vector space.

Conversely, failure of the finite-field test (4) proves that the relative ideal class $[g\mathfrak w]-[\mathfrak w]$ is nonzero in $C_S/pC_S$. More precisely, it has nonzero image in a two-dimensional ordinary quotient whose class field is split at every $p$-place and whose Kummer dual is nontrivial on $g$. Thus the test still applies when the original field has other nonzero $p$-classes or an infinite $p$-split tower. The simpler hypothesis $p\nmid h(L)$ implies (3).

At a good fiber with $j\notin\{0,1728\}$, (4) requires
$$
                g\in\{\pm A^i:0\le i<t,\ \ell^i=1\bmod p\}.         \tag{5}
$$
If $A$ is scalar, or if $\ell$ is inert in the actual $K$, the good fiber must have $j=1728$ in the quartic case and $j=0$ in either cubic case. For $A=\pm I$, the size condition is simply $4(\ell-1)<p(p^2-1)$. The actual conditions $\ell=1\bmod p$ and $a_\ell=\pm2\bmod p$ imply $A=\pm I$ by prime-to-$p$ semisimplicity. For inert $\ell$ one has
$$
              t=2\min\{r>0:\ell^r=\pm1\bmod p\},                    \tag{6}
$$
so the criterion also uses small fixed good primes, with arbitrary Lucas digits in $n$.

## 1. The original unramified Kummer classes

For any cross-ratio $U$ on four genuine marked labels distinct up to sign, form $V=U(g\mathbf u)/U(\mathbf u)$. At the good CM center of the own-prime disk one has $V(0)=1$: the simultaneous $g$-scaling comes from a curve automorphism acting on $x$ through a common projective change of coordinates. On the [working disk](R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md) each individual $U(T)/U(0)-1$ has Gauss valuation at least $S=(p+1)/N$ for $v(T)=1+2/N$, $N=p^2-1$. Moving to $v(T)=\nu+\theta$ improves this bound by at least $\nu-1+\theta-2/N$, since the constant is zero. Here $\nu\ge2$, $\theta\ge1/3$, so both normalized factors are in $1+\{v>1+S\}$. The ordinary log, division by $p$, and exp thus exhibit $V$ as an actual local $p$th power. Norm from the prime-to-$p$ good comparison field descends it, and transport to each $p$-place preserves the calculation (reflection replaces $g$ by its inverse).

At a true Tate pole, the valuation of **every raw cross-ratio** in rational normalization belongs to $(m_q/p)\mathbf Z_p$, where $m_q=-v_q(J)$. In fact in the signed theta formula of the [interior-moment theorem](R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles.md) the valuation is $m_q/(2p^2)$ times the four-pair signed sum of $f(\langle B(i\pm j)\rangle)$, $f(s)=s(s-p)$. Modulo $p$ the signed sum is the corresponding sum of $(B(i)\pm B(j))^2$. For a pair the two terms give $2(B(i)^2+B(j)^2)$, and all singleton terms cancel. This works before taking any angular component. Since $p^2\mid m_q$, each valuation is divisible by $p$. All other valuations away from $p$ vanish by potential good reduction and the distinct prime-to-residue-characteristic markings. Thus any nonzero class of $V$ in $L^\times/L^{\times p}$ gives an everywhere-unramified Kummer extension split over $p$. If it is nonzero, its normalizer span has an irreducible constituent nontrivial on $g$, since $V$ lies in the image of $g-1$ and the group has $p'$ order. Such a constituent has dimension two. Indeed the Cartan weights occur in pairs $a,pa$, with the reflection interchanging the pair; their roots of unity lie in $\mathbf F_{p^2}$, and the paired representation descends to a plane over $\mathbf F_p$. The only one-dimensional normalizer characters restrict to Cartan weights divisible by $p+1$, which annihilate $g$ at the respective own-prime types. Kummer duality gives the claimed ordinary plane. Consequently, under $p\nmid h(L)$ all the $V$ are global $p$th powers.


For the more precise hypothesis (3), let $T$ be the span in $L^\times/L^{\times p}$ of all these classes $V$ from all ordered genuine four-tuples. It is stable under $G=\operatorname{Gal}(L/\mathbf Q)$: conjugation sends $g$ to $g$ or $g^{-1}$, permutes the tuples, and $g^{-1}-1=-g^{-1}(g-1)$. Moreover $T\subseteq\operatorname{im}(g-1)$. Since the order of $g$ is prime to $p$, this image has no $g$-invariants. The extension
$$
                   H=L(T^{1/p})
$$
is everywhere unramified and split at all $p$-places. Its Galois group
$$
                 W=\operatorname{Gal}(H/L)=\operatorname{Hom}(T,\mu_p)
$$
has no $g$-invariants either: the cyclotomic twist is trivial on $g$ because $\det g=1$. Global Artin reciprocity gives a $G$-equivariant quotient $C_S/pC_S\longrightarrow W$. The image of $[\mathfrak w]$ is its actual Frobenius in this everywhere-unramified extension. Under (3) that image is $g$-fixed, hence zero. Thus every $V$ is a $p$th power in the actual completion $L_{\mathfrak w}$, which is all the following argument needs.

If (4) fails, the argument below shows that this Frobenius is nonzero. Since $g-1$ is invertible on $W$, the image of $(g-1)[\mathfrak w]$ is nonzero as well. Its nonzero projection to a simple $G$-constituent is one of the planes just described. This proves the asserted specific ordinary-class output.

## 2. The actual Frobenius gives a finite configuration

From $A^t=\pm I$ and the Weil pairing, $p\mid Q-1$. All nonzero signed $p$-point coordinates of the good fiber belong to $\mathbf F_Q$; the points themselves belong to $\mathbf F_{Q^2}$. There are exactly
$$
                        D=(p^2-1)/2
$$
distinct finite coordinates. Prime-to-$\ell$ good reduction separates the geometric points up to sign. A local quadratic twist does not change cross-ratios. Its comparison with the original local torsion field has degree at most two; after adjoining $\mathbf F_Q$, the residue comparison remains of degree at most two. Consequently a class $V$ trivial in the original completion is a $p$th power already in $\mathbf F_Q$: restriction on the power quotient is injective through a prime-to-$p$ extension, by norm.

Let $X\subset\mathbf F_Q$ be this coordinate set and $f$ the permutation induced by $g$. Every ordered quadruple of distinct coordinates therefore has its cross-ratio's $n$th power preserved by $f$. Condition (2) says $|X|>2n$.

## 3. Finite-field rigidity for every Lucas support

For distinct points $x,y$ put $A_{xy}=((f(x)-f(y))/(x-y))^n$. This is symmetric. The quadruple identities say $A_{xy}A_{zt}=A_{xz}A_{yt}$ for all four distinct labels, including all permutations. Fix a base $o\in X$. For all $x,y\ne o$ distinct, the value $A_{xy}/(A_{xo}A_{yo})$ is a single constant $c$: using a fourth point $z$ shows its independence of $y$ for fixed $x$, then symmetry gives independence of $x$. Thus $A_{xy}=c w_xw_y$ for all distinct $x,y$, taking $w_x=A_{xo}$ for $x\ne o$ and $w_o=1/c$.

Let $I=\{0\le i\le n:\binom ni\ne0\bmod\ell\}$ and $v(x)=(x^i)_{i\in I}$. The pairing representing $(x-y)^n$ on these vectors has invertible antidiagonal entries indexed by $i,n-i$. The vectors $v(x)$ span since a polynomial of degree at most $n$ cannot vanish on $|X|>n$ points unless zero. The same holds for $v(f(x))/w_x$. Their Gram matrices agree up to $c$, including the zero diagonal. Hence there is one invertible linear map sending $v(x)$ to $v(f(x))/w_x$ for **all** $x$: a relation on the first vectors gives a relation on the second by pairing with each spanning second vector and using nondegeneracy. This defines the map, and the second span makes it invertible. Write $B$ for the resulting projectivity.

On the monomial curve $\phi(x)=[x^i]_{i\in I}$, any quadric restricts to a polynomial of degree at most $2n$ on the affine parameter. Since $B$ permutes $\phi(X)$, it preserves, in both directions, the vector space of homogeneous quadrics vanishing on the curve. This follows by restriction to $X$ and $|X|>2n$. 

Write $n=\sum d_k\ell^k$. Its zeroth digit is nonzero, since $\ell\nmid n$. Expanding $(1+Z)^n=\prod_k(1+Z^{\ell^k})^{d_k}$ gives
$$
             I=\left\{\sum b_k\ell^k:0\le b_k\le d_k\right\}.        \tag{7}
$$
Partition the nonzero digit positions, from low to high, into blocks as follows. If the current block begins at $s$ and its present normalized maximum is $D_B=\sum_{k\text{ in block}}d_k\ell^{k-s}$, admit the next nonzero position $i$ exactly when
$$
                            2D_B\ge\ell^{i-s};
$$
otherwise start a new block at $i$.

Every admitted position has a bridge
$$
                  \ell^{i-s}=u+v,\qquad u,v\in I_{B,<i},            \tag{8}
$$
where the right-hand indices use only the lower positions of that block. Here is the full verification, including the half-digit boundary. If $j$ is the previous position, then $D_B<\ell^{j+1-s}$; admission is impossible for $i\ge j+2$, so $i=j+1$. If $2d_j\ge\ell$, split the integer $\ell$ into two coefficients at most $d_j$ at position $j$. If $2d_j\le\ell-2$, parity of the odd prime $\ell$ gives $2d_j\le\ell-3$, while the lower part satisfies $2D_{\rm lo}<2\ell^{j-s}$. Hence $2D_B<\ell^{j+1-s}$, contradicting admission. In the remaining case $2d_j=\ell-1$, one must have $j>s$. The earlier bridge for position $j$ expresses $\ell^{j-s}$ as two lower supported indices. Adding $d_j\ell^{j-s}$ on each side gives (8). This is an induction on the admitted positions.

Between distinct blocks there is no quadratic carry. If $s'$ is the beginning of the next block, the preceding finalized block satisfies $2D_B<\ell^{s'-s}$. Thus two sums of full supported indices are equal if and only if their blockwise sums are equal: reduce first modulo the width of the lowest block and continue after division. The lower-block sums never reach the next block's place value, by the same inequalities.

Let $Z$ be the common projective zero locus of the quadrics vanishing on the monomial curve $\phi$. In the chart $Y_0=1$, its points are precisely
$$
          Y_k=\prod_B z_B^{\,k_B},\qquad
          k=\sum_B\ell^{s_B}k_B,\quad k_B\in I_B.                   \tag{9}
$$
Indeed every carry-free digit decomposition gives $Y_{u+v}Y_0=Y_uY_v$. First these equations express $Y_k$ as the product of digit coordinates. The bridges (8) then force $Y_{\ell^i}=z_B^{\ell^{i-s_B}}$ within each block, with $z_B=Y_{\ell^{s_B}}$. Conversely, in any vanishing quadric the coefficients of monomials with the same exponent on $\phi$ sum to zero. The absence of quadratic carry between blocks says that each such group also has the same blockwise exponent. Substitution (9) therefore annihilates every quadric.

This chart is the irreducible affine space $\mathbf A^b$, where $b$ is the number of blocks. Its closure $Z_0$ is the Segre product of the block curves $[z^j]_{j\in I_B}$. Each block curve is an embedded $\mathbf P^1$: its support contains $0,1,D_B-1,D_B$, so the initial and final affine charts recover $z$ and $1/z$. In particular $Z_0\simeq(\mathbf P^1)^b$.

The component $Z_0$ is the unique irreducible component of $Z$ meeting $Y_0\ne0$. This follows directly from the exact affine description (9). Extra components entirely at $Y_0=0$ cause no problem. The projectivity $B$ preserves the space of quadrics and hence $Z$. Its image $B(Z_0)$ contains $B(\phi(X))=\phi(X)$, which meets this chart. Therefore $B(Z_0)=Z_0$.

An automorphism of $(\mathbf P^1)^b$ permutes the factors and acts on each by a Möbius transformation. To see this without an embedding assumption, its pullback permutes the primitive extremal rays of the effective cone in the Picard group. Those rays are the factor point divisors, and their complete linear systems recover the factor projections. On $\phi(x)$ the block parameters are $x^{\ell^{s_B}}$. The first block begins at zero. Its parameter after the automorphism therefore proves
$$
                  f(x)=M(x^{\ell^i})\quad(x\in X)                  \tag{10}
$$
for a Möbius transformation $M$ and some block beginning $0\le i<t$.

## 4. Lifting to the actual geometric automorphism

Use a short model of the good fiber over $\mathbf F_\ell$. Under (10), $M$ induces on signed $p$-labels the permutation of $gA^{-i}$. It consequently commutes with doubling on those labels. Let $D_2$ be the degree-four duplication map on the Kummer projective line. The rational maps $MD_2$ and $D_2M$ agree on $X$, which has more than eight points, and both have degree four. They therefore agree identically.

The critical values of $D_2$ are exactly the three nonidentity branch values of $E\to E/\{\pm1\}$. Their common image under $D_2$ is the identity branch value $\infty$. Indeed $[2]$ is étale in characteristic $\ell\ge5$, and the ramification-index identity in the quotient diagram gives critical points exactly at the signed points of exact order four. Commutation makes $M$ permute the three finite branch values and fix $\infty$. It is an affine map preserving the roots of the short Weierstrass cubic. Such a map lifts to an origin-preserving geometric automorphism $\alpha$ of the good elliptic curve: the transformed cubic differs by the cube of its affine leading coefficient, whose square root supplies the $y$-coordinate multiplier.

Two invertible linear maps on $\mathbf F_p^2$ with identical action on every nonzero label modulo sign differ by one global sign. Apply their ratio to a basis and its sum to see that the two basis signs must coincide. It follows that
$$
                         \alpha[p]=\pm gA^{-i}.
$$
The degree-one automorphism preserves the Weil pairing, so $\det\alpha[p]=1$. Since $\det g=1$ and $\det A=\ell\bmod p$, taking determinants proves $\ell^i=1\bmod p$. This establishes (4) with actual signed labels, without replacing their permutation order by a projective matrix order.

## 5. Scalar and inert Frobenius

If the geometric $j$ is neither zero nor $1728$, its origin-preserving automorphisms are $\{\pm1\}$; this gives (5). If $A=cI$, the determinant condition gives $c^{2i}=1$, so $A^i=\pm I$. Thus the signed automorphism induced by $\alpha$ has exactly the order of $g$: two in the quartic case and three in the cubic case. The classification from a short Weierstrass equation gives $j=1728$ and $j=0$, respectively. If $\ell=1\bmod p$ and $a_\ell=\pm2\bmod p$, the characteristic polynomial is $(T\mp1)^2$. The actual normalizer has order prime to $p$, so $A$ is semisimple and indeed equals $\pm I$.

If $\ell$ is inert in $K$, then $A$ lies outside the Cartan, has trace zero modulo $p$, satisfies $A^2=-\ell I$, and conjugates $g$ to $g^{-1}$. This proves (6). When the exponent $i$ in (4) is even, $A^i=(-\ell)^{i/2}I$; the determinant condition makes this scalar $\pm1$, and the same exact signed-order argument applies.

When $i$ is odd, $(gA^{-i})^2=A^{-2i}=(-\ell)^{-i}I=-I$. This element lies outside the Cartan, so its signed order is exactly two. The good fiber must have $j=1728$. Its unique nonidentity geometric automorphism modulo sign is Frobenius-invariant. Thus $\alpha$ and $A^i$ commute on signed labels; both have order at most two, since $A^{2i}=-I$. Equation (4) makes $g$ their product. It cannot have signed order three. This excludes the cubic case and leaves precisely the stated quartic conclusion.

In the special case $\ell=\pm1\bmod p$, (6) gives $Q=\ell^2$ and recovers the size window $4(\ell^2-1)<p(p^2-1)$. This inequality also gives $2\sqrt\ell<p$. The integer trace is then zero by Hasse and its zero residue modulo $p$. Hence for the quartic case with $\ell=1\bmod4$, or the cubic case with $\ell=1\bmod3$, the required special $j$ would be ordinary while trace zero is supersingular. Such a good inert prime forces the specified relative ordinary class in (3) to be nonzero.

## 6. Arithmetic witnesses and the previous boundary

An arithmetic witness can remove the need to check the good model from $J$. Suppose $\ell$ is inert in the actual $K$, $\ell\ne-1\bmod p$, and $\ell$ splits in every possible nonquadratic inertia CM field: require $\ell=1\bmod4$ if $p=3\bmod4$ and $\ell=1\bmod3$ if $p=2\bmod3$. Requiring $\ell=1\bmod12$ always suffices. At a true pole the Tate Frobenius has, up to twist, eigenvalues $1,\ell$; its outside-Cartan trace zero would give $\ell=-1\bmod p$, which is excluded. The curve is therefore potentially good at $\ell$. For $\ell\ge5$ the nonquadratic inertia orders are $3,4,6$. Such a noncentral inertia element lies in the nonsplit Cartan and has order dividing $p+1$. Our congruences make Frobenius centralize it; the centralizer of a nonscalar Cartan element is the Cartan, contrary to inertness in $K$. The remaining inertia is scalar of order at most two and is removed by a local quadratic twist. Thus this arithmetic witness forces a good quadratic twist. Under (2), with the inert value (6), one has $\ell<p^2/4$, so Hasse again makes the trace zero. The special $j$ required by (4) is ordinary at the chosen split CM prime. Consequently (3) is false: the specified relative ordinary prime class is nonzero. This implication depends only on the actual $p,K,\ell$ and the original depth and pole hypotheses; it does not assume a good-reduction condition separately.

For a concrete paper example take $p=2801=(7^5-1)/6$. It is prime: a prime divisor other than $5$ must give $7$ order five, so if at most $\sqrt{2801}<53$ it must be $11,31,$ or $41$; division excludes each, and $5$ also does not divide. The least $r$ in (6) is five. Since $7^5=6p+1$, the size condition is
$$
 4(7^{10}-1)=144p^2+48p<p^3-p,
$$
the last inequality following from $p>145$. Here $p=1\bmod4$ and $p=2\bmod3$, so the only possible nonquadratic inertia CM field is $\mathbf Q(\sqrt{-3})$, which splits at seven. Also $7\ne-1\bmod p$. Thus if seven is inert in the actual $K$, the preceding argument already forces a good local quadratic twist at seven, with trace zero by Hasse. In characteristic seven the Hasse coefficient of $(x^3+ax+b)^3$ at $x^6$ is $3b$, so trace zero forces $b=0$ and $j=1728$. For a cubic own-prime type satisfying (1) and $\nu\ge2$, this contradicts the required cubic special fiber and proves $[g\mathfrak w]-[\mathfrak w]\ne0$ in the specified ordinary quotient. The example does not presume that such an exceptional original curve exists.

The [integral lower-cubic class theorem](R2119-an-unconditional-ordinary-class-for-every-cartan-field-at-the-lower-cubic-isolated-depth.md) and [quartic ordinary-class alternative](R2119-ordinary-classes-at-every-quartic-depth-and-the-gaussian-bernoulli-alternative.md) retain their previous coverage, including the latter's distinction between $L$ and $L(i)$. A mere repetition of their ordinary-class conclusions is not new coverage. Here the conclusion detects the specific relative prime class $[g\mathfrak w]-[\mathfrak w]$ in a $p$-split quotient, uses the actual good Frobenius, and also applies to the upper-cubic disk and the nonintegral curves in (1). No existence theorem has been proved for a good prime satisfying (2) and (3) on every remaining original curve. The isolated depth $\nu=1$ and arbitrary shallow true poles are not removed by this theorem.
