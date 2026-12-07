# R1223 — 原34度反射空间的五个全深负权矩

状态：**已证明（中间结果）**。会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。定理给每个好分裂 $p>7$ 的五维代数单射及通过原 $S$ 的真实标记导数非零；原中心值 $J_{S,p}$ 的无穷素数非零仍未证明。


Fix $K=\mathbf Q(\delta)$, $\delta=i\sqrt3$, $\omega=(\delta-1)/2$, $E:y^2=x^3+B$, $B=17$, $dz=dx/(2y)$, $X=x^3$, $t=-x/y$. Use the ordinary formal-group measure $\nu_H$ of [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md). For every good split $p>7$ and either chosen compatible ordinary embedding, the functional
$$
 H\longmapsto N_p(H)=\int_{\mathbf Z_p^\times}u^{-1}\,d\nu_H(u)
$$
is injective over $\overline{\mathbf Q}$ on
$$
 H^{(34)}_5=\sigma^{34}xy\langle 1,X,X^2,X^3,X^4\rangle.
$$
In particular both the marked derivative through the actual $S$ computed below and the true unary inverse moment of $\sigma^{34}D(S/\sigma^{34})$ are nonzero. This concerns an auxiliary mark passing through $S$, with the ordinary place and the summation on units fixed. The value at that mark is the original open derivative.

## The five actual Hecke characters

Let $\gamma=(7+\delta)/2$, $r=\bar\gamma/\gamma\bmod17$, of order nine and with $r^3=\omega^2$, as in [the degree-seventeen character computation](../notes/2026-12-07-the-two-degree-seventeen-hecke-characters-and-the-reflected-weights.md). For an ideal generator $a$ prime to $2\delta17$, write $\bar a/a=\pm r^k\bmod17$, and write $\omega_2(a)$ for the lift to $\mu_3$ of $a\bmod2$, $s_\delta(a)$ for the lift to $\{\pm1\}$ of $a\bmod\delta$. Choose $\zeta_9=\exp(2\pi i/9)$. Put
$$
 \varepsilon_{j,h}(a)=s_\delta(a)\omega_2(a)^j\zeta_9^{hk},\qquad
 (j,h)\in \{(1,3),(1,6),(2,1),(2,4),(2,7)\}.
$$
Since the exponent of $\bar\omega/\omega$ is $6$, the descent condition on the units is $j+2h\equiv1\bmod3$. The full characters for $m\equiv5\bmod6$ are
$$
 \lambda_m((a))=\varepsilon_{j,h}(a)a^{2m+1},
 \qquad \xi_m=\lambda_m\mathrm N^{-m}.
$$
They are primitive of conductor $2\delta17$: each indicated finite exponent is nontrivial at its respective prime. At $m=-1$ one has $\xi_{-1}((a))=\varepsilon_{j,h}(a)\bar a$. Write $\nu=\xi_{-1}^c$, the $(1,0)$ character. Its restriction to rational idèles is $\epsilon_K\mathrm N$, and on ideals
$$
 \nu((a))=a\,s_\delta(a)\omega_2(a)^{-j}\zeta_9^{-hk}.
$$
Consequently all five associated theta series are weight-two newforms with trivial nebentype and level $3\mathrm N(2\delta17)=102^2$. The two $j=1$ characters have coefficient field $K$ as Hecke characters. In fact they are the characters of $E_{17^2}$ and $E_{17^4}$, respectively. The base curve $y^2=x^3+1$ has ideal value $as_\delta(a)\omega_2(a)^{-1}$; the $17$-th sextic twist contributes the local idèle unit $z^{48}$ by [R290, §1](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md). For twist exponents $2,4$ this gives $r^{6},r^{12}$ at a generator with $\bar a/a=r$, namely $\omega,\omega^2$ since $r^3=\omega^2$. The factors at $2$ are unchanged as $17$ is a sixth power there; the even twist exponents leave the $3$-part unchanged. This optional identification is unnecessary for the analytic-rank certificates. The three $j=2$ characters form one $\operatorname{Gal}(\mathbf Q(\zeta_9)/K)$ orbit, with coefficient field $\mathbf Q(\zeta_9)$.

## Actual Schwartz vectors

