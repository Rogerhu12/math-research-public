# R1465 — 共同普通提升的五十个范数五项与三个原对数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-fifty-ordinary-norm-five-terms-and-the-three-straight-projective-periods-of-the-common-lift.md)。以下保留全部证明正文。

# The fifty marked terms at five and three projective logarithms of the common ordinary lift

Write $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and $\mathcal B=K+jK$, where $j^2=-1$ and $jz=\bar z j$. We use the definite weight-two transfer of $\pi=\operatorname{AI}_K\phi_{-2}$, trivial central character, and the original ordinary split study ray $\varpi,\bar\varpi\equiv1\bmod720$. The projective slope has the convention $j:t\mapsto-1/t$. Let $I_f$ be the ordinary angular distribution of an old vector $f$, with the physical root and parent subtraction of [the ordinary Brandt calculation](../notes/2026-12-08-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-the-three-original-logarithmic-periods.md). Define
$$
 U(t)={\bf1}_{\mathbf Z_p^\times}(t),\qquad L(t)=U(t)\log_p t,\qquad J_f=I_f(L).
$$
Here $L$ is zero off the units, including zero and infinity. All coefficient scalars below refer to the particular unitary vector normalizations specified here, interpreted at the common coefficient place. They compare definite integrals. Comparison of each with an independently normalized unary product retains that row's physical scalar.

Use the [three cubic columns](../notes/2026-12-09-the-three-cubic-characters-of-the-common-lift-and-the-empty-split-tree-component.md) and the [alternating physical tensor](../notes/2026-12-09-an-alternating-rank-zero-tensor-and-one-original-rank-two-output-on-the-same-binary-row.md). Write $\eta_a$ for the cubic Kummer character of the parameter $a$, so $\phi_{-2a^2}=\phi_{-2}\eta_a$. The native character is $\Omega_0=\eta_2$ with pair $(-8,-32)$. Its dyadic, ternary and quinary unit vectors are denoted $f_2,f_3,f_5$; $f_5$ is spherical. Write $f_0$ for their global tensor with the original remaining spherical factors. Set $q=1+2j$, of norm five. Its action on the study slope is
$$
               H(t)=\frac{t-2}{2t+1},\qquad H^{-1}(t)=\frac{t+2}{1-2t}.       \tag{1}
$$
The two maps are distinct. In the convention $R(g)v(z)=v(g^{-1}z)$ for a compact projective realization, rational invariance with the right automorphic action gives
$$
              I_{R(q_{235})f}(\Psi)=I_f(\Psi\circ H).                 \tag{2}
$$
Indeed in the former evaluation subtract the same parent as in the latter and remove the left rational element $q$. The old components at $2,3,5$ are removed and at $p$ the direction is transported by $q^{-1}$; changing direction variables gives the displayed positive precomposition. The element is a unit at $p$, fixes the root, preserves the stabilizing eigenvalue, and every other finite component is a spherical unit. We use (2) for full sections and tests; application to a local toric projection alone would change it.

## The dyadic five coefficients

At two $\pi$ is the spherical representation of $E_{16}$ twisted by $\chi_{-2}(\det)$, since $16(-2)^3=2^6(-2)$. The stripped compact picture uses $T_2=\mathcal O_{K,2}^\times/\mathbf Z_2^\times$. In the native physical line the character is $\gamma=\eta_{2,2}$ with $\gamma(\omega)=\omega^{-1}$ and $\gamma(\delta)=1$. We fix the residual cubic convention this way throughout; simultaneous inversion changes both cubic labels. Its stripped toric character is $\gamma\tau$ where $\tau=\chi_{-2}\circ N$. Its compact function, of norm one, is $z\mapsto\overline{(\gamma\tau)(z)}$. With this convention the actual right $T_2$-eigencharacter after restoring the determinant twist is $\gamma$.

The order-twelve projective unit quotient modulo eight is represented by
$$
 z=\omega^\ell\delta^b e^c,\qquad e=1+4\omega,\quad
 \ell=0,1,2,\quad b,c=0,1.
