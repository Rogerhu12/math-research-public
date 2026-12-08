# R2119 — The marked three-isogeny and the virtual unit of the actual neighbor

Formal source: the complete 21,450-character note at commit `1f735988e17b634fa1a27944e324aefc5414628d`, blob `cd7ba53cdeec9ea370cfba251726c95920ee67e6`; root, height and global independently reviewed the full argument. The exact identities below were separately executed by root.

Let $E:y^2=x^3+Ax+B$ be the original non-CM elliptic curve over $\mathbf Q$, with invariants $c_4=-48A,c_6=-864B,\Delta=-16(4A^3+27B^2)$, and let $p>37$ be an attained nonsplit-normalizer prime. Write $B_b:y^2=x^3+b$. For a single $p=5\bmod12$ set
$$
 C_p=B_{-1728p^3/\Delta},\qquad \widehat C_p=B_{46656p^3/\Delta},
 \qquad F=\mathbf Q(\sqrt{p\Delta}).
$$
On $C_p$ the actual point $Y_p$ and its specific half $Z_p$ come from [the original signed halves](./R2119-exact-two-power-division-of-the-genuine-neighbors-and-isolated-primes.md), §§4–7. Thus $Y_p=2 Z_p$ and the free index of $Y_p$ has two-adic valuation one. The construction below gives a rational point $W_p$ above this *same* $Z_p$ by the three-isogeny $\pi:\widehat C_p\to C_p$. Fix $s=216\sqrt{p^3/\Delta}$ and let
$$
             \gamma_p=y(W_p)-s\quad\hbox{in }F^\times/F^{\times3}.
                                                               \tag{1}
$$
Changing the sign of $s$ inverts the class. The following statements hold for arbitrary numerator, denominator and Cartan field.

* The class has norm a rational cube. At every place over a rational prime $q\ge5$ its valuation is divisible by three. At every original denominator prime, every $q\ge5$ of integral $J$ with $3\nmid v_q(J)$, and the original prime $p$ itself, its local class is zero.
* If both two and three have only one place in $F$, $\gamma_p$ is a virtual unit at every finite place. If also $F$ is imaginary with $\mathrm{Cl}(F)[3]=0$, the actual point $Y_p$ belongs to $6C_p(\mathbf Q)$. In general the class determines the particular ideal class and unit in the usual virtual-unit exact sequence. No conclusion about their nontriviality follows merely from the infinite order of $W_p$.
* On the original $C=B_{-1728\Delta}$, the marked point $R=(c_4,c_6)$ has nonzero three-isogeny Kummer class, and this class survives rational torsion unless $[\Delta]=[-3]$ and one of two specified rationals in §6 is a cube. In particular it survives for $[\Delta]=[-3]$ if there is a pole whose order is prime to three. Wherever it survives, the free image of $R$ does not belong to $3C(\mathbf Q)_{\rm free}$.

## 1. The three preimages of the original point

On $\widehat B=B_{-27b}$ put
$$
 \pi(X,Y)=\left(\frac{X^3-108b}{9X^2},
                 \frac{Y(X^3+216b)}{27X^3}\right).
$$
This is the dual of the usual three-isogeny $B_b\to B_{-27b}$, given there by $((x^3+4b)/x^2,y(x^3-8b)/x^3)$. Both formulas preserve the identity and their composite is $[3]$ (equivalently use their degrees and differentials). The points of the kernel on either source are $O$ and the two points of abscissa zero. If $z$ is one of the three roots of the original cubic $x^3+Ax+B$, put $u_z=3z^2+A$. On $\widehat C=B_{46656\Delta}$ the following point lies over $R$:
$$
              P_z=(144u_z,2592z u_z).                                    \tag{2}
$$
Indeed the discriminant identity is $\Delta=-16u_z^2(3z^2+4A)$. Hence $64u_z^3+\Delta=144z^2u_z^2$, giving the equation of the point. Substitution in $\pi$ gives $(-48A,-864B)$ using $z^3+Az=-B$. All $u_z$ are nonzero, and distinct roots give distinct points because $Y/X=18z$. Consequently (2) gives exactly the whole fiber with its Galois action. A rational preimage would give a rational two-isogeny of $E$, which is excluded for the original prime by Lemos, *Serre’s uniformity conjecture for elliptic curves with rational cyclic isogenies*, Theorem 1.1. Over every denominator completion the canonical $\mu_2$ line of the Tate curve, invariant also under a quadratic twist, supplies a local preimage.

