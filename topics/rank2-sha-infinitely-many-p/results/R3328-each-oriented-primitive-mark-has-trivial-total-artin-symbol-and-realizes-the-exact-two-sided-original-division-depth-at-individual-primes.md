# R3328 — Each oriented primitive mark has trivial total Artin symbol and realizes the exact two-sided original division depth at individual primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-each-oriented-primitive-mark-has-trivial-total-artin-symbol-and-realizes-the-exact-two-sided-original-division-depth-at-individual-primes.md)。以下保留全部证明正文。

# Each oriented primitive mark has trivial total Artin symbol and realizes the exact two-sided original division depth at individual primes

Use the ordinary study prime $p$, $N=p^b$, $F=L_b$, $M=K(A[7])$ and $C=FM$ of the [complete primitive divisor theorem](../notes/2026-12-13-the-complete-primitive-reduction-divisor-of-the-original-heegner-point-has-trivial-two-sided-cm-artin-symbol-at-the-entire-predicted-depth.md). Write $Y=Y_b$ for the genuine integral Stickelberger point and $K=\mathbf Q(\sqrt{-3})$. The faithful occupied shell of the [original numerator](../notes/2026-12-13-every-integral-lift-of-the-fixed-curve-stickelberger-division-has-large-fourier-mass-on-each-genuinely-occupied-conductor-shell.md) gives nontorsion. Put $D=C(A[p^e])$, $D^+=C(A[p^{e+b}])$ and choose **one** $\mathcal O_K/p^e$-generator $T$ of $A[p^e]$ over $D$, with its sign fixed.

* For every $e\ge1$ and nontorsion $W=Y+[p^b]R$ with $R\in A(F)$, the full denominator away from $p$ of the single true difference $W-T$ in good models over $D$ has trivial Artin symbol in $D^+/D$. This holds separately for every $T$.
* For $e\ge b$, every prescribed $T$ also has a positive-density supply of individual rational split primes with the following exact behavior. Let $d_1,d_2$ be the two actual CM division depths of $Y$ in $A(F)$ at the two primes $\pi,\bar\pi$ over $p$. The two Frobenius coordinates at a suitable mark over such a prime $q$ satisfy
$$
 v_p(g_i-1)=e+d_i,\quad i=1,2.                                          \tag{1}
$$
The $p$-primary projection of $\bar Y$ equals the reduction of $T$ with its specified sign and its specified two coordinates. There is an ordinary integer $m=m(q)\equiv1\bmod p^{\max(e,b)}$ such that $W=[m]Y$ itself reduces to $T$. Thus $W$ lies in the same original global congruence class. The primes $q$ split completely in $D$. The density assertion can equivalently be read as positive lower density of rational primes admitting a mark; the underlying finite Frobenius condition gives a Chebotarev set.
* If $\min(d_1,d_2)<b$, the selected individual primes have nonidentity Artin symbol in $D^+/D$ in every prescribed oriented test, as $W$ varies through the stated multiples. In the globally $p^b$-divisible case every individual prime occurring in every such test splits in $D^+$, since a $p^b$-th root reduces to a full generator at depth $e+b$. The [exact native division theorem](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md) gives $\min(b,d_1,d_2)=\min(b,e_p+\ell\Sha(A/\mathbf Q)[p^\infty]/2)$. For a fixed study prime the conductor can therefore expose finite usual primary on every label. No positive lower density as the study prime varies is asserted.

## Cancellation for an individual oriented label

Let $\mathcal B$ be the orbit of $T$ under $G_C$. Its elements are full generators. It contains $-T$. Indeed $M/K$ is unramified at the ordinary primes over $p$ for sufficiently large $p$. Inertia at those two places on $T_pA$ gives separately $(\mathbf Z_p^\times,1)$ and $(1,\mathbf Z_p^\times)$, since the nontrivial inertia character is the cyclotomic character of $\mathbf Q_p$. Both inertia images fix $M$. Over $C$ their products therefore realize all pairs whose ratio is one modulo $p^b$, including the entire scalar group. In particular
$$
                 v_p(B)\ge e-1,\qquad B=\#\mathcal B,                    \tag{2}
$$
because the principal scalar units modulo $p^e$ act freely on the full generators. Put $f_{\mathcal B}(x)=\prod_{\{S,-S\}\subset\mathcal B}(x-x(S))$, with one factor for each pair. Define $\mathcal I_{\mathcal B}(W)$ over $C$ by taking just those good places away from $p$ where $\bar W$ is the reduction of an element of $\mathcal B$, with its intersection multiplicity.

The local formulas in the complete primitive divisor theorem apply with $B$ in place of $(p-1)^2p^{2e-2}$. At a good place $w\nmid p$ the formula follows by the simple zero sections. At $v\mid p$ the new numerator of $f_{\mathcal B}([p^b]U)$ has precisely the lifts of the points in $\mathcal B$ under $[p^b]$, again full generators at depth $e+b$. Its denominator is $\psi_{p^b}(U)^B$, by the divisors and matching leading coefficients at the origin. Every irreducible root-field norm in the numerator has zero CM logarithm modulo $p^{e+b}$ in each coordinate. The same two integral ordinary heights $H$ of $W$ lie in $p^{b+1}\mathbf Z_p$ by its genuine nonquadratic Galois character modulo $p^b$. Write $s_v$ for the local sigma term and choose the known local roots $[p^b]U_v=W$ at $p$. For either coordinate with Frobenius weights $\ell_w$, this gives
$$
 \sum_w\operatorname{ord}_w(\mathcal I_{\mathcal B}(W))\ell_w
   \equiv-BH(W)+Bp^{2b}\sum_{v\mid p}s_v(U_v)
   \equiv0\pmod{p^{e+b}}.
