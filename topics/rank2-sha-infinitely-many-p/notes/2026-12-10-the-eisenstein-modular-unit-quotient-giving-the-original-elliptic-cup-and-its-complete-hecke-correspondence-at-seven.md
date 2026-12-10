# The Eisenstein modular-unit quotient giving the original elliptic cup and its complete Hecke correspondence at seven

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and $p>7$ be a good ordinary split nonanomalous study prime. Put $\mathfrak p=(\pi)$, $\pi\bar\pi=p$, $T=T_{\mathfrak p}E$, $W=T^{-1}$ and $\bar T=W(1)$. Write $\psi$ for the character on $T$ and $v_0=\pi/\bar\pi$. Use arithmetic Frobenius. An ideal prime to the conductor acts on prime-to-ideal torsion by its CM Hecke character. In particular the ideal $(d)$ of a positive rational integer prime to $90p$ acts by $[\chi_K(d)d]$, since the CM form of $E/\mathbf Q$ has trivial nebentype.

Use [the original marked elliptic cup and its two CM sections](2026-12-10-the-original-marked-elliptic-cup-as-a-difference-of-two-cm-specializations-of-katos-siegel-unit-class.md), including its smoothing exclusions and opposite-regulator unit hypothesis whenever asserting primitivity. Set $m=p^n$, $N=90m$, $L_n=K(E[m])$, $M_n=L_nK(E[90])$, and $D_A=A+R_n+\bar R_n$ for the actual $648$ marks $\mathcal A_n$ on $E[90]$. Use the compatible basis $w_n$ of $W(-1)/m$. Evaluations are over the $S$-integers, initially with the additional smoothing primes inverted as in that source. Descent of the cup is over $K$.

## The Hecke quotient of one modular unit

On $Y_1(N)$ take $g_d(E',P)=\theta_s^{E'}([d]P)$ for $s=91$, $(d,N)=1$, and write $g=g_1$. Let $\mathcal U_n$ be the $\mathbf Z_p$-span of these modular units written additively. The scalar diamond $D_d$ sends $P$ to $[d]P$ and acts by pullback. Define
$$
 \Theta_n(d)=\chi_K(d)d^3\bmod p^n,\qquad
 \mathcal B_n=\mathcal U_n\otimes_{\mathbf Z_p[(\mathbf Z/N)^\times],\,\Theta_n}
                                         \mathbf Z/p^n .
$$
This diamond character is even. For $f\in\mathcal U_n$ set
$$
 {\cal E}_n(f)=\frac1{648}\sum_A{\rm Cor}_{M_n/K}
                 \big({\rm Kum}_m(f(E,D_A))\otimes w_n\big).
$$
Its values lie in $H^1(G_{K,S},W/m)$ since the evaluated points have primitive composite conductor and give products of Robert units. For $g$ the value is $b_p\eta_{K,n}$ for a single $p$-adic unit $b_p$ under the opposite-regulator hypothesis.

For $d$ take a positive representative coprime to all necessary conductors. The arithmetic Artin symbol $\sigma$ of $(d)$ on $M_n$ takes $D_A$ to $[\chi_K(d)d]D_A$. The overall sign preserves the modular point up to isomorphism. Thus on each term the diamond is Galois conjugation. As the units are defined over $\mathbf Q$,
$$
 {\rm Cor}\big(\sigma u\otimes w_n\big)
              ={\rm Cor}\big(u\otimes\sigma^{-1}w_n\big)
              =\chi_K(d)d^3\,{\rm Cor}(u\otimes w_n)
$$
by $\psi(\sigma)=\chi_K(d)d$ and $\chi_{\rm cyc}(\sigma)=d^2$. Hence the map descends to $\mathcal B_n$, a cyclic $\mathbf Z/m$ module. Its image contains a generator of the free rank-one $\mathbf Z/m$ module $H^1(G_{K,S},W/m)$. Therefore
$$
           \mathcal B_n\xrightarrow[\ {\cal E}_n\ ]{\ \simeq\ }
                 H^1(G_{K,S},W/m),\qquad
 [g]\longmapsto b_p\eta_{K,n},\qquad
 [g]\longmapsto b_p[v_0]\cup\eta_{K,n}\ \text{after cup with }[v_0]. \tag{1}
$$
The source has order $p^n$, and its generators correspond under coefficient reduction by the original norm relations.

