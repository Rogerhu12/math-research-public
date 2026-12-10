# A necessary singular residue matrix on the shifted primes of a positive-sign integral point

**Scope on the original locus.** By [the actual binary root-number theorem](R2119-the-binary-root-number-is-determined-by-the-odd-true-poles-and-the-norm-p-class-survives-at-every-original-point.md), R2097 already excludes this entire dyadic type for an actual point. The matrix and its realizability statements below concern the indicated modular twists with the displayed subset of local conditions.

**Proved.** Let $p>37,\ p\equiv5\bmod8$ be an actual nonsplit-normalizer prime. Consider an original point $J$ all of whose odd poles have even order. Let $K$ be its Cartan quadratic field and $d$ its binary sign discriminant. Suppose $K$ ramifies at two and $J<1728$. These hypotheses include integral $J<1728$ with dyadically ramified $K$. Then the [original binary identifications](R2119-the-distinguished-cassels-row-on-the-actual-cartan-and-binary-discriminants.md) give
$$
 d=-8RU,\qquad K=\mathbf Q(\sqrt{-2RU}),
$$
where $R$ is the squarefree product of the odd shifted contact primes $r\equiv3\bmod4$ and $U=\ell_1\cdots\ell_n$ is the squarefree product of those $\ell_i\equiv1\bmod4$ dividing $d$; these are the odd contacts where $v_q(J-1728)$ is odd. Each $r$ is inert in $F=\mathbf Q(\sqrt p)$, each $\ell_i$ splits, and $R$ has an even number of prime factors. Indeed $(-2RU/p)=-1,\ (2/p)=-1$ and $(r/p)=(-1/r)$ at every shifted contact. In particular $R\equiv1\bmod4$, including $R=1$. The modular factor is the signed level-$4p$ system $g$ twisted by $\chi_{pd}$.

For each $\ell_i$ write $\ell_i=a_i^2+b_i^2$ with $a_i$ odd, $b_i$ even. The original local comparison against $y^2=x^3-x$ and the identity $K=\mathbf Q(\sqrt d)$ force
$$
             p\mid b_i,\qquad \ell_i\ge4p^2+1,\qquad
             (p/\ell_i)_4=+1,\qquad(\ell_i/p)_4=(a_i/p).        \tag{1}
$$
Indeed the product of the two original characters is trivial, so its value on the shifted Frobenius forces $p\mid b_i$ by the Gaussian calculation in the original identifications. The integer $b_i$ is nonzero and even. The last identity follows from $\ell_i\equiv a_i^2\bmod p$.

Use the additive symbol $[s/q]$ equal to one for a quadratic nonresidue and zero for a nonzero quadratic residue. Form a symmetric binary $n$-square matrix $H$ by prescribing its off-diagonal entries and its row sums:
$$
 H_{ij}=[\ell_j/\ell_i]\quad(i\ne j),\qquad
 (H\mathbf1)_i=[a_i/p]+[2R/\ell_i].                              \tag{2}
$$
The sign and conjugation choices in (1) do not affect (2). Then
$$
 \dim\operatorname{Sel}_{2,\lambda}(g\otimes\chi_{pd})=1
                      \quad\Longleftrightarrow\quad \det H\ne0.  \tag{3}
$$
In particular every original point above with $RU>1$ requires $\det H=0$, including integral points. When there is only one split contact it must satisfy
$$
                             (a_1/p)=(2R/\ell_1).                  \tag{4}
$$
When $RU=1$ and $J$ is nonintegral, the same original projection theorem applies, and (3) excludes the point. For integral $J$ with $RU=1$, (3) gives a rank-zero modular factor. Use of the signed original projection in that last case would require a separate argument.

## Two-isogeny descent

Write $\epsilon$ for the norm-$-1$ fundamental unit in $F$ positive under the standard embedding. At the wild prime $D=pd$ has squareclass $6$ or $14$, since $RU\equiv1\bmod4$. By [the full dyadic planes](R2119-strict-dyadic-descent-and-the-full-local-kummer-planes-for-every-binary-twist.md), $L_\phi(2)=\langle2,p\rangle,\ L_\psi(2)=\langle-1\rangle$. At each $r\mid R$ both isogeny conditions are unramified, at $p$ they are $\langle p\rangle$, and at infinity the first local condition is positive and the second full. At $\ell_i$ both local conditions are $\langle\epsilon D\rangle$ through either embedding of $F$, as in [the split-support descent](R2119-both-isogeny-selmer-groups-and-a-rank-zero-test-with-arbitrary-split-binary-support.md). At all other odd finite places they are unramified.

