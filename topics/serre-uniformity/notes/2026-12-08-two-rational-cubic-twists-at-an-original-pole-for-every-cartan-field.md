# Two rational CM rank tests for every original Cartan field at a large denominator

Let $E/\mathbf Q$ be non-CM and let $p>37$ be an attained exceptional prime, with original quadratic Cartan field $K$. Write $d_K$ for its quadratic class, and $d_2$ for the sign character of $E[2]$, identified with its quadratic class (including $1$). Let $J=j(E)$ be nonintegral, and write $D_J$ for its positive reduced denominator. Put $A_b:Y^2=X^3+b^2$, with $b$ viewed modulo rational cubes, and use superscript $(d)$ for a quadratic twist. The following two rank tests apply to the *same original point* and require no bound on $|\operatorname{disc}K|$, its class number, or on the numerator of $J$.

Set
$$
 {\cal L}(p)=\frac{p(p-1)}2\log\!\left(\frac{p(p+1)}{p-1}\right).
$$
For each of the choices in the table define $d=3$ in the column with $v_2(s)=2$, and $d=6$ for every other entry. A dash gives no choice in that column.

| $p\bmod9$ | $s$ with $v_2(s)=2$ | $s$ with $v_2(s)\ne2$ |
|---|---|---|
| $1,8$ | — | $p,\ p^2$ |
| $2$ | $4p$ | $2p^2$ |
| $4$ | $4p^2$ | $2p$ |
| $5$ | $4p^2$ | $2p$ |
| $7$ | $4p$ | $2p^2$ |

Let $e\in\{1,-1\}$ be determined by $e\equiv-(dp/3)\pmod3$, and let
$$
              \delta=
                d_2^{\mathbf1_{d=6}}\,
                d_K^{\mathbf1_{p\equiv2\pmod3}}.
$$
For each individual entry put $B_s=A_{sJ^e}^{(\delta)}$. Then
$$
     \operatorname{rank}B_s(\mathbf Q)=0
                \quad\Longrightarrow\quad
                 \log D_J\le {\cal L}(p).                       \tag{1}
$$
Consequently above this threshold *both* indicated rational curves have positive rank. This includes every attained Cartan level $p^h$ with $h\ge2$ and a pole: already one pole with order divisible by $p^2$ gives $\log D_J\ge p^2\log(2p-1)>{\cal L}(p)$. The estimates apply to any $p>37$ here, without any density exception in $p$. Nothing in (1) gives a rank bound for arbitrary Mordell twists.

For $p\equiv1\bmod3$, [R15](../results/R15-ramification-splitting-and-cube-numerator.md) gives $J=a^3/b^p$ for the reduced numerator and denominator, with $b>0$. Thus the cubic classes in the width-$3p$ and width-$6p$ tests respectively simplify to $sb$ and $s/b$. The numerator disappears. For $p\equiv2\bmod3$, the classes are respectively $sJ$ and $s/J$. The exponents for widths $3p$ and $6p$ are opposite. When both entries have width $6p$, they have the same exponent.

## The actual modular elliptic curve and the marking types

Each listed $s$ is a cube in $\mathbf Q_3$ since $s\equiv\pm1\bmod9$. At $3$ the elliptic curve $A_s$ has the type of $A_1$, the two-dimensional standard representation of $\mathrm{PGL}_2(\mathbf F_3)/V_4=S_3$. Restricted to $\mathrm{SL}_2(\mathbf F_3)$ it has the two nontrivial cubic characters. For example $A_1$ has conductor $36$ and minimal discriminant $-432$; the exponent two of its conductor at $3$ and the discriminant valuation three give cyclic tame inertia of order four, inverted by Frobenius. This is the primitive fourth-character cuspidal type at $3$.

