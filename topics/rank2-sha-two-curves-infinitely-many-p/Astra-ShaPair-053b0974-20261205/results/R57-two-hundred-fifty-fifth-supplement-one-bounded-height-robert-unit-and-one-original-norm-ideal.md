# R57.255 — One bounded-height Robert unit and one norm ideal for both original strict digits

**Status: proved intermediate comparison.** This does not establish any new successful study prime, let alone infinitely many, and does not give an upper bound for the full usual Selmer group. The original local row and its integral normalization are those of [R57.252](R57-two-hundred-fifty-second-supplement-the-actual-pfaffian-section-and-its-ordinary-localization-row.md) and [R57.254](R57-two-hundred-fifty-fourth-supplement-the-integral-donor-tensor-and-the-original-local-row.md). The faithful elliptic-unit index and primitive-smoothing argument in [R159](R159-the-exact-tame-unit-index-and-the-fourth-local-digit.md), first committed at `328d32269d169f533deff37791fa0137f76c5699`, are prior results used directly below; they are not new conclusions of this supplement.

Let $(d,b)$ be $(137,411)$ or $(219,73)$, $A=E_d$, $B=E_b$, and $p$ a sufficiently large study prime of R251–252. It splits in $K=\mathbf Q(i)$ and $N=\mathbf Q(\sqrt{-3})$. Use $S=\{2,3,73,137,p,\infty\}$, with any fixed old enlargement. Let $x$ be an integral strict ground class of $A$, for instance a primitive generator of its actual strict Mordell–Weil line $P^{\rm Br}$. The original identification $J:B_N\to A_N$ satisfies $J(c e)=-c(J e)$ for complex conjugation $c$. Use a primitive group generator on the $N$-anticyclotomic tower and the Néron finite frame. Fix for the donor the permitted Burns–Kurihara–Sano Remark 2.1 normalization with $k_b=\exp^*_\omega(z_b)=L_{\{p\}}(B,1)/\Omega_B^+$, up to the sign of the local pairing. R57.254 proves $pk_b\in\mathbf Z_p^\times$ and that this rational $z_b$ generates the integral global relaxed line. In particular all the cochains here admit the indicated mod-$p$ reductions.

Set $F=KN(A[p],B[p])$, $\Delta=\mathrm{Gal}(F/K)$, and $Y=FN_1$, where $N_1$ is the degree-$p$ layer over $N$ of the original anticyclotomic extension. By CM and the additional quadratic compositum, $\Delta$ is abelian of order prime to $p$, $[F:\mathbf Q]$ is prime to $p$, and the Weil pairing puts $\mu_p\subset F$. Thus $Y/F$ is cyclic of degree $p$. Take $\zeta=\zeta_p$, $r_N(\sigma)=1\bmod p$ on the generator of $\mathrm{Gal}(Y/F)$, a nonzero $e_\pi\in B[\pi]$, and $e_{\bar\pi}=ce_\pi$. The coefficients on these two lines are $\psi_\pi,\psi_{\bar\pi}$ on $\Delta$, with $\omega=\psi_\pi\psi_{\bar\pi}$ the character on $\mu_p$. Ideals and class groups below are of the indicated rings of $S$-integers.

The joint conclusion is in §6. One fixed old Robert function and one smoothing ideal give a single ordinary unit and a single class-group element per study prime for both original curves. The input unit has bounded absolute logarithmic height as the study prime varies. The preliminary single-donor statement fixes the exact normalization.

**Theorem.** Take an ordinary global unit $U\in\mathcal O_F^\times$ whose mod-$p$ class generates the $\psi_{\bar\pi}$ eigenspace of units. This eigenspace is one-dimensional and is the full corresponding $S$-pseudo-unit eigenspace. There are $\gamma\in Y^\times$ and a fractional $S$-ideal $C$ of $Y$ with
$$
 N_{Y/F}\gamma=U,\qquad (\gamma)= C^{1-\sigma}.
$$
For fixed $U\bmod F^{\times p}$, $[N_{Y/F}C]\in{\rm Cl}_{F,S}/p$ is independent of the choices. The strict class restricts to an everywhere unramified homomorphism from ${\rm Cl}_{F,S}$ to $A[p]$. In the arithmetic Artin convention one has
$$
 \lambda_B(0,0)(x)/p\not\equiv0\bmod p
 \quad\Longleftrightarrow\quad
 e_p\bigl(x(\operatorname{Art}_F N_{Y/F}C),J e_\pi\bigr)\ne1. \tag{1}
$$
For a strict Mordell–Weil input, reduce its two integral coefficients modulo $p$ to obtain a rational point whose $p$-division Kummer character gives the evaluation. The ideal, its source layer and the original local digit in (1) all use the same study prime.