$$
Indeed $\delta^2=-3$ is central, $\delta$ gives the order-two principal class modulo four, and $e$ the last binary digit. We have $\tau(\delta)=+1,\tau(e)=-1$ since $N\delta=3,Ne=13$. Identify the rational $j$ with $r$ times conjugation, where $r=1+t\omega$, $t^2-t+2=0$, $t\equiv6\bmod8$. This root exists by Hensel lifting and $Nr=-1$; also $r\equiv\delta e\bmod8$. This chooses the compact chart without changing the embedded torus. The root-fixing $q_2$ has determinant five and hence restored multiplier $\chi_{-2,2}(5)=-1$. Its inverse acts projectively by $z\mapsto z-2r\bar z$. The cubic character of the ratio to $z$ is one. The ratio of the actual translated compact function to the initial one on this representative is therefore
$$
 -\chi_{-2,2}\big(-3-2(-1)^b\operatorname{Tr}(r\omega^\ell)\big).
$$
Indeed $\bar z/z\equiv(-1)^b\omega^\ell\bmod4$ and the norm of $1-2r\bar z/z$ is $1+4Nr-2\operatorname{Tr}(r\bar z/z)$. The traces modulo four are $0,1,3$. For $b=0$ one obtains $(1,-1,1)$, and for $b=1$ one obtains $(1,1,-1)$.

Denote the dyadic output toric unit vector by $u_{a,s}$, with actual character taking $(\omega,\delta,e)$ to $(\omega^{-a},s,1)$, $a=0,1,2$, $s=\pm1$. Before restoring the twist this is the conjugate character function for the same label times $\tau$. Fourier inversion of the even triple $(1,0,0)$ and the odd triple $(0,-1,1)$ gives
$$
 R(q_2)f_2=\sum_{a,s} d_{a,s}u_{a,s},\quad
 (d_{0,+},d_{1,+},d_{2,+})=(1,1,1)/3,\quad
 (d_{0,-},d_{1,-},d_{2,-})=(-\delta,0,\delta)/3.                 \tag{3}
$$
For the odd triple the coefficient is $(-\omega^{1-a}+\omega^{2(1-a)})/3$. This supplies five nonzero terms. In these exact bases the rational normalizer acts by
$$
 R(j_2)u_{a,s}=-s\,u_{-a,s}.                                  \tag{4}
$$
The determinant here is one. The stripped character on $r\equiv\delta e$ equals $-s$ and the residual cubic is trivial on $r$. This factor is needed even when the two target labels have identical masses.

## The ternary and quinary unit vectors

