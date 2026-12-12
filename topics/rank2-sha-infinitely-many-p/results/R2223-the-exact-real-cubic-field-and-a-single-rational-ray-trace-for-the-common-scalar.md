# R2223 — The exact real cubic field and a single rational ray trace for the common scalar

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-real-cubic-field-and-a-single-rational-ray-trace-for-the-common-scalar.md)。以下保留全部证明正文。

# The exact real cubic field and a single rational ray trace for the common scalar

Use the real degree-$90$ target $s_{225}=35z^6+O(z^{12})$ and the arithmetic reference $a_{5625}$ normalized to have value one at the origin. Pull both back by $z\mapsto2z$ for the degree-$360$ chart. Let $\kappa$ denote the scalar in the [ordinary convolution comparison](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) and the [matched inert Rubin comparison](../notes/2026-12-12-the-same-global-scalar-in-the-inert-rubin-quotient-and-every-primitive-wild-tame-angle.md), with these normalizations. Then
$$
             \kappa=\sqrt[3]{5}\,q,\qquad q\in\mathbf Q_{>0}.
                                                                    \tag{1}
$$
In particular its degree is exactly three, its field is $\mathbf Q(\sqrt[3]{5})$, and its monic minimal polynomial is $X^3-5q^3$. We give a finite rational trace for $q$ using one $90$-division point on one fixed curve. Its inputs consist of division polynomials, the Néron derivation, a cube root and a field trace.

## Galois invariance of the complete marked diagonal

Put $K=\mathbf Q(\delta)$, $\delta=i\sqrt3$, $\mathcal O=\mathbf Z[(-1+\delta)/2]$, $C=E_{225}$ and $R=E_{5625}$. For either curve $E_j:y^2=x^3+j$, write $\phi_j$ for its arithmetic CM character and use its primitive conductor generator $f=90$. Thus $\phi_j((a))=a\epsilon_j(a)$ for ideals prime to $f$, with $\epsilon_j:(\mathcal O/f)^\times\to\mu_6$. In particular $\epsilon_j(\zeta)=\zeta^{-1}$ for $\zeta\in\mu_6$.

Let $T_j=\Omega_j/f\bmod\Omega_j\mathcal O$. For $6\mid n$, let $J_{j,n}(P)$ be the $(n!)^2$-normalized coefficient of $z^nw^n$ in the marked, reduced Kronecker function at $P\ne0$. The [primitive marked diagonal calculation](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md) gives
$$
            H_j(n)=\sum_{b\in(\mathcal O/f)^\times}
                       \epsilon_j(b)^{-1}J_{j,n}([b]T_j).           \tag{2}
$$
In fact the old weight in that calculation is $\epsilon_j(b)^{-(2n+1)}$, equal to $\epsilon_j(b)^{-1}$. Grouping ideals in the primitive sum establishes (2) in all these weights, including zero.

We check the field of each summand, since algebraicity alone would leave its Galois action undetermined. Use the reduced zeta value $a(P)=\zeta(P)-\bar P/A$, $A=\operatorname{area}(\Omega_j\mathcal O)/\pi_{\mathbf R}$. Let $m=91$ and let $\psi_m$ be the ordinary division polynomial, viewed as a rational function on $E_j$. Its logarithmic derivative in the Néron parameter gives
$$
         a(P)=\frac{-\partial\psi_m(P)}
                        {(m^2-m)\psi_m(P)}\qquad(P\in E_j[90],\,P\ne0).
                                                                    \tag{3}
$$
Indeed $\psi_m$ is a constant times $\sigma(mz)/\sigma(z)^{m^2}$, and $m^2\zeta(z)-m\zeta(mz)$ has the same expression with reduced zeta functions. Since $[m]P=P$ the factor on the left is $m^2-m$. The denominator in (3) is nonzero because $(91,90)=1$.

At a fixed marked point, successive coefficient derivatives in the first argument use the polynomial derivation
$$
                 \partial x=2y,\qquad \partial y=3x^2,\qquad
                 \partial a=-x.
$$
The last relation differentiates the translated germ with the antiholomorphic correction held fixed. The coefficients $k![w^k]w/\sigma(w)$ on $E_j$ are rational. The coefficient recurrence (4) of the marked diagonal calculation therefore gives $J_{j,n}(P)\in\mathbf Q(P)$, equivariantly in Galois, for every fixed $n$. It also gives $J_{j,n}([\zeta]P)=\zeta^{-(2n+1)}J_{j,n}(P)$ for $\zeta\in\mu_6$, either by homothety of the Kronecker function or by the weights of $a,x,y$ and $\partial$.

The field of the marks is the same for both curves. At an unramified prime ideal away from $90$, the action of arithmetic Frobenius on $E_j[90]$ is multiplication by $\phi_j(\mathfrak l)$ modulo $90$. Using the inverse Frobenius convention just inverts the image. Since the class number is one, the Artin image of $(a)$ is
$$
                a\epsilon_j(a)\bmod90 .
