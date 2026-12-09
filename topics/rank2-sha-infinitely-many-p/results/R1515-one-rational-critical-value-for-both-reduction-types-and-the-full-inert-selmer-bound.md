# R1515 — 同一个有理临界值在两种约化下的通常Sha判据

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-one-coates-liang-sujatha-critical-value-at-both-reduction-types-of-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# The Coates–Liang–Sujatha critical value at ordinary and supersingular primes of the curve with coefficient 225

Let $E/\mathbf Q$ be $y^2=x^3+225$, let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and use the differential $dx/(2y)$. Write its period lattice as $\Omega\mathcal O_K$ with $\Omega$ purely imaginary, and let $\Omega^+$ be its smallest positive real period. Let $\psi$ be the arithmetic Grossencharacter of $E/K$, of conductor $(90)$. For each prime $p>11$ put
$$
 c_p^+=(\Omega^+)^{-p}L(\bar\psi^p,p),\qquad
 W_p=(90/\Omega)^pL^{(90)}(\bar\psi^p,p).
$$
The Euler product is absolutely convergent and nonzero. The result uses the *same* $c_p^+\in\mathbf Q^\times$ at the two reduction types. If $p$ is inert, then
$$
 v_p(c_p^+)\ \ge\ 2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p].          \tag{1}