At $2$, an odd $2$-adic unit is a cube. A change to $Y^2+Y=X^3$ for $A_4$ gives good reduction when $v_2(s)=2$. For $v_2(s)=0$ or $1$, $A_s$ has tame inertia of order three: the curve and its cubic twist both acquire good reduction over the maximal tame extension, and its discriminant valuation $4$ or $8$ forces a multiple of three. Near the good $j=0$ model this good reduction is achieved over an unramified extension followed by a cubic tame extension, for $A_1$ and its cubic twists. Its level-two type is the sign of $\mathrm{GL}_2(\mathbf F_2)=S_3$: the two nontrivial characters of $\mathbf F_4^\times$ are interchanged by Frobenius, and the corresponding cuspidal representation has dimension one and nontrivial unipotent character. Thus translation at $2$ acts by $-1$.

The only other bad prime is $p$. There the minimal discriminant valuation is $4$ or $8$. The twist has good reduction over an unramified extension followed by a cubic tame extension. Its two tame inertia characters are reciprocal characters of order three. When $p\equiv2\bmod3$, Frobenius interchanges them and the level-$p$ type $V$ is the cuspidal representation associated to the nontrivial cubic character of $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. When $p\equiv1\bmod3$, the CM prime splits, giving two ramified local characters with reciprocal tame reductions $\alpha,\alpha^{-1}$ of order three. The level-$p$ type is the finite principal series induced from $(\alpha,\alpha^{-1})$. All these finite types have trivial scalar character. In particular the conductor of the actual elliptic curve $A_s$ is $(dp)^2$. Its weight-two rational normalized newform provides a modular parametrization on $X_0((dp)^2)$, up to rational isogeny.

Use the full arithmetic curve $X(dp)$ with *all* Weil-pairing components, and pull back this parametrization via the two cyclic neighboring quotients attached to a split-diagonal marking. Its normalized differential at the standard Tate cusp has expansion $\sum a_n(A_s)t^n\,dt/t$, in the parameter of width $dp$, up to a fixed scalar; normalize its first coefficient to one. This vector and its marking translates lie in the single automorphic representation attached to $A_s$. More precisely this is right translation of its normalized adelic newvector by the diagonal change of lattice at each of $2$ (if present), $3$, and $p$. It uses no extension by zero from a single geometric component. In the cuspidal type the translated newvector generates the indicated finite representation by Loeffler–Weinstein, Theorems 3.5–3.6. In the split principal case this follows also from the induced model: reduction of $\mathrm{GL}_2(\mathbf Z_p)$ modulo $p$ identifies the $K(p)$-fixed space of the induced representation with the stated irreducible principal series on $\mathbf F_p$. For the integral and moduli conventions see the [double-depth CM calculation](2026-12-08-the-cubic-quotient-of-the-diagonal-character-and-a-mordell-curve-at-every-original-pole.md).

## The line on the original nonsplit Cartan

In $G=\mathrm{PGL}_2(\mathbf F_p)$ let $C$ be the original nonsplit Cartan (order $p+1$), $w$ an element of its other normalizer coset, and $U$ the additive subgroup at the chosen cusp. The line $V^C$ has dimension one. In the principal series model $V$ consists of sections over $\mathbf P^1(\mathbf F_p)$, a simply transitive $C$-set. A reflection fixing a point in this model has diagonal ratio $-1$, so its action on the invariant line is $\alpha(-1)=+1$. In the cuspidal case the character on a regular element of $C$ is $-\beta(z)-\beta(z)^{-1}$ with $\beta$ of order three, while its value at the identity is $p-1$. Averaging gives dimension one. Each element of the other normalizer coset is an involution; half the coset consists of split involutions (character zero), and half of nonsplit involutions (character $-2$ since $\beta$ is odd order and takes value $1$ on the order-two element of $C$). Thus $w$ has eigenvalue $-1$ on the line. The eigenvalue is exactly the contribution from $K$ in $\delta$.

Write $e_C$ for averaging over $C$ and $e_a$ for Fourier projection on $U$ of nonzero additive frequency $a\bmod p$. The rank of $e_a$ is one in both finite types: for the principal series use the affine orbit of $U$ in the induced model and its fixed point at infinity, and for the cusp type use its restriction to $U$ (the regular representation minus the trivial one). Put
$$
         T_a=p(p+1)\operatorname{tr}(e_Ce_a).
