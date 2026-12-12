# Integrality through unbounded ternary conductors with a polynomial initial factor

**Theorem (proved).** Use any of the actual characters of [the ternary direction theorem](R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor.md) or [the wild ternary theorem](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md), with their respective local hypotheses, in particular the actual $K=\mathbf Q(\sqrt{-3})$. Write $c$ for the conductor away from $6p$. Let $n_*=(p+1)/3^{v_3(p+1)}>216$ and use the same $\mathcal S_p$ as in [the inertia class theorem](R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products.md). Delete from $c$ every prime in $\mathcal S_p$ with local unit character of order three, leaving $c_0$. For every fixed $\varepsilon>0$ and all sufficiently large $p$,
$$
        c_0\le p^{1-\varepsilon}\quad\Longrightarrow\quad
        J\in\mathbf Z,\qquad
        1+h(J)\ll p^2\{\log(2c_0)+\log\log p\}.                      \tag{1}
$$
Thus along nonintegral actual pairs in any of these branches, the remaining factor still satisfies $c_0\ge p^{1-o(1)}$, with **no** upper bound on the product removed. The integrality applies also to poles of orders divisible by $6p$, which contribute nothing to these conductors. The restriction on $n_*$ omits at most $O(\log X)$ integers $p\le X$, by writing $p+1=3^e n_*$.

There is a version with no prescribed Frobenius class. One may delete any set of primes of local unit character order three, larger than $10\log p$, for which on all the primitive principal-series systems of the indicated level and at the chosen joint place above three one has
$$
               a_q(F)\not\equiv b_q\pmod{\mathfrak l},
  \qquad
  b_q=
  \begin{cases}
   \bar\chi(\mathfrak q)+\bar\chi(\mathfrak q)^{-1}, &q\text{ split in }K,\\
   0,&q\text{ inert in }K.
  \end{cases}                                                      \tag{2}
$$
Here $\chi$ is the prime-to-three part of the actual $\theta$. In (2) take one fixed embedding for $\chi$ and include all complex embeddings on the newform side. One need not verify (2) separately for conjugate choices of the actual angles.

## 1. The larger initial factor

At two in the unramified-at-three construction the character on units is a product of cubic characters and the actual rotation, whose inertia is cyclic of order at most three. Its quadratic part, if present, is unramified on rational units. In fact the only possible quadratic part comes from projective inertia of order two. To avoid any assumption about its conductor we allow a fixed power of two in the proof below. Any quadratic character of the unramified quadratic extension at two is trivial on $1+8\mathcal O_{K,2}$ by the local square criterion, and the cubic part is tame. Thus the auxiliary two-factor in the base conductor is at most eight. The proof of the inertia class theorem with this bound in place of four is identical: use $b\le8c_0\le p$ in the defining family of ring fields, and include this two-factor in every optimal lattice. The other two constructions have the given levels at two. The local order at $p$ is at least $(p+1)/108$ and divides $p+1$, so its prime-to-three part is at least $n_*/108>2$.

Put
$$
               L_0=\log(2c_0)+\log\log p,\qquad
               k=\max\{1,\lfloor c_1\log p/L_0\rfloor\}
$$
with $c_1>0$ a sufficiently small absolute constant. At the initial conductor use the first $k$ integers $r>1$ prime to six as in §4 of the inertia class theorem. These are $\le6k+1$, so no removed prime divides them. The number of terms in each column is at most $C c_0 k\log(2c_0 k)$ and the oriented separation holds since $3(8c_0)^2(6k+1)^2<p^2$. For $k\ge2$ the logarithm of $k!\prod s_r$ is at most $C'kL_0$, with an absolute constant. Thus it is at most $(\log p)/2$ for small $c_1$. When $k=1$ the same product is $O(c_0\log(2c_0))\le p^{1-\varepsilon+o(1)}$. In either case condition (1) of [determinant isolation](R2119-isolating-a-determinant-in-characteristic-three-at-the-marked-principal-series.md) follows. This gives $k$ independent columns at the initial conductor for a single primitive $\alpha$.

For the class $\mathcal S_p$ the integral Hecke comparison in §§1–3 of the inertia class theorem now applies unchanged. More generally (2) is exactly the needed invertibility on the reduction of the invariant lattice by its characteristic polynomial. In the inert case all $q+1$ neighbours descend, giving $T_q$ with no horizontal correction. In both cases local unit order three implies conductor exponent one and the reduced character is unramified there. This proves (1) of that theorem with multiplicity $t\ge k$ for one pair at the actual conductor. There is no need to use the determinant argument at that large conductor.

## 2. Simultaneous support on the actual markings

The $k$ distinct complex systems just obtained have the rank-zero property at this one pair. Take simultaneous Galois conjugates in the rational Mordell–Weil module. For any primitive $\alpha'$ and any unit exponent of the shift of length $\operatorname{lcm}(3,d)\mid p+1$, one automorphism carries the type and angle to that pair, since $\mathbf Q(\zeta_{p-1})$ and $\mathbf Q(\zeta_{p+1})$ are disjoint. A binary sign outside the shift is rational. Distinct systems stay distinct, and rank zero is preserved by conjugation. Consequently the lower bound $t\ge k$ holds at every required pair even though the residual separation was done only once.

The short operator, visible ternary frequency and two logarithms of the two cited marking theorems use only this good count. They do not use the size of the conductor for torsion killing: every lift of Frobenius inert in $K$ squares to the identity on the low dihedral fields and on the projective field, and the possible extra sign has exponent two. At the finite pole nothing requires the toric lattice to be integral at that pole. It has already supplied a characteristic-zero vanishing statement. This proves integrality and
$$
                           1+h(J)\ll p^2\log p/k ,
$$
which gives (1). The current bound still exceeds the order $p^2$ lower bound at fixed $K$, even when $c_0=1$.