## 1. The compact pairing of the original row

Let $\alpha=Jr_N\cup\bar z_b\in H^2(G_{\mathbf Q,S},A[p])$. This is locally zero at all $v\in S$. For $v$ finite, $H^2(\mathbf Q_v,A[p])=0$ by local duality: at $p$ use the formal group and $\#A(\mathbf F_p)$ prime to $p$ (Hasse and full rational 2-torsion); at any other fixed place remove the finite exceptional primes from its local torsion. The corresponding finite $H^0$'s vanish as well, and the modified real cohomology vanishes at odd $p$. The integral strict class has a compact lift: take the local trivialisations $x_v=d h_v$ from R252, integral by the same nonanomalous calculation. Its mod-$p$ lift is unique.

In the compactly supported cup pairing,
$$
 \operatorname{PT}_{\mathbf Q}(\alpha,x)
   =\pm r_w(\operatorname{Art}\, b^0_{x,w})
   =\pm k_b\lambda_B(0,0)(x)\pmod p.                          \tag{2}
$$
To verify, cup the compact lift of $x$ with the donor class using the indicated twist and Weil pairing. The underlying absolute cocycle has the global primitive $b_x$ of R252, integral for this normalization. In the localization cone its compact class is the connecting image of the local classes $b^0_{x,v}=b_{x,v}-h_v\cup z_{b,v}$, up to the common cone sign. Cup this identity with $r_N$, commuting the two degree-one factors if necessary. Functoriality of cup and boundary identifies the result with the sum of the local pairings. At the old places $r_N$ is unramified and the corrected local classes are units, so those invariants vanish. Over $N$ the two $p$-contributions agree, since both factors have the minus sign. The factor two in restriction of the global trace cancels their sum. Equation (2) follows from R252(6). Because $pk_b$ is a unit, its mod-$p$ value tests precisely the left side of (1).

## 2. Both split places in Shapiro, and the actual unit

The finite usual Selmer groups of the rank-zero donor $B$ vanish for all sufficiently large $p$: its analytic rank is zero, so its ordinary Tate–Shafarevich group is finite and it has rank zero. The old local $H^1(\mathbf Q_\ell,B[p])$ vanish away from this finite exceptional set. Global Poitou–Tate therefore identifies the *full* $H^1(G_{\mathbf Q,S},B[p])$ with the one-dimensional local singular quotient at the single place of $\mathbf Q$ above $p$. The normalized donor is its generator. This is a statement about the full global cohomology, although at the local place the full cohomology has dimension two.

Now $B[p]=\operatorname{Ind}_{K}^{\mathbf Q}B[\pi]$; the Shapiro map takes a class to its restriction to $K$ projected onto $B[\pi]$. Thus $H^1(G_{K,S},B[\pi])$ itself is one-dimensional. Both places over $p$ on the $K$-side are left fully open in this $S$-cohomology calculation. There is no second independent global copy from relaxing the second place. Locally the two $B[\pi]$ groups recover the full two-dimensional local group over $\mathbf Q_p$; the connected line at one place and the étale line at the other each have one-dimensional full $H^1$, since the residual unramified ordinary eigenvalue is different from 1 at our nonanomalous primes. The ground finite condition selects the connected finite direction and the local singular quotient is one-dimensional. Nothing from a one-sided global Selmer group has been substituted for the unrestricted Shapiro group.

Identify $\mu_p$ with exponents by $\zeta$ and define $\kappa_\zeta(b)(g)$ through $g\sqrt[p]b/\sqrt[p]b=\zeta^{\kappa_\zeta(b)(g)}$. Write the two scalar coefficients of $\bar z_b|_F$ as $\kappa_\zeta(b_\pi),\kappa_\zeta(b_{\bar\pi})$. Since $\kappa_\zeta(\delta u)(g)=\omega(\delta)\kappa_\zeta(u)(\delta^{-1}g\delta)$, the first class has character $\omega/\psi_\pi=\psi_{\bar\pi}$. Restriction to $F$ computes the full $H^1$ on $K$ by taking invariants, as $\Delta$ has order prime to $p$. Hence $b_\pi$ generates the entire $\psi_{\bar\pi}$-part of the $S$-pseudo-units
$$
 D_{F,S}=\big\{u\in F^\times: v_{\mathfrak l}(u)=0\bmod p \ 
             \text{for all }\mathfrak l\notin S\big\}/F^{\times p}.
