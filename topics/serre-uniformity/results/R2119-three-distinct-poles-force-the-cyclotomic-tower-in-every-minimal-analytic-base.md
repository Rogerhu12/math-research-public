# Three distinct poles force the cyclotomic tower in every minimal analytic base

**Theorem (proved).** Suppose that the original non-CM exceptional pair has nonintegral $j$ and that $A/\mathbf Q$ is a Galois base of dimension three with solvable Lie algebra as in the [minimum dimension theorem](R2119-the-minimum-analytic-base-and-uniform-obstructions-over-every-inert-quadratic-direction.md). Assume that $VA/A$ admits an infinite unramified quotient split completely at $p$. Write $G=\operatorname{Gal}(A/\mathbf Q)$ and $\mathfrak g=\operatorname{Lie} G$.

If there are at least three **distinct rational** denominator primes, then:

1. $A$ contains the cyclotomic $\mathbf Z_p$-extension of $\mathbf Q$.
2. $\mathfrak g'$ is a line. The action on this line is the cyclotomic character times a finite character.
3. The global action on $\mathfrak g/\mathfrak g'$ is the sum of the trivial character and a finite odd character $\eta$ of order dividing $p-1$. Its restriction at $p$ is the unramified quadratic character. Over the cyclic field cut out by $\eta$, the base contains a $\mathbf Z_p$-extension with that conjugation action.

More precisely, if $\dim\mathfrak g'=2$, the base cannot contain the cyclotomic $\mathbf Z_p$-extension. In this case $A$ contains an imaginary quadratic field $J$ inert at $p$ and its anticyclotomic $\mathbf Z_p$-extension. Every pole splits in $J$ and there are at most two of them. The assertion is conditional on the original pair and the infinite relative quotient, with no assumption about the number of other primes ramified in the base.

## 1. Two facts about additive characters

The action on $\mathfrak g/\mathfrak g'$ has finite image since its differential is zero. Any linear functional on that quotient invariant under an open subgroup $H$ of $G$ integrates to a continuous additive character on $H$ with values in $\mathbf Q_p$. Indeed integrate by logarithm on a sufficiently small open normal uniform subgroup of $H$, where the bracket terms vanish after applying the functional. Then use transfer divided by the finite index: on the normal subgroup the transfer is the sum over conjugates and every summand gives the same value. Uniqueness follows since a character with zero differential has finite image and is zero. In particular equivariance of such a functional on a normal subgroup passes to its integral. A nonzero integral has image isomorphic to $\mathbf Z_p$ by compactness.

Every global additive character over $\mathbf Q$ is proportional to the logarithm of the cyclotomic character by Kronecker–Weber. A nontrivial finite character acting on a line quotient of $\mathfrak g/\mathfrak g'$ must be odd if the line is defined over $\mathbf Q_p$. Otherwise its fixed field is totally real abelian, and the preceding integration gives a noncyclotomic $\mathbf Z_p$-extension of this field. This contradicts Leopoldt for abelian fields (A. Brumer, *On the units of algebraic number fields*, 1967, Theorem 2). Explicitly the group of local principal units above $p$ has rank the degree, the closure of global units has rank one less, and a $\mathbf Z_p$-extension is unramified away from $p$. Class field theory leaves only the cyclotomic direction. The line quotient statement here uses a functional with values in that line, equivariant for the indicated character.

At a pole $q$ let $Y_q$ span the inertia Lie algebra. For an arithmetic Frobenius lift $\sigma_q$ one has $\operatorname{Ad}(\sigma_q)Y_q=qY_q$, as in the minimum dimension theorem. Thus $Y_q\in\mathfrak g'$ because the action on the abelianization is finite. Equivalently after taking a sufficiently small positive power and a logarithm, $Y_q$ is an eigenvector for an adjoint operator with nonzero eigenvalue a positive integral multiple of $\log_p q$. Here $\log_p q\ne0$ since a positive rational prime different from $p$ is not a root of unity.

## 2. Derived line

Suppose $\dim\mathfrak g'=1$. The logarithm of the action on the line gives a global additive character. Comparing on $\sigma_q$ shows its coefficient relative to the cyclotomic logarithm is exactly one. This proves assertions 1 and 2 in this case, since the kernel of the logarithm on $\mathbf Z_p^\times$ is finite.

The decomposition Lie algebra $\mathfrak d$ at $p$ has two independent additive quotients, cyclotomic and local anticyclotomic, by the required local inclusion. Its map to $\mathfrak g/\mathfrak g'$ is surjective. Indeed if $\dim\mathfrak d=2$ then it is abelian, and cannot contain $\mathfrak g'$ since the action on this line has nonzero differential on $\mathfrak d$. For $\dim\mathfrak d=3$ surjectivity is immediate. Thus the two-dimensional global abelianization restricts under local conjugation to the trivial and unramified quadratic lines. Globally it has the trivial quotient from the cyclotomic logarithm and a one-dimensional complement by finite semisimplicity. The latter gives $\eta$, which is odd by §1, with values in the torsion of $\mathbf Q_p^\times$. Integrating over its kernel proves assertion 3.