We recall the elementary three-descent function for later use. When $s^2=b$, a point $(x,y)$ of $B_b$ different from abscissa zero and from $O$ has class $[y-s]$ for the incoming isogeny $\pi$. Over a field containing $s$ this is a homomorphism to cube classes: intersect a nonvertical line $y=mx+h$ with the cubic. The product of the three values $y_i-s$ is $(h-s)^3$, by evaluating the monic cubic at $(s-h)/m$; horizontal and tangent intersections give the same result with multiplicities. Vertical pairs give $[y-s][-y-s]=1$. The value on $(0,-s)$ is $[-2s]$, on its inverse the reciprocal, and on $O$ it is one, by the same chord identity or a local parameter. Its kernel is the image of $\pi$. For $y-s=v^3$ set $u=x/v$, so $u^3=y+s$. A preimage has
$$
 X=3(u^2+uv+v^2),\qquad Y=\tfrac92(u+v)(u^2+uv+v^2).
$$
In the reverse direction $(Y-9s)/(3X)$ is a cube root of $y-s$ for a preimage $(X,Y)$ with $X\ne0$. The group law or the same formulas with one of $u,v$ zero give the special values. Over the quadratic splitting field of $s$, restriction on the three-primary Kummer group is injective by restriction–corestriction. Thus these computations also detect rational divisibility for a rational marked point. If $s$ is already rational use this construction over the ground field.

For example, on the splitting field of the original cubic take $s_0=4u_{z_i}(z_j-z_k)$, so $s_0^2=\Delta$. Then
$$
 y(P_{z_i})-216s_0=12^3(z_i-z_j)^2(z_i-z_k).                            \tag{3}
$$
This gives the Legendre ratio $(z_i-z_k)/(z_i-z_j)$ as the second, dual Kummer class over this field. Our local conclusions below apply to (1) in the quadratic field $F$ itself.

## 2. Compatibility of differences and a rational preimage of the actual half

For any finite nonempty set $S$ of distinct attained primes let $n=\prod_{\ell\in S}\ell$, $\epsilon\in\{\pm1\}$ congruent to $n$ modulo six, and take the original signs $h(U)$ on cyclic subgroups $U$ of order $n$. As in the [composite construction](../notes/2026-12-08-the-regular-quadratic-representation-from-all-composite-order-neighbors.md), let $a_U$ be the rational normalized modular factor with $a_U^6=\Delta_U/\Delta^\epsilon$. Transport each nonzero point $i$ of $E[2]$ to $E/U$ by the actual odd-degree isogeny. Scale the coordinates of (2) on the quotient by $a_U^{-2},a_U^{-3}$ to get $P_U(i)$ on $B_{46656\Delta^\epsilon}$. Its image is $R_U$ in the signed-point construction. The scaling of differentials or of a short model gives the same map.

For fixed $i,i'$ all $P_U(i)-P_U(i')$ agree as actual points of the order-three kernel. To verify this compare the kernel groups for $\Delta$ and $\Delta^\epsilon$. Both are defined by the square root of the displayed discriminant, with nonzero ordinates $\pm216\sqrt{\Delta}$ and $\pm216(\sqrt{\Delta})^\epsilon$. An ordering of the three nonzero two-torsion points of $E$ gives an ordering of any three preimages in (2); their successive differences are the same generator of the kernel, and reversing the orientation negates it. Transporting this ordering by the isogeny yields an isomorphism of the two kernel groups, independent of the initial ordering. Relative to the explicit square-root isomorphism this is a sign. The sign is a morphism to the constant group $\{\pm1\}$ on the connected modular curve of pairs $(E,U)$ of this fixed order. In detail, an ordering can be chosen on the finite étale two-marking cover, and the sign is unchanged under every permutation, so descends to $X_0(n)$ on the smooth locus away from the cusps and the exceptional $j$ values. Changing the differential scales the square roots by sixth powers with the coherent weights on the two sides. The sign is therefore constant, irrespective of $U$. We never need its value.

Since $\sum_U h(U)=0$, the signed sum of the $P_U(i)$ is independent of $i$. Galois acts by the same signed character as on $Y_S$, giving a rational point above $Y_S$ on its actual twist. As $2^{|S|}$ is invertible modulo three, the divided $Z_S$ is also in the image of the incoming three-isogeny. For $p=5\bmod12$ the following more precise point is used:
$$
             W_p^0=-\sum_{h(U)=-1}P_U(i)
                       \quad\text{on }B_{46656/\Delta}.                    \tag{4}
