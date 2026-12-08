# R2118 supplement — A character at twice the actual Cartan level and its exact tame conductor

Status: proved. The hypothesis is the actual normalizer representation at level $p^h$; its matrix coefficients give a character at modulus $p^{2h}$ without asserting that the original representation lies in a normalizer at that modulus.

Let $E/\mathbf Q$ be non-CM, $p>37$, $P=p^h$, $h\ge1$. Suppose the *actual* representation on $E[P]$ takes values in the normalizer of a nonsplit Cartan. Let $K$ be its imaginary quadratic quotient field. It is inert at $p$. Write $O=\mathbf Z_{p^2}$ and put a bar on the nonidentity automorphism. Fix the Cartan embedding for which the character $\lambda_h$ on $G_K$ has the orientation of the local Lubin–Tate character $\psi$ for $K_p$ in [the full-depth comparison](R2118-full-depth-inertia-and-principal-ideals.md).

There is a character $a:G_K\to(O/P^2)^\times$ with
$$
 a\bmod P=\lambda_h,\qquad a+\bar a=\operatorname{tr}\rho_{E,P^2}|_{G_K},
 \qquad a\bar a=\det\rho_{E,P^2}|_{G_K}.
 \tag{1}
$$
On $I_p$ it is $\psi\bmod P^2$ times the Teichmüller lift of $(\lambda_1/\psi_1)|_{I_p}$, where $\psi_1$ is the reduction of the chosen $\psi$. This correcting character has order dividing $12$. At a rational pole $q$ of $j(E)$ put $n_q=-v_q(j)$ and $s_q=v_p(n_q)$. The level-$P$ Tate criterion gives $s_q\ge h$. For every prime of $K$ over $q$, the inertia image under $a^{12}$ has exact order
$$
                         p^{\max(0,\,2h-s_q)}.                       \tag{2}
$$
At every other prime away from $p$ the character $a^{12}$ is unramified. Thus its prime-to-$p$ conductor is the product, to exponent one, of exactly the primes above the poles with $s_q<2h$. The assertions include poles at $2,3$. At $p$ the original curve has potentially good reduction.

## The diagonal coefficient

