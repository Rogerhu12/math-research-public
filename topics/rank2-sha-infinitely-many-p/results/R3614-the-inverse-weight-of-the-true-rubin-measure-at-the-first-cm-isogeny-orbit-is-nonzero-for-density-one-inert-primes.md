# R3614 — The inverse weight of the true Rubin measure at the first CM isogeny orbit is nonzero for density one inert primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-inverse-weight-of-the-true-rubin-measure-at-the-first-cm-isogeny-orbit-is-nonzero-for-density-one-inert-primes.md)。以下保留全部证明正文。

# The inverse weight of the true Rubin measure at the first CM isogeny orbit is nonzero for density one inert primes

For $n=19,37$ let $\xi=\nu_n$ be the original cubic marking, $\eta=\nu_n^{-1}$ its rank-zero companion, and $\mathcal R_{n,\ell}=\mu_\xi/\mu_\eta$ their true, common-period-normalized Rubin quotient, with both old primes deleted as in the [deformation-disc comparison](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md). Put $K=\mathbf Q(\omega)$ and take an inert prime $\ell$. On the pro-$\ell$ norm-one torus let $\rho$ denote the horizontal period-ratio character of that comparison. Then
$$
  \mathcal R_{19,\ell}(\rho^{-1})\,\mathcal R_{37,\ell}(\rho^{-1})\ne0
                 \quad\text{for relative density one of the inert primes.}       \tag{1}
$$
The same two distinguished values are ratios on the first actual isogeny orbit of the original CM curve. The nonvanishing uses all primitive Galois conjugates of its tame character and cancellation along rational rays in the central-value series. We use valuations with $v_\ell(\ell)=1$.

## The first odd orbit and its physical differential

Retain the fine supersingular parameter $y^3=j/1728$, $a=P_0(y^3)$, $b_1=yP_1(y^3)$, $s_1=b_1/a$ and the bounded old sections $H_\alpha(y^3)$ from the linked comparison. Write $f_\alpha=aH_\alpha$, $g_\alpha=b_1H_\alpha$. The local torus is $\Delta\times\Gamma=\mathcal O_{K,\ell}^{\times}/\mathbf Z_\ell^\times$ with $|\Delta|=\ell+1$. Translation means evaluation at $uy$ rather than $u^{-1}y$. Set $P_\rho h=(\ell+1)^{-1}\sum_{\delta\in\Delta}\rho(\delta)^{-1}h(\delta y)$. The equality $s_1(uy)=\rho(u)s_1(y)$ and the bounded crossed identity for $P_\Delta f_\xi$ give
$$
                  P_\rho g_\xi=(\rho^{-1}\mathcal R_{n,\ell})*P_\rho g_\eta,      \tag{2}
$$
where the factor $\rho^{-1}$ multiplies the measure on $\Gamma$. Multiplication by $s_1$ proves this first in the fraction field of analytic sections. On both sides the common $b_1$ divides off with bounded integral quotient, exactly as for $a$ in the crossed identity: the multiplier $b_1(uy)/b_1(y)=\rho(u)a(uy)/a(y)$ is an integral unit. Thus (2) also holds at the zeros of $a$.

Choose the quotient by any cyclic subgroup of order $\ell$, with special fiber identified with our original supersingular curve so that the outgoing isogeny reduces to $\mathrm{Fr}_\ell$. Its fine point $y_*$ is fixed by $\Gamma$: every element of $1+\ell\mathcal O_{K,\ell}$ preserves the kernel and lifts on the quotient, with the induced special-fiber identification conjugated by Frobenius. The $\ell+1$ oriented residue lines exhaust the first orbit under $\Delta$, keeping the three fine charts over each coarse invariant. On this orbit $a=0$ and $v_\ell(y_*)=1/(\ell+1)$ by the [CM neighbor and Newton polygon calculation](../notes/2026-12-14-the-factorial-weight-fermat-ratio-at-inert-primes-and-its-first-coefficient-as-a-trace-over-the-actual-cm-isogeny-neighbors.md). The linear term of the integral action $y\mapsto\delta y$ is $\rho(\delta)y$, since $s_1'(0)=1$. Thus
$$
 v_\ell(P_\rho g_\eta(y_*))=1/(\ell+1),\qquad
 \mathcal R_{n,\ell}(\rho^{-1})=P_\rho g_\xi(y_*)/P_\rho g_\eta(y_*).             \tag{3}
$$
For the valuation, $H_\eta(0)$ is a fixed unit outside finitely many primes; $P_1(y^3)$ is $1$ modulo the maximal ideal at these first neighbors. To see the latter assertion directly put $b=(\ell+1)/3$. The scaled series $P_1(\pi z)$ with $\pi^b=\ell$ reduces to 1 on $|z|\le1$, as proved in the CM neighbor calculation. The terms above its constant consequently give a strictly higher valuation on the entire orbit; boundedness of $H_\eta$ gives the same assertion for its nonconstant terms. This use of $P_1$ on the shell matters because the horizontal coordinates need not have bounded coefficients on the full disc.

