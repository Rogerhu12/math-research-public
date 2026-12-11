# R1844 — All supersingular markings and their Hecke graph as prime shells of one fixed quaternary genus

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-all-supersingular-markings-and-their-hecke-graph-as-prime-shells-of-one-fixed-quaternary-genus.md)。以下保留全部证明正文。

# All supersingular markings and their Hecke graph as prime shells of one fixed quaternary genus

Fix $N=24300$, $a=13$ and a reduced residue class modulo $8\cdot3\cdot5\cdot13$ with
$$
              p\equiv2\bmod3,\qquad (a/p)=-1 .
$$
Use primes $p$ in this class, and a choice $\kappa\in\mathbf F_{p^2}$ with $\kappa^2=a$. Every marked geometric supersingular point, its prime-to-level neighbors and the arguments of the [linear harmonic calculation](../notes/2026-12-11-two-inert-logarithms-and-one-linear-harmonic-polynomial-on-both-study-prime-lattices.md) admit a description on a fixed list of forms where the study prime is a **represented index**. We prove the inverse and the multiplicities.

## The fixed lists

At $x=(A,C_N)$ write $R=\operatorname{End}(A,C_N)$, $L_0=(\mathbf Z+2R)^0$ with superscript zero denoting trace zero. Let $a_w$ be the action on invariant differentials in characteristic $p$, the residue character of the division order. Use
$$
 M_x=\{(w,n)\in L_0\oplus\mathbf Z:a_w=\kappa n\bmod p\},\quad
 Q_M(w,n)=(\operatorname{Nrd}(w)+a n^2)/p,\qquad e_x=(0,p).           \tag{1}
$$
The norm is integral since $\operatorname{Nrd}(w)\equiv-a_w^2\bmod p$. Write $B$ for the polarization $Q_M(u+v)-Q_M(u)-Q_M(v)$. Its determinant is $64N^2a$. Indeed $R$ has trace discriminant $N^2p^2$. In a basis starting at $1$, orthogonal projection off this vector divides the Gram determinant by $2$. Multiplying the three projections by $2$ gives $L_0$ with determinant $32N^2p^2$. Appending $2a$, taking index $p$ and scaling by $1/p$ gives the formula.

All $M_x$ have the same genus $\mathcal G$ even as $p$ varies. At every odd place outside $2aN$, including $p$, use the unimodular classification by determinant. At the other places the order is locally the split standard Eichler order, with the scaling $1/p$ of fixed unit square class. The real form is positive. For each representative $M$ of this finite genus put
$$
 M'=\{e\in M:B(e,M)\subset 2a\mathbf Z\},\quad Q'=Q_M/a
      \text{ on }M',\qquad R_M(p)=\{e\in M':Q'(e)=p\}.             \tag{2}
$$
The form $Q'$ is integral by polarization on the diagonal. At $2$ the whole Gram matrix is even. At $a$ the ternary part is unimodular and the last entry has valuation one. Thus $[M:M']=a^3$ and the determinant for $Q'$ is $64N^2a^3$. Both lists are fixed. In (1), $B(e_x,(w,n))=2an$ with $n$ unrestricted, so $e_x$ is on the indicated shell.

## No further local test

For **every** $e\in R_M(p)$ the pair $(M,e)$ is locally isometric to $(M_x,e_x)$. First identify the lattices by genus. At odd $t\nmid ap$ a sum or difference of the two vectors has unit norm since these norms add to $4ap$. Reflection in that vector, followed if necessary by negation, gives the desired integral isometry. At $a$ choose a sum or difference of norm valuation one. Both polar functionals are divisible by $a$, sufficient for integral reflection.

At $2$ write the local form as $(-u^2-4Nvw+a n^2)/p$. The congruence $-u^2+a n^2\equiv a p^2\bmod4$ forces $u$ even and $n$ odd since $a\equiv1\bmod4$. Choose the sign with $p\pm n\equiv2\bmod4$. Then $Q_M(e\pm e_x)=2a(p\pm n)$ has valuation two and the polar functional of that vector is divisible by four, again sufficient.

At $p$ either vector $b$ is primitive by its norm. Choose $h$ pairing to one and solve $Q_M(h)+z+ap z^2=0$ by Hensel lifting, then rescale $h+zb$ by its unit pairing with $b$. The resulting isotropic $f$ pairs to one with $b$. These unimodular planes have identical Gram matrix in the two cases and the complementary unimodular binary lattices are isometric by determinant. This completes the check.

## The inverse and the count

Decorate each $e$ with an orientation of the real three-space perpendicular to $e$ and one of the two endpoints at each of $2,3,5$ as defined below. There are sixteen decorations. The marked points $x$ are in bijection with
$$
     \coprod_{[M]\in\mathcal G/{\cong}}
         \mathrm O(M)\backslash
             \{(e,\text{decoration}):e\in R_M(p)\}.                \tag{3}
$$
The action on the decorated data is free.

Put $n(z)=B(e,z)/(2a)$ and
$$
         P_e z=z-\frac{n(z)}p e,\qquad
         L_0(e)=P_eM,\qquad Q_0=pQ_M|_{e^\perp}.
