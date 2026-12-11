# R2110 — The exact original primary length in the moving eigencharacter on one fixed curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-original-primary-length-in-the-moving-eigencharacter-on-one-fixed-curve.md)。以下保留全部证明正文。

# The exact original primary length in the moving eigencharacter on one fixed curve

Let $K=\mathbf Q(\sqrt{-3})$, $E=E_{225}$ and $C=E_{1/225}\simeq E_{50625}$. Use the orientation of [the common division-field classes](../notes/2026-12-11-the-same-global-classes-on-one-fixed-elliptic-curve-in-all-angular-division-fields.md): at any sufficiently large split or inert $p$, set $\vartheta=\Psi(E_1)/\Psi^c(E_1)$, $L_m=K(\vartheta\bmod p^m)$ and $G_m=\Delta\times\Gamma_m$, with $|\Gamma_m|=p^{m-1}$. Put $\mathcal O=\mathbf Z_p$ in the split case and $\mathcal O=\mathcal O_{K_p}$ in the inert case. Write $T_0=T(\Psi(C))$ and $T_c=T(\Psi^c(E))$, so $T_0=T_c\vartheta$. A generator $\gamma$ of the principal unit group has value $a=\vartheta(\gamma)$ with $v_p(a-1)=1$. Write $\omega$ for the arithmetic Teichmüller character on $\Delta$ and $e_\omega$ for its integral projector. Use the $T_0$ CM summand after the stated unramified scalar extension. Put
$$
 Z_m=\big(e_\omega\Sha(C/L_m)[p^\infty]_{T_0}\big)^{\gamma=a},\qquad
 b_m=\begin{cases}m&p\ {\rm split},\\\lfloor m/2\rfloor&p\ {\rm inert}.\end{cases}
$$
In fact $p^m Z_m=0$, since $\gamma^{p^{m-1}}=1$ and $v_p(a^{p^{m-1}}-1)=m$.

At the original curve let $B_m$ be its local finite line at the rational prime $p$ in $H^1(\mathbf Q_p,E[p^m])\otimes\mathcal O$. It is free of rank one over $\mathcal O/p^m$. Define the original local index
$$
 d_m=\operatorname{length}_{\mathcal O}
   \left(B_m/\operatorname{loc}_p(\operatorname{Sel}_{p^m}(E/\mathbf Q)
                                    \otimes_{\mathbf Z_p}\mathcal O)\right).
$$
Then for **every** $m\ge1$,
$$
 \boxed{\quad
 \operatorname{length}_{\mathcal O} Z_m
    =2m+\operatorname{length}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^m]
                       -2\max(b_m-d_m,0).
       \quad}                                                        \tag{1}
$$
No choice of a different auxiliary point or newform at successive depths enters on the left: these are subgroups of the usual Tate–Shafarevich groups of the same rational elliptic curve over its actual angular division fields. At split $p$ the correction to the original primary length is exactly $2d_m$. At inert $p$ it is $2\lceil m/2\rceil+2d_m$ once $\lfloor m/2\rfloor\ge d_m$. The nondecreasing sequence $d_m$ is bounded and hence eventually constant. In particular the limits of $\operatorname{length} Z_m/m$ are exactly the original divisible corank at split primes and that corank plus one at inert primes. Thus bounded length in a split tower, or bounded length after subtracting $2\lceil m/2\rceil$ in an inert tower, suffices and is necessary for usual finiteness at that prime. The equality computes the entire indicated eigenspace, including the classes that do not have a strict representative.

## The cohomology and the direction of the eigencharacter

Write $R=\mathcal O[[X-1]]$, $\Omega_m=X^{p^{m-1}}-1$, $A_m=R/(\Omega_m)$, and $\Phi=X-a$. The finite coefficient module $A_m$ is free over $\mathcal O$ and $\Phi$ acts injectively on it, since $a$ is not a root of unity. It has quotient $A_m/\Phi=\mathcal O/p^m$. Write $\ell(g)=\log\langle\vartheta(g)\rangle/\log a$. Take the two-dimensional representation over $R$
$$
 \mathbb T=\operatorname{Ind}_{K}^{\mathbf Q}
     \left(T_0\,\omega(\vartheta)^{-1}X^{-\ell}\right).
