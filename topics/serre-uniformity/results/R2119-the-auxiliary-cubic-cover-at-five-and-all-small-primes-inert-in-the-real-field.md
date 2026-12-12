# The auxiliary cubic at five and its roots at all small primes inert in the real quadratic field

Use the twisted level-five hypotheses and notation of [the Lucas-index theorem](R2119-the-twisted-level-five-parameter-and-the-actual-two-division-sign.md). Thus $L=\varepsilon\lambda$ with $\lambda=(\cdot/5)$, $L=[-B]$,
$$
 B=8u^2-12uv+7v^2,\qquad M=u+v\ne0,\qquad W=(13v-14u)/M .
$$
Let $K'$ be the field of $L$ and $P_0$ the product of the attained levels, all with sign $\varepsilon$. No integrality of $J$ is needed.

**Theorem (proved).** The polynomial
$$
                          f(Y)=Y^3+15Y-5W                           \tag{1}
$$
is irreducible over $\mathbf Q$ and its splitting field is the $S_3$ quotient of the projective five-division field by the central involution. Its quadratic field is $K'$. For every rational prime $q<P_0^2/4$ with $(5/q)=-1$, the polynomial has a root over $\mathbf Q_q$. It splits completely over $\mathbf Q_q$ if $q$ splits in $K'$. The symbol at two denotes the Kronecker symbol.

More precisely, let $\xi$ be the order-three quotient of the rotation over $K'$. This character is locally trivial above every such $q$, and also above five. Its ring class conductor is the squarefree integer
$$
      f_3=\prod_{\substack{r>5\\3\nmid v_r(u+v)}}r,\qquad
                      (5/r)=1\quad(r\mid f_3).                      \tag{2}
