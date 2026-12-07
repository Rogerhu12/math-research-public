# R1229 — 固定原 CM 有理函数的四个系数判定惰性 plus 二次首项

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

**状态：完整原 signed 插值、野迹下降、严格误差控制、四项系数公式与通常 Sha 推论均已证明并独立核验。无穷多个惰性素数处的四项非零尚未证明，主目标未完成。**

对固定 $E:y^2=x^3+17$ 或 $E:y^2=x^3+39x$，取下文未平滑的原导子函数 $G_{\rm native}\in K(X)$。在每个允许的惰性素数 $p\ge5$，令 $q=p^2$，并用原椭圆形式群的严格 Lubin–Tate 坐标
$$
[-p]Y=Y^q-pY,\qquad
G_{\rm native}(P(Y))=\sum c_nY^n,\qquad
g_i=\overline{c_{(i+1)(q-1)}} .
$$
则
$$
\boxed{\quad
[T^2]L_p^+(E,T)\in\mathbf Z_p^\times
\ \Longleftrightarrow\
B_p:=g_{2p}+2g_{p+1}+g_2+2g_1\ne0 .
\quad}
$$
同时 $g_0=0$、$g_p+g_1=0$。在此非零条件下，整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；事实上它为零，文末给出所用的整模论证。这里不把通常 Selmer 群换成相对群，也不使用猜想的 supersingular 高度首项式。

下文保留原平滑推导，再证明可直接取固定未平滑函数，因而两个路线给的是同一个原 signed 首位。$G_{\rm native}$ 固定不随 $p$ 变，但它的 Lubin–Tate 坐标以及这四个下标随 $p$ 变。

Let $K=\mathbf Q(i)$ or $\mathbf Q(\sqrt{-3})$, with integers $\mathcal O$. Let $E/\mathbf Q$ have CM by $\mathcal O$ and rank at least two. Examples in the topic are $y^2=x^3+39x$ and $y^2=x^3+17$. Fix the CM type of the complex uniformization $E(\mathbf C)=\mathbf C/(\Omega\mathcal O)$ for the Néron differential. At sufficiently large inert primes $p$ of good reduction this note gives a first-digit test for the original cyclotomic plus function. We use $p\ge5$ and specify the fixed exclusions below. Write $q=p^2$.

Let $(f)$ be the conductor of the Grössencharacter $\psi$, with $\psi((u))=\epsilon(u)u$ for $u$ coprime to $f$. The finite character $\epsilon$ has values in $\mathcal O^\times$. Both examples have nontrivial conductor. Choose an odd integer $m>1$ with $m\equiv1\bmod f$ and fix it. For the division polynomial $\psi_m$ of $E$ put
$$
 D=\frac{d}{dz},\qquad F_m=-D\log\psi_m,\qquad
 G(P)=\sum_{b\in(\mathcal O/f)^\times}
         \overline{\epsilon(b)} F_m(T_b+P),\qquad
 T_b=\Omega b/f\bmod\Omega\mathcal O.
$$
In particular $G$ is fixed. We work over the fixed field of its marked conductor torsion and coefficients, unramified locally at all sufficiently large $p$. Exclude primes dividing $6m(m-1)N(f)$ and those needed in the minimal equation, the period ratio below or these fixed rational functions. The expansions about $T_b$ are integral. The function $\psi_m$ has divisor supported on $E[m]$, and $T_b$ is nonzero of conductor $f$ prime to $m$; their reductions are disjoint at such $p$.

At the chosen inert prime write $\widehat E$ in the strict Lubin–Tate coordinate $Y$ for $[-p]Y=Y^q-pY$, starting with the local parameter $-x_E/y_E$ of the minimal short model or a parameter normalized by the invariant differential. The integral change of coordinate exists because $[-p]$ reduces to $q$-power Frobenius: the square of $p$-Frobenius equals $[-p]$ for a supersingular reduction with $a_p=0$. The formal $\mathcal O_{K_p}$-action and the Lubin–Tate isomorphism identify Teichmüller multiplication $[t]$ with $Y\mapsto tY$. Write
$$
 G(P(Y))=\sum_{n\ge0}c_nY^n,\qquad
 g_i=c_{(i+1)(q-1)}\bmod p .