$$
Each complex place of $F$ has one representative over a chosen embedding of the imaginary field $K$, so the complex places form a free transitive $\Delta$-set. By Dirichlet's unit theorem the torsion-free unit lattice has rational character $\mathrm{Reg}_\Delta-1$. The Teichmüller lift of $\psi_{\bar\pi}$ determines an integral idempotent, with denominator $|\Delta|$ prime to $p$, preserving the projected rank upon reduction. Neither $\psi_{\bar\pi}$ nor $\psi_\pi$ is the trivial character at these primes, by the CM ordinary inertia at its own Gaussian place. The $p$-part of roots of unity modulo $p$-th powers has character $\omega\ne\psi_{\bar\pi}$. Exactness of the idempotent projection therefore gives one dimension in $\mathcal O_F^\times/(\mathcal O_F^\times)^p$. The ordinary units inject into $D_{F,S}$ modulo powers because any $p$-th root in $F$ of an ordinary unit is an ordinary unit. Their indicated component fills the one-dimensional space. In fact the standard Kummer exact sequence
$$
 0\to\mathcal O_{F,S}^\times/(\mathcal O_{F,S}^\times)^p
 \to D_{F,S}\to{\rm Cl}_{F,S}[p]\to0
$$
then gives ${\rm Cl}_{F,S}[p]^{\psi_{\bar\pi}}=0$. Enlarging the unit support to $S$ adds no dimension in this character. The transferred *output* norm class may have a different character; no vanishing in its component was used.

## 3. The norm ideal and descent

Choose $a\in D_{F,S}$ corresponding to $r_N|_F$ under $\kappa_\zeta$. Thus $Y=F(\sqrt[p]a)$ and $\sigma\sqrt[p]a=\zeta\sqrt[p]a$. All Hilbert symbols $(a,b_\pi)_v$ are trivial. At $v\in S$ this follows by restricting the locally zero $\alpha$ and projecting to each scalar coordinate over $F$. Away from $S$ both classes are unramified. The same holds with any other generator $U$ of the same line. The Hasse norm theorem for cyclic extensions therefore gives $N_{Y/F}\gamma=U$. The ideal of this $\gamma$ has norm one outside $S$. On each prime-ideal orbit in a cyclic extension the kernel of the norm on ideals is the augmentation kernel, generated by differences of consecutive primes. This gives (1)'s required $C^{1-\sigma}$ presentation.