$$
The half-set contains $(p+1)/2$ subgroups, a multiple of three, so (4) is independent of $i$. The full unsigned sum of the $P_U(i)$ is zero. Its $\pi$-image is zero by the actual unsigned $p=5\bmod6$ correspondence. The full sum is independent of $i$ and rational over the generic ground field, whereas its possible nonzero values in the kernel require $\sqrt{\Delta}$. This is not rational in the generic short family (the irreducible divisor $4A^3+27B^2=0$ has discriminant order one). The generic identity of finite kernel sections specializes to every smooth pair, including square discriminants. Thus replacing the chosen half-set by its complement negates (4). The actual line signs transform by the quadratic character of $\sqrt p$; twisting (4) by $p$ gives $W_p\in\widehat C_p(\mathbf Q)$ with $\pi W_p=Z_p$, with $Z_p$ precisely the divided point in the cited formula (5), not just an unspecified half. The point has infinite order because $Y_p$ does. In particular (1) is defined and nonzero as a field element.

## 3. The original poles and the positive three-contacts

All local divisibility statements in this section are statements on the original rational point $W_p$ over the ground completion, and hence over its extensions. In residue characteristic $q\ne3$, the formal group of an elliptic curve with good reduction has uniquely invertible multiplication by three. If a rational point becomes a formal point over a finite good extension, its unique formal preimage is Galois invariant, hence descends. To see invariance take a normal closure, with the formal subgroup defined intrinsically as the kernel of reduction; the Galois descent isomorphisms preserve it.

Suppose first $q$ is an original pole. Such $q$ is prime to $6p$ and $q\ge 2p-1$. Use its Tate uniformization over an algebraic closure and choose $i$ to be the canonical $\mu_2$. Every cyclic $p$-isogeny in the sum takes $i$ to the canonical $\mu_2$ of its Tate quotient: on the multiplicative parametrizations it is the identity or the $p$th power followed by the canonical identification of Tate parameters. On the nodal reduction of a minimal Tate model in residue characteristic at least five, the unique nonzero two-torsion point of the smooth locus is the reduction of $\mu_2$. Its abscissa is the simple root of the short cubic; the other two roots specialize to the double root at the node. Thus $3z_i^2+A_U$ is a unit in the Tate short model and the discriminant of that Tate quotient has strictly positive valuation. After choosing the sixth root of $\Delta^\epsilon$ to identify the ambient curve with the good curve $B_{46656}$, the abscissa in (2) becomes $144(3z_i^2+A_U)/(a_U^2\Delta^{\epsilon/3})$. The denominator equals a cube root of $\Delta_U$ up to a unit of absolute value one. Its valuation relative to the numerator is independent of passing to the Tate short model: the numerator scales with weight four and the discriminant with weight twelve. Hence the abscissa has negative valuation for every term, so each point reduces to $O$. The same is true after twisting and summing, and $W_p$ is locally three-divisible.

Now let $q\ge5$, $q\ne p$, $v_q(J)\ge0$, and $3\nmid v_q(\Delta)$. In particular this is precisely positive $J$-contact of nonmultiple-of-three order, since $J\Delta=c_4^3$. A minimal potentially good short model has tame reduction defect $12/\gcd(12,v_q(\Delta_{\min}))$ in residue characteristic at least five. Its characteristic-zero inertia has a subgroup of order three: reduction becomes good after taking the required root of a uniformizer, with nontrivial order-three action on the good special fiber. On $E[p]$ this element has determinant one and characteristic polynomial $X^2+X+1$ (a nontrivial elliptic automorphism of order three); its projective action is fixed-point-free on $p$-lines since $p=2\bmod3$. More intrinsically take a tame generator and its prime-to-three power so that the image on both the $p$-lines and the good reduction of $\widehat C_p$ has order three. Indeed at $q\ge5$ the latter has tame order divisible by three since its coefficient has valuation $-v_q(\Delta)\bmod3$, and both tame inertia images have 3-Sylow group of order three. Tame inertia is cyclic on any joint finite good model. The point $W_p$ and character of $\sqrt p$ are unramified with respect to the choice of half-set (the half-set is inertia invariant).

On the reduced good $\widehat C_p$ this generator $g$ acts by $\zeta$ of order three, with $1+\zeta+\zeta^2=0$ as endomorphisms. It acts trivially on the order-three kernel of $\pi$ (the kernel automorphism group has order two). For each orbit of three $p$-lines $U,gU,g^2U$, transport the ordered labels $i,g^{-1}i,g^{-2}i$. Their corresponding three preimage points for $U$ differ successively by a single $T$ of order dividing three, since $g$ acts on the labels with order one or three. Reducing on the common good model, the three summands for the fixed label $i$ therefore have total
$$
 (1+\zeta+\zeta^2)\widetilde P_U(i)+(\zeta+2\zeta^2)\widetilde T=O.
