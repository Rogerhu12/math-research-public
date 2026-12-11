# R2060 — The complete Cartier return and Hecke–Faber moments of the original supersingular tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-complete-cartier-return-and-hecke-faber-moments-of-the-original-supersingular-tangent.md)。以下保留全部证明正文。

# The complete Cartier return and Hecke–Faber moments of the original supersingular tangent

Use the harmonic theta forms $F_s$, the bracket form $\mathscr C_p$, the fixed CM mark $P_0$ and the coordinate $\sigma=270\tau-1/2$ of [the single cusp coefficient](../notes/2026-12-11-a-single-cusp-coefficient-on-a-fixed-elliptic-modular-curve-returning-the-original-supersingular-tangent.md). Here $p$ is a sufficiently large inert prime, $q=e^{2\pi i\sigma}$, $q_6=e^{2\pi i\sigma/6}$, $\theta=q\,d/dq$ and $\theta_6=q_6\,d/dq_6$. Put $s=\eta(\sigma)^4$. On the fixed curve $X_\eta$ its affine functions are
$$
 X=E_4/s^2,\qquad Y=E_6/s^3,\qquad X^3=Y^2+1728=j.
$$
The cusp is $O$, and the image of $P_0$ is $(0,Y_0)$ with $Y_0^2=-1728$. All fixed level data and numbers below are taken over one number field, with finitely many primes excluded. A Fourier operator $U_p$ in the parameter indicated extracts the coefficients at multiples of $p$ and acts linearly on the residue coefficient field. Thus on a logarithmic derivative it also records the arithmetic Frobenius of the constants of the function.

We give a choice of the original fixed weight $t$ such that the **whole** unweighted $U_p$ of the weighted trace equals the original marked coefficient times a fixed, explicit differential. The full tame Hecke system of that logarithmic residue has an integral Faber polynomial formula. One can also transfer the divided Fermat operator off the varying harmonic forms and onto the fixed functions $t$ at the old cusps.

## Selecting the original double pole equivariantly

Use a common fixed principal modular cover in the $\sigma$ variable, normal under $\mathrm{PSL}_2(\mathbf Z)$ and contained in $\Gamma_\eta$. Write $\gamma=ST$ for $\sigma\mapsto-1/(\sigma+1)$ and $\omega=(-1+\sqrt{-3})/2$. This element fixes the actual upper half-plane lift $\omega$ of $P_0$, including its specified point on the chosen cover. In the disk coordinate $w=(\sigma-\omega)/(\sigma-\bar\omega)$ one has $w(\gamma\sigma)=\bar\omega w(\sigma)$. For an expansion framed as $(1-w)^{-k}f(\sigma(w))$, the weight-$k$ slash by $\gamma$ acts on the coefficient of $w^n$ by $(1+\omega)^{-k}\bar\omega^n$. This follows by substituting $\sigma=(\omega-\bar\omega w)/(1-w)$ in the weight slash.

The two orientations of the [magnetic harmonic expansion](../notes/2026-12-11-a-weight-two-theta-series-and-the-original-tangent-on-its-fixed-zero-divisor.md) specify **all** powers of this disk coordinate. For $F_1$ and $F_{p+2}$ they are $n\equiv0\bmod6$, and the weights are $2\bmod6$. For $F_p$ they are $n\equiv1\bmod6$ and the weight is $0\bmod6$. Here $w=ct$ in the harmonic expansion's integration parameter; this parameter is distinct from the modular function used below. Each of the three slashes has eigenvalue $\bar\omega$. The Hasse lift $A=E_{p-1}(\sigma)$ is invariant, and the first Rankin–Cohen bracket used in the definition of $\mathscr C_p$ is equivariant. Hence $\widehat{\mathscr C}_p=\mathscr C_p((\sigma+1/2)/270)$ has the same eigenvalue $\bar\omega$ in characteristic zero.

Take the fixed double-pole selector $t_0$ constructed at $P_0$ by Riemann–Roch in the single coefficient formula. Its leading coefficient in the algebraic Néron parameter $v$ is one. Use
$$
      t=\frac13\sum_{a=0}^2\bar\omega^{-a}\,t_0\circ\gamma^a .
$$
Because $\gamma$ fixes $P_0$ with tangent $\bar\omega$, its pullback acts on the double principal term by $\bar\omega^{-2}=\bar\omega$. Consequently $t=v^{-2}+O(v^{-1})$ at the individual $P_0$, with no other interior pole. Its remaining poles lie at at most three fixed cusps. It has $\gamma$ eigenvalue $\bar\omega$. The unnormalized trace
$$
            T_p=\operatorname{Tr}_{\mathcal X/X_\eta}
                                 (t\,\widehat{\mathscr C}_p)