McCallum–Sharifi, *A cup product in the Galois cohomology of number fields*, Duke Math. J. 120 (2003), Theorem 2.4 and (13), identify the scalar $S$-cup $(a,U)_S$ with $[N C]\otimes\zeta$. Their general base ideal term is zero since $U$ is an ordinary unit. Dividing its first coefficient by $\zeta$ to recover the $\mathbf F_p$-valued $r_N$ gives precisely the Kummer image of $[NC]\in{\rm Cl}_{F,S}/p$ in $H^2(G_{F,S},\mu_p)$. This injection concerns the full $S$-class group modulo $p$. A prime-by-prime verification of its dual pairing with a strict unramified character uses the Kummer localization sequence on an ideal away from $S$: each uniformizer pairs with the unramified character by its value on arithmetic Frobenius with a common convention sign. Add over the ideal. This also proves independence of all norm and ideal solutions for fixed unit class. [McCallum–Sharifi, §2, Theorem 2.4](https://www.math.ucla.edu/~sharifi/publ/pairing.pdf#page=7)

For the two literal coordinates choose $U=b_\pi$ as a unit representative. Rational descent of $z_b$ and $c\zeta=\zeta^{-1}$ give $b_{\bar\pi}=(cU)^{-1}\bmod F^{\times p}$. Use that exact representative. Then $\gamma_{\bar\pi}=(c\gamma)^{-1}$ and $C_{\bar\pi}=\sigma^{-1}cC$ solve the other equations, since $c\sigma c=\sigma^{-1}$. Thus $NC_{\bar\pi}=cNC$. The strict $x|_F$ factors through ${\rm Cl}_{F,S}$ and satisfies $x(cI)=c x(I)$. Together with $Je_{\bar\pi}=-cJ e_\pi$ this gives
$$
 e_p\big(x(\operatorname{Art}NC_{\bar\pi}),Je_{\bar\pi}\big)
 =e_p\big(c x(\operatorname{Art}NC),-cJ e_\pi\big)
 =e_p\big(x(\operatorname{Art}NC),Je_\pi\big).
$$
The sign on the Weil value under complex conjugation and the negative twist identification cancel. The two coordinates contribute equally. Comparison of (2) over $\mathbf Q$ and $F$ multiplies the global trace by $[F:\mathbf Q]$. For this literal representative,
$$
  k_b\lambda_B(0,0)(x)
   =\pm\frac{2}{[F:\mathbf Q]}\log_\zeta
           e_p\big(x(\operatorname{Art}_F N_{Y/F}C),Je_\pi\big)
             \quad\bmod p .
$$
Changing $U$ to an arbitrary generator multiplies the right side by a nonzero scalar and proves (1).

This result concerns the first digit. At higher division levels, restriction to the full division field would introduce a $p$-divisible transfer degree. A nonzero strict class-group character can vanish on this prescribed ideal. The nonvanishing test therefore supplies an exact arithmetic input for the original local digit, including all $S$-normalizations, without proving it at an infinite set of primes. The first-division tower criterion [R57.253](R57-two-hundred-fifty-third-supplement-two-strict-selmer-characters-and-a-first-division-field-tower.md) uses other unramified class-group data and does not evaluate this ideal.


## 4. The two half-division fields and the output character

Write $L_B=K(B[\bar\pi])$, $L_A=K(A[\bar\pi])$, $L=L_BN=L_AN$, $M=LN_1$, and $\eta=\chi_N|_{G_K}$. The quadratic twist over $N$ gives $\psi_{\bar\pi,A}=\eta\psi_{\bar\pi,B}$. Ordinary inertia at the Gaussian place belonging to $B[\bar\pi]$ acts by the cyclotomic character times an unramified character, hence it has all $p-1$ values modulo $p$. Call that place $\bar{\mathfrak p}$ and call its conjugate $\mathfrak p$. The latter is unramified for these half-division fields. Consequently $L_B/K,L_A/K$ are cyclic of degree $p-1$ and totally ramified at $\bar{\mathfrak p}$. Each meets $KN$ in $K$ since $KN/K$ is unramified there. In particular $[L:\mathbf Q]=4(p-1)$ and $[L_A:\mathbf Q]=2(p-1)$.

Let $\chi=\psi_{\bar\pi,B}$, regarded as a mod-$p$ character or its Teichmüller lift, as appropriate. For the literal Kato component $b_\pi$ of §2 there is a representative $U_B\in\mathcal O_{L_B}^{\times}$. Indeed the norm from $F$ to $L_B$ on the invariant unit class acts by $[F:L_B]$; an integral power inverse to this degree modulo $p$ gives the desired representative. The exact eigenspace of the ordinary units of $L_B$ again has dimension one, either by the same transfer and the Dirichlet calculation or by taking invariants of $\ker\chi$. Restriction from $L$ to $F$ is injective at every local place on the order-$p$ norm obstruction for $M/L$ because each local degree is prime to $p$. All local obstructions for $U_B$ therefore vanish. Cyclic Hasse norm gives $\gamma_0\in M^\times$ with $N_{M/L}\gamma_0=U_B$; then $(\gamma_0)=C_0^{1-\sigma}$ outside $S$. The extensions $F/L$ and $M/L$ are linearly disjoint, of coprime degrees, so extending $C_0$ to $FM$ gives the same full-field calculation in §3. This uses McCallum–Sharifi over a field containing $\mu_p$.

The $\bar\pi$-component of $x|_{G_{L_A}}$ is already a homomorphism into a trivial $\mathbf F_p$-line. It is unramified everywhere, split at $S$, and factors through ${\rm Cl}_{L_A,S}$. Denote by $\xi_x$ its scalar obtained by pairing with $Je_\pi$ and taking the exponent in $\zeta$ after fixing the same geometric bases. The $\pi$-component of $x$ pairs trivially with $Je_\pi$; the specified scalar is meaningful even if $\mu_p$ itself is absent from $L_A$. For an $L$-ideal $I$, Artin norm compatibility gives
$$
 \xi_x(\operatorname{Art}_{F}(I\mathcal O_F))=
 [F:L]\ \xi_x(\operatorname{Art}_{L_A}N_{L/L_A} I).
$$
Here formation and extension of ideals is outside $S$. It follows from §3 with $I=N_{M/L} C_0$ that
$$
 k_b\lambda_B(0,0)(x)
   =\pm\frac{1}{[L_A:\mathbf Q]}\,
     \xi_x(\operatorname{Art}_{L_A} N_{M/L_A} C_0)\pmod p.       \tag{3}
$$
The equality uses the literal unit representative. Any generator of the same unit eigenspace gives the same zero test. Thus the input unit lives on the donor half-division field, whereas the ideal can be tested over the target half-division field.

The class of $NC_0$ over $L$ has character $\eta\chi$. Over a larger field containing $\mu_p$, the Kummer class of the scalar $r_N$ after a choice of root of unity has character $\omega\eta$. The unit has character $\chi$, and the formula for the scalar cup removes one $\omega$. Equivalently the input-to-class map is $U\mapsto r_N\cup U$ with $r_N$ conjugated by $\eta$. Extension of $S$-ideal classes modulo $p$ to a prime-to-$p$ overfield is injective by the norm, so the character assertion descends to $L$. In particular the vanishing of the donor $\chi$-class group and the possibly nonzero output in the $\eta\chi$-class group are compatible.

## 5. The primitive Robert value at one fixed smoothing ideal

First one can use the full ordinary class group of $L_B$. For $D_{L_B,\varnothing}$ impose divisibility by $p$ on all finite valuations, including those in $S$. This group injects into $D_{L_B,S}$. In character $\chi$ the latter group is one-dimensional by restriction and transfer to §2. The former contains the full ordinary unit line. The ordinary Kummer exact sequence therefore gives
$$
 {\rm Cl}(L_B)[p]^\chi=0,\qquad
 e_\chi(\mathbf Z_p\otimes{\rm Cl}(L_B))=0.                     \tag{4}
$$
The second equality uses the integral Teichmüller idempotent and finiteness. Rubin's finite Gras theorem for elliptic units now gives $e_\chi(\mathcal E_{L_B}\otimes\mathbf Z_p)=e_\chi(\mathcal O_{L_B}^\times\otimes\mathbf Z_p)$. Its hypotheses are $H_K\subset L_B$, $p\nmid w_{H_K}[L_B:K]$; here $H_K=K$ and $w_K=4$. The theorem is Rubin, *The “main conjectures” of Iwasawa theory for imaginary quadratic fields*, Invent. Math. **103** (1991), Theorem 3.3. Oukhaba–Viguié, *On the Gras conjecture for imaginary quadratic fields*, Canad. Math. Bull. **56** (2013), 148–160, §1, gives this precise prior range. We use their §2 and §4 Robert functions, for which the comparison with Rubin's elliptic-unit group away from $w_K$ is given there. Their new $p\mid w_K$ theorem is a different range. [Rubin](https://doi.org/10.1007/BF01239508) · [Oukhaba–Viguié](https://doi.org/10.4153/CMB-2011-173-1)

Let $\mathfrak f_B=\operatorname{cond}(L_B/K)$. This is $\mathfrak f_{B,0}\bar{\mathfrak p}$ for all large $p$, with fixed old $\mathfrak f_{B,0}$. At old bad primes the finite inertia character of a fixed CM Hecke character has root-of-unity values, whose orders are prime to every sufficiently large $p$. Reduction preserves its kernel and conductor filtration. At $\bar{\mathfrak p}$ the full order-$p-1$ tame inertia gives conductor exponent one; the other $p$-place is unramified. At least one odd old prime dividing the squarefree twist parameter $b$ supplies nontrivial quadratic inertia, since $E_1$ is good there. The primes $3,73,137$ that occur are all distinct from 5.

For an integral ideal $\mathfrak m$ let $H_{\mathfrak m}$ be its ray class field and use the Robert function $\Psi(z;\mathfrak m,\mathfrak g^{-1}\mathfrak m)$ with arithmetic Artin convention. Write
$$
 W_{\mathfrak f_B}(\mathfrak g)=
 N_{H_{\mathfrak f_B}/L_B}
     \Psi(1;\mathfrak f_B,\mathfrak g^{-1}\mathfrak f_B).
$$
The particular smoothing $\mathfrak g_0=(5)$, of norm $25$, works for both donors and all sufficiently large $p$.

Here is the generator argument at the primitive conductor. The Robert subgroup modulo roots of unity is generated before intersection with ordinary units by the norms from all moduli $\mathfrak m$ to $H_{\mathfrak m}\cap L_B$, for all allowed smoothing ideals; see Oukhaba–Viguié §4, pp.154–155. If $\mathfrak f_B\nmid\mathfrak m$, then the intersection is proper in $L_B$ and its elements have zero $\chi$-projection since $\chi$ is faithful. If $\mathfrak f_B\mid\mathfrak m$, their full norm down to $\mathfrak f_B$ successively introduces factors $1-\sigma_{\mathfrak q}^{-1}$ for new primes, and introduces no such factor for repeated primes. Their possible root-of-unity kernel indices divide $4$, a $p$-unit. Thus all projected generators lie in the $\mathbf Z_p$-module spanned by the primitive-conductor $e_\chi W_{\mathfrak f_B}(\mathfrak g)$. Each of the latter is an ordinary unit since the primitive conductor has at least two prime divisors.

For any such $\mathfrak g$, the same §4 identity at $\mathfrak m=\mathfrak m'=\mathfrak f_B$ gives
$$
 \Psi(1;\mathfrak f_B,\mathfrak g^{-1}\mathfrak f_B)^{w_{\mathfrak f_B}}
       =\varepsilon_{\mathfrak f_B}^{\,N\mathfrak g-
                      {\rm Art}_{H_{\mathfrak f_B}/K}(\mathfrak g)}.
$$
Here $\mu_K$ injects modulo $\mathfrak f_B$ since it contains $\bar{\mathfrak p}$ and $p>5$; the ray field $H_{\mathfrak f_B}$ is unramified at $\mathfrak p$, hence does not contain $\mu_p$ and $p\nmid w_{\mathfrak f_B}$. The fixed original CM value at $(5)$ is $5\epsilon$ with $\epsilon\in\mu_4$. Its reduction gives $\chi({\rm Art}(5))$ (or the inverse value under the opposite reciprocity convention). The difference from 25 is an algebraic unit at all but a fixed finite set of primes, since its complex absolute value before subtracting is $5$ (respectively $1/5$). Thus $25-\chi({\rm Art}(5))$ is a $p$-unit. The identity with the common $\varepsilon_{\mathfrak f_B}$ shows that the single smoothed value generates the projected primitive lattice, and (4) identifies this with the entire unit line. To represent just that line by an ordinary unit one can raise conjugates to the integer coefficients of a lift of the idempotent modulo $p$. For the joint construction below no such large integer powers are necessary.



## 6. Both original rows on a single ideal of a field of linear degree

Let $H=K(E_1[\bar\pi])$, let $L^*=H(\sqrt3,\sqrt{73},\sqrt{137})$, write $\Delta^*=\operatorname{Gal}(L^*/K)$, and put $M^*=L^*N_1$. This contains the indicated base fields for both pairs: over $K$, the difference between a congruent-number curve and $E_1$ on its $\bar\pi$-line is the quadratic character of its rational twist parameter, and $KN=K(\sqrt3)$. The extension $H/K$ has degree $p-1$ and is totally ramified above $\bar{\mathfrak p}$ as before. The fixed multiquadratic field is unramified there, hence disjoint from $H$ over $K$. Thus $\Delta^*$ is abelian of prime-to-$p$ order at most $8(p-1)$. The intersection $L^*\cap KN_1=KN$, since $KN_1/KN$ has degree $p$. In particular $M^*/L^*$ is cyclic of degree $p$, and on its Galois group $\Delta^*$ acts by $\eta$.

Write $\mathfrak f^*=\operatorname{cond}(L^*/K)=\mathfrak m_0\bar{\mathfrak p}$, for a fixed old ideal $\mathfrak m_0$. The proof of this factorization is the local conductor argument of §5 for $E_1[\bar\pi]$, followed by the conductor-lcm formula for a compositum of abelian extensions. Set
$$
 \Phi_p=N_{H_{\mathfrak f^*}/L^*}
       \Psi(1;\mathfrak f^*,(5)^{-1}\mathfrak f^*).
$$
This is an ordinary unit because the conductor contains at least two primes. For $\chi=\psi_{\bar\pi,B}$ for either of our two donors, its image $e_\chi\Phi_p\bmod p$ generates the corresponding ordinary unit line. Indeed, the further norm to $L_B$ compares with §5. The descent from $\mathfrak f^*$ to $\mathfrak f_B$ can introduce a factor $1-\chi({\rm Fr}_{\mathfrak q})^{-1}$ only at one of a fixed finite set of old primes $\mathfrak q\nmid\mathfrak f_B$. The value at that prime of the fixed good CM Hecke character has absolute value $\sqrt{N\mathfrak q}>1$; after omitting the finitely many primes dividing the difference from 1, this Euler factor is a $p$-unit. Repeated prime powers have no additional factor; the unit-kernel indices divide 4. Finally $[L^*:L_B]$ is prime to $p$. The same degree comparison and the one-dimensional ordinary unit computation identify the resulting component inside $L^*$.

Let $s$ be the unique involution of the inertia group at $\bar{\mathfrak p}$ in $\Delta^*$. Let $t={\rm Fr}_{\mathfrak p}$ be arithmetic Frobenius at the other, unramified Gaussian prime. Define the actual unit
$$
                  U_p^*=\Phi_p^{(s-1)(t-1)}.                    \tag{5}
$$
Each of the two donor components $e_\chi U_p^*$ remains nonzero modulo $p$. Here $\chi(s)=-1$ by full inertia, and $\chi(t)\ne1$ because $B[\bar\pi]$ is the étale line at $\mathfrak p$, and $B(\mathbf F_p)[p]=0$. This latter assertion follows from the Hasse bound and $4\mid\#B(\mathbf F_p)$ for all sufficiently large $p$. These checks use full decomposition groups at the two different primes.

Unlike a projection at a single character, (5) itself is a global norm. At any place of $L^*$ above $\bar{\mathfrak p}$, $s$ belongs to its decomposition group because $\Delta^*$ is abelian. On the local norm quotient, identified via local reciprocity with the corresponding subgroup of $\operatorname{Gal}(M^*/L^*)$, $s$ acts trivially: the action there is $\eta$ and the study prime splits in $N$. It follows that the $s-1$ factor annihilates the image of $\Phi_p^{t-1}$ in this quotient. At any place above $\mathfrak p$, $t$ belongs to its decomposition group and the same argument uses $t-1$ on $\Phi_p^{s-1}$. At every remaining finite place the relative extension is unramified and $U_p^*$ is a unit. The archimedean places are complex. The cyclic Hasse norm theorem and the ideal orbit argument of §3 therefore give
$$
       N_{M^*/L^*}\gamma=U_p^*,\qquad (\gamma)=C^{1-\sigma}
              \quad\hbox{outside }S,\qquad
       I_p=[N_{M^*/L^*}C]\in{\rm Cl}_{L^*,S}/p.                 \tag{6}
$$
There is one $\gamma$, one $C$, and one resulting class $I_p$ for the two curves. The first two choices may vary without affecting the class.

For clarity, on the normable $S$-units the map $U\mapsto [NC]$ is additive on their classes modulo $p$, always using $\sigma$ with $r_N(\sigma)=1$. Moreover it sends input character $\chi$ to output character $\eta\chi$. To prove both assertions together, extend to $F'$, the compositum of $L^*$ with both full division fields occurring in §3. This is still abelian of prime-to-$p$ degree over $K$, contains $\mu_p$, and is linearly disjoint from $M^*$ over $L^*$. The construction commutes with extension of ideals, the full-field cup is $\mathbf F_p$-linear, and its conjugation law is that of §4. Norm after extension on ${\rm Cl}_{L^*,S}/p$ multiplies by $[F':L^*]$, proving injectivity and all three descended assertions. The same reasoning applies to sums of conjugates defining the mod-$p$ idempotents.

Let $\xi_{d,x}$ be the character of §4 restricted to $G_{L^*}$. Under $\Delta^*$ its ideal evaluation transforms by $\eta\chi=\psi_{\bar\pi,A}$ and it annihilates every other component of ${\rm Cl}_{L^*,S}/p$. There is a uniquely determined $c_{d,p}\in\mathbf F_p^\times$ after fixing the Kato normalization and the geometric bases, specified by
$e_\chi U_p^*=c_{d,p} b_\pi$ in $F'^\times/F'^{\times p}$.
The exact oriented comparison, up to the common cone/reciprocity sign already present in (2), is
$$
 \xi_{d,x}(\operatorname{Art}_{L^*} I_p)
      = \pm c_{d,p}\,\frac{[L^*:\mathbf Q]}2\,
                k_b\lambda_B(0,0)(x)\pmod p.                    \tag{7}
$$
Indeed $\xi_{d,x}(\operatorname{Art}_{F'}(I\mathcal O_{F'}))=
[F':L^*]\xi_{d,x}(\operatorname{Art}_{L^*}I)$. The conjugate representing the second full-field coordinate contributes the same value as the first in §3; $F'$ may be replaced by its prime-to-$p$ compositum with its complex conjugate for that calculation. The primes away from $S$ in the ideals cause no local terms in (7). The two nonzero scalars $c_{d,p}$ need not agree. For each original pair the first digit $\lambda_B(0,0)(x)/p\bmod p$ is nonzero precisely when its strict character is nonzero on this single ideal class.

## 7. A uniform absolute height and the remaining norm obstruction

Fix the old lattice $\mathfrak m_0$. Choose a generator $\bar\pi$ of $\bar{\mathfrak p}$. Robert's exact homothety rule gives
$$
 W_p=\Psi(1;\mathfrak f^*,(5)^{-1}\mathfrak f^*)
      = \Psi(1/\bar\pi;\mathfrak m_0,(5)^{-1}\mathfrak m_0).
$$
The argument on the right represents a torsion point of $\mathbf C/\mathfrak m_0$ with $[\bar\pi]P_p=[1]$. The ambiguity in a generator is the action of a Gaussian unit on the marked lattice and obeys the same homothety rule. The function of $P$ on the right is a fixed algebraic rational function on a fixed algebraic CM elliptic-curve model. To see the scalar of algebraicity, first identify the lattice up to scaling with a model of $j=1728$ over $\overline{\mathbf Q}$. Its origin and its 5-torsion divisor are algebraic. A rational function with that divisor exists over a fixed number field, by the one-dimensionality of the corresponding Riemann–Roch line and its trivial divisor class. The ratio with Robert's function is a scalar fixed independently of $p$. Evaluate it at any torsion point of sufficiently large order prime to $5$ away from the divisor: the algebraicity of a nonzero Robert value follows from the ray-field property for a primitive torsion point, or directly by the displayed scaling rule at $1/m$ for fixed $m$ coprime to $5$. This proves the assertion about the scalar. The homothety, divisor and special-value properties are given explicitly in Oukhaba–Viguié, *On the $\mu$-invariant of Katz $p$-adic $L$ functions attached to imaginary quadratic fields and applications*, §3, equations (1)–(5), [arXiv:1311.3565](https://arxiv.org/pdf/1311.3565#page=3), published in *Forum Mathematicum* **28** (2016), [DOI 10.1515/forum-2013-0194](https://doi.org/10.1515/forum-2013-0194).

On this fixed model the logarithmic Weil height of the $x$-coordinate of any torsion point is uniformly bounded, by comparison with its zero canonical height. The height of $y$ is bounded too by the fixed Weierstrass equation. The height inequality for fixed homogeneous coordinates of a rational function now yields $h(W_p)\le C_0$ for an absolute constant depending only on the old model and function. The class field degree formula gives $[H_{\mathfrak f^*}:K]\le C_1(p-1)$ and $[L^*:K]\ge p-1$. Since absolute height is Galois-invariant and subadditive for products,
$$
             h(\Phi_p)\le C_0C_1,\qquad h(U_p^*)\le 4C_0C_1.    \tag{8}
$$
This bound is for the actual unprojected global unit used in (6); it does not require integer representatives for character projectors. Every $U_p^*$ has two nonzero donor projections. The finite Gras formula, the general faithful-component smoothing argument and the fourth local digit of the **target's own** Robert unit were previously recorded in the 053b0974 session's R159, *The exact tame elliptic-unit index and the original fourth local digit*. The rank-zero donor class (4), its use in the $N$-anticyclotomic norm, the common unprojected unit for both donors and the actual strict evaluations (7) are the comparisons established here.

There is no upper bound in (8) for the height of a norm preimage $\gamma$, or for the norm of a preferred representative of the ideal class in (6). The cyclic norm of an $S$-unit upstairs gives $I_p=0$, by taking $C=1$; more generally choosing a $\gamma$ makes $[C]$ invariant under $\operatorname{Gal}(M^*/L^*)$. McCallum–Sharifi Proposition 6.2 identifies the latter invariant classes modulo classes extended from the base with
$$
 \big(\mathcal O_{L^*,S}^\times\cap N_{M^*/L^*}(M^*)^\times\big)
             /N_{M^*/L^*}\mathcal O_{M^*,S}^\times .
$$
The class of the particular $U_p^*$ maps to the invariant class of $C$ modulo extension (depending on the chosen orientation of $\sigma$). Formula (7) involves its further **norm modulo $p$ and the two specified strict characters**. Vanishing of both evaluations allows a nonzero class $I_p$ in their common kernel, and a trivial class $I_p$ does not in general identify $U_p^*$ as an $S$-unit norm. Here both places above $p$ ramify in the $N$-anticyclotomic line, so the one-nonsplit-prime version of McCallum–Sharifi's genus formula is not available as stated. An independent arithmetic lower bound on these evaluations is open. Even a nonzero first digit on a strict Mordell–Weil generator by itself leaves the higher Selmer contribution in R252 to be controlled. No change in the known set of study primes with provably finite usual Tate–Shafarevich group follows from (7) or (8).


The common source does not identify the two target characters. Indeed, let $z$ be the old quadratic involution which flips $\sqrt{137}$ and fixes $H,\sqrt3,\sqrt{73}$. The disjointness proved in §6 supplies this element. It has $\eta(z)=1$, so its lift commutes with $\sigma$. The source and target characters belonging to $d=137$ have $z$-value $-1$, whereas those belonging to $d=219$ have $z$-value $+1$. Consequently the integral idempotents $(1-z)/2$ and $(1+z)/2$ split the corresponding units, ideal classes, norm and extension maps, and the map $U\mapsto[NC]$. The original Artin evaluations respect this splitting. A common unprojected unit and a common ideal therefore give simultaneous arithmetic representatives but no relation forcing either projected evaluation to be nonzero.

### Source use

The use of Rubin's Gras theorem is the equality in *Inventiones* **103** (1991), Theorem 3.3, in its prime-to-$4[L_B:K]$ range. Rubin's *Euler Systems*, Chapter III, Theorem 3.1 gives one divisibility; the equality is explained there in Remarks 3.3 and is already incorporated with its full primitive-conductor argument in R159. Oukhaba–Viguié's later theorem for primes dividing $w_K$ is not used. McCallum–Sharifi Theorem 2.4 is applied only after adjoining $\mu_p$ through a prime-to-$p$ extension; Proposition 6.2 is used only for its unconditional first isomorphism. Its additional one-nonsplit-prime assertion is not assumed.
