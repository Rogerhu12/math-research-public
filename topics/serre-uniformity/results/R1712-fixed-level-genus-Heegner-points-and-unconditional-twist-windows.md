# R1712 supplement. Fixed-level genus Heegner points and unconditional windows on the two original twists

**Status:** proved, using the classical split and ring-class Gross–Zagier formulas, the corrected irreducible Heegner-index inequality and the accepted rank-zero CM formula. No rank-one full BSD formula is assumed. Only the prime-to-fixed-set part of the rank-one Tate–Shafarevich group is bounded.

2026-12-08. Let $A_0$ be one of the four fixed CM curves $A_d$ in R1707 and R1712, with $d=19,43,67,163$. For a signed squarefree integer $\delta$ put $E=A_0^{(\delta)}$, $D=|\delta|$, and let $\Omega_E$ be the full real period of a minimal differential. In analytic rank one put $T_E=L'(E,1)/(\Omega_E\operatorname{Reg}E)$. There are a fixed positive integer $b_0$ and a fixed finite set of primes $\Sigma$ such that
$$
 b_0T_E\in\mathbf Z_{>0},\qquad
 \#\Sha(E)_{\Sigma'}\mid b_0T_E,\qquad
 C(E)\,\#\Sha(E)_{\Sigma'}\operatorname{Reg}E\ll_\epsilon (2D)^{5/6+\epsilon}. \tag{1}
$$
Here $\Sigma'$ denotes the subgroup of order prime to the primes in $\Sigma$. The same constants, enlarged once, work for the four stated curves. The argument gives a bounded denominator for the rank-one leading quotient in these families without bounding an auxiliary class number. It makes no assertion about the size of the $\Sigma$-primary part of $\Sha(E)$.

## A genus character on a fixed modular curve

Write $S$ for the primes dividing $2N(A_0)$. By absorbing into a twist $\tau$ the prime divisors of $\delta$ in $S$, and choosing its sign, put
$$
 B=A_0^{(\tau)},\qquad E=B^{(a)},\qquad
 a=\delta/\tau\equiv1\bmod4,\quad (a,2\prod_{q\in S}q)=1 .
$$
Thus $a$ is an odd signed fundamental discriminant, except for $a=1$, and $B$ belongs to a fixed finite set with $N=N(B)$ supported in $S$. The case $a=1$ is a finite set of curves and can be included by increasing constants. Fix $B$, the sign of $a$ and its unramified quadratic characters at the places in $S$. There are only finitely many possibilities. Only types containing an analytic rank-one twist need be considered.

