# R1330 — 六个固定原中心上的统一 Ramanujan 多项式

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-a-universal-ramanujan-polynomial-at-the-six-fixed-physical-centers.md)。以下保留全部证明正文。

# A universal Ramanujan polynomial at the six fixed physical centers

Let $\omega=(-1+\sqrt{-3})/2$. Use the ordered $72$-division frame, the six cyclic twelve-subgroups $H_i$, and the six multipliers $c_i=1,-1,-1,\omega^2,\omega,\omega^2$ of [the original six-branch comparison](R1323-one-descending-three-isogeny-and-the-complete-six-physical-two-neighbors.md). We use its unaveraged normalization and the actual differential $-3\,d(c_4'/D_3)/(c_6'/D_2)$ on each branch. Use the fixed projective Picard–Fuchs parameter $\tau=B(t)/A(t)$, $\tau'(0)=1$, for $E_t:y^2=x^3+tx+1$. Write $h_m=[\tau^m]\ell_{\rm six}(\tau)$ where the primitive is centered at $t=0$.

All the following input is taken at the six **fixed characteristic-zero points** over $t=0$. Let $a_i,b_i$ be the short coefficients of the differential-preserving Vélu quotient, $s_i=\sum_{h\in H_i-\{O\}}x(h)$, and let $D_{2i},D_{3i}$ be its roots of the discriminant from the single common ordered two- and three-frame of the comparison. Define
$$
 Z_i=-s_i/6,\qquad Q_i=-a_i/108,\qquad R_i=b_i/432,\qquad
 G_i=-D_{2i}/(72D_{3i}).                                           \tag{1}
$$
These four algebraic numbers per branch do not change with the weight or the study prime. Define
$$
 {\cal D}=\tfrac{Z^2-Q}{12}\partial_Z+
          \tfrac{ZQ-R}{3}\partial_Q+\tfrac{ZR-Q^2}{2}\partial_R,\qquad
 P_0=1,\quad P_{n+1}=({\cal D}+Z/6)P_n .
$$
Then for every $m\ge1$,
$$
 m!\,h_m=\sum_{i=1}^6 c_i G_i P_{m-1}(Z_i,Q_i,R_i).                 \tag{2}
$$
In particular the original third-digit test at every sufficiently large inert $p$ takes the single fixed-center arithmetic form
$$
   \sum_i c_iG_i P_p(Z_i,Q_i,R_i)\notin p^3\mathcal O.              \tag{3}
$$
Here $\mathcal O$ is the unramified integer ring containing the centers at the chosen study place. Indeed $v_p((p+1)!)=1$, and the original numerator is known to satisfy $h_{p+1}\in p\mathcal O$. The [first-shell test](R1305-one-complete-first-shell-integral-for-the-original-heegner-derivative.md) reads $-h_{p+1}/(p\lambda_p)$ up to the previously specified fixed comparison unit. This is the same sufficient test for finiteness of the entire usual primary group of $E_{24}$, not an implication from separate branch values. Equality (2) also holds before imposing a study prime.

## The common horizontal coordinate and actual initial conditions

Write $z$ for the source upper-half-plane variable, with center $z_*=\omega$. In a horizontal period basis the projective coordinate is exactly $\tau=\kappa x$, $x=(z-z_*)/(z-\bar z_*)$, where $\kappa$ is fixed by $\tau'(0)=1$ in the algebraic $t$ parameter. Every branch uses a real affine fractional-linear map $z_i=(a z+b)/d$ with $ad=12$, and hence its two conjugate center values give the *identical* Cayley parameter $x$. Set $V_i=2\pi i(z_{i*}-\bar z_{i*})$ and write $E_2,E_4,E_6$ for the normalized Eisenstein series at $z_i(x)$. Consider the three functions
$$
 Z=\kappa^{-1}\{V_i(1-x)^{-2}E_2+12(1-x)^{-1}\},\quad
 Q=\kappa^{-2}V_i^2(1-x)^{-4}E_4,\quad
 R=\kappa^{-3}V_i^3(1-x)^{-6}E_6.