$$
Over inertia the residue field is fixed, and computation on an extension containing the points does not change the reduction. Summing this identity gives formal reduction of (4); hence $W_p$ is locally three-divisible here too. This argument uses the actual cyclic action on both the edge labels and the special fiber.

## 4. All other finite places and the ordinary class group

At $q\ge5$, $q\ne p$, with $J$ integral and $3\mid v_q(\Delta)$, the valuation of $46656p^3/\Delta$ is a multiple of three. Over $F$ this coefficient is a square. Hence its valuation at every $w\mid q$ is a multiple of six. A local square/cube scaling of the short coordinates gives good reduction since the residue characteristic is at least five. Over $F_w$ both the curve and its dual have good reduction and $3$ is invertible. The local Kummer class of any rational point under the dual isogeny is unramified: over the maximal unramified extension solve the isogeny in the algebraically closed residue field and lift uniquely in the formal group. Under the cube-class realization (1), being unramified at $w\nmid3$ implies the valuation is divisible by three. One can see this directly by adjoining a cube root and, if needed, $\mu_3$ unramifiedly. This argument allows the rational place itself to ramify in $F$.

At the original $p$, the original curve has potentially good supersingular reduction. Indeed potential multiplicativity at the residue characteristic is incompatible with an inertial character ratio containing $\mathbf F_p^\times$ inside the residual projective normalizer, and the ordinary potentially good case is excluded by the established original local theorem; see the halving source, §7, and the original $p$-local criterion there. The valuation of a minimal discriminant is even. For $p\ge5$ the potentially good minimal exponents are $0,2,3,4,6,8,9,10$. The two odd exponents have defect four and force a good fiber of $j=1728$, ordinary since $p=1\bmod4$. Rescaling the original model changes the discriminant exponent by a multiple of twelve. It follows that $p\Delta$ has odd valuation at $p$, so $F$ is quadratic and ramified there, in particular $F\ne\mathbf Q(\sqrt{-3})$. Since the norm of $\gamma_p$ is $x(W_p)^3$, at any rational place with just one place in $F$ its valuation is divisible by three (the residue degree is one or two). At $p$ itself every unit of $F_w$ is a cube: its residue field is $\mathbf F_p$, $p=2\bmod3$, and Hensel's lemma applies. Hence (1) is locally a cube there.

Let $S$ consist of the primes of $F$ above those among 2 and 3 which split in $F$. The results just proved give
$$
 \gamma_p\in
 \{c\in F^\times/F^{\times3}: v_w(c)=0\bmod3\ (w\notin S)\}.
$$
The usual sequence has kernel $\mathcal O_{F,S}^{\times}/\mathcal O_{F,S}^{\times3}$ and quotient $\mathrm{Cl}(\mathcal O_{F,S})[3]$, by writing the ideal of $c$ as a cube away from $S$. In addition $\gamma_p$ lies in the kernels of localization at every prime specified as locally three-divisible in §3 and at $p$. If neither two nor three splits, there is no localization of the ideal class group. In that case, if $F$ is imaginary its ordinary units are all cubes: the sole imaginary quadratic field with a nontrivial group of units modulo cubes is $\mathbf Q(\sqrt{-3})$, already excluded. Therefore $\mathrm{Cl}(F)[3]=0$ forces $\gamma_p=1$. More generally a nontrivial value of any other local or global test of $\gamma_p$ in this case forces a nontrivial ordinary three-class. The argument does not presume such a value.

Triviality of $\gamma_p$ places $W_p$ in the image of the dual isogeny $C_p\to\widehat C_p$. Composing gives $Z_p\in 3C_p(\mathbf Q)$ and $Y_p\in6C_p(\mathbf Q)$, for the specific original signed mark. Conversely, in this single-prime setting the vanishing of $\gamma_p$ is equivalent to rational divisibility of $Y_p$ by three. Indeed $\widehat C_p(\mathbf Q)[\pi]=0$ since $F/\mathbf Q$ is genuinely quadratic. Thus any rational three-division of $Z_p$ yields exactly $W_p$ under the dual isogeny; passing between $Z_p$ and $2Z_p$ costs no factor of three in the cokernel. No distinction between Mordell–Weil nontorsion and failure of rational three-division is suppressed.

