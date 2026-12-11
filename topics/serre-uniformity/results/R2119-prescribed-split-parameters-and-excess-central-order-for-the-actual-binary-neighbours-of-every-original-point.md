# Prescribed split parameters and excess central order for the actual binary neighbours of every original point

**Proved.** Let $E/\mathbf Q$ be non-CM at an exceptional prime $p>37$, with projective field $L$, full nonsplit normalizer $N$, rotations $T$ and quadratic field $K=L^T$. Let the actual two-division field $L_2$ have group $S_3$ with standard representation $V$ and quadratic field $D\ne K$. There is **no pole or contact assumption**, and $J=j(E)$ need not be a cube. For an order $a$ write $h(a)=a/2^{\omega(a)}$.

Prescribe a split diagonal character $\alpha$ of order $r>4$ and a rotation character $\nu$ of order $m>4$. Put $U=\operatorname{Ind}_K^{\mathbf Q}\nu$. If $h(r)h(m)>C$ for an absolute constant, there is a non-CM normalized weight-two newform $f$ of trivial character, exact level $p^2$ and the **given** regular principal parameter at $p$, such that
$$
         \operatorname{Hom}_{G_{\mathbf Q}}\left(
          U\otimes V,\ A_f(LL_2)\otimes_{K_f,\iota}\mathbf C\right)\ne0
                                                                   \tag{1}
$$
at the indicated coefficient embedding (tensoring rationally first). The representation $U\otimes V$ is irreducible. Moreover:

* If $D$ is imaginary, $L(f\otimes U\otimes V,s)$ has order at least two at $1$.
* If $D$ is real then either this conclusion holds or $L(f\otimes U,s)$ has order at least three at $1$.

The respective signs are $+1$ and $-1$. Thus for each original point as above there are $\gg p^2$ pairs of specified finite type and rotation induction giving analytic excess, even for integral $J$. The form within a type may depend on the rotation. At a pole [the individual binary-neighbour theorem](R2119-excess-analytic-order-at-every-prescribed-regular-principal-form-using-the-actual-binary-neighbours-of-a-pole.md) gives many rotations for each preassigned Hecke member.

## 1. The old space at two

On the projective full $p$-marking with all of the binary marking the deck group is $G\times S_3$, $G=\mathrm{PGL}_2(\mathbf F_p)$. For a three-cycle $c\in S_3$ the central operator $2-c-c^{-1}$ is three times the standard projector. On the unramified local system it selects the augmentation of the three-point permutation type, corresponding to the three old maps from the binary neighbours. But the Steinberg representation at two has the very same finite standard type. Using this projector alone would allow a new contribution at level $2p^2$.

We therefore work on the target with level only at $p$. Fix the three points $y_i$ on the full projective $p$-curve $Y$ by quotienting $E$ by each of its lines in $E[2]$ and transporting the original $p$-marking by the corresponding degree-two isogeny. Each lies in the same geometric component, since the pairing multipliers are all two. Write $Z=[y_1]-[y_2]$. Its formal span on the source directions is the standard representation, with arithmetic action through the true $E[2]$ and no level at two on $Y$.

For $0\ne A\in\mathbf Z[G]$ one has
$$
                     A Z\text{ torsion in the Jacobian}
                       \ \Longrightarrow\ \|A\|_1\gg p^3.          \tag{2}
$$
Apply [the two Frobenius corrections, §3](R2119-a-uniform-integral-relation-bound-on-arbitrary-projective-markings-by-two-unramified-hecke-correspondences.md) with $r_0=5,s_0=7$ to this difference. The highest degree is now $70$. The two original kernels at two give disjoint sets of cyclic degree-$70$ kernels, and all other terms have degrees $2,10,14$. The rank-one geometric Hom argument gives disjoint support. Both Galois lifts can permute the binary directions, but only terms of lower degree involve these lifts. The resulting principal divisor has norm $\le 8(5+1)(7+1)\|A\|_1$ if $AZ$ is torsion. Each geometric component of $Y$ has index $p(p^2-1)/2$, proving (2).

## 2. Prescribing both finite characters

Write $B=P\rtimes S$ for a Borel in $G$, with $P$ the upper unipotent and $S$ the split torus. For a cyclic group $C_0$ with generator $t$ and $a\mid|C_0|$, put
$$
               b_a(C_0)=\left(\sum_{z\in C_0[|C_0|/a]}z\right)
                               \prod_{\ell\mid a}(1-t^{a/\ell}),
$$
where the product runs over primes. This selects exactly the characters of order $a$, with norm at most $|C_0|/h(a)$. Take
$$
              A=\left(\sum_{v\in P}v\right)b_r(S)b_m(T).
$$
It is nonzero since $P\times S\times T\to G$ is bijective, and its norm is bounded by $p(p-1)(p+1)/(h(r)h(m))$. Thus $AZ$ has infinite order by (2). Expanding the two cyclic idempotent sums shows a nonzero projection at some pair of orders $r,m$. The pairs form one rational coefficient orbit since $\gcd(r,m)\mid2$. Hence the requested pair has nonzero image. By Frobenius reciprocity the left Borel factor can only see the principal series of $\alpha$. The rotation projector acts first, directly on the marked neighbour difference. This is the two-sided argument of [the prescribed split-parameter theorem](R2119-every-large-split-parameter-at-every-original-rotation-with-exact-reflection-and-cubic-choices.md).

Since the target $Y$ has only the projective $p$ level, a surviving newform has trivial central character and exact level $p^2$. The parameter order excludes CM by the ramified quadratic conductor argument of the individual binary-neighbour theorem. To see the actual arithmetic constituent, the family of equivariant maps from the dual $p$-type evaluated on the three directions gives a linear map on the tensor product of that dual type and the augmentation of the three directions. Arithmetic Galois acts on the two factors by the original projective image and the permutation of the directions, since quotient isogenies transport the given markings functorially. The $T$-pair is one copy of $U$, and $U\otimes V$ is irreducible by the index-two intersection argument in §2 of the individual theorem. This proves (1). Its §3 proves both conclusions about analytic orders; the pole in that paper was needed only for the arithmetic nonzero component, now supplied by (2).

The number of pairs follows by taking unbounded orders on the two cyclic groups and accounting for inversions. The case $D=K$ would permit a decomposition of the tensor induction into two separate dihedral factors and is not included.
