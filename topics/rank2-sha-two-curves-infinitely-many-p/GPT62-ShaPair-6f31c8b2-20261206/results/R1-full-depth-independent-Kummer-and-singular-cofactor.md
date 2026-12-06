# R1 — Full-depth independent Kummer images and the singular cofactor distribution for the actual fixed point

**Proved (geometric target only).** We retain exactly the R112 data of Astra-ShaPair-053b0974-20261205: $E=E_{137}$, $K=\mathbf Q(i)$, $k=K(\zeta_8,\sqrt{137})$, $P=(-3136/25,77112/125)$, $R=[2i]P'$ with $P'=(-38025/289,2151240/4913)$, the generalized Jacobian $J$ for $([i]P')+(-[i]P')$, and $v=[P]-[O]+\iota(\bar\Gamma/\Gamma)$, $\Gamma=1073+840i$. Let $M=[\mathbf Z\to J]$ with $1\mapsto v$. For an odd study prime $p$ and $a\ge1$ put $A=\mathbf Z/p^a$, $L_{p,a}=k(E[p^a])$, $F_{p,a}=k(M[p^a])$. The latter is equivalently the field of $J[p^a]$ and the entire division fibre of $v$. We use the complete proofs of [R112](../../Astra-ShaPair-053b0974-20261205/results/R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md) (3f68a715d800f24504413c6e64d16d30ee588eab), in particular the full joint row/column translations at depth one, and [R116 cofactor](../../Astra-ShaPair-053b0974-20261205/results/R116-supplement-the-full-torus-value-as-an-oriented-frobenius-cofactor.md) (f13ed5254cd65836c0fb99c2f655b6acda48c480). The prior density argument e37858fe uses only depth one and congruence CRT; here we prove independence of the actual extensions, not assume it.

## 1. Full image at every depth

For all sufficiently large $p$, uniformly in $a$, the Cartan quotient is $C_{p,a}=(\mathcal O_K/p^a)^\times$, and after choosing compatible bases the exact image on $M[p^a]$ is
$$
G_{p,a}=\left\{\begin{pmatrix}
\det c&r&z\\0&c&s\\0&0&1
\end{pmatrix}:c\in C_{p,a},\ r\in A^{1\times2},\ s\in A^{2\times1},\ z\in A\right\}.
$$
In particular its kernel $H_{p,a}$ over $L_{p,a}$ has order $p^{5a}$, with central subgroup $U_{p,a}$ consisting of the upper corner alone, and
$$
G_{p,a}'=H_{p,a},\qquad G_{p,a}''=U_{p,a}.
$$
The centre here is the centre of the unipotent kernel; conjugation in the full group scales it by $\det c$.

**Cartan.** The CM action bounds the image by $C_{p,a}$. Omit the fixed bad primes and primes ramified in $k/K$. At a split $p$, ordinary good reduction gives the connected and étale idempotent summands of $E[p^a]$, each free of rank one over $A$. Inertia acts trivially on the étale summand and by the cyclotomic character on the connected summand (determinant equals the Weil cyclotomic character). This character on inertia is onto $A^\times$ over an unramified local base, since the cyclotomic extension of $\mathbf Q_p$ is totally ramified. The two places of $K$ give opposite connected summands; their inertia images generate the full Cartan. At an inert $p$, the formal group has height two, and all geometric $p^a$-torsion is formal. The series $[p^a](X)/[p^{a-1}](X)$ means the substitution $([p](Y)/Y)|_{Y=[p^{a-1}](X)}$. It has constant coefficient $p$ and its mod-$p$ order is $p^{2a-2}(p^2-1)$. Weierstrass preparation over the unramified complete local base makes it a unit times an Eisenstein polynomial of that degree: the constant term has valuation one and every nonleading coefficient of the distinguished polynomial is divisible by $p$. Its roots are exactly the primitive $p^a$-torsion formal parameters, all simple in characteristic zero, since multiplication by $p^a$ is étale there. The polynomial is irreducible and its roots generate totally ramified point extensions. Hence inertia is transitive on the primitive torsion points: the inertia orbit of any root has size equal to the ramification index of its point extension, namely the full degree. The number of these points equals $|C_{p,a}|$ and the Cartan acts freely on primitive points, proving full inertia in the inert case.

**Depth one and the abelianization.** The R112 argument gives joint surjectivity of the row and column coordinates over $L_{p,1}$ and all central translations from their commutator. Therefore $H_{p,1}$ is the entire upper unitriangular block group. For this group (and over any $A$ above) the projection $(r,s,z)\mapsto(r,s)$ is a homomorphism with kernel $U$, and the commutator corner is $r s'-r's$. Pure rows and columns give every central value, so $H'=U$. Since the Cartan is abelian, $G'\subset H$. A lift of $-1\in C$ acts on $H/U$ by $-1$ on both row and column (its determinant is one). Its commutator with elements of $H$ maps to multiplication by $-2$ on $H/U$, which is invertible for odd $p$. Thus $G'$ contains $U$ and maps onto $H/U$, giving $G'=H$ whenever the kernel is full. At depth one this already shows that the maximal abelian subfield of $F_{p,1}/k$ is exactly $L_{p,1}$.

