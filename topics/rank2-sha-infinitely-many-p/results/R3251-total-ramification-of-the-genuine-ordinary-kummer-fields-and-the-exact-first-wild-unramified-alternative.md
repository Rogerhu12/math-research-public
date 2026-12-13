# R3251 — Total ramification of the genuine ordinary Kummer fields and the exact first wild unramified alternative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-total-ramification-of-the-genuine-ordinary-kummer-fields-and-the-exact-first-wild-unramified-alternative.md)。以下保留全部证明正文。

# Total ramification of the genuine ordinary Kummer fields and the exact first wild unramified alternative

Fix a sufficiently large split study prime on the completely split old ray for $A=E_{225}$. Use the [two integral maps](../notes/2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md) $f_A,f_C$ on $\mathcal F=\widehat E_1/\mathbf Z_p$, a compatible primitive connected $\pi^b$-division point $P_b$, $L_b=\mathbf Q_p(P_b)$ and $Q_{D,b}=f_D(P_b)$. Write $V=U_A/U_C$, $t_p=v_pV'(0)$ and $v_p(p)=1$, with $v_p(0)=\infty$. The actual cyclic Kummer fields are
$$
                   M_{D,b}=L_b([\pi^b]^{-1}Q_{D,b}).
$$
One root suffices since $\mathcal F[\pi^b]$ is already in $L_b$. They satisfy the following complete ramification alternatives.

* For every $b\ge3$, $M_{A,b}/L_b$ is totally ramified of degree $p^b$.
* At $b=2$, if the genuine first primitive wild central value is nonzero, $M_{A,2}/L_2$ is totally ramified of degree $p^2$. If that central value is zero, $M_{A,2}/L_2$ is unramified of degree $p^{(3-t_p)_+}$. In this case $t_p\ge1$. Thus mixed ramification never occurs at this layer.
* For the reference, $M_{C,b}/L_b$ is totally ramified of degree $p^b$ for every $b\ge2$. At $b=1$ both fields are unramified, of degrees $p$ for $C$ and $p^{(1-t_p)_+}$ for $A$.

Here the first primitive wild character has order $p$ and conductor $p^2$ at the split pair. The [local norm calculation](../notes/2026-12-13-a-single-local-norm-of-the-base-cm-generator-detects-the-entire-usual-primary-in-cyclic-extensions-of-full-degree.md) already gives the full degree for $A$ at $b\ge3$ and the exact order of the base uniformizer modulo norms. Our assertion identifies the inertia subgroup and the first-layer alternative. Total ramification alone does not fix the symbol of that particular uniformizer.

## A rank-one subgroup of the true group ring detects unramified division

Put $n=p^{b-1}$, $\gamma=1+p$, let $s$ induce multiplication by $\gamma$ on the connected torsion and fix the maximal unramified base extension, and set $Y=s/\gamma$. Write
$$
         N_n(Y)=1+Y+\cdots+Y^{n-1},\qquad
              S_b=(\gamma^{-n}-1)/\pi^b\in\mathbf Z_p^\times .
$$
For the next criterion set $K_A(T)=V(T)/T$, $K_C(T)=1$. For either row and any $j\ge0$, the field of $\pi^b$-divisions of $[p^j]Q_{D,b}$ is unramified over $L_b$ if and only if
$$
     p^j K_D(Y-1)=\lambda N_n(Y)
          \quad\text{in}\quad(\mathbf Z/p^b)[Y]/(Y^n-1)               \tag{1}
$$
for some scalar $\lambda\in\mathbf Z/p^b$. When (1) holds, the field degree is the additive order of $\lambda$ in $\mathbf Z/p^b$. This includes the trivial extension.

In fact the reference solution $W_C$ at $P_b$ from the [transferred symbol and division-by-difference construction](../notes/2026-12-13-the-exact-transferred-kummer-symbol-on-every-base-element-and-a-single-unramified-division-by-difference-field.md) lies in the maximal unramified extension of $L_b$. In formal group notation it satisfies
$$
        (Y-1)W_C=Q_{C,b},\qquad
         \varphi W_C-W_C=[-c_C]P_b,\qquad c_C=U_C(0)\in\mathbf Z_p^\times ,
