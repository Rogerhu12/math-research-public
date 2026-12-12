# One inertia class carries the marked principal series through arbitrary cubic conductor products

**Theorem (proved).** Fix $C>0$. Let $K=\mathbf Q(\sqrt{-3})$, $p\equiv2\bmod3$ sufficiently large, and put $n_*=(p+1)/3^{v_3(p+1)}$. There is a positive-density Chebotarev class $\mathcal S_p$ of rational primes $q\equiv1\bmod 3p$, independent of the initial conductor and the character, with the following property.

Use a ring class character $\theta$ of order prime to $p$ with ring exponent one at $p$. Its local angular order has prime-to-three part $d_*>2$. At the two low places use one of the types:

* Three unramified for the character, with the marked period at level $9p^2$ of [the ternary period theorem](R2119-marked-periods-at-the-ramified-ternary-quotient-with-a-large-p-angle.md). Here allow ring exponent at two bounded by two.
* Ring exponent $a=1$ or $2$ at three, with the character at two unramified or nontrivial tame cubic, using respectively level $18p^2$ or $36p^2$ as in [the wild ternary theorem](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md).

Suppose the conductor away from $6p$ is
$$
              c=c_0\prod_{q\in U}q,\qquad
       c_0\le(\log p)^C,\quad U\subset\mathcal S_p,\quad
       (c_0,\prod_{q\in U}q)=1,
$$
where $U$ is an arbitrary finite set, and $\theta$ has order three on local units at every $q\in U$. Then at **some one** $\alpha$ of order $p-1$ there are
$$
                            \gg_C\log p/\log\log p                    \tag{1}
$$
distinct complex systems of the prescribed types with nonzero $L(F/K,\theta,1)$. They satisfy the corresponding joint Mordell–Weil vanishing. The only restriction on $n_*$ is the possibility of $d_*>2$. No bound on $\#U$ or on the sizes of its primes occurs. In the applications with $\theta$ built from large actual rotations, index at most $108$ at $p$, $n_*>216$ suffices for this order test.

## 1. The Frobenius class

Fix an inertia subgroup at $p$. Choose $\tau$ mapping by local reciprocity over the unramified quadratic field to a generator of the projective residue unit quotient $T$ of order $p+1$ (equivalently choose an inertia lift of this generator in the abelianized local group). Use
$$
                                  g=\tau^{p-1}.
$$
Take the finite Galois compositum over $\mathbf Q$ of the ring class fields of conductors $pb$ with $1\le b\le p$, $(b,p)=1$, the cyclotomic field of order $3p$, and the semisimple residual fields at all places over three for all weight-two new systems of the three types above and primitive $\alpha$. Define $\mathcal S_p$ by the conjugacy class of the image of $g$ in this compositum, discarding the ramified primes and primes at most $p$. This class has positive density by Chebotarev. The cyclotomic projection is trivial. In fact the inertia projection of $g$ on any prime-to-$p$ ring class level is trivial and on the $p$ factor is the chosen generator to the power $p-1$, up to inversion and global units.

On the characteristic-zero three-adic representations of the stated systems the inertia pair at $p$ is $\alpha,\alpha^{-1}$, with zero monodromy by the regular principal series. Thus $g$ acts trivially. In particular every $T_q$ for $q\in\mathcal S_p$ has all its eigenvalues congruent to $2$ at every chosen place over three, by the trace property of the modular Galois representations. This uses the actual prime-to-coefficient local compatibility at $p$, as in the residual-field argument of [the split conductor theorem](R2119-excluding-arbitrarily-many-split-conductor-primes-from-one-frobenius-class-at-every-full-inertia-level.md).

Let $\chi$ be the prime-to-three part of $\theta$, and use bars for reduction at a fixed place over three. Its conductor divides $pb$ for $b\le 4c_0$ in the first case and $b\le c_0$ in the second: at the ramified three the unit quotient has only three-power finite quotients. For $q\in\mathcal S_p$ and a prime $\mathfrak q$ above it, $z_q=\bar\chi(\mathfrak q)$ is nontrivial because its order is $d_*/\gcd(d_*,p-1)>1$. Characteristic three preserves that order. Consequently
$$
                           2-z_q-z_q^{-1}\ne0 .                     \tag{2}
$$

## 2. An integral Fourier model

Use the class-number-one model of the cited period proofs for the definite algebra ramified at three in the first case and two in the second. Put $b_0=2^{a_2}c_0$ in the first case, $a_2$ the actual two-exponent, and $b_0=3^{a-1}c_0$ in the second. The base order conductor in the marked sum at auxiliary integer $r>1$, $(r,6p)=1$, is $b_0r\prod_{q\in U}q$. Let $H$ be the maximal order units modulo signs. In the Fourier formula for $W_r$ **multiply out** the averaging factor $1/|H|$, and use the angular function with values roots of unity, without a square-root normalization. When a ternary unipotent line is present, take the vector $(1,\zeta_3,\zeta_3^2)$ in the augmentation lattice. As in [the wild-mark residual comparison](R2119-both-original-wild-cubic-marks-and-arbitrarily-many-factors-of-the-actual-eisenstein-conductor-primes.md), remove the common marked fibre size in characteristic zero before reducing: the projection from each base class is its phase times the translated local eigenvector. The factors removed are the same for all these $r$ because $b_0r>1$ eliminates extra global units. Call the resulting integral vectors $Z_r$. They lie in the tensor of the local representation lattices, invariant under the combined $H$ action. This lattice uses the function model at $p$, a root-of-unity residue character at the division prime when marked, and the augmentation lattice at the split three when marked.

