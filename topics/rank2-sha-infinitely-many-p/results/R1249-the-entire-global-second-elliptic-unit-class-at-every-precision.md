# R1249 — The entire global second elliptic-unit class at every precision

**Status: proved reduction, not completion of the infinitude problem.** This result retains the original global CM elliptic-unit class, its twist and every $p^n$-digit. For either fixed curve, one genuine non-power at one depth suffices for finiteness of the entire usual primary group. The theorem does not assert infinitely many successful study primes. The two local coefficient formulas of R1248 and the global criterion here are distinct sufficient tests; no unproved all-depth identification between them is used.

The root review checked the integral freeness argument, the actual smoothing operator, both Kummer coordinates and restriction to the single fixed field $K^{\rm ab}$ against Agboola–Howard, BKO and Kato. In the auxiliary norm calculation the cyclic inert-$p$ kernel is not $\mathcal O_K$-stable; the proof correctly invokes Kato's general integer-smoothed theta distribution, Proposition 1.3(4).


Fix $E_j:y^2=x^3+37^j$, $j=1,3$, and a sufficiently large good inert prime as in [R1231](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md). Write $K=\mathbf Q(\sqrt{-3})$, $\Phi=K_p$, $\mathcal O=\mathcal O_\Phi$, $\Gamma=\operatorname{Gal}(K_\infty/K)$ for the anticyclotomic $\mathbf Z_p$-extension, choose $\gamma$ generating it, and put $t=\gamma-1$. The same generator is used at every level.

The original Rubin function $\mathscr L_j(t)\in\mathcal O[[t]]$ satisfies
$$
 \operatorname{ord}_t\mathscr L_j
 \ge \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E_j/\mathbf Q).
 \tag{1}
$$
The base usual Selmer injection, equality of the two corank conventions, the signed main conjecture, and the rank at least two are in R1231. In particular $\mathscr L_j=t^2 B_j$ with $B_j\in\mathcal O[[t]]$. If the entire usual primary group is infinite, then $B_j(0)=0$ exactly. The following two computations give $B_j(0)$ at any prescribed integral precision. Neither requires a first-digit unit.

## One local class at the $n$-th anticyclotomic layer

Let $\Psi_n$ be the completion of $K_n$ above $p$, with $G_n=\langle\gamma\rangle$ of order $N=p^n$. Use the CM lattice $\mathcal T=T_pE_j$ of rank one over $\mathcal O$, and its Weil dual $\mathcal T^\vee(1)$. Let $z_{j,n}$ be the original anticyclotomic specialization of the global system of elliptic units. The signed generator and all actions here use the dual lattice convention, before the conjugation which inverts $\gamma$.

Burungale–Kobayashi–Ota construct $z_{j,n}$ in Proposition 3.1 and define the Rubin function by
$$
 \operatorname{loc}_p z_{j,\infty}=\mathscr L_j\,v_+
$$
in Definition 3.13. Here the root number of each of our curves is positive. Their (2.7), Lemma 2.2(1), and Lemma 2.3(1) give
$$
 M_n=H^1(\Psi_n,\mathcal T^\vee(1))=
   \mathcal O[G_n]v_{+,n}\oplus\mathcal O[G_n]v_{-,n}.