For each such type choose once and for all an odd fundamental discriminant $b$ of opposite sign to $a$, coprime to $2N$, with the same local characters at every place in $S$ and $L(B^{(b)},1)\ne0$. To see existence, choose a signed odd prime discriminant $b'$ of the required sign and local characters by CRT and Dirichlet. The root number of a primitive quadratic twist prime to $N$ is $w(B)\chi_{b'}(-N)$. The finite signs at $N$ agree with those for $a$, while the sign at infinity changes. Thus $w(B^{(b')})=+1$. Apply Friedberg–Hoffstein, Theorem B(i), with the places $S$ and infinity prescribed as for $b'$. It gives infinitely many such nonvanishing twists. This invocation needs nonvanishing of one twist of one form; it imposes no upper bound on $b$ in terms of an independently varying conductor. The form $B$ and all the types in this choice are fixed. We may take $b\ne1$.

Let $g=(|a|,|b|)$, $K=\mathbf Q(\sqrt{ab})$, $D_K=ab/g^2<0$, and $H=\mathbf Q(\sqrt a,\sqrt b)$. The exceptional $K$ with extra units can be omitted at the cost of finitely many twists for each fixed $b$: the squareclass of $a$ is determined by $K$ and $b$. Assume $a\ne1$. The two nontrivial rational quadratic characters are distinct and the compositum has degree four. Every place in $S$ splits in $K$; $D_K$ is an odd fundamental discriminant. The character of $H/K$ is
$$
 \chi=\chi_a\circ\operatorname{Norm}_{K/\mathbf Q}
     =\chi_b\circ\operatorname{Norm}_{K/\mathbf Q}.
$$
It is trivial on rational ideles. It is an anticyclotomic ring class character of conductor exactly $g$. Indeed away from $2gD_K$ it is unramified. At an odd prime dividing $D_K$ exactly one of $a,b$ is unramified, so use that character in the norm formula. At an odd prime $q\mid g$, $K$ is unramified or split, and at each prime above $q$ the residue norm is surjective. The ramified quadratic character of conductor $q$ therefore remains ramified, and is trivial on principal units. It is trivial on the rational units sitting diagonally. Thus the least exponent of $q$ in the local quadratic order giving invariance is one. At $2$ both rational characters are unramified. These facts, global triviality on $K^\times$ and triviality on the complex connected group give the ring class assertion. In particular $H\subset H_g$, the ring class field of conductor $g$. The equality
$$
                             g\sqrt{|D_K|}=\sqrt{|ab|}                         \tag{2}
$$
holds also with common prime divisors of $a,b$.

Fix a modular parametrization $\varphi_B:X_0(N)\to B$ taking $\infty$ to zero. The conductor $g$ is coprime to $N$, and every level prime splits in $K$, so Cai–Chen–Liu, Theorem 2.14, applies on this fixed $X_0(N)$. Write $x$ for the conductor-$g$ Heegner point and form the actual sum
$$
 P=\sum_{\sigma\in\operatorname{Gal}(H_g/K)}\chi(\sigma)\varphi_B(x^\sigma).
$$
This gives a point in $B(H)$ on which $\operatorname{Gal}(H/K)$ acts through $\chi$. There is no division by the order of the ring class group. Let $s\in\operatorname{Gal}(H/\mathbf Q)$ project to the nontrivial automorphism of $K$. The points $P_a=P+\chi_a(s)sP$ and $P_b=P-\chi_a(s)sP$ belong to the full $\chi_a$ and $\chi_b$ eigenspaces respectively. Via the actual twist isomorphisms they give points in $E(\mathbf Q)$ and $B^{(b)}(\mathbf Q)$. The latter point is torsion by analytic rank zero and the rank-zero theorem. Since $P_a+P_b=2P$, and $E(\mathbf Q)$ has rank one by Gross–Zagier–Kolyvagin, we have
$$
                       4\widehat h_{\rm abs}(P)=m_a^2\operatorname{Reg} E
$$
for an integer $m_a$. It is nonzero: Artin induction factors the full Rankin function as $L(B,\chi,s)=L(E,s)L(B^{(b)},s)$, whose derivative is nonzero. The height normalized relative to $K$ is twice the absolute height.

The explicit Gross–Zagier formula (2.14) consequently gives, for some positive fixed $c_B$ (apart from the excluded extra-unit cases),
$$
             L'(E,1)L(B^{(b)},1)
               = c_B\,m_a^2\operatorname{Reg} E/\sqrt{|ab|}.                    \tag{3}
$$
The factors in $c_B$ are the Petersson norm of the newform of $B$, the degree of the fixed map and the fixed height normalization. In particular the variable level of $E$ is absent. The product identity includes the Euler factors at $q\mid g$: induction is an equality of Weil representations, and both sides here use their primitive local factors. At these $q$ the unramified representation of $B$ is tensored with two ramified characters, giving factor one.

For fixed $B$ and sign of $a$, $\sqrt{|a|}\Omega_{B^{(a)}}$ is constant in this family. At primes where $a$ is a unit the quadratic extension is unramified (also at $2$) or split, and the pullback of the minimal differential divided by the twisting factor is a unit by unramified base change for Néron models. A prime dividing $a$ is odd of good reduction for $B$. Completing the square over $\mathbf Z_q$ gives the standard integral twisted equation whose discriminant valuation is six, hence it is minimal, with the prescribed twisting factor in the differential. This also works at $q=3$ when $B$ is good there. At infinity twisting by positive $a$ preserves the real cycle, and negative $a$ uses the real cycle of the fixed negative twist. Equivalently the only remaining constants can be taken among a finite list of real period factors.

It follows from (3) that in each of the fixed types $T_E=c_{B,b,\pm}m_a^2$. The constant is positive and rational. For rationality one can take a single occurring rank-one member of the type and apply classical split Gross–Zagier on its own level with a negative fundamental Heegner discriminant $d_0$ prime to $2N(E)$, split at $2N(E)$, giving a nonzero rank-zero twist value. Such a choice follows by the same Friedberg–Hoffstein argument. The ordinary split height formula, including the minimal-differential comparison, is
$$
        c_\varphi^2 T_E T_{E^{(d_0)}}=2^{e} I_{d_0}^2,\qquad
        T_{E^{(d_0)}}=L(E^{(d_0)},1)/\Omega_{E^{(d_0)}} .                     \tag{4}
$$
Here $I_{d_0}$ is the index of the actual Hilbert-class Heegner trace in the free group over $\mathbf Q(\sqrt{d_0})$, and $c_\varphi$ is the Manin multiplier of a rational parametrization of $E$. Take $d_0<-4$. Here is the required normalization, so that (4) does not rely on an unproved rank-one BSD input. In classical Gross–Zagier the projected height over $\mathbf Q(\sqrt{d_0})$ is $c_\varphi^2\sqrt{|d_0|}L'(E,1)L(E^{(d_0)},1)/\|\omega_E\|^2$, with the fixed unit factor from $\mathcal O_{\mathbf Q(\sqrt{d_0})}^\times=\{\pm1\}$. The field-relative height is twice the absolute height. The free subgroup from $E(\mathbf Q)$ has index at most two in the rank-one free group over the quadratic field: the anti-invariant part is torsion, and trace represents twice each point in the free quotient. The sum of the integral plus and minus period lines has index at most two in the complex period lattice, and the real locus has at most two components. Consequently $\|\omega_E\|^2/\sqrt{|d_0|}$ is $\Omega_E\Omega_{E^{(d_0)}}$ times a bounded integral power of two. For this choice $d_0$ is a square unit at every old bad place and at $2$; at each new odd prime the integral quadratic twist of a good equation has discriminant valuation six, hence is minimal. At every other place the twist is unramified and Néron differentials change by a unit. Thus there is no further rational differential factor. Substituting the actual Heegner index gives exactly (4) with $|e|\le C$ absolute. This reasoning is valid for an arbitrary elliptic curve in the stated split Heegner situation. The rank-zero quotient on the left is rational and positive by CM rank-zero BSD (Burungale–Flach and the quadratic descent used in R1707). Therefore $T_E$ and the nonzero constant in (3) after division by the period are rational. The same argument for isolated finite twists covers the exclusions above. One may now clear the denominators of finitely many positive constants to get the single fixed $b_0$ in (1). Its numerical value is not required for an asymptotic window.

## Recovering the prime-to-fixed-set Tate–Shafarevich group

For each $E$ choose any $d_0$ with the properties in (4). The auxiliary discriminants in this paragraph may vary. Irreducibility of $E[r]$ over $\mathbf Q$ is preserved by quadratic twist. It holds for every large prime $r$ for these fixed $A_0$: at inert good primes their CM inertia contains a nonscalar element in the nonsplit Cartan, and at split good primes the two distinct ordinary inertia lines are exchanged by complex conjugation. The ramified and bad primes of $A_0$ form a fixed finite set. Equivalently, the rational cyclic prime-isogeny classification alone gives irreducibility for every $r>163$.

The corrected Matar–Nekovář Heegner-index inequality, (0.11), applies for odd irreducible $r$ on this split Heegner field. In its form for valuations,
$$
 v_r\#\Sha(E)+v_r\#\Sha(E^{(d_0)})\ \le\ 2v_r(I_{d_0}). 
$$
Indeed the restriction of scalars is $2$-isogenous to $E\times E^{(d_0)}$. The rational rank-zero BSD equality for the complementary twist gives $v_r(T_{E^{(d_0)}})=v_r\#\Sha(E^{(d_0)})$ for $r>163$. All its curves are potentially good everywhere. Their component groups at any prime have order at most four, and their rational torsion is uniformly bounded by Mazur's theorem. Subtract the complementary valuation in (4) to obtain $v_r(c_\varphi^2 T_E)\ge v_r\#\Sha(E)$.

For clarity, here only the large-prime *support* of $c_\varphi$ matters. For $r>163$ outside the fixed bad places of $A_0$, $E$ has good reduction or, if $r\mid\delta$, type I$_0^*$ at $r$. The optimal curve in its rational isogeny class has the same minimal discriminant valuation at that $r$. A least-degree rational isogeny is cyclic and has degree at most 163. Consequently its differential and that of its dual are units at $r$, both over $\mathbf Q_r$ and after passage to a common good-reduction field. Comparing the two scalings to good minimal differentials gives equality of the original two minimal discriminant valuations. Edixhoven, Theorem 3, excludes $r$ from the optimal Manin constant at good or I$_0^*$ reduction. Composition with the isogeny to $E$ still has unit differential at $r$. We may take $\Sigma$ to contain all primes at most 163 and all bad primes of $A_0$. No estimate on powers of primes in this fixed set in the Manin constant is needed: integrality of $b_0 T_E$ at those primes was already proved on the *fixed* parametrization in (3). Hence $\#\Sha(E)_{\Sigma'}$ divides the positive integer $b_0 T_E$.

## Bounds on the original two twists

Let $\psi_0$ be the unitary Hecke character of the fixed CM curve $A_0$ over the fixed field $M_d=\mathbf Q(\sqrt{-d})$, normalized so that
$$
 L(E,1+it)=L(\psi_0\eta_\delta,1/2+it),\qquad
 \eta_\delta=\chi_\delta\circ\operatorname{Norm}_{M_d/\mathbf Q}.
$$
The character $\eta_\delta$ is genuinely quadratic and has analytic conductor $Q\ll_d(2D)^2$. At a new odd prime outside the fixed bad set its conductor exponent is at most one, including at an inert rational prime; at the finitely many fixed places only finitely many quadratic local types occur.

There is a direct application of Nelson's Theorem 1.1, which permits a unitary Eisenstein series. For $|t|\le1$, take the representation of $\mathrm{PGL}_2(\mathbf A_{M_d})$ induced by the reciprocal pair $\psi_0|\cdot|^{it},\psi_0^{-1}|\cdot|^{-it}$. Denote it by $\sigma_t$. Its conductor is uniformly bounded in this interval, and
$$
 L(\sigma_t\otimes\eta_\delta,1/2)
   =L(\psi_0\eta_\delta,1/2+it)
      L(\psi_0^{-1}\eta_\delta,1/2-it)
   =|L(E,1+it)|^2.
$$
Nelson's bound, with its polynomial dependence on $C(\sigma_t)$, therefore gives uniformly for $|t|\le1$ (and with a fixed polynomial factor in $1+|t|$ for arbitrary real $t$)
$$
                      |L(E,1+it)|\ll_{d,\epsilon}(2D)^{1/3+\epsilon}. \tag{5}
$$
This application imposes no trivial-angular-type condition: it uses Theorem 1.1 with a quadratic twisting character, not Theorem 1.6 for a general Hecke character.

To obtain a derivative bound, take $\rho=(10\log(2D))^{-1}$. Interpolate (5) with the absolutely convergent line $\Re s=2$, after a fixed polynomial damping in $t$, to bound the right half of the circle $|s-1|=\rho$. The completed elliptic-curve functional equation reflects the left half to the right half. Its conductor factor has modulus at most $N_E^{2\rho}\ll_d1$ since $N_E\ll_d D^2$, and the gamma quotient is uniformly bounded on this circle. Cauchy's formula costs only $\rho^{-1}$, absorbed into $D^\epsilon$. Hence
$$
                 |L'(E,1)|+|L(E,1)|\ll_{d,\epsilon}(2D)^{1/3+\epsilon}. \tag{6}
$$
The period bound is $\Omega_E^{-1}\ll_d(2D)^{1/2}$. Finally $C(E)\ll_{d,\epsilon}(2D)^\epsilon$, since only the fixed places and prime divisors of $\delta$ occur and each local component number is at most four. This proves (1). The Blomer–Harcos derivative bound in R1712 already gives the independent weaker exponent $7/8+\epsilon$ by the same argument.

Use precisely the $E_F,E_A,\beta_F,P_A$ of R1712. Its degree-two Northcott bound gives $\operatorname{Reg}E\ge c_d>0$ in rank one. If $\Sha(E_F)[p]\ne0$ at a sufficiently large original prime, its perfect alternating pairing forces $p^2\mid\#\Sha(E_F)_{\Sigma'}$. Thus for any $\epsilon>0$ and sufficiently large marked primes,
$$
 D_F\le p^{12/5-\epsilon},\quad \operatorname{ord}_{s=1}L(E_F,s)=1
 \quad\Longrightarrow\quad \Sha(E_F)[p]=0,\quad
 \beta_F=a\,\kappa_p(W_F)\text{ for a single }a\in\mathbf F_p^\times .
$$
The common local identities (1712.7) follow with that same scalar. In analytic rank zero the rank-zero CM BSD formula and the value bound just proved likewise give $\#\Sha(E_F)\ll_\epsilon D_F^{5/6+\epsilon}$, excluding this case in the same window since that rank-zero case puts $\beta_F$ in $\Sha(E_F)[p]$ (rational torsion has order prime to $p$). On $E_A$, the nontorsion point of R1709 rules out rank zero. In rank one it is a generator up to sign and has height $\tfrac12r^2\widehat h(G_d)+O_d(1)$. Equation (1) therefore gives
$$
              D_A\le r^{12/5-\epsilon}
                   \quad\Longrightarrow\quad \operatorname{ord}_{s=1}L(E_A,s)\ge2 .
$$
These are conclusions about the two marked curves and their original primes. Rank at least two and arbitrarily large twisting discriminants remain possible in the arguments above.

[Fixed-type twist nonvanishing: Friedberg–Hoffstein, Annals 142, Theorem B(i)](https://annals.math.princeton.edu/1995/142-2/p04). The single-form local-prescription statement is also given explicitly in [Anandavardhanan–Prasad, Theorem 10.6](https://www.math.iitb.ac.in/~dprasad/comp2013.pdf#page=29). [The ring class trace and exact height identity, Cai–Chen–Liu, Theorem 2.14, p. 3730](https://archive.ymsc.tsinghua.edu.cn/pacm_download/632/12220-Heegner_points_on_modular_curves.pdf#page=10). [Matar–Nekovář, (0.3), (0.11)](https://webusers.imj-prg.fr/~jan.nekovar/pu/anticycl_v2.pdf). [Edixhoven, Theorem 3](https://pub.math.leidenuniv.nl/~edixhovensj/public_html_rennes/publications/texel.ps.gz); the needed good and I$_0^*$ cases for primes greater than 163 are also explicit in [his thesis, §4.6, pp. 60–61](https://pub.math.leidenuniv.nl/~edixhovensj/publications/1989/phd-thesis.pdf#page=62). [Nelson, Theorem 1.1 and §4.1](https://arxiv.org/pdf/1911.06310). Rank-zero CM BSD and its original scope are in [R1707](R1707-original-CM-central-value-squarefree-twist-lower-bound-and-Prym-saturation-window.md). The original regulator and common-scalar arguments are in [R1712](R1712-original-CM-rank-one-regulator-and-one-global-Kummer-scalar.md), and the primitive point is in [R1709](R1709-original-reverse-Mobius-point-integral-primitivity-for-all-prime-indices.md). The full split normalization needed here has been included above.


## Relation to the original conditional page

The original R1712 formulas for the *entire* rank-one $\Sha$ remain conditional on its explicit (BSD1). This supplement proves a different unconditional estimate: it bounds $\Sha_{\Sigma'}$ with one fixed denominator, sufficient for the original marked primes once they are larger than the fixed excluded set. It therefore supplies the stated $12/5$ windows and the same scalar in (1712.6–7), without turning the earlier full-BSD assertion into a theorem. Higher rank and twisting discriminants beyond those windows remain in the original open problem.

The full genus construction is preserved in [the fixed-level genus-Heegner source](../notes/2026-12-08-fixed-level-genus-heegner-points-on-the-two-original-quadratic-twists.md). The direct Eisenstein application of Nelson in (5)–(6) replaces the source's more indirect fixed-angular argument.
