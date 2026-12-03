# The ordinary whole-curve Robert character has one possible break and a nontrivial étale-isogeny eigencondition

Fix $d\in\{137,219\}$, and let $d'$ be the other integer. The functions $R_d,R_{d'}$ are the two original Robert markings on $E=E_1:y^2=x^3-x$. Use [the integral two-variable cofactor theorem](R34-the-original-two-variable-cofactor-and-one-prime-quadratic-product.md) (R34). Take a sufficiently large good $p\equiv1\bmod4$. Write $p=\pi\bar\pi$ with primary generators and choose the completion of $K=\mathbf Q(i)$ at $\bar\pi$, so $[\bar\pi]$ is formal of degree $p$ and $[\pi]$ is étale of degree $p$ on the special elliptic curve. Put $a=\pi+\bar\pi=a_p(E)$ with the standard primary Frobenius marking of $E_1$. Its residue equals $\pi\bmod\bar\pi$ and differs from both $1,-1$ for all sufficiently large $p$ by the even trace and Hasse bound.

Fix a generator $P$ of the formal $E[\bar\pi^2]$. For $v=\omega(v)(1+pq(v))\bmod p^2$ use exactly the quadratic test of R34, for instance $B(j)=\binom{j+2}{2}$. Put
$$
 D_d=\prod_{v\in(\mathbf Z/p^2)^\times}
          R_d([v]P)^{\,\bar v^{-1} B(q(v))}
                     \quad\bmod p\text{-th powers}.                       \tag{1}
$$
Let $K_0/\mathbf Q_p$ be a finite unramified extension that splits all tame markings and their support points and contains the étale $E[p]$ coordinates. One can take its residue degree prime to $p$: the degrees of the fixed tame markings are bounded independently of $p$, and the étale residual character has order dividing $p-1$. Write $k$ for the residue field, $L=K_0(E[\bar\pi^2])$. The ramified extension has degree $e=p(p-1)$, and $\mu_p\subset L$ by the Weil pairing. Fix a primitive $\zeta_p$ and a formal parameter $w$ with the normalization below. All following scalars refer to these frames.