$$
Ramanujan's three differential identities give $d/d\tau={\cal D}$ on this triple. A scalar multiple of the normalized density $V_i\eta(z_i)^4/(\kappa(1-x)^2)$ satisfies $G'=ZG/6$. We now compute the scalar and all center values using the original ordered normalization.

Use the analytic lattice model $x=\wp,\ y=\wp'/2$ for $y^2=x^3+ax+b$, with invariant differential $dx/(2y)$. For $\Lambda=\Omega\langle z,1\rangle$ its invariants are $c_4=(2\pi)^4 E_4/\Omega^4$ and $c_6=(2\pi)^6E_6/\Omega^6$, as follows from $c_4=720G_4$ and $c_6=30240G_6$ with $G_k=\sum'_{\lambda\in\Lambda}\lambda^{-k}$. For the *source* Cayley coordinate this gives $Q=\theta^2 c_4(t)$ and $R=\theta^3 c_6(t)$, with $\theta$ holomorphic and nonzero and $\theta(0)=V\Omega_0^2/((2\pi)^2\kappa)$. Here $V=2\pi i(z_*-\bar z_*)$. Since $c_4=-48t$, $c_6=-864$, and $dt/d\tau=1$ at the center, the equation $Q'=(ZQ-R)/3$ there gives $-48\theta(0)^2=288\theta(0)^3$. Thus $\theta(0)=-1/6$. On the differential-preserving target lattice the second period is $\Omega_i=d\Omega_0/12$, while $V_i=(a/d)V$. Consequently $\theta_i=\theta(0)/12=-1/72$ for *every* target. This proves the two middle values of (1).

Define $G_2^*(\Lambda)$ as the coefficient of $\lambda$ in the real-linear zeta quasi-period:
$$ \zeta_\Lambda(z+\lambda)-\zeta_\Lambda(z)
    =G_2^*(\Lambda)\lambda+\frac{\pi}{\operatorname{area}\Lambda}\bar\lambda .
$$
The usual weight-two identity gives $G_2^*(\Lambda)=(\pi^2/3\Omega^2)(E_2(z)-3/(\pi\operatorname{Im}z))$ in this presentation. In particular $Z(0)=12\theta_i G_2^*(\Lambda_i)$. The source $G_2^*$ vanishes by its cubic symmetry. On passing to a superlattice $\Lambda_i$ the identity of elliptic functions
$$
 \wp_{\Lambda_i}(z)=\sum_{h\in H_i}\wp_\Lambda(z+h)-s_i
$$
follows from the common principal parts and the constant term at zero. Integrating its negative and comparing quasi-periods for $\lambda\in\Lambda$ gives
$G_2^*(\Lambda_i)=12 G_2^*(\Lambda)+s_i=s_i$, since the inverse area scales by 12. Thus $Z(0)=-s_i/6$, including the sign of the quasi-period correction.

