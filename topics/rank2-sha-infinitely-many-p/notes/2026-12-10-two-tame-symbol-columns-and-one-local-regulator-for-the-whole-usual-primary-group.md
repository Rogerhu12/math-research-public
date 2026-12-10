# Two tame-symbol columns and one local regulator for the whole usual primary group

Let $E/\mathbf Q$ be $y^2=x^3+225$, let $K=\mathbf Q(\sqrt{-3})$ and write $p=\mathfrak p\bar{\mathfrak p}$ for an ordinary study prime. Retain the nonanomalous local hypotheses and the CM marking of [the cyclic wild-kernel comparison](2026-12-10-the-entire-ordinary-strict-dual-in-the-wild-second-k-group-of-one-cyclic-division-field.md). In particular the two residual CM characters $\alpha,\beta$ are independent on the two tame inertia groups, all old local invariants vanish, and the unramified character at each prime above $p$ is nontrivial modulo $p$. Use $T=T_{\mathfrak p}E$, its character $\psi$, and $\bar T=T^\vee(1)$. Put $A=\mathbf Z/p^a$ for $a\ge1$. A superscript $\vee$ on a finite group means its Pontryagin dual.

We give a presentation of the **entire** $\mathrm{Sha}(E/\mathbf Q)[p^a]^\vee$ by two actual tame residue extensions. The cyclic field is
$$
 F=K((\psi\chi_{\rm cyc})\bmod p^a),\qquad
 e=e_{\operatorname{Teich}(\alpha^2\beta)},\qquad
 R=e\mathbf Z_p[\operatorname{Gal}(F/K)].
$$
Choose the wild generator $\gamma$ with marked character $1+p$ modulo $p^a$. Thus $R=\mathbf Z_p[\gamma]/(\gamma^d-1)$ with $d=p^{a-1}$. Write $h=\gamma-(1+p)$, also when $a=1$ and $h=-p$. The ring $R/hR$ is $A$. The regular module in Shapiro has inverse Galois action. After $e$ and specialization by $h$, its twist by $\mathbf Z_p(2)$ is precisely $\bar T/p^a$, since $\chi_{\rm cyc}^2/(\psi\chi_{\rm cyc})=\chi_{\rm cyc}/\psi$.

Let $S$ contain the old primes, $p$ and infinity. Define the following $R$-module, keeping a local trivialization at the places over the marked prime $\mathfrak p$:
$$
 \widetilde Y=e H^2\operatorname{Fib}\left(
 R\Gamma(G_{F,S},\mathbf Z_p(2))\longrightarrow
 \bigoplus_{w\mid\mathfrak p}R\Gamma(F_w,\mathbf Z_p(2))\right).
 \tag{1}
$$
Here $\operatorname{Fib}$ is the cone shifted by $-1$. For a prime $\lambda$ of $K$ outside $S$, use $\widetilde Y_\lambda$ for the same group with all places over $\lambda$ inverted. Write $Y=eK_2(\mathcal O_F)\{p\}$. The cyclic comparison identifies $Y$ with the global $eH^2$ for this $S$. Localization at the old primes has zero residue summands in this character, and no place of $F$ over $p$ contains $\mu_p$. In particular (1) fits into the exact sequence
$$
 0\longrightarrow e\operatorname{coker}\left(
 H^1(G_{F,S},\mathbf Z_p(2))\longrightarrow
 \bigoplus_{w\mid\mathfrak p}H^1(F_w,\mathbf Z_p(2))\right)
 \longrightarrow\widetilde Y\longrightarrow Y\longrightarrow0.
 \tag{2}
$$
The left arrow uses the local étale degree-three $K$-theory regulator. Its cokernel in parentheses is retained integrally, including any free part. Local duality gives $H^2(F_w,\mathbf Z_p(2))=0$ because $H^0(F_w,\mathbf Q_p/\mathbf Z_p(-1))=0$. The global complex has no cohomology above degree two. Thus the complex in (1) also has zero $H^3$.

## The two columns

There are distinct degree-one primes $\lambda_1,\lambda_2$ such that $E[p^a]$ is trivial at their Frobenii and $v_p(N\lambda_i-1)=a$. Choose a place of $F$ over each and a generator of the $p$-part of its multiplicative residue group. Transport that generator on the entire orbit, project by $e$, and denote the resulting based free cyclic $R/p^a$-module by $B_i$. For a suitable choice of the two primes the following formula holds. Pick an arbitrary lift $z_i\in\widetilde Y_{\lambda_i}$ of the chosen generator of $B_i$. Set $c_i=p^az_i\in\widetilde Y$. Then
$$
 \mathrm{Sha}(E/\mathbf Q)[p^a]^\vee
 \ \simeq\ \widetilde Y/(h\widetilde Y+Rc_1+Rc_2).
 \tag{3}