$$
has $\gamma$ eigenvalue $\omega$, since the subgroup defining $X_\eta$ is normal. The proof of the original cusp coefficient applies without change to these finitely many cusps upstairs, all above $O$. Let $J$ be a fixed bound on the cusp pole of $T_p$ in the Tate frame. The expression
$$
       \delta_p^*=[q_6^p]\,T_p\bmod p
       =\frac{270}{3(p-1)}s(P_0)^{-p} A'(0)G_p'(0)\bmod p          \tag{1}
$$
is therefore the original divided digit up to the explicit unit. In particular the infinite usual primary group forces $\delta_p^*=0$. The trace uses the complete original old sections.

## A polynomial in one variable and the full Cartier return

Put $W_p=T_p/s^{p+1}$. Its poles are bounded by $(p+1+J)O+P_\eta$. Both $\gamma$ and $T^4$ induce the same automorphism on $X_\eta$, since the character of $s$ on each is $\bar\omega$. They act by $X\mapsto\bar\omega X$ and $Y\mapsto Y$. As $p+1$ is divisible by six, $W_p$ has eigenvalue $\omega$. The invariant subfield is the fixed rational function field in $Y$, and $XW_p$ is invariant. The pole conditions imply
$$
                 W_p=\frac{Y+Y_0}{X}\,P_p(Y),\qquad
                      3\deg P_p\le p+J.                              \tag{2}
$$
Indeed $XW_p$ is regular at both points with $X=0$ and at all other finite points, so it is a polynomial in $Y$. At $(0,-Y_0)$ it vanishes, yielding its displayed factor. The pole of the right side at infinity is $1+3\deg P_p$ unless the polynomial is zero. The coefficients are integral at all the study places in question: $T_p$ is integral on the tame model, $s$ is a unit away from the cusp, and the expansions of the summands $(Y+Y_0)Y^k/X$ have distinct pole orders at $O$ and leading coefficient one. Successive coefficient subtraction at that cusp proves the assertion.

The nonvanishing holomorphic differential on the cubic in this Tate convention is
$$
             s\,d\log q=-3\,dX/Y.
$$
Both sides extend over the compact elliptic curve, and each starts with $6\,dq_6$. As $3X^2dX=2YdY$, (2) gives the characteristic-zero identity
$$
       (T_p/s^p)\,d\log q=-2P_p(Y)\frac{dY}{Y-Y_0}.                  \tag{3}
$$
When $p$ is large so that $\deg P_p<p$, Euclidean division of $P_p(Y)$ by $Y-Y_0$ and integration of the quotient are legal over the local integer ring. Thus (3) is the sum of $-2P_p(Y_0)d\log(Y-Y_0)$ and the differential of an integral polynomial in $Y$. The residue at $O$ or the original one-coefficient formula gives $P_p(Y_0)\equiv\delta_p^*$. More explicitly, $s^p=q_6^p(1+O(q_6^{6p}))\bmod p$; the polynomial exact differential has zero constant term and the constant coefficient of $-\theta_6\log(Y-Y_0)/3$ is one. The fixed cusp pole bound excludes corrections to $[q_6^p]T_p$ from higher terms in $s^p$.

For a Laurent unit $u$ with coefficients in a perfect residue field and $D=q_6\,d/dq_6$, one has $U_p(Du/u)=Du^{(p)}/u^{(p)}$, where the superscript raises its Fourier coefficients to the $p$th power. Indeed factor the unit part formally into factors $(1-c_n q_6^n)$, compare each geometric logarithmic derivative, and include the Laurent monomial separately. Also $U_p(Dv)=0$ for every integral Laurent series reduced modulo $p$. The coefficients of $Y$ are rational integers and $Y_0^p=-Y_0$ at an inert prime. Applying these identities to (3), and $U_p(s^p h)=s U_p(h)$ since the coefficients of $s$ are rational, gives
$$
 \boxed{\displaystyle
   U_p^{(q_6)}T_p=-\frac{\delta_p^*}{3}\,s\,\theta_6\log(Y+Y_0)
                                              \pmod p .}           \tag{4}
$$
The right-hand series starts with $\delta_p^*q_6$. In particular the native vanishing kills every coefficient of the original weighted trace at indices divisible by $p$, including both tame residues that occur. Conversely vanishing of this complete extraction forces the original digit to vanish.

## Level one and all the Hecke–Faber moments

The projection of $T_p$ to the $T^3$-odd part retains $[q_6^p]$. In fact $s^{p+1}$ is invariant under $T^3$, while $X\mapsto X$, $Y\mapsto-Y$. Write $P_p(Y)=P_e(Y^2)+Y P_o(Y^2)$ and set
$$
 B_p(j)=P_e(j-1728)+Y_0P_o(j-1728),\qquad B_p(0)=P_p(Y_0).