$$
where $\varphi$ fixes $L_b$ and is arithmetic Frobenius on the unramified extension. Since $s^n$ fixes $W_C$, multiplying the first relation by $N_n(Y)$ gives
$$
                    [\pi^b]W_C=S_b^{-1}N_n(Y)Q_{C,b}.                \tag{2}
$$
The actual group-ring relation **before** taking logarithms is
$$
                       Q_{D,b}=K_D(Y-1)Q_{C,b}.                      \tag{3}
$$
For $D=A$ this follows from equation (4) of the [integer multiplication-map construction](../notes/2026-12-13-global-integer-multiplication-maps-of-polylogarithmic-size-and-the-exact-wieferich-correction-to-the-original-ordinary-difference-equation.md) by evaluating the formal maps at $P_b$. The $\mathbf Z_p$ group-ring operations act by formal addition and scalar multiplication.

Suppose a division $W$ of $[p^j]Q_{D,b}$ is in the maximal unramified extension. Its Frobenius difference lies in $\mathcal F[\pi^b]=\langle P_b\rangle$. Since $c_C$ is a unit, there is $c\in\mathbf Z/p^b$ with $W-[c]W_C=W_0$ defined over $L_b$. Project the logarithm to the tame $\omega_p$-part. In its free lattice $R_b x_{C,b}$, $R_b=\mathbf Z_p[s]/(s^n-1)$, equations (2)–(3) now give
$$
                  p^j K_D(Y-1)-cS_b^{-1}N_n(Y)\in \pi^b R_b.
$$
Reduction modulo $\pi^b$ is exactly the algebra in (1), since $(p^b)=(\pi^b)$ and $\gamma^n\equiv1\bmod p^b$. Conversely if (1) holds, take $c=S_b\lambda\bmod p^b$. The same difference in $R_b$ equals $\pi^b B$ for some $B\in R_b$. The point $BQ_{C,b}+[c]W_C$ is an actual unramified division by (2)–(3), including any formal torsion correction. Its Frobenius difference is $[-cc_C]P_b$, of order equal to the additive order of $\lambda$. This proves (1) and the degree formula. Solvability over the completed maximal unramified field gives the same condition: a solution has finite Frobenius orbit by its torsion difference and hence lies over a finite unramified extension.

## A primitive value forces full inertia

For $b\ge2$, evaluate (1) at a primitive $n$th root $\zeta$ in the integer ring of the corresponding local cyclotomic field, modulo $p^b$. The right side vanishes. Hence for $j=b-1$ a necessary condition for unramified division is
$$
                             v_p K_D(\zeta-1)\ge1.                     \tag{4}
$$
For $C$ the value is one, of valuation zero. For $A$ the [pure second-wild nonvanishing](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) and the [full ordinary square comparison and degree bound](../notes/2026-12-13-two-forbidden-intervals-for-the-full-original-katz-lambda-from-the-first-two-pure-wild-orbits.md) give $m=\lambda(V)<\varphi(p^2)$ for all sufficiently large retained primes. Thus $b\ge3$ gives
$$
                v_pK_A(\zeta-1)=\frac{m-1}{\varphi(p^{b-1})}<1 .
$$
At $b=2$ in the nonzero first-orbit alternative the same first-layer bound gives $v_p V(\zeta_p-1)<1$, so (4) fails there as well.

In each case the extension attached to the $[p^{b-1}]$ multiple is ramified, hence nontrivial. Its character is $p^{b-1}$ times the original cyclic Kummer character with values in $\mathcal F[\pi^b]$. The original character therefore has order $p^b$, and this last degree-$p$ subextension is ramified. Any nontrivial unramified quotient of a cyclic $p$-power extension would contain its unique degree-$p$ subextension. Consequently the original extension is totally ramified.