Here is the angular sum in (3). In the complex model let $L_t\subset\mathcal O_K$ be the inverse image of the line $t\mathbf F_\ell$ for $t\in\mathbf F_{\ell^2}^\times/\mathbf F_\ell^\times$, quotient map $z\mapsto \ell z$ from $\mathbf C/\mathcal O_K$ to $\mathbf C/L_t$. Fix $N=3\cdot19\cdot37$. The old test $c_\alpha(\lambda)=\overline{\epsilon(\lambda)\alpha((\lambda))}$ on old units is extended by zero. It satisfies $c_\alpha(u\lambda)=u c_\alpha(\lambda)$ for $u\in\mu_6$, $c_\alpha(\bar\lambda)=\overline{c_\alpha(\lambda)}$, and scales by $\chi_{-3}(m)$ on rational integers $m$ prime to $N$. On the special fiber the map on the old full frame is semilinear, $\lambda\mapsto h_\ell\bar\lambda$ for a unit $h_\ell\bmod N$. Indeed Frobenius commutes with complex multiplication through conjugation; on the free rank-one old CM module this gives the displayed map. A lattice index in the target is $\ell$ times its preimage on old torsion. Hence its fixed old-frame test is $c_\alpha(h_\ell'\bar\lambda)=c_\alpha(h_\ell')\overline{c_\alpha(\lambda)}$, with a unit $h_\ell'$ independent of the line. Changing the convention for the initial common old frame just replaces this scalar consistently.

In the rational horizontal crystal Frobenius exchanges the two CM lines. Pullback of the target Hodge vector to the original line is thus a fixed nonzero scalar times $b_1(y_t)$, just as the scalar even Frobenius gave $a(y_t)$ at even conductor. This uses functoriality for the actual lifted isogeny with given reduction; the complex differential normalized by pullback is $dz/\ell$ in every lattice. In particular the angular formula uses the *other* horizontal component. The torus action sends $t$ to $u^{-1}t$ at this odd conductor: multiplication by $v$ on the source gives multiplication by $\bar v$ on the quotient special fiber, and $\bar v=v^{-1}$ modulo rational units. With the convention in which an actual CM unit acts on the canonical formal group by multiplication, $\rho(u)=u/\bar u$: the differential of the fine-base action for a CM unit $u\in\mu_6$ is $u^2$, as follows by changing Weierstrass coordinates $(X,Y)$ by $(u^{-2}X,u^{-3}Y)$ on the constant-discriminant frame ($g_2$ scales by $u^{-4}=u^2$). This distinguishes the two ratio characters. Equivalently the Fourier weight on a lattice line must compensate $\overline{c_\alpha(u)}/u=u^{-2}$ under its six complex lattice units.

Choose one embedding of the algebraic values into $\overline{\mathbf Q}_\ell$. Write $L=\ell+1$ and $\theta_\ell(\lambda)$ for the corresponding characteristic-zero lift of $\lambda/\bar\lambda\bmod\ell$ on local units. It has order $L$. In the Fourier sum, lattice vectors divisible by $\ell$ occur on every line and give zero. Every prime-to-$\ell$ vector occurs once. Thus (3) is, up to the ratio of the two old unit scalars above, precisely
$$
 \frac{L_{N\ell}(\Psi_{\xi,\ell}^{(1)},1)}
      {L_{N\ell}(\Psi_{\eta,\ell}^{(1)},1)},\qquad
 \Psi_{\alpha,\ell}^{(k)}((\lambda))
       =\bar\lambda\,\overline{c_\alpha(\lambda)}\,\theta_\ell(\lambda)^k
        \quad ((k,L)=1,\ k\equiv1\bmod3).                                      \tag{4}
$$
The notation for the character in (4) specifies its values away from $N\ell$; we use its primitive extension when taking the functional equation. Indeed its value on the six choices of generator agrees because $u^{-2}u^{2k}=1$. The computation multiplies its ideal coefficient by $1/N(\lambda)$, reproducing the weight-one denominator $1/\lambda$. Both sides are interpreted with the same fixed CM period before division. The line sums can first be formed at $1+s$ with $\Re(s)>1$ and then continued. Inversion of the Artin convention everywhere gives the same marked geometric ratio with consistently inverted parameters.

## Which angular conjugates give the marked value?

All the separate line values in (4), normalized by the original lattice period, belong to $F_\ell=K(E_0[N\ell])$. Indeed quotient the fixed algebraic CM model by its actual subgroup and take its integral old frame; dividing the invariant differential by the pullback factor gives the common differential pulled back to the source one. Vélu's algebraic quotient and evaluation of the old algebraic weight-one form give the assertion over $F_\ell$ (enlarging the fixed old field by a fixed field of definition, if needed). This applies to the **individual** line entries before putting in their Fourier coefficients.

