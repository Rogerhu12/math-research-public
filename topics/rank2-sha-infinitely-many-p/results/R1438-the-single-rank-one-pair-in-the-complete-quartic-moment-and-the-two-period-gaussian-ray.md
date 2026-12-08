# R1438 — 完整四次旧平移的单一秩一矩及真实Gaussian两期

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-single-rank-one-pair-in-the-complete-quartic-dyadic-moment-and-its-gaussian-ray.md)。以下保留全部证明正文。

# The single rank-one pair in the original quartic dyadic logarithmic moment

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $B=K+jK$, $j^2=-1$, $ja=\bar a j$. For $E_d:y^2=x^3+d$, write $\theta_d$ for its unitary CM character in the common orientation. Let $\Omega$ denote the quartic ring-class character of conductor 16 with $\Omega_2(1+4\omega)=i$, $\Omega_2(\delta)=\Omega_2(\omega)=1$. In particular $\Omega^2=q_{-8}$ and $\Omega_3(\delta)=1$. We use the transfer to $B^\times$ of
$$
 \pi=\operatorname{AI}_{K/\mathbf Q}(\vartheta),\qquad
 \vartheta=\theta_{-200}\Omega^{-1}=\theta_{25}\Omega.
$$
The starting vector $f$ uses its full right $\Omega^{-1}$ toric lines at $2,3,5$ and its spherical vectors elsewhere, in the real global representation specified in [the corrected quartic construction](../notes/2026-12-08-the-quartic-dyadic-tests-on-the-algebra-ramified-at-three-and-the-two-ordinary-genus-fields.md). The physical even series of this vector detects the original first derivative for $E_{-200}$ up to a bounded unit. The division place is $3$. All local projectors below have probability Haar normalization.

Put $\kappa=\theta_{100}/\theta_{25}$, the cubic character of the twist by $2^2$, and $\nu=\Omega\kappa^{-1}$. Define a new vector $v$ by applying the inverse of $h=1+10j$ at $2,3,5$ to $f$, with no operation at 101 or the study place. The two primitive factors are
$$
              \vartheta\nu=\theta_{-50},\qquad
              \vartheta/\nu=\theta_{100}.                              \tag{1}
$$
We prove that for every sufficiently large inert good prime $p$, with $\alpha^2=-p$, the complete native first logarithmic moment of $v$ equals that of $w=P_{\nu^{-1}}v$ and is nonzero. The equality holds for the entire finite-level torus pushforward to the principal variable. With the original local vectors of norm one, $\|w\|^2/\|f\|^2=1/3$. In particular the original finite test admits just one global character in the principal variable after this particular change at the old places.

## The dyadic type and its two actual right characters

Write $F=\mathbf Q_2$, $E=K_2$, $A=\operatorname{End}_{\mathbf Z_2}(\mathcal O_E)$, $U^a=1+2^a A$ for $a\ge1$. The embedding is multiplication by $E$, and $j$ acts on $E$ by conjugation times a unit of norm $-1$. This gives an integral representative because $-1$ is a norm on units of the unramified quadratic extension. Its reduction on $\mathbf F_4$ is a nonzero semilinear Frobenius and lies outside the multiplication algebra $\mathbf F_4$.

At 2, $\theta_{25}$ has nontrivial order-three tame part $r$, trivial on $1+2\mathcal O_E$. Indeed its Hecke conductor has dyadic exponent one by the conductor formula and $v_2(2700)=2$. The curve $E_{400}$ has good reduction at 2, as is also seen from the integral model $Y^2+Y=X^3+6$ under $x=4X,\ y=8Y+4$. Since $\theta_{400}=\theta_{25}\kappa^2$, $\kappa_2|_{\mathbf F_4^\times}=r$. Its order three forces triviality on dyadic principal units. All the characters in the restriction of the actual GL representation have the same central character, which is trivial.