$$
The totally ramified primes of the cubic field are exactly those in (2), and its absolute discriminant is $|\operatorname{disc}(K')|f_3^2$. For integral $J$ the formula uses $u+v=L_{n+1}$ with $12\mid n$ by the Lucas-index theorem.

## 1. Identifying the cubic cover

The projective nonsplit Cartan normalizer at five is dihedral of order twelve. Its rotation subgroup has order six and the quotient by the central involution is $S_3$. In the actual representation the rotation image has order $>2$ by Lemos's split-normalizer exclusion as in §1 of [the auxiliary rotation theorem](R2119-the-only-possible-auxiliary-twist-is-at-five-and-the-common-rotation-class-test.md). It is even by the determinant modulo squares, since $\lambda$ cuts out a real quadratic field and $K'$ is imaginary. Thus the projective image is the entire normalizer.

On the parameter line $X_{\rm ns}^+(5)$ use the degree-three cover given by the preimage of a point stabilizer under this $S_3$ quotient. The subgroup has full determinant in its linear inverse image, since the central involution is nonsplit with nonsquare determinant. The cover is geometrically connected. Equivalently the determinant-square part of the projective normalizer maps onto $S_3$, since it has order six and misses the central involution. On the open set $J\ne0,1728,\infty$ this cover simply records a choice among the three points in the quotient action. Thus its fibre at a rational parameter describes the actual $S_3$ permutation representation. Twists by scalars leave the fibre unchanged.

Recall the ramification of the parameter map in (3) of the Lucas-index theorem. The only place above $J=0$ whose multiplicity is prime to three is $M=0$. There the projective inertia generator has order three and gives a three-cycle in the quotient. The only places above $1728$ of odd multiplicity are the two zeros of $B$. There inertia gives a reflection, hence a transposition. There is no contribution at cusps since the inertia of order five on the $J$-line is killed by the pole widths. These are all the branch points. The total ramification degree $2+1+1=4$ gives genus zero. The unique point over $M=0$ is rational, so the cover has a rational parameter.

The coordinate $W$ on the base has its only pole at $M=0$ and satisfies
$$
                         W^2+20=27B/M^2 .
$$
Consequently the covering map in a coordinate $z$ with its pole at the rational point above $M=0$ is a cubic polynomial with finite critical values $\pm\sqrt{-20}$. Translate $z$ over $\mathbf Q$ to remove the quadratic term. The mean of the critical values is zero, so the constant term vanishes too. Writing the polynomial as $a z^3+b z$, the squares of its critical values equal $-4b^3/(27a)=-20$, so $a=b^3/135$. With $Y=bz/3$ the map is $W=Y^3/5+3Y$, as claimed. Since the actual quotient image is $S_3$, its fibre is irreducible and the splitting field is the asserted quotient. Directly
$$
                  \operatorname{disc}(f)=-135^2 B/M^2.
$$

## 2. The cubic conductor

Let $\xi$ correspond to the cyclic degree-three subextension over $K'$ of the splitting field, or equivalently to the square of the projective rotation character at five. It is inverted by conjugation. At five the auxiliary sign ramifies and projective inertia is a reflection, so $\xi$ is unramified on restriction to $K'$. In fact the local character is trivial. An unramified character of a ramified quadratic local extension is invariant under conjugation, whereas $\xi$ is inverted and has odd order. At two and three there is no cubic geometric inertia by §2 of the Lucas-index theorem.

At $r>5$ with potentially multiplicative reduction the projective inertia at five is trivial, since the auxiliary normalizer has order prime to five. At a potentially good $r>5$, let $w$ be the minimal discriminant valuation. Good inertia has order $12/\gcd(12,w)$ by the short-equation calculation in the auxiliary rotation theorem. It contributes an order-three subgroup to the quotient precisely if $3\nmid w$, or equivalently $3\nmid v_r(J)$. For $r\mid Q$ the place is a pole and $r\nmid M$. Otherwise (3) of the Lucas-index theorem gives $v_r(J)\equiv v_r(M)\bmod3$. These tests prove (2), including $(5/r)=1$ by that theorem. At each such prime the inertia is tame and the quadratic sign $L$ unramified. Both primes above a split $r$ have the same conductor exponent one. The ray character factors through the corresponding ring class group because conjugation inverts it and kills the rational residue units, as in §1 of the auxiliary rotation theorem. This proves the precise conductor assertion.

In the cubic field a prime in (2) has tame inertia a three-cycle and discriminant exponent two. Elsewhere the inertia of the splitting field is trivial or a transposition. When ramified its decomposition group normalizes that transposition and hence equals the subgroup of order two. The local cubic algebra is then the product of the local quadratic field and the base field. Its discriminant exponent is exactly that of $K'$, including possible wild ramification at two. This proves the field discriminant formula.

## 3. Small primes inert in $\mathbf Q(\sqrt5)$

Take $q$ as in the theorem. The character $\xi$ is unramified there by (2). If $q$ ramifies in $K'$, local triviality follows as at five. If it is inert, Frobenius over $K'$ is the square of an outer element and again gives the trivial value.

Suppose $q$ is split in $K'$. Then $\varepsilon(q)=-1$, since $\lambda(q)=-1$. It is not a true pole by (1) of the Lucas-index theorem. Use a totally ramified good model with residue field $\mathbf F_q$ and a Frobenius lift as in R2118 §4. If $q\nmid P_0$, the common integral trace is divisible by $P_0$ and of absolute value less than $P_0$ by hypothesis. If $q\mid P_0$, the good fibre is supersingular by the actual coefficient-prime theorem and $q>37$, so again its trace is zero. Thus the auxiliary Frobenius is a trace-zero matrix in the nonsplit Cartan at five and its projective square is trivial. This proves $\xi$ is locally trivial. In every case the decomposition group in $S_3$ has order at most two, so fixes a root, and at split $q$ it is trivial.

## 4. A real quadratic radical

There is also an explicit description by radicals. Over $K'(\sqrt{-3})$ the cyclic cubic extension is obtained by adjoining a cube root of
$$
       g=\frac{13v-14u+3\sqrt{3B}}{13v-14u-3\sqrt{3B}}
                                          \ \in\ \mathbf Q(\sqrt{3B}).
$$
Indeed put $a=(5/2)(W+\sqrt{W^2+20})$, $b=(5/2)(W-\sqrt{W^2+20})$. Then $a+b=5W$ and $ab=-125$. Cardano gives a root $a^{1/3}-5/a^{1/3}$. Since $a/b=g$ up to inversion and $ab$ is a cube, $g$ generates the same cubic radical line as $a$. The splitting field remains cubic over the displayed base, whose extension of $K'$ has degree at most two. Thus $g$ is a local cube at every prime of $\mathbf Q(\sqrt{3B})$ over any $q$ of §3, and also at five. In passing down from the larger base the local degrees divide two, so injectivity on cube classes follows by norm.
