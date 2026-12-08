# A short Sturm bound for the product of all original Cartan levels, and a pole-independent bound for distinct fields

Let $E/\mathbf Q$ be non-CM. For each exceptional $p>37$ let $K_p$ be its true nonsplit-Cartan quadratic field and $P_p=p^{h_p}$ its actual integral normalizer level. Set $P(E)=\prod_pP_p$, $J=j(E)$, and
$$
 U=\prod_{\substack{s\ge5,\ v_sJ>0\\3\nmid v_sJ}}s,\qquad
 R=\prod_{\substack{s\ge5,\ v_s(J-1728)>0\\2\nmid v_s(J-1728)}}s,\qquad
 S=UR,\qquad T_r=\prod_{\substack{q\ {\rm pole}\\r\nmid -v_qJ}}q .
$$
The products defining $U,R$ are disjoint. Empty products are one. For any squarefree $T$ supported on genuine poles put
$$
              H(T)=20736\prod_{s\mid S}s(s+1)\prod_{q\mid T}(q+1),
                     \qquad H_0=H(1).                                      \tag{1}
$$

* **Two or more distinct original fields.** If two of the $K_p$ differ, then
$$
             P(E)<H_0^2,\qquad \prod_{p:K_p=K}P_p<H_0
                         \quad\text{for every attained }K.                  \tag{2}
$$
The sharper conclusions of §5 are
$$
 P(E)\le H_0^{3/2}D(H_0)\ll_\epsilon H_0^{\,3/2+\epsilon},
 \qquad D(x)=\max_{\substack{m\le x\\(m,6)=1}}2^{\omega(m)}.
$$
At most one individual field cluster can exceed $2\sqrt{H_0}$. If exactly two fields occur, $P(E)<2H_0^{3/2}$. All these estimates are independent of the number, orders and sizes of the poles, even when no fixed auxiliary prime divides all pole orders.
* **All original fields, including a single field.** If $r$ is an odd auxiliary prime for which the mod-$r$ image of $E$ is contained in neither a split nor a nonsplit Cartan normalizer, then
$$
                              P(E)<H(T_r).                                  \tag{3}
$$
In particular both choices $r=13,17$ always work when $P(E)>1$, as does every nonexceptional $r>37$. One may take the smaller of the products for 13 and 17, or use any of these other varying auxiliary primes. The bound charges only the poles whose order fails the indicated $r$-divisibility.
* **The prime three.** If $J\notin\mathbf Q^3$, (3) holds for $r=3$. If $J\in\mathbf Q^3$ put $K_3$ equal to the actual mod-three Cartan field. Then
$$
     \prod_{p:K_p\ne K_3}P_p<H_0^2,\qquad
     \prod_{p:K_p=K}P_p<H_0\quad(K\ne K_3).                                \tag{4}
$$
Here $U=1$. If $K_3$ is not contained in the compositum of the original $K_p$, then the stronger $P(E)<H_0$ holds. In particular the last bound applies to a single original field different from $K_3$.

For nonintegral $J$, write $g=\gcd_{q\ {\rm pole}}(-v_qJ)$. If $P(E)\ge H_0$, the primes $r>37$ dividing $g$ are precisely the exceptional primes $p>37$ of $E$. Indeed a nonexceptional divisor would give $T_r=1$ in (3), and every exceptional prime divides $g$ by the local Tate criterion. If $P(E)\ge H_0^2$, all these exceptional primes have the same Cartan field by (2). Also $13\nmid g$ and $17\nmid g$ whenever $P(E)\ge H_0$. This identifies the set of prime divisors above 37 under the stated inequality and does not identify the higher exponents of $g$ with the normalizer depths.