Take $\chi_m=\lambda_m\mathrm N^{-m-1/2}$, the trivial torus character and $\alpha=17$. The local dichotomy uses the same polarization as R290. Both dyadic unit characters are primitive cubic, with value $-1$ at $2$. Their $\mathbf F_4$ Gauss sums are both $2$ and $\chi_2(\delta)=1$, giving the sign $+1$ for the half-trace additive character. At $3$ the unit character is $s_\delta$ and $\chi_3(\delta)=-i$: the other principal idèle factors are $1$ at $2,17$ and $i$ at infinity. Thus the $3$-sign is $-1$ as in R290. At $17$ the uniformizer has value $-1$ and the nontrivial unit character has value $+1$ at $\delta$. It is trivial on rational units, so the sum in the nonzero trace-zero fiber is $16$, in every other trace fiber $-1$, and the Gauss sum is $17$. Its epsilon factor and dichotomy sign are both $-1$. Infinity has positive sign at these classical $m$. These are precisely the norm signs of $\alpha=17$.

At $2$ use R290's $f_A=e_0-e_2$, $f_B=e_1+e_3$, $e_i=1_{i/2+2\mathbf Z_2}$. With $t_2=(1+\sqrt3)/\sqrt2$, the two invariant vectors are
$$
 \phi_{2,j}=f_A+w_j f_B,\qquad w_2=t_2,\quad w_1=-1/t_2.
$$
Indeed R290's idèle character is $\omega_2$, which here is $j=2$. Its $\omega$ matrix is unitary, with eigenvalues $1,\omega$ and invariant column $(1,t_2)$. The finite idèle character for $j=1$ is its inverse. Upon this change the splitting at $\omega$ gains $\omega^2$ from $\delta(\omega-1)\bmod2$; the splittings at $g_*$ and $-g_*$ do not change (their unit parts in (A3) reduce to $1$). Those two operators fixed the entire displayed dyadic plane. Thus the second invariant line is the orthogonal column $(1,-1/t_2)$. At $3$ take $1_{3^{-1}\mathbf Z_3}$; all other finite places away from $17$ are spherical.

At $17$ the parameter is R290's odd-conductor lattice. In its finite $\mu_4$ Weil model the required character is
$$
 \tau_{j,h}((-1)^e r^k)=(-1)^e\zeta_9^{-hk}.
$$
Indeed the unit idèle character in Hilbert 90 coordinates $g=z/\bar z$ is $\zeta_9^{hk}$, and the unramified base splitting supplies $\eta_0((-1)^er^k)=(-1)^e$. All five characters are odd and different from the missing $\eta_0$. Apply the finite character projector to the first coordinate vector with nonzero projection and denote the resulting odd real algebraic vector by $f_h$. This is a one-dimensional line by Yang's finite nonsplit torus theorem. Reality follows from $\overline{W(g)}=W(g^{-1})$ in [R290, (14)](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md). Its local Schwartz function is $\sum f_h(a)1_{a/17+\mathbf Z_{17}}$. These are the actual finite test vectors.

## The whole original five-dimensional space

Write $\kappa=51\sqrt3$, $s=(1+\delta/3)/2$, $\operatorname{Per}(E,dz)=\Omega(\mathbf Z+s\mathbf Z)$ with $\Omega>0$, and $h_\infty=\sqrt\kappa/(204\pi i)$. With $v_j=(1,w_j,-1,w_j)$ on $\mathbf Z/4$, the actual rational lattice $l/102$ has coefficients
$$
 B_l=v_j(l) f_h(3l\bmod17).
$$
The Hermite generating series $\sum b_m T^m/m!$ equals $F^{\rm raw}(\Omega h_\infty T)$, where
$$
 F^{\rm raw}(\Omega v)=e^{34\sqrt3\pi v^2}
  \sum_l c_l e^{\pi i s l^2/34+2\pi ilv},
 \qquad c_l=B_l e_{136}(-l^2).
$$
Here $e_q(v)=e^{2\pi iv/q}$; the Gaussian and the phase follow directly from $e^{-\pi\kappa(l/102)^2}$. As $v_j(l+2)(-1)^l=-v_j(l)$, $c_{l+34}=c_l$ and the mother has the automorphy of $\sigma^{34}$. The rational unit $\omega$ acting on the theta sum for $m=5$ forces $b_n=0$ unless $n\equiv5\bmod3$; oddness makes $n\equiv5\bmod6$. After division by $\sigma^{34}$ these are the regular sections $xy A(x^3)$ of the indicated pole order. The finite tensor product and CRT give five independent mother functions: for fixed dyadic data the distinct torus eigenlines are independent, and the two dyadic vectors are independent. This exhausts dimension five.