$$
This homomorphism on $(\mathcal O/90)^\times$ has image $\ker\epsilon_j$ and kernel $\mu_6$. Every residue prime to $90$ is represented by a principal ideal prime to $90$, so the image is exact. The Artin kernel on ideals consists of those admitting a generator congruent to one modulo $90$. By ray class reciprocity the resulting field $F=K(E_j[90])=K(T_j)$ is the ray class field of modulus $(90)$ in both cases. Here one point suffices since $T_j$ generates the $\mathcal O/90$-module and all CM endomorphisms are defined over $K$. The degree is
$$
       [F:K]=\frac{90^2}{6}(1-1/4)(1-1/3)(1-1/25)=648.
$$
In particular $F/\mathbf Q$ has degree $1296$.

Every unit residue is uniquely $\zeta h$ with $h\in\ker\epsilon_j$, $\zeta\in\mu_6$. In (2) the factor $\epsilon_j(\zeta h)^{-1}=\zeta$ cancels the homothety factor $\zeta^{-(2n+1)}=\zeta^{-1}$. Thus
$$
                 H_j(n)=6\operatorname{Tr}_{F/K}J_{j,n}(T_j)\in K .
                                                                    \tag{4}
$$
This determines the field of the complete weighted sum independently of the coefficient field of a single torsion evaluation.

## The real factor and its exact trace

With the positive real choices $\tau_j^6=j$ put $u=\tau_C/\tau_R=1/\sqrt[3]{5}$. The map $h:R\to C$, $(x,y)\mapsto(u^2x,u^3y)$, carries $T_R$ to $T_C$ since $\Omega_C=u^{-1}\Omega_R$. Both coordinates of $T_R$ are nonzero: $T_R$ is primitive of order $90$, whereas $y=0$ gives two-torsion and $x=0$ gives three-torsion. Comparing the coordinates of $T_C$ and $T_R$ gives $u^2,u^3$, hence $u$, in $F$.

The real normalization takes $\delta\Omega_1>0$ and $\Omega_j=\tau_j^{-1}\Omega_1$. Therefore the $T_j$ are anti-real, meaning $\overline{T_j}=-T_j$. The rational formula for $J_{j,n}$ and its odd homothety at $-1$ show that both members of (4) are purely imaginary for these marks. In particular $H_C(6)/H_R(0)$ is rational. The ratio is positive. The two nonzero primitive central $L$-values have positive ratio by Yang's Hermite norm formula, $f=90$ is positive real, and $\Omega_C^{12}$ and $\Omega_R/\Omega_C$ are positive real. Nonvanishing here uses $u_{C,6}=35\cdot6!$ and the rank-zero reference at weight zero.

The squared Hermite formula in the degree-$90$ frame now gives
$$
       q=\frac{A_C}{A_R}
        =\frac{90^6}{225^2(35\cdot6!)^2}\frac{H_C(6)}{H_R(0)}.
                                                                    \tag{5}
$$
Indeed $B_{225,90}^6=225^2/90^6$, and $u_{R,0}=1$. Both $A_j$ stay the same on pulling the two sections back by $[2]$: their $n$th derivatives acquire $2^n$ while $B_{j,360}=B_{j,90}/4$. The common scalar is $(A_C/A_R)u^{-1}$, proving (1). Rescaling the target by a nonzero rational number $c$ would multiply $q$ by $c^{-2}$.

For a formula without a Betti period in its input, work on $R$ and choose any $\mathcal O/90$-generator $T$ of $R[90]$ satisfying $\bar T=-T$. Such points exist by the original CM marking. An alternative is to find them among the roots of the ordinary $90$-division equations by checking the conjugation condition and primitivity as an $\mathcal O$-module. Define $a(T)$ by (3). In the following formula form all indicated derivatives in the polynomial ring in $x,y,a$ first and only then evaluate at $T$. Write $c_R=5625$ and put
$$
 \mathcal J(T)=
       \left.\frac17\,\partial^6
             \big((\partial+a)^7(1)-24c_R a\big)\right|_{x(T),y(T),a(T)}.
                                                                    \tag{6}
$$
This equals $J_{R,6}(T)$. To check the coefficient, the Weierstrass equation has $g_3=-4c_R$, so $\sigma(w)=w+c_R w^7/210+O(w^{13})$ and $6![w^6]w/\sigma(w)=-24c_R/7$. In (4) of the marked coefficient recurrence the only contributions use indices zero and six. This gives $(\partial+a)^7(1)/7-24c_R a/7$ before the six first-variable derivatives. Under $h$ the quantities $a,x,y$ have weights $1,2,3$ with multiplier $u$, and $\partial$ raises this weight by one. Equivalently the reduced Kronecker function has weight one before differentiation. Consequently $J_{C,6}(hT)=u^{13}\mathcal J(T)$.