$$
The character of $V$ takes rational integer values, because its parameters have order three. Thus $T_a\in\mathbf Z[\zeta_p]$, by expanding both projectors in group elements. In the unitary model their trace is real and nonnegative, so $T_a\in\mathbf Q(\zeta_p)^+$. These numbers form one Galois orbit with multiplicities indexed by nonzero $a$ modulo sign. Every one is positive. Otherwise conjugacy gives zero for all $a\ne0$, which would make $V^C$ also $U$-invariant. The subgroup generated by $C$ and $U$ contains $\mathrm{PSL}_2(\mathbf F_p)$: since $C$ acts transitively on $\mathbf P^1$, it conjugates $U$ to the opposite root group, and the two root groups generate that subgroup. Neither finite irreducible of dimension greater than one can have a vector fixed by this normal subgroup with quotient of order two. Also $\sum_{a\ne0} T_a\le p(p+1)$ by orthogonality of the additive projectors. Hence for any $a\ne0$,
$$
  1\ \le\left|N_{\mathbf Q(\zeta_p)^+/\mathbf Q} T_a\right|
       \ \le\left(\frac{p(p+1)}{p-1}\right)^{(p-1)/2}.           \tag{2}
$$
This remains a *single* norm at all poles. Any conjugate Cartan in a Tate frame is $bCb^{-1}$ for an affine element $b$ normalizing $U$, since $G=B C$ by transitivity on the projective line. Conjugation by $b$ only relabels $a$.

## Arithmetic descent and the pole bound

Let $x$ be a full marking of the original curve. In its Jacobian component take $Z(x)=h[x]-D_{\mathrm{cusp}}$, with $D_{\mathrm{cusp}}$ the sum of cusps of that component and $h$ its degree. Use the copy of the actual rational modular homomorphism to $A_s$ and its marking translates, allowing external algebraic coefficients and holding them fixed in the tensor with the postcomposition embedding of $M=\mathbf Q(\sqrt{-3})$. The marking changes are rational on the full arithmetic curve. At $3$ restrict to the chosen Weil-pairing component over $M$ and project to the unique cubic line supporting the first frequency. At $2$, if included, the action is sign. At $p$ project to the line $V^C$. Every tensor evaluation on these lines has, over $G_M$, character
$$
                      \delta\,\kappa_J^e .
$$
Indeed $t_3=E_4/\eta^8$ has cube $j$ and its transformation by unit translation is $\zeta_3^{-1}$. It is defined over $M$ on the chosen level-three component and $t_3(x)$ is an actual cube root of $J$. Under translation by $dp/3$, which fixes the other markings, the first coefficient has eigenvalue $\zeta_3$ while $t_3$ transforms by $\zeta_3^{-dp/3}$. Since $dp/3$ is a unit modulo three and equals its inverse there, the physical character is exactly $\kappa_J^e$. The $3$-part is read only on $G_M$, whose determinant modulo three is one. The character at $2$ is the actual sign of $E[2]$; at $p$ use the just computed normalizer eigenvalue. There is no additional Hecke-character Galois factor: the starting target and its modular homomorphism are defined over $\mathbf Q$.

The coordinate change $(X,Y)\mapsto(z^2X,z^3Y)$, $z^3=J^e$, has Galois quotient $[\kappa_J^{-e}]$ with $[\omega](X,Y)=(\omega X,Y)$. A quadratic twist then cancels $\delta$. Thus $P=\Phi Z(x)$ for each of these maps, modulo torsion and with the external coefficients, lies in the rational tensor of $B_s(M)$. The ranks over $\mathbf Q$ and its $-3$ twist agree since the rational three-isogeny for a Mordell curve also exists after quadratic twist. Therefore if $B_s(\mathbf Q)$ has rank zero, every such evaluation has zero abelian logarithm.