## 3. Two-dimensional derived algebra

The abelian case is impossible at a pole and solvability excludes $\mathfrak g'=\mathfrak g$. In the remaining case $\mathfrak n=\mathfrak g'$ has dimension two and is abelian. Indeed if it were nonabelian, in a basis $U,W$ with $[U,W]=W$ all derivations of $\mathfrak n$ have image in the line of $W$, by applying the derivation to the bracket. This would give $\dim\mathfrak g'\le1$. Hence for a lift $X$ of a basis of $\mathfrak g/\mathfrak n$, the endomorphism $B=\operatorname{ad}(X)|_{\mathfrak n}$ is invertible since its image generates $\mathfrak n$.

Write $\xi$ for the finite character on $\mathfrak g/\mathfrak n$. It cannot be trivial. Otherwise by §1 the abelianization supplies the cyclotomic logarithm. The algebra $\mathfrak d$ at $p$ then has independent cyclotomic and anticyclotomic quotients and cannot be all of $\mathfrak g$. Being two-dimensional it must be abelian. But it contains an element nonzero modulo $\mathfrak n$ and meets $\mathfrak n$ nontrivially, impossible by invertibility of $B$.

Conjugating $B$ by any group element on $\mathfrak n$ multiplies it by $\xi$ of that element. Taking determinants gives $\xi^2=1$. By §1 this cuts out an imaginary quadratic $J$, and integration yields its anticyclotomic $\mathbf Z_p$-extension. No cyclotomic $\mathbf Z_p$-extension can be in $A$ since it would supply an invariant functional. The restriction of the integrated character to a decomposition group over $J$ above $p$ has open image, by class field theory: inertia there is infinite at some prime over $p$ and hence at all by conjugation. Therefore $\mathfrak d$ projects onto $\mathfrak g/\mathfrak n$. The kernel of that projection on $\mathfrak d$ is its derived algebra, since the restriction of $B$ to this invariant kernel is invertible. As the local projective quotient supplies the unramified quadratic conjugation action on its anticyclotomic line, $\xi$ must restrict to exactly that character. In particular $p$ is inert in $J$.

At each pole inertia is in the kernel of $\xi$ since any inertia element fixes $Y_q$ and conjugates $B$ to $\xi B$ while $Y_q$ has a nonzero $B$-eigenvalue. The eigenvalue assertion follows from the small power of Frobenius in §1, whose adjoint differential on $\mathfrak n$ is a scalar multiple of $B$. Frobenius itself preserves the same eigenline, so the identical argument gives $\xi(\sigma_q)=1$. Thus $q$ splits in $J$.

## 4. Three split Frobenius values

Normalize the integrated anticyclotomic character $\ell$ by $d\ell(X)=1$. The eigenvalues of $B$ are $\lambda,-\lambda$, since $B$ is conjugate to $-B$ and invertible. By taking powers of each Frobenius in a logarithm neighborhood as above, then dividing by the power, we get
$$
                    \log_p q=\pm\lambda\,\ell(\sigma_q).
$$
Choose the prime $\mathfrak q$ above each $q$ so the same sign holds throughout, using conjugation in $J$. Let $h$ be the class number of $J$, choose $\mathfrak q^h=(\alpha_q)$, and fix an embedding at $p$. By reciprocity there is a common nonzero scalar $c\in\mathbf Q_{p^2}$ such that
$$
                \ell(\sigma_q)=c\log_p(\alpha_q/\bar\alpha_q).
$$
Indeed on the local units at $p$ an additive minus character is proportional to the difference of the logarithms of the two embeddings. All other finite local unit groups contribute zero, and principal ideles give the displayed identity with the common factor of $h$ and the reciprocity sign absorbed into $c$.

For three different primes form the matrix with columns
$$
                 \begin{pmatrix}
                      \log_p q\\ \log_p(\alpha_q/\bar\alpha_q)
                   \end{pmatrix}.
$$
It has rank one. Its columns are independent over $\mathbf Q$ by the first row and unique factorization of rational numbers. Its two rows are independent over $\mathbf Q$ since conjugating at $p$ fixes the first and negates the nonzero second. This contradicts the $p$-adic six exponentials theorem, in the form of the $2$ by $3$ case of [S. Dasgupta, *Ranks of matrices of logarithms of algebraic numbers, I*, 2023, Theorem 5.1](https://msp.org/ent/2023/2-1/ent-v2-n1-p05-p.pdf). Indeed $1<6/5$ and the forced zero block must contain an entire row or column. This proves the assertion.
