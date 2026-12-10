# All but boundedly many full weights, including the projective rotation

**Proved.** Let $E/\mathbf Q$ be non-CM, $p>37$ an actual nonsplit-normalizer prime, $C=\mathbf F_{p^2}^\times$ the actual Cartan and $Z=\mathbf F_p^\times$. No height or integrality assumptions are imposed. There is an effective absolute $D_0$ such that for **every** character $\phi$ of $C$ of order $D>D_0$ the following detection holds. Write $\alpha=\phi|_Z$, and $S$ for

* an odd-central cuspidal spin of $\mathrm{GL}_2(\mathbf F_3)$ if $\alpha$ is odd;
* the two-dimensional standard representation of the pair partitions of the four three-lines if $\alpha$ is even.

In the first case the choice of spin can depend on the weight. In the second case $S$ is the same fixed finite type, even when its pullback to the original Galois group splits. There is a weight-two newform of exact level $9p$, with character respectively $\alpha\chi_{-3}$ or $\alpha$, supercuspidal at 3, for which the block with $p$-weight $\phi$ and three-type $S$ has nonzero logarithmic detection. When $\alpha$ is not of exact order two, one may require this form to be non-CM. For a conjugation-fixed weight the block may be a one-dimensional normalizer constituent of the induction. The order condition removes at most $\sum_{i\le D_0}\varphi(i)$ full weights independently of $p$.

In particular for **every** character $\lambda$ of $C/Z$ of order $>D_0$ we may take $f$ with **trivial** character, new of level $9p$, and obtain
$$
  \operatorname{loc}_\ell H^1_f\left(\mathbf Q,
              V_\ell(f)\otimes U_\lambda\otimes T_3\right)\ne0       \tag{1}
$$
at every auxiliary embedding, where $U_\lambda=\operatorname{Ind}_K^{\mathbf Q}\lambda$ and $T_3$ is the actual pair-partition standard representation. Both finite factors are self-dual. This specifies every sufficiently high-order projective character without using a compensating nontrivial central character.

## 1. Use the entire torsor

In [the two-order theorem](R2119-both-character-orders-on-the-original-integral-or-nonintegral-point.md) the two operators act through $ZT$. Instead use the regular $C$-set of nonzero vectors itself. On the curve $Y$ of [the small-divisor theorem](R2119-a-uniform-small-divisor-theorem-for-the-original-marking-by-hecke-at-five.md) there is no $p$-pairing index: every nonzero vector is on the same component once the three-basis is fixed. On that set apply the integer operator
$$
          P=\left(\sum_{i=0}^{(p^2-1)/D-1}a^{Di}\right)
                       \prod_{r\mid D,\ r\ {\rm prime}}(1-a^{D/r}),
                    \qquad C=\langle a\rangle .
$$
It retains precisely the weights of order $D$. All of them have the same scalar parity, since they are coefficient conjugates. Use $Q$ from the two-order theorem at three for odd parity. For even parity use 48 times the central idempotent of the standard pair-partition representation. The latter is the only even-center irreducible type with no upper-unipotent invariants by [the even resolvent theorem, §1](R2119-the-even-resolvent-and-positive-zeros-through-the-tame-order-four-obstruction.md). It has integral character supported on the special-linear subgroup, as a determinant-minus element acts on the partitions by a transposition.

For a single marking $x$ the divisor $B=PQ[x]$ is nonzero by regularity and matching parity, and has degree zero on its component since $D>1$. With $c$ the maximum of the two fixed absolute coefficient sums at three we have
$$
              \deg B^+\le c(p^2-1)2^{\omega(D)}/D .
$$
Choose $D_0\ge 24$ such that $36c\,2^{\omega(D)}/D<84/800$ for $D>D_0$. This is effective, for example by $2^{\omega(D)}\le4\sqrt D$ after separating two and three.

## 2. A non-CM filter of constant cost

In fact $[T_2B]$ has infinite order. Use the proof of the small-divisor theorem on $B'=T_2 B$, which is defined over the same field as a whole divisor. The three two-quotients have potentially good reduction at five; the pointwise congruence there applies to every term. The field, the formal kernel bound and the components are unchanged in the argument (the two-quotient interchanges the components). The positive degree of
$$
              T_5B'-\sigma B'-5\langle5\rangle\sigma^{-1}B'
$$
is at most $36\deg B^+$, below the gonality. The positive-correspondence term $T_5T_2B$ involves the degree-ten cyclic quotients, each with its unique intermediate two-quotient. Distinct kernels again give nonisomorphic target curves by the non-CM endomorphism argument, with bijective action on the markings. No such target can coincide with a two-quotient, since composing the two isogenies through such an isomorphism would give an endomorphism of degree twenty. Thus the divisor is nonzero, proving the assertion. No Galois labels at 2 or 5 have been appended.

## 3. Identifying the systems

As in §§2–3 of the two-order theorem take a nonzero logarithmic pairing on $[T_2 B]$. The operator $T_2$ commutes with the label operations on the target. Its eigenvalue in the detected system must be nonzero, and that same system detects $[B]$. At three the argument using a line fixed by $\operatorname{diag}(-1,1)$ applies also to the even type: the transposition has a fixed line and its translates span. Conjugation gives invariance under $K_1(9)$ in a new frame. To see directly that the exponent is exactly two and the type supercuspidal in either parity, recall that a principal series with principal-congruence invariants has both inducing characters trivial on the first principal units, by restriction to the maximal compact and Iwasawa decomposition. Its finite module is the induction of the two residue characters. All its irreducible constituents have upper-unipotent invariants: by finite Frobenius reciprocity each admits the corresponding Borel quotient, and averaging over the unipotent is exact. The same argument works for a special representation, a subquotient of a principal series, since compact invariants are exact in characteristic zero. Neither retained type can occur. A supercuspidal has exponent at least two.

At $p$ a nontrivial $\alpha$ gives exact exponent one as before. With trivial $\alpha$ the only possible lower level would be 9 with trivial character, where the genus is zero (index 12, four cusps and no elliptic points). Hence the form is new of level $9p$, and for trivial center it is Steinberg up to unramified twist at $p$. Such a form is not CM. For $\alpha$ of order greater than two the principal-series ratio at $p$ excludes a ramified quadratic inducing field there. As in the even resolvent theorem only $\mathbf Q(\sqrt{-3})$ could remain; two is inert in it, contradicting the nonzero $T_2$ eigenvalue. For order two no non-CM assertion is needed.

Finally the rational lift maps to level $9p$ and the canonical adjustment are those of the two-order theorem. Every change of $p$-vector can be realized by an individual determinant-one change on the full basis for this adjustment, even though the whole Cartan need not preserve the full Weil pairing. The weights on the map labels are selected by the genuine $C$ action on the vector set. One survives with order $D$. All characters of $C$ of this exact order are coefficient conjugates, so one can prescribe $\phi$ by the same conjugation of maps and inverse change of finite embedding. Transport of the nonzero logarithm proves (1), since a character of the projective group has inverse as its Frobenius conjugate and its induction is self-dual.

This is columnwise detection. The claim concerns at least one form for each specified column, not simultaneous detection on every form.