The following single-field rational expression determines $q$ exactly:
$$
 \boxed{\displaystyle
     q=\frac{90^6}{225^2(35\cdot6!)^2}\,
       \frac{\operatorname{Tr}_{F/\mathbf Q}
                      \big(\delta\,u^{13}\mathcal J(T)\big)}
            {\operatorname{Tr}_{F/\mathbf Q}
                      \big(\delta\,a(T)\big)} .}                     \tag{7}
$$
For $T=T_R$, (4) and (5) prove (7), since multiplying either purely imaginary relative trace by $\delta$ puts it in $\mathbf Q$ and absolute trace then multiplies it by two. The denominator is nonzero by $H_R(0)\ne0$.

To see that any of the stated $T$ give exactly the same rational result, write $T=[b]T_R$. Conjugation on the original generator is $-1$, so the anti-real condition reads $b\equiv\bar b\bmod90$. Writing $b=a+k\omega$ with $\omega=(-1+\delta)/2$, this says $k\delta\in90\mathcal O$. Since $\delta=1+2\omega$, it forces $90\mid k$. Thus $b$ is a rational unit residue. On rational integers prime to $90$ the two old characters coincide: at a split rational prime the product of the two conjugate Hecke values is the positive norm, and at an inert rational prime the common arithmetic value is minus the prime. Hence both restrictions are the quadratic character of $K/\mathbf Q$. For a general unit $b$ the relative trace of $J_{j,n}([b]T_j)$ changes from that at $T_j$ by $\epsilon_j(b)^{2n+1}$, since $b\epsilon_j(b)$ already belongs to the Artin group. Here both of these factors are the same rational sign. They cancel from (7).

The real cubic in (1) comes entirely from the global sextic twist after the rational CM traces are taken. In the chosen coordinates $\kappa^3=5q^3\in\mathbf Q$, and the two calibrated analytic quotients at ordinary and inert primes both use this same positive real embedding.

## A finite theta norm for the same constant

There is also a formula symmetric in the two sections. Give the common degree-$D$ line its translation-invariant curvature metric, normalized at the rigidified origin, and use Haar measure on the complex elliptic curve for the section norm. Then
$$
   \kappa=\frac{\|s_R\|^2}{\|s_C\|^2}
    =\frac{\sum_{P\in E_1[D]}|(\widetilde T_P s_R)(0)|^2}
           {\sum_{P\in E_1[D]}|(\widetilde T_P s_C)(0)|^2}.         \tag{8}
$$
Here $\widetilde T_P$ is any finite-order lift of $P$ in the theta group of the common line, and the same rigidified norm is used in the origin fiber. Such lifts exist algebraically and preserve the metric: the translate-to-original metric ratio is a positive constant on the compact curve and its finite power is one. Other finite-order lifts multiply these values by roots of unity.

For the first equality, normalize each actual finite old wave to have norm one before the Hermite transform. In [Yang, Theorems 1.11, 2.6 and 2.15, in particular (1.16) and (2.19)](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf), the two primitive characters have the same nonsplit ramified support and no split ramified prime. Their local correction products and archimedean factors at a common Hermite weight are equal. The two normalized old waves therefore have the same constant relating the primitive value to the square of the original Hermite reading. The theta transform of these two unit waves has the same section norm as well. To see the latter directly, take a common rational support $M^{-1}\mathbf Z$ and period $B\mathbf Z$ for both finite waves. In the real generating chart the terms are
$$
         e^{-X^2/(8\pi_{\mathbf R})}
           a(t)e^{-\pi_{\mathbf R}s^2t^2+stX}.
$$
In the squared norm integrate first over the imaginary period $2\pi_{\mathbf R}M/s$ to eliminate every cross term with different $t$. The real-period integral over $2\pi_{\mathbf R}sB$, after summing $t$ in each $B\mathbf Z$-coset, is the same full Gaussian integral. Thus the norm is one common multiple of $\sum_{t\bmod B}|a(t)|^2$, proportional to the squared finite Haar norm. Passage to a common cover and then the common $E_1$ chart changes both norms by the same factor. Rescaling each transformed unit wave to $s_j$ multiplies its squared section norm by the squared absolute scalar, and divides $J_j$ of the matched inert comparison by that same squared scalar. The use of a common real Hermite variable and real section normalizations makes the relative square positive. This proves $\kappa=J_C/J_R=\|s_R\|^2/\|s_C\|^2$.

Finally the sum of the rank-one Hermitian forms $s\mapsto|(\widetilde T_Ps)(0)|^2$ is invariant under the full finite Heisenberg group. Its representation on the space of sections of a degree-$D$ line on an elliptic curve is irreducible, as is seen from the cyclic shift and the $D$ different clock characters of a theta basis. The summed form is nonzero since this line is generated by global sections. It is thus a positive multiple of the chosen section norm. The multiple cancels from (8).