Use the conjugate inducing character on $E^\times$. Its restriction to units is $\theta_{25}^{-1}\Omega^{-1}$, in agreement with our right-vector convention. For clarity perform the following minimalization first on $\Omega$. Let $\chi_{16}$ on $F^\times$ be trivial on $2,-1$ with $\chi_{16}(5)=-i$ and conductor 16. On $1+8\mathcal O_E$ modulo $1+16\mathcal O_E$ the primitive $\Omega$ is the unique nonzero linear character of $\mathbf F_4$ trivial on $\mathbf F_2$, namely $(-1)^{\operatorname{Tr}x}$ on $1+8x$. Here primitivity also follows by squaring $1+4\omega$ modulo 16. The norm agrees modulo 16 with $1+8\operatorname{Tr}x$, so the quotient by $\chi_{16}\circ N$ is trivial there. But on the rational element $5$ this quotient has value $-1$ since $N5=25$. The defining additive parameter on $(1+4\mathcal O_E)/(1+8\mathcal O_E)$ thus has residual coefficient $b$ with $\operatorname{Tr}_{\mathbf F_4/\mathbf F_2} b=1$. In particular $b\notin\mathbf F_2$; no further rational norm twist removes that layer. Inverting gives the same assertion at level two for the conjugate inducing datum. The unramified-quadratic LLC rectifier is unramified and changes no unit value. [Bushnell–Henniart, §§18.2, 19.4, 34.3–34.4, The Local Langlands Conjecture for GL(2)](https://doi.org/10.1007/3-540-31511-X).

For this minimal pair the compact induction uses $J=E^\times U^1$, with $J^1=U^1$ and $H^1=(1+2\mathcal O_E)U^2$. Its type is an irreducible two-dimensional representation on $J^1$, where $H^1$ acts by scalars. In the compact induction the functions supported on $J$ carry this type as a genuine right $J$-subspace. Restore the inverse rational determinant twist. The trace on a primitive cube root is minus the value there of the full conjugate inducing character. The restriction to $1+2\mathcal O_E$ is its original scalar $\Omega_2^{-1}$. On $\mu_3$ the trace at $\omega$ and $\omega^2$ therefore gives exactly the two characters other than $r^{-1}$. The two full right toric lines are
$$
                \Omega_2^{-1},\qquad \Omega_2^{-1}\kappa_2.              \tag{2}
$$
Rational scalars and units generate all $E^\times$ here. Local multiplicity one identifies the first line in this subspace with the line of the original $f$. The compact type corresponding to the unconjugated inducing character gives the opposite toric orders; (2) uses the orientation of $f$.

The four-element group $U^1/H^1\simeq M_2(\mathbf F_2)/\mathbf F_4$ acts projectively on this two-dimensional space. Its three nonzero classes are permuted transitively by $\mu_3$ (the quotient is the space of residual Frobenius-semilinear maps). For the original toric unit vector $e_0$, their three absolute diagonal matrix coefficients are equal. Averaging the projector onto $\mathbf C e_0$ over the four projective elements gives half the identity by irreducibility. Therefore each diagonal coefficient has squared absolute value $1/3$, and its coefficient on the other line has squared absolute value $2/3$. Now $h=1+2(5j)$ represents a nonzero class. The same is true of $h^{-1}$. Thus the actual dyadic change of vector gives both full characters with these two probabilities.

## The ternary uniformizer and the global selection

At 3, $\Omega_3=1$ and the local inducing character has $\delta$-conductor exponent two, so the division representation has dimension four and factors through $D^\times/U_D^2$, with no $U_D^1$-invariants. Here $D=B_3$ and $\delta$ is its uniformizer. The quotient $U_D^1/U_D^2$ identifies with $\mathbf F_9$ by $1+\delta x\mapsto x$; put $i_0=j\bmod\delta$. The four additive eigencharacters have parameters $\pm i_0,\pm1$ with pairing $\operatorname{Tr}_{\mathbf F_9/\mathbf F_3}(\lambda x)$. The trace-zero pair gives the subspace fixed by all $K_3$-units. Its two lines for $\delta$ have eigenvalues $+1,-1$. Indeed the local toric characters $\Omega_3$ and $(\Omega q_5)_3$ are both division tests, and $\delta$ swaps the parameters $\pm i_0$. The original unit vector on its $+1$-line has squared amplitude $1/2$ on each parameter. The unit $h$ reduces to $1+i_0$, whose ratio with its conjugate generates $\mu_4$. Its inverse rotates the support to the two parameters $\pm1$. They are the two nontrivial characters on the ternary torus units. Their $\delta$-signs agree, since the residue unit $j$ interchanges them and commutes with $\delta$ modulo the rational center.

Here is a way to determine this common sign without a convention for a ternary simple-character parameter. At 2 the required $\nu^{-1}_2$ already occurs, with nonzero mass by (2). At 5 the twist $\kappa$ is trivial: the rational unit $2$ is a cube over $\mathbf Q_5$. The same full toric line occurs there, and $h$ is scalar modulo 5 on the depth-zero type. At infinity the trivial line is the definite test. At all other good finite places the unramified tests match. Both factors in (1) have individual global sign $-1$ by the independent 54-curve certificate, so their product has sign $+1$. Local dichotomy and the product formula for the Rankin epsilon factors force the matching inner form at 3 to be the division algebra. Hence the full character $\nu_3^{-1}$ occurs. It has value $+1$ on $\delta$ because $\Omega_3(\delta)=1$ and $\kappa_3$ is cubic, trivial on rational scalars. Its unit character is nontrivial: global principal $\omega$, together with $\kappa_2(\omega)=r(\omega)$ and $\kappa_5=1$, forces $\kappa_3(\omega)=r(\omega)^{-1}$. Its depth is at most two on $K_3^\times$, also directly because $\theta_{100}$ and $\theta_{25}$ there have exponents one and two. This singles out one of the two real-parameter lines and proves their common $\delta$ sign is $+1$. The local component of the translated vector on the required line thus has squared norm $1/2$. The epsilon-product formula used here has the local induction constants, equivalently the sign determination starts from the already determined inner forms at all the other places. [Cai–Shu–Tian, §3](https://arxiv.org/abs/1408.1733).

Take any finite principal-character test at the study prime, or the native logarithm $\ell(t)=\log_p(t/\bar t)$. Principal $\omega,\delta$ both rotate the study boundary by tame roots of unity and preserve the test, including the predecessor in a stabilized shadow. At every spherical place outside the indicated old primes their local actions are trivial after quotient by rational scalars. At 5 the line remains trivial, and the two ternary real parameters have opposite nontrivial cubic characters. Principal $\omega$ then rules out the unchanged dyadic line and pairs the other dyadic line with exactly one ternary parameter. Principal $\delta$ preserves this pair; the dyadic cubic is trivial on $\delta$, whose square is rational, and the quinary line is trivial. The displayed global character $\nu$ completes precisely this tensor. The class number of $K$ is one. Consequently all the other contributions vanish at every depth already before taking a signed transform. The surviving projection has squared norm $(2/3)(1/2)=1/3$. This does not require choosing square roots or independently adjusting the scalar of either local line.

## The entire primitive at the rank-one sign

Let $\eta=\epsilon_{K/\mathbf Q}$ and use the norm-genus involution on the quaternionic transfer, multiplication by $\eta\circ\operatorname{nrd}$. The original pure tensor is an eigenvector: this involution commutes with all local toric actions, unramified spherical lines and the relevant full old lines. At the identity away from $p$ its nonzero vertex values have even parity. One way to fix this last normalization is to take the primitive test $\Omega$ at sufficiently deep even ring conductor. Each factor with positive untwisted sign has positive sign at these conductors, and the two matching primitive Hecke values are nonzero for all sufficiently deep characters of the allowed parity by the primitive nonvanishing theorem. Their spherical Tunnell factors are nonzero, so the raw shell at such an even depth is nonzero. This identifies the norm genus without choosing a sign for an abstract self-twist. Alternatively this is the even normalization of the quartic comparison (3). The fixed translation reverses the genus: its reduced norm is a unit at 2 (an unramified norm character), is $101\equiv -1\bmod3$ at the ramified place, and is a unit at the inert place 5. The same parity holds for $w$, since projecting by torus elements changes the norm by local norms. [Burungale–He–Kobayashi–Ota, Theorem 1.1 and the signed tree construction](https://arxiv.org/abs/2408.13932).

In the study model $K_p+jK_p$ the boundary is $\mathcal C=\{t:N(t)=-1\}$. Choose its origin $t_*$ Teichmüller with this norm, and its original norm-one principal generator $\gamma_0$. On $t=t_*\lambda\gamma_0^s$, $\lambda\in\mu_{p+1}$, the angular logarithm is $2s\log_p\gamma_0$. For odd-supported $w$ the two stabilizations on the shadows are $\alpha^{-m}(w(x)-\alpha^{-1}w(\widehat x))$ with $\alpha^2=-p$. Their generating distribution has the signed form $\Theta_{\alpha,w}=\alpha\log_p^-(1+T)\Theta_w^+$, where $\log_p^-(1)=1/p$ and $\Theta_w^+(0)=0$ by $T_pw(o)=w(o)=0$. Put $D_w=\Theta_w^+/T$, the bounded primitive for the complete tame sum. This gives exactly
$$
       \int_{\mathcal C}\ell\,d\mu_{\alpha,v}
          =\int_{\mathcal C}\ell\,d\mu_{\alpha,w}
          =\frac{2\alpha}{p}\log_p\gamma_0\,D_w(0).                  \tag{3}
$$

To verify that this particular quaternionic primitive is nonzero at augmentation, use the previously calibrated full toric projection $w'$ on the same $B_{3,\infty}$ for $E_{405},E_{10125}$. With compatible ordering, in the rationalized bounded Iwasawa ring one has
$$
       D_w^2\,\mathscr L_{405}\mathscr L_{10125}^{\iota}
        =c_p[a]D_{w'}^2\,\mathscr L_{-50}\mathscr L_{100}^{\iota}.
                                                                         \tag{4}
$$
Here $\iota(1+T)=(1+T)^{-1}$, $[a]$ denotes the group-like from the coherent CM origin, and $c_p\ne0$. The factors $\mathscr L$ use transported integral signed generators. We detail the dependencies in this comparison.

* At a primitive principal character of even wild exponent (odd ring conductor), the parent contribution disappears. Both unramified local representations at $p$ have trace zero and trivial central character. Their embeddings and marked roots on $B_{3,\infty}$ can be taken identical. In particular the normalized toric factors, including the diagonal minus the distance-two spherical coefficient $-1/p$, the chosen half logarithm, and the factor $T$ removed in both primitives, cancel in the two squared interpolation formulas.
* The full compact local toric eigenlines at each old place have nonzero normalized Hermitian pairing. Principal study characters there are trivial, including on $\delta$ of order two modulo rational scalars. All their factors and the archimedean factors are independent of the study character. The rational normalizer $j$ takes the complex-conjugated old tensor to a nonzero multiple of the initial tensor by multiplicity one at each full old torus. This includes the inverse quartic dyadic line. It fixes each selected good spherical root and sends the coherent study ray to the inverse parameter up to one constant torus translation. Thus before any $p$-adic embedding the opposite raw value is a scalar times a group-like times the same raw value. This gives the squares in (4) from the full Waldspurger norm identities. [Cai–Shu–Tian, Theorem 1.9](https://arxiv.org/abs/1408.1733).
* Each of the four curves in (4) has CM by $\mathcal O_K$ and is good at $p$. Their coefficient ratios are rational $p$-adic units. The cube map is bijective on $\mathbf Z_p^\times$ for $p\equiv2\bmod3$, and the remaining square roots exist in $K_p$. Hence a unit sixth-root substitution transports the same signed Tate-module generator over the same Lubin–Tate tower; the invariant differentials change by constant scalars. The two dual exponential factors for $\rho,\rho^{-1}$ therefore cancel between the comparisons with no remaining depth-dependent scalar. Smoothing choices and any extra tame Euler factors at nonsplit old places contribute nonzero constants. Bounded interpolation, taken by cross multiplication at arbitrarily deep primitive characters on the matching parity, now yields (4) by Weierstrass preparation. A change of bounded signed generator changes the comparison by a unit. [BKO, Lemma 3.14 and Corollary 3.18](https://doi.org/10.1017/S147474802300021X); [the original primitive comparison](../notes/2026-12-08-nonzero-primitive-inert-augmentations-for-the-two-rank-one-completions-of-the-original-gaussian-neighbour.md).

The comparison for $w'$ proves $D_{w'}(0)\ne0$. For each of the four analytic-rank-one curves the rank-one Rubin formula gives $\mathscr L(0)\ne0$ for all sufficiently large inert $p$. Evaluating (4) gives $D_w(0)\ne0$. This proves the assertion for the whole $v$ in (3), with its exact input at every old place. To return to $f$ along a norm-$p$ rational neighbour one must still evaluate the translated test $\alpha^{-c_\beta(t)}\ell(R_\beta(t))$ on this measure, with the two Busemann weights. The nonvanishing established here uses the unshifted logarithm in (3).

## The rational Gaussian ray and its two full tensors

Choose a Gaussian prime ideal in the ray of $h_0=1+10j$ modulo a sufficiently deep fixed modulus supported at $2,3,5$ and divisible by 24. Class number one gives its generator $\beta=x+yj\equiv h_0$ in this ray. The degree-two prime ideals have density zero, the ray has positive density, and passage to rational primes has fibers of size at most two. The resulting rational primes $p=N\beta$ have positive lower density, satisfy $p\equiv5\bmod24$, and have no companion moving place. One has $x$ odd, $v_2(y)=1$, $\beta\equiv1+j\bmod3$, and $\beta\equiv1\bmod5$ on the indicated depth-zero type. The two Gaussian eigenvalues at $p$ have valuations one and zero. The ray may be chosen sufficiently deep that the entire matrices on the old vectors equal the fixed matrices just used, including their scalar factors.

Define $f_d=R((\beta^{-d})^{(p)})f$, with the rational quaternion acting at all finite primes other than $p$. At each good prime different from $p$ it preserves the spherical root; in particular $f_0=f$, $f_1=v$. The exact local identity
$$
               \delta\beta\delta^{-1}=N\beta\,\beta^{-1}
$$
determines both possible return scalars. At 2 the two lines in (2) have $\delta$ action $+1$, since $\Omega_2(\delta)=1$ and a cubic character trivial on scalars has $\kappa_2(\delta)=1$. Thus both the original vector and its $\beta$-image are fixed by $\delta$, and the trivial central character gives $\pi_2(\beta)^2e_0=e_0$. This argument retains the original dyadic determinant twist. At 3, $\delta$ fixes the original vector and both of the real-parameter lines supporting its transform, as proved above. The same identity gives the full return scalar $+1$ there. At 5 the entire quinary vector is already fixed. Consequently one has the equality of vectors at every integral or negative index
$$
                      f_{d+2}=f_d.                                    \tag{5}
$$
Their old projections alternate exactly between (1) and the original $(-200,25)$ pair on every principal study test. The period-two assertion in (5) holds even on the old components that the principal torus integral kills.

Choose $i^2=-1$ in $\mathbf Q_p$ so that $c=(x+iy)/(x-iy)$ has valuation one. With $t$ the old physical slope in $N(t)=-1$ use
$$
          z=(t-i)/(t+i)=\delta v,\qquad
          L(z)=2\log_p\big((1+z)/(1-z)\big).
$$
Here $v\in\mathbf P^1(\mathbf Q_p)$ because conjugating $t$ replaces it with $-1/t$ and sends $z$ to $-z$. The $\beta$-action $t\mapsto(y+xt)/(x-yt)$ multiplies $v$ by $c$, and the native logarithm is $L(z)$. On the two endpoint directions use the continuous extension $L(0)=L(\infty)=0$. Write $\mu_d^{\rm u}$ for the restriction of the actual stabilized distribution of $f_d$ to $v\in\mathbf Z_p^\times$, and put
$$
   m_{d,n}=\int_{\mathbf Z_p^\times}u^n\,d\mu_d^{\rm u}(u),
           \qquad w_n=c^n/\alpha,\qquad
   M_d=\int_\mathcal C\ell\,d\mu_{\alpha,f_d}.
$$
For either original tensor one obtains the full expression
$$
 M_d=\int_{\mathbf Z_p^\times}L(\delta u)\,d\mu_d^{\rm u}(u)
       +8\sum_{\substack{n\ge1\\n\ {\rm odd}}}
             \frac{\delta^n}{n}
             \frac{w_n m_{1-d,n}+w_n^2m_{d,n}}{1-w_n^2},
                      \qquad d=0,1.                                  \tag{6}
$$
To check the geometry, the old root is the central vertex on the Gaussian apartment. In the annulus $v=c^k u$ with $u$ a unit, a unit disk of depth $r\ge1$ has depth $r+|k|$ relative to the old root. On all sufficiently deep disks this holds also for its unique predecessor. Rational left invariance then identifies the induced distribution with $\alpha^{-|k|}\mu^{\rm u}_{d+k}$ on the unit disks. The rational $\delta$ maps $t$ to $-t$ and $z$ to $1/z$, and transforms $f_d$ into $f_{-d}=f_d$ with scalar $+1$ by its old and central actions; it interchanges opposite annuli without changing the test. At either endpoint $L$ vanishes simply, so a remaining depth-$r$ cap contributes $O_p(p^{-r/2})$: differences of test values gain depth $r$, while the shadow bound costs only $r/2$, and the same bound holds upon further refinement by the ultrametric inequality. For $k>0$ expand $L(\delta c^ku)=4\sum_{n\ {\rm odd}}(\delta c^ku)^n/n$. Each $u^n$ is integral and uniformly Lipschitz on unit disks. The distribution integrals of these tests are bounded independently of $n$ at a fixed $p$, by the same refinement estimate. The series therefore converges and may be integrated term by term. Pair the two annuli and sum first over positive odd $k$ and positive even $k$, using the exact original (5). This proves the coefficient 8 and both denominators of (6). [The original Gaussian boundary calculation](https://github.com/Rogerhu12/math-research-public/commit/6e4071d31415c0267f6c7cedaf1db4c23a21bb19).

The nonzero value (3) is $M_1$. The primary-group implication for $E_{-200}$ requires $M_0\ne0$. Formula (6) retains the two original unit annuli and exhibits the two different tests on the complete arithmetic distributions.

## Analytic rank-one certification

For the two short models (1), PARI/GP independently verified the minimal coefficients $[0,0,0,0,d]$, the conductors, the global negative signs, and $a_2=a_3=a_5=0$ in both cases. The normalized weight-two form has completed function with these local factors. Splitting its Mellin integral at the Fricke point for negative sign and integrating by parts gives
$$
 c=\frac{2\pi}{\sqrt{N}},\qquad
 L'(E_d,1)=2\sum_{n\ge1}\frac{a_n}{n}E_1(cn),\qquad
 E_1(x)=\int_x^\infty\frac{e^{-t}}{t}\,dt .
$$
After retaining $L$ terms, the absolute remainder has the explicit upper bound
$$
       \frac{4e^{-c(L+1)}}{(L+1)c(1-e^{-c})}.
$$
Indeed $E_1(x)\le e^{-x}/x$ and the full Hecke coefficients satisfy $|a_n|\le d(n)\sqrt n\le2n$. For a good prime the program enumerates the points of these exact short models, uses the good weight-two recursion, sets the three verified additive Euler coefficients to zero and combines coprime terms multiplicatively. The two pinned inputs to the fixed-point interval calculation are the directed exponential, $\pi$, and $E_1$ primitives (SHA-256 **7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5**) and the good-coefficient implementation (Git blob **6953f1b7cd1be2d162845e7f094525b6ceb846a6**). The square root bounds use consecutive integers after scaling. All signed sums, endpoint roundings and geometric tails use integer or rational operations.

| $d$ | Cremona label | $N$ | $L$ | Enclosure for $L'(E_d,1)$ | Strict positive upper bound used for the tail |
| ---: | --- | ---: | ---: | --- | --- |
| $-50$ | 43200hn1 | 43200 | 2200 | $[6.889268087954,6.897850090849]$ | $0.00000000000000000000000000002563329136666349340499$ |
| $100$ | 900c1 | 900 | 500 | $[2.316063885319,2.318485723143]$ | $0.00000000000000000000000000000000000000000000005428$ |

The respective coefficients, encoded as comma-separated signed decimal integers, have SHA-256 **c5ea98381c8bab1f5e6334ad9e2046fa0625e5319f157d355019eee5c2a059d8** and **8b18a3f4555373bb8d224b59878dfb67145c0e4fe2b87de9eab4aacb90f51d79**. The full output JSON has SHA-256 **f4df2494e9567e53de501790ce63e5a59742866f138bc823b173dba2245829de**. The [certification program](../scripts/certify_quartic_rank_one_pair.py) has SHA-256 **2fe50ddb2111a373457a9cdd05dbf7793114025cc55ea9ec6d0975ba81bbf910**. The successful [workflow run and job](https://github.com/Rogerhu12/math-research-public/actions/runs/48146234734/job/147760853309) used workflow commit **ad6a4f14a35186f75c6d01b00cbb81aa858d8047**. The [54-curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md) records their algebraic ranks. These intervals establish the requisite analytic-rank-one hypotheses of (4).