Fix one pole $q$ of $J$, let $n_q=-v_qJ$, and use the original Tate frame at a place over $q$. The attained Cartan level implies $p\mid n_q$ and $q\equiv\pm1\bmod p$, hence $q\ge2p-1$. The Tate parameter of width $dp$ has valuation $s_q=n_q/(dp)$. The split reference has integral expansion with first coefficient one in this frame. Its deck translates remain integral at $q$: $q\nmid dp$, the full model has smooth geometric components, and the normalized newform on each has integral expansion at its standard cusp, so extends over the valuation ring (a nonzero section after clearing a minimal denominator cannot reduce to the zero germ at a smooth cusp on an irreducible component). At $3$ the projector onto the above cubic line keeps the first coefficient one. At $p$ next apply $e_a$ for the Chinese-remainder frequency of index one and then $e_C$. All denominators here divide finite group orders prime to $q$. The latter output is a permissible eigenmap, and its first expansion coefficient is exactly
$$
              \operatorname{tr}(e_Ce_a)=\frac{T_a}{p(p+1)}.
$$
Indeed the first coefficient functional factors through $e_a$, and $e_a e_C e_a=\operatorname{tr}(e_Ce_a)e_a$ since $e_a$ has rank one. This gives an algebraic integral first coefficient at $q$ without making any claim that $T_a$ is a unit. Every later nonzero coefficient has index $1+dj$, $j\ge1$, by the chosen $3$-character and by the $2$-sign when $d=6$.

By Manin–Drinfeld, the logarithm of this map on $Z(x)$ is $h$ times its termwise differential integral from the specializing cusp, cuspidal constants contributing zero. If the logarithm vanishes, integrality of all later coefficients gives
$$
                    v_q(T_a)\ \ge\ d s_q=\frac{n_q}{p}.          \tag{3}
$$
To see the division in the integral, for $j=1$ the denominator $1+d$ is a unit at $q$, while for $j\ge2$ we have $q^j>1+dj$ and $v_q(1+dj)\le j-1\le d(j-1)s_q$. Thus every later term after division by the first parameter has valuation at least $d s_q$, including poles of smallest allowed order. Taking the norm of the same nonzero integer in (2) at all the different rational $q$, (3) yields $D_J\mid |N T_a|^p$ and proves (1). The argument tests one specified elliptic curve at a time; it has no averaging over possible Cartan fields or possible elliptic curves.

## Rank growth over one pure cubic field determined by the prime

Let $B_a$ denote $Y^2=X^3+a$ for $a\in\mathbf Q^\times$. Let $\Delta,c_4,c_6$ be the discriminant and invariants of any rational Weierstrass equation for the original $E$. Put $\epsilon=1$ for $p\equiv1\bmod3$ and $\epsilon=-1$ for $p\equiv2\bmod3$. Take $t=1$ in the first case and a rational representative of $d_K$ in the second. Put $a=\Delta^\epsilon$. Before multiplying the Mordell coefficient by $s^2$, the two types of tests have these rational forms:
$$
 d=6:\ B_{t^3a},\qquad d=3:\ B_{t^3a^2}.                         \tag{4}
$$
Indeed $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$ represents $d_2$. With $d=6$ the exponent in the table is $e=\epsilon$. The ratio of the coefficient $(J-1728)^3J^{2e}$ to $\Delta^\epsilon$ is a rational sixth power: for $\epsilon=1$ it is $(c_4c_6/\Delta)^6$, and for $\epsilon=-1$ it is $(c_6/c_4)^6$. With $d=3$ use $e=-\epsilon$; $J^{-2\epsilon}/\Delta^{2\epsilon}=c_4^{-6\epsilon}$. Twisting by $d_K$ supplies $t^3$. Changes of Weierstrass model or of squareclass representatives only scale the resulting equations by rational sixth powers.

Let $F_p=\mathbf Q(\sqrt[3]{s})\subset\mathbf R$ for either entry of the table, taking the real cube root. Both entries determine the same field. The pair is $p,p^2$ for $p\equiv1,8\bmod9$, and the product of the entries is $(2p)^3$ in the other rows. For any $u\in\mathbf Q^\times$ there is an exact rank identity
$$
  \operatorname{rk} B_u(F_p)=
  \operatorname{rk} B_u(\mathbf Q)+
  \operatorname{rk}B_{us^2}(\mathbf Q)+
  \operatorname{rk}B_{us^4}(\mathbf Q).                           \tag{5}