$$
Global Shapiro at $\Omega_m$ gives the $\omega$-component on $C/L_m$: one first twists by the inverse tame character, using that the tame degree is prime to $p$, and then uses the regular representation of $\Gamma_m$. In this formula $X$ acts on arithmetic field classes as $\gamma$. Indeed a class with $\gamma$-character $\chi$ descends on untwisting by $\chi^{-1}$, exactly the specialization $X=\chi(\gamma)$ of the displayed representation. Integrally the same identity follows by indexing the regular-representation basis by $G_K/G_{K(\langle\vartheta\rangle\bmod p^m)}$ with Galois acting by the inverse translation on the coefficient factor. At $X=a$ the representation is the original $T_pE\otimes\mathcal O$, by $T_0\vartheta^{-1}=T_c$. These two specializations commute, giving the original torsion modulo $p^m$.

The determinant of $\mathbb T$ is cyclotomic with **trivial Galois action on the coefficient ring**. On $G_K$ the two variable characters cancel, and on complex conjugation the determinant is $-1$. Thus wedge and cup provide linear self-duality before specializing. At finite group level the form $(u,v)\mapsto [1](uv)$, taking the coefficient of the identity in the product in $A_m$, is a perfect $\mathcal O$-bilinear trace form. Its use with the determinant pairing makes action by $X$ on compact degree two the transpose of $X$ on the divisible Selmer groups in the same arithmetic convention. In the usual convention of contragredient group actions the first inversion is compensated by conjugation between the two induced CM summands. Consequently quotient by $\Phi$ on the compact torsion is dual to the condition $\gamma=a$ on the physical Sha in $Z_m$; using $\gamma^{-1}$ on just one side would change the eigencharacter. The equalities of lengths are unchanged by taking the Pontryagin dual. At inert $p$ the trace dual of $\mathcal O$ is a unit lattice.

At every prime away from $p$ use the finite unramified complex on inertia invariants. The old inertia image has order prime to $p$, and the principal-character twist is unramified there, so inertia invariants are direct summands and the two-term Frobenius complex commutes with all coefficient changes here. At a good prime this is the usual finite complex. At the old primes it gives the finite condition on the potentially good CM module, with its prime-to-$p$ component corrections. At complex or real places no odd-primary correction is needed. At $p$ the residual module is $E[p]\otimes\mathcal O/p$, and its invariants and dual invariants vanish, by nonanomaly at split $p$ and niveau-two inertia at inert $p$. Global invariants and dual invariants vanish as well. All local $H^0$ elsewhere are retained in the unramified complexes. These facts give the actual Selmer structures and the vanishing of global degree three for the self-dual complexes below.

## The finite local lattice before taking the eigencharacter

The local cohomology $H^1(\mathbf Q_p,\mathbb T)$ is free of rank two over $R$, with a perfect symmetric form from cup product and wedge. The local perfect complex is concentrated in this degree by residual $H^0=H^2=0$. As in [the construction of the two local lines](../notes/2026-12-11-one-residual-selmer-space-in-entire-families-of-finite-tate-shafarevich-groups-of-analytic-ranks-zero-and-one.md), the old residual finite line and its complementary isotropic line lift to a hyperbolic basis over $R$. Denote the summands by $\mathcal B,\mathcal B'$, respectively. In this basis the isotropy equation of a vector is $2xy=0$ up to a unit. On specializing over a coefficient DVR every saturated isotropic line is exactly one of these two and its residue determines the choice. Write $B_m,B'_m$ for their images at $(\Phi,p^m)$, where $B_m$ is the original finite line. Finite primitive characters of conductor $p^{i+1}$ select $\mathcal B'$ for every $i$ in the split case. For inert $p$ they select $\mathcal B$ at $i$ even and $\mathcal B'$ at $i$ odd, by the character, sign and local parity comparison in the same source. Their coefficient Mordell–Weil ranks are zero on the $\mathcal B$ factors and one on the $\mathcal B'$ factors.

Put $D_0(X)=X-1$ and $D_i(X)=\Phi_{p^i}(X)$ for $i>0$. Factor $\Omega_m=P_m Q_m$, with $P_m$ the product of the $D_i$ for $0\le i<m$ selecting $\mathcal B$, and $Q_m$ the product for those selecting $\mathcal B'$. Empty products mean one. The valuations are $v_p(Q_m(a))=b_m$, $v_p(P_m(a))=m-b_m$. Here every factor costs one, including $D_0$, by $v_p(a-1)=1$ and the principal-unit lifting formula.