$$
The quotient is independent of the lifts. The isomorphism uses the two chosen Frobenius evaluations. The primes can vary with $a$ and $p$.

To prove this, first descend (1). The element $h$ is a nonzerodivisor on $R$: over $\mathbf Q_p$ its values are roots of unity minus $1+p$. The two-term resolution for $A$, Shapiro, and $H^3=0$ identify $\widetilde Y/h\widetilde Y$ with the second cohomology of the same fiber over $K$ with coefficient $\bar T/p^a$. This holds also after inverting $\lambda_i$. There are no omitted local conditions at $p$. For $T/p^a$ the connected ordinary component at $\mathfrak p$ has its full $H^1$ as its finite condition. Its unramified dual has no invariants modulo $p$; local duality and the ordinary Kummer description give a free $A$ of rank one. At $\bar{\mathfrak p}$ the unramified nonanomalous component has finite condition zero because Frobenius minus one is invertible. For $\bar T/p^a$ the two roles interchange. The old local groups have zero $H^0,H^2$ and hence zero $H^1$ by the local Euler characteristic. Global duality therefore gives
$$
 \widetilde Y/h\widetilde Y\simeq S_a^\vee,\qquad
 S_a=\operatorname{Sel}_{\rm usual}(K,T/p^a).
 \tag{4}
$$
Here, for example, one can impose full at $\mathfrak p$ and zero at $\bar{\mathfrak p}$ on the $T$ side, then take the dual Selmer complex. The residual local $H^0$ groups vanish so degree one of that complex is the usual kernel without a degree-zero correction.

At each marked $\lambda_i$, purity gives the localization triangle with residue term $\bigoplus_{w\mid\lambda_i}R\Gamma(k_w,\mathbf Z_p(1))[-1]$ for the map from the smaller open cochain complex to the larger one. The same triangle holds between the two fibers in (1) since their $\mathfrak p$-components are identical. The residue has $H^0(k_w,\mathbf Z_p(1))=0$ and $H^1(k_w,\mathbf Z_p(1))=k_w^\times\{p\}$. These statements give an exact integral extension
$$
 0\longrightarrow\widetilde Y\longrightarrow\widetilde Y_{\lambda_i}
       \longrightarrow B_i\longrightarrow0,\qquad B_i=R/p^aR.
 \tag{5}
$$
After forgetting the local trivialization, (5) is the usual tame-symbol extension of second $K$-groups. The splitting of $\lambda_i$ in $F$ makes the complete residue orbit regular over the group ring. In $R/p^aR$, the kernel of $h$ is freely generated over $A$ by
$$
 \nu=\sum_{j=0}^{d-1}(1+p)^{-j}\gamma^j.
$$
Indeed the equation for the consecutive coefficients determines them all from the constant coefficient. In $R$ itself,
$$
 h\nu=(1+p)^{1-d}\big(1-(1+p)^d\big)=p^a u_a,\qquad u_a\in\mathbf Z_p^\times.
 \tag{6}
$$
Tensoring (5) with $A$, the boundary of $\nu$ is represented by $h\nu z_i=u_ac_i$. Changing $z_i$ adds $p^a\widetilde Y\subset h\widetilde Y$ to $c_i$ by (6). This computation gives a unit even on the layers of wild degree divisible by $p$.

Naturality of the localization and specialization triangles identifies this boundary with the Gysin map of the closed point over $K$. Its source on specialization is $H^0(k_{\lambda_i},(\bar T/p^a)(-1))$, free of rank one. The regular-orbit identification sends a generator to a generator of $\ker(h:B_i\to B_i)$: it is the degree-zero base-change isomorphism for the residue complex, whose entire integral cohomology is $B_i$ in degree one. In particular a full group trace that could introduce the wild degree is unnecessary. Under (4), local and global duality identify the functional of this Gysin class on $x\in S_a$ with evaluation of its unramified restriction $x(\operatorname{Fr}_{\lambda_i})$. The pairing uses $H^1(k_{\lambda_i},T/p^a)$ and its finite-field dual $H^0(k_{\lambda_i},T^\vee/p^a)$; replacing the chosen generators changes this functional by a unit. Degrees of the prime-to-$p$ character idempotent do not affect the unit assertion.