Choose any lift of a Cartan basis to level $P^2$. Every endomorphism of the two-dimensional lattice modulo $P^2$ acts by $z\mapsto a z+b\bar z$. Indeed $O/\mathbf Z_p$ is unramified quadratic and $p$ is odd. For $g\in G_K$ the coefficient $b_g$ is in $PO/P^2$. In the composition the term $b_g\bar b_{g'}$ is zero. Thus $g\mapsto a_g$ is a character and (1) follows from the trace and determinant in this basis. Changing the lift by $1+P X$ does not change its diagonal coefficient since the commutator of $X$ with multiplication by a scalar in $O$ has zero diagonal coefficient. Rescaling the Cartan basis by an $O$-unit likewise preserves it. Reversing the two embeddings conjugates $a$ everywhere.

The outside automorphism of $K$ carries $a$ to $\bar a$. Indeed such a reversing matrix is $z\mapsto cz+d\bar z$ with $c\in PO/P^2$, $d$ a unit. It is a product of a semilinear invertible map and a basis change congruent to the identity modulo $P$. Formula (1) concerns $G_K$. In particular it does not assert a Cartan action on the original $E[P^2]$.

## A finite flat group realizing the diagonal character

Use $L=K_p(p^{1/12})$ and let $A$ be the good supersingular model there. Here $e(L)=12<p-1$. The $\mathcal O/P$-action on $A[P]$ extends uniquely from its generic fibre by Raynaud's full faithfulness. Use $O=\mathcal O$ throughout. Tensor the finite flat group $A[P^2]$ over $\mathbf Z/P^2$ with the free rank-two coefficient module $O/P^2$. Concretely this is the product $D=A[P^2]^2$ with the tensor-factor action supplied by the two by two multiplication matrices. On $D[P]$ the action from $A[P]$ and the coefficient action commute. The two idempotents of $(O/P)\otimes_{\mathbf Z/P}(O/P)$ give $D[P]=G_+\oplus G_-$. Both groups are isomorphic as underlying finite flat groups to $A[P]$. This follows by applying $U\otimes_{\mathbf Z/P}(O/P)\simeq U\oplus U^{\rm conjugate}$ to an $O/P$-module object $U$. Choose $G_+$ so that its tensor coefficient character is $\lambda_h$.

Form the actual finite flat group
$$
                 X=([P]^{-1}G_+\ \text{in } D)/G_- .               \tag{3}
$$
The inverse image is a flat pullback of the finite flat surjection $D\to D[P]$, and the quotient by the finite flat closed subgroup exists. After tensoring the lifted Cartan frame with $O$, the two coordinates split. In this frame the original matrices over $O/P^2$ have two diagonal entries $a_g,\bar a_g$ and off-diagonal entries divisible by $P$. The inverse image permits any first coordinate and a second coordinate divisible by $P$. The quotient kills this second coordinate. Consequently $X(\bar L)$ is free of rank one over $O/P^2$ and realizes precisely $a|_{G_L}$. Multiplication by $P$ on $X$ has image and kernel $G_+$, compatibly with its coefficient action.

Here are details that also give the freeness needed on the integral module. For $1\le j\le2h$ take the closure $X_j$ of $X(\bar L)[p^j]$. It is finite flat; for $i<j$, multiplication by $p^i$ on $X_j/X_i$ is generically an isomorphism onto $X_{j-i}$. Both schemes are finite flat, so the morphism and its inverse extend by Raynaud. These are the actual consecutive multiplication maps by uniqueness. In particular $X_1$ is, with coefficient orientation, $G_+[p]$. For the contravariant Breuil–Kisin module $M$ write $S=W(k)[[u]]$, $S_j=S/p^j$ and $D_0(u)=u^{12}-p$. The exact anti-equivalence applied to the two maps through $X_h$ gives $\ker(P:M\to M)=PM$ and $M/PM\simeq M^*(G_+)$, free of rank two over $S_h$ by the elliptic truncated group. Lift a basis to get a surjection $S_{2h}^2\to M$. An element in its kernel belongs to $P S_{2h}^2$. If it is $Pz$, then the image of $z$ lies in $PM$, so $z\bmod P=0$ by the basis modulo $P$. This proves injectivity. The same exact multiplication sequences identify $M/pM$ with the module of $X_1$.

The two coefficient idempotents in $O\otimes S_{2h}$ give two free rank-one modules, permuted by Frobenius on their indices. Their ranks can equally be read modulo $p$. We identify the two Frobenius coefficients in that reduction before lifting them. On $I_L$, the residual character on $X_1$ is the residual Lubin–Tate character in the chosen orientation by R21/R294. Its quotient with this Lubin–Tate character on $G_L$ factors through the unramified quotient and is finite. A finite unramified base extension makes the two residual representations $O/p$-linearly isomorphic. Raynaud then identifies the finite flat groups, and their Breuil–Kisin modules are isomorphic. For the Lubin–Tate module the two coefficients are a unit and $D_0$ times a unit before reduction. This follows from its height two, dimension one and integral $O$-action by the determinant calculation in the full-depth comparison. Thus the two coefficients modulo $p$ have $u$-valuations $0$ and $12$ in definite positions.

At level $2h$ the first coefficient is therefore a unit. The height-one condition puts $D_0$ in the ideal generated by the other coefficient $b$. Reducing $D_0=b t$ modulo $p$ gives $v_u(\bar t)=0$, hence $t$ is a unit. We obtain the same factors $1,D_0$ as for the reference Lubin–Tate group at level $2h$. The unit changes of basis solve $z/\varphi^2 z=d$ for a unit power series: solve on Witt constants after a finite residue extension by successive multiplicative and additive Lang equations, then use the $u$-adic product of successive $\varphi^{2j}$-iterates on the constant-one factor. This gives an isomorphism of the finite flat groups at level $P^2$ after a further finite unramified extension. In particular $a=\psi\bmod P^2$ on $I_L$. The quotient on $I_p$ factors through $I_p/I_L$, of order $12$, so it is the unique Teichmüller lift of its residual value. This proves the local assertion. The original elliptic group at level $P^2$ has been used only to form (3).

The integral inputs here are Raynaud, Théorème 3.3.3 and Corollaire 3.3.6(1), and Hattori, Theorem 2.1, its exact anti-equivalence and its compatibility with the generic fibre. [Raynaud, p. 268](https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=28). [Hattori, p. 8](https://www.comm.tcu.ac.jp/shinh/cansubHMF/cansubHMF-r1.pdf#page=8).

## The exact tame conductor and the principal idèle

At a potentially good prime $q\ne p$ the finite inertia acts on the special elliptic curve and every inertia element has order dividing $12$. At a potentially multiplicative prime the integral Tate action on inertia, after the sign twist, has the form $1+n_q t_p N$ for a primitive rank-one nilpotent $N$. Here $t_p$ runs through $\mathbf Z_p$, since $q\ne p$ and $p$-power roots of a unit are unramified over the strict henselian local field. Passing to $G_K$ and killing the quadratic twisting sign costs an index dividing four, prime to $p$. For completeness, finite levels can first be considered separately, so the Kummer assertion uses only Hensel over finite unramified extensions. Write $Nz=A z+B\bar z$ in the lifted marking. As $N\bmod p$ is nonzero nilpotent, $A\bmod p$ is nonzero: otherwise $N\bmod p$ would be an invertible multiple of conjugation, or zero. In fact $\operatorname{Tr}(A)=0$. It follows that the image of $a^{12}$ on inertia is generated by $1+12 n_q A$ when $s_q<2h$, since all quadratic terms vanish modulo $P^2$. This proves (2). Wild inertia at $q$ has trivial image in this $p$-group, so each ramified conductor exponent equals one.

Let $\mathfrak m$ denote this product of prime ideals. For a $p$-unit $\alpha\in K^\times$ prime to $\mathfrak m$, suppose its residue at each $\mathfrak q\mid\mathfrak m$ is a $p^{2h-s_q}$-th power in the full residue field. Then
$$
                     a^{12}((\alpha))=\alpha^{12}\pmod {P^2} .     \tag{4}
$$
Indeed the local inertia character on such a unit is trivial by (2). All other primes away from $p$ give their usual unramified factors, and the local $p$-unit gives $\alpha^{-12}$ with arithmetic Artin convention. This proves (4) by principal idèle reciprocity. For $\mathfrak m=1$ it holds for every $p$-unit.

In particular let $(\alpha)=\mathfrak a^{p^r}$ with $\mathfrak a$ prime to $p\mathfrak m$, $r\ge1$. Under the residue conditions of (4),
$$
            \alpha^{p^2-1}\equiv1\pmod {p^{\min(2h,r+1)}} .        \tag{5}
$$
To see this take the $(p^2-1)$-st power of (4) and use the $p^r$-power map on $1+pO$. The factor $12$ is a unit in $\mathbf Z_p$. For $h=1$, $r=1$, one may first move any virtual-unit ideal class away from the finite set $p\mathfrak m$ by a principal change of representative. Multiplication of a $p$-unit $\alpha$ by a $p$th power of a $p$-unit preserves its Teichmüller test modulo $p^2$.

For every fixed $p>37$ there are infinitely many different imaginary quadratic fields $K$ for which an exceptional curve at the *first* layer would therefore have to possess a pole with $p\parallel v_q(j)$. More precisely, for a representative $(\alpha)=\mathfrak a^p$ moved away from its poles, at least one such pole has a prime above it at which $\alpha$ is not a $p$th power in the residue field. Take $x\notin\mathbf F_p$ of trace $1$ in $\mathbf F_{p^2}$ for which $[x]+[1-x]\ne1\bmod p^2$. Such an $x$ exists by the degree-$p-1$ Witt carry polynomial with additional roots $0,1$, as proved in the full-depth comparison. Choose $n\equiv x(1-x)\bmod p$ and $K=\mathbf Q(\sqrt{1-4n^p})$. Then $p$ is inert, $\alpha=(1+\sqrt{1-4n^p})/2$ has coprime conjugates and $(\alpha)$ is a $p$th power of an ideal. It fails (5) because it and its conjugate sum to one. An additional fresh prime $\ell\equiv-1\bmod p$ can be forced to ramify in $K$ by prescribing $v_\ell(1-4n^p)=1$, so these discriminants are unbounded and can be made pairwise different. For each of these $K$, every integral $j$ and every rational $j$ whose pole orders are divisible by $p^2$ are excluded. The first-layer nonsplit Cartan assumption itself guarantees divisibility by $p$ at every pole.

## Two fixed Frobenius values and one integer

Assume $h_K>1$. Let $q_1,q_2$ be the fixed split nonprincipal auxiliary primes of R2009, $(\alpha)=\mathfrak q_1\bar{\mathfrak q}_2$, and $N=q_1q_2\ll D_K^{1393/2}$ as in the full-depth comparison. Fix one original $E$. For each $p$ with this quotient take an actual level $p^h$ for which $\alpha$ is prime to the modulus in (2) and passes the residue tests in (4). Denote the product of these $p^h$, with one level per prime, by $P_{\rm pass}$. Then
$$
                         P_{\rm pass}\ll D_K^{4179}.                 \tag{6}
$$
The constant is absolute and effective. The hypothesis on $\alpha$ is automatic if $p^{2h}$ divides every pole order. If either $q_i$ is a pole of $E$, its split Cartan at level $P$ fixes the primitive Tate line, forcing $q_i\equiv1\bmod P$ for all these $P$; already their product divides $q_i-1$. All the considered $p$ differ from $q_i$, by inertness.

At the other $q_i$ use the same two fixed totally ramified good-reduction extensions as in the full-depth comparison, and their true Weil roots $\pi_i,\bar\pi_i$. Let $t=\alpha^{12}+\bar\alpha^{12}$ and retain the nonzero rational integer
$$
 B=\big((\pi_1\pi_2)^{12}+(\bar\pi_1\bar\pi_2)^{12}-t\big)
     \big((\pi_1\bar\pi_2)^{12}+(\bar\pi_1\pi_2)^{12}-t\big).
$$
Nonvanishing follows since $\mathbf Q(\pi_1,\pi_2)\cap K=\mathbf Q$ whereas $\alpha^{12}$ is nonreal. This expression is a polynomial over $\mathbf Z$ in the two individual traces and norms and in $t$: the swap of either pair of formal variables interchanges the factors or fixes them, so apply the fundamental theorem of symmetric polynomials for each pair separately. Over $O/P^2$ we may consequently substitute $a(g_i),\bar a(g_i)$ for the roots at these two fixed Frobenius representatives. They have precisely the original traces and norms there by (1). The representative for the conjugate prime contributes the conjugate character by the outside action. Equality (4) therefore kills one of the two factors. This obtains $P^2\mid B$ even when one or both Frobenius polynomials have a repeated root modulo $p$. Thus $P_{\rm pass}^2\mid B$ simultaneously and $|B|\le16N^{12}$ proves (6).

Likewise for any principal split prime $\mathfrak q=(\beta)$ where (4) applies, $q=\beta\bar\beta$, take any of the totally ramified good-reduction Frobenius lifts at $q$ with trace $t_q$. Define $C_0=2,C_1=t_q,C_{j+2}=t_q C_{j+1}-q C_j$. Then
$$
                  C_{12}\equiv\beta^{12}+\bar\beta^{12}\pmod{P^2}.  \tag{7}
$$
This is a direct test on the original trace in characteristic zero. Its use only needs $p\ne q$ and the specified prime-to-$p$ residue conditions at the actual shallow poles.

Finally, if $h_K=1$ and there are no shallow poles, fix a rational CM reference curve of field $K$ good at $p$, with order maximal at $p$. The comparison of principal idèles shows that $a^{12}$ equals the twelfth power of its true character at the doubled modulus, after the global orientation. Thus $a=\psi_{\rm CM}[\lambda_1/\psi_{{\rm CM},1}]$ on all of $G_K$ modulo $P^2$. Whenever the bracket is an actual CM twisting character this fixes the original characteristic polynomials on $G_K$ at the doubled modulus, using the same twist for every Frobenius. In general (2) describes the precise prime-to-$p$ ramification that has to be accounted for.

## An unconditional interpolation using the actual denominator

Put
$$
 g_{\rm den}=\gcd_{q\mid\operatorname{den}j(E)}(-v_qj(E)),
$$
with $g_{\rm den}=0$ if $j(E)$ is integral. For $h_K>1$ let $P_K(E)$ be the product of the actual maximum normalizer powers at primes having this same $K$, as in the main R2118 theorem. Then
$$
 \gcd(P_K(E)^2,g_{\rm den})\ll D_K^{8358}.                         \tag{8}
$$
In particular $P_K(E)\mid g_{\rm den}$, where every positive integer divides zero by convention. The formula interpolates the same-layer bound and the squared bound when all original pole orders have the extra depth.

Here is the argument with no residue-pass assumption. For each constituent $p^h$ put $s=\min_qv_p(-v_qj)$, with $s=+\infty$ for integral $j$, and put $m=\min(2h,s)\ge h$. By (2), $a^{12}\bmod p^m$ is unramified away from $p$. Thus the principal-idèle formula holds for the same fixed auxiliary $\alpha$ modulo $p^m$. If neither auxiliary $q_i$ is a pole, the symmetric-polynomial argument above gives $p^m\mid B$. Multiplication over the distinct $p$ gives
$$
 \gcd(P_K(E)^2,g_{\rm den})\mid B,\qquad |B|\le16(q_1q_2)^{12}.
$$
If an auxiliary $q_i$ is a pole, already $P_K(E)\mid q_i-1$, so the left side is at most $(q_i-1)^2\le(q_1q_2)^2\ll D_K^{1393}$. This proves (8) in every case. The same pair of characteristic-zero Frobenius values, and the same integer $B$, are used for all primes.

## The first local congruence kernel

For completeness the doubled character also recovers the first congruence kernel in a local escape. This local classification is not counted as a new result here; compare the prior work of Bisatt--Furio--Lombardo quoted in [Studnia, Theorem 1.1](https://borowiecki.dev/pdf/2611.37466). The following direct argument supplies exactly the needed finite-group assertion.

Assume $h=1$, and write $H$ for the original local image modulo $p^2$. Its first kernel is a subspace $V\subset M_2(\mathbf F_p)$. The wild inertia of $G_L$ acts trivially on $E[p]$, and its image under $a$ contains all of $(1+pO)/(1+p^2O)$, by the local identity already proved and Lubin--Tate reciprocity. The tame extension of degree $12$ preserves wild inertia. Hence $V$ projects onto the full multiplication subspace $\mathfrak c=\mathbf F_{p^2}$. Choose the residual Cartan inertia element $t$ for which $t/\bar t$ has order greater than two; its existence is the actual residual inertia computation in [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), since $p>37$. Conjugation by $t$ is trivial on $\mathfrak c$ and irreducible, with no fixed vector, on $\mathfrak c\sigma$. Averaging its prime-to-$p$ order gives the projection to $\mathfrak c$. Consequently
$$
        \mathfrak c\subset V,\qquad
        V=\mathfrak c\ \text{or}\ V=M_2(\mathbf F_p).
$$

If $V=\mathfrak c$, let $H^+$ be the preimage of the residual Cartan inside $H$. Its cyclic prime-to-$p$ quotient acts trivially on $V$, so $H^+$ is abelian: lift a generator $g$ of that quotient; $H^+$ is generated by $g$ and the commuting group $V$. If the quotient has order $m$, then $g^m\in V$, and replacing $g$ by $g(g^m)^{-1/m}$ gives a lift of order $m$, since multiplication by $m$ is invertible on $V$. The resulting prime-to-$p$ subgroup $T$ of $H^+$ is characteristic. The subgroup $T$ contains an element with noncentral residual eigenvalues. Its centralizer in $M_2(\mathbf Z/p^2)$ is the unramified quadratic algebra: its characteristic polynomial has distinct conjugate roots modulo $p$, and the elementary basis $1,g$ identifies this algebra with $O/p^2$. Thus its invertible centralizer is a nonsplit Cartan. Normality of $H^+$ in $H$ and characteristicity of $T$ show that $H$ normalizes this Cartan. Therefore an actual escape from every normalizer at level $p^2$ forces $V=M_2(\mathbf F_p)$. Successive $p$th powers of elements $1+pX$ produce the full higher congruence kernels; closedness gives the full preimage. This conclusion concerns the specified local image and does not remove the global shallow-pole conditions.

## Remaining quantifiers

The first-layer obstruction in (5) excludes the specified $K$ when the actual pole residues fail to supply its principal-unit defect. Formula (6) retains its residue-pass hypothesis; formula (8) has no such hypothesis but retains the actual denominator valuations. The field $K$, those valuations, and the residue rows can all vary. None of these statements is an absolute exceptional-prime bound or a construction of exceptional curves.