The [four small division levels theorem](../results/R2118-four-small-division-levels-bound-all-original-Cartan-depths.md) bounded $P(E)$ by an effective power $(6URT_r)^{13888|\operatorname{PGL}_2(\mathbf F_r)|}$ at $r=13,17$. It supplies the local normalization and the image exclusions used below. The coefficient tested here belongs to one joint sign fibre. For (2) the two auxiliary primes are themselves attained original primes, chosen on opposite sides of a partition of the attained fields. The support in (2) omits all poles before the Fourier coefficients are tested. Earlier direct Fourier estimates at full original conductor, including stronger bounds in the integral case, do not require a level lowered at these two different residual characteristics. The rational-cube bound [R2004](../results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md) gives the sharper discriminant test $p^2<44d$ for its individual $p\equiv1\bmod4$ and $K_p\ne K_3$. Formula (4) includes all residue classes, all original powers and the joint product on its stated side.

## 1. One normalized curve and its lowered modular forms

We can assume there is an exceptional $p>37$. The normalized rational quadratic twist $E_0$ from [the fixed auxiliary-prime theorem, §1](../results/R2118-one-fixed-auxiliary-prime-and-all-original-Cartan-depths.md) is good away from $6S$ and the genuine poles, and has multiplicative reduction at each pole; a common global quadratic twisting character suffices. At a pole $q$, $v_q(\Delta_{\min}(E_0))=-v_qJ$. Genuine poles are all prime to $6$ and all original exceptional primes. The $P_p$ and $K_p$ are unchanged by this scalar twist. All original field discriminants divide $24R$. Each $K_p$ is imaginary: complex conjugation has distinct rational eigenvalues $1,-1$ at $p$, a matrix outside the nonsplit Cartan. For a good prime $v\ne p$ not dividing $6S$, the outer sign $\chi_p(v)=-1$ implies
$$
                         P_p\mid a_v(E_0).                                   \tag{5}
$$
Indeed the outer coset consists of the conjugate-linear maps of the unramified quadratic algebra, with trace zero modulo the full level. At a pole $q$ all these characters are unramified and
$$
                   \chi_p(q)=-1\quad\Longrightarrow\quad P_p\mid q+1.      \tag{6}
$$
One may use the exact Tate criterion: unramified up to the original full level, the two Frobenius eigenvalues are the common unramified twist sign times $1,q$, and on the outer coset the trace vanishes. In particular every $P_p$ divides every pole order. At a good original prime $v=p$ its trace is zero over the integers. The good ordinary local representation has the cyclotomic and trivial inertia characters; its projective inertia contains an element of order $p-1>2$ with two distinct rational eigenvalues, impossible in the nonsplit normalizer. Thus the curve is good supersingular and the divisibility by $p$ of its trace together with the Hasse bound gives zero.