As in [the degree-seventeen proof](../notes/2026-12-07-the-three-reflected-degree-seventeen-unit-moments.md), the common coefficient model with $c_{l+34}=c_l$ has algebraic clock and shift matrices for the two $34$-torsion translations (the Fourier change of basis above is algebraic). Scale each lift to have order $34$; its ratio to an algebraic order-$34$ lift is a $34$-th root of unity. The clock has distinct eigenvalues and the shift cycles them. Schur's lemma shows that this coefficient structure agrees up to a common scalar with the rational-function model over $\overline{\mathbf Q}$. Dividing each raw mother by its first nonzero derivative in $z$ gives five algebraic sections $F_{j,h}$ forming a basis. Their Taylor coefficients are real, since all surviving weights are odd, the raw Hermite coefficients are real and $h_\infty$ is purely imaginary.

## Five simple zeros

The [integer interval certificate](../scripts/certify_degree34_reflected_character_ranks.mjs) encloses the following values for $g=\theta_\nu$.

| $(j,h)$ | $g(i/204)$ | $g(2i/102)$ | $L'(g,1)$ |
|---|---:|---:|---:|
| $(1,3)$ | $[-3.98,-3.95]$ | $[0.98,1.01]$ | $[4.38,4.65]$ |
| $(1,6)$ | $[-4.04,-4.01]$ | $[0.99,1.02]$ | $[4.89,5.18]$ |
| $(2,1)$ | $[5.10,5.13]$ | $[-1.29,-1.26]$ | $[3.43,3.72]$ |
| $(2,4)$ | $[-4.27,-4.24]$ | $[1.05,1.08]$ | $[4.65,4.94]$ |
| $(2,7)$ | $[-8.90,-8.87]$ | $[2.21,2.24]$ | $[5.01,5.30]$ |

The coefficients are counted from the displayed ideal character using $a+b\omega$, $a>b\ge0$, with the norms prime to $2,3,17$. The Fricke relation $g(i/(102u))=W u^2 g(iu/102)$ proves $W=-1$ in each row from the first two intervals. Thus $L'(g,1)=2\sum a_n E_1(2\pi n/102)/n$. The sums stop at $704$, $|a_n|\le 2n$, and the common tail bounded by $2\sum_{n>704}n(971/1000)^n$ is less than $1/100$. The decay bound and the tail inequality are verified in the certificate. All remaining real interval calculations use the directed integer operations and monotone integral bounds described in [the degree-seventeen central-value certificate](../notes/2026-12-07-three-simple-central-zeros-and-the-reflected-katz-values.md).

## Katz interpolation and the common independent logarithms

For each of these physically normalized mothers, Yang's actual square gives
$$
 {(2\pi/\sqrt3)^m L(\lambda_m,m+1)\over m!\Omega_\infty^{2m+1}}
 =k_{j,h}(-\omega/34)^m\big(F_{j,h}^{(m)}(0)/m!\big)^2,\quad
 \Omega_\infty=s\Omega,\quad k_{j,h}\in\overline{\mathbf Q}^\times .
$$
Here is the constant before algebraic Taylor normalization. Writing $F^{\rm raw}=C F_{j,h}$, let $\mathfrak n=3(1+w_j^2)\sum_a|f_h(a)|^2$. The Yang sets are $S_1=\{2,17\},S_2=\varnothing$, giving $c(0)=17/27$, torus volume ratio $6$ and
$$
 D={2L(1,\epsilon_K)\sqrt{2\kappa}\over6c(0)\,\mathfrak n},\qquad
 k_{j,h}={D|C|^2\over s\Omega}.
$$
Indeed $L(\lambda_m,m+1)=D(4\pi)^m|b_m|^2/m!$ and $(2\pi/\sqrt3)(4\pi)|h_\infty|^2/s^2=-\omega/34$. CM critical-value algebraicity at the first nonzero Taylor coefficient makes $k_{j,h}$ algebraic.