Over the finite algebra $A_m$, the physical integral finite local lattice in $A_m\mathcal B\oplus A_m\mathcal B'$ is precisely
$$
             Q_m A_m\,\mathcal B\ \oplus\ P_m A_m\,\mathcal B'.       \tag{2}
$$
Indeed over the fraction field of $\mathcal O$ one may split the factors of $\Omega_m$ and use the line just identified at every character. The physical integral finite lattice is the saturated intersection of that rational subspace with the integral local cohomology. This is the Kummer lattice from the actual abelian variety, since the quotient by the compact finite condition is torsion-free; equivalently use the local Kummer sequence, whose quotient embeds into the Tate module of local $H^1$ of the abelian variety. A polynomial vanishing at all the roots of a monic factor of $\Omega_m$ is divisible by that factor integrally, by monic division. This proves (2), including the gluing of the character fields at $p$.

On the two ideals in (2), on $A_m$, and on the quotient of the ambient local module by (2), $\Phi$ acts injectively. Each is torsion-free over $\mathcal O$ and after inverting $p$ the eigenvalues of $X$ are roots of unity. For example $Q_m A_m\simeq R/(P_m)$ as an $A_m$-module. Taking the cone of $\Phi$ on (2) and its inclusion therefore gives, in $H^1(\mathbf Q_p,E[p^m])\otimes\mathcal O$, exactly the submodule
$$
                    V_m=p^{b_m}B_m\ \oplus\ p^{m-b_m}B'_m.          \tag{3}
$$
Its length is $m$ and it equals its orthogonal complement. In particular this operation retains both integral signed exponents when $p$ is inert; replacing (2) by independent character projections before reduction would lose them.

## The integral Euler characteristic and the original local index

Let $\mathscr C_m$ be the global integral Selmer complex at $A_m$: take the finite local complex given by (2) in degree one at $p$, the unramified complexes just specified elsewhere, and the usual global localization triangle. As a complex over $\mathcal O$ this is the true Kummer Selmer complex in the physical component of the Weil restriction. Under integral Poitou–Tate duality,
$$
 X_m=H^2(\mathscr C_m)
$$
is the compact dual of the corresponding divisible-coefficient usual Selmer group. Its $\mathcal O$-torsion $D_m^{\rm Sha}$ is the dual of the physical finite primary, and its torsion-free quotient $J_m$ is the dual Mordell–Weil lattice. Finiteness in this assertion holds at all $m$ on this actual component: each rational character factor has exact analytic and algebraic rank zero or one, with finite primary, by the maximal-tame theorem and its geometric rank comparison. The full Tate-module comparison through Weil restriction is in the common division-field source. No integral wild splitting is used. The degree-three cohomology of $\mathscr C_m$ vanishes by dual global degree zero.

Consider the cone of $\Phi:\mathscr C_m\to\mathscr C_m$. The global cochain comparison follows from the short exact sequence of representations for the injective map $\Phi$ on $\mathbb T\otimes_R A_m$; this is also the two-term free resolution of $A_m/\Phi$. In the local complexes the injections and identifications in (2)–(3) apply, and away from $p$ the Frobenius resolutions commute with this same cone. In particular the computation never requires either of the two ideals in (2) to be projective over $A_m$. The resulting cone is the global Selmer complex for the original module $E[p^m]\otimes\mathcal O$ with the local condition $V_m$ at $p$ and all original finite conditions elsewhere. Its degree two is $X_m/\Phi X_m$ by the vanishing of degree three. The module $V_m$ is self-dual, so finite Poitou–Tate duality identifies the length of this group with the length of the actual finite Selmer group $S_m(V_m)$ using that condition. This argument with cones retains local invariants at primes of good reduction with residual eigenvalue one.

On $J_m$ the characteristic polynomial of $X$ is $Q_m$. To see this, at each finite character the physical coefficient rank is zero or one as above, and it is one exactly on the factors defining $Q_m$. The transpose convention for the action gives the same polynomial; each $D_i$ has an inversion-invariant set of roots. In particular $\Phi$ is injective on $J_m$ and
$$
                    \operatorname{length}_{\mathcal O}J_m/\Phi J_m=b_m .
