# A distribution of elliptic cup products with the original marked prime unit as its total trace

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and let $p>7$ be an ordinary split nonanomalous prime as in [the fixed opposite regulator formula](2026-12-10-a-fixed-motivic-class-for-the-opposite-selmer-ideal-and-two-nonzero-local-regulators.md). Put $\mathfrak p=(\pi)$, $v_0=\pi/\bar\pi$, $T=T_{\mathfrak p}E$, $W=T^{-1}$ and $\bar T=W(1)$. The following construction uses a collection of auxiliary conductors inert in $K$. Their Frobenius fixes the actual divisor $\mathfrak p-\bar{\mathfrak p}$ under corestriction at every stage.

For each $b\ge1$ there are infinitely many rational primes $r$ inert in $K$, with $r\equiv1\bmod p^b$ and with $p$ a $p^b$th power modulo $r$. Indeed the splitting field of $X^{p^b}-p$, together with $\mu_{p^b}$, is unramified at $3$ and so does not contain $K$. Apply Chebotarev to prescribe the identity there and the nontrivial automorphism on $K$. Omit $2,3,5,p$. Let $D_{r,b}$ be the cyclic degree-$p^b$ subfield of $\mathbf Q(\mu_r)$. Both places above $p$ split completely in every field
$$
 L=K\prod_r D_{r,b_r}
$$
in which only finitely many factors occur. All $D_{r,b}$ are real. Put $H=\operatorname{Gal}(L/K)$ and fix a compatible choice $w$ of place over $\mathfrak p$. Write $c$ for complex conjugation.

There is a unique element $u_L$ in the **minus part of the $p$-adic lattice of $p$-units** of $L$ with divisor $w-cw$. For inclusions $L'\subset L$ in these towers,
$$
                   N_{L/L'}u_L=u_{L'},\qquad u_K=v_0.                \tag{1}
$$
The translates $hu_L$ are a $\mathbf Z_p$-basis of that minus lattice. They lie in the integral group-ring span of a single rank-one smoothed Rubin–Stark unit.

Assume also that the original opposite regulator at $p$ is a unit; this has been verified for $31$ and $67$. Use the global $\eta\in H^1(G_{K,S},W)$ corresponding to a fixed integral generator at $\bar{\mathfrak p}$, with $S=\{v:v\mid30p\}$. There is a unique $\eta_L$ with the same local value over $c w$ and zero over the other primes above $\bar{\mathfrak p}$. For $h\in H$ define
$$
 b_L(h)=\operatorname{Cor}_{L/K}
                  \big(\operatorname{Kum}(u_L)\cup h\eta_L\big)
                   \in H^2(G_{K,S},\bar T).                          \tag{2}