Let $F_0$ denote the fixed old field, enlarged normally as just indicated. For all sufficiently large inert $\ell$, inertia at $\ell$ over $K$ surjects onto $(\mathcal O_K/\ell)^\times$ on $E_0[\ell]$. Locally the supersingular CM formal group is Lubin–Tate for $-\ell$; its first division field has degree $\ell^2-1$ and is totally ramified. Equivalently, in an integral parameter the nonzero division parameters have valuation $1/(\ell^2-1)$ and the CM-linear Galois image has order at most $\ell^2-1$. Since $F_0/K$ is unramified here, the whole kernel on extending $F_0$ by $E_0[\ell]$ is realized by inertia. Consequently every subfield of $F_\ell/K$ unramified at $\ell$ lies in $F_0$. The application to intersections uses $K\subset\mathbf Q(\mu_L)$, since $3\mid L$.

Choose a fixed $M$ divisible by $6$ and by the conductor of the maximal abelian-over-$\mathbf Q$ subfield of $F_0$. The group
$$
 J_\ell=\{k\bmod L:(k,L)=1,\ k\equiv1\bmod (M,L)\}
$$
acts on $\mu_L$ fixing the whole field of line values: indeed $\mathbf Q(\mu_L)\cap F_\ell$ is unramified at $\ell$, contained in $F_0$, and fixed by this subgroup (use the intersection of cyclotomic fields, or lift the automorphism by CRT to act identically on $\mu_M$). Thus vanishing for $k=1$ is equivalent to simultaneous vanishing for all $k\in J_\ell$. The denominator of (4) is nonzero by (3), including at every such conjugate; restoring the passive old Euler factors preserves this property.

For these $k$ the primitive Hecke characters have fixed archimedean type, are conjugate self-dual in unitary normalization, and for $\alpha=\eta$ have positive central sign by their nonzero values. The same sign holds for $\xi$. In fact the quotient of the two characters is the old cubic anticyclotomic character or its inverse, trivial on rational ideles. At every split rational place the two local unitary characters are inverses, so their product of local root numbers with conjugate standard additive data is the first character evaluated at $-1$. The cubic change has value $1$ there. At inert places the old cubic factor is trivial on a uniformizer and unramified, including at $\ell$ before the common tame twist. At the ramified place above $3$ it is trivial because $n\equiv1\bmod9$ is a cube in $\mathbf Q_3$. The archimedean terms agree. The fixed old conductor is independent of $k$ because the $\ell$ angle is unramified off $\ell$ and primitive of conductor $\ell$ there.

## A mean over primitive conjugates as the inert prime varies

For either fixed primitive old row the central functional equation with sign $+$ gives the exact absolutely convergent sum
$$
 L(\Psi_{\alpha,\ell}^{(k)},1)
    =2\sum_{\mathfrak a}\frac{\Psi_{\alpha,\ell}^{(k)}(\mathfrak a)}
                                  {N\mathfrak a}\,
                    \exp(-c_n N\mathfrak a/\ell),                                \tag{5}
$$
where $c_n>0$ depends only on the old conductor. A character at its ramified ideals is extended by zero. This is obtained by splitting the weight-two theta Mellin integral at the centre of its functional equation: the gamma integral is $\Gamma(1,x)=e^{-x}$, and the two halves agree since the Dirichlet coefficients are real by conjugate self-duality. Here only $3,n,\ell$ are deleted; the other old split prime can be restored in (4) or deleted after proving nonvanishing since its Euler factors have inverse roots of absolute value strictly below one at the centre.

On a residual line of angular order $d\mid L$, the absolute value of the mean over $J_\ell$ of its angular coefficient is at most $M/\varphi(d)$. The image modulo $d$ consists of the units $k\equiv1\bmod g$ with $g=(M,d)$, by CRT. For a primitive additive character of denominator $d$, sum it over these units by inserting $\sum_{m\mid(k,d)}\mu(m)$. Terms with $(m,g)>1$ vanish and otherwise the inner progression contributes zero unless $gm=d$, when it contributes a single term of absolute value one. Normalizing by $\varphi(d)/\varphi(g)$ gives the bound.

Every ideal is represented by six vectors in the fixed complex Eisenstein lattice. Separate the real rays and their unit multiples, counting the factor $1/6$. The angle of a unit is canceled by its old and archimedean factors. Their exact contribution is
$$
 2\sum_{(m,3n\ell)=1}\frac{\chi_{-3}(m)}m e^{-c_n m^2/\ell}
       \ \longrightarrow\ A_n=2L(1,\chi_{-3})(1-1/n)>0.                         \tag{6}