A global $\phi$-class is thus $p^a\prod_i\ell_i^{c_i}$, since the $p$-condition rules out a factor $2$. At two any such product of positive units $1\bmod4$ is automatically in $\langle2,p\rangle$. The $\psi$-group has the rational generator $-1$; its other classes have representatives $p^{a(c)}\prod_i\ell_i^{c_i}$, where $a(c)$ is uniquely chosen modulo two to give a square at two. All $\ell_i$ are $1\bmod4$, and $p\equiv5\bmod8$, so such a representative exists. Every $\ell_i$ is also a square at $p$. For either group the remaining conditions have matrix off-diagonal entries $[\ell_j/\ell_i]$ and diagonal entries $[\epsilon D/\ell_i\,/\,\mathfrak l_i]$, with $\mathfrak l_i\mid\ell_i$ in $F$. Therefore its $i$-th row sum is $[\epsilon(-2)p R/\mathfrak l_i]$.

At $\ell_i\equiv1\bmod4$, the residue of $\epsilon\sqrt p$ is $(\ell_i/p)_4$ by the real cyclic quartic character formula. The residue of $\sqrt p$ at $\mathfrak l_i$ is $(p/\ell_i)_4=+1$ by (1), since the two possible reductions differ by the square $-1$. This proves (2). Put $z=\dim\ker H$. The two isogeny groups both have dimension $1+z$. When $z=0$, the only $\phi$-class $p$ is the opposite kernel connecting class, while the only $\psi$-class $-1$ is the projection of a rational point. The full group thus has dimension one. When $z>0$ the full group contains the $z$-dimensional isogeny kernel and a point projecting nontrivially to $-1$; by the positive root sign and the proven full Selmer parity, its dimension is at least three. This proves (3).

If $RU>1$, some odd factor is at least five, since $R$ has evenly many factors and every $\ell_i\equiv1\bmod4$. That prime ramifies in the original $K$. Hence the [original signed projection](R2119-a-binary-cusp-or-gaussian-specialization-forces-a-steinberg-system-of-level-4p.md) supplies positive rank, even for integral $J$, and (3) implies singularity. The same positive-rank theorem applies to nonintegral $J$ independently of this odd-ramification criterion.

## Sharpness of the local input for every number of split contacts

Fix $p,R$ as above, with each $r\mid R$ inert in $F$. Every symmetric binary $n$-square matrix occurs in (2) for infinitely varying lists of shifted-prime parameters satisfying all the Gaussian congruences (1), for every $n\ge1$. These are local input parameters for the descent. The assertion about excluded original points is the preceding singularity criterion.

Inductively choose the new prime as $\ell_j=\pi_j\bar\pi_j$ from the Gaussian ring. At $p$ prescribe $\pi_j\equiv a\bmod p$ with $a$ rational, nonzero, of either desired quadratic character. At the primes above $2R$ prescribe $\pi_j\equiv1\bmod 8R$; its positive norm is then $1\bmod8R$ and $(2R/\ell_j)=1$ by quadratic reciprocity. At every previous split $\ell_i$, independently prescribe the two nonzero components of $\pi_j\bmod\ell_i$, choosing their product to have the required quadratic residue symbol. The Chinese remainder theorem gives one invertible residue class in $\mathbf Z[i]$. The ray class prime ideal theorem in $\mathbf Q(i)$ supplies infinitely many degree-one primes generated by an element in the specified class: the ring is principal and the degree-two primes have density zero. The dyadic prescription makes its real coordinate odd and its imaginary coordinate even. Its congruence at $p$ gives $p\mid b_j$ and the required $(a_j/p)$. This chooses all entries above the diagonal and all row sums independently (the target complete matrix fixes these row sums in advance). Thus nonsingular matrices occur for arbitrarily large $n$ even after imposing the Gaussian restrictions from the actual pair of discriminants.
