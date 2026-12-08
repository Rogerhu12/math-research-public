# R2118 supplement: one small odd three-cycle for all Gaussian depths

**Status: proved.** The effective bound below concerns the same original elliptic curve and every attained Gaussian normalizer depth. The absence of cubic positive contact is a stated hypothesis of the Gaussian bound; the combined all-field assertion permits nonempty contact but retains its explicit dependence on the actual sign discriminant and contact support.

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and let $I=\mathbf Q(i)$. As in the preceding [common ray ideal estimate](../notes/2026-12-08-one-ray-ideal-for-all-depths-in-each-class-number-one-cartan-field.md), put $U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q$. For every actual exceptional prime $p>37$ with original quotient $K_p=I$, count its highest nonsplit normalizer depth $p^{h_p}$ in $P_I(E)$. There is no assumption on the denominator. Let $H=\mathbf Q(E[2])$ and write $k$ for its permutation sign field.

**Proposition.** When $U=1$ and at least one such Gaussian prime exists, $k$ is quadratic and, for $D=|\operatorname{disc}k|$,
$$
                     P_I(E)\ll D^2                               \tag{1}
$$
with an absolute effective constant. If $k$ is one of the nine imaginary quadratic fields of ordinary class number one, there is no such prime $p>37$ at all. If $U>1$, the preceding ray estimate instead gives $P_I(E)\ll_\epsilon U^{8+\epsilon}$ effectively. Consequently for $D>652$ the entire original highest-depth product over all the fields, including $I$, has an effective polynomial bound in $DU$, for example
$$
 P(E)\ll_\epsilon D^2\big(D\log^6(2D)\big)^{24}
       \begin{cases}
       D^2,&U=1,\\
       U^{8+\epsilon},&U>1 .
       \end{cases}                                                \tag{2}
$$
For (2) use the effective [non-Gaussian product theorem, R2118](R2118-effective-simultaneous-Cartan-fields-from-the-original-two-division-sign.md); the condition $D>652$ is a hypothesis of this use. One may square the result to include the usual enhanced exponents between $h_p$ and $2h_p$.

## An effective ray-class witness over a variable quadratic field

Let $k$ be any quadratic field of absolute discriminant $D$. If $\theta$ is a nontrivial anticyclotomic character of order three of its ray class group modulo $2\mathcal O_k$, there is a split odd rational prime $r\ll D$ and a prime $\mathfrak r$ above it with $\theta(\mathfrak r)\ne1$. The constant is absolute and effective. An odd-order character is trivial on the real sign factors, so one can use the finite modulus also in a real quadratic field.

Choose a ray class $c$ on which $\theta$ is nontrivial, and an integral ideal $\mathfrak b$ prime to $2$ representing $c^{-1}$. Use the lattice of $\mathfrak b$ in the plane, using the two real embeddings if $k$ is real and one complex embedding otherwise. Its covolume is at most $\mathrm N\mathfrak b\sqrt D$. Each nonzero $x\in\mathfrak b$ has $|N_{k/\mathbf Q}(x)|\ge\mathrm N\mathfrak b$, so its Euclidean length is at least $\sqrt{\mathrm N\mathfrak b}$ in both signatures. In a reduced planar lattice basis $v_1,v_2$ with $\|v_1\|\le\|v_2\|$, the sine of their angle is at least $\sqrt3/2$. In particular both lengths are at most $2\sqrt{D\,\mathrm N\mathfrak b}$. Choose $\alpha\in\mathfrak b$ congruent to $1\bmod 2\mathcal O_k$, which is possible since $\mathfrak b$ is prime to $2$. The solutions form a coset of $2\mathfrak b$. Reduce the two integral coordinates modulo $2$ in the chosen basis. The resulting nonzero representative still has residue $1$ and has Euclidean length at most $4\sqrt{D\,\mathrm N\mathfrak b}$. Thus
$$
    \mathfrak a=(\alpha)\mathfrak b^{-1}
       \ \text{is integral, prime to }2,\qquad
    \mathrm N\mathfrak a\le16D,\qquad [\mathfrak a]=c .
$$
At least one prime ideal divisor of $\mathfrak a$ has nontrivial $\theta$. A prime fixed by conjugation has $\theta=\theta^{-1}$ there, hence $\theta=1$. The chosen prime therefore lies over a split odd rational prime $r\le 16D$. This proof selects one prime after factoring an ideal, without a class-number or regulator loss.

## One original three-cycle at every Gaussian depth

For $U=1$, [R1332, §§1–3](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) proves that the original $H/\mathbf Q$ has group $S_3$, that $H/k$ is cut out by such a genuine cubic character $\theta$, and that the oriented ratio $\nu_1$ of the original Cartan character and that of $A:y^2=x^3-x$ has fourth power one. This is valid also for $p\equiv11\bmod12$: the residual calculation tests the possible nontrivial cubic character of Gaussian conductor dividing $9$ at the prime over $5$. This step does not assume that the original curve is semistable or that $k$ is imaginary.

At depth $p^{h_p}$ the oriented ratio is the Teichmüller lift of $\nu_1$, by [R2118, full-depth comparison](R2118-full-depth-inertia-and-principal-ideals.md) and ordinary class number one of $I$. In particular $\nu_h^4=1$ on $G_I$. On exterior elements all original traces are zero. These statements alternatively follow by identifying $E[p^{h_p}]$ with the corresponding rational quartic CM twist from the same cocycle. They do not require choosing the same quartic twist for different primes.