Let $\pi=\psi_E(\mathfrak p)$, $b=\bar\pi$ in the embedding with $v_p(\pi)=1$. Along $m=(p-1)p^r-1$ the two ordinary Euler factors equal $1-\varepsilon_{j,h}(\pi)\pi^m/b^{m+1}$, since $\varepsilon_{j,h}(\bar\pi)=\varepsilon_{j,h}(\pi)^{-1}$. They tend to one as ordinary integers $m$ tend to infinity. The full moment is $\Omega_p^m F_{j,h}^{(m)}(0)$, its nonunit part tends to zero, and its unit part tends to $N_p(F_{j,h})$. The actual characters $\xi_m$ approach $\xi_{-1}$ on the same ray class branch. Primitive lattice-period Katz interpolation, in the convention of R295, gives the exact limit
$$
 \mathcal L_{\mathfrak p}(\xi_{-1})=
 34(-\omega)^{-1}k_{j,h}\Omega_p\,N_p(F_{j,h})^2 .
$$
This limiting argument works at all the stated good split primes. It also removes the strong-ray restriction from the unary injectivity conclusion in the degree-seventeen proof, replacing $34$ with $17$ and retaining that family's finite $\varepsilon(\pi)$ before taking the limit.

For the $(1,0)$ character $\nu$ the sign, central simple zero, rational restriction and conductor just proved verify Bertolini–Darmon–Prasanna's Theorem 2, including exact exponent one at $\delta$. The two $j=1$ rows give non-torsion points on two $K$-nonisogenous elliptic curves. The three $j=2$ rows relabel the coefficient action on one $K$-simple CM threefold, with three independent algebraic eigen-differentials; the rank over the coefficient field is one. These assertions follow from BDP Theorem 2.5 and the rank-one assertion preceding Theorem 2: the Tate module has six distinct characters, leaving the coefficient field as the full endomorphism algebra over $K$. Neither elliptic curve is a $K$-isogeny factor of the threefold, and the two elliptic Hecke characters of type $(1,0)$ differ at $17$. After transport by isogeny and multiplication by coefficient-field elements, use one point from each of the three simple factors. The cyclic subgroup of their product point is Zariski dense: its connected closure is defined over $K$, projects onto each simple factor, and a proper abelian subvariety of their product cannot project onto every pairwise nonisogenous simple factor, by Poincaré reducibility.

BDP's formula and its Proposition 2.15(1) identify $\Omega_p N_p(F_{j,h})$ with nonzero algebraic multiples of the five eigen-coordinates of the logarithm of this single product point. This takes a square root for each individual equality. The $p$-adic analytic subgroup theorem excludes any nonzero algebraic linear relation among those coordinates, since the cyclic subgroup is Zariski dense. This proves the asserted injectivity, with no hypothesis on a quadratic relation or on $\Sha(E/\mathbf Q)$.

## The actual marked source

Let $U=\sigma^{17}xy(X-8B)$ and $V=\sigma^{17}xy(X^2-4BX/7+16B^2/7)$, so that $UV=S$. For $F=-\sigma^{17}(X+B)(X-8B)$ one has $tF=U$. Apply the [marked dilation formula](../notes/2026-12-07-a-nonzero-marked-derivative-through-the-original-zero-mass-plane.md) to the ordinary derivative $\mathcal A(a)$ of $F(z)V(z)t(az)$; its integral uses $u+av\in\mathbf Z_p^\times$. Then
$$
 \mathcal A(1)=J_p(S),\quad
 \mathcal A'(1)={\Omega_p\over\log_p(1+p)}N_p(FV Dt),\quad
 FV Dt=-\sigma^{34}xy(X-2B)(X-8B)(X^2-4BX/7+16B^2/7).
$$
The last section belongs to the original five-dimensional space and is nonzero. Thus $\mathcal A'(1)\ne0$. If the usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, R295 forces $\mathcal A(1)=0$, hence $1$ is then an exact simple zero in this auxiliary mark. Deciding whether the original value $\mathcal A(1)$ itself is nonzero for infinitely many $p$ requires a further arithmetic comparison.

Primary sources: [Yang, theta liftings, Theorems 1.11, 2.6, 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf), [Yang, odd-conductor lattice model and the missing quadratic character](https://people.math.wisc.edu/~tonghaiyang/lattice.pdf), [Bertolini–Darmon–Prasanna, Theorems 2 and 2.5, Lemma 2.14, Proposition 2.15](https://sites.lsa.umich.edu/kartikp/wp-content/uploads/sites/1326/2024/07/BDP2.pdf), [Castella–Wan, Remark 2.2 and Theorem 2.4](https://web.math.ucsb.edu/~castella/Perrin-Riou-print.pdf), [Pham, Theorem 3, analytic subgroup theorem](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.325.pdf).
