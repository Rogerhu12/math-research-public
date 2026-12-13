# One entire rotation discriminant survives in every nonabelian division subfield

Keep the hypotheses, notation and full towers of [the common ramification theorem](R2119-common-ramification-survives-in-all-nonabelian-division-subfields.md). For any finite subfield $F\subset L$ with nonabelian Galois closure $B_F$, write $\Gamma=\operatorname{Gal}(B_F/\mathbf Q)$. At finite levels containing $B_F$ let $D_t$ denote the supported individual commutator group and $D_t^0$ its subgroup reducing into the squares of the norm-one group, as in that theorem. Say $t$ contributes if $D_t$ has nontrivial image in $\Gamma$. Put $d_t=|\operatorname{disc}K_t|$. As usual $\operatorname{rad}$ takes the product of the distinct prime divisors.

**Theorem (proved).** There is always a contributing $t$ such that
$$
                         \operatorname{rad}(d_t)\mid\operatorname{disc} F.
                                                                    \tag{1}
$$
More precisely:

* Every $t$ with nontrivial image of $D_t^0$ satisfies (1).
* If no such $t$ exists then for **every** contributing $t$,
$$
                      t\operatorname{rad}(d_t)\mid\operatorname{disc}F .
                                                                    \tag{2}
$$

In particular if every individual discriminant exceeds every fixed power of a parameter $X\to\infty$, so does the discriminant of every such subfield, even for **disjoint** ramification sets. No assumption on the degree of the subfield or the number of selected towers enters. The statements also apply to quadratic twists.

## 1. Ramification cannot go both ways

Write $\delta_t$ for the quadratic determinant modulo $t$, $\chi_t$ for the actual outer sign. For distinct selected coefficients $t,v$ we have
$$
               v\mid d_t\qquad\Longrightarrow\qquad t\nmid d_v .  \tag{3}
$$
Indeed the proof of [independence of the determinant tests, §1](R2119-two-determinant-tests-remove-the-common-ramification-of-two-actual-signs.md) excludes mutual ramification itself. Both primes would have to be three modulo four by potential supersingularity at their own coefficient and the need to reduce to $1728$ for the other field to ramify. By changing Frobenius by inertia at $v$ we can make it positive on $K_t$. Its degree-one good-model trace at $v$ is zero, so $X^2+v$ must be irreducible modulo $t$ since its roots are distinct and the matrix belongs to the nonsplit Cartan. Thus $(v/t)=1$, and the reverse argument gives $(t/v)=1$, impossible by reciprocity.

## 2. A commutator of two inertia groups

Suppose $v\mid d_t$. If $F$ is unramified at $v$ then so is $B_F$. Choose an inertia element at $v$ exterior at $t$. The supported commutators with $D_t$ normally generate $D_t^0$ by §1 of the common ramification theorem. Hence $D_t^0$ must die. This proves the first assertion without using (3).

Now suppose all $D_s^0$ die. The image of $D_s$ then has order at most two and is central. Write signs as additive bits just in the next formula. In each coordinate $s$,
$$
      [x,y]_s\bmod D_s^0=
                 \delta_s(x)\chi_s(y)+\delta_s(y)\chi_s(x)
                         \quad\text{in }\mathbf F_2 .             \tag{4}
$$
Indeed this can be computed in the residual normalizer modulo norm-one squares. Its commutators are central of exponent two, so the formula factors as an alternating form on the abelianization modulo squares. This has the two coordinates in (4), by the determinant and exterior-sign description of that abelianization. The form is nonzero since an exterior element and a generator of the Cartan have commutator generating the norm-one group.

For a contributing $t$, choose $x$ in inertia at $t$ with $\delta_t(x)=1$ in bit notation, possible by cyclotomic ramification. At any $v\mid d_t$ choose $y$ in inertia at $v$ with $\chi_t(y)=1$. Since $v\ne t$ the $t$-coordinate of (4) is one. All others vanish. Indeed $\delta_s(x)=0$ for $s\ne t$, and $\delta_s(y)$ can be nonzero only for $s=v$, in which case $\chi_v(x)=0$ by (3). Consequently this commutator maps to the nonidentity element of the image of $D_t$. Neither inertia group can be trivial in $\Gamma$. This proves (2) since $K_t$ has a finite ramified prime.

There is at least one contributing prime because the joint commutator subgroup is $\prod D_s$ by independence. Finally $d_t\le4\operatorname{rad}(d_t)$ for a fundamental discriminant, giving the growth assertion.