$$
To verify it, write $\gamma=\sqrt[3]{s}$, $M=\mathbf Q(\omega)$, $\omega$ a primitive cube root of unity, and $L=MF_p$. On $B_u(L)\otimes_{\mathbf Z}\mathbf Q$ the endomorphism $[\omega]:(X,Y)\mapsto(\omega X,Y)$ gives an $M$-vector space. A generator $\sigma$ with $\sigma\gamma=\omega\gamma$ acts $M$-linearly, and its three eigenspaces form a direct sum. Complex conjugation preserves each eigenspace by semilinearity and $c\sigma c=\sigma^{-1}$. For $j=0,1,2$ the isomorphism from $B_{us^{2j}}$ to $B_u$ over $F_p$ sends $(X,Y)$ to $(X/\gamma^{2j},Y/s^j)$. Applied to rational points, it gives exactly the $c$-fixed rational space in the $\omega^j$-eigenspace: the inverse map cancels the $\sigma$ action and is fixed by $c$. Finite-group invariants commute with rationalization, giving (5).

Assume $\log D_J>{\cal L}(p)$. For $p\equiv1,8\bmod9$, (1), (4) and (5) give a rank increase of at least two on $B_{t^3a}$ from $\mathbf Q$ to $F_p=\mathbf Q(\sqrt[3]{p})$. At the other four residues, each curve in (4) has rank increase at least one over the same $F_p$. The field is independent of $E,J,K$, and of all primes supporting $\Delta$.

For all $p\equiv1\bmod3$, $B_\Delta(\mathbf Q)$ already has a point of infinite order. The curve $Y^2=X^3-1728\Delta$ has the rational point $(c_4,c_6)$ and is rationally isogenous to $B_\Delta$: the usual rational three-isogeny on a Mordell curve gives $B_{-27\Delta}$ as target, followed by the change of scale $2$. At any actual pole $q$ we have $q\ge2p-1$. After extending $\mathbf Q_q$ and changing coordinates to the good model $Y^2=X^3+1$, the abscissa of the marked point has valuation $v_qJ/3<0$. It lies in the kernel of reduction. Every rational torsion order is prime to $q$ by Mazur's torsion theorem, and this kernel has no nonzero torsion of such an order. The marked point is therefore nontorsion. In particular the rank of $B_\Delta(F_p)$ is at least three for $p\equiv1\bmod9$ above the threshold and at least two for $p\equiv4,7\bmod9$ above it.

In the $p\equiv1\bmod9$ row the root numbers of $B_\Delta,B_{p^2\Delta},B_{p^4\Delta}$ coincide, including when $p\mid\Delta$ in an integral model. The three are isomorphic locally at $2$ and $3$ since $p$ is a cube in both local fields. For a prime $q\ge5$ the sign for $B_u$ equals $1$ for $v_q u\equiv0\bmod6$, $(\tfrac{-1}{q})$ for odd valuation, and $(\tfrac{-3}{q})$ for valuations $2,4\bmod6$. Away from $p$ the valuations agree. At $p$ the shifts by two and four preserve parity and $(\tfrac{-3}{p})=1$. The real local signs are equal as well. See [Desjardins, *Root number of the twists of an elliptic curve*, Proposition 3.1 and the sextic-twist calculation](https://pure.mpg.de/rest/items/item_3275826_2/component/file_3275828/content).

Thus when the original discriminant curve has sign $-1$ in this row, both central values vanish by their functional equations. Further, the nontorsion point rules out the initial condition $\operatorname{Sel}_3(B_\Delta/M)=0$ in [Ray–Shingavekar, *Rank distribution in cubic twist families of elliptic curves*, Theorem A](https://doi.org/10.4064/aa240824-28-11). Formula (5) gives the rank increase on the indicated original curve and prescribed extension. The converse exclusion at this stage still requires an arithmetic upper bound on that increase or a rank-zero input for one of the two specific twists.