$$
Both terms have the needed precision by (2) and $s_v(U_v)\in p\mathbf Z_p$. Every appearing Frobenius fixes a full $p^e$-generator, so the determinant and the separate coordinate Teichmüller parts are already one. The Artin symbol of this one orbit over $C$ is consequently one.

Every prime of $\mathcal I_{\mathcal B}(W)$ splits completely in $D/C$, because a full generator determines the entire CM module. The action of $\operatorname{Gal}(D/C)$ on $\mathcal B$ is simply transitive. Among the primes over a contributing $w$, exactly one has $\bar W=\bar T$, including sign. At it the intersection of $W$ with $T$ equals that of $[p^e]W$ with zero, since the multiplication map is étale. Hence the norm to $C$ of the good-model denominator ideal away from $p$ of $W-T$ is exactly $\mathcal I_{\mathcal B}(W)$. Artin reciprocity for the tower identifies its Artin symbol in $D^+/D$ with the symbol just computed in $\operatorname{Gal}(D^+/C)$. This proves the first assertion.

## Simultaneous sharpness at individual primes

The PID $\mathcal O_K$ supplies $\alpha\in\mathcal O_K$ with ideal $\pi^{d_1}\bar\pi^{d_2}$ and $S\in A(F)$ such that $Y=[\alpha]S$. Indeed the two primary divisibilities combine by coprimality. The remaining point $S$ is primitive at each of the two primes. We have $[C:F]\mid36$ and $p$ is sufficiently large, so restriction to $C$ preserves this primitivity by trace. Fix integral Tate bases in the two directions and write $T_i=\tau_i/p^e\bmod\mathbf Z_p$ with $\tau_i\in\mathbf Z_p^\times$.

Over $C$ consider the affine Galois action on a compatible system of $p$-power division points of $S$, with translation module $V=T_pA=\mathbf Z_p^2$. Let $G$ be the linear image and $H\subset V$ the translation subgroup over $C(A[p^\infty])$. Each coordinate of $H$ surjects modulo $p$. If one were zero modulo $p$, the Kummer class for the corresponding CM prime division of $S$ would restrict to zero on the full torsion field. Its class would inflate from $H^1(G,A[\pi_i])=0$, since the central scalar $-1$ acts as minus one on the coefficients and $p$ is odd. Kummer injectivity contradicts primitivity. A group surjecting modulo $p$ in each of two coordinates contains an element $h$ with both coordinates units: its image is an $\mathbf F_p$-space and a union of its two proper coordinate kernels cannot cover it.

Choose an affine lift of the scalar $-1$. It has an integral fixed origin because two is a unit. In these origins $(-1,0)$ belongs to the affine image. For any lift $(g,a)$ of $g\in G$, conjugacy by this element gives $(g,-a)$, since the linear group is abelian. Hence $2a\in H$, and therefore $a\in H$ as $H$ is a closed $\mathbf Z_p$-submodule. In particular $(g,0)$ is in the image for every $g$. Every pair $(g,h)$ with the one chosen $h$ is now available.

Prescribe the two independent linear coordinates by
$$
                      g_i=1+\frac{p^e\alpha_i h_i}{\tau_i},
$$
where $\alpha_i$ is the $i$th CM embedding. Since $e\ge b$ they lie in $(1+p^b\mathbf Z_p)^2\subset G$ and give (1). For a good, unramified finite-field Frobenius with affine action $(g,h)$, the $p$-primary reduction of $S$ corresponds in $(\mathbf Q_p/\mathbf Z_p)^2$ to $(g-1)^{-1}h\bmod V$. To check this formula, a torsion coordinate represented by $z\in\mathbf Q_p^2$ has Kummer coordinate $(g-1)z$ in $V/(g-1)V$. The prime-to-$p$ component of a finite point has zero Kummer image. Altering the origins by an integral vector changes $z$ by an integral vector. Multiplying by $\alpha$ now gives exactly $(\tau_i/p^e)_i$ for the $p$-component of $Y$.

Only a finite Frobenius congruence has been imposed. For example it suffices to preserve each $g_i$ modulo $p^{2e+d_i}$ and each $h_i$ modulo $p^e$. Chebotarev in a finite division and Kummer layer over $C$, choosing the prime upstairs to give the specified Frobenius, gives positive density. Prime ideals of $C$ of rational residue degree greater than one have density zero. Also $C/\mathbf Q$ is Galois. Thus a positive proportion of rational primes admit the asserted marks; the same finite condition can be put in a normal closure over $\mathbf Q$. Each splits in $D$ because $g\equiv1\bmod p^e$ and the projective and fixed good-model fields are already split. Finally choose $m\equiv1\bmod p^{\max(e,b)}$ and zero modulo the order of the prime-to-$p$ component of this reduction of $Y$. This is ordinary CRT and gives the exact oriented reduction $[m]\bar Y=\bar T$. The factor $m$ may depend on the auxiliary prime. At fixed $W,T$ there are only finitely many denominator primes.