$$
The odd part of (2), including the factor $s^{p+1}$, becomes exactly
$$
 (T_p)_{\rm odd}=s^p\,H_p,\qquad H_p=(E_6/E_4)B_p(j),
                    \qquad \deg B_p\le(p+J)/6.                      \tag{5}
$$
For the degree bound use the $q_6$ leading order $p-6\deg B_p$ in (5). The ordinary Fourier parameter of $H_p$ is $q=q_6^6$. By the Ramanujan identity $\theta j=-j E_6/E_4$ the full level-one differential is
$$
       H_p\,d\log q=-B_p(0)d\log j-dV_p(j),\quad
       V_p(j)=\sum_{k=1}^{\deg B_p} [X^k]B_p(X)\,j^k/k.             \tag{6}
$$
The denominators introduced here are all units at $p$. Define integral monic Faber polynomials $\mathfrak f_n(X)$, with $\mathfrak f_0=1$, by formal expansion
$$
             -\frac{\theta j(q)}{j(q)-X}
                        =\sum_{n\ge0}\mathfrak f_n(X)q^n .
$$
Integrality follows by division after multiplying by $q$, since $qj(q)=1+744q+\cdots$. In particular their values at zero are exactly the coefficients of $E_6/E_4$. Formula (6) and coefficientwise Cartier give for every $a\ge1$ and $n\ge0$
$$
                      [q^{p^a n}]H_p
                         \equiv\delta_p^*\,\mathfrak f_n(0).          \tag{7}
$$
The coefficients on the right are rational, so logarithmic Cartier is stable under all further extractions.

More generally take any positive integer $L$ and let $\Phi_L(J,X)$ be the monic modular polynomial for cyclic subgroups of order $L$ (with $\Phi_1(J,X)=X-J$). Signs independent of $J$ have no effect. Write $\mathcal H_L$ for the corresponding unnormalized trace of pulled-back **differentials** on the cyclic Hecke correspondence. In particular on $q$-expansions for prime $L$ this is the usual weight-two Hecke operator. The logarithm transfers to the logarithm of the norm and the exact differential transfers to the differential of the trace. Thus, in characteristic zero,
$$
 \mathcal H_L(H_p\,d\log q)=
      -B_p(0)\,d\log\Phi_L(j,0)
      -d\!\!\sum_{C\ {\rm cyclic},\, |C|=L} V_p(j(E/C)).            \tag{8}
$$
The symmetric sum is an integral polynomial in $j$ at $p$. Indeed the power sums of the roots of the monic modular polynomial are integral polynomials in its coefficients by Newton's integral identities, and $V_p$ is $p$-integral. Thus (8) reduces at $p$ even when the cyclic correspondence has bad reduction there, without dividing by its degree. Equivalently one may first use any $L$ prime to $p$. Let $\lambda$ run over the roots in $J$ of $\Phi_L(J,0)$ with their multiplicities. Taking the coefficient at $p^a n$ of the modular function multiplying $d\log q$ in (8) gives
$$
   [q^{p^a n}]\mathcal H_L H_p
       \equiv\delta_p^*\sum_{\lambda}\mathfrak f_n(\lambda)
              \pmod p,\qquad a\ge1,\ n\ge0 .                        \tag{9}
$$
To see this, the negative logarithmic derivative of the norm expands as the sum of the Faber generating functions at its roots, with repeated roots counted. Its Fourier coefficients are rational integers because the norm is a polynomial over $\mathbf Z$ with leading coefficient a sign. The coefficientwise Cartier formula therefore fixes this logarithmic derivative. At $n=0$ the sum is the degree of the cyclic correspondence, so all multiplicities, including any elliptic stabilizer coincidence, remain present. The quantities in (7)–(9) read one common original digit; their Hecke transforms supply no independent proof that this scalar is nonzero.

## Moving the divided Fermat operator onto a fixed cusp selector

One may choose the selector above with an additional exactness normalization. Write $f=\widehat F_1$ and use the invariant differential $\alpha=f\,d\log q$ on the fine cover. This is a fixed holomorphic differential; its order at $P_0$ is six. Choose a fixed rational function $g_0$ with poles allowed only at a fixed cusp and prescribe its jets on the interior zero set of $\alpha$. At $P_0$ prescribe its first nonconstant term of order five with coefficient chosen so that $dg_0/\alpha$ has leading term $v^{-2}$. At any other interior zero of multiplicity $r$ prescribe vanishing to order at least $r+1$ for $g_0$. These are finitely many jet conditions and Riemann–Roch with a sufficiently large fixed cusp pole satisfies them over a fixed number field. The function $t_0=dg_0/\alpha$ has no other interior pole and has bounded poles at the cusps. Project it by the same cubic projector used above. Since $\gamma^*\alpha=\bar\omega\alpha$, there is a fixed function $g$ obtained by projecting $g_0$ to eigenvalue $\omega$ such that
$$
             t\,f\,d\log q=dg .