**Lift to depth $a$.** The filtered realization of $M[p^a]$ has free pieces $\mu_{p^a},E[p^a],A$ of ranks $1,2,1$, and admits an $A$-linear splitting (not assumed Galois equivariant). In compatible bases the action is inside the displayed block group, with the same determinant relation, since $E$ is polarized. Reduction to depth one is restriction to $F_{p,1}$; $F_{p,a}$ contains $F_{p,1}$ and $L_{p,a}$. As $L_{p,a}/k$ is abelian, $F_{p,1}\cap L_{p,a}=L_{p,1}$ by the preceding abelianization. Consequently the kernel over $L_{p,a}$ surjects onto $H_{p,1}$ under reduction (restriction to $F_{p,1}$ has image the Galois group over the intersection). Its row/column projection is an additive subgroup of $A^4$, hence an $A$-submodule, surjecting modulo $p$ onto all four coordinates. Nakayama gives all of $A^4$. The commutator of pure row and pure column images gives every element of the upper corner, independently of the unknown corners of their lifts. The entire kernel is therefore $H_{p,a}$, and every lift of a Cartan element has a full coset of this kernel. The previous abelianization argument now applies at depth $a$ as well. This uses no Kummer independence conjecture at higher depth and no replacement of the specified torus correction.

## 2. Independence across distinct study primes, with fixed old-field conditions

Let $D/k$ be any fixed finite Galois extension. For every finite set $S$ of sufficiently large distinct study primes (also excluding primes ramified in $D/k$ and prime divisors of $[D:k]$), and arbitrary positive depths $a_p$, the compositum satisfies
$$
\operatorname{Gal}(D\prod_{p\in S}F_{p,a_p}/k)
 \simeq \operatorname{Gal}(D/k)\times\prod_{p\in S}G_{p,a_p}.
$$
In particular the true division fields, not merely the cyclotomic congruences, are linearly disjoint as a family over $k$.

**Proof.** First take the compositum of the Cartan fields with $D$. At primes above $p$, every other study-prime torsion field is unramified by good reduction and the prime-to-residue-characteristic torsion criterion, and $D$ is unramified by our exclusion. Inertia in the compositum maps onto each inertia subgroup of $L_{p,a_p}$ (restriction of local inertia in a finite Galois tower is onto). The inertia generation in section 1 therefore supplies every pure Cartan factor. Together with surjectivity onto $\operatorname{Gal}(D/k)$ this gives the full direct product on the Cartan quotient.

Now let $G$ be the subdirect product for the full compositum. Its derived group maps onto each $G_{p,a_p}'=H_{p,a_p}$ and is contained in $\operatorname{Gal}(D/k)'\times\prod H_{p,a_p}$. In this product each $p$-group has order coprime to all other factors, including the $D$ factor. For any element with prescribed projection to $H_{p,a_p}$, raise it to an integer divisible by all the other factor orders and congruent to one modulo $|H_{p,a_p}|$. The resulting element has precisely that projection and all other coordinates trivial. Thus $G$ contains every pure $H_{p,a_p}$; its already full Cartan-and-$D$ quotient proves the claim. This argument is at finite depth and requires no uniform effective Chebotarev estimate. It permits conditions on Frobenius in any fixed finite old extension.

## 3. Exact distribution of the original geometric cofactor including singular Cartan elements

Let $Q$ be a good degree-one auxiliary prime over $k$, and impose $Q\equiv1\bmod p^a$. In the specified torus orientation let $Z_Q=[N_Q]\bar v$, $N_Q=\#E(\mathbf F_Q)$. In a chosen generator of $\mu_{p^a}$, write the actual R116 cofactor $Z_Q^{(Q-1)/p^a}$ additively as $d_Q$. If the elliptic Frobenius is $c$, $\det c=1$, then exactly
$$
d_Q=\det(1-c)z+r\,\operatorname{adj}(1-c)s\quad\text{in }A.
$$
Define $t=\min(a,v_p(c-1))$ using the scalar $c-1\in\mathcal O_K/p^a$ (in the split case this is the minimum of the two component valuations). On the determinant-one Cartan, if $t<a$, $1-c=p^t V$ for an invertible two-by-two matrix modulo $p^{a-t}$: at split places the two components are $u,u^{-1}$, whose distances from one have the same valuation, and at inert places the coefficient ring is unramified quadratic, so a nonzero residue unit acts invertibly. The determinant term is divisible by $p^{2t}$ and its quotient by $p^{2t}$ is a unit whenever $2t<a$. The adjugate term is $p^t$ times an invertible matrix modulo $p^{a-t}$. If $t=a$, the whole cofactor is zero.

