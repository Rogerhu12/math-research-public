# Large ordinary class-character spaces at the original Eisenstein prime

**Status: proved.** Session Astra-serre-272e3495-20261206.

Let $E/\mathbf Q$ be non-CM, let $p>37$ be an actual nonsplit normalizer prime with rotation field $M=\mathbf Q(\sqrt{-3})$, and let $D=\mathbf Q(\mathbf P E[p])$. Write $H$ for the ring class field of $M$ of conductor $p$, $C=\operatorname{Gal}(D/M)$ and $T=\operatorname{Gal}(H/M)$. These are cyclic of respective orders $p+1$ and $(p+1)/3$. The true marked target is $B:y^2=x^3-1728/\Delta$, where $\Delta$ is the discriminant of a rational equation for $E$. The hypotheses allow integral $j(E)$, arbitrary sixth class of $\Delta$, arbitrary conductor away from $p$, and any number of prime divisors of $p+1$.

Use either row of the following table. In it $z$ denotes the unique involution on the full ring class rotation, $A=B^{(d)}$ in the second row is the actual quadratic comparison in the full ring class trace theorem, $f=v_p(N_A)/2\in\{0,1\}$, and $N_A,W(A)$ are the rational conductor and root number. In the first row set $A=B$ in these formulas.

| Actual curve over the ring class field | Characters on $T$ | Common sign at orders $>6$ |
|---|---|---|
| $A=B$, from $\operatorname{Tr}_{C[6]}Y_U$ | $\chi(z)=+1$ | $(-1)^{1-f}W(B)$ |
| $A=B^{(d)}$, from the odd part of $\operatorname{Tr}_{C[3]}Y_U$ | $\chi(z)=-1$ | $(-1)^{1-f}W(A)(-1)^{1+v_3N_A}$ |

Here $V$ is the product of the primes $r\ge5,\ r\ne p$ with $v_r(j(E)-1728)>0$ odd. For precision $d=(-1)^{(V-1)/2}V$, multiplied by $-2$ if the original semistability defect at two equals four; the quadratic CM self-twist gives an equivalent reference. The proof uses just the identified characters and signs, so the general class estimate below can also be applied to each individually identified positive-sign character.

**Theorem.** Suppose the sign in the chosen row is $+1$. Fix any real $a>0$. For all sufficiently large $p$, uniformly in the input in that row, choose any prime $\ell\ge5$ such that $\ell\nmid(p+1)$, and any prime $\lambda\mid\ell$ of $M$. Write $\kappa=\mathcal O_M/\lambda$, $\alpha_\lambda:G_M\to\kappa^\times$ for the character on $A[\lambda]$, and

$$
       X=H\,M(A[\lambda]),\qquad G=\operatorname{Gal}(X/M).

$$
Then

$$
           \dim_{\mathbf F_\ell}\operatorname{Cl}(X)[\ell]
                     \gg_a (\log p)^a .                              \tag{1}

$$
There is a single set of $\gg_a(\log p)^a$ complex characters $\chi$ in the indicated part of $T$, selected from the characteristic-zero Mordell--Weil support, with the following property for **every** such auxiliary prime. Choose an embedding of the coefficient field into $\overline{\mathbf Q}_\ell$ inducing the chosen CM place and use reduction for its roots of unity of order prime to $\ell$. With a compatible choice of the CM embedding used for the support, each of the different characters

$$
                    \alpha_\lambda\bar\chi^{-1}                      \tag{2}

$$
occurs as a quotient of $(\operatorname{Cl}(X)/\ell)\otimes\overline{\mathbf F}_\ell$. If the opposite CM embedding is used, conjugate the labeling of the support. Equivalently one may fix an abstract embedding of $M$ at the start and use the corresponding coefficient embeddings throughout. Each character in (2) inflates from the cyclic field cut out by itself over $M$, on which it already gives a nonzero ordinary class quotient. The common $X$ allows all the independent characters to be counted together.

In particular one can take $\ell=p$ for **every** original prime in this theorem, whether $B$ has good or bad reduction there:

$$
 \dim_{\mathbf F_p}\operatorname{Cl}\bigl(H_p(M)\,M(A[p])\bigr)[p]
                    \gg_a(\log p)^a .                                \tag{3}