Take the odd $r\le16D$ selected above. Its Frobenius in $H/\mathbf Q$ is a three-cycle, so $H$ is unramified there and the trace on $E[2]$ is odd. If $E$ were potentially multiplicative at $r$, its action on $E[2]$ would be triangular, a group without elements of order three. Thus $E$ is potentially good. Choose a Frobenius lift $g$ and a totally ramified good-reduction extension retaining its residue field $\mathbf F_r$ and the same lift. Indeed after quotienting the decomposition group by the kernel of finite inertia in an auxiliary prime-to-$r$ Tate module, the closed subgroup generated by $g$ sections the projection to $\widehat{\mathbf Z}$. The inverse image of the section cuts out the required extension. This gives an actual odd integer $a$ with $|a|\le2\sqrt r$ at the same lift in all the prime-to-$r$ Tate modules. The prime $r$ is not among the Gaussian exceptional primes: if $r=p$ the original curve is potentially supersingular, and its good $\mathbf F_r$ fiber would have trace zero at $r>37$, contradicting its odd trace. The argument permits $r=3$.

If $r$ is inert in $I$, the exterior trace gives $P_I(E)\mid a$ and $0<|a|\le2\sqrt r$. If $r$ is split in $I$, the reference $A$ is good at this odd prime. Write $\pi=x+iy\in\mathbf Z[i]$ for its CM Frobenius, $x^2+y^2=r$. Over $I$ each actual $p^{h_p}$ sees $a$ congruent to one of $2x,-2x,2y,-2y$ by the fourth-power comparison. Thus
$$
       P_I(E)\ \mid\ |(a^2-4x^2)(a^2-4y^2)|
                       \ \le\ (4\sqrt r)^4.                     \tag{3}
$$
The integer on the right of the divisibility is nonzero because $a$ is odd. This pays for all possible quartic twists at once, and does not multiply separate least-prime bounds for different exceptional primes. Together with $r\le16D$ it gives (1), for instance with $P_I(E)\le65536D^2$.

## The nine class-number-one sign fields

If $k$ is imaginary of ordinary class number one, its ray group modulo $2\mathcal O_k$ is the quotient of $(\mathcal O_k/2)^\times$ by its global units. There is no order-three character if $2$ splits or ramifies. At $k=\mathbf Q(\sqrt{-3})$, its global units map onto the residue units $\mathbf F_4^\times$, again ruling out $\theta$. In the five remaining fields put $d=11,19,43,67,163$. The integer $\alpha=(1+\sqrt{-d})/2$ has nontrivial residue in $\mathbf F_4^\times$ because its minimal polynomial reduces to $X^2+X+1$. The only units are $\pm1$ and both reduce to $1$. Its norm $(d+1)/4$ is respectively $3,5,11,17,41$, in each case an odd split rational prime. At that prime the original Frobenius is the three-cycle just used. For each individual $p$, at least one difference of two true traces is a nonzero integer of absolute value at most $4\sqrt{41}<37$; this is incompatible even with the first layer. This last conclusion uses the individual congruence before multiplying the four possibilities in (3).

R1332 obtains the stronger single-prime exponent $D\gg p^{4+\eta}$ via a possibly ineffective least-three-cycle estimate. Here the new conclusions are an effective simultaneous bound in the actual full depths, the explicit nine-field check, and the Gaussian completion of the effective all-fields bound when $D>652$. A growing sign discriminant still permits a growing right side.

## Root verification and exact range of the combination

The complete source is commit04c5c2ed17e3cf301a05027f98d0233175fa2b49/blob056991dd87427a91238c4cd9864dea4f1c578c34. Root read all8180 characters and separately read all of R1332, including its residual-place orientation, the conductor-nine calculation at five and the true three-cycle good-model trace. Root also read the complete effective simultaneous theorem used in (2), its inside-biquadratic-field paragraph, and the single-ray-ideal theorem already formalized. In the source's reduced planar basis the bound follows directly from $\|v_2\|=\operatorname{covol}(\mathfrak b)/(\|v_1\|\sin\angle(v_1,v_2))\le2\sqrt{D\mathrm N\mathfrak b}$; reducing coefficients modulo two gives the stated constant16, including real quadratic fields and with no positivity condition on a generator.

For (2), the hypothesis $D>652$ makes the imaginary non-Gaussian field inside $k\mathbf Q(i)$ have discriminant greater than163 and therefore ordinary class number greater than one. The pre-existing estimate is exactly $\prod_{K_p\ne I}p^{h_p}\ll D^2(D\log^6(2D))^{24}$; multiplying it by (1), or by the nonempty-$U$ single-ray bound, gives the displayed result. No assertion for all small sign discriminants follows just from this multiplication. The separate nine-field Gaussian exclusion is valid at every $p>37$ under $U=1$, because its individual true-trace difference is smaller than37; its proof does not merely compare the four-factor product with $p$.

The varying $D,U$ remain unrestricted. This result supplies a new effective simultaneous consumer and does not establish an absolute exceptional-prime bound.