Here is the integral Hecke action on this model. For a good prime $q$ the norm-$q$ elements of the maximal order modulo signs form a set with $q+1$ free left unit orbits and as many free right unit orbits, by principality and the enumeration of local lines. Use the convention of inverses for all the elements if appropriate to the ideal action. If $a_i$ represent the left orbits and $b_i$ the right orbits, then in the retained representation $\pi$ on the tensor
$$
             P_H\sum_i\pi(a_i)=\sum_i\pi(b_i)P_H,\qquad
                      P_H=|H|^{-1}\sum_{h\in H}\pi(h).
$$
Indeed clearing $|H|$ gives the same full sum. These are the Fourier images of the $q+1$ neighbours, so on invariant vectors the Hecke action is given by the integral sum on the right without $P_H$. It preserves the intersection lattice of the invariant space, which is saturated in the tensor. Its characteristic-zero spectrum consists only of the indicated systems by the local type computations and multiplicity one. In particular the regular principal type excludes norm characters. Hence (2) gives invertibility of $T_q-z_q-z_q^{-1}$ on the reduction of this invariant lattice. This reasoning makes no division by $|H|$ after reduction.

## 3. Removing the extra primes

In the formula for the reductions of $Z_r$ all scalar phases of $\theta$ reduce to those of $\chi$. The transported ternary vector, when present, reduces to $(1,1,1)$ regardless of the transport, and the dyadic cubic residue character reduces to one. The faithful residue character of order four at the division prime three in the first case is retained throughout. At $p$ the angular function reduces with character of order $d_*$. Thus the same reduced sum makes sense with any subset $U'$ of the extra primes, using base order $b_0r\prod_{q\in U'}q$ and $\bar\chi$. There is no need to impose primitivity of the smaller level on this residual sum. In particular the local unit action on the retained vector cancels the change of phase under a change of representatives: this holds by reduction of the marked stabilizer identity, and at any removed prime $\chi$ is unramified and the level there is spherical.

Take $r$ prime to all the extra primes. The split neighbour identity on these sums gives
$$
            Z_r(U'\cup\{q\})=(T_q-z_q-z_q^{-1})Z_r(U')               \tag{3}
$$
over the residue field for $q\in U\setminus U'$. To see it directly, the two horizontal neighbours act by $\mathfrak q,\overline{\mathfrak q}$, giving the indicated scalar. The other $q-1$ neighbours give the entire descending fibre over each base class, counted once since the coarse order has only the two central units. Their phases are identical along the fibre before transporting the retained markings, by unramifiedness of $\chi$ there. Use compatible local representatives, with the components at marked primes unchanged. This is an identity of unnormalized $H$ sums by the full-sum identity in §2. The intermediate vectors belong to the reduction of the invariant lattice: the sum over $H$ is the reduction of an integral orbit sum of arbitrary lifts of each term. Thus (3) carries simultaneous independence for any list of these $r$ from the empty set to $U$.

## 4. Independent columns at the initial conductor

Use $k=\lfloor c_C\log p/\log\log p\rfloor$ distinct $r>1$ prime to six and $\le 6k+1$. They are smaller than all the extra primes. In the unnormalized reduced sum for $U'=\varnothing$ there are $s_r=|H|h_{b_0r}\ll_C(\log p)^{C+3}$ terms per $r$ by the class number formula. At $p$ the terms are translates of the angular function in the homogeneous model, hence precisely those of [the determinant theorem](R2119-isolating-a-determinant-in-characteristic-three-at-the-marked-principal-series.md), using inverse matrices for the translates. The remaining phases are nonzero and independent of $\alpha$. For the ternary augmentation factor use any one of the three coordinates, all equal after reduction. All oriented zeros are distinct across this full list by the integral optimal-embedding calculation of [ordered pole separation](R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p.md): $3b_0^2rs<p^2$, and the stabilizers modulo signs are trivial. This verification concerns the initial list only.

The determinant theorem gives a single primitive residual $\alpha$ with $k$ independent vectors, by taking $c_C$ sufficiently small. It lifts to a primitive complex character since $3\nmid p-1$. Independence persists by (3) and hence lifts to characteristic zero for the original $Z_r$. All of these lie in the Hecke span of the actual period vector, by the lattice recursion in the two period proofs, including when $r$ shares a factor with $b_0$. At a fixed local line each system contributes at most one dimension. This proves (1) by the same Waldspurger and joint Selmer comparisons as in those proofs. Only the mod-three comparison uses an imprimitive character. The characteristic-zero conclusion is at the original finite-order character with every ramified prime retained.