$$
These are integral classes at every coefficient depth. They are also compatible in the auxiliary conductor. If $H\to H'$ corresponds to $L/L'$, then
$$
 \sum_{h\mapsto h'} b_L(h)=b_{L'}(h'),\qquad
 \sum_{h\in H} b_L(h)=\operatorname{Kum}(v_0)\cup\eta.               \tag{3}
$$
Thus the original single cup with $v_0$ is the augmentation of a distribution over these auxiliary fields. A choice of a nonzero logarithmic normalization of $v_0$ in an adjoint Beilinson–Flach formula scales this entire identity by that same number.

## Integral units supported above the two marked primes

Take $S'=\{\infty,3,p\}\cup\{r:r\text{ occurs}\}$ as rational places, $T'=\{5\}$, and $V=\{p\}$ with marked upper place $w$. The upper and lower fields are abelian over $\mathbf Q$. The smoothed unit lattices have the same $p$-adic spans as the unsmoothed ones. At $5$ the residue degrees are $2p^i$, and $5^{2p^i}\not\equiv1\bmod p$. The fields $L$ have no roots of unity of order $p$ since $p$ splits completely over $K$. Their roots of unity have orders prime to $5$ by ramification, so the congruence at $5$ kills all torsion. Use the minus rank-one Rubin–Stark element $\epsilon_L\in e^-(\mathbf Z_p\otimes\mathcal O_{L,S',T'}^\times)$; the existence statement for abelian extensions of $\mathbf Q$ and the rank-one exterior bidual are as in [the first higher norm calculation](2026-12-10-first-higher-norms-of-marked-prime-units-and-their-cup-products-over-split-auxiliary-layers.md).

Complex conjugation belongs to the decomposition group of every prime above $3$ or any of the inert $r$. At $3$ it is in inertia. At an $r$ the image of the decomposition group in $\operatorname{Gal}(K/\mathbf Q)$ is surjective. An element $(c,h)$ in that group raised to the odd order of $h$ is $(c,1)$. Thus all these divisors vanish in the minus part. Also $\mathbf Z_p\otimes\mathcal O_L^{\times,-}=0$ by the unit theorem for a CM field: if $x$ is a unit, $x/cx$ has absolute value $1$ at every Archimedean place and is a root of unity. The divisor map embeds the minus $p$-unit lattice in $\mathbf Z_p[H]$, using $w-cw$ as divisor basis.

The rank-one norm relation gives
$$
                   N_{L/K}\epsilon_L=\pm2^{\#\{r\}} v_0               \tag{4}
$$
in additive lattice notation and with the same ordering at $p$. Indeed on the minus character $L(0,\chi_{-3})=1/3$; smoothing at $5$ multiplies by $6$, and the extra Euler factors at each inert $r$ are $1-\chi_{-3}(r)=2$. The split zero at $p$ contributes $\log p$ and the regulator of $v_0$ at the marked place in the minus character is $\pm2\log p$. The norm relation follows equally by applying the quotient map on the equivariant leading term and the marked order-one regulator, as $p$ is completely split. This calculation uses no special-value nonvanishing for the elliptic curve.

The image $a_L=\operatorname{div}(\epsilon_L)$ in $\mathbf Z_p[H]$ has augmentation $\pm2^{\#\{r\}}$ by (4). Since $H$ is a $p$-group the group ring is local with maximal ideal $(p,I_H)$, and $a_L$ is invertible. The element $u_L=a_L^{-1}\epsilon_L$ has exactly the specified divisor. The divisor map is now surjective and injective, which proves uniqueness and the basis assertion. As $p$ splits completely, the norm maps the oriented upper divisor to the oriented lower divisor with coefficient one. This proves (1), including the normalization at $K$. The argument also proves that the minus parts of the individual ideal classes of prime differences $w-cw$ have trivial $p$-primary projection; it needs no bound on the rest of a class group.

## The second coefficient and the trace to the original field

At $r$ inert in $K$ the square of rational Frobenius of $E$ acts on $T$ by $-r$, by good supersingular reduction and the CM character. Since $r\equiv1\bmod p$, all three coefficients $T/p,\bar T/p,W/p$ have Frobenius $-1$ at the unique prime of $K$ above $r$, where the residue cardinality is $r^2\equiv1$. Their local complexes and the local complexes of their dual Tate twists are acyclic. This gives unchanged unrestricted and compact groups upon adjoining these auxiliary places to $S$, at all finite coefficient depths.

By the unit hypothesis and duality, the localization cone for $W/p$ from the global complex to the sum of full local complexes over $\bar{\mathfrak p}$ is acyclic over $K$. The old local complexes are acyclic by the inertia checks in the fixed regulator formula. Over $L$ take Shapiro over $A_a[H]$ for $A_a=\mathbf Z/p^a$ and all $a\ge1$ with the auxiliary primes adjoined. A filtration by powers of the maximal ideal has trivial residual coefficient modules on its successive quotients after removing the common twist $W/p$. The cone is exact on triangles, and is therefore acyclic over $L$ as well. The finite coefficient isomorphisms pass to the inverse limit. Since all the completions at the marked places equal the completion downstairs, localization identifies the global $H^1(W)$ with one free copy of $\mathbf Z_p[H]$. This defines $\eta_L$ and gives, with $J=\operatorname{Gal}(L/L')$,
$$
 \operatorname{Cor}_{L/L'}\eta_L=\eta_{L'},\qquad
 \sum_{j\in J} j\eta_L=\operatorname{Res}_{L/L'}\eta_{L'}.
$$
The auxiliary primes included in the notation here may be inserted at the lower level as well: any residue-degree change there is a power of $p$, so the residual eigenvalue remains $-1$.

Now sum (2) on a fiber of $H\to H'$ and use the last restriction formula. The projection formula followed by (1) gives (3). Integral Poitou–Tate duality gives the same trace identity after evaluation on any actual strict class, with its restriction in the upper terms. A finite order character of $H$ of $p$-power order reduces to $1$ at the residue field. Consequently a specialized sum $\sum_h\chi(h)b_L(h)$ paired to a unit against an integral strict class would force a unit bottom pairing. The converse inference from mere characteristic-zero nonvanishing of a specialized sum does not hold.

## A first higher norm with only the original prime unit as coefficient

For an explicit check at finite depth, take one inert conductor $r$, put $H=\langle\sigma\rangle$ of order $p^a$ and choose a further split rational prime $\ell$ unramified in $L$ with the marked Frobenius $\sigma$ in $H$. Such primes are supplied by Chebotarev. Adding $\ell$ to $S'$ changes the rank-one upper unit to $\epsilon'=(1-\sigma^{-1})\epsilon_L$ in the convention with arithmetic Frobenius. The rank downstairs over $K$ for the same split places increases to two. In $L^\times/L^{\times p^a}$ we have the exact identity
$$
 -\sum_{j=0}^{p^a-1} j[\sigma^j\epsilon']
   =\operatorname{Res}_{L/K}[N_{L/K}\epsilon_L]
   =\pm2\,\operatorname{Res}_{L/K}[v_0].                              \tag{5}
$$
Indeed the group-ring operator on the left equals $N_H-p^a\sigma^{-1}$. Local reciprocity at $\ell$ is unramified here; it kills $v_0$ at $\ell$ and sends a local uniformizer to $\sigma$. This agrees with the rank-two contraction in the higher norm theorem. Cupping (5) with the single marked upper $\eta_L$ and applying corestriction returns $\pm2[v_0]\cup\eta$. In contrast, the ramified auxiliary construction which separates the entire Selmer group has the additional $v_\ell$ term in its first higher norm. Equations (3) and (5) prove the exact return to the fixed class, with no assertion that any of the specialized elliptic cups is a unit or that the original Mordell–Weil quotient has bounded corank. [Burns–Kurihara–Sano, On zeta elements for $\mathbf G_m$, §5](https://ems.press/content/serial-article-files/26320?nt=1).

## The two local rows from the original 648 elliptic Eisenstein classes

Impose also $r\equiv-1\bmod90$ for each auxiliary prime. This preserves existence: $\mathbf Q(\mu_{90})$ is disjoint from the splitting field of $X^{p^b}-p$ together with $\mu_{p^b}$, because the latter is unramified outside $p$, the former is unramified at $p$ and $\mathbf Q$ has no nontrivial everywhere finite-unramified extension. Prescribe inversion on $\mu_{90}$. Exclude the auxiliary primes dividing the smoothing integer $s=91$ and impose $p\nmid s(s^3-1)$ as in the opposite regulator formula. Both $31$ and $67$ satisfy this condition.

There is an integral global class $z_L\in H^1(G_{L,S\cup\{r\}},T(1))$ coming from an explicit finite sum of weight-one Eisenstein moments. Fix a basis of each rank-one local module $H^1(K_v,T(1))$ at $v=\mathfrak p,\bar{\mathfrak p}$ and the Tate-dual basis for $H^1(K_v,W)$. Their pairings are normalized by the local invariant maps, with $T(1)$ in the first slot. Define $P(h)$ and $Q(h)$ by the local coordinates of $z_L$ at $hw$ and $hc w$, respectively. Write $P=\sum_hP(h)h$ and $Q=\sum_hQ(h)h$ in $R=\mathbf Z_p[H]$. Then $P$ is a unit; the conjugates of $z_L$ generate the full global $H^1$ with these coefficients. In the same group ring, if $Y=\sum_h Y(h)h$ is the coordinate at $hw$ of the already marked $\eta_L$, then
$$
                         Y=-(Q/P)^\#,\qquad h^\#=h^{-1}.              \tag{6}
$$
This computes the other local row from two integral regulators of the same global torsion divisor. In particular these positive-weight regulators stay primitive at the marked prime under every $p$-power-order character of $H$.

Here is the algebraic divisor and its normalization. For a prime-to-$p$ torsion section $P_0$ killed by $N$, let $Z(P_0)$ be the $T(1)$ component of $N^{-1}\operatorname{mom}^1[N]_*({}_s\mathrm{EI}_{P_0})$ in the notation of Kings–Loeffler–Zerbes. It is independent of replacing $N$ by any prime-to-$p$ multiple, because $[k]_*$ multiplies the first moment by $k$. It is integral. For a finite étale subscheme of such sections use their construction on that subscheme directly; over a splitting field it is the sum of its sections. For any integer $r$ prime to $ps$ one has
$$
             r\sum_{[r]Q_0=P_0} Z(Q_0)=Z(P_0),\qquad
             Z(-P_0)=-Z(P_0).
$$
These follow from isogeny compatibility of the Eisenstein–Iwasawa class and of the first moment. Theorem 4.4.4 identifies the corresponding rational classes with smoothed étale Eisenstein classes. At the old orbit $\mathcal A$ of 648 primitive $90$-marks, $sA=A$. The smoothing factor is $s^2-s^{-1}$, a unit under the stated exclusion. Up to signs and powers of $90$ which are also units, the sum $z_K=\sum_{A\in\mathcal A} Z(A)$ generates the same integral line as the degree-one regulator of the fixed $\Xi$. Indeed after splitting the prime-to-$p$ torsor, $N^{-1}[N]_*$ on the first moment amounts to taking the $p$-primary component of a division point. Kings's explicit specialization formula (Theorem 4.2.9, $k=1$) is precisely this sum of Kummer values against those components; changing all torsion signs contributes a single global sign. The motivic-to-polylogarithmic comparison at the old level introduces only powers of the level and the indicated smoothing factor. [Kings–Loeffler–Zerbes, §§4.1–4.4](https://discovery.ucl.ac.uk/id/eprint/1497960/1/Zerbes-S_1503.02888v5.pdf). [Kings, §§4.2.5 and 5.1](https://arxiv.org/pdf/math/0003113).

Put $m=\prod r$ with each conductor prime included once. For each $A\in\mathcal A$ take $[m]^{-1}A$ **in $E[90]$**. Add to it a component $a_rR_r$ at each $r$, where $R_r$ generates the rank-one $(\mathcal O_K/r)$-module $E[r]$ and $a_r$ ranges over the nonzero elements of $\mathbf F_{r^2}$. For the divisor over $L$ retain the single coset in which $N_{\mathbf F_{r^2}/\mathbf F_r}(a_r)$ maps to $1$ in the quotient $\operatorname{Gal}(D_{r,b_r}/\mathbf Q)$ of $\mathbf F_r^\times$. These conditions make a finite étale subscheme over $L$: on $E[r]$ the CM Galois multiplier has finite-field norm equal to the cyclotomic character by the Weil pairing. The full 648 old marks are Galois stable. The translates under $H$ of this one subscheme partition all the choices with every $r$-component nonzero, with no multiplicity. Define $z_L$ by the sum of $Z$ on this one subscheme.

For clarity, for any finite set of these primes the total trace is
$$
              \operatorname{Cor}_{L/K} z_L=
                          \prod_{r\mid m}(1+r^{-1})\,z_K.             \tag{7}
$$
To see the coefficient directly, apply inclusion–exclusion to $mQ_0=A$ according to which $r$-components are zero. If the components at the primes of $d\mid m$ are forced to be zero, the remaining complete fiber maps under $[m/d]$ to the unique $[d]^{-1}A\in E[90]$. Its sum of first moments is $(m/d)^{-1}Z([d]^{-1}A)$. Each $r$ acts by $-1$ on $E[90]$, so the sign of $Z([d]^{-1}A)$ cancels the inclusion–exclusion sign. The resulting divisor sum is $\sum_{d\mid m}d/m$. These identities descend integrally: one can use the finite étale trace formulas above, or verify after adjoining $E[90m]$ and use inflation–restriction. That extension is unramified at $\mathfrak p$, where the residual coefficient of $T(1)$ has the nontrivial tame character $\alpha^2$. Thus its residual invariants vanish even after this base change.

The augmentation of $P$ is the $\mathfrak p$-coordinate of (7), a unit since $r\equiv1\bmod p$ and the opposite regulator is a unit at the base. This proves $P\in R^\times$. Duality, or the previous filtration argument applied to $T(1)$ with zero condition at $\mathfrak p$, identifies the global lattice with the full local row at $\mathfrak p$. Hence $z_L$ is a generator over $R$. Apply the global reciprocity law to $z_L$ and $k\eta_L$ for every $k\in H$. The only local contributions are the two marked prime sets. At the inert auxiliary primes the residual eigenvalue of $T(1)$ is $-r^3\equiv-1$, with dual eigenvalue $-1$, and remains so after any odd $p$-power residue-degree change; the old inertia gates persist. In the chosen local dual bases, reciprocity gives
$$
                  \sum_{h\in H}P(h)Y(k^{-1}h)+Q(k)=0 .
$$
This is $PY^\#=-Q$ and proves (6). The computation determines the localizations of the global second factor in (2). Evaluating a class of degree two on an original strict degree-one class still requires its global compact pairing; the latter is not obtained by evaluating primary local pairings on its zero localizations.