For any nearby point of the disk continue the quotient factor $\theta_i(x)$ and the ordered discriminant roots. The unique solution $G'=ZG/6$ with $G(0)=\theta_i D_{2i}/D_{3i}$ satisfies $G^6=(Q^3-R^2)/1728$, by the three differential equations and the initial identity. Continuity and its initial value give $G=\theta_i(x) D_2(x)/D_3(x)$ on the marked germ. Hence $Q/G^2=c_4'/D_3$ and $R/G^3=c_6'/D_2$. Differentiating $Q/G^2$ gives $-R/(3G^2)$, and therefore the density of the original differential $-3d(c_4'/D_3)/(c_6'/D_2)$ in $\tau$ is exactly $G$. This proves the last value in (1) without choosing independent roots on the six targets. Repeated differentiation now proves (2). All initial values are fixed algebraic numbers as displayed in (1); the intermediate complex periods have disappeared. Away from the finite old bad set the prime-to-$p$ torsion differences and discriminants used in (1) are units wherever they occur as denominators.

## The two automatic Hasse congruences and the part needed to precision three

Put $U_n=P_n(0,Q,R)$. Assign degrees $1,2,3$ to $Z,Q,R$. Weighted homogeneity and the commutator with $\partial_Z$ give
$$
 \partial_Z P_n=\frac{n(n+1)}{12}P_{n-1},\qquad
 U_{n+1}=-\frac R3\,\partial_Q U_n-\frac{Q^2}{2}\,\partial_R U_n
           -\frac{n(n+1)}{144}Q\,U_{n-1}.                         \tag{4}
$$
Indeed $[\partial_Z,{\cal D}+Z/6]$ equals the weighted Euler operator plus $1$, divided by $6$. The second formula is obtained by putting $Z=0$ in the defining recurrence. Take $U_0=1,U_1=0$. All coefficients lie in $\mathbf Z[1/6]$. Iterating the first equality of (4) gives the exact coefficient
$$
 [Z^r]P_n=\binom nr\frac{(n+1)!}{(n+1-r)!\,12^r}U_{n-r}.
$$
In particular for $p>3$
$$
 \begin{split}
 P_p\equiv {}&U_p+\frac{p(p+1)}{12}U_{p-1}Z
    +\frac{(p+1)!}{12^p}Z^p\\
 &-p^2\sum_{r=2}^{p-1}\frac{(r-2)!}{r12^r}U_{p-r}Z^r
                 \pmod{p^3}.                                      \tag{5}
 \end{split}
$$
For the middle range, $\binom pr/p\equiv(-1)^{r-1}/r$ and $(p+1)!/((p+1-r)!\,p)\equiv(-1)^{r-2}(r-2)!$. Formula (5) retains every term visible by the third-digit test.

Write $A_p=E_{p-1}$ and $B_p=E_{p+1}$ in the level-one integral ring of modular forms at $p$. In the homogeneous polynomial ring $\mathbf F_p[Q,R]$ one has
$$
 P_p\equiv A_p B_p/6,\qquad P_{p-1}\equiv A_p^2\quad(p\text{ inert}). \tag{6}
$$
For the first formula (4) already removes all $Z$ terms modulo $p$, including $Z^p$ whose coefficient is divisible by $p$. Substitute the usual Fourier series $Z=E_2,Q=E_4,R=E_6$. With $\Theta=q\,d/dq$ and $f=\eta^4$ we have $P_n=(\Theta^n f)/f$ in the fractional Fourier parameter $q^{1/6}$. Fermat's congruence gives $\Theta^p f=\Theta f\bmod p$, and $\Theta f/f=E_2/6$. The Fourier expansions of $A_p,B_p$ reduce to $1,E_2$. The first equality follows from the fixed-weight $q$-expansion principle in weight $2p$. For the second, (4) gives $\partial_ZP_{p-1}=0\bmod p$, and no exponent $p$ can occur. The normalized newform $\eta(6z)^4$ has CM by $\mathbf Q(\sqrt{-3})$ ([form 36.2.a.a](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/36/2/a/a/)). Its Hecke recurrence at an inert $p>3$ reads $a_{pn}=-p a_{n/p}$ with $a_{n/p}=0$ if $p\nmid n$. Thus all Fourier terms removed by $\Theta^{p-1}$ vanish already modulo $p$, giving the second identity in weight $2(p-1)$.

All six fixed elliptic curves have supersingular reduction at these inert good primes, since each is prime-to-$p$ isogenous to the source CM curve. Their scaled $Q_i,R_i$ are valid common modular invariants up to a unit Hodge factor. Hence (6) makes $P_p(Z_i,Q_i,R_i)$ and $U_{p-1}(Q_i,R_i)$ divisible by $p$. Each branch individually contributes an integral $h_{i,p+1}$. The original zero-mass relation for the *weighted* numerator gives the further divisibility of their sum by $p^2$ in (3). The remaining residue tests the whole combination (5), which still contains $U_p$ at the six fixed supersingular lifts.

## Check with only scalar arithmetic at 71

In $(\mathbf Z/71^3)[\omega]$, use the lifts of $\bar P=(3\omega,40+9\omega)$ and $\bar Q=[\omega]\bar P$ on the **central** curve, as in the independent deformation calculation at 71. Each lift can be found by two simple-root Hensel steps at $t=0$. Compute only the six kernels, their Vélu invariants, and the four values (1). Apply $P_{71}$ there. In order the six values $c_iG_iP_{71}(Z_i,Q_i,R_i)$ are
$$
 (323476,0),\ (69012,77106),\ (349817,280805),\
 (28897,0),\ (299833,105577),\ (194256,252334).
$$
Pairs give the coefficients of $1,\omega$. They sum to $(191558,0)=(38\cdot71^2,0)$ modulo $71^3$. Since $72!/71\equiv4827\bmod5041$, (2) independently gives $h_{72}=(2343,0)\bmod5041$. The calculation takes no positive-order deformation coefficients of the source, the quotient curves or their $72$-division points. It checks the six marked center values and their comparison with the full differential. It supplies one prime, and gives no frequency estimate for (3).

## A fixed Frobenius and the logarithm in the last digit

Let $L=K(E_0[72])$ with $E_0:y^2=x^3+1$. This field is Galois over $\mathbf Q$, and contains every term in (1). Take the place over $71$ and the ordered characteristic-zero basis $(Q,P)$ obtained by lifting the particular points of the $71$ certificate. Let $g$ denote arithmetic Frobenius there. It acts on $K$ by conjugation. On the ordered $72$-frame its matrix is
$$
         gQ=-P,\qquad gP=-Q.                                          \tag{7}
$$
Indeed in the residue field $x(P)=3\omega$, so $x(P)^{71}=3\omega^2=x(Q)$, and $(40+9\omega)^{71}=31-9\omega=-(40+9\omega)\bmod71$. This proves the second formula by injectivity of reduction on $72$-division. The first follows by conjugating the CM endomorphism $\omega$. In particular $g^2=1$.

Put $W_i=c_iG_i$ and $D_g=\sum_iW_i\,g Z_i$, a fixed algebraic number. The explicit center table gives $D_g\bmod71=17$: for this single computation conjugate $a+b\omega$ to $a-b-b\omega$ in the residue field, without conjugating $W_i$. The six individual coefficients $W_i gZ_i\bmod71$ in the order of the table are
$$
 (12,0),\ (16,37),\ (50,34),\ (56,0),\ (66,36),\ (30,35).
$$
Their sum is $(17,0)$. Thus $D_g\ne0$ in characteristic zero. On the positive-density set of rational primes in the Frobenius conjugacy class of $g$, choose a place $\mathfrak p$ with Frobenius exactly $g$. These primes are inert in $K$. At every such sufficiently large $p$, divide the original unconditional zero-mass divisibility $\sum_i W_iP_p(Z_i,Q_i,R_i)\in p^2\mathcal O_{\mathfrak p}$ by $p$. Use (5), $U_{p-1}(Q_i,R_i)\equiv0$, $12^p\equiv12$, Wilson's congruence $(p+1)!/p\equiv-1$, and $Z_i^p\equiv gZ_i\bmod\mathfrak p$. The result is
$$
 \frac1p\sum_i W_i U_p(Q_i,R_i)\equiv \frac{D_g}{12}\pmod{\mathfrak p}.
                                                                         \tag{8}
$$
Hence on this positive-density set, outside a finite set, the contribution independent of $Z$ has valuation exactly one. The $Z^p$ contribution has the same valuation and cancels it in the original sum.

The logarithmic term in the next digit is also a nonzero *physical six-term combination* at full logarithmic precision. To see this, first compute one common norm of its arguments. Write the order-four part of $H_i$ as $C_4$, with unique point of order two $(e,0)$, so $e^3=-1$. The generator of $C_4$ has abscissa $eu$ where $u^2-2u-2=0$, by the duplication formula: the equation for $x([2]S)=e$ becomes $(u^2-2u-2)^2=0$. Thus $s_4=e(1+2u)$. On the four-quotient the Vélu coefficients satisfy $a_4/e^2=-15(5+4u)$ and $b_4=274+420u$. The horizontal three-line consists on the source of $(0,\pm1)$ and $O$. For $(0,1)$ the contribution of $(e,0)$ to the quotient abscissa is $-3e$. The two order-four points contribute $4/(eu)^2-2eu$, by adding the usual chord slopes of these opposite translates. Using $u^{-2}=(3-u)/2$ gives total $-9e$. The other three cyclic lines on the quotient have abscissas $ez$ with
$$
        z^3-9z^2-(69+120u)z-475-600u=0 .                             \tag{9}
$$
In fact the monic three-division polynomial in $z$ is $z^4+2(a_4/e^2)z^2-4b_4 z-(a_4/e^2)^2/3$; remove its known linear factor $z+9$. The lattice quasi-period relation used for (1), applied successively at degrees four and three, gives $s_i=3s_4+2ez$. Therefore $Z_i=(-e)D$ where $D=(3(1+2u)+2z)/6$. Eliminating $u,z$ gives
$$
 46656D^6-699840D^5+1714608D^4-1312416D^3
             +948348D^2-341820D+41101=0.                              \tag{10}
$$
For example, substitute $z=(6D-3(1+2u))/2$ in (9) and take $64$ times the resultant with $u^2-2u-2$. The monic reduction of (10) at $7$ is $b(X)=X^6-X^5+2X^2-3X-3$. Modulo $b$ one has $X^{7^2}=2X^5-2X^4+2X^3+2X^2-X$, $X^{7^3}=3X^4-3X^3+X^2+2X-1$, and $X^{7^6}=X$. The first two remainders minus $X$ have gcd one with $b$. Hence (10) is irreducible. Its constant-to-leading ratio is $(23\cdot1787)/46656$. Because $-e$ is a root of unity, the additive homomorphism
$$
      v:L^\times/\mu(L)\longrightarrow\mathbf Q,\qquad
      v(u)=v_{23}(N_{L/\mathbf Q}u)/[L:\mathbf Q]
$$
takes value $1/6$ on every $gZ_i$.

The tensor $\sum_i W_i gZ_i\otimes[gZ_i]$ in $L\otimes_{\mathbf Z}(L^\times/\mu(L))$ is consequently nonzero: applying $1\otimes v$ yields $D_g/6$. Outside finitely many primes all arguments are local units. Take a multiplicatively independent basis of the subgroup generated by them modulo torsion. Its $p$-adic logarithms are linearly independent over $\mathbf Q$, since the kernel on algebraic local units is torsion. By [Brumer's theorem](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784) they are linearly independent over the algebraic numbers. This proves
$$
      {\cal L}_{g,\mathfrak p}=\sum_i W_i gZ_i\log_p(gZ_i)\ne0.         \tag{11}
$$
At the chosen Frobenius places, $Z_i^p/(gZ_i)$ is a principal unit and its logarithm equals $p\log_p Z_i-\log_p(gZ_i)$. Expansion to the first principal digit yields
$$
    \sum_i W_i\,\frac{Z_i^p-gZ_i}{p}
        \equiv-{\cal L}_{g,\mathfrak p}/p\pmod{\mathfrak p}.
                                                                         \tag{12}
$$
This is precisely the first correction in the $Z^p$ term of (5), where the prefactor has valuation one. Formula (11) gives no upper bound of one on its logarithmic valuation. Even such a bound on this summand would still leave the $U_p$, $U_{p-1}$ and middle $U_{p-r}$ contributions in (5). The positive-density conclusion (8) concerns the first, canceled digit; infinitude for the full third-digit test (3) remains open.
