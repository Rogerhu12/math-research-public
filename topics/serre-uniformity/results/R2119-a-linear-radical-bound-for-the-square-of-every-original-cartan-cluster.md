# A linear radical bound for the square of every original Cartan cluster

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM and $J=j(E)$. For $s\ge5$ prime let
$$
 U=\prod_{v_s(J)>0,\ 3\nmid v_s(J)}s,\qquad
 R=\prod_{v_s(J-1728)>0,\ 2\nmid v_s(J-1728)}s,\qquad S=UR .
$$
For any nonempty set of actual exceptional primes $p>37$ with the same Cartan quadratic field $K$ put $P_K=\prod_p p^{a_p}$, using the full individual normalizer depths. For **integral** $J$ one has
$$
                         P_K^2\le82944\, S .                       \tag{1}
$$
More generally at any pole $q$ inert in $K$ one has $2P_K\mid q+1$. If all poles split in $K$, one has
$$
                 P_K^2\le82944\, S\prod_{q\ {\rm pole}}\frac{q+1}{2},    \tag{2}
$$
where the product takes the local factor $(q+1)/2$ at each pole. If some $s\mid R$ with $s\equiv1\bmod4$ ramifies in $K$, then even $P_K^2\le4s$, with no pole condition.

Here is also a simultaneous estimate. Take any collection of exceptional primes and let $P$ be the product of the same full powers. Let $d$ be the rank over $\mathbf F_2$ of their quadratic characters, and
$$
 B=\prod_{\substack{s\mid R,\ s\equiv1\bmod4\\
             s\ {\rm ramified\ in\ some\ selected\ field}}}s .
$$
If all poles split in all selected fields, then
$$
             P^2\le 4^d\,20736\, S
                 \prod_{s\mid B}(s+1)
                 \prod_{q\ {\rm pole}}\frac{q+1}{2}.               \tag{3}
$$
All products over the empty set are one.

## 1. Local comparisons

Use the common normalized quadratic twist $E_0$ of the [short Sturm theorem, §1](R2119-short-sturm-bounds-for-all-original-cartan-levels-and-distinct-fields.md). It is good outside $6S$ and the poles and multiplicative at the poles. At $s\mid S$ the tame inertia order is $3$ or $6$ for $s\mid U$, and $4$ for $s\mid R$, by the potentially good reduction classification. The first assertion follows also from $J=c_4^3/\Delta$ and the good reduction defect $12/(12,v_s(\Delta))$, using $s\ge5$ and potentially good $J$ reducing to zero. For the second use $J-1728=c_6^2/\Delta$. There is no monodromy at these primes, and their conductor exponents are exactly two.

We claim that for every $s\mid S/B$ the local representation of the newform of $E_0$ is fixed by twisting by every selected character $\chi_p$. For $s\ne p$ the inertia acts on $E_0[p]$ with the same order as in characteristic zero. On $U$ the quadratic sign is unramified: order three maps trivially, and the order-six case is obtained by multiplication by the scalar $-1$. If $s\equiv1\bmod3$ the Frobenius commutes with a nonscalar Cartan rotation, so the sign is trivial locally. If $s\equiv-1\bmod3$ it interchanges the two distinct inertia eigencharacters. In this case the local Weil representation is unchanged by an unramified quadratic twist, by changing the sign on one of the eigenlines.

On $R$ with $s\equiv-1\bmod4$ the two order-four inertia characters are interchanged by Frobenius. All quadratic twists preserve the local representation: a ramified twist interchanges the two characters, and the scalar action of the square of Frobenius is unchanged. Equivalently the eigencharacters and the determinant determine this induced representation. When $s\equiv1\bmod4$ and $s\nmid B$, inertia belongs to the Cartan for every selected sign. Frobenius centralizes it, hence also belongs to the Cartan. This proves the claim for $s\ne p$.

If $s=p$ the Cartan sign is unramified there. The potentially good special curve is supersingular: otherwise over the tame field of good reduction its residual ordinary inertia has two rational characters with projective ratio of order at least $(p-1)/6>2$. This is impossible in the nonsplit normalizer. Thus the special $j=0$ or $1728$ forces respectively $p\equiv-1\bmod3$ or $-1\bmod4$ by the supersingularity criterion. The characteristic-zero Weil representation at $s$ computed with an auxiliary Tate module away from $s$ is again fixed by the unramified quadratic twist. Throughout we use compatibility of the modular representation with local Weil–Deligne parameters and twisting.