For a prime $\ell\nmid Ns$, use the geometric Hecke operator pulling back along quotient by $H$ and tracing over the $\ell+1$ cyclic subgroups $H\subset E'[\ell]$. On units the trace is multiplicative. Write $\phi_H:E'\to E'/H$. The isogeny norm law gives
$$
 \prod_H\theta_s^{E'/H}(\phi_HP)
   =\prod_H\prod_{D\in H}\theta_s^{E'}(P+D)
   =\theta_s^{E'}(P)^\ell\theta_s^{E'}([\ell]P).
$$
Every nonzero point of $E'[\ell]$ occurs once and $O$ occurs $\ell+1$ times. The same equality at $[d]P$ proves it on all of $\mathcal U_n$. Thus the integral Hecke action on the source of (1) is
$$
                         T_\ell=\ell+\Theta_n(\ell)                    \tag{2}
$$
for every such $\ell$. The full two-section Kato evaluation involves a simultaneous correspondence on both entries. We compute that action at seven below. [Kato, Proposition 1.3(4)](https://smf.emath.fr/system/files/filepdf/AST_2004__295__117_2.pdf#page=7).

For a simultaneous scalar diamond $D_d$ multiplying both marks, the same Galois element differs by the global sign $\chi_K(d)$, again an isomorphism of marked elliptic curves. The eigenvalue $\Theta_n(d)$ therefore holds on the fully corestricted functional for every modular class defined over the original base.

## The actual simultaneous correspondence at seven

For this computation change smoothing to $s'=181$, coprime to $7$, omitting the fixed study prime $181$. Both $s$ and $s'$ are one modulo $90$. Write $u_{n,d}=\prod_A\theta_d(D_A)$ for $d=s,s'$. The symmetrical smoothing identity
$$
  \theta_s(Z)^{s'^2}/\theta_s([s']Z)
       =\theta_{s'}(Z)^{s^2}/\theta_{s'}([s]Z)
$$
gives $(s'^2-s'^3){\cal E}_{n,s}(g_s)=(s^2-s^3){\cal E}_{n,s'}(g_{s'})$ after the indicated norm and twist. This is Kato's smoothing identity with the actions evaluated by the diamond calculation above. Its two factors are units at the remaining study primes. The primitive-axis exponent for $s'$ is $h=s'^2-1$. It is a unit under the stated exclusions, since its prime factors are $2,3,5,7,13$ and the original smoothing already excludes $13$. Thus changing smoothing preserves (1) up to the indicated explicit unit, including after cup with $v_0$.

For each cyclic $H\subset E[7]$ put $E_H=E/H$ and normalize its differential by $\phi_H^*\omega_H=\omega_E$. In the additive coordinate let $c_H$ be the leading coefficient of $\theta_{s'}^{E_H}(z)=c_H z^h+\cdots$. Denote by $F$ the permutation $H\mapsto\pi H$. Multiplication by $\bar\pi$ gives $F^{-1}$ on the subgroups because multiplication by $p$ fixes them. The isogeny $E_H\to E_{F^i H}$ induced by $[\pi^i]$ has derivative $\pi^i$ and kernel $\phi_H(E[\pi^i])$. The norm law and leading terms at the origin yield
$$
 \prod_{0\ne D\in\phi_H(E[\pi^i])}\theta_{s'}^{E_H}(D)
                    =\pi^{ih}c_{F^iH}/c_H .
$$
Divide the formula at $i=n$ by that at $i=n-1$ to get the product over primitive points. Do the same for $\bar\pi$ and use that negation permutes primitive points. The ratio of the two primitive products is
$$
     v_0^h\frac{c_{F^nH}c_{F^{1-n}H}}{c_{F^{n-1}H}c_{F^{-n}H}}.       \tag{3}
$$
The order of $(\mathcal O_K/7)^\times$ modulo rational scalars is six, since $7$ splits. The image of $\mu_6$ has order three, since its rational scalar elements are $\{\pm1\}$. Hence $F^2$ takes every $H$ to $uH$ for some $u\in\mu_6$. The induced isomorphism of quotients has derivative $u$, and $u^h=1$. Consequently $c_{uH}=c_H$. Both numerator factors in (3) cancel with the denominator. The ratio is exactly $v_0^h$ for each of the eight kernels, including kernels not preserved by $\pi$.

Let $z=\{g_{s',1},g_{s',2}\}$ be the original Kato symbol of the two universal marks on $Y(m,N)$ with this smoothing. Denote the original difference of evaluations on $P^\pm_{A,t}$, summed and corestricted with $w_n$ as in (1), by $\mathcal L_n$. For $T_7 z$ the two entries are evaluated after **the same** $\phi_H$. For each $H$ the second entry at $D_A$ is independent of $t$ and the two signs. The ratio of first entries over $t$ is (3), independent of $H$ and $A$. Thus bilinearity followed by the seven-isogeny norm on the second entry gives
$$
  \sum_{A,t,H}\big((\phi_HP^+_{A,t})^*-(\phi_HP^-_{A,t})^*\big)z
     =\{v_0^h,u_{n,s'}^{\,7}\sigma_{(7)}u_{n,s'}\}.                 \tag{4}
$$
This calculation may first be made after adjoining $E[7]$. Over $K$ its Galois group is contained in $(\mathcal O_K/7)^\times$, of order $36$. Thus restriction is injective at $p>7$ and the symmetric sum descends. The étale correspondence is pullback along quotient followed by trace over the choices of $H$, with no division by $7$. The Tate twist uses the inverse action on $w_n$ in corestriction. Since $\chi_K(7)=1$, (4) yields
$$
     {\cal L}_n(T_7z)=350\,{\cal L}_n(z),\qquad
     {\cal L}_n\big((T_7-14)z/336\big)={\cal L}_n(z).               \tag{5}
$$
In particular the actual $\bar T/m$ cup can be calculated using a representative mapping to zero in every integral quotient where $T_7=14$. Equation (5) is asserted on the indicated symbol, while (2) holds on every element of its one-unit module.

The inversions of $s'$ and $7$ in proving (4) cause no loss after descending to $K$ for all sufficiently large study primes. In the localization sequence the additional kernel comes from $H^0(k_v,\bar T/m(-1))=H^0(k_v,W/m)$ at the finitely many added places. A Frobenius eigenvalue there has complex absolute value different from one. Its difference from one is a fixed nonzero algebraic integer (or quotient with fixed denominator for the inverse character), thus a unit at all but finitely many study primes. At primes retained without this additional unit check the equalities hold in the common enlarged integer base. No injectivity assertion at these added places over $M_n$ is needed.

## The matching critical Eisenstein series

Let $\Lambda=\mathbf Z_p[[1+p\mathbf Z_p]]$, and write $\omega$ for the Teichmüller character and $\langle x\rangle=x/\omega(x)$. Define the even Dirichlet group-ring character
$$
     \Theta_\Lambda=\chi_K\,\omega(\chi_{\rm cyc})^3
                                    [\langle\chi_{\rm cyc}\rangle]^3.
$$
Use the value zero on indices divisible by $3p$. The normalized series with coefficient at $n$ equal to $\sum_{b\mid n}\Theta_\Lambda(b)n/b$ and constant zero specializes at every finite character to the classical weight-two Eisenstein series $E_{2,\Theta,1}$. Here the first character has exact conductor $3p^j$, with $j=1$ on the trivial principal-unit character and $p^j$ the conductor of that character otherwise. Its tame component $\omega^3$ is nontrivial for $p>7$, and cubing preserves the conductor of a wild character. These forms occur at the indicated levels. The order of the two Dirichlet characters matters: their $U_p$ eigenvalue here is $p$. Away from $3p$ the eigenvalue is $\ell+\Theta_\Lambda(\ell)$. The central diamond acts by $\Theta_\Lambda$. Under $[u]\mapsto u\bmod p^n$ these are precisely the integral operators on (1).

Under $[u]\mapsto u$ the entire series is
$$
            \vartheta(1-p^2V_p) E_{3,1,\chi_K},\qquad
            \vartheta=q\,d/dq .                                       \tag{6}
$$
Indeed the positive coefficients of $E_{3,1,\chi_K}$ are $\sum_{b\mid n}\chi_K(b)b^2$, and $\chi_K(p)=1$. Omitting the $b$ divisible by $p$ gives the inside series up to its constant, annihilated by $\vartheta$. At all finite levels the abstract Eisenstein coefficient lattice has semisimplification $\mathbf Z_p(1)\oplus\Theta$ over its coefficient ring. On restriction to $K$ and twisting by $\psi^{-1}$ the first character is $\bar\psi$, the original degree-two target. In (1) the base Kummer factor of the elliptic unit contributes one of the two Tate twists before tensoring with $W(-1)$.

This also separates (1) from [the odd critical CM carrier](2026-12-10-the-odd-critical-cm-carrier-of-the-marked-elliptic-cup-and-its-integral-eisenstein-specialization.md). At $7$ the latter has residual Hecke eigenvalue $14$ and residual scalar diamond $7$. A determinant twist with value $t$ at $7$ that matches the full central diamond must satisfy $7t^2=7^3$ in the residue field. Hence $t=\pm7$, and its Hecke eigenvalue is $\pm98$. The differences from $350$ are $252$ and $448$, both units at every $p>7$. The separated modular-unit factor (1) therefore has a different residual Hecke character even after matching the center by such a twist. This comparison identifies the true boundary constituent of the evaluation. The possible annihilator of $[v_0]\cup\eta_{K,n}$ inside its source (1) still has to be determined.
