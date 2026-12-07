# The complete second anticyclotomic elliptic-unit derivative at every finite precision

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

Each $F(b_i)$ uses the actual character $\chi(\gamma)=1+b_i$ on the anticyclotomic tower. By BKO Lemma 3.14 its numerator, in the single-curve case, is the imprimitive central Hecke value $L_{pf}(\phi_j\chi,1)/\Omega_j$ and its denominator is $\delta_{\chi^{-1}}(v_{+,j})$. In the ratio case take the quotient of the two exact expressions. Retain these periods, Euler factors and coherent signed local generators in all layers; an independently discarded unit at each primitive root would change the sum. A single Iwasawa-unit change $F\mapsto VF$ multiplies the final $H(0)$ by $V(0)\in\mathcal O^\times$.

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
