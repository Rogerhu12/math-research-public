# A full projective marking with cubic gonality and the same CM field

Keep the actual exceptional curve, $p>37$, $K$, $M$, $M'$, $H$, $b$, $m$ and $t=b h_K/w_K$ of [the prime-level rotation theorem](R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet.md). In particular $M'\subset H$ has cyclic degree $m=(p+1)/b$ over $K$, is totally ramified there at $p$, and $[H:M']=t$. Set
$$
                   G=\operatorname{PGL}_2(\mathbf F_p),\qquad
              G^+=\operatorname{PSL}_2(\mathbf F_p).
$$

**Theorem (proved).** There is a connected modular curve $Y/\mathbf Q$ geometrically isomorphic to one full-level component $X(p)$ and a maximal-order CM marking $y$ with $K(y)=H$ on it. Write $D=\operatorname{Tr}_{H/M'}y$ and $\gamma(Y)$ for geometric gonality.

1. If $12t<\gamma(Y)$, some nonquadratic character of the actual quotient $\operatorname{Gal}(M'/K)$ has nonzero projection of the CM orbit in $\operatorname{Jac}(Y)(M')\otimes\overline{\mathbf Q}$, with any degree correction by an invariant divisor in rational coefficients. One may prescribe that its order be divisible by the full $\ell$-part of $m$ for any one prime $\ell\mid m$ with that part greater than two.
2. For any $d\mid m$, $d>2$, all characters of exact order $d$ have nonzero projection if
$$
                 6\cdot2^{\omega(d)}(m/d)t<\gamma(Y).
$$
In particular the first assertion applies when $h_K=o(p^3)$, and one can take $d=m$ for $h_K\le p^{3-\varepsilon}$ with any fixed $\varepsilon>0$ and all sufficiently large $p$.

These are assertions about nontorsion CM projections for the actual Artin characters. In contrast to prime level the possible Hecke factors now include forms of level $p^2$. No rank theorem on a multiple copy of a local representation is assumed.

## 1. The field of a full marking

The curve of all projective bases (a basis modulo common scalars) has two geometric components distinguished by the squareclass of the Weil pairing exponent. Use its usual rational moduli model. The group $G$ acts on the marking, with $G^+$ preserving the two components. Let $\iota$ be an involution in $G\setminus G^+$. For instance take the class of an invertible trace-zero matrix of nonsquare determinant. Quotient by $\langle\iota\rangle$. Since $\iota$ interchanges the two components this quotient $Y$ is geometrically connected, and the projection from either component is an isomorphism over the algebraic closure. In particular
$$
   \gamma(Y)\ge \frac7{800}[\operatorname{PSL}_2(\mathbf Z):\overline{\Gamma(p)}]
          = \frac7{1600}p(p^2-1)
$$
by D. Abramovich, [*A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012). The level subgroup contains all scalars, with full determinant.

Choose the projective basis of $\mathbf C/\mathcal O_K$ so its nonsplit Cartan $T$ does not contain $\iota$. This is possible since $T$ has just one involution and the conjugacy class of $\iota$ is not a singleton. Equivalently fix $T$ and choose $\iota$ outside it. At $p$ the compact CM torus then meets the level subgroup precisely in $\mathbf Z_p^\times(1+p\mathcal O_{K,p})$: a unit with projective image in $\{1,\iota\}$ must have scalar reduction. All other finite primes have maximal compact level. After dividing by $K^\times$ this is the same ring class stabilizer as in the prime-level calculation, by CM reciprocity on marked lattices. More explicitly a CM class fixing the underlying invariant comes from local units after a principal rescaling. Two identifications of the underlying lattice differ by a global unit, and after allowing this unit the projective marking imposes precisely the scalar congruence above. This includes extra units in the two exceptional fields. Thus $K(y)=H$ and all translates over $K$ are distinct. In particular the $m$ rotations of $D$ have disjoint supports.

## 2. A bounded-degree operator killing torsion

Let $B=\operatorname{Jac}(Y)$, and let $\lambda$ be an arithmetic Frobenius lift at five in $\operatorname{Gal}(M'/\mathbf Q)$ for any chosen place. Since $M'/K$ is unramified at five, the absolute ramification index is at most two. The curve has good reduction there by good prime-to-five modular level and the construction with two components. Consequently
$$
             (T_5-\lambda-5\lambda^{-1})B(M')_{\rm tors}=0.          \tag{1}
$$
In fact reduction is injective on torsion at this place, including the 5-primary part since $2<5-1$. One may use the formal logarithm on the maximal ideal, where the valuations are greater than $1/(5-1)$. Eichler–Shimura gives (1) after reduction. The central diamond is trivial because common scalars were divided out. Equivalently on the good special fibre the canonical and dual inseparable branches of the degree-five correspondence are Frobenius and its transpose, with the scalar marking change in the dual composite trivial.

We also need that $T_5$ on the CM divisors cannot be canceled by the two Galois terms. For each marked parent of maximal order, at most two of the six lines are horizontal. All the others give order of conductor five. This follows by the local index-five lattice calculation, or the descending-kernel proof in [the CM isogeny ray theorem, §2](R2119-one-cm-isogeny-ray-is-transitive-at-every-good-precision.md). Such a child determines its parent **including the marking**: there is a unique ascending line and the composite of the forward and dual maps acts on the projective marking by a scalar. Thus no child of this kind can occur from two distinct marked parents. Positive multiplicities from one parent cause no problem. Every Galois conjugate of a parent still has maximal CM order.

## 3. Degree comparison

For $U\in\mathbf Z[\operatorname{Gal}(M'/K)]$ of augmentation zero with nonzero coefficients, suppose that $[UD]$ is torsion. Then
$$
                   (T_5-\lambda-5\lambda^{-1})UD
$$
is principal by (1). It is a nonzero divisor, since any parent with nonzero coefficient supplies an uncanceled descending child. The sum of absolute multiplicities is at most $12t\|U\|_1$, so the degree of the positive part is at most $6t\|U\|_1$. We have proved
$$
                    \gamma(Y)\le 6t\|U\|_1 .                       \tag{2}
$$
There is no need for $\lambda$ to commute with the chosen rotation.

Use a generator $\sigma$ of the rotations over $K$. Taking $U=\sigma^2-1$ or $U=\sigma^{m/\ell}-1$ gives the first assertion by the cyclic group decomposition. Taking
$$
         U=\left(\sum_{i=0}^{m/d-1}\sigma^{di}\right)
                        \prod_{\ell\mid d\ {\rm prime}}(\sigma^{d/\ell}-1)
$$
gives the second, since its character support consists exactly of the primitive characters of order $d$ and the Galois orbit of any one contains them all. For an explicit invariant degree correction one can subtract the average of all rotations of $D$. The degree correction is killed by all the operators $U$ here. The asymptotic claims follow from $b\le6$ and $2^{\omega(m)}=p^{o(1)}$.

Finally the nonzero projection has a nonzero component on some simple good-Hecke packet by semisimplicity. The assertion permits multiplicity. At $p$ the corresponding automorphic representation has principal congruence fixed vectors and trivial central character, so its conductor exponent is at most two by the usual depth-zero newform description as in [the finite type calculation](R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer.md). There are no weight-two cusp forms of level one. This explains the two possible levels without assuming that the detected system descends to $X_0(p)$.