There is one $c_d\in k$, computed directly from (1) below, for which the whole Lang character on $U=E_k-\operatorname{supp}(\overline{\operatorname{div}G})$, $G=R_{d'}$, is the actual Artin–Schreier cover
$$
      y^p-y=-\frac{c_d}{(p-2)!}\,D_E^{p-2}\!
                            \left(\frac{D_E\bar G}{\bar G}\right),
       \qquad D_E=d/\bar\omega,\quad \omega=dx/(2y).                    \tag{2}
$$
If $c_d\ne0$, each original mark has Swan conductor exactly $p-1$. If $c_d=0$, the whole character vanishes. These conditions are equivalent respectively to nontriviality and triviality of (1) in the **local** $L^\times/(L^\times)^p$. Thus $c_d\ne0$ implies that the entire usual $\Sha(E_d/\mathbf Q)[p^\infty]$ is zero by R34. We do not identify a local power with a global power. All affine tests $B$ in place of the chosen quadratic give zero locally, and changing its quadratic leading coefficient rescales the surviving character.

## 1. The additional local zero and the actual degree-$p$ socle

Retain the two-term integral relaxed complex $[\,\Lambda^N\xrightarrow{M}\Lambda^{N-1}\,]$ of R34, where $\Lambda=\mathbf Z_p[[X,Y]]$. Its original class is $u n$, with $u$ an integral unit and $n$ the signed maximal-minor vector. At the chosen place the residual $T=T_\pi E_d$ is unramified with Frobenius $a\chi_d(p)\ne1\bmod p$; the dual residual line has nontrivial inertia. Thus both residual local $H^0,H^2$ vanish. The local complex over $\Lambda$ is one free line in degree one by minimality and the local Euler characteristic. Represent localization by a row $r:\Lambda^N\to\Lambda$ in degree one (a bounded free global complex computes derived morphisms). Then its value on the original class is $u\det\binom Mr$ up to sign. At the characteristic-zero augmentation, the relaxed $H^1$ is exactly the usual one, of dimension $2+\delta$, $\delta=\operatorname{corank}\Sha(E_d/\mathbf Q)[p^\infty]$, by R34. Its $\bar\pi$-condition is zero. Thus the augmented square matrix has nullity $2+\delta$ there. Splitting off constant pivots as in R34 gives
$$
        \operatorname{loc}_{\bar\pi} Z_d^R\in
            (X,Y)^{2+\delta}H^1_{\rm Iw,loc}.                            \tag{3}
$$
The conclusion is integral: each of the finitely many lower Taylor coefficients of the integral determinant is zero in $\mathbf Q_p$.

On the pure $\bar\pi$ principal-unit axis write $Y=\gamma-1$, with $\gamma=1+p$ in the arithmetic multiplicative coordinate. In the residual degree-$p$ quotient, (3) is divisible by $Y^2$. Multiplication by $Y^{p-3}=\sum_j\binom{j+2}{2}\gamma^j\bmod p$ leaves only a norm $Y^{p-1}=\sum_j\gamma^j$ times a local class. The affine tests are zero. By restriction of corestriction in this cyclic degree-$p$ extension, the resulting class is the restriction of an element of $H^1(\mathbf Q_p,T/p)$. R34's tame untwist identifies it with (1) after adjoining the indicated coefficient field and fixing the inverse Tate basis. Removing the omitted prime's Euler operator acts invertibly on the tests; on the quadratic quotient modulo the already-zero affine tests it acts by a nonzero scalar, exactly $\bar c_\pi(\bar c_\pi-\chi_d(p))$ in R34's normalization. Thus (1) itself has the asserted origin, up to a nonzero scalar. If $\delta>0$, the extra augmentation factor in (3) kills the norm as well. For the stronger implication from $c_d\ne0$ to $\Sha[p]=0$, use the integral residual cofactor theorem R34 on the original product.

## 2. The ordinary local character and its one possible coefficient

The group $H^1(\mathbf Q_p,T/p)$ has dimension one by local Euler characteristic. Its unramified line is zero. On $K_0$ its coefficient is constant. The resulting additive character of $K_0^\times$ under local reciprocity kills $1+p^2\mathcal O_{K_0}$, since these are $p$-th powers of $1+p\mathcal O_{K_0}$ for $p>2$. It therefore has upper ramification break at most one. On restricting further to $L$, the upper break is at most $p-1$. Indeed the Herbrand function for restriction through $L/K_0$ has $\psi(1)=p-1$: the Lubin–Tate group is $(\mathbf Z/p^2)^\times$, has tame degree $p-1$, and its first positive upper jump is one. Equivalently for the uniformizer given by the parameter of $P$, a nontrivial wild element sends it to itself plus a term of valuation $p$, giving lower jump $p-1$ and upper jump one. Multiplying a chosen trivialization of the coefficient by a unit has no effect on breaks. The Hilbert character $\rho_D(u)=\log_{\zeta_p}(D_d,u)_{L,p}$ is this restricted character up to such a frame; this is the local reciprocity definition of the Hilbert Kummer pairing.

Take
$$
 w(t)=\frac1{p-1}\sum_{\xi\in\mu_{p-1}}\xi^{-1}\tau([\xi]t),
        \qquad \tau=-x/y,\qquad \varpi=w(P).
$$
Here $t$ denotes a formal-group point, the endomorphisms $[\xi]$ are the integral $\mathbf Z_p$-action, and the derivative of $w$ at zero is one in the $\tau$-coordinate. Then $w([\xi]t)=\xi w(t)$, and $\varpi$ is a uniformizer. The conductor bound shows that $\rho_D$ kills $U_L^{p}$, in particular $U_L^e$, so on units we may compute in $\mathcal O_L/p=k[\varpi]/\varpi^e$. For $1\le l<e,\ p\nmid l$, put $g_l(A)=-[\varpi^l]\varpi A'/A$. These additive functions identify the principal units modulo $p$-th powers with a product of copies of $k$. Indeed expanding into successive factors $1-a\varpi^s$ makes the separable-coordinate map triangular with nonzero diagonal $s$ at all $p\nmid s$; and the omitted $p$-multiple coefficients of the logarithmic derivative are the Frobenius powers of lower ones. Thus any character killing $U_L^e$ has a unique form $\operatorname{Tr}_{k/\mathbf F_p}\sum_l c_l g_l$, and vanishing on $U_L^p$ implies $c_l=0$ for $l\ge p$ by the same triangular argument. The value on constant multiplicative units is zero.

The tame inertia element $\xi$ acts on (1) by its residue $\bar\xi$ because the exponent weight is $\bar v^{-1}$, and it acts on $\mu_p$ by the same residue. Thus $\rho_D(\xi u)=\rho_D(u)$, where $\xi u$ denotes Galois action on the unit. Since $g_l(\xi u)=\bar\xi^l g_l(u)$ in the displayed uniformizer, precisely $l=p-1$ is possible. This defines $c_d=c_{p-1}$ directly from (1), with no undetermined period factor. For instance it is uniquely specified by
$$
        \log_{\zeta_p}(D_d,1-b\varpi^{p-1})_{L,p}
             =\operatorname{Tr}_{k/\mathbf F_p}((p-1)c_d b)
                      \qquad(b\in k),                                    \tag{4}
$$
where any lifts in the indicated truncated ring suffice.

It is essential to handle the unramified Kummer line: unlike at an inert study prime, its tame eigencharacter here agrees with that of (1). Take the lift $\sigma$ of arithmetic residue $p$-Frobenius acting on $K_0$ and fixing the ramified formal-division field. It acts on $D_d$ by the quadratic sign $\chi_d(p)$ from the coefficient marking, and on $\mu_p$ by $a\bmod p$, by the other, étale factor of the Weil determinant. It fixes $\varpi$. If (4) vanishes for all $b$, the Kummer class lies in the unramified line $H^1_{\rm ur}(L,\mu_p)$; on that line $\sigma$ acts by $a$, as conjugation acts trivially on the unramified Frobenius quotient. Since $a\ne\chi_d(p)\bmod p$, the class must vanish. The converse follows from the Hilbert pairing. The same equivariance gives $c_d^p=(a\chi_d(p))^{-1}c_d$ in the chosen frame (equivalently the functional on units transforms by $a\chi_d(p)$). This descent eigencondition uses the actual étale ordinary factor.

## 3. Whole-curve construction and the étale isogeny

For every finite $k_s/k$, let $L_s/L$ be the unramified lift. The morphism
$$
 z\longmapsto \bar G(z+P(\varpi))\in(k_s[\varpi]/\varpi^e)^\times
$$
on $U$ is interpreted by the elliptic group law on the constant good special model over the truncated algebra, with the formal section of parameter $\varpi$. It is regular and invertible there because all shifted horizontal marks reduce to the original support. It is precisely the reduction modulo $p$ of $G(\tilde z+P)$ for any *unramified lift* $\tilde z$ of $z$. This last assertion uses $\mathcal O_{K_{0,s}}/p=k_s$; it holds also for points with nonzero étale $p$-primary component. No claim that all special points have prime-to-$p$ order is needed.

Apply the Lang torsor of the smooth connected group of units of $k[\varpi]/\varpi^e$, pushed out by $\rho_D$, to this morphism. Its Frobenius at each closed point is the Hilbert logarithm $(D_d,G(\tilde z+P))_{L_s,p}$ in the indicated frame. Indeed the Lang difference after $s$ Frobenii is the norm of the input, and the Hilbert projection formula applies in the second argument. Equivalently from the coordinate just proved, the character is the Artin–Schreier cover of the global rational function $c_d g_{p-1}(\bar G(z+P(\varpi)))$: its arithmetic Frobenius at every point is the absolute trace of that function; these values characterize the finite étale character by Chebotarev.

The formal logarithm in $w$ is $w+O(w^p)$ by its tame eigenproperty. Its differential agrees with $dw$ through degree $p-2$ integrally, even if the degree-$p$ logarithm coefficient is not integral. Hence extracting $-[\varpi^{p-2}]\partial_\varpi\log \bar G(z+P(\varpi))$ gives exactly $-D_E^{p-2}(D_E\bar G/\bar G)/(p-2)!$, proving (2). At a mark of order $s_T=\pm2$, $D_E\bar G/\bar G$ has leading term $s_T/x$ in a local parameter of invariant differential one. Differentiation $p-2$ times leaves leading pole $p-1$ with nonzero coefficient. An Artin–Schreier class with a highest pole of order prime to $p$ has that Swan break. This proves all local assertions, including ramification at every mark when $c_d\ne0$.

There is an independent geometric way to retain the ordinary unramified summand. Write $\mathcal T_\pi$ for restriction to $E_k-[\pi]^{-1}\operatorname{supp}\operatorname{div}\bar G$ followed by trace along the étale degree-$p$ isogeny $[\pi]$ back to $U$. It preserves the open correspondence since $[\pi]$ permutes the support of the marked divisor. The actual class $\mathscr L$ of (2) satisfies
$$
                            \mathcal T_\pi\mathscr L
                                    =\chi_{d'}(p)\mathscr L.               \tag{5}
$$
Indeed $\prod_{Q\in E[\pi]}G(Z+Q)=G([\pi]Z)^{\chi_{d'}(p)}$ by the original marked divisor and normalization at zero (R34). Taking the total $p-1$ invariant derivatives logarithmically gives on the source the pullback of $\chi_{d'}(p)\pi^{p-1}D_E^{p-2}(D_E\bar G/\bar G)$; $\pi^{p-1}=1\bmod\bar\pi$. Trace on Artin–Schreier classes is induced by the additive trace on functions, also in a degree divisible by $p$, proving (5).

In contrast $\mathcal T_\pi$ is zero on constant $H^1(k,\mathbf F_p)$ (degree $p$) and acts by $a\bmod p$ on the geometric proper $H^1_{\rm et}(E_{\bar k},\mathbf F_p)$, which has dimension one. To verify the latter, the geometric abelian pro-$p$ fundamental group is the ordinary étale Tate line $\mathbf Z_p$. The isogeny on it is multiplication by the étale embedding $\pi_{\rm et}$, of valuation one. Transfer of an additive character from the source to the target is multiplication by $p/\pi_{\rm et}=\bar\pi_{\rm et}$, congruent to $a$ at the étale embedding. The unramified term over $k$ is an extension of the constants by the Frobenius-invariant part of this geometric line; indeed our $k$ contains its $p$-torsion. Both eigenvalues $0,a$ differ from $\chi_{d'}(p)=\pm1$. Thus within the actual eigencondition (5) there is at most one lift of the marked ramification data, even over the ordinary special fiber. No nonzero proper character can be added to (2) while preserving this correspondence. This proves a geometric restriction that uses the nontrivial ordinary étale factor explicitly.

The separate signed derivative of [the holomorphic CM family in sibling R52](../../Astra-TwoSha-421b40c0-20261203/results/R52-original-ordinary-logarithmic-slope-as-one-holomorphic-cm-tangent.md) is on the anticyclotomic Serre–Tate line of sibling R49. The scalar (4) is instead tied to the actual one-prime specialization of the two-variable local cofactor and its degree-$p$ residual norm. The results here give no equality between those axes. Neither the exact Swan bound, nor the étale-isogeny eigencondition, proves nonzero $c_d$ for infinitely many primes.