$$
Indeed $n$ is split and partial summation with the bounded partial sums gives the limit; excluding multiples of $\ell$ is negligible. A vector with $\lambda/\bar\lambda$ a root of unity is either on these real-unit rays or on their $\sqrt{-3}$ multiples. This follows by listing the six angles and taking rational multiples of one generator for each. The primitive generators of the latter rays are divisible by the prime above $3$ and are already absent.

We bound the remaining angular mean. On a fixed primitive rational ray write $\lambda=m\gamma$, using the primitive integer lattice vector $\gamma$ and $m\ge1$. If $\gamma$ is an old nonunit the whole primitive ray is zero. Otherwise its remaining radial character is exactly $\chi_{-3}(m)$ with the restrictions $(m,n\ell)=1$. Its partial sums are uniformly bounded by inclusion-exclusion over these two primes. Monotone summation by parts shows that the absolute sum **after summing the ray** is
$$
             \ll e^{-c_n|\gamma|^2/\ell}/|\gamma|.
$$
For a single residue line its inverse-image lattice has covolume proportional to $\ell$; let $\lambda_1$ be its shortest nonzero length. The number of primitive rational vectors of length $\le R$ in it is $O(1+R^2/\ell)$. For a primitive shortest lattice vector $v$, parallel translates of $\mathbf Rv$ are spaced $\asymp\ell/|v|$. The central line has at most two primitive rational vectors. Other translates occur only for $R\gg\ell/|v|$ and have $O(1+R/|v|)$ points each; use $|v|\ll\sqrt\ell$ to obtain the bound. Integrating this counting bound starting at $\lambda_1$ against the decreasing weight gives a per-line bound $O(1/\lambda_1+1/\sqrt\ell)$. When removing a true root-of-unity axis on that line the same proof starts at length $\gg\ell$ for all other primitive vectors, as the fixed axial vector has bounded length. The total number of distinct lines with $\lambda_1\le T$ is $O(T^2)$ for $T<\ell$, because each shortest vector specifies its line uniquely. Summing $1/\lambda_1$ over any $j$ lines therefore gives $O(\sqrt j)$.

For fixed $d$ each shortest vector outside the removed axes on a line of order $d$ satisfies $\ell\mid(\gamma^d-\bar\gamma^d)$ and the difference is nonzero. Its complex absolute value is thus $\ge\ell$, giving $|\gamma|\gg_d\ell^{1/d}$. Together with the axial-line estimate, for any fixed $D$ the aggregate error of the lines of order $d\le D$ tends to zero. For $d>D$ there are $\varphi(d)$ lines, so their error in the conjugate mean is
$$
 \ll_M\sum_{\substack{d\mid\ell+1\\d>D}}\varphi(d)^{-1/2}
                 +O_M(\tau(\ell+1)/\sqrt\ell).                                    \tag{7}
$$
All bounds used here are uniform in the choice of the distinguished complex primitive root inducing the selected $\ell$-adic embedding.

Average (7) over inert primes $\ell\le X$. For $d\le\sqrt X$ the number with $d\mid\ell+1$ is $O(X/(\varphi(d)\log X))$ by Brun–Titchmarsh. Since the number of inert primes is asymptotic to $X/(2\log X)$, the normalized contribution is $\ll_M\sum_{d>D}\varphi(d)^{-3/2}$, tending to zero. The terms $d>\sqrt X$ are $O_M(X^{-1/4+o(1)})$ pointwise by the elementary divisor and totient bounds. First let $X$, then $D$, tend to infinity. The average absolute difference of the mean in (5) from $A_n$ tends to zero. [Montgomery–Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)

Since $A_n>0$, the mean for the target is nonzero for relative density one; on this set the individual distinguished member is nonzero by the fixed-field conjugacy in (4). Intersecting the two density-one sets proves (1).

## Precision at the original place

For a generator of $\Gamma$, $v_\ell(\rho(\gamma)^{-1}-1)=1$. If $e_{n,\ell}=\operatorname{ord}_{T=0}\mathcal R_{n,\ell}$, integrality gives $v_\ell(\mathcal R_{n,\ell}(\rho^{-1}))\ge e_{n,\ell}\ge2$. The [signed definite comparison](../notes/2026-12-14-the-original-inert-rubin-quadratic-coefficient-from-one-unstabilized-definite-first-moment-with-an-exact-half-slope.md) further gives evenness of this order. In particular a valuation $\le3$ at the distinguished place for either fixed target would force $e_{n,\ell}=2$ and finiteness of its whole usual $\ell$-primary Tate–Shafarevich group. Formula (1) implies finite valuation on the stated density-one set. The automorphisms of the global field used in the mean can move the chosen prime above $\ell$, so the mean does not provide the needed upper bound $3$ at that distinguished place.