$$
All reductions of unramified coefficients take place in the residue field of the marked base. The original coefficient uses $T=\gamma-1$ with cyclotomic generator $1+p$.

**Proposition.** For every inert prime in the stated range,
$$
 [T^2]L_p^+(E,T)\in\mathbf Z_p^\times
 \quad\Longleftrightarrow\quad
             g_{2p}+2g_{p+1}+g_2+2g_1\ne0 .
 \tag{1}
$$
Moreover $g_0=0$ and $g_p+g_1=0$. The four coefficients belong to this smoothed native CM function in its entire formal expansion. The change from $E$ to its formal Lubin–Tate coordinate depends on $p$. Formula (1) yields no assertion about how often its right hand side holds.

## The actual signed interpolation and smoothing

[Pollack–Rubin, Annals 159 (2004), Theorem 7.3 and Lemma 8.3](https://annals.math.princeton.edu/2004/159-1/p11) identify the characteristic generator of the signed dual over the cyclotomic tower and its reduction modulo $T$ with, respectively, $L_p^\pm$ up to a unit and the dual of the **usual** Selmer group over $\mathbf Q$. The number of elementary divisors at $(T)$ is therefore at least two. Their total length is at least their number, so $T^2\mid L_p^\pm$. If either quadratic coefficient is nonzero in $\mathbf Q_p$, that length is two, the usual Selmer corank is two, and the whole usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. The unit test in (1) is stronger. The first-layer unit criterion for $E:y^2=x^3+39x$ is computed by [Chang–Xiao, §§3–4](https://arxiv.org/html/2611.38422v1) on their finite interval.

Put $\xi=\exp(2\pi i/p^2)$, $\zeta=\xi^p$, and use their compatible images in $\overline{\mathbf Q}_p$. Define $\chi(t(1+pb))=\zeta^b$ on rational units modulo $p^2$, with $t$ Teichmüller. Its Gauss sum is $p\xi^{-1}$. Indeed the sum over $b\in\mathbf F_p$ is zero except when $t=-1\bmod p$, and that Teichmüller lift is $-1$. Pollack–Rubin (10) for a character of order $p$ gives
$$
 L_p^+(\zeta-1)=-p\xi^{-1} L(E,\bar\chi,1)/\Omega_E ,
 \tag{2}
$$
where $\Omega_E$ is the real Néron period. As $T^2\mid L_p^+$, its quadratic coefficient is a unit precisely when the valuation on the left in units of $\zeta-1$ is two.

Here is an explicit calculation of the Hecke value in (2). Use $\bar\psi$ and $\bar\chi\circ N$ on ideals of $K$, and write $w=\#\mathcal O^\times$. For an ideal $(u)$ the absolute convergence regularization at the central point has summand $\bar\epsilon(u)\bar\chi(Nu)\bar u/|u|^{2s}$. Summing generators counts each ideal $w$ times. Sort the lattice into the residue classes $u=p^2 b+f\,t(1+pd)\bmod fp^2$, with $t\in\mu_{q-1}$ lifted modulo $p^2$ and $d\in\mathbf F_q$. Then $\bar\epsilon(u)=\bar\epsilon(p^2)\bar\epsilon(b)$ and $\bar\chi(Nu)=\bar\chi(N f)\zeta^{-\mathrm{Tr}_{\mathbf F_q/\mathbf F_p}d}$. Rescale each full lattice sum by $fp^2/\Omega$ and specialize at $s=1$. This gives
$$
 \frac{L(E,\bar\chi,1)}{\Omega_E}
 =\frac{\Omega\,\bar\epsilon(p^2)\bar\chi(N f)}{w f\Omega_E p^2}
 \sum_{b,t,d}\bar\epsilon(b)\zeta^{-\mathrm{Tr}d}
   \mathcal E_1^*(T_b+[t(1+pd)]Q,\Omega\mathcal O),
 \qquad Q=\Omega/p^2 .
$$
The Hecke series of $\bar\psi$ at this norm character is the elliptic curve twist, by conjugation of ideals. Here $\mathcal E_1^*(z,L)$ denotes the continuation to $s=1$ of $\sum_{\lambda\in L}\overline{z+\lambda}/|z+\lambda|^{2s}$. The usual zeta-function identity, or (5.16)–(5.18) of [Coates–Li](https://doi.org/10.1112/plms.12379), gives
$$
 m^2\mathcal E_1^*(z,L)-m\mathcal E_1^*(mz,L)
       =-D\log\big(\sigma(mz)/\sigma(z)^{m^2}\big)=F_m(z).
$$
The linear and anti-linear terms cancel. Replacing $\mathcal E_1^*$ in the preceding total sum by $F_m$ multiplies it by $m^2-m\chi(Nm)$, by permutation of the residue classes and $\epsilon(m)=1$. This is a unit at the admitted primes. Also $\Omega/\Omega_E\in K^\times$ since $\Omega_E$ is a real period (up to the fixed real component factor). Consequently for the unit criterion and the vanishing of the two lower digits we can work with
$$
 S_p=\frac{\xi^{-1}}p\sum_{t,d}\zeta^{-\mathrm{Tr}d}
                  G([t(1+pd)]Q).
 \tag{3}
$$
It differs from (2) by an explicitly displayed unit. All the factors retained or removed here are units individually, including the smoothing and the Gauss phase wherever applicable.

## The wild trace is integral and diagonal on the tame coefficients

Let $K_0$ be the unramified local base after adjoining the fixed marking. In the chosen coordinate set $y=Y(Q)$ and $x=Y([-p]Q)$. Thus $x^{q-1}=p$ and
$$
 y^q-py=x,\qquad L=K_0(x),\qquad M=L(y).
$$
The two Eisenstein extensions are totally ramified of degrees $q-1,q$. Lubin–Tate theory gives $\operatorname{Gal}(M/L)=1+p\mathbf F_q$, acting by $[1+pd]$ on $Q$. Its action on $\xi$ is the norm, hence $\xi\mapsto\xi\zeta^{\mathrm{Tr}d}$ by the Weil pairing. Thus the phase in (3) turns each inner character sum into the ordinary trace of $\xi^{-1}G([t]Q)$. The different of $M/L$ is $(q y^{q-1}-p)=(p)$ since $y$ generates its integers. It follows for normalized valuations that
$$
 p^{-1}\operatorname{Tr}_{M/L}(\mathfrak m_M^n)
                \subseteq\mathfrak m_L^{\lfloor n/q\rfloor}.
$$
Indeed the inverse different characterizes the integral trace dual, and multiplication by a power of the base uniformizer shifts the exponent by a multiple of $q$. This proves integrality before the sum over $t$.

Write $R(Y)=\sum_{i<q}r_i(x)Y^i$ for the integral representative of $\xi^{-1}$ in $\mathcal O_L[Y]/(Y^q-pY-x)$. Summing over $t$ projects $G$ to $(q-1)\sum_{\ell\ge0}c_{\ell(q-1)}y^{\ell(q-1)}$. For each $\theta$ its normalized trace equals the coefficient of $Y^{q-1}$ in the remainder of $\theta(qY^{q-1}-p)/p$; this is the usual partial-fraction identity for a monic separable polynomial, obtained by summing over its roots. Modulo $p$ its multiplier is $-1$. We need precision $x^{2p+3}$ because $v_L(\zeta-1)=p+1$ and $2p+3<q-1$. The trace bound discards all $\ell\ge2p+4$. The constant contributes exactly zero, by $\operatorname{Tr}_{M/L}\xi^{-1}=0$. For $1\le\ell\le2p+3<q$ the reduction $Y^{\ell(q-1)}=x^{\ell-1}Y^{q-\ell}\bmod p$ then gives
$$
 S_p\equiv -(q-1)\sum_{i=0}^{2p+2} g_i\,x^i r_i(x)\pmod{x^{2p+3}} .
 \tag{4}
$$
A second reduction cannot return degree $q-1$ in this product, since the degree before reduction is at most $2q-2$.

## The height-one cyclotomic root in the height-two coordinate

The norm-one subgroup $\mu_{p+1}$ fixes $\xi$ and scales $y,x$ by the same Teichmüller scalar. Put
$$
 v=y^{p+1},\quad s=x^{p+1}=v(v^{p-1}-p)^{p+1},\quad
 N=q(p-1).
$$
The local subfield $K_0(v)$ has uniformizer $v$ and $v$-adic valuation $N$ on $p$. Its fixed lower subfield $K_0(s)$ satisfies $s^{p-1}=p$. Reduction mod $p$ gives $x=y^q$ and $s=v^q$. For each $j=0,1,2$ the coefficient of $x^{j(p+1)}$ in $x^i r_i(x)$ equals the coefficient of $v^{jq-i(p-1)}$ in the mod-$p$ uniformizer expansion of $\xi^{-1}$, interpreted as zero for negative exponents. This follows by writing $r_i(x)$ as an integral polynomial of degree $<q-1$ over the unramified base and using the unique monomials $y^{qk+i}$. The norm-one invariance excludes intermediate powers of $x$ in (4).

Use the height-one Lubin–Tate law $[p]W=pW+W^p$ over $\mathbf Z_p$, and its strict isomorphism $h$ to the formal multiplicative group, so a torsion coordinate $W$ corresponds to $1+h(W)$. The isomorphism is integral, and comparison in degree two gives $h_1=1,\ h_2=1/2$. The primitive point corresponding to $\zeta^{-1}$ has coordinate $A s$, with $A^{p-1}=-1$. Put $a=-A$, so $a^{p-1}=-1$, $a^p=A$. One of its $p$-division coordinates satisfies
$$
 W\equiv W_0=a(v^p+v^{q-p+1}+v^{2q-2p+1})\pmod{v^{2q+1}} .
 \tag{5}
$$
To verify this, $p=v^{p-1}(v^{p-1}-p)^{q-1}$ implies
$p\equiv v^N\bmod v^{N+2q+1}$, since $2N-(p-1)>N+2q$. Also
$As\equiv A(v^q-pv^{q-p+1})$ to this precision. In $W_0^p$, the first two pure terms are $A v^q$ and $A p v^p$. The only mixed term still visible is $p a^{p-1}a\,v^{2q-2p+1}=-pa\,v^{2q-2p+1}$. All other mixed terms have valuation greater than $N+2q$, since $q+2(p-1)^2>2q$ for $p\ge5$. The third pure term also has higher valuation. Adding $pW_0$ therefore gives $As$ to the specified precision. To lift the approximation, write $W=W_0+u$ with $u\in v^{2q+1}\mathcal O_{K_0(v)}$. After division by $p$, the equation for $u$ has unit linear coefficient $1+W_0^{p-1}$, integral higher coefficients except for $u^p/p$, and all nonlinear terms are strict contractions on this ball, including $u^p/p$ because $(p-1)(2q+1)>N$. The constant term is in the ball. This proves existence of a root with (5). Its image $1+h(W)$ differs from the initial $\xi^{-1}$ by an element of $\mu_p$. Multiplication by this scalar transports the entire (3) without changing either its valuation or its leading coefficient at order two, since the scalar is $1\bmod(\zeta-1)$ and the two lower orders vanish.

All three powers in (5) are $1\bmod(p-1)$, with smallest exponent $p$. At degree $e=jq-i(p-1)$, only $h_n$ with $n\equiv j\bmod p-1$ and $n\le jp$ can occur. For $j=0$ this gives $g_0$. For $j=1$ it gives $a(g_p+g_1)+h_p a^p g_0$. Since $S_p$ is divisible by $(\zeta-1)^2$, the two expressions vanish. At $j=2$ the contributions are
$$
 \begin{array}{c|l}
 n&\text{coefficient after summing over }i\\ \hline
 2& h_2 a^2(g_{2p}+2g_{p+1}+g_2+2g_1)\\
 p+1 & h_{p+1}a^{p+1}(g_p+g_1)\\
 2p & h_{2p}a^{2p}g_0 .
 \end{array}
$$
Here $W^{p+1}=W^pW$ and $W^{2p}=(W^p)^2$ are computed in the residue ring. On applying the two lower equalities, the last two contributions disappear. The common scalar $-(q-1)h_2 a^2$ is nonzero. This proves (1).

The [integer-polynomial check](../scripts/certify_inert_signed_quadratic_trace_coefficients.mjs) verifies the approximation in the exact ramified polynomial ring modulo $p^2$ and the coefficient table at $p=5,7,11$. The argument above proves them for every admitted prime. The remaining question for this sufficient test is whether the displayed combination of four native coefficients is nonzero for infinitely many inert primes for a fixed rank-two $E$. A zero first digit leaves the possible nonzero higher digits of the signed coefficient open.

## The same four coefficients from the unmodified CM conductor

For the two stated curves the smoothing integer can be omitted entirely. Work in the short analytic coordinates $x=\wp(z),\,y=\wp'(z)/2$, adapted to the Néron differential at the admitted primes. Write $w_b=\overline{\epsilon(b)}$. Since $w_{-b}=-w_b$, $\sum_b w_b=0$. The untwisted lattice formula at conductor $f$, without any $p$ in the modulus, gives $\sum_b w_b\mathcal E_1^*(T_b)=0$: it is a fixed nonzero factor times $L(E,1)$, which vanishes by signed control and Pollack–Rubin (12). The addition formula for the Weierstrass zeta function, with all linear and anti-linear correction terms canceling in the difference, gives the meromorphic identity
$$
 \sum_b w_b\mathcal E_1^*(z+T_b)
      =\sum_b w_b\frac{y(z)-y(T_b)}{x(z)-x(T_b)}
      =-\sum_b\frac{w_b y(T_b)}{x(z)-x(T_b)} .
$$
At each admitted prime this rational function is integral at $O$; $T_b$ has good nonzero reduction and prime-to-$p$ order. It descends to $K$. Indeed at primes of good reduction prime to $f$ the action on $E[f]$ is multiplication by the residue of $r=\psi((u))=\epsilon(u)u$ for an ideal generator $u$. Because $\epsilon(\nu)=\nu^{-1}$ on units, $\epsilon(r)=1$. Such Frobenius elements exhaust the Galois action on the conductor points by Chebotarev, and each leaves the sum fixed.

Put $h=w/2$, $X=x^h$. The conductor points in these two examples have trivial unit stabilizers (their conductors include respectively the rational prime $17$ or the primes over $13$). For a unit $\nu$, $x([\nu]T)=\nu^{-2}x(T)$, $y([\nu]T)=\nu^{-3}y(T)$ and $w_{\nu b}=\nu w_b$. Summing the elementary fractions in each unit orbit therefore gives the single fixed function
$$
 G_{\rm native}(X)
   =-w\sum_{b\in(\mathcal O/f)^\times/\mu_w}
          \frac{w_b\,y(T_b)x(T_b)^{h-1}}{X-x(T_b)^h}\in K(X).
 \tag{6}
$$
Its value at $O$ is zero. In (2) the original lattice sum is exactly the evaluation of (6), prior to applying any smoothing. Thus (3)–(5) and criterion (1) hold directly for its expansion $G_{\rm native}(X(P(Y)))$ after removing the smoothing factor and the exclusions specific to $m$. The heights of the four Taylor orders and the formal coordinate still depend on $p$.

The absolute normalization for the prescribed conductor marking also follows from the calculation. Let $B_p=g_{2p}+2g_{p+1}+g_2+2g_1$ for (6), with $T_b=\Omega b/f$. Since $\zeta^{-1}=1+h(As)$, $(\zeta-1)^2\equiv A^2s^2\bmod s^3$. This cancels $a^2$ in the last calculation, as $a=-A$. Keeping the prefactor of (2) and the unsmoothed lattice sum, we obtain in the unramified residue field
$$
 [T^2]L_p^+(E,T)\equiv
       \frac{(q-1)\Omega\,\overline{\epsilon(p^2)}}{2w f\Omega_E}\,B_p
       \pmod p.                                                     \tag{7}
$$
The additional factor $\bar\chi(Nf)$ is $1\bmod(\zeta-1)$ and disappears from this leading coefficient. If the points are generated by an arbitrary primitive $T$ in place of $\Omega/f$, (6) scales by a value of $\epsilon$. Taking the $w$-th power in (7) removes this ambiguity.

## Arithmetic check on the curve of conductor 48672 at the prime 7

For $E:y^2=x^3+39x$ take $f=(-2+2i)39$. For a primary Gaussian integer $b$ its weight in (6) is the quartic symbol $(b/(-39))_4$. In fact the curve is the quartic twist by $-39$ of $y^2=x^3-x$, with primary generator character on the latter. The twist map scales the coordinates by the square and cube of $\sqrt[4]{-39}$, so the multiplicative factor in the character $\psi$ is the inverse quartic residue symbol. Taking its conjugate in (6) and applying quartic reciprocity gives the displayed weight since $N(-39)=1521\equiv1\bmod8$. The three residue fields have sizes $9,13,13$. The images of $i$ at the last two primes are $5$ and $8$. For the primary generator and quartic reciprocity conventions see [David–Devin–Waxman, §2](https://doi.org/10.1112/mtk.70067).

The [single-prime arithmetic certificate](../scripts/certify_inert_four_coefficients_e39_at_7.mjs) performs the finite-field conductor sum and the change into the actual Lubin–Tate coordinate independently of any modular symbols. Over $\mathbf F_{7^{24}}$, Frobenius acts as $(-7)^{12}$, hence the full $f$-torsion is rational. The certificate constructs a point killed by $f$ and checks that none of the four quotients by prime divisors of $f$ kills it. It sums the $1152$ primary representatives modulo $f$ in (6). The powers $X^{-m}=u^{4m}$ with $1\le m\le180$ suffice, where $u=x^{-1/2}$ has $y=-u^{-3}\sqrt{1+39u^4}$. The formal logarithm in this parameter is $\int_0^u(1+39t^4)^{-1/2}dt$. Composing with the inverse of that logarithm by Lagrange inversion and with the Lubin–Tate logarithm characterized by $\ell(Y^{49}-7Y)=-7\ell(Y)$ gives
$$
  (c_{48},c_{96},c_{144},c_{384},c_{432},c_{720})=(0,0,5,0,3,5)
           \pmod7 .
$$
The input expansion may be lifted coefficient by coefficient from $\mathbf F_7$ to $\mathbf Z_7$ because the final change of coordinate is integral. The calculation tracks absolute $7$-adic precision through every rational division. The two lower relations hold, and $B_7=2$. In the real Néron normalization we may take $\Omega/\Omega_E=(1+i)/2$: the square lattice for $g_2=-156$ is the real square lattice rotated by $\pi/4$, and $\Omega_E$ is the primitive real period because $E(\mathbf R)$ is connected. Thus $\Omega/(w f\Omega_E)=-i/624$. Formula (7) yields $([T^2]L_7^+)^4=1\bmod7$ for the arbitrary conductor generator used in the calculation. This agrees with the independent modular-symbol value $6\bmod7$ from [Chang–Xiao, §8.4](https://arxiv.org/html/2611.38422v1). The calculation checks one inert prime.


## Integral consequence for the entire usual primary group

For clarity, the following deduction uses only the published integral statements of Pollack–Rubin and ordinary module algebra. Put $\Lambda=\mathbf Z_p[[T]]$ and
$$
X^+=\operatorname{Hom}(\operatorname{Sel}_{p^\infty}^+(E/\mathbf Q_\infty),
                       \mathbf Q_p/\mathbf Z_p).
$$
Their Theorem 7.3 gives $\operatorname{char}_\Lambda X^+=(L_p^+)$. Their Lemma 8.3 identifies $X^+/TX^+$ with the Pontryagin dual of the **usual** Selmer group over $\mathbf Q$. The absence of nonzero finite submodules follows from their Theorems 4.3 and 6.3, also explicitly used in their proof of Theorem 8.2. These are unconditional for the CM curves and good odd supersingular primes under consideration.

The inclusion of $E(\mathbf Q)\otimes\mathbf Q_p/\mathbf Z_p$ gives
$\operatorname{rank}_{\mathbf Z_p}(X^+/TX^+)\ge2$. Localizing at $(T)$ shows that the characteristic series is divisible by $T^2$. If its quadratic coefficient is a unit, it is $T^2$ times a unit in $\Lambda$. The structure theorem then makes $X^+$ finitely generated over $\mathbf Z_p$ of rank two. Its $\mathbf Z_p$-torsion is a finite $\Lambda$-submodule, so it is zero. Thus $X^+$ is free of rank two over $\mathbf Z_p$.

The rank of its quotient by $T$ is already at least two. Hence $T$ is zero on $X^+\otimes\mathbf Q_p$, and consequently on its torsion-free lattice $X^+$. Exact control gives
$$
\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
   \simeq(\mathbf Q_p/\mathbf Z_p)^2 .
$$
It also forces $\operatorname{rank}E(\mathbf Q)=2$. The Mordell–Weil image in this group is divisible of the same corank; splitting the inclusion of a divisible subgroup leaves a finite divisible quotient, which is zero. The Kummer sequence therefore gives
$$
\boxed{\quad B_p\ne0\ \Longrightarrow\
       \Sha(E/\mathbf Q)[p^\infty]=0.\quad}
$$
Even the weaker hypothesis $[T^2]L_p^+\ne0$ in $\mathbf Q_p$ forces the usual Selmer corank to be two, by the same localization argument, and suffices for finiteness. Formula (1) is a test for its stronger unit condition. A zero $B_p$ is not a proof that the entire coefficient vanishes.

## Independent root review

The root independently checked the following parts of the derivation.

1. The character of conductor $p^2$ uses Pollack–Rubin's order-$p$ **plus** specialization, with the empty $\omega_1^+$ product equal to one. Its Gauss sum is exactly $p\xi^{-1}$.
2. The source after the conductor sum is the original Hecke character's fixed rational function. The two linear terms in the zeta-function identity and the constant $L(E,1)$ term are explicitly accounted for.
3. The extension $Y^q-pY-x$ has different $(p)$; division of its trace by $p$ is integral, and the discarded tail lies beyond $x^{2p+2}$.
4. The height-one root approximation is proved in the actual ramified valuation, using a contraction on the stated small ball. The coefficient table and the two lower vanishing relations leave exactly $B_p$.
5. Both standalone certificates were actually executed by the root. The universal polynomial check passed at $p=5,7,11$. The independent conductor sum for $E:y^2=x^3+39x$ at $p=7$ produced $1152$ unit orbits,
$$
(c_{48},c_{96},c_{144},c_{384},c_{432},c_{720})
     =(0,0,5,0,3,5),\qquad B_7=2 .
$$
This checks a single native inert input and the general algebra, not the infinitude quantifier.

Primary references are [Pollack–Rubin, Annals 159 (2004), pp. 447–464](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p11.pdf), especially §1, equation (10), Theorems 4.3, 6.3, 7.3 and Lemma 8.3. [Chang–Xiao (2026), §§3–4 and 8.4](https://arxiv.org/html/2611.38422v1) supplies the independent finite computational comparison for $E_{39}$; its empirical relation with a height coefficient is not used here.

The original development and subsequent refinements remain in [the four native coefficients note](../notes/2026-12-07-four-native-coefficients-for-the-inert-plus-quadratic-term.md). To complete the task using this input, one must prove $B_p\ne0$ for infinitely many inert $p$ for one fixed curve, or use a full-depth version when the first digit is zero.