$$
All choices are integral away from finitely many fixed primes. In particular the trace $Z=\operatorname{Tr}_{\mathcal X/X_\eta}(tf)$ in weight two satisfies $U_p^{(q_6)}Z=0\bmod p$, by exactness. This choice preserves (1)–(9).

Here is a Fourier identity involving only fixed weight-two theta rows and the fixed selectors at the cusps. Write $D=270\,\theta$, $\mathcal L_{p,D}=(D^p-D)/p$ and $P=(E_{p-1}(\sigma)-1)/p$. Use representatives $\gamma'$ of the trace to $X_\eta$, set $f_{\gamma'}=f|_2\gamma'$ and $t_{\gamma'}=t\circ\gamma'$. Expand in a fixed common tame cusp parameter of the full cover. Extraction $U_p$ on a completed sum with descent to $X_\eta$ is understood in $q_6$. Then
$$
 U_p^{(q_6)}T_p\equiv
 U_p^{(q_6)}\sum_{\gamma'}f_{\gamma'}
       \left\{-\mathcal L_{p,D}t_{\gamma'}+
                    2P D t_{\gamma'}-(DP)t_{\gamma'}\right\}
                                                       \pmod p .     \tag{10}
$$
To justify the expansions at all old representatives, use the positive binary rational lattice with quadratic form $N(a)/270$. Take a fixed conjugation-stable integral even sublattice deep enough that the coefficients $H(a)e^{\pi iN(a)/270}$ of the $\sigma$ series are periodic on its cosets, and extend by zero to the discriminant module. On coset theta series weighted by the harmonic polynomial $a^s$, $T$ acts by the same diagonal quadratic phases and $S$ by the same finite Fourier matrix for every $s$ used here. Indeed the Gaussian Fourier transform of the harmonic times the Gaussian introduces the factor $\sigma^s$ in the inverted formula, which is exactly absorbed by the weight-$s+1$ slash (all the degrees are odd, so a simultaneous sign convention for the reflection also agrees). These two matrices commute with conjugation of the lattice argument, a quadratic isometry. Thus every $\gamma'$ yields a **single** symmetric weight $H_{\gamma'}$ on the fixed dual lattice for all three degrees. The remaining norm exponents are $N(a)/270$ and $D$ multiplies each by $N(a)$. At all sufficiently large inert $p$, the dual lattice is integral locally. For $p$-units use $(a^{p+1}-N(a))(\bar a^{p+1}-N(a))\equiv0\bmod p^2$; at other entries $p\mid a$. The same symmetrization as in (1) of the single cusp note gives at each of these cusps
$$
   \widehat{\mathscr C}_p|_{2p+2}\gamma'
           \equiv\mathcal L_{p,D}f_{\gamma'}-
                 2P D f_{\gamma'}-3(DP)f_{\gamma'} .
$$
In deriving this identity first slash the bracket exactly; $A$ in the $\sigma$ chart has level one. Only afterwards expand $A=1+pP$.

For two Laurent series $u,v$ with exponents of fixed denominator prime to $p$, extraction in their product satisfies, after summing the descended coefficients,
$$
 U_p(u\mathcal L_{p,D}v+v\mathcal L_{p,D}u)
                \equiv-D U_p(uv).
$$
Indeed a contributing pair of $D$-exponents $x,y$ has $x+y=pz$ where $z$ is the $D$-exponent in the output. For odd $p$ one has $x^p+y^p\equiv0\bmod p^2$, giving $(x^p+y^p-x-y)/p\equiv-z$. Also $U_p(Dw)=0\bmod p$ on any descended Laurent series. Using these rules moves both derivatives off each fixed theta factor, with the term $-DU_pZ$ vanishing by the exactness normalization. This proves (10). The universal Eisenstein correction there can itself be expanded by
$$
       P\equiv\frac{1}{12p}
              \log\!\left(\frac{\Delta(q)^p}{\Delta(q^p)}\right)
                                                    \pmod p
$$
as integral formal power series. In fact subtracting $p^{-1}\log\prod_{n\ge1}(1-q^{pn})$ from $\log\prod_{n\ge1}(1-q^n)$ removes the reciprocal divisors divisible by $p$, and the Eisenstein congruence supplies twice the resulting series. Formula (10) locates the remaining $p$-dependence in the operators on fixed scalar functions. Its right side still contains the complete sum over the old cusp representatives, required for the individual CM mark in (1).