$$
These are integral specializations of the Iwasawa modules. $K$ has class number one, the prime is good inert and $p\ge5$, and the local unit splitting assumed in the earlier signed theorem is proved for these primes. The signs and the actual Selmer inequality used in this application are those of R1231. [Burungale–Kobayashi–Ota, JIMJ 2024, §§2.2, 3.1.2 and 3.3.1](https://doi.org/10.1017/S147474802300021X)

Set $\mathcal N_n=\sum_{i=0}^{N-1}\gamma^i$ and $\mathcal D_{2,n}=\sum_{i=0}^{N-1}\binom i2\gamma^i$. Then, in the complete module $M_n/p^nM_n$,
$$
 \boxed{\ \mathcal D_{2,n}\operatorname{loc}_p z_{j,n}
       = B_j(0)\,\mathcal N_n v_{+,n}
       = B_j(0)\operatorname{res}_{\Psi_n/\Phi}v_{+,0}.\ } \tag{2}
$$
Indeed $t\sum i\gamma^i=N-\gamma\mathcal N_n$ and $t\mathcal D_{2,n}=\binom N2-\gamma\sum i\gamma^i$. As $N$ is odd, $t^2\mathcal D_{2,n}\equiv\gamma^2\mathcal N_n=\mathcal N_n\bmod N$ and $t\mathcal N_n=0$. Multiplying $\operatorname{loc}_p z_{j,n}=t^2B_j(t)v_{+,n}$ proves the first equality. The second follows by restriction after corestriction and the compatibility of the generators. The coefficients of $\mathcal N_n$ are all $1$. Freeness of $M_n$ therefore shows that the exact order of the class in (2) is
$$
 p^{\,\max(0,n-v_p(B_j(0)))}.
$$
For the single scalar reader one may pair (2) with the dual $v^\perp_{-,n}$ of BKO (2.12) using their local Tate pairing. The sum of the pairings with the conjugates of $v_{+,n}$ is $1$, by augmentation of (2.12).

Thus any nonzero value on the left side of (2), at any one finite level, implies finiteness of the entire usual $\Sha(E_j/\mathbf Q)[p^\infty]$. Infinite primary group forces the original complete second class to be divisible by $p^n$ at every $n$. This assertion concerns the actual twisted elliptic-unit localization and its second derivative. It does not assert vanishing of higher Taylor coefficients of the signed measure. No converse from primary finiteness to $B_j(0)\ne0$ is used.

## A formula from the interpolated odd layers alone

One may take $F=\mathscr L_j$, or $F=\mathscr L_j/\mathscr L_5$, where the fixed rank-zero partner's signed function is a unit outside a fixed finite exceptional set by R1231. Put $H=F/t^2$. The valuations of $H(0)$ and $B_j(0)$ are equal. Fix coherent signed generators once. For $i\ge1$ put $a_i=2i-1$, $P_i(t)=\Phi_{p^{a_i}}(1+t)$, $b_i=\zeta_{p^{a_i}}-1$ for a primitive root of that order, and define
$$
 C_i=-\operatorname{Tr}_{\Phi(\zeta_{p^{a_i}})/\Phi}
 \left(
 \frac{p^i F(b_i)}
 {b_i^3 P'_i(b_i)\prod_{k<i}P_k(b_i)}
 \right).
$$
For every $s\ge1$ one has the integral formulas
$$
                    C_i\in p^{i-1}\mathcal O,\qquad
                    H(0)\equiv\sum_{i=1}^s C_i\pmod {p^s}. \tag{3}
$$
An unramified coefficient field extension works without changing the formula. To prove it, divide $H$ in $\mathcal O[[t]]$ by the distinguished polynomial $D_s=\prod_{i\le s}P_i$ and denote the remainder by $R_s$. Because $D_s(0)=p^s$, $R_s(0)\equiv H(0)\bmod p^s$. Interpolating $R_s$ at the distinct roots $b$ gives the constant term as the sum of $-p^s H(b)/(bD'_s(b))$. For $b$ of exact level $a_i$, every $P_k(b)$ with $k>i$ equals $p$. This yields precisely the trace terms in (3); the extension by the $p$-power roots is totally ramified, so all primitive roots at each level constitute one Galois orbit. The integral congruences at successive $s$ show $C_i\in p^{i-1}\mathcal O$, even though the individual summands defining its trace have denominators.

Each $F(b_i)$ uses the actual character $\chi(\gamma)=1+b_i$ on the anticyclotomic tower. By BKO Lemma 3.14 its numerator, in the single-curve case, is the imprimitive central Hecke value $L_{p\mathfrak f}(\overline{\phi_j\chi},1)/\Omega_j$ and its denominator is $\delta_{\chi^{-1}}(v_{+,j})$. In the ratio case take the quotient of the two exact expressions. Retain these periods, Euler factors and coherent signed local generators in all layers; an independently discarded unit at each primitive root would change the sum. A single Iwasawa-unit change $F\mapsto VF$ multiplies the final $H(0)$ by $V(0)\in\mathcal O^\times$.

In particular an infinite usual primary group forces **every** partial sum in (3) to be zero modulo its indicated precision. The condition allows the nonzero terms of different layers to cancel. A nonzero partial sum at some depth suffices, even when its residue modulo $p$ vanishes. For two fixed curves, success at any finite depth for one of them for infinitely many distinct primes suffices by the pigeonhole principle. Identifying a fixed conductor Coleman value or a finite-binomial expression with (2) or the complete sum in (3) to its indicated precision remains a separate comparison. In particular R1231's first-layer coefficient calculation does not assert such a comparison at every precision.

For the non-CM $389{\rm a}1$ branch the corresponding all-depth statement concerns a different system: [R1230](../results/R1230-one-integral-heegner-scalar-and-the-unsquared-regular-height.md) uses the integral $\mu_p$, its original Heegner first derivatives at eligible auxiliary primes of each precision, and [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md) gives the complete second-point divisibility at all $p^n\mid \ell+1$. Those results do not identify the two curves' anticyclotomic elliptic-unit classes with Heegner derivatives on $389{\rm a}1$.


## Global first and second classes, and an algebraic power test

For this section use Agboola–Howard's integral convention $T=T_pE_j$, $W=E_j[p^\infty]$, $\psi$ the CM character on $T$, and let $z^{\mathfrak a}_\infty$ be **any one** of their original smoothed elliptic-unit systems for an ideal $\mathfrak a$ prime to $6pf$. It is the twist of the ordinary elliptic-unit Kummer system by $\rho=\psi\chi_{\rm cyc}^{-1}$. Thus the representation is $\mathbf Z_p(1)\otimes\mathcal O(\rho)$. Complex conjugation transports this convention to the dual CM convention and inverts $\Gamma$; no comparison of separately chosen generators enters the following assertions. [Agboola–Howard, *Anticyclotomic Iwasawa theory of CM elliptic curves II*, §§2–3, especially Proposition 3.3](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf)

Let $s=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E_j/\mathbf Q)$. Write $\mathscr S$ for the compact relaxed anticyclotomic Selmer module. Then
$$
             z^{\mathfrak a}_\infty\in t^{s-1}\mathscr S,\qquad
             \mathscr S\ \text{is free of rank one over }\Lambda=\mathcal O[[t]].
             \tag{4}
$$

Here are the integral details. At a finite layer the discrete finite condition at every place away from $p$ is zero, since the local points tensor $\mathbf Q_p/\mathbf Z_p$ are zero. Its compact orthogonal complement is the whole local $H^1$. For $v$ of good reduction away from $p$, every compact class is unramified: its restriction to inertia lands in $T(-1)^{\operatorname{Fr}_v=1}=0$, because the Frobenius roots have absolute value $\sqrt{Nv}$ whereas $Nv>1$. This applies over every finite layer. With $\Sigma$ the fixed set above $p$, infinity and bad reduction, the compact relaxed groups are accordingly $H^1(G_{K_n,\Sigma},T)$. By Shapiro and inverse limit, $\mathscr S=H^1(G_{K,\Sigma},\Lambda^\#\otimes_{\mathcal O}T)$; the inverse action in $\Lambda^\#$ is the one inducing corestriction in the tower. The finite-layer $H^0$ are zero (nontrivial tame character), so there is no inverse-limit correction in degree one.

The coefficient sequence for multiplication by $t$ now injects $\mathscr S/t\mathscr S$ into $H^1(G_{K,\Sigma},T)$. The target has no $p$-torsion, since $H^0(K,T/p)=0$. Agboola–Howard Proposition 3.3(i) says $\mathscr S$ is finitely generated, torsion-free of $\Lambda$-rank one. Thus $\mathscr S/t\mathscr S$ is finite free over $\mathcal O$. Lift a basis: by Nakayama it gives a surjection from a finite free $\Lambda$-module onto $\mathscr S$. Its kernel has zero reduction modulo $t$ because $t$ is injective on $\mathscr S$ and the reduced map is an isomorphism. Nakayama again gives zero kernel, proving freeness.

Let $X_{\rm str}$ be the dual of the discrete strict group over $K_\infty$. At the base, the usual Selmer group has $\mathcal O$-corank $s$ by the quadratic splitting and rational $3$-isogeny in R1231. Imposing zero localization at the unique prime over $p$ removes at most one from this corank, because the usual local condition is the Kummer image of the local points and has $\mathcal O$-corank one. The base strict group injects into the invariant part of the infinite-layer strict group: restriction preserves all those local conditions, and $H^0(K_\infty,W)=0$ by the nontrivial tame inertia. Hence
$$
 \operatorname{ord}_t\operatorname{char}_\Lambda(X_{\rm str})
 \ \ge\ \dim_\Phi (X_{\rm str}/tX_{\rm str})\otimes_{\mathcal O}\Phi
 \ \ge\ s-1.
$$
The first inequality is length versus generator number over the discrete valuation ring $\Lambda_{(t)}$. Write $C$ for the submodule of $\mathscr S$ generated by all the $z^{\mathfrak a}_\infty$. Agboola–Howard Proposition 3.3(ii) gives $\operatorname{char}(X_{\rm str})=\operatorname{char}(\mathscr S/C)$. In a basis of the free $\mathscr S$, the $t$-valuation of the coefficient of each element of $C$ is therefore at least $s-1$. The prime element $t$ divides these coefficients to the indicated power already in $\mathcal O[[t]]$. This proves (4) for each individual smoothing; it does not require that smoothing to generate all elliptic units.

In particular $z^{\mathfrak a}_\infty=t w$ integrally, since $s\ge2$. The fixed-base global class
$$
                         \kappa_{\mathfrak a,p}=w_0\in H^1(K,T)
$$
is well defined for the chosen generator $\gamma$. At every $n\ge1$ the first derivative $\mathcal D_{1,n}=\sum_{i=0}^{N-1}i\gamma^i$ satisfies
$$
       \mathcal D_{1,n} z^{\mathfrak a}_n
      \equiv-\operatorname{res}_{K_n/K}\kappa_{\mathfrak a,p}
          \pmod {p^n H^1(K_n,T)}. \tag{5}
$$
Indeed $t\mathcal D_{1,n}\equiv-\mathcal N_n\bmod p^n$. Restriction is injective on $H^1(K,T)/p^n$ because it maps into restriction on $T/p^n$-cohomology, whose kernel is zero by $H^0(K_n,T/p^n)=0$. Thus a nonzero $\kappa_{\mathfrak a,p}$ is detected at some finite layer. It implies $s=2$ by (4), so the usual primary group is finite. If the primary group is infinite then $s\ge4$ by the positive root number and the usual $p$-parity theorem over $\mathbf Q$. Hence (4) puts each global system in $t^3\mathscr S$. For $k=1,2$ this gives
$$
                  \mathcal D_{k,n} z^{\mathfrak a}_n
                    \in p^n H^1(K_n,T)\qquad(n\ge1). \tag{6}
$$
Indeed $t^3\mathcal D_{k,n}=0\bmod p^n$ in $\mathcal O[G_n]$ by the identities used above. This is global divisibility, so any global failure suffices even when a chosen local test vanishes. [Dokchitser–Dokchitser, Theorems 1.4 and 4.19](https://annals.math.princeton.edu/2010/172-1/p11)

For clarity, (6) can be checked by an ordinary multiplicative power test before any Coleman integration. Fix $n,k,\mathfrak a$. Take $m$ sufficiently large that the abelian ray field $F=K(fp^m)$ contains $K_n$, $E_j[p^n]$ and $\mu_{p^n}$. Such $m$ exists by the CM character and the anticyclotomic ray tower. For the norm-compatible elliptic units in this smoothing write $u_{\mathfrak a,m}\in F^\times$ for the original unit (equivalently take its fixed Kummer component modulo $p^n$). The twisting construction of AH §3, using the same coefficient vector through the inverse system, gives at precision $p^n$
$$
   z^{\mathfrak a}_n\bmod p^n
    =\operatorname{cor}_{F/K_n}
       \bigl(\operatorname{Kum}_{p^n}u_{\mathfrak a,m}\ \otimes v\bigr),
$$
where $v$ is a generator of the free rank-one $\mathcal O/p^n$ character $\rho$. Indeed the twist is constant over $F$ at that precision, and increasing $m$ takes the Kummer class to the same one by norm and corestriction. With an integral basis $1,\theta$ of $\mathcal O$ over $\mathbf Z_p$, set $\rho(h)=b_0(h)+b_1(h)\theta\bmod p^n$ for $h\in G=\operatorname{Gal}(F/K)$. Write $i(h)\in[0,N)$ for the exponent of $h|_{K_n}$ in the chosen $\gamma$. Define in $F^\times/F^{\times p^n}$
$$
 U_l=\prod_{h\in G} h(u_{\mathfrak a,m})^{
                      \binom{i(h)}k b_l(h)}\quad (l=0,1). \tag{7}
$$
Choose any integer representatives of $b_l(h)$. Restriction after corestriction, then the complete binomial sum over $G_n$, shows that the two Kummer coordinates of the restricted $\mathcal D_{k,n}z^{\mathfrak a}_n$ are exactly (7). All lifts of each $\gamma^i$ are included.

This restriction loses no class. The group $\operatorname{Gal}(F/K_n)$ is abelian and contains a central tame element acting on $T/p^n$ by a scalar whose reduction differs from $1$. Indeed at $p$ the Lubin–Tate tame image has order $p^2-1$, whereas $K_n/K$ has $p$-power degree. Since the scalar minus $1$ is invertible, the elementary central-element argument gives $H^1(\operatorname{Gal}(F/K_n),T/p^n)=0$: on cohomology the central action is the identity and, through its action on coefficients, also multiplication by that scalar. Inflation–restriction gives injectivity into $H^1(F,T/p^n)$. Kummer theory now proves
$$
 \mathcal D_{k,n}z^{\mathfrak a}_n\notin p^n H^1(K_n,T)
 \quad\Longleftrightarrow\quad
             U_0\ne1\ \text{or}\ U_1\ne1\quad\text{in }F^\times/F^{\times p^n}.
 \tag{8}
$$
Thus the existence at a given large inert $p$ of one choice in (8) suffices for the entire usual primary group to be finite. Here $n\ge1$ and $\mathfrak a$ is any allowed ideal, while only $k$ belongs to $\{1,2\}$. The power test uses the original global wild ray units, their full trace and their coefficient twist. An infinite set of successful study primes for the fixed curves is still required.


## One fixed smoothing and one unit in the abelian closure

For $p>223$ inert, all three choices in (7)–(8) may be fixed except the layer $n$. Use the basis $1,\omega$ of $\mathcal O=\mathbf Z_p[\omega]$ with $\omega^2+\omega+1=0$. Use the fixed smoothing ideal $\mathfrak b=(223)$ and $k=2$. Put $m=n+1$ and take $F=K(\mathfrak f p^{n+1})$. Write $U_{j,p,n}$ for the zeroth-coordinate product $U_0$ in (7) on the curve $E_{37^j}$. Its class is independent of the integer lifts of the exponents. Then
$$
\operatorname{ord}_t\operatorname{char}_\Lambda X_{{\rm str},j}\le 2
\quad\Longleftrightarrow\quad
\exists n\ge1:\ U_{j,p,n}\notin ((K^{\rm ab})^\times)^{p^n}.
\tag{9}
$$
Either side suffices for the finiteness of the entire usual primary group. The field $K^{\rm ab}$ is the same for every $p$ and $n$.

To see that the fixed smoothing generates $C$, write $b=223$. The integer $b$ is $1$ modulo $\mathfrak f=2\sqrt{-3}\,(37)$, since $\mathfrak f\mid(222)$. With the arithmetic Artin symbol $\sigma_{\mathfrak a}$, the elliptic-unit identity is $(N\mathfrak a-\sigma_{\mathfrak a})u_{\mathfrak b}=(b^2-\sigma_{\mathfrak b})u_{\mathfrak a}$ in additive notation. This holds for all allowed $\mathfrak a$; the two smoothing ideals need not be coprime to each other. Corestriction and the use of inverse theta values preserve this relation. Twisting replaces the action of $\sigma_{\mathfrak a}$ on the untwisted class by $\rho(\sigma_{\mathfrak a})^{-1}\sigma_{\mathfrak a}|_\Gamma$ on the twisted class: at every finite precision the second tensor factor is multiplied by $\rho(\sigma_{\mathfrak a})$ under the diagonal action. The rational ideal $(b)$ is fixed by conjugation, so its restriction to the pro-$p$ anticyclotomic group is trivial. Also $\psi((b))=b$ and $\chi_{\rm cyc}(\sigma_{\mathfrak b})=b^2$. The right-hand operator is therefore $b^2-b$, a $p$-adic unit. This expresses every $z^{\mathfrak a}_\infty$ as a $\Lambda$-multiple of $z=z^{\mathfrak b}_\infty$. Thus the $t$-order of $z$ in the free module $\mathscr S$ equals $\operatorname{ord}_t\operatorname{char}_\Lambda X_{\rm str}$. [Kato, (15.4.4) and §15.5, pp. 252–253](https://www.numdam.org/item/AST_2004__295__117_0.pdf)

The fixed smoothing may instead be $(5)$. This also generates $C$. At the good inert rational prime $5$, the trace on either fixed rational curve is zero: the cube map on $\mathbf F_5$ is bijective, so the quadratic-character sum for $x^3+37^j$ vanishes. The rational Frobenius has square $[-5]$; hence the CM Frobenius at the ideal $(5)$ is $\psi_j((5))=-5$. Consequently $\rho_j(\sigma_{(5)})=-1/5$, while its anticyclotomic action is trivial. The same integral smoothing relation has operator $25+5=30$, a unit for $p>5$. Thus (9), its single-coordinate assertion, and its finite-field power test apply unchanged to this one common smoothing. No varying smoothing is needed for either curve.

For the field assertion, the Hecke character on a principal ideal congruent to $1\bmod\mathfrak f p^n$ is $1\bmod p^n$. Thus $K(\mathfrak f p^n)$ contains $E_j[p^n]$ and by the Weil pairing also $\mu_{p^n}$. Since $K$ has class number one and $p\nmid6$, the pro-$p$ ray group at $p$ is $1+p\mathcal O$; its anticyclotomic quotient modulo the image of $1+p^{n+1}\mathcal O$ has order $p^n$. This follows from the $p$-adic logarithm and the $+,-$ eigenspaces of conjugation in the unramified quadratic ring $\mathcal O$. Hence $F$ contains $K_n$.

If $z$ has $t$-order at least three, then $\mathcal D_{2,n}z_n=0\bmod p^n$ for all $n$ by (6). If its order is two, write $z=t^2 w$ with $w\notin t\mathscr S$. The injection $\mathscr S/t\mathscr S\hookrightarrow H^1(G_{K,\Sigma},T)$ gives $w_0\ne0$, and the latter group is finitely generated over $\mathcal O$, hence $p$-adically separated. Therefore for some $n$ the class $\mathcal D_{2,n}z_n\equiv\operatorname{res}w_0\bmod p^n$ is nonzero, using the restriction injectivity following (5). If the order is one, (5) similarly gives a nonzero $\mathcal D_{1,n}z_n\bmod p^n$ at some layer. In the same quotient $t\mathcal D_{2,n}=-\gamma\mathcal D_{1,n}$: shifting the binomial coefficients gives the equality up to $\binom{p^n}{2}$ at the cyclic endpoint. Hence the second derivative is nonzero at this layer too. Equation (4) rules out order zero.

Finally work over $L=K^{\rm ab}$ and identify the untwisted part of the restriction via Kummer theory with $L^\times/(L^\times)^{p^n}\otimes_{\mathbf Z_p}\mathcal O$. Here and in this tensor notation the first factor has its natural $\mathbf Z/p^n$-module structure. The same central tame element as in (8) gives
$$ H^1(\operatorname{Gal}(L/K_n),T/p^n)=0.$$
Indeed the representation factors through the abelian group; its tame inertia surjects onto the residue-field units by the Lubin–Tate character. This also proves injectivity into $H^1(L,T/p^n)$. Write the restriction with its twist separated as $X\otimes v$, where $X=U_0+\omega U_1$ in additive Kummer notation. Invariance gives $\sigma X=\rho(\sigma)^{-1}X$ for $\sigma\in\operatorname{Gal}(L/K_n)$. One may choose a tame $\sigma$ with $\rho(\sigma)^{-1}=\omega\bmod p^n$ since $\rho^{-1}=\bar\psi$ and the prime-to-$p$ Lubin–Tate image contains these Teichmüller units; taking the tame part of the image fixes $K_n$. Then $\sigma U_0=-U_1$, so the vanishing of $U_0$ alone is equivalent to the vanishing of the entire restricted derivative. Together with the previous paragraphs this proves (9). Equivalently (9) can be applied in the finite field $F$. With the same lifts for identical quotient exponents, one can first take the norm of the smoothed unit to $K_n K(E_j[p^n])$, since both the twist coefficients and the binomial index are constant on its kernel.

There is a uniform archimedean consequence. By Amoroso–Zannier there is a constant $c_K>0$ with $h(y)\ge c_K$ for every nontorsion $y\in(K^{\rm ab})^\times$. If a representative of the true class of $U_{j,p,n}$, obtained by multiplying by any $p^n$-th power in $K^{\rm ab}$, satisfies $0<h(U)<p^nc_K$, then (9) holds. Otherwise a $p^n$-th root of $U$ in $K^{\rm ab}$ would have positive height less than $c_K$. No such height bound on these variable products is established here. [Amoroso–Zannier, *A uniform relative Dobrowolski's lower bound over abelian extensions*](https://doi.org/10.1112/blms/bdq008)

## Transport of the local signed bases on the ray $p\equiv-1\bmod222$

On this ray $(37/p)=(p/37)=1$ and the cube map on $\mathbf F_p^\times$ is bijective. Hensel's lemma gives $r\in\mathbf Z_p^\times$ with $r^6=37$. Write $E_0:y^2=x^3+1$ in this paragraph. The integral CM isomorphisms $\iota_j:E_{37^j}\to E_0$, $(x,y)\mapsto(r^{-2j}x,r^{-3j}y)$, preserve the local anticyclotomic field and satisfy $\iota_j^*\omega_0=r^j\omega_j$. Choose the plus generators of the dual twisted local Tate modules by pullback from the same $v_{+,0}$ for $E_0$. The dual exponential is functorial with target the line of invariant differentials. Its scalar in BKO (2.5) is measured relative to $\omega_j$, and (2.9) is its $\chi$-weighted trace. Thus, in the interpolation range $\Xi^+$, for all layers,
$$
\frac{\delta_{\chi^{-1},5}(v_{+,5})}{\delta_{\chi^{-1},j}(v_{+,j})}
    = r^{5-j}\qquad (j=1,3).
\tag{10}
$$
In particular the denominator in the exact trace for $F=L_j/L_5$ contributes a single $p$-adic unit for these compatible choices. The periods in the algebraic $L$-values remain attached to their respective curves. Changing back to another integral generator multiplies $F$ by a unit of $\Lambda$, and its quadratic coefficient by the augmentation of this unit because $F\in t^2\Lambda$. Formula (10) concerns the exact wild-character interpolation scalar and supplies no identification of a higher Coleman integral with the original class. [BKO, (2.5), (2.9), (3.3) and Lemma 3.14](https://doi.org/10.1017/S147474802300021X)


## Detection at inert rational auxiliary primes

Fix $j,p,n$ as in (9), and let $U_0,U_1$ denote the two coordinates of the second derivative with the fixed smoothing $(223)$ or the [equally generating smoothing $(5)$](../notes/2026-12-07-twelve-independent-elliptic-unit-directions-at-every-inert-depth.md). Use equal lifts for exponents that are equal in the quotient defining $L_0=K_nK(E_j[p^n])$. Then the products belong to $L_0$ by the norm grouping after (9). Put $L=L_0K(\mu_{222})$. The following assertions refer to primes outside the finitely many denominators and ramified primes. The original non-power in (9) is equivalent to the existence of an inert rational auxiliary prime $\ell$ with a prime $w$ of $L$ of residue degree two for which
$$
     \ell\equiv-1\bmod 222p^n,\qquad
     U_0^{(\ell^2-1)/p^n}\not\equiv1\bmod w .                       \tag{11}
$$
One may additionally require $v_p(\ell+1)=n$. When the Kummer class of $U_0$ has order $p^r>1$, the proportion of successful primes among the prescribed Frobenius class described below is at least $1-p^{-r}$. Here density concerns the auxiliary $\ell$ at fixed $j,p,n$.

To prove the needed implication, let $W$ be the finite module in $L^\times/(L^\times)^{p^n}$ generated by all $\operatorname{Gal}(L/\mathbf Q)$-conjugates of $U_0$, and put $N=L(W^{1/p^n})$ and $H=\operatorname{Gal}(N/L)$. This is a Galois extension of $\mathbf Q$, and the pairing $W\times H\to\mu_{p^n}$ is perfect. Fix an actual complex conjugation $c$ of order two. There is an order-three $\tau\in\operatorname{Gal}(L/K_n)$ from the local inertia at $p$, acting trivially on $\mu_{222p^n}$ and satisfying $\rho_j(\tau)^{-1}=\omega$. The relation $c\tau c^{-1}=\tau^{-1}$ holds on $L$: it holds on $E_j[p^n]$ by CM, while the actions on $K_n$ and the cyclotomic fields are trivial. Equation (9)'s coordinate computation gives $\tau^2+\tau+1=0$ on the module of conjugates by $\operatorname{Gal}(L/K)$, including conjugation by elements projecting nontrivially to $\Gamma_n$ since $\operatorname{Gal}(L/K)$ is abelian. It holds on the conjugate block as well because $c\tau c^{-1}=\tau^{-1}$. Consequently $W^{\tau=1}=0$, and the same holds on $H$ by duality and the trivial action of $\tau$ on $\mu_{p^n}$. In particular $N\cap K^{\rm ab}=L$, as the abelian extension on the left would otherwise give a nonzero quotient of $H$ with trivial conjugation by $\tau$. This also prevents a loss of the order $p^r$ on enlarging $L$ by an abelian extension of $K$.

For a Frobenius element in the coset $Hc$ represented as $hc$, its square on $N$ is $h\,c(h)$. For $w'\in W$ the Kummer pairing on this square equals the pairing on $h$ with $(1-c)w'$, since $c$ inverts $\mu_{p^n}$. The two elements $(1-c)U_0,(1-c)\tau U_0$ generate a group of exponent $p^r$. Indeed, if multiplying both by $p^d$ annihilates them, $c$ fixes both $p^d U_0$ and $\tau p^dU_0$, which by $c\tau c^{-1}=\tau^{-1}$ gives $(\tau-\tau^{-1})p^dU_0=0$. This last operator is invertible by $\tau^2+\tau+1=0$ and $p>3$. Thus $p^dU_0=0$. By perfectness, at most a proportion $p^{-r}$ of $h\in H$ annihilates both evaluations. Conjugating the prime over $\ell$ by $\tau$ allows either evaluation to be used for the same $U_0$. Chebotarev applied above the class of $c$ on $L$ therefore gives (11) with the asserted conditional lower density. The finite-field power in (11) is the standard Kummer residue symbol for the Frobenius square, since the residue field at $w$ has $\ell^2$ elements. In the reverse direction a global $p^n$-th power in $K^{\rm ab}$ cannot have (11), by the restriction injectivity and the equivalence of the two coordinates proved for (9); a power in $K^{\rm ab}$ for this specific $U_0$ is already a power in $L$.

For the optional restriction, $L$ does not contain $\mu_{p^{n+1}}$. At the fixed place over $p$ the image of the rational principal-unit subgroup $1+p^n\mathbf Z_p$ acts trivially on $E_j[p^n]$ and $K_n$, since it is on the cyclotomic direction, and on the tame extension $K(\mu_{222})$. Its norm to $\mathbf Q_p$ surjects onto $(1+p^n\mathbf Z_p)/(1+p^{n+1}\mathbf Z_p)$ since $p$ is odd. Use the previous abelian disjointness to prescribe the cyclotomic Frobenius as $-1+p^n\bmod p^{n+1}$ on this extension, compatibly with $c$ on $L$. The same Chebotarev count applies.

One explicit norm factor in (11) uses only a cyclic degree-$p$ isogeny. For the smoothing $(5)$, in the ray group at conductor $\mathfrak f p^{n+1}$ consider the rational subgroup $1+p^n\mathbf Z_p\bmod p^{n+1}$ at $p$ with trivial components at the tame primes. On a primitive marked point $T=T_{\mathfrak f}+S$ with $S$ of exact $p^{n+1}$ order it traverses the points $T+i[p^n]S$. Inverting the reciprocity convention gives the same orbit. With $C_S=\langle[p^n]S\rangle$ and $q_S:E\to E/C_S$, Kato (15.4.1) identifies the ideal smoothing $(5)$ on $E$ with the integer smoothing ${}_5\theta_E$. Since $\deg q_S=p$ is prime to $5$, Kato's Proposition 1.3(4) gives $(q_S)_*({}_5\theta_E)={}_5\theta_{E/C_S}$ for this elliptic isogeny. Evaluating the norm at $q_ST$ gives the product over the stated orbit (with the same inverse convention as $u$). This applies to the actual cyclic kernel $C_S$ even though it is not stable under $\mathcal O_K$ at an inert prime. [Kato, Proposition 1.3(4) and (15.4.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf) The $p$-component of this point has exact order $p^n$. This only evaluates the displayed norm factor. The other primitive ray labels, the binomial index and the coefficient character remain in (11).