For $t<a$ and $0\le j\le a$ the exact conditional density of $Z_Q$ being a $p^j$-th power in $\mathbf F_Q^\times$, given the elliptic Cartan element $c$ with this $t$, is
$$
\boxed{
\Pr(p^j\mid d_Q\mid c)=
\begin{cases}
1,&j\le t,\\
p^{-(j-t)}\left(1+\frac1p-p^{-1-\min(t,j-t)}\right),&t<j\le a .
\end{cases}}
$$
For $t=a$ the probability is one for all $j\le a$. The notation denotes finite-group proportions, and thus actual Chebotarev densities for the corresponding invariant valuation events. Conditioning on individual Cartan elements over $k$ is legitimate since the Cartan quotient is abelian.

**Proof.** The $p^a$-power quotient of $\mathbf F_Q^\times$ is canonically isomorphic to $\mu_{p^a}$ via exponent $(Q-1)/p^a$, so $p^j$-power is equivalent to $p^j\mid d_Q$ for $j\le a$. The entire fibre over $c$ consists of independent uniform $r,s,z$ by section 1. Divide the cofactor by $p^t$ modulo $p^{a-t}$, absorb the invertible adjugate factor into one of the vectors, and obtain a bilinear dot product of two independent uniform vectors in $(\mathbf Z/p^{a-t})^2$ plus a uniform independent element of $p^t(\mathbf Z/p^{a-t})$. For $j>t$ put $h=j-t$. Let $b$ be the truncated minimum valuation of the two entries of the row. Its tail is $\Pr(b\ge i)=p^{-2i}$ for $0\le i\le a-t$. Conditional on the row, the dot product with the uniform column is uniform in the ideal generated by its entries (equal fibre cardinalities of a surjective homomorphism). Adding the uniform central term gives the ideal with exponent $\min(b,t,a-t)$. Thus the probability of divisibility by $p^h$ is $p^{-h+\min(b,t,h)}$. Put $u=\min(t,h)$. Averaging gives
$$
\begin{aligned}
p^{-h}\mathbf E[p^{\min(b,u)}]
 &=p^{-h}\left((1-p^{-2})\sum_{i=0}^{u-1}p^{-i}+p^{-u}\right)\\
 &=p^{-h}(1+p^{-1}-p^{-u-1}).
\end{aligned}
$$
This includes the empty sum $u=0$, and proves the formula. For $t=a$, both $1-c$ and its two-by-two adjugate vanish in $A$, hence so does the cofactor.

For clarity, among all determinant-one Cartan elements the tail distribution is exactly
$$
\Pr(t\ge i)=\frac{1}{m_p p^{i-1}}\quad(1\le i\le a),\qquad
m_p=\begin{cases}p-1&\text{split},\\p+1&\text{inert}.\end{cases}
$$
Indeed the determinant is product or unramified norm; its kernel at depth $i$ has size $m_pp^{i-1}$. Reduction of the kernel from depth $a$ to $i$ is onto: lift a unit of norm one and correct the norm by a rational scalar congruent to one modulo $p^i$, whose square is the inverse of the norm (Hensel, odd $p$). This proves the asserted distribution. In particular for $a=1$ the failure probability is the earlier $2/p$ or $2/(p+1)$, whereas the new formula gives all depths even when $p\mid N_Q$.

Section 2 proves these distributions jointly independently for every finite set of study primes, even after imposing fixed Frobenius conditions in $D$ with nonempty classes. The statements transfer to rational primes splitting completely in a fixed Galois $D/\mathbf Q$ containing $k$: valuation events are independent of the torus orientation, and every degree-one prime above such a rational prime gives the same rational condition, while higher-degree primes of $k$ contribute density zero. No assertion is made about an infinite simultaneous Frobenius prescription.

## 4. Consequence for possible comparison errors and exact remaining gap

For any finite metabelian Galois extension $W/k$ (which may depend on $p,a$), the joint Galois group of $W F_{p,a}$ is a subdirect product. Its second derived group projects onto $G_{p,a}''=U_{p,a}$ and has trivial projection on $\operatorname{Gal}(W/k)$, so every pure centre translation survives even after fixing the entire Frobenius in $W$. In particular adjoining finitely many $p^a$-th roots of fixed scalars from $k$ together with the CM torsion produces a metabelian extension (abelian over the abelian Cartan field, which contains the required roots of unity). Such scalar Kummer errors cannot erase the geometric central response when $p\nmid N_Q$. On a determinant-one nonsingular Cartan fibre, conditional on the joint Frobenius modulo the centre and in $W$, the additive cofactor runs uniformly through $A$ because a corner translation changes it by $N_Q z$ with $N_Q$ a unit. A putative Brandt comparison given by a fixed unit times this cofactor plus a centre-invariant scalar error would therefore still have uniform residue on those fibres. Conversely a function factoring only through the metabelian information cannot equal the geometric cofactor there except on a fraction $p^{-a}$ of each such full fibre. These are exact finite-group restrictions, not claims that the actual angular product has either of these descriptions.

The new theorem removes a possible need for higher-depth Kummer and cross-prime disjointness conjectures on the geometric side. It does **not** identify the actual Brandt angular moment with this cofactor, modulo any depth or on a positive-density auxiliary family. R121's conductor-one vanishing has not supplied that mixed response. The geometric distribution cannot by itself bound the actual usual Selmer group; neither original goal has been completed, and no new successful study prime is claimed.