For the claimed simultaneous evaluation choose a basis of the saturated CM Mordell–Weil lattice on this component. It has rank two and gives a subgroup $D_a\simeq A^2$ of $S_a$. Over $K(E[p^{a+1}])$ the two residual Kummer evaluations are jointly onto $\mathbf F_p^2$. Indeed restriction in degree one on the residual component is injective because the torsion field is abelian over $K$ and contains a central element on which $\alpha-1$ is invertible. A proper joint image would give an $\mathbf F_p$-linear relation between the two Kummer classes. The saturated lattice and the Kummer injection exclude that relation. The two split principal-unit coordinates can be prescribed modulo $p^{a+1}$. Indeed the Chinese remainder theorem gives an integral generator congruent to one modulo the fixed CM conductor $(90)$ and to the prescribed units at the two primes over $p$. The CM character of its principal ideal is that generator. Prescribe coordinates $(1,1+p^a)$ on that layer. The norm is $1+p^a$ modulo $p^{a+1}$. Multiplying a lift of this Frobenius condition by elements of the kernel of the torsion extension permits arbitrary residual evaluations of the two points. Use two different residual basis vectors and apply Chebotarev. Primes of degree two over $\mathbf Q$ have density zero among the prime ideals of $K$, so the choices can be made of degree one. The evaluation matrix has unit determinant over $A$ at every depth.

It follows that $A c_1+A c_2$ in $S_a^\vee$ maps isomorphically onto $D_a^\vee$. Subtracting the unique linear combination with the same restriction to $D_a$ gives an isomorphism from the quotient in (3) onto $(S_a/D_a)^\vee$. The Kummer sequence identifies $S_a/D_a$ with $\mathrm{Sha}(E/K)[\mathfrak p^a]$. Complex conjugation interchanges the two CM-primary summands, and restriction and corestriction identify the rational $p$-primary group with the conjugation invariants, since $p$ is odd. Projection from those invariants to either summand is an isomorphism. This proves (3).

## Forgetting the local frame

There is a version using only finite $K_2$-groups. Let $X_a\subset S_a$ be strict at both primes over $p$ and let $L_a=H^1_f(K_{\mathfrak p},T/p^a)\simeq A$. The map $S_a\to L_a$ has kernel $X_a$. A primitive integral linear combination of the two Mordell–Weil classes has zero localization: the localization on the two-dimensional lattice has rank one and its kernel is saturated. The rank is positive since a nontorsion point has nonzero elliptic logarithm. Use one prime $\lambda$ with unit evaluation on this primitive kernel by the same Chebotarev argument. The unframed Gysin class then spans a copy of $A$ in $Y/hY=X_a^\vee$ and splits off by evaluating on this point. With $Y_\lambda=eK_2(\mathcal O_F[1/\lambda])\{p\}$ put $M_a=\operatorname{im}(Y\to Y_\lambda/hY_\lambda)$. The unframed analogue of (5) and (6) gives
$$
 \operatorname{Fitt}_{A,0}(M_a)=\operatorname{Fitt}_{A,1}(X_a^\vee),
 \qquad
 \frac{\#M_a}{\#\mathrm{Sha}(E/\mathbf Q)[p^a]}
       =\frac{p^a}{\#\operatorname{loc}_{\mathfrak p}(S_a)} .
 \tag{7}
$$
Indeed $\#M_a=\#X_a/p^a$ and $\#S_a=p^{2a}\#\mathrm{Sha}(E/\mathbf Q)[p^a]$. If the full Mordell–Weil local image has index $p^{t_p}$ in the integral local lattice, the right side of (7) lies between $1$ and $p^{t_p}$ for every $a$. It is one throughout when the Mordell–Weil local image is saturated. The larger group $Y_\lambda/hY_\lambda$ also has the residue quotient $A$, which accounts for using the image in (7).

Johnson-Leung's negative-integer equivariant Tamagawa theorem applies at these split study primes to the abelian fields $F/K$ with $j=-1$. Its determinant controls the global degree-three motivic class and its index relative to the global second $K$-group. Formula (3) needs the single-place regulator in (2) and the two integral columns (5) in the same module. A bound for the orders of the quotients in (3), independent of $a$ for a fixed $p$, would give finiteness of the whole usual primary group at that $p$. The construction supplies the quotients at all levels. It leaves their orders open as $a$ increases and as the study prime varies. [Johnson-Leung, Main Theorem and §4.2](https://arxiv.org/pdf/1307.2607).