## 5. Checking the marked class at a good split place

For a rational place of good reduction away from $6p$ splitting in $F$ where the ordinate in (1) is a unit, the cubic residue of (1) can be computed from the neighborhoods of the *original* reduction. Reduce (4) after the quadratic twist by $p$, or use the explicit transfer of (3) if the splitting field of $E[2]$ and $\sqrt p$ has local degree prime to three. In particular if $q=1\bmod3$ is such a place and $[y(\widetilde W_p)-\tilde s]^{(q-1)/3}\ne1$ in the residue field, then $\gamma_p$ is nontrivial. In the imaginary, $S=\varnothing$ case it gives a nontrivial element of $\mathrm{Cl}(F)[3]$. This conditional criterion asks for an actual value on the actual point. A place splitting in $F$ need not furnish a nontrivial value.

## 6. Rational torsion in the original incoming isogeny test

Here we return to $b=-1728\Delta$ and the mark $R$ of §1, independently of $p=5\bmod12$. If $[\Delta]\ne[-3]$, then $b$ is not a square and there is no rational kernel point at $x=0$ on $C$. The only other possibility for a rational point of order three follows from $3x(x^3+4b)=0$: both $-4b$ must be a rational cube and $-3b$ a rational square. These conditions say precisely $\Delta=16w^6$ with $w\in\mathbf Q^\times$. Then $C$ is isomorphic to $B_{-432}$, since $-1728\cdot16=-432\cdot 2^6$. This fixed curve is three-isogenous to $B_{16}$ and has rank zero: it is the Mordell model of $x^3+y^3=1$, which has no rational point with both summands nonzero by Fermat for exponent three. Explicitly $X=12/(x+y),Y=36(x-y)/(x+y)$ gives $Y^2=X^3-432$. This case contradicts the already established infinite order of the original $R$. Thus for $[\Delta]\ne[-3]$ the rational torsion is prime to three and maps to zero in the isogeny cokernel; the nonzero class of $R$ from (2) survives in the free quotient.

If $[\Delta]=[-3]$, write $\Delta=-3u^2$. Then $b=(72u)^2$. Choose
$$
 t=\frac{c_6-72u}{144u},\qquad
 J=-6912\,t(t+1),\qquad
 T=(0,-72u)\in C(\mathbf Q)[3].
$$
Here $t(t+1)\ne0$. The original equation gives $c_4^3=(144u)^2t(t+1)$, so $[144u]=[t(t+1)]$ in $\mathbf Q^\times/\mathbf Q^{\times3}$. The explicit descent for the incoming isogeny now gives
$$
 \kappa(R)=[t^2(t+1)],\qquad
 \kappa(T)=[t(t+1)].                                                     \tag{5}
$$
The second class is nonzero. Otherwise $t(t+1)=w^3$ and $(4w,4(2t+1))$ is a rational point on $B_{16}$. Its rank is zero by the preceding fixed isogeny. At 5 the smooth curve has six points (cubing is bijective in $\mathbf F_5$), which bounds its rational prime-to-five torsion. At 11 its order is twelve by the same argument, excluding five-primary torsion. There is no point of rational order two since $-16$ is not a cube. Its rational group is thus precisely the three points $O,(0,\pm4)$, and $w=0$ contradicts $J\ne0$. In particular $T$ cannot be three times a rational point because it is not even in $\pi\widehat C(\mathbf Q)$. There is only one rational subgroup of order three (also immediate from the Weil pairing), so the whole three-primary rational torsion is generated by $T$.

The mark's class is itself nonzero by the two-line obstruction in §1. By (5), it equals $\kappa(T)$ precisely when $t$ is a cube, and equals $\kappa(T)^{-1}$ precisely when $t+1$ is a cube. This proves the exact torsion alternative. Changing the sign of $u$ swaps $t$ and $-1-t$, preserving it. At a pole of $J$ of order $d$ in residue characteristic at least five, $t$ and $t+1$ both have valuation $-d/2$. Consequently if $3\nmid d$ neither is a cube. The exceptional rational parameters $J=-6912w^3(w^3+1)$ are a constant cubic twist of the classical level-six entanglement parametrization: over $\mathbf Q(\sqrt[3]4)$ the change $w=-\sqrt[3]4\,z$ gives $J=2^{10}3^3z^3(1-4z^3)$. This last coordinate identification alone gives no exclusion over $\mathbf Q$.