Suppose next that $s\mid B$ ramifies in one fixed field $K$. The preceding argument shows no prime in the corresponding cluster equals $s$. A Frobenius lift $F$ and a tame inertia generator $I$ commute on every auxiliary Tate module away from $s$, with $I^2=-1$. The traces
$$
                         A=\operatorname{tr} F,\qquad
                         C=\operatorname{tr}(FI)
$$
are common rational integers with $A^2+C^2=4s$. Indeed after passing to the potentially good special curve the two actions are degree-$s$ Frobenius isogenies followed by the respective descent isomorphisms. Their traces are integral and independent of the auxiliary prime, by the degree polynomial of endomorphisms of the special curve. In more detail, choose an identification of the geometric special curve with the $j=1728$ model over $\mathbf F_s$. The descent action of an arithmetic Frobenius is the ordinary $s$-power Frobenius followed by a geometric automorphism, and inertia acts by automorphisms. The trace identity follows by diagonalizing $I$ with eigenvalues $i,-i$ and using $\det F=s$. Neither trace can vanish since $4s$ is not a square. Exactly one of $F,FI$ is outside for the common character of $K$, and its trace is divisible by every $p^{a_p}$ of that cluster. This proves $P_K\le2\sqrt s$.

## 2. Projecting the actual rational coefficients

Take $N=2^8 3^5 S^2\prod_{q\ {\rm pole}}q$. Assume all poles split in all the selected fields. For the normalized newform $f$ of $E_0$ project its coefficients to indices prime to $6S$ on which every selected character is $-1$. Call the resulting form $F_*$. This fibre exists since the characters are all imaginary and contains complex conjugation. It gives a nonzero form: the image of the kernel of all these signs is open in the image of an auxiliary Tate representation, hence open in $\mathrm{GL}_2(\mathbf Z_\ell)$ by Serre openness. Its coset above complex conjugation is not contained in the trace-zero hypersurface, so finite Chebotarev gives a good prime in the fibre with nonzero trace.

This projection is a linear combination of oldforms at level $N$ obtained from the normalized newforms of the quadratic twists by products of the chosen characters. Indeed outside $6S$ their coefficients are the twisted coefficients, and depletion at $6S$ removes the remaining ones. For a prime dividing $6S$, depletion multiplies the local series by the reciprocal Euler polynomial: a shift of order at most two at conductor exponent zero, one at exponent one, and zero at higher exponents. These shifts fit inside $N$ by the usual elliptic conductor bounds and the fact that the characters are unramified outside $6S$. The common local representations at the primes of $S/B$ follow from §1. At each pole they are likewise identical, of conductor exponent one, since all selected characters are locally trivial.

Apply the characteristic-zero [simultaneous cusp theorem](R2119-simultaneous-residual-sturm-at-all-cusps-of-common-local-type.md) with all these matching primes. It supplies a surviving index
$$
                   n\le20736\, S\prod_{s\mid B}(s+1)
                                    \prod_{q\ {\rm pole}}\frac{q+1}{2}.
$$
Among the Frobenius sign vectors of prime factors of $n$ with odd exponent take a basis of their span. There are at most $d$ basis primes, and for every selected character at least one of them is negative, since the vector of $n$ belongs to this span. Assign each full prime power to one such basis prime. No pole can be assigned, by the splitting assumption. Each occupied prime $v$ is good with nonzero trace, since the odd prime-power coefficient in a surviving index is a multiple of $a_v$. It cannot be the exceptional prime assigned to it, by supersingularity in the good case. The assigned product thus divides the nonzero trace by the full normalizer comparison and is at most $2\sqrt v$. Multiplication gives $P\le2^d\sqrt n$, proving (3).

For one field with $B=1$ this proves (1) and (2). For $B>1$ use the stronger direct trace result in §1. The assertion at inert poles is the Tate criterion of the short Sturm theorem since $P_K$ is odd and each pole is odd. No assumption about the size of the original minimal discriminant is used.