$$
The kernel of projection on $M$ is $\mathbf Ze$ by primitivity. The local check shows this ternary lattice has the original local types. Identify the rational space with the pure quaternions of $B_{p,\infty}$ by the local-global theorem, respecting the given orientation and the quaternion orientation given by the alternating triple product. Choices differ by inner conjugation since the special orthogonal group of the pure quaternion norm is the projective quaternion group.

Recover the order as the elements $(r+w)/2$ for $w\in L_0(e)$, $r\in\mathbf Z$, $r^2+Q_0(w)\equiv0\bmod4$. Indeed for the original order each $w$ is the image of an order element under $2z-\operatorname{Tr}(z)$ and the congruence fixes the parity of $r$. This description holds locally on transport, since an improper ternary isometry can be made proper by changing sign. Thus the order is Eichler of level $N$. At each $t\mid N$ take the two extreme maximal orders on its local segment. In standard coordinates the diagonal idempotents force every stable lattice to split on the two axes and the off-diagonal entries give the segment of length $v_t(N)$. Choosing an endpoint specifies the source.

The missing residue orientation at $p$ is uniquely determined by
$$
                         a_{P_e z}=\kappa n(z)\bmod p.             \tag{4}
$$
Indeed $n\bmod p$ factors through the projection and is onto by the local check. The two residue embeddings have opposite restrictions to trace-zero elements. Local identification with (1) gives one of them as (4), also if the ternary identification has changed sign.

For detail use the adelic description of [Jetchev–Kane, Section 2.5](https://arxiv.org/pdf/0908.3905#page=6). The double quotient by order units classifies precisely these oriented orders. At a split place the stabilizer of the ordered endpoints is the center times the local order units, by intersecting the two lattice stabilizers after removing a common homothety. At $p$ a division uniformizer induces the nontrivial residue automorphism, so the stabilizer of the residue embedding is again center times order units. All choices are locally transitive, including reversing a segment. Each central finite idele over $\mathbf Q$ is rational times a unit idele. The geometric residue character acts on the invariant differential and is unchanged by prime-to-$p$ isogenies and conjugated by Frobenius. This gives the geometric orientations used here.

Now $z\mapsto(P_e z,n(z))$ is an isometry back to (1) for this marked point. Equation (4) imposes the exact congruence and each fiber permits increments by all multiples of $p$ since $n(e)=p$. This proves both directions of (3). A stabilizer induces a proper ternary isometry preserving every order orientation, hence conjugation by an order unit after central rescaling. Only $\pm1$ occur since order four cannot preserve the cyclic $3$-part and order three cannot preserve the cyclic $5$-part. Thus the stabilizer fixes $e^\perp$ pointwise and is trivial.

In particular
$$
    \sum_{[M]\in\mathcal G/{\cong}}\frac{\#R_M(p)}{|\mathrm O(M)|}
      =\frac{\# X_0(N)^{\rm ss}}{16}
      =\frac{p-1}{192}\,N\prod_{t\mid N}(1+1/t).                    \tag{5}
$$
The last step uses the supersingular mass formula after adjoining the cyclic subgroup and the scalar automorphisms above. For a weighted sum use all sixteen decorations for each vector divided by $|\mathrm O(M)|$. The denominators are units for sufficiently large $p$ since the list is fixed.

## The graph and the linear weights

At $s\nmid 2aNp$ keep $e$ fixed. Its $s+1$ neighbors are indexed by the isotropic lines of $e^\perp\bmod s$. For such a line take a primitive local lift $b$ in $e^\perp$ with $s^2\mid Q_M(b)$ and replace $M_s$ by
$$
       \{z\in M_s:B(z,b)\equiv0\bmod s\}+\mathbf Z_s b/s.           \tag{6}
$$
Existence follows by nonsingularity, and independence of the lift by polarizing the condition modulo $s^2$. Carry all decorations unchanged. In the split order the line consists of multiples of a nonzero trace-zero nilpotent whose kernel and image are the same torsion line. For the first coordinate take $b=E_{12}$. Then (6) divides the upper-right lattice entry by $s$ and multiplies the lower-left one by $s$. This is the endomorphism lattice for the quotient isogeny pulled back by that isogeny. Conjugation gives every line. The scalar direction $e$ is unchanged and good primes act independently. This proves the graph assertion with multiplicities.

For a second vector $z$ in the lattice sum one has
$$
          n=B(e,z)/(2a),\qquad w=P_ez,\qquad
          \operatorname{Nrd}(w)=pQ_M(z)-a n^2 .
$$
The same rational $w$ is used on the transported neighbor for $J_y$, integral at $p$. The marking character uses the chosen source endpoints. At each logarithm prime the matrix is $w$ on the source, the line label is the kernel above and the root on the support is $n\sqrt a$. Thus a coefficient with $Q_M(z)=j\prod s$ uses fixed forms at indices $p$ and $j\prod s$ with the multiplicities in (3). The horizontal polynomial still depends on $p$. The mass identity does not give nonvanishing of a weighted coefficient at infinitely many study primes.
