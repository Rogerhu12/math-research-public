# The auxiliary rotation character and the only possible twisted level

Let $E/\mathbf Q$ be non-CM with an actual exceptional prime $p_*>37$, $p_*\equiv1\bmod4$. Write $\varepsilon$ for its nonsplit-normalizer quotient sign and $K$ for the quadratic field of discriminant $-D$ it cuts out. Suppose the representation on $E[\ell]$ at an odd prime $\ell$ lies in a nonsplit Cartan normalizer. Let $L$ be its quotient sign, $K'$ the associated quadratic field, $\lambda=(\cdot/\ell)$, $s=(-1/\ell)$. Complex conjugation has two different rational eigenvalues, so $L$ is odd. Assume $K\ne\mathbf Q(\sqrt{(-1)^{(\ell-1)/2}\ell})$ when $s=-1$.

**Theorem (proved).** The three coincidences left by [the four-character witness for an auxiliary Cartan normalizer](R2119-a-quarter-power-witness-from-an-auxiliary-cartan-normalizer-of-either-type.md) have the following restrictions. They apply to a single pair, without a size or integrality hypothesis on $j(E)=J$.

* If $L=\varepsilon$, the cube of the projective rotation character factors through the ring class group of conductor $\ell$ over $K$. If $\ell$ ramifies it factors through the ordinary class group. One may omit the cube if $p_*\equiv1\bmod12$ or $\ell\equiv1\bmod3$. For $s=-1$, $\ell$ cannot split. With $d=v_2(\ell+1)$ there is a cyclic quotient of order $2^d$ of the indicated class group, primitive of full angular $2$-order at inert $\ell$. Its quadratic subcharacter and its values on ramified prime ideals away from $2,3,\ell$ are prescribed in §2.
* If $s=1$ and $L=\varepsilon\lambda$, necessarily $\ell=5$, $p_*\equiv5\bmod12$ and $5$ is inert in $K$. Moreover $v_5(J)\ge4$ and $v_5(J)\equiv1\bmod3$. At this level the local inertia and Frobenius types alone admit both normalizers, as shown in §4.
* The case $s=-1$ and $L=\lambda$ is impossible.

## 1. Rotation characters