$$
This is an $\mathbf F_p$-rank lower bound in one number field of degree at most $2(p+1)(p^2-1)/3$. It also gives an everywhere unramified elementary abelian extension of at least this rank over that field. The conditions make no assumption on the ordinary class number of $H$, and a vanishing assertion about $H$ alone does not suffice for this test.

## 1. The large set of actual characters

Write $Y=Y_U$ for one of the original degree-$p$ eta points, with its exact equivariance under the regular $C$-action. With $t=(p+1)/6$, the first trace is over six points and has rotating quotient of order $t$. For the second trace work first in the quotient $C/C[3]$ of order $2t$. Its odd part is obtained with the operator $1-z'$ where $z'$ is its unique element of order two. On $\operatorname{Tr}_{C[3]}Y$ it gives six actual points with coefficients $+1,-1$. The character comparison carries precisely this odd support to $A(H)$. More explicitly, faithful characters of $C/C[3]$ and $T$ can be chosen with common square; their ratio on $G_M$ is the quadratic character of $d$. In an odd power the ratio remains that same character, and twisting carries each occurring character to its corresponding ring class character of the same order. When $p=5\bmod12$ the two full fields are already equal. These are the original half-field and full-field character identifications, not an assertion that every individual original mark is defined over $H$.

We give the uniform support count including the odd projection. Let $m=t$ in the first case and $m=2t$ in the second. In this quotient apply simultaneously $1-h_q$ for any at most $k$ distinct primes $q\mid m$, with $h_q$ of exact order $q$. In the second case include the prime 2 in this list, using the operator $1-z'$ just once. The group law expansion has at most $6\cdot2^{k+1}$ raw labels, with coefficients in $\{1,-1\}$; distinct selected cosets give distinct raw labels, because the subgroups of different prime orders are independent. For each fixed $k$ these sums are non-torsion for all sufficiently large $p$, by the [short-sum field theorem, §§1–3](R2119-large-fields-for-short-sums-of-original-neighbors-and-simultaneous-primary-support.md). Consequently there is a rational support orbit having the full prime-power part of $m$ at each selected prime; in the second case it is odd. Such a rational orbit of order $v$ has size $\varphi(v)$.

Choose the largest $k$ exact prime powers of $m$, or all of them if there are fewer; adjoin 2 when required. If there are fewer, the full orbit has $\varphi(m)\ge\sqrt{m/2}$. Otherwise if the largest is at least $2(\log m)^k$, its totient already suffices. If it is smaller, deleting the first $k-1$ removes only $O_k(\log\log m)$ from $\log m$. The product left divides $\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$ where $x$ is the $k$-th largest. The elementary Chebyshev estimate $\log\operatorname{lcm}(1,\ldots,x)\ll x$ gives $x\gg_k\log m$; multiplying the first $k$ totients yields $\gg_k(\log m)^k$. Take $k\ge a$. In particular for large $p$ the order of the resulting orbit exceeds six, uniformly.

Fix an embedding $M\hookrightarrow\mathbf C$. As a characteristic-zero rational representation, $A(H)$ after scalar extension is the sum of the two representations obtained by the two embeddings of its CM coefficient field. Their character supports are complex conjugate (inverse finite characters). The resulting selected rational orbit therefore contributes at least half its size to the support on the fixed CM embedding. Denote these characters by $\Sigma$. Their multiplicities need only be positive. This argument does not identify two coefficient orbits when $3$ divides the order.