$$
These facts hold on the actual dual point lattice even when its integral cyclic-character summands glue. The exact sequence $0\to D_m^{\rm Sha}\to X_m\to J_m\to0$ therefore stays left exact upon taking the indicated cokernels. Dualizing the finite torsion as specified above gives
$$
            \operatorname{length}Z_m
                 =\operatorname{length}S_m(V_m)-b_m.                 \tag{4}
$$

It remains to compute the right side using original groups. On $H^1(\mathbf Q_p,E[p^m])\otimes\mathcal O=B_m\oplus B'_m$ use hyperbolic coordinates in that order. Write $S_m^{\rm rel}$ for the usual original global finite-coefficient conditions with no condition at $p$, and $S_m^{\rm str}$ for its strict kernel at $p$. The image $A$ of $S_m^{\rm rel}$ in this plane is exactly $A^\perp$ by finite Poitou–Tate duality with the same self-dual local conditions away from $p$. It has length $m$. In fact for some $0\le d\le m$ it is
$$
                     A=p^d B_m\oplus p^{m-d}B'_m .                   \tag{5}
$$
If every first coordinate is zero, length forces (5) with $d=m$. Otherwise choose an element $(x,y)$ with smallest first-coordinate valuation $d$. Its self-pairing gives $xy=0\bmod p^m$, hence $p^{m-d}\mid y$. All other first coordinates belong to $p^d\mathcal O/p^m$. Orthogonality to $(x,y)$ now shows that every second coordinate lies in $p^{m-d}\mathcal O/p^m$. This is an inclusion between two groups of length $m$, proving equality. Projection to the original condition $B_m$ means taking $A\cap B_m$, so $d=d_m$ is exactly the local index in the statement.

For any submodule $V$ in the local plane one has $\operatorname{length}S_m(V)=\operatorname{length}S_m^{\rm str}+\operatorname{length}(A\cap V)$. Equations (3) and (5) give
$$
\begin{aligned}
 \operatorname{length}(A\cap V_m)
    &=m-\max(d_m,b_m)+\min(d_m,b_m),\\
 \operatorname{length}(A\cap B_m)&=m-d_m .
\end{aligned}
$$
Subtracting in (4) yields
$$
          \operatorname{length}Z_m
             =\operatorname{length}S_m(B_m)-2(b_m-d_m)_+ .
$$
The ordinary global Kummer sequence at the original curve includes its two independent rational Mordell–Weil generators and no rational $p$-torsion. It gives $\operatorname{length}S_m(B_m)=2m+\operatorname{length}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^m]$, as required.

Reduction of the original usual conditions from level $m+1$ to level $m$ sends the localized Selmer image into the old image at $m$. In the free integral finite line this implies $d_m\le d_{m+1}$. The nonzero logarithm of any original nontorsion rational point bounds these indices: in a primitive basis of the compact local finite line let the Kummer image of the point have valuation $c<\infty$; then $d_m\le c$ for all $m$. Thus $d_m$ stabilizes. Compatibility of the local construction when raising the field level is also explicit: the extra factor $D_m$ reduces to $p$ in $A_m$, so in (2) precisely one coordinate of the lattice from the next level acquires this factor under the group-ring quotient. Reduction at $X=a$ gives the matching valuation one. Both constructions keep the original choice of points, angular character and central Tate line.

There is also a test by a **single adjacent increment**, without waiting for stabilization. Write $s=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ and extend the notation by $b_0=0$ and $\operatorname{length}Z_0=0$ for this formula. Then
$$
 s\ \le\ \operatorname{length} Z_{m+1}-\operatorname{length} Z_m
                   -2\big(1-b_{m+1}+b_m\big)\qquad(m\ge0).          \tag{6}
$$
Indeed the difference of the original two finite-primary lengths is at least $s$ at every step, and $(b_{m+1}-d_{m+1})_+-(b_m-d_m)_+\le b_{m+1}-b_m$. For $m=0$ the same conclusion follows directly from (1) at $m=1$. Equality holds in (6) for all sufficiently large $m$ at each fixed $p$, since the original reduced finite primary is finite and $d_m$ is eventually constant. In particular an excess increment smaller than two forces $s=0$ by parity. The original global corank at a given prime can therefore be read without a rational normalization of a characteristic series or any chosen Mordell–Weil generator on the varying newforms. Producing these small excess increments for infinitely many study primes is still open.