Fix an identification of the projective nonsplit Cartan with the cyclic group of order $\ell+1$ and write $\psi:G_{K'}\to\mu_{\ell+1}$ for the resulting character of image order $n$. An outer element acts by inversion and its square is scalar. On the Cartan, determinant modulo squares is the unique nontrivial quadratic character, since the determinant of multiplication by an element of $\mathbf F_{\ell^2}^\times$ is its norm. Thus
$$
       \psi^{(\ell+1)/2}=\lambda|_{G_{K'}} .                         \tag{1}
$$
In fact $n>2$. Otherwise the whole projective image is abelian, so preserves the unordered pair of rational eigenlines of complex conjugation. This would give a split Cartan normalizer, excluded by [Lemos, *Some cases of Serre's uniformity problem* (2019), Theorem 1.4](https://link.springer.com/article/10.1007/s00209-018-2189-8), as in [R1320 §1](R1320-original-three-Cartan-quotient-and-entangled-discriminant.md).

At a place away from $\ell$, projective inertia over $K'$ has exponent dividing six. At potentially multiplicative places its unipotent image is trivial in the normalizer. At potentially good places use the faithful action of good geometric inertia on prime-to-residue-characteristic odd torsion, with possible automorphism orders $1,2,3,4,6$ and the central involution scalar. This includes the residue characteristics two and three, as in [R1282 §1](R1282-original-quartic-Cartan-character-and-all-class-three-quotients.md). At $\ell$ the entire auxiliary image has order prime to $\ell$, so inertia is cyclic and tame. If $L$ ramifies at $\ell$, a projective inertia generator is a reflection and has order two, so $\psi$ is unramified there over $K'$.

If $L=\varepsilon$ or $\varepsilon\lambda$, then $L$ and $\varepsilon$ coincide on inertia at each $r\ne\ell$. For $r\ne p_*,\ell$ the good inertia over $K'$ therefore acts at $p_*$ through the norm-one Cartan of order $p_*+1$. This eliminates order four, and also orders divisible by three if $p_*\equiv1\bmod12$. At $p_*\ne\ell$ the potentially supersingular fibre cannot have $j=1728$ since $p_*\equiv1\bmod4$. It cannot have $j=0$ either if $p_*\equiv1\bmod12$. These are the actual coefficient-prime facts of [R15](R15-ramification-splitting-and-cube-numerator.md). Thus $\psi^3$ is unramified away from $\ell$, with the power unnecessary if $p_*\equiv1\bmod12$, or if $3\nmid\ell+1$.

Any such character factors through the ring class group of conductor $\ell$ over $K'$ if $\ell$ is unramified, and through the ordinary class group if $\ell$ ramifies. Indeed tame ramification at an unramified $\ell$ gives a ray character modulo $\ell\mathcal O_{K'}$. The rational residue units are killed. In the inert case they are norms $x^{\ell+1}$, in the split case they are diagonal pairs, and in both cases conjugation inverts the character. This gives the ring class assertion by reciprocity.

## 2. The common field and its compulsory values

Suppose $L=\varepsilon$ and $s=-1$. Write $\ell+1=2^d m$ with $m$ odd, $d\ge2$, and put $A=\psi^m$. Since the character in (1) is nontrivial, $A$ has exact order $2^d$ and $A^{2^{d-1}}=\lambda|_{G_K}$. It factors through the class group indicated in §1. At a split or inert $\ell$ the quadratic subcharacter is ramified, so the whole order $2^d$ occurs on inertia. At a split prime the tame abelian inertia would have order dividing $\ell-1$, impossible. At inert $\ell$ the character has full $2$-order on $\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times$. At ramified $\ell$ there is an unramified cyclic quotient of order $2^d$ with quadratic subextension $K(\sqrt{-\ell})$.

At any $r>3$, $r\mid D$, $r\ne\ell$, the original ramification requires cyclic order-four inertia in the potentially good representation. Write $I$ for its generator at $\ell$. It is outer since $L=\varepsilon$, and $I^2=-1$. Choose a Frobenius lift $F$ over $K$ at $\mathfrak r\mid r$, with residue degree one. Then
$$
                    F I F^{-1}=I^r .
$$
In the Cartan realization $F$ is multiplication by $x\in\mathbf F_{\ell^2}^\times$ and $I$ acts by field conjugation on the Cartan. Thus $x^\ell=x$ for $r\equiv1\bmod4$ and $x^\ell=-x$ for $r\equiv3\bmod4$. In particular
$$
                     A(\mathfrak r)=(-1/r),\qquad (r/\ell)=1.       \tag{2}
$$
For the second identity use (1) and $d\ge2$. The same computation of $x$ applies whenever both signs ramify at $r$.

Consequently, for any product $\mathfrak c$ of these ramified ideals, if $[\mathfrak c]=[\mathfrak b]^{2^{d-1}}$ in the indicated group and $\mathfrak b$ is prime to $\ell$, one must have
$$
                       (-1/N\mathfrak c)=(N\mathfrak b/\ell).       \tag{3}
$$
In particular a $2^d$-th power of this form must have norm $1\bmod4$. For $\ell=3$ the actual ternary character has order four, and (3) is a test on square relations. In particular, in the rational cube branch of the auxiliary witness, if $P_0\ge D^{1/4+\xi}$ for fixed $\xi>0$ and sufficiently large $D$, only this same-sign nonsplit ternary normalizer remains. Indeed the alternative of two individually stable ternary blocks would put the image in a split Cartan normalizer, ruled out by Lemos's theorem, and $K\ne\mathbf Q(\sqrt{-3})$ for large $D$. If $3$ ramifies, the quartic character is unramified everywhere. If $3$ is inert it has conductor three and is primitive on the corresponding angular group of order four.

## 3. Restricting the two twisted cases

We recall the local facts used at $\ell>3$. For a short minimal equation $y^2=x^3+a x+b$ with potentially good reduction the minimal discriminant valuation $w$ belongs to $\{0,2,3,4,6,8,9,10\}$. Scaling by $u=\ell^{w/12}$ gives a good model with coefficients $a/u^4,b/u^6$, over a tame extension of index $e=12/\gcd(12,w)$. Indeed $w=\min(3v(a),2v(b))$ by integrality of $J$ and $J-1728$, and minimality gives $w<12$. The scaling identifies the tame descent on the special fibre with the automorphisms given by the $e$-th roots of unity on the short equation. In particular the good geometric inertia at any other odd coefficient prime has order $e$.

At any ramified auxiliary sign the projective inertia has order two by §1. Potentially multiplicative reduction for $\ell>3$ is impossible since its projective inertia ratio would have order $\ell-1$. In the good supersingular case, all $\ell^2-1$ nonzero torsion points are in the formal group of the good model. With $v(\ell)=1$ their parameter valuations sum to one, by Weierstrass preparation of $[\ell](Z)/Z$ with constant coefficient $\ell$ and reduction of order $\ell^2-1$. If $b$ is the ramification index of the full torsion field, each such valuation is at least $1/(be)$ since the points on the good model are defined in the compositum. In particular $\ell^2-1\le be$.

Suppose $L=\lambda$ and $s=-1$. The field $K'$ has discriminant $-\ell$ and odd class number by genus theory, since there is only one prime discriminant. By §1, $\psi^6$ is everywhere unramified, so
$$
                 2<n\mid\gcd((\ell+1)/2,6h(-\ell)).               \tag{4}
$$
The first factor follows from (1). Thus $\ell=3,7$ are impossible. For $\ell\ge11$, a tame inertia generator is outer with trace zero and nonsquare determinant, hence has two distinct eigenvalues in $\mathbf F_\ell$ because $s=-1$. Thus $b\mid\ell-1$. The supersingular case would require $\ell+1\le e\le6$. In the ordinary case, after the good extension the two inertia characters are the cyclotomic and trivial characters. Their ratio has order $(\ell-1)/\gcd(\ell-1,e)$, which must divide two. But $\ell-1\mid 2e$ is impossible for $\ell\equiv3\bmod4$, $\ell\ge11$ and $e\in\{1,2,3,4,6\}$. This proves the exclusion.

For $L=\varepsilon\lambda$ and $s=1$ we may take $\ell\ne p_*$, since if $\ell=p_*$ the original and auxiliary signs at this same prime agree. Indeed the projective rotation subgroup has order $>2$ by §1, and in a dihedral group of this kind the cyclic subgroup of index two is unique. If $\varepsilon$ ramifies at $\ell$, good geometric inertia has order four, with potentially ordinary fibre $j=1728$ since $\ell\equiv1\bmod4$. Then $L$ is unramified there. But the ordinary connected line is stable under the full decomposition group by uniqueness over a good extension. This would force the auxiliary inertia inside the nonsplit Cartan to act by scalars, contradicting its surjective cyclotomic determinant. Thus $\varepsilon$ is unramified at $\ell$ and $L$ ramifies.

At such $\ell$, a tame inertia generator is outer, has trace zero and nonsquare determinant. Since $s=1$ its characteristic polynomial is irreducible. Hence there is no stable inertia line, which rules out both potentially ordinary and potentially multiplicative reduction. Over an extension of ramification index $e\in\{1,2,3,4,6\}$ the curve has good supersingular reduction. All $\ell^2-1$ nonzero formal parameters of the $\ell$-torsion have the same valuation, for otherwise the points of maximal valuation together with zero would form a distinguished inertia-stable line. The filtration by valuation is intrinsic since isomorphisms of good models have unit linear term. With $v(\ell)=1$ the sum of the valuations is one by the Weierstrass polynomial of $[\ell](Z)/Z$, so each is $1/(\ell^2-1)$. The full torsion field has ramification index at most $2(\ell-1)$ since projective inertia has order two. Adjoining a good extension gives ramification index at most $2e(\ell-1)$, hence $\ell+1\le2e$. Thus $\ell=5$. In addition $24$ divides the ramification index of the compositum, so $3\mid e$ because the torsion field has inertia of order dividing eight. At $5$ the original geometric inertia has order divisible by three, forcing $p_*\equiv5\bmod12$. Frobenius at $5$ inverts a nontrivial order-three element of the original Cartan and hence is outer. Thus $5$ is inert in $K$.

## 4. The local branch at five

Assume $L=\varepsilon\lambda$ and $s=1$, so $\ell=5$. Keep the minimal equation and scaling of §3. In the good coordinates use the parameter $Z$ defined by
$$
  x=Z^{-2},\qquad y=-Z^{-3}\sqrt{1+A Z^4+B Z^6},\qquad
                A=a/u^4,\quad B=b/u^6 .
$$
For each nonzero point with parameter $z$ the valuation calculation of §3 gives $v(z)=1/24$. The original parameter $z_0=z/u$ is defined on the original torsion field. Indeed it is specified by $x_0=z_0^{-2}$ and $y_0 z_0^3$ of residue $-1$, which fixes the choice of square root in this field by Hensel's lemma. Thus
$$
            v(z_0)=(1-2w)/24\ \in\ \tfrac18\mathbf Z.
$$
Here we used $b_{\rm ram}\mid8$ for the original inertia order. Since $3\mid e$ we have $w\in\{2,4,8,10\}$, hence $w=2$ or $8$.

By the equality of the root valuations, the coefficient of $Z^5$ in $[5](Z)$ has valuation at least $1-4/24=5/6$. This follows at once by multiplying the Weierstrass polynomial by its integral unit. The coefficient is $2A\bmod5$. Indeed the invariant differential is $(1+A Z^4+B Z^6)^{-1/2}dZ$. In its formal integral, the logarithm, the term of degree five is $-A Z^5/10$ and there are no terms of degrees two through four. Comparing degree five in $\log([5](Z))=5\log(Z)$ gives the claimed congruence. It follows that $v(A)\ge5/6$. Since $v(J)=3v(A)$ is an integer congruent to $-w\bmod3$, it is at least four and $1\bmod3$.

The two local signs are both possible on the same projective decomposition group. Indeed the inertia generator $I$ has order eight by $v(z_0)$, with projective order two, so $I^4=-1$. Take a Frobenius lift $F$ with determinant one, using surjectivity on inertia. Then $FIF^{-1}=I^5=-I$. Thus $F$ is trace zero, and since $-1$ is a square, it is split. The projective group is a Klein four group with split involution $F$ and nonsplit involutions $I,IF$. Each nonsplit involution defines a nonsplit Cartan through the centralizer of a matrix representing it, and the projective group normalizes both Cartans. For the one centered on $I$ the quotient sign is unramified nontrivial, hence $\varepsilon$ locally. For the one centered on $IF$ the sign is negative on both $I,F$, hence $\varepsilon\lambda$ locally. Both permit trace zero on the chosen lift.

For instance the local type occurs for the rational non-CM curve $y^2=x^3+25x+5$ (its $j$ has a denominator). Here $w=2$, $u=5^{1/6}$ and $A=5^{4/3}, B=1$. Modulo $5$ the good formal group reduces to that of $y^2=x^3+1$, supersingular in characteristic five. Thus $[5](Z)$ has coefficients divisible by $5$ in degrees below $25$, with a unit coefficient in degree $25$. All nonzero torsion parameters have valuation $1/24$ by the Newton polygon. To see that the original inertia has exact order eight, the map sending a point to the leading residue of $z_0=z/u$, divided by a fixed element of valuation $-1/8$, is injective on the nonzero torsion. If two coincide, formal subtraction gives a nonzero parameter of valuation $>1/24$ unless the points agree. Inertia acts on the leading residues by a character of order eight, as is seen by taking the fixed element to be $5^{-1/8}$. In particular the generator is irreducible and has projective order two. This example only establishes local compatibility, without asserting the global exceptional image.