At three $\pi_3$ is the transfer attached to $E_{16}$ since $-2$ is a square in $\mathbf Q_3^\times$. The division-algebra form of the conductor relation gives level two for its irreducible local transfer, with the level counted as the first $\ell$ for which $1+\mathfrak P_D^\ell$ acts trivially. Thus $1+\delta^2\mathcal O_D$ acts trivially and $1+\delta\mathcal O_D$ does not. See [Prasad, Compositio Math. 75, §6, conductor definitions and correspondence](https://www.numdam.org/item/CM_1990__75_1_1_0.pdf). In particular the residue additive module $(1+\delta\mathcal O_D)/(1+\delta^2\mathcal O_D)\simeq\mathbf F_9$ acts nontrivially. In the quotient by the center a lift of the residue rotation is $k=1+j$: $k^2=2j,\ k^4=-4$, and $\delta k\delta^{-1}=\bar k$ with $\bar k=1-j$ and $k\bar k=2$. Its action on additive labels is a quarter turn, and $\delta$ acts by a reflection. More explicitly the coordinates can be taken from $1+x\delta$ with $x\in\mathbf F_9=\mathbf F_3[j]$; conjugation by $k$ scales by $k/\bar k=j$, and conjugation by $\delta$ acts by the residue conjugation $j\mapsto-j$. The eight nonzero characters form the four axes and four corners. For each orbit its stabilizer in the projective residue dihedral group has order two. Its root spaces in an irreducible complex representation have multiplicity one: the stabilizer acts irreducibly on the multiplicity space with scalar cocycle, and a projective representation of a cyclic order-two group diagonalizes after scalar normalization.

The original middle line $\eta_{10,3}$ exists and is trivial on the torus units since $10\in1+9\mathbf Z_3$ is a cube. Its restriction to the real additive axis is trivial. This forces the axis orbit, since the annihilator of the real axis is the imaginary axis for the trace pairing. The nontrivial toric unit character of $f_3$ for $\eta_{2,3}$ therefore specifies one real root line: the polynomial for $\sqrt[3]{-2}-1$ is $X^3+3X^2+3X+3$, Eisenstein at three, and a totally ramified cubic stays ramified over the ramified quadratic $K_3$. We choose the phase of that line to be $f_3$. Since its character is cubic and $\delta$ has projective order two, $R(\delta)f_3=f_3$. Modulo $\delta^2$ and center, $q_3=1+2j\equiv 1-j\sim k^{-1}$. Hence
$$
 z_3=R(k^{-1})f_3,\quad z'_3=R(\delta)z_3=R(k)f_3,\quad
 w_\sigma=(z_3+\sigma z'_3)/\sqrt2,\quad
 R(q_3)f_3=(w_++w_-)/\sqrt2.                                 \tag{5}
$$
The two imaginary root lines are orthogonal. Each $w_\sigma$ has trivial torus unit character and actual eigenvalue $\sigma$ on the ramified uniformizer $\delta$. Moreover $R(j_3)z_3=z'_3$ and $R(j_3)z'_3=z_3$ by $k^2\sim j$. Thus $R(j_3)w_\sigma=\sigma w_\sigma$ with no change of basis.

At five let $C=\mathcal O_{K,5}^\times/(\mathbf Z_5^\times(1+5\mathcal O_{K,5}))$, of order six. The native vector $f_5$ is spherical and $a_5=0$. The six vectors $R(uq_5)f_5$ have pairwise inner products $-1/5$ off the diagonal and one on it: the tree distances are two and their sum is zero. For $\chi\in\widehat C,\chi\ne1$ put
$$
 z_\chi=\frac{\sqrt5}{6}\sum_{u\in C}\bar\chi(u)R(uq_5)f_5,\qquad
 R(q_5)f_5=\frac1{\sqrt5}\sum_{\chi\ne1}z_\chi .               \tag{6}
$$
These are unit vectors and $R(j_5)z_\chi=z_{\chi^{-1}}$; indeed $j$ commutes with $q$, inverts the projective torus, and fixes $f_5$.

## The whole operator and its straight observations

For $i=(a,s,\sigma,\chi)$ let $f_i$ be the tensor of $u_{a,s},w_\sigma,z_\chi$ with the unchanged remaining factors. Let $\nu_i$ be their product on the old torus. At the study prime use the sixth-root character $\xi_i$ specified by
$$
 \xi_i(\omega/\bar\omega)=\nu_i(\omega)=\omega^{-a}\chi(\omega),
 \qquad \xi_i(-1)=\nu_i(\delta)=s\sigma\chi(\delta).
$$
These formulas define the character on all of $\mu_6$. For $\Psi$ locally analytic put $P_\xi\Psi(t)=\frac16\sum_{\zeta\in\mu_6}\bar\xi(\zeta)\Psi(\zeta t)$. The two equalities in (2), written before observation, are
$$
 \begin{aligned}
 I_{f_0}(\Psi\circ H)
   &=\frac1{\sqrt{10}}\sum_{i}d_{a,s}\,I_{f_i}(P_{\xi_i}\Psi),\\
 I_{f_0}(\Psi)
   &=\frac1{\sqrt{10}}\sum_{i}d_{a,s}\,I_{f_i}\big(P_{\xi_i}[\Psi\circ H^{-1}]\big).
 \end{aligned}                                                     \tag{7}
$$
There are $5\cdot2\cdot5=50$ terms before applying $\Psi$. To see why the projectors hold, use (2) with the rational elements $\omega,\delta$ separately in place of $q$; at every good place away from $p$ their local parts preserve the fixed spherical vectors. For $\delta$ the place at three is included among the marked old places. The resulting covariance is $I_{f_i}(\Psi(\zeta\,\cdot))=\xi_i(\zeta)I_{f_i}(\Psi)$. Averaging gives (7). In particular $P_{\xi_i}$ applies to the entire composed test in the second line; for $L$ it acts on the transported indicator as well as the logarithm.

For comparison with the local unweighted Hecke trace, all six neighbours can be represented rationally by $q_v=1+2jv$, $v\in\mu_6$. Indeed $q_v=a q a^{-1}$ for $a=\omega^l\delta^b$ with $\bar a/a=v$. Their quinary directions are all different since the images of $\omega,\delta$ generate $C$, which acts regularly on the neighbours. Thus in the first line of (7) each $q_v$ is obtained by conjugating **every** local operator by $a$. Explicitly the old coefficient $d_{a_0,s}/\sqrt{10}$ at a label $i=(a_0,s,\sigma,\chi)$ is multiplied by $\nu_i(a)/\Omega_{0,235}(a)$; the last denominator is the native old eigenvalue on this specified rational element. The matching study test is composed with the slope $H_v$ of $q_v$. On the native line $\Omega_{0,235}$ is the product at $2,3,5$. The complete unweighted trace has the separate identity
$$
 0=\sum_{v\in\mu_6} I_{R(q_{v,5})f_0}(\Psi)
   =\sum_{v\in\mu_6} I_{R(q_{v,2}^{-1}q_{v,3}^{-1})f_0}(\Psi\circ H_v).
                                                                      \tag{8}
$$
Here $q_{v,2}^{-1}q_{v,3}^{-1}$ denotes the product at the two different places. The first equality is precisely the spherical eigenvalue $a_5=0$. The second follows by applying rational transport to the vector already translated by those two inverse local factors. The eigenvalue is not an unweighted sum of six observations of the fixed native vector on the six changed study tests.

For the first line of (7) and the straight $\Psi=U,L$ we can name every surviving summand. The two conditions are $\chi(\omega)=\omega^a$ and $\chi(\delta)=s\sigma$. Together they uniquely specify $\chi$; if $a=0$ and $s\sigma=+$ the specified character is trivial and absent. The global anticyclotomic character with these old marks and spherical data is
$$
 \nu=\eta_{10^a}\,(\chi_d\circ N_{K/\mathbf Q}),\qquad
 \begin{array}{c|cccc}
 (s,\sigma)&(+,+)&(+,-)&(-,+)&(-,-)\\ \hline
 d&1&5&-5&-1 .
 \end{array}                                                        \tag{9}
$$
Here $\chi_d$ is the quadratic character of $\mathbf Q(\sqrt d)$, with $\chi_1=1$. At two, 5 is a cube and the unramified $\chi_5$ composed with the unramified quadratic norm is trivial; $\chi_{-4}\circ N$ changes the sign on $\delta$, preserves the final digit $e$, and does not change the cubic. At three, $10$ is a cube and the unramified quadratic has value $(d/3)$ on $N\delta=3$ in the usual sense $\chi_{d,3}(3)=(d/3)$. At five the ramified quadratic has value $(3/5)=-1$ on $N\delta$, and the unramified factors composed with norm are trivial. The cubic is fixed on $\omega$ by the principal global $\omega$ and the dyadic label. The character on the full genus is determined by these data: $K$ has class number one, rational units prescribe the central action and the one ramified uniformizer has been retained. No globally unramified finite anticyclotomic ambiguity remains. The ordered pairs below are the coefficients of $(\phi_{-2}\nu,\phi_{-2}\nu^{-1})$ in that order, reducing sixth powers. The coefficient column omits the common factor $1/(3\sqrt{10})$.
$$
 \begin{array}{c|r|r|r}
  a&d&\text{ordered elliptic coefficients}&3d_{a,s}\\\hline
  0&5&(-250,-250)&1\\
  0&-5&(250,250)&-\delta\\
  1&1&(-200,-20000)&1\\
  1&5&(-25000,-160)&1\\
  2&1&(-20000,-200)&1\\
  2&5&(-160,-25000)&1\\
  2&-5&(160,25000)&\delta\\
  2&-1&(20000,200)&\delta
 \end{array}                                                        \tag{10}
$$
For instance $a=2$ corresponds to inverse parameters $100,10$, and a quadratic twist multiplies an elliptic coefficient by $d^3$. The targets $a=1,2,\ d=1$ are the two orientations of the original single rank-two row. Apart from that row every factor in (10) has positive central value and rank zero. See the [five remaining certificates](../notes/2026-12-09-exact-ranks-and-central-values-of-the-five-remaining-ordinary-comparison-curves.md), the [sixteen-curve certificate](../notes/2026-12-08-actions-certificate-for-the-sixteen-curves-in-the-complementary-cubic-sectors.md), and the [two high dyadic rows](../notes/2026-12-08-the-four-complete-products-of-the-two-high-dyadic-rows-and-the-even-serre-test.md). The equality of the two entries of each $a=0$ pair does not justify dropping its mass.

## Exact cancellation on the logarithm

Denote a genuine marked integral from (10) by $I_{a,d}$ and $J_{a,d}=I_{a,d}(L)$. We use the same notation for the missing reciprocal character if an auxiliary line is needed, in the unit bases defined above. Formulas (4)–(6) give, on the full span on which these partners are defined,
$$
 R(j_{235})f_{a,s,\sigma,\chi}
       =-s\sigma\, f_{-a,s,\sigma,\chi^{-1}}.                        \tag{11}
$$
In particular (11) does not use equality up to a period-dependent unspecified sign. At $p$, $j$ sends $t$ to $-1/t$; it fixes $U$ and sends $L$ to $-L$. All other good spherical factors are unchanged. Rational transport in (11) therefore gives
$$
 J_{-a,d}=s\sigma J_{a,d},\qquad
 I_{-a,d}(U)=-s\sigma I_{a,d}(U).                                   \tag{12}
$$
The two diagonal rows have $a=0,\ s\sigma=-1$, so their logarithms are zero. For $a=1,2,\ d=5$ the logarithms have opposite signs, while the coefficients in (10) agree. For $a=1,2,\ d=1$ the logarithms are equal, both coefficients again agree, and their masses are zero. The two $a=2$ negative-discriminant rows have no reciprocal term in (10), since $d_{1,-}=0$. Equations (7) and (10) consequently give the three-period equality
$$
 \boxed{\displaystyle
  3\sqrt{10}\,I_{f_0}(L\circ H)
    =2J_{1,1}+\delta\,(J_{2,-5}+J_{2,-1}).}                        \tag{13}
$$
The original $-200$-bad hypothesis kills $J_{1,1}$ by its original positive-norm comparison and the nonzero physical normalization, not by toric multiplicity alone. The other two terms in (13) are logarithms of genuine rank-zero pairs. Their masses are nonzero by the original toric integral formula with the distinguished compact lines: at all good places the local spherical factor is nonzero, and at the three old places evaluation on each marked nonzero toric line has nonzero local toric pairing. The two surviving reference terms need not vanish. In applying a straight formula for their logarithms in physical unary frames, each frame keeps its separately determined period and old scalar. In particular (13) does not calculate $I_{f_0}(L\circ H)$ from $I_{f_0}(L)$. The inverse reading in (7) and the true spherical sum (8) keep the nontrivial angular components and the full moving unit domains.