$$
In particular $v_p(c_p^+)\le3$ implies $\Sha(E/\mathbf Q)[p^\infty]=0$ for an inert prime. For a split prime, the same inequality $v_p(c_p^+)\le3$ implies finiteness of the full usual primary group, and $v_p(c_p^+)=2$ implies its vanishing. The split implications are [Coates–Liang–Sujatha I, (18)–(20) and Theorem 2.2](https://arxiv.org/pdf/0901.3832#page=5). We prove (1) with the original supersingular Coleman module and give one fixed rational derivative sequence for both reductions.

## A row on the original integral tensor product

Suppose $p$ is inert, put $F=K_p$, $\mathcal O=\mathcal O_F$, $k=\mathcal O/p=\mathbf F_{p^2}$ and $q=p^2$. Use the Honda coordinate $T$ of the $[-p]$ formal group, normalized by $dz=dx/(2y)$, with $z=\ell(T)=T-T^q/p+\cdots$. The integral strict change from the Néron parameter was recalled in [the pure holomorphic comparison](../notes/2026-12-09-pure-holomorphic-values-from-the-actual-local-elliptic-unit-and-two-finite-sums-over-its-original-marks.md). Write $D=d/dz$ and $[v]$ for formal multiplication by $v\in\mathcal O$. In particular $d\ell/dT\equiv1\bmod p$.

Take the actual local module $U^*=(\varprojlim U_n\otimes_{\mathbf Z_p}\operatorname{Hom}_{\mathcal O}(T_{-p},\mathcal O))^\Delta$ of Burungale–Kobayashi–Ota, where the transition maps on local principal units are norms, the torsion fields are those of this Lubin–Tate group and $\Delta=\mu_{q-1}$. Fix a dual division generator $t^\vee$ and the corresponding compatible division points. The module is free of rank two over $\mathcal O[[1+p\mathcal O]]$. The Coleman series $f_\epsilon$ of a raw sequence of units $\epsilon$ has coefficients in $\mathcal O$. Let $B_\epsilon=D\log f_\epsilon$; it is integral. In this section an overline on a value in $\mathcal O$ means the nonidentity automorphism of $F/\mathbf Q_p$. Define the additive row on raw units by
$$
 c(\epsilon)=[z^{p-1}]B_\epsilon(\ell^{-1}(z))
             =[T^{p-1}]B_\epsilon(T).
$$
The equality holds in characteristic zero since $\ell^{-1}(z)=z+O(z^q)$. The following integral congruence holds for *every* such unit:
$$
                 \overline{c(\epsilon)}\equiv B_\epsilon(0)\pmod p.   \tag{2}
$$
In fact $B_\epsilon\bmod p=f_\epsilon'(T)/f_\epsilon(T)\bmod p$. Write the reduced unit after removing its constant as $\prod_{m\ge1}(1-r_mT^m)$ in $k[[T]]$, which exists successively by degree. The logarithmic derivative at degree $p-1$ only involves $m=1,p$, with the $m=p$ summand zero in $k$. Its value is $-r_1^p$ and the constant of the logarithmic derivative is $-r_1$. Coefficient conjugation on $\mathcal O$ induces the $p$th power on $k$. Its square on this residue field is the identity. The argument uses the coefficient field of the original Coleman series.

On the displayed $\mathbf Z_p$-tensor product use
$$
           \epsilon\otimes a t^\vee\longmapsto
                  a\,\overline{c(\epsilon)}\qquad (a\in\mathcal O).   \tag{3}
$$
The tensor map is well-defined and $\mathcal O$-linear because the scalar acts on the second factor. The bottom row in the same convention is $\epsilon\otimes a t^\vee\mapsto aB_\epsilon(0)$. By (2) the two rows coincide modulo $p$ on the whole module. If $g_v$ has division character $v$, Coleman equivariance gives $B_{g_v\epsilon}(T)=vB_\epsilon([v]T)$; $g_v$ acts on $t^\vee$ by $v^{-1}$. Thus (3) has exact specialization character
$$
                          \lambda(v)=\bar v^p/v .
$$
It is one on $\Delta$, since $\bar v=v^p$ there, and is one modulo $p$ on principal units. Applying the tame norm to a raw tensor before (3) multiplies the output by $q-1$. In the conjugate identification of the global CM representation the character and the coefficient row are both transported by the same coefficient conjugation; the valuations and (2) are preserved. Changing the compatible division generator multiplies the specialized row by a unit. These facts pertain to the original integral representation. The character used in the earlier two-variable specialization had a different exponent direction. [BKO, §2, definitions of the twisted local units and the Coates–Wiles homomorphisms](https://doi.org/10.1017/S147474802300021X)

## The global Euler system and the specialization at this character

Use the globally marked Robert unit smoothed by $\beta=11$. The old component runs through $\mathcal A=(\ker\eta)\Omega/90$, where $\psi((a))=a\eta(a)$ on principal ideals coprime to $90$. This orbit contains 648 points. At the chosen completion the raw Coleman product, up to a constant, is $\prod_{A\in\mathcal A}{}_\beta\theta(A-P)^{-1}$. Norm from the old conductor, the arithmetic twist by $\bar\psi_p^{-1}$ and the primitive Betti basis are as in [the integral determinant specialization](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md), in its discussion following (7). In particular one first takes the raw logarithmic derivative, then evaluates the row on the twisted tensor and its tame norm. For an even index $j>0$ the logarithmic derivative at order $j$ in the $z$ coordinate equals
$$
 (\beta^2+\beta^{j+1})\sum_{A\in\mathcal A}[z^j]\zeta(z_A+z).
$$
Indeed $D\log{}_\beta\theta=\beta^2E_1^*(z)-\beta E_1^*(\beta z)$, the nonholomorphic linear terms cancel, and $\beta\mathcal A=-\mathcal A$. The substitution $-z$ preserves an even coefficient. At $j=p-1$ the smoothing factor reduces to $132\bmod p$. The derivative of the completed zeta value on the translate uses the fixed marking $z_A$; constant corrections do not affect this degree. Absolute convergence gives
$$
 \sum_{A\in\mathcal A}[z^{p-1}]\zeta(z_A+z)
   =\sum_{A\in\mathcal A}\sum_{\nu\in\Omega\mathcal O_K}(z_A+\nu)^{-p}
   =(90/\Omega)^p L^{(90)}(\bar\psi^p,p)=W_p.                        \tag{4}
$$
Each ideal prime to $90$ has exactly one generator in the residue group $\ker\eta$, its $\psi$-value. On the real complex argument $p$ its inverse $p$th power gives precisely the Euler-series summand. There is no factor six in (4). Thus (3) on the original global class evaluates to $W_p$ or its conjugate times a $p$-unit. In particular projecting a scalar series to exponents divisible by $q-1$ before taking (3) would lose this coefficient.

For clarity, at each precision $p^e$ take the finite quotient of $1+p\mathcal O$ cut out by (3)'s character modulo $p^e$ and let $R$ be its group ring over $\mathcal O/p^e$. This is a subextension of the original two-variable principal-unit tower with both local directions allowed. The full integral determinant construction cited above applies with the same set of bad and auxiliary primes $2,3,5,11,p$, with its hypotheses verified there for $p>11$. In its global two-term complex $R^{d+1}\xrightarrow{M}R^d$ the actual Euler-system column is an integral multiple of the signed maximal minors of $M$. Local restriction at $p$ is represented in degree one by $L:R^{d+1}\to R^2$. Choose a free local Iwasawa basis. Lift the two specialized entries of (3) as constants to an $R$-row $\rho$. At specialization this is (3), by its full equivariance. At augmentation modulo $p$ it is the bottom primitive Bloch–Kato row by (2), so the usual finite Kummer classes are in its kernel. This normalization of the bottom row uses $E(F)[p]=0$ and the local Coleman comparison in the cited proof. Both assertions hold on the two basis vectors and therefore on the indicated modules.

The evaluated Euler system is an integral multiple of the specialization of $\det(M;\rho L)$. After reduction modulo $p$ the specialization agrees with augmentation. Its square matrix has nullity at least $\dim_k\operatorname{Sel}_p(E/K)$ on the bottom coefficients; away from $p$ this is the same global complex and the same local conditions as in the determinant calculation. Restriction to $K$ and plus/minus decomposition for its quadratic Galois group give $\dim_k\operatorname{Sel}_p(E/K)=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Indeed the rational quadratic twist by $K$ is $3$-isogenous to $E$, so each sign has the same $\mathbf F_p$-dimension, and $[k:\mathbf F_p]=2$. The Mordell–Weil rank is two, hence this dimension is $2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$. A square integral lift of a matrix with nullity $h$ modulo $p$ has determinant divisible by $p^h$; the corresponding assertion modulo $p^e$ uses $\min(h,e)$. Letting $e$ exceed $h$ and using (4) proves the inert bound on $v_p(W_p)$. This argument allows divisible elements and the entire finite part of the primary group.

## One rational sequence and the ordinary comparison

For every odd $n\ge3$ define
$$
                  T_n=\delta^{-1}\sum_{A\in\mathcal A}D^{n-2}x(A).
                                                                         \tag{5}
$$
It lies in $\mathbf Z[1/30]$. To check this take $D=2y\partial_x+3x^2\partial_y$ on the displayed integral equation. The coordinates of the nonzero order-$90$ points are integral away from $30$ by good reduction and injectivity on prime-to-residue-characteristic torsion. The orbit is Galois-stable over $K$. Conjugation takes $\mathcal A$ to $-\mathcal A$, since $\Omega$ is purely imaginary and $\ker\eta$ is stable under conjugation. The differential operator applied $n-2$ times to the even function $x$ gives an odd function. Thus the sum belongs to $\delta\mathbf Q$, as asserted. From $\zeta'=-x$ and (4) the exact equality at primes of both reduction types is
$$
                       W_p=-\frac{\delta T_p}{(p-1)!}.                \tag{6}
$$
In the lattice expression no prime-to-$90$ ideals require any auxiliary deletion. The finite characters on the old inertia groups take values in $\mu_6$, and raising them to the power $p$ preserves their kernels for $p>3$. Consequently $\bar\psi^p$ still has conductor $(90)$, and its primitive and $(90)$-imprimitive $L$-functions agree. The intersection of $\mathcal O_K$ with the pure imaginary line is $\delta\mathbf Z$. With our choice of $\Omega$ this gives $\Omega^+/\Omega=\pm\delta$; any conversion to a minimal Néron equation of this curve multiplies the differential by a fixed rational number supported on $2,3,5$. It follows that $W_p=(90\Omega^+/\Omega)^p c_p^+$ and $v_p(W_p)=v_p(c_p^+)=v_p(T_p)$. The reality of the Hecke value follows by conjugating ideals, so the normalized $c_p^+$ is rational, also directly by (5)–(6). The root number is positive and the algebraic rank is two, which gives the analytic parity hypothesis in the quoted ordinary theorem. At a split prime $p>11$ the reduction is nonanomalous because it has the rational point $(0,15)$ of order three, and by Hasse's bound the only possible positive multiple of $p$ in the point-count interval is $p$. Restriction from $\mathbf Q$ to $K$ is injective on the usual $p$-primary group by corestriction. This gives the stated split conclusions. At an inert prime the dimension of $\Sha(E/\mathbf Q)[p]$ is even: the divisible corank is even by the rational parity theorem, and the finite quotient has paired elementary factors by Cassels–Tate. Thus (1) gives the stated vanishing. [Dokchitser–Dokchitser, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf)

A short expression for the new inert row uses only the physical marks and their coordinates. Put $w=x^{-1/2}\sim z$, $t=w^6$, $D_0(t)=(1+225t)^{-1/2}$, $z=wV(t)$ with $V(0)=1$ and $dz/dw=D_0(t)$. In the scalar zeta translate keep the exponents in $w$ congruent to $p-1=4\bmod6$. The addition formula gives exactly $-x_Ay_Aw^4/(1-x_A^3t)$, since $\zeta(z)$ and the terms with a factor $y(P)$ have odd degrees. As $V$ only uses multiples of six, changing variables in the residue $[z^{p-1}]$ gives
$$
 W_p=-[t^{(p+1)/6-1}]\,D_0(t)V(t)^{-p}
                    \sum_{A\in\mathcal A}\frac{x_Ay_A}{1-x_A^3t}.    \tag{7}
$$
Here $p>11$ is inert. All coefficients needed from $V$ have denominator prime to $p$: in $[t^i]V=\binom{-1/2}{i}225^i/(6i+1)$ the largest $6i+1$ required is $p-4$.

## A size bound from the other supersingular primes

The same identification also allows the numerical-dimension bound
$$
 \dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\ \le\
               p/2+O_E(p/\log p)-2
$$
at inert primes. Let $P(p)=\prod_{\ell\le p,\ \ell\ \mathrm{good\ inert}}\ell^{\lfloor p\ell/(\ell^2-1)\rfloor-1}$, omitting the fixed bad primes. The Katz divisibility theorem of Coates–Liang–Sujatha II applies for each such $\ell$: its exception $p\equiv1+\ell\bmod\ell^2-1$ is impossible for $p,\ell$ odd by parity. At $\ell=p$ the displayed exponent is zero. The derivative trace makes $C^p(p-1)!\,c_p^+$ an integer for a fixed $C$ supported on the fixed bad primes, after increasing $C$ if necessary. For instance a common bad denominator for the finitely many values of $x,y$ at the marks suffices to an exponential power, since $D$ increases the pole weight of the polynomials by one. After the fixed scaling, the integer divided by $P(p)$ remains a nonzero integer. Absolute convergence bounds its archimedean absolute value before this division by $C_1^p (p-1)!$. The authors' Lemma 3.1 gives $P(p)\ge p^{p/2}/C_2^p$. Taking sizes and observing that $p\nmid P(p)$ gives $v_p(c_p^+)\le p/2+O_E(p/\log p)$. Combine with (1). This bound concerns the complete first $p$-torsion, including the contribution of a finite primary group. It gives no bounded upper estimate for the valuation in (6) on an infinite set of primes. [Coates–Liang–Sujatha II, Theorem 2.1, Lemma 3.1 and (56)–(57)](https://arxiv.org/pdf/1005.4206)