If the first primitive orbit vanishes, take $b=2$, $n=p$. The element $K_A(Y-1)$ in $\mathbf Z_p[C_p]$ maps to zero in $\mathbf Z_p[\zeta_p]$, so it equals $\lambda_0N_p(Y)$ integrally. Indeed the kernel is the scalar span of the cyclotomic polynomial $1+\cdots+Y^{p-1}$. Evaluation at $Y=1$ gives $p\lambda_0=V'(0)$. Applying (1) with $j=0$ proves the asserted unramified degree. For $b=1$ the scalar ring is the entire group ring and (1) gives both remaining formulas directly.

## The unramified integral formal equation for a fixed multiplication map

There is a related distinction before evaluation at any division point. Let $a>1$ be an integer prime to $p$, $u=\log_p\langle a\rangle/\log_p\gamma$, $r=v_p(u)$ and $F_u(T)=(1+T)^u-1$. Let $O$ be the completed maximal unramified integers and use the same $\mathcal D_aH=H\circ[a]-_{\mathcal F}[a]\circ H$ as in the integer multiplication-map construction. There exists an integral $H\in tO[[t]]$ with $\mathcal D_aH=f_A$ if and only if
$$
                             F_u(T)\mid V(T)\quad\text{in }\mathbf Z_p[[T]].
                                                                         \tag{5}
$$
This requires the genuine primitive wild values at orders $p,\ldots,p^r$ to vanish, with no condition on $V'(0)$ beyond that implied by the divisibility. In contrast the exact base-integral equation requires $TF_u\mid V$. When (5) holds, on the tame $\omega_p$-part every such $H$ has
$$
                   H^\varphi(t)-_{\mathcal F}H(t)
                                =[-U_A'(0)/(a u)]t.                   \tag{6}
$$

Write $\mathscr T=[\gamma^{-1}][\gamma]^*-1$ on the formal maps, and now let $W_C(t)$ denote the integral reference germ with $\mathscr T W_C=f_C$ and $W_C^\varphi-W_C=[-c_C]t$. If (5) holds, take the integral germ $[a^{-1}](V/F_u)(\mathscr T)W_C$. The earlier formal identity $f_A=(V/T)(\mathscr T)f_C$ proves the required equation, and $V/F_u$ at zero equals $V'(0)/u$, giving (6).

Conversely project any formal solution to the tame part. The difference $H^\varphi-H$ solves the homogeneous equation. In additive formal logarithmic coordinates the latter has only the linear term, since $a>1$ and $a^j=a$ for a positive integer $j$ only at $j=1$. The integral endomorphisms of the ordinary height-one group over $O$ are precisely $[\beta]$, $\beta\in\mathbf Z_p$: their actions on all cyclic connected torsion levels give a compatible scalar, and the difference from that scalar vanishes on infinitely many division points, which a nonzero bounded series over the discrete valuation ring $O$ cannot do. Subtracting $[c]W_C$ for the unique $c\in\mathbf Z_p$ that removes the linear Frobenius difference leaves an integral germ over $\mathbf Z_p$. Its $\mathcal D_a$ image has coefficient on $f_C$ equal to $V/T-caF_u/T$. Applying the finite free quotient (5) of the integer multiplication-map construction at all layers to this coefficient yields
$$
                         TF_u\mid V-caF_u .
$$
This proves necessity of (5) and forces $c=V'(0)/(a u)$. The Frobenius formula follows. For $b\ge r+1$ the value of $H(P_b)$ consequently generates over $L_b$ the unramified extension of degree $p^{(b-t_p+r)_+}$.

The same formal proof permits a fixed CM endomorphism $a\in\mathcal O_K$ whose image at the marked place is a unit of infinite multiplicative order, using this image in the definitions of $u$ and $\mathcal D_a$. In particular $a=1+\pi^2$ has $r=1$ and complex absolute value at most $1+p$. At $P_2$ its Galois action is the identity, so its difference equation over the unramified field is the actual $\pi^2$-division equation up to sign. Taking the analogous $1+\pi^b$ explains the higher ramified alternative geometrically. Even full inertia at every $b\ge3$ is compatible with trivial action of the selected base uniformizer at all levels; the infinitude of primes with that action nontrivial is still open.