For any odd $r$, $E_0[r]$ is absolutely irreducible: the existence of an original exceptional $p>37$ excludes a rational prime-degree isogeny by [Lemos, Theorem 1.1](https://arxiv.org/abs/1702.01985), and a two-dimensional irreducible $\mathbf F_r$-representation that splits over $\overline{\mathbf F}_r$ would have image in a nonsplit torus, incompatible with complex conjugation. Modularity and weight-two level lowering supply a normalized weight-two newform $f$ of trivial character whose residual representation at $\lambda\mid r$ is this actual $E_0[r]$ over the coefficient residue field. Its level divides
$$
                 L=2^8 3^5 S^2 T_r .
$$
The restored square factors at the positive-contact primes permit imprimitive level. At $2,3$ the rational elliptic conductor exponents are at most $8,5$. At every other potentially good bad prime it is at most two. See [Brumer–Kramer, *The conductor of an abelian variety*, Theorem 6.2](https://www.numdam.org/item/CM_1994__92_2_227_0.pdf), and the explicitly tabulated dimension-one bounds and Theorem 1.1 in [Martin, *Local conductor bounds for modular abelian varieties*](https://kimballmartin.github.io/papers/modav-cond.pdf). At each multiplicative pole remove it if and only if $r\mid-v_qJ$ in the product of the level-lowering formula. This also permits $q=r$ when $r\mid-v_rJ$: after the unramified splitting twist the Tate parameter then has a unit representative modulo $r$th powers, giving the finite-flat condition. When $q=r$ and the divisibility fails, the prime is retained. See [Bennett–Mihăilescu–Siksek, *The generalized Fermat equation*, Theorem 8 and (25), p. 20](https://personal.math.ubc.ca/~bennett/BeMuSi-Springer-2016.pdf#page=20). For an actual exceptional $r>37$ every pole is removed. This is the use of an attained prime in (2).

At a good prime $\ell\nmid6S$, equality of the residual representation gives
$$
                         a_\ell(f)\equiv a_\ell(E_0)\pmod{\lambda} .        \tag{7}
$$
For $\ell\ne r$ this is the usual unramified trace equality. When $\ell=r$ is good, both levels are prime to $r$ there. The weight-two Deligne–Fontaine descriptions give a unique unramified quotient with Frobenius the reduction of the Hecke coefficient in the ordinary case, and irreducible local representation with zero Hecke coefficient in the nonordinary case. For a direct check including $r=3$, take the $f$-isogeny factor with its integer coefficient ring acting, passing within its rational isogeny class to stabilize the maximal coefficient order if needed. This preserves good reduction. Its $\lambda$-component of the $r$-divisible group has finite flat uniformizer kernel $A_f[\lambda]$, of generic dimension two over the residue coefficient field. Absolute residual irreducibility ensures that its generic representation is the same one, for any such stable lattice. Finite flat group schemes killed by $r$ over $\mathbf Z_r$ are fully faithfully determined by generic fiber here ($e=1<r-1$), so $A_f[\lambda]$ and $E_0[r]$ with this scalar extension have the same special fiber. Eichler–Shimura on the good reduction gives $T_r=F+V$ on the abelian factor for trivial character, also after this isogeny since it is an equality of integral endomorphisms in the rational isogeny category. On its ordinary étale quotient $F$ is invertible and $V=0$, so the scalar $a_r(f)\bmod\lambda$ is its arithmetic Frobenius. In the supersingular case $F,V$ are nilpotent on the local-local kernel and $FV=VF=0$, so the scalar $F+V$ is zero. The same argument applies to $E_0$, proving (7). See also [Edixhoven, Theorems 2.5–2.6](https://doi.org/10.1007/BF01232041), and the ordinary and nonordinary arguments reproduced in [Joshi–Khare, §§2.3–2.6](https://arxiv.org/pdf/math/0110071#page=4) in their stated range. If $r$ is bad for $E_0$, it lies either in the depleted $6S$ or at a genuine pole and (7) is not used there.

## 2. Finding a nonzero residual trace in a prescribed sign fibre

Let $\mathcal K$ be the compositum of the $K_p$, optionally enlarged by a specified auxiliary quadratic field of conductor dividing $W=24S$. Let $\Gamma=\operatorname{Gal}(\mathcal K/\mathbf Q)$, an elementary abelian two-group. A fibre $v\in\Gamma$ prescribes all its quadratic signs in a compatible way. Define
$$
                 Q(v)=\prod_{\chi_p(v)=-1}P_p .
$$
We need a prime in that fibre where the trace of $E_0[r]$ is nonzero modulo $r$. The following two conditions will suffice.

First suppose $E_0[r]$ is in neither sort of Cartan normalizer. Its restriction to $H=G_{\mathcal K}$ is absolutely irreducible. Otherwise the restriction of the irreducible two-dimensional module to the normal subgroup $H$ is semisimple (sum of conjugates of any simple submodule). If the two characters on $H$ are distinct, their two eigenlines are unique; both $G_{\mathbf Q}$ and coefficient Frobenius preserve the unordered pair. The image would lie in the corresponding split or nonsplit normalizer. If they coincide, $H$ is scalar, and the projective image is elementary abelian of exponent at most two. A nonidentity element of that image is a projective involution and has two distinct eigenlines over $\overline{\mathbf F}_r$ because $r$ is odd. Its pair is invariant under the whole projective image and under coefficient Frobenius, giving the same impossibility. A trivial projective image would contradict irreducibility. Thus Burnside's matrix algebra theorem gives the span of the matrices of $H$ as the full two-by-two matrix algebra over the algebraic closure. For any lift of $v$ with invertible matrix $x$, the trace functional $Y\mapsto\operatorname{tr}(xY)$ is nonzero on this span. Some element in the prescribed fibre therefore has nonzero trace.

Second suppose $E_0[r]$ lies in a nonsplit normalizer with true quadratic field $K_r$ included in $\mathcal K$ and its projective torus image contains a rotation of order greater than two. For every fibre with $\chi_r(v)=+1$ a lift has matrix $x\in\mathbf F_{r^2}^\times$ acting by multiplication. Choose a lift $g$ of a rotation of order greater than two. Then $g^2$ belongs to $H$ since $\Gamma$ has exponent two. Its matrix is multiplication by a nonscalar $t\in\mathbf F_{r^2}^\times$. The two traces of $x$ and $xt$ cannot both vanish: multiplication trace is the field trace and its pairing on the quadratic field is nondegenerate, with $1,t$ a basis. This gives the required nonzero trace in that fibre. For an actual $r>37$ the hypothesis on rotations holds by [Furiò–Lombardo, Theorem 1.5](https://arxiv.org/abs/2305.17780); in particular the full nonsplit normalizer occurs. A common scalar twist leaves unchanged the projective group and the property of nonzero trace.

In either case finite Chebotarev on the joint field carrying $E_0[r]$ and $\mathcal K$ supplies a prime $b$ in this fibre away from $6Sr$, all poles and the lowered level, with $a_b(f)\not\equiv0\bmod\lambda$. We only use existence. The size bound below comes from Sturm.

## 3. A single finite Fourier projection and the assignment of full powers

All the quadratic signs on $\mathcal K$ factor through $(\mathbf Z/W)^\times$, and their common signs identify the fibres. Define $\Phi_v$ on $\mathbf Z/W$ to be the indicator of the units mapping to $v$, and zero on nonunits. This function is invariant under multiplication by every square unit. The form
$$
                   F_v(z)=\sum_{n\ge1}\Phi_v(n)a_n(f)e^{2\pi i nz}
$$
belongs to $S_2(\Gamma_0(L))$, where $W^2\mid L$. Indeed Fourier inversion on $\mathbf Z/W$ writes $F_v$ as a linear combination of $f(z+a/W)$ for $a\bmod W$. Its coefficient at translate $a$ is invariant under $a\mapsto at^2$ for $t$ any unit, by the same invariance of $\Phi_v$. For $\gamma=\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)\in\Gamma_0(L)$, writing $\tau_a=\left(\begin{smallmatrix}1&a/W\\0&1\end{smallmatrix}\right)$, the matrix $\tau_a\gamma\tau_{-b}$ is integral with determinant one and lower-left entry $C$ if $b\equiv aD^2\bmod W$. Thus the Fourier combination is invariant under $\Gamma_0(L)$. All the translates are cuspidal at rational cusps. Its coefficients at infinity are in the coefficient integer ring even at primes dividing $W$, by the defining indicator formula.

The prime supplied above makes $F_v$ nonzero modulo $\lambda$. Sturm's congruence theorem, valid also at primes dividing $L$, gives an index $n\le [\mathrm{SL}_2(\mathbf Z):\Gamma_0(L)]/6=H(T_r)$ with $\Phi_v(n)=1$ and $a_n(f)\not\equiv0\bmod\lambda$. The full numerical index is $L\prod_{\ell\mid L}(1+1/\ell)$ and the $2,3$ factors give the $20736$ of (1). The original statement is [Sturm, Theorem 1](https://page-one.springer.com/pdf/preview/10.1007/BFb0072985), with an arbitrary prime ideal and no coprimality assumption on the level; see also [Stein, *Modular Forms, a Computational Approach*, Theorem 9.18](https://www.wstein.org/msri06/refs/stein-book-on-modular-forms.pdf#page=182). In particular $(n,6S)=1$. If $Q(v)>1$ then $n>1$. For $Q(v)=1$ the bound $Q(v)<H(T_r)$ is immediate.

For every $p$ counted by $Q(v)$, $\chi_p(n)=-1$, so there is a prime $\ell\mid n$ with **odd** valuation in $n$ and $\chi_p(\ell)=-1$. Choose one for each such $p$. At a chosen good $\ell$, multiplicativity of the normalized newform implies $a_{\ell^j}(f)\not\equiv0\bmod\lambda$ with $j=v_\ell n$ odd. In the unramified Hecke recurrence, $a_{\ell^j}$ for odd $j$ is a multiple of $a_\ell$. Thus (7) gives a nonzero integer $a_\ell(E_0)$ modulo $r$. Such a good $\ell$ cannot be any actual original exceptional prime equal to a $p$ being charged there, since its exact trace is zero by §1. For all $p$ assigned to this $\ell$, (5) gives the **whole** $P_p\mid a_\ell(E_0)$. Their product divides its nonzero absolute value and hence is at most $2\sqrt\ell<\ell$, as $\ell\ge5$. At a chosen pole $q$ there is no assumption on the local Euler factor of the lowered form and (7) is unnecessary. By (6) all assigned $P_p$ divide $q+1$. They are pairwise coprime odd numbers, so their product divides $(q+1)/2<q$.

Multiplying once for each occupied prime gives
$$
                       Q(v)<n\le H(T_r) \qquad (Q(v)>1).                      \tag{8}
$$
This applies to all fibres in the first case of §2 and to all $\chi_r(v)=+1$ fibres in the second. It keeps the original full powers even when the fields of many primes coincide. A more precise bound in the same proof replaces each charged good prime by $2\sqrt\ell$ and each charged pole by $(q+1)/2$.

## 4. Choosing the two fibres and the auxiliary prime three

In the first case of §2, choose the image of complex conjugation: all $\chi_p$ are negative and $Q(v)=P(E)$. This proves (3). The image exclusions at $13,17$ hold by the rational non-CM point theorems for the nonsplit normalizer at those levels together with Lemos's split-normalizer theorem, as verified in the [four small levels theorem, §3](../results/R2118-four-small-division-levels-bound-all-original-Cartan-depths.md). At a nonexceptional prime $r>37$ the full linear group is the image and gives the same first case.

For (2) take a fibre $v$ where two distinct attained quadratic characters have different signs; two distinct homomorphisms admit such an element. Let $c$ be the image of complex conjugation. Both $v$ and $cv$ have a positive and a negative original sign. In each fibre separately take an original auxiliary $r$ from a positive sign there. For each of these choices, the second case of §2 applies and $T_r=1$, as every original prime divides every pole order. Thus $Q(v),Q(cv)<H_0$. Since the two sign patterns are complementary, $Q(v)Q(cv)=P(E)$, proving the product bound. For any one specified cluster $K$, choose another attained $K'$ and a fibre with $\chi_K=-1,\chi_{K'}=+1$. The same argument using an original auxiliary $r$ in $K'$ bounds the entire $K$-cluster by $H_0$.

For $r=3$, [R1931, §§1 and 6](../results/R1931-original-three-torsion-cover-and-full-height.md) identifies the actual projective group. One can also check it from the three-division quartic for a short model $y^2=x^3+Ax+B$. The three partitions of the four lines into pairs have resolvent, using the pair products, $(Y-2A/3)^3+\Delta/27$. If $J\notin\mathbf Q^3$ then $\Delta$ is not a rational cube and the group contains an element of order three. Both Cartan normalizers in $\operatorname{PGL}_2(\mathbf F_3)$ have order prime to three, so the first case of §2 applies. In fact the projective group is $S_4$: it is transitive on the four lines since a fixed line or an orbit of size two is excluded by the isogeny and split-normalizer theorems, and the projective permutation sign is the nontrivial mod-three determinant. No distinction between an $A_4$-subgroup and a Cartan is needed for the trace argument.

If $J$ is a cube, the resolvent has a unique rational root, so the transitive projective group is contained in a dihedral group of order eight. Its projective complex conjugation is a transposition, fixing two of the four lines, excluding the transitive groups of order four, which act regularly. Thus it is the full dihedral group. Its cyclic rotations form the nonsplit Cartan and its true quadratic field $K_3$ is imaginary; for a chosen rational cube root $t$ of $J$ the actual field is $\mathbf Q(\sqrt{-3(t^2+12t+144)})$ by R1931. Each pole order is divisible by three and $T_3=1$. This mod-three representation is unramified away from $6S$ by the same normalized Tate formula and good reduction, so the conductor of $K_3$ divides $24S$. Include $K_3$ in $\mathcal K$. The square of a rotation of projective order four is a nonscalar, as required in §2. Formula (8) holds on the entire subgroup $\chi_3(v)=+1$. Every other attained quadratic character takes a negative value on precisely half that subgroup; taking the average of $\log Q(v)$ therefore gives half the logarithm of the product on the left of (4). This gives the joint bound, and the individual cluster bound follows by choosing any fibre positive on $\chi_3$ and negative on that cluster. Finally, if $K_3$ is not contained in the original compositum, one can combine $\chi_3(v)=+1$ with the restrictions of complex conjugation on the original compositum. This yields $Q(v)=P(E)<H_0$ as asserted. The estimates still allow the isolated coincident Cartan field, and the positive-contact product $S$ is unbounded in the general original problem.


## 5. The two pole residues and the joint $3/2$ exponent

Put $H=H_0$ and suppose at least two distinct fields occur. We will use the full sign version of the known Tate condition at any true pole $q$:
$$
                   q\equiv \chi_p(q)\pmod{P_p}\quad\text{for every }p.       \tag{9}
$$
The negative case is (6). In the positive case the Frobenius on the free rank-one module over the unramified quadratic algebra at the attained level is multiplication. It preserves the Tate cyclotomic line and acts there by a rational scalar up to the common unramified twist sign. A primitive generator of that line is a unit of the quadratic algebra, so multiplication itself must be scalar. The two Tate diagonal entries $q,1$ up to that common sign must agree. In particular $P(E)\mid q^2-1$ and $q>\sqrt{P(E)}$.

Write $A,B$ for the complete products belonging to two distinct specified fields $K_A,K_B$. Suppose $A,B>2\sqrt H$. Choose an attainable fibre negative on $K_A$ and positive on $K_B$ and use an auxiliary original prime $r$ in $K_B$. Then $T_r=1$ and the certificate index $n$ in §3 is at most $H$. Some odd-exponent factor $\ell$ of $n$ is negative on $K_A$. If it were good, its nonzero trace would be divisible by the entire $A$ and bounded by $2\sqrt H$, a contradiction. Thus there is a true pole $q\le H$ on which $K_A$ is negative. It is positive on $K_B$. Indeed $q\ne r$ and has been removed from the lowered level at $r$, so $a_q(f)$ is the residual trace of $E_0[r]$ there, equal to $\pm(q+1)\bmod r$ by the unramified Tate module and the actual multiplicative splitting sign. If $K_B$ were negative there, (9) would make $a_q(f)=0\bmod\lambda$, and the odd prime-power coefficient at this unramified index of the lowered form would vanish. That contradicts the choice of $n$. Therefore
$$
        q=-1\bmod A,\quad q=1\bmod B.
$$
Exchanging the two fields gives a true pole $q'\le H$ with $q'=1\bmod A$ and $q'=-1\bmod B$. Since $A,B$ are coprime and odd we obtain $AB\mid(q+q')/2\le H$, contradicting $AB>4H$. This proves the assertion about the second largest cluster. For exactly two fields the larger one is already less than $H$ by (2), giving the stated bound with constant two.

For an arbitrary number of fields, take the mixed sign fibre $v$ and its complement $cv$ as in §4, and take the actual witness integers $n,n'\le H$ using the two corresponding positive-side auxiliary primes. Write $P=P(E)$ and $D=D(H)$. In any witness $a$, write $b$ for the integer left after removing **all** pole prime powers. If the pole factors of $a$ at odd exponent are $q_i$, and $e_{q_i}$ is simultaneous evaluation of the original signs at that pole, then its fibre after removing the pole factors satisfies
$$
             Q\left(v_a\prod_i e_{q_i}\right)\le D\sqrt b .                 \tag{10}
$$
To verify this, if $\chi_p$ is negative on $b$, some prime of odd exponent in $b$ is negative on $\chi_p$. All primes of $b$ are good since $(a,6S)=1$. Their odd-index Hecke coefficients in the original witness remain nonzero modulo its auxiliary prime. Apply the good-prime argument of §3 using each occupied good prime once. Their absolute traces multiply to at most $2^{\omega(b)}\sqrt b$. The argument works on the two witnesses independently, including when they arose from different choices of $r$.

If one witness has no pole, its cluster product is at most $D\sqrt H$ by (10), and the complementary product is less than $H$ by (8). This gives $P<H^{3/2}D$. It remains to consider two witnesses each containing a pole. We may assume $P>H$. Otherwise the desired bound is immediate. By (9) each pole exceeds $\sqrt P$, so each witness contains exactly one pole with exponent one. Denote them by $q,q'$, allowing the possibility $q=q'$. The remaining positive integers are at most $H/q,H/q'$. For any two fibres $u,w$ one has $Q(uw)\mid Q(u)Q(w)$, since a sign negative on their product must be negative on at least one of them. Thus the product $A_{\rm same}$ over the original prime powers for which the signs at $q,q'$ **agree** satisfies
$$
 A_{\rm same}=Q(c\,e_q e_{q'})
 \le Q(v e_q) Q(cv e_{q'})
 \le {D^2 H\over\sqrt{qq'}} .
$$
For all other original prime powers the two residues in (9) are opposite. They are pairwise coprime and odd, so $P/A_{\rm same}$ divides $(q+q')/2$. Consequently
$$
 P\le D^2H{q+q'\over2\sqrt{qq'}}
      \le D^2 H\sqrt{H/\sqrt P},\qquad
 P\le H^{6/5}D^{8/5}.                                                       \tag{11}
$$
For the middle bound use $q,q'\le H$ and $q,q'>\sqrt P$. As $(b,6)=1$ one has $2^{\omega(b)}\le\sqrt b$, and hence $D\le\sqrt H$. Formula (11) is at most $H^{3/2}D$. Finally $2^{\omega(b)}\ll_\epsilon b^\epsilon$ by separating the finitely many primes with $2>\ell^\epsilon$, giving the asserted $3/2+\epsilon$ estimate.

If there is some mixed cut for which both $Q(v)$ and $Q(cv)$ exceed $D\sqrt H$, neither witness may be free of pole factors. In that case (11) gives the sharper $P\ll_\epsilon H^{6/5+\epsilon}$. This is a condition on the products of the attained powers on the two sides, without a bound on the number of fields.


## 6. Independent proof audit and remaining scope

Root, the global worker and the Kummer worker independently read the complete proof, including the final two-pole argument. Root directly verified the cited Lemos isogeny and split-normalizer theorems, Furiò–Lombardo Theorem 1.5, Bennett–Mihăilescu–Siksek Theorem 8 and its level formula, and Sturm's original Theorem 1. The fixed-level 13 and 17 exclusions and the common normalized model were checked against their complete registered predecessor, whose original sources had already been read. The conductor exponents yield (2⁸3⁵)(3/2)(4/3)/6=20736, and (24S)² divides the common level.

The trace nonvanishing proof uses the full multiquadratic kernel and an actual attainable coset. In the Cartan case the auxiliary prime is taken on the positive side of that coset; both opposite cosets in the multi-field argument have such a prime. At the residual characteristic the good coefficient identification uses the finite-flat proof given in §1, including r=3 and ramification in the coefficient ring. A removed pole in §5 is different from the attained auxiliary prime; its unramified residual trace is its signed Tate trace. The entire original prime-power level is assigned once at an odd-exponent prime factor, and a good prime equal to a charged exceptional prime is ruled out by its exact zero integer trace.

The estimates with exponents 3/2 and 6/5 retain the same two witness integers and the same original sign vectors. Their equality or overlap at a pole does not change the division into agreeing and opposite signs. These bounds remove all true pole factors when at least two fields occur. They retain the positive-contact support S, which can be arbitrarily large in the original problem; the isolated coincident Cartan field is also retained. The final absolute completion criterion has therefore not been inferred from this theorem.