These tests compare the specific two-torsion labels of the original $E$ with a three-isogeny of its marked Mordell curves. The separate four three-isogeny labels in the signed halving theorem control the *two*-primary class of $Z_p$. The three-primary conclusions here involve the point $W_p$ and the quadratic field $F$, which vary together with the original input.


## 7. Exact identities and the scope of the conclusion

The following certificate uses only integer polynomial arithmetic. It independently verifies the equation and image of the three marked preimages, the explicit inverse in the cube-class test, and the root-difference formula. Every assertion was executed with exact integer coefficients; the eight residual polynomials were zero. These identities supplement the Galois and local arguments above.

```python
# Polynomials in two indeterminates, with exact integer coefficients.
def C(n):
    return {} if n == 0 else {(0, 0): n}
def add(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}
def scale(p, n):
    return {k: v*n for k, v in p.items() if v*n}
def mul(p, q):
    r = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            e = (i+k, j+l)
            r[e] = r.get(e, 0) + a*b
    return {k: v for k, v in r.items() if v}
def pw(p, n):
    r = C(1)
    for _ in range(n):
        r = mul(r, p)
    return r
U, V = {(1, 0): 1}, {(0, 1): 1}
# Here U=z and V=A.
z, A = U, V
B = scale(add(pw(z, 3), mul(A, z)), -1)
D = scale(add(scale(pw(A, 3), 4), scale(pw(B, 2), 27)), -16)
u = add(scale(pw(z, 2), 3), A)
X, Y, b = scale(u, 144), scale(mul(z, u), 2592), scale(D, -1728)
assert not add(pw(Y, 2), scale(pw(X, 3), -1), scale(D, -46656))
assert not add(pw(X, 3), scale(b, -108), scale(mul(A, pw(X, 2)), 432))
assert not add(mul(Y, add(pw(X, 3), scale(b, 216))),
               scale(mul(B, pw(X, 3)), 23328))
# Here U and V are the two cube roots in the inverse construction.
Q = add(pw(U, 2), mul(U, V), pw(V, 2))
X, Y2, s2 = scale(Q, 3), scale(mul(add(U, V), Q), 9), add(pw(U, 3), scale(pw(V, 3), -1))
assert not add(pw(Y2, 2), scale(pw(X, 3), -4), scale(pw(s2, 2), 27))
assert not add(pw(add(Y2, scale(s2, -9)), 3),
               scale(mul(pw(X, 3), pw(V, 3)), -216))
assert not add(pw(X, 3), scale(pw(s2, 2), -27),
               scale(mul(pw(X, 2), mul(U, V)), -9))
assert not add(mul(Y2, add(pw(X, 3), scale(pw(s2, 2), 54))),
               scale(mul(pw(X, 3), add(pw(U, 3), pw(V, 3))), -27))
# Here z_i=U, z_j=V, z_k=-U-V.
A = scale(add(pw(U, 2), mul(U, V), pw(V, 2)), -1)
u = add(scale(pw(U, 2), 3), A)
s0 = scale(mul(u, add(U, scale(V, 2))), 4)
assert not add(scale(mul(U, u), 2592), scale(s0, -216),
               scale(mul(pw(add(U, scale(V, -1)), 2), add(scale(U, 2), V)), -1728))
# The small torsion bounds used in section 6.
def points(q):
    return 1 + sum((y*y - x*x*x - 16) % q == 0
                   for x in range(q) for y in range(q))
assert points(5) == 6 and points(11) == 12
print("eight exact polynomial identities; B_16 point counts 6 and 12")

```

The only fixed rank-zero input in §6 is Fermat's theorem for exponent three. The displayed birational transformation to the Fermat cubic and the displayed three-isogeny identify exactly the curves being used. A primary author exposition with a complete Eisenstein-integer proof is [Dietmar Salamon, *Euler's proof of Fermat's Last Theorem for the exponent three*](https://people.math.ethz.ch/~salamon/PREPRINTS/FERMAT.pdf); this is a classical theorem, not a rank inferred from a finite point search. The exclusion of rational cyclic isogenies uses [Lemos, Theorem 1.1](https://arxiv.org/pdf/1702.01985).

The theorem gives an actual three-division test on the specified neighbor. Its vanishing alternative asserts divisibility by six, while the earlier two-primary result still makes the free index have exact two-adic valuation one. These are compatible. Neither a nontrivial class-group element nor a rank-zero conclusion is asserted when the actual cube class has not been proved nonzero. The quadratic field, the point, and every imposed local condition arise from the same original elliptic curve and original exceptional prime.