For completeness, all characters in this orbit have exact local conductor one at $p$, since the ring class field is totally ramified over $M$ there (the class number of $M$ is one). The finite inertial part of the CM Hecke character $\phi_A$ at $p>3$ has order dividing six. Thus $\phi_A\chi^{-1}$ still has conductor exponent one there, including at $f=1$, because the order of $\chi$ exceeds six. To see the signs in the table, normalize the Hecke characters to the unitary normalization. At the inert place $p$ the sign of the quotient of the two local constants is $(-1)^{1-f}\chi_p(\sqrt{-3})$; this follows also at $f=1$ from the equal-conductor option in the trace-zero-uniformizer formula, applied separately to both noncanceling characters. The case $f=0$ uses the unramified local formula for the second character. The local value in question equals $e=\chi(z)=\pm1$. Away from $p,3$ the unramified twists cancel at the conjugate split places, and an inert ideal is rational principal. At the unique place over 3 the unramified twist contributes $e^{v_3N_A}$, by reciprocity on $\sqrt{-3}$ and the different factor in the conductor of the CM theta series. Together they give $(-1)^{1-f}W(A)e^{1+v_3N_A}$. See [Li–Xu, Proposition 3.4 and Lemma 3.8](https://arxiv.org/html/2502.12648v2#S3.SS2) and the [ring class trace theorem, §§3–4](R2119-ring-class-traces-at-a-genuine-pole-and-central-vanishing-in-the-eisenstein-field.md).

## 2. Characterwise parity with no local conductor condition at three

Use the arithmetic Tate module of $A$. Over $M$ it is a line over $M_\lambda$ at $\lambda$; write $\alpha$ for this $\lambda$-adic character. In the split case this denotes the chosen summand, and in the inert case the full Tate module written over the quadratic coefficient field. Extend $M_\lambda$ to an unramified coefficient field $L$ containing $\mu_{|T|}$. For $\chi\in\Sigma$ define

$$
                  W_\chi=(V_\lambda A\otimes L)\otimes\chi^{-1}.

$$
Restriction to $H$, where $\chi$ is trivial, and the character idempotent identify $H_f^1(M,W_\chi)$ with the $\chi$-summand of $H_f^1(H,V_\lambda A)\otimes L$. This is compatible with local finite conditions: restriction followed by trace is the field degree and both maps preserve the local finite conditions (at coefficient primes by the crystalline-period definition, or by the local Kummer description for the untwisted abelian variety after restriction). The same identification follows by Shapiro for the finite direct sum $\operatorname{Ind}_{H/M}1$. Thus the genuine Mordell--Weil support constructed above gives

$$
                           \dim_L H_f^1(M,W_\chi)\ge1. 

$$

The algebraic Hecke character for $W_\chi$ gives a cuspidal weight-two CM theta series over $\mathbf Q$: its two infinity types are different, so its induction is cuspidal. Its central character is trivial. Indeed the character from $A/\mathbf Q$ has the central restriction corresponding to $A$'s trivial nebentype, and a ring class character is trivial on rational idèles (at finite places this also follows from the defining order and rational principal ideals). Equivalently, on $G_M$ the determinant of the induction stays cyclotomic because $\chi^c=\chi^{-1}$. At complex conjugation its determinant is $-1$. This is the normalized newform with $L$-function $L(\phi_A\chi^{-1},s)$, with the CM embedding compatible with our Tate line; exchanging both embeddings and characters gives its conjugate. With the geometric-Frobenius convention of Nekovář the arithmetic Tate-module induction is his $V_\ell(f)(1)$, as follows from the characteristic polynomials at good primes and the cyclotomic determinant (equivalently dualize the cohomological realization). Shapiro, also for the local Bloch--Kato conditions at every place, gives

$$
  H_f^1(\mathbf Q,\operatorname{Ind}_{M/\mathbf Q} W_\chi)
                    =H_f^1(M,W_\chi).

$$

Nekovář's Theorem C, also Theorem 8.7, gives the parity of this dimension as the order of vanishing at the central point, for every odd coefficient prime and every parallel weight-two cuspidal newform with trivial character. The positive sign makes the latter order even. Consequently

$$
                           \dim_L H_f^1(M,W_\chi)\ge2.                 \tag{4}

$$
This applies even if the chosen coefficient prime is the original $p$ and the theta series is ramified there. It imposes no condition on the conductor at three, no residual-irreducibility condition and no finiteness of the Tate--Shafarevich group. The published reference is [Nekovář, *Compatibility of arithmetic and algebraic local constants II*, Proc. London Math. Soc. 116 (2018), 378–427, Theorem C and §8.7](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf#page=3).

## 3. One local coordinate at the coefficient prime

Write $I_\lambda$ for the set of places of $H$ over the specified place $\lambda$ of $M$. We claim

$$
                         A(H_w)[\lambda]=0\qquad(w\in I_\lambda).     \tag{5}

$$
For $\ell\ne p$, $H/M$ is unramified at $\lambda$. Over $M_\lambda$ the curve $A$ becomes $A_0:y^2=x^3+1$ after adjoining a sixth root of its sextic parameter. The ramification degree divides six. At split $\ell$ the chosen prime $\lambda$ acts on the tangent space by the Lie embedding, which we use to identify $\mathcal O_M$; its $\lambda$-kernel on the good curve is connected of order $\ell$. At inert $\ell$ the good curve is supersingular and all its $\ell$-torsion is connected. Every nonzero point in this kernel has formal parameter of valuation $1/(|\kappa|-1)$, where $v(\ell)=1$. Indeed, at our unramified coefficient place a generator of $\lambda$ has linear term of valuation one, all terms below degree $|\kappa|$ other than the linear term vanish on reduction, and the degree-$|\kappa|$ term is a unit. The Newton polygon of the isogeny series divided by its parameter gives the assertion. Except at the split prime seven, the denominator exceeds six at every admitted external $\ell$, including the inert prime five.

For the external split prime seven the original curve gives a sharper argument. Its invariant is integral at seven: otherwise its potentially multiplicative residual Tate representation would have Frobenius eigenvalue ratio $7$, whereas a nonsplit-normalizer matrix with split eigenvalues is scalar or has trace zero, forcing $7\equiv\pm1\pmod p$, impossible for $p>37$. Put $\delta_7=v_7(\Delta)$. The inequalities $3v_7(c_4)\ge\delta_7,\ 2v_7(c_6)\ge\delta_7$, together with $c_4^3-c_6^2=1728\Delta$, show that $\delta_7\bmod6$ belongs to $\{0,2,3,4\}$: if neither two nor three divides it both inequalities are strict and contradict the identity. The coefficient of $B$ has valuation $-\delta_7\bmod6$, also in that list. For the actual comparison $A=B^{(d)}$, the only odd valuation of $d$ at seven occurs at a positive odd contact with $1728$, equivalently $\delta_7\equiv3\bmod6$; adding three to the coefficient valuation then makes it zero modulo six. In every case the coefficient $c_A$ has valuation different from one modulo six.

Every $H_w/M_\lambda$ at seven is unramified, so its valuation group with $v_7(7)=1$ is $\mathbf Z$. A nonzero $\lambda$-point, transported by $u^6=c_A$ to the good ordinary curve, would have formal parameter $t_1=u t_A$ of valuation $1/6$, while $t_A\in H_w^\times$. It would force $v_7(c_A)\equiv1\bmod6$, a contradiction. The parameter of a nonzero $\lambda$-point is finite and nonzero because it is neither a two-torsion nor a three-torsion point. This proves (5) also at seven for the two actual targets in the table; no assertion for an arbitrary Mordell twist at seven is needed.

At $\ell=p$, the coefficient place of $M$ is inert with $|\kappa|=p^2$. The extension $H/M$ is totally ramified at that place with index $(p+1)/3$. Even after goodization the ramification index over $\mathbf Q_p$ is at most $2(p+1)<p^2-1$. The same valuation rules out any nonzero kernel point. This proves (5) at the original coefficient prime as well. It implies $A(H)[\lambda]=0$.

Let $\pi$ be a generator of $\lambda$. Consider the simultaneous Kummer images of $A(H_w)/\pi A(H_w)$, $w\in I_\lambda$. Their direct sum, as a $\kappa[T]$-module, becomes the regular representation after extending $\kappa$ to a splitting field. Here is a verification that also covers $\ell=p$, where the local field is ramified. Complete each local group at $\pi$; an open formal subgroup on which the logarithm is an isomorphism gives a full $\mathcal O_{M,\lambda}$-lattice in $H_w$, with the ordinary Galois action on the Lie coordinate, since $A$ is defined over $M$. The entire completed group is torsion-free by (5) and is another full lattice. After tensoring with $M_\lambda$, the direct sum is $H\otimes_M M_\lambda$, which is the regular $T$-module by the field normal basis theorem. The primes $\ell$ in the statement do not divide $|T|$. The character idempotents on extending to $\mathcal O_L$ are integral, each lattice summand is free and has the rank of the corresponding characteristic-zero summand. Reduction therefore gives exactly one dimension per character at all places over $\lambda$ **together**. In particular imposing zero at all these places costs at most one dimension in any individual character. In the inert case this counts over the quadratic residue field of $\lambda$; the local Lie dimension over $M_\lambda$ is one per regular constituent.

For a finite prime $v$ of $H$ away from the chosen $\lambda$, local $\pi$-Kummer classes become unramified on restriction to $X$, where all coefficients are constant. Over a finite local extension with ramification degree prime to $\ell$ the curve has good reduction: for a $j=0$ curve in residual characteristic different from $\ell$, all prime factors of the potential good-reduction inertia order are two and three except possibly the residue prime in small characteristic, which here is again two or three. Equivalently at residue characteristic $>3$ adjoining a sixth root suffices, and at 2 and 3 first use the fixed goodization of $A_0$, whose inertia has order dividing 24. In the split case the additional place $\bar\lambda$ also admits a goodization of degree dividing six and the derivative of $\pi$ there is a unit. Hence the isogeny is finite étale on the good model away from $\lambda$, including at $\bar\lambda$. A local Kummer class is the division torsor of an integral point by properness, and consequently is unramified on the good model. After the coefficients have been made constant, its inertia restriction is a homomorphism to an additive $\ell$-group, which cannot be killed by replacing inertia with a subgroup of prime-to-$\ell$ index unless it was already zero.

## 4. Integral Selmer comparison and the ordinary class characters

The finite group $G$ is abelian of order dividing $|T|(|\kappa|-1)$; we use the actual image and do not require independence of its two fields. The orders of both factors are prime to $\ell$. For a character $\chi$ of $T$, denote by $r_\chi$ the dimension of the $\operatorname{Hom}$ space from $(\operatorname{Cl}(X)/\ell)\otimes\overline{\mathbf F}_\ell$ to the one-dimensional representation with character (2). We show

$$
                        \dim_L H_f^1(M,W_\chi)\le 1+r_\chi.           \tag{6}

$$

Over $H$, use the ordinary finite $\pi$-Selmer structure of the elliptic curve $A$. The Kummer comparison for abelian varieties identifies $H_f^1(H,V_\lambda A)$ with the rationalization of the compact $\pi$-adic Selmer group. To see why reduction can be used without losing a dimension, use the inverse image $\mathscr S$ of $H_f^1(H,V_\lambda A)$ in $H^1(H,T_\lambda A)$. It is saturated, spans the rational group, and has no $\pi$-torsion since $H^0(H,A[\pi])=0$. One can work throughout with cohomology unramified outside a fixed finite set containing all bad and coefficient primes. Locally, the inverse image of the finite condition is the completed Kummer image of $A(H_v)$; this follows as well from the inverse-limit Kummer sequence, as the Tate module of the local Weil--Châtelet group is torsion-free. Thus the reduction of $\mathscr S$ maps to the finite elliptic-curve Selmer group. Its kernel is exactly $\pi\mathscr S$, by the coefficient exact sequence and saturation. Extend scalars to $\mathcal O_L$; $\ell\nmid|T|$ again permits integral projection and reduction in each character. In combination with Shapiro this gives at least $\dim_L H_f^1(M,W_\chi)$ dimensions in the $\bar\chi$-component of the finite Selmer group over $H$.

Impose zero at $I_\lambda$ in this component; §3 costs at most one. Restriction to $X$ is injective by inflation--restriction, since $[X:H]$ is prime to $\ell$. At the coefficient places the resulting classes are zero, and §3 makes them unramified at every other finite place. The fields are totally imaginary. Global class field theory now identifies these maps with homomorphisms from the ordinary ideal class group. To track their character, write a restricted class as a homomorphism $u:G_X\to A[\lambda]\otimes\overline{\mathbf F}_\ell$. For $g\in G$, lifted to $G_M$, its natural cohomology action is $(g u)(s)=\alpha_\lambda(g)u(g^{-1}sg)$. The eigenspace condition is $g u=\bar\chi(g)u$; hence

$$
                  u(gsg^{-1})=
                     \alpha_\lambda(g)\bar\chi(g)^{-1}u(s).

$$
This proves (6) with the indicated orientation. It additionally gives the asserted descent to the cyclic field $X_\chi$ cut out by (2). Indeed twist the original class by $\bar\chi^{-1}$ and use prime-to-$\ell$ descent to $M$ in the twisted coefficient; it is a class of $H^1(M,\kappa'(\alpha_\lambda\bar\chi^{-1}))$. Over $X_\chi$ its coefficient is constant, and its restriction is unramified at every place since restriction further to $X$ has that property and $[X:X_\chi]$ is prime to $\ell$. It is nonzero by injectivity. Here $\kappa'$ is a finite splitting residue field.

Equations (4) and (6) give $r_\chi\ge1$ for every $\chi\in\Sigma$. All (2) are distinct: reduction is injective on roots of unity of order prime to $\ell$, and $G\to T$ is onto. Semisimplicity then gives (1), including when the distinct eigencharacters need a residue field extension. The rank of a finite abelian group's $\ell$-torsion equals the dimension of its quotient by $\ell$.

## 5. The single CM division field at $p$ and two relative norm kernels

There is a useful simplification in (3). The ray class field $M_{(p)}$ is generated over $M$ by Weber-function values of the $p$-torsion on a full-CM curve with this CM order, and the ring class field $H$ is contained in it. In the present class-number-one case this also follows directly from the CM Hecke character. On ideals away from its conductor, the principal ideal of $\phi_A(\mathfrak a)$ is $\mathfrak a$ for one CM embedding, and its conjugate in the other embedding. Thus for $\mathfrak a=(u)$ the generator $\phi_A(\mathfrak a)$ equals $u$ times a unit of $\mathcal O_M$, up to that consistently chosen conjugation. The reduction of the CM Tate character modulo $p$, followed by quotienting by $\mathcal O_M^\times=\mu_6$, is exactly the reciprocity character

$$
    I_M(p)/P_{M,1}(p)\ \simeq\
           (\mathcal O_M/p)^\times/\mu_6 .

$$
One can check the equality at primes away from $pN_A$, which suffices by Chebotarev; omitted bad primes do not restrict the image of a ray class. The reciprocity convention may invert both maps and does not affect the field. The additional quotient by rational residue units gives $H$. Consequently

$$
                   X=M(A[p]),\qquad
                   [X:M_{(p)}]\mid 6,\qquad [X:M]\mid p^2-1.        \tag{7}

$$
The field in (3) is therefore an extension of one **fixed ray class field** of $M$ of degree at most six. All classes counted there are new even relative to that ray field. In fact the determinant on $G_M$ surjects onto $\mathbf F_p^\times$: $p>3$ is unramified in $M$ and $M\cap\mathbf Q(\mu_p)=\mathbf Q$. Thus a generator of the cyclic image in $\mathbf F_{p^2}^\times$ has norm of even order, so that cyclic image contains the unique element of order two, $-1$. This scalar is in the kernel of the map to the ray field, fixes $H$, and acts as $-1$ in (2). Since the ray index is prime to $p$, the indicated class components belong to the relative norm kernel on the $p$-part. In particular the test can count only classes anti-invariant under this actual central scalar. Formula (7) improves the absolute degree bound for (3) to $2(p^2-1)$.

At an external $\ell$ the forced components are new over each of $H$ and $M(A[\lambda])$. On the kernel over $H$, the character (2) is the nontrivial $\alpha_\lambda$ by (5). Over $M(A[\lambda])$ it restricts to $\bar\chi^{-1}$, which is nontrivial there since $\chi$ has inertia order $>6$ at $p$ while $M(A[\lambda])/M$ has inertia order at most six at $p\ne\ell$. The latter follows from sixth-root goodization and the good reduction criterion for the prime-to-$p$ Tate module. In a prime-to-$\ell$ Galois extension, norm followed by ideal extension is the sum over the Galois subgroup, and ideal extension is injective on the $\ell$-part. The forced quotient multiplicities therefore occur in the intersection of both relative norm kernels after scalar extension. Since all representations are semisimple, passing between constituents and quotient multiplicities here costs no dimension.

These are exclusion tests for first-layer original primes on positive character signs, simultaneously at all allowed coefficient primes including the original one. The sign must be checked on the actual curve and projection. A negative sign already permits an odd Selmer multiplicity of one, in which case the single available local coordinate in (6) can account for the entire summand. No uniform upper bound for the indicated ordinary relative class groups is assumed.
