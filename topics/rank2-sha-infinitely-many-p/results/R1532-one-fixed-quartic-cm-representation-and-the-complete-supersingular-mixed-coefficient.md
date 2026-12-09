# R1532 — 三组原scalar-five行的共同四次CM表示与全部超奇异混合项

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-one-quartic-cm-lift-for-the-three-scalar-five-rows-and-their-complete-supersingular-mixed-coefficient.md)。以下保留全部证明正文。

# One quartic CM lift for the three scalar-five rows and the complete mixed coefficient in their supersingular frames

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and let $\theta_d=\varphi_d/\sqrt{\mathrm N}$ be the unitary CM character of $E_d:y^2=x^3+d$ in the marked CM type. Put $\eta_a=\theta_{a^2}/\theta_1$ for $a\in\mathbf Q^\times$. Kummer theory gives $\eta_a\eta_b=\eta_{ab}$. For their arithmetic values we use the convention $\eta_a=\kappa_a^2$ of [the corrected ternary calculation in the norm-sixteen comparison](../notes/2026-12-09-the-complete-norm-sixteen-operator-on-the-two-reference-periods-of-the-curve-with-coefficient-750.md). In particular $\eta_{2,3}(\omega)=\omega$ and $\eta_{3,3}(1+3\delta)=\omega$. The actual unary oscillator rows and their argument conventions are those of [the complete scalar-five comparison](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md); its finite wave coefficients are kept in their own basis. We compute a single definite representation for its three ordered pairs, the full image of the native ternary vector under the norm-five rotation, and the effect of that rotation on the two compensated Taylor coordinates at an inert study prime. The last calculation also applies to two previously constructed nonzero-mass translates. All signs of $j$ below are fixed by the ternary basis used in [the definite twelve-dimensional representation](../notes/2026-12-09-the-actual-root-functional-and-the-fourteen-marked-masses-of-the-ordinary-norm-thirteen-sphere.md).

## The quartic character and the local quaternion signs

Write $\chi=\chi_{-2}\circ\mathrm N_{K/\mathbf Q}$, where $\chi_{-2}$ is the quadratic idele character of $\mathbf Q(\sqrt{-2})$. Then $\theta_{-8a^2}=\theta_1\eta_a\chi$. There is an anticyclotomic character $\lambda$ of exact conductor $(16)$ with $\lambda^2=\chi$ and $\lambda_3(\delta)=1$. Here is an explicit choice. The ring class group of conductor 16, by class number one, is
$$
 (\mathcal O_K/16)^\times/
       ((\mathbf Z/16)^\times\mu_6)=
 \langle\delta\rangle\times\langle e\rangle,\qquad
 e=1+4\omega,\qquad (|\delta|,|e|)=(2,4).
$$
Indeed the group has order eight by counting units. After killing the cubic residue units, $\delta=1+2\omega$ is nonscalar modulo four, whereas $e$ is scalar there. One has $\delta^2=-3$, $e^2=1+8\omega\bmod16$, and $e^4=1\bmod16$. Thus the displayed generators are independent and have the asserted orders. Fix the local character $\lambda_2(\delta)=1,\lambda_2(e)=i$, trivial on rational scalars and $\mu_6$. Use class number one and the inverse value on principal generators of ideals prime to two to extend this to an idele class character, unramified outside two and trivial at infinity. It factors through that ring class group, so complex conjugation inverts it. Now $\mathrm N\delta=3$ and $\mathrm N e=13$, with $\chi_{-2,2}(3)=1$, $\chi_{-2,2}(13)=-1$. Both $\lambda^2$ and $\chi$ are trivial on rational scalars, and agree on these two generators. The principal $\delta$ relation gives $\lambda_3(\delta)=1$, hence $\lambda_3=1$. At each unramified inert rational prime the uniformizer is rational and $\lambda$ is identically one. The nontrivial value $\lambda_2(e^2)=-1$ pays the exact conductor.

Set
$$
 \Psi=\theta_{1296}\lambda=\theta_1\eta_{36}\lambda,\quad
 \Omega_a=\lambda\eta_{a/36},\quad
 \pi^\sharp=\mathrm{AI}_K^{\mathbf Q}(\Psi).
$$
Its central character is trivial, because $\Psi|_{\mathbb A_{\mathbf Q}^\times}$ is $\epsilon=\epsilon_{K/\mathbf Q}$. If $ab=6$ in $\mathbf Q^\times/(\mathbf Q^\times)^3$, then
$$
             \Psi\Omega_a=\theta_{-8a^2},\qquad
             \Psi/\Omega_a=\theta_{b^2}.                         \tag{1}
$$
Indeed $36^2=6^4$ and $\lambda^2=\chi$. The following are the *ordered* factors of the same base change, with the second factor conjugated when written as $\mathrm{BC}(\pi^\sharp)\otimes\Omega_a$.

| $a$ | $b$ | ordered curve coefficients | rational ranks in that order | scalar of the two Yang lines |
|---:|---:|---|---|---:|
| 9 | 18 | $-648,\ 324$ | $2,\ 0$ | 1 |
| 50 | 15 | $-20000,\ 225$ | $0,\ 2$ | 5 |
| 5 | 150 | $-200,\ 22500$ | $2,\ 0$ | 5 |

The ranks, and strict nonvanishing of the three rank-zero centers, are in the [fifty-four-curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). At the study prime $p>5$ inert in $K$ the three native curves have the same local arithmetic value $\varphi_d((p))=-p$. The quartic character in $\Psi$ also has value one there.

To check every local inner form, use the *actual* two unary lines in the last column, not the signs of their central values. Write $\theta_1',\theta_2'$ for the ordered two unitary characters in any one row. At a nonsplit place $v$, the one-dimensional Hermitian criterion, with the same trace additive character on the two slots, reads
$$
 \varepsilon(1/2,\theta'_{i,v},\psi_{\mathrm{tr}})
              \theta'_{i,v}(\delta)=\epsilon_v(\alpha_i).
$$
Here $\alpha_i$ is the displayed common scalar and the permissible $\psi_{\mathrm{tr}}$ is the half-trace normalization. This is [Yang, (2.7)](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). Conjugating the second character does not change its epsilon factor for the trace additive character. Their two values on $\delta$ multiply to $\Psi_v(\delta)^2=\Psi_v(-3)=\epsilon_v(-1)$ since $3=\mathrm N\delta$. The local Tunnell–Saito sign is therefore $\epsilon_v(-\alpha_1\alpha_2)=\epsilon_v(-1)$. A change of the trace additive character by a rational scale cancels in the product since its determinant is trivial on rational scalars. At split places the sign is positive by the split criterion. It is positive at two and at every finite unramified nonsplit place, negative at three and at infinity. Thus all three local toric functionals occur on the same quaternion algebra
$$
 \mathcal B=K+jK,\qquad j^2=-1,\qquad jx=\bar xj ,
$$
and $\pi^\sharp$ transfers to it. At three this is precisely the local representation of $\pi_{1296}=\pi_{-48}$, the two elliptic curves being related by the rational 3-isogeny and scaling. This use of the *local* branching theorem requires no nonzero global central value. For the local sign and the distinction from the nonvanishing of the global functional see [Chan, §4.1, Theorem 4.1 and its proof](https://arxiv.org/pdf/1807.09435#page=7).

The change in the inducing character caused by a Weyl translate can also be recorded before any comparison of derivatives. Write $\Psi_t=\theta_{16}\lambda\eta_3^t$, $t=0,1,2$. The preceding table has $t=2$. In the translated comparison with native $(-8,324),(-648,4)$ and output $(-180000,225),(-1800,22500)$ one has $t=1$. For $(-8,4),(-20000,25),(-200,2500)$ one has $t=0$. In fact the product of cubic parameters for $\Psi_t^2$ has class $2\cdot3^{2t}$. This gives respectively $6,18,2$ for $t=2,1,0$. These equalities identify the inducing characters and their ordered splittings for those pairs. The native positive binary identities specify which projections and which translates of the three characters occur.

## The full ternary rotation and the split sphere measuring its even part

The norm-five quaternion $h=1+2j$ acts on the two Hermitian coordinates by the scalar-five matrix, with the transpose used for arguments of theta functions. In the left representation convention $R(g)R(g')=R(gg')$, take
$$
 k=1+j,\quad G=1+j\delta,\quad e_b=R(G)^b e_0\quad (b=0,\pm1).
$$
In the actual $\pi_{-48,3}$ representation, the basis is $R(k)^i e_b$, $0\le i<4$, $b=0,\pm1$. On $e_0$ the character of $J=K_3^\times(1+3\mathcal O_{\mathcal B,3})$ has value $\omega^{-a-t}$ on $x\sim\omega^a(1+3\delta)^t\bmod9$, up to rational units, trivial on the $3j\mathcal O_{K,3}$ part. Its value on $\delta$ is $-1$, so $R(\delta)e_b=-e_{-b}$. Use $X=1-\delta\sim\omega$, so $k^{-1}Xk=G$ projectively and the corresponding identity for $jk$ inverts $G$. These are the marked local type and matrix convention of the cited twelve-dimensional calculation.

For the first row $\Omega_9=\lambda\eta_2$. Its local value on $X$ is $\omega$, its value on $1+3\delta$ is one (the local cubic of 2 has conductor at most $\delta^2$), and its value on $\delta$ is one. The genuine toric vector transforms on the right by $\Omega_9^{-1}$. In unit norm one can take
$$
       v=\frac1{\sqrt6}\left(R(k)\sum_b\omega^{b}e_b
                         -R(jk)\sum_b\omega^{-b} e_b\right).              \tag{2}
$$
Indeed $X$ acts by $\omega^{-1}$ and $\delta k\sim jk\delta$ interchanges the two sums with a minus sign. On these two blocks $1+3\delta$ acts trivially by conjugation to the pure $3j$ subgroup. This gives precisely the full toric character of the native line.

One has $hk\sim1-3j$ and $h$ commutes with $j$. For $b=0,\pm1$ the chosen $G^b$ is projectively $1+jb\delta$, whence
$$
 G^{-b} j G^b=\frac{(1-3b^2)j-2b\delta}{1+3b^2}.
$$
The $K$ part of $G^{-b}(1-3j)G^b$ is $1+6b\delta/(1+3b^2)$, which equals $(1+3\delta)^{-b}\bmod9$; its $j$ component is divisible by three. Hence $R(hk)e_b=\omega^b e_b$ and
$$
 R(h)v=\frac{\sum_b\omega^{-b}e_b-R(j)\sum_b e_b}{\sqrt6},\qquad
 \frac{1+R(\delta)}2 R(h)v=
        -\frac{\delta}{2\sqrt6}\,(e_1-e_{-1}).                   \tag{3}
$$
In particular the full $\delta$-even part is a *single* ternary line. Its $X$-character is one, the $1+3\delta$ character is $\omega^{-1}$ on the unprimed block, and its $\delta$-sign is positive. These are exactly the common right toric marking of the two scalar-five outputs: both $50/36$ and $5/36$ have the local cube class of $3$. After extracting a rational cube, the unit factors in their quotients by $3$ are $25/2$ and $5/4$, both $-1\bmod9$, hence cubes in $\mathbf Q_3$. Their right eigencharacter is thus $\eta_{3,3}^{-1}$, with the displayed value on $1+3\delta$. This is consistent with the nonzero first-low odd overlaps in (4)–(5) of the binary comparison. The other terms of the first expression in (3) are present before taking this projection.

At two the transported wave has just its two second vacuum lines $u,v$ in the exact calculation of that comparison. The first wave in each product is fixed in character by simultaneous covariance; no other second line occurs. Both corresponding right torus characters take value one at $\delta$, from $\lambda_2(\delta)=1$ and the odd-order cubic changes. At five $\Psi_5$ is unramified and $a_5=0$. The first sphere is a transitive torus orbit for $\mathbf F_{25}^\times/\mathbf F_5^\times=C_6$. Its spherical constant projection vanishes, since the sum is the Hecke trace $a_5v_0$. The $\delta$-even part of that orbit thus has only the two nontrivial cubic characters. A global rational $\delta$ applies the two local parity operators together and by itself retains both the even/even and odd/odd contributions.

Here is a separate way to distinguish the old places at the cost of a definite good-place displacement. The marked prime $\varpi=2-\omega$ has norm 7 and $\delta\varpi=4+5\omega$. Put $u=(\delta\varpi)^3$. At three the projective action of $u$ is that of $\delta$ on the entire old type: the projective unit quotient modulo nine has exponent three. At five it fixes every first sphere mark since $4+5\omega$ is scalar modulo five. At two the cubic changes in each of the two output characters are trivial on this cube. Moreover $(4+5\omega)/\omega=1-4\omega\equiv e^{-1}\bmod16$, so $\lambda_2(u)=i$; on the inverse-character vectors the common scalar is $-i$. At seven its action is axial of depth three. In the apartment conjugated by $h$ this direction is nonaxial, since in the split realization $h$ has all four entries units at seven, as does its inverse. The average over the compact units of that *conjugated* split torus ranges over all $(7-1)7^{d-1}$ vertices in the off-axis first shadows at depth $d$. This follows by identifying the slopes with $(\mathbf Z/7^d)^\times$ in the conjugated coordinates. If $v_o,v_+,v_-$ are the spherical and two axial vectors there, their unnormalized off-axis sums are
$$
 S_1=a_7 v_o-v_+-v_-,\quad
 S_2=a_7 S_1-6v_o,\quad
 S_d=a_7 S_{d-1}-7S_{d-2}\ (d\ge3).                                \tag{4}
$$
Indeed the Hecke sum at a vertex supplies its parent and its seven children; the first six off-axis branches have a common parent. All these averaging denominators are units at inert study primes $p>7$.

For $p\equiv5\bmod12$ and $(21/p)=1$, the residue of $u/\bar u$ has odd order on the norm-one circle. Indeed the order of the circle has 2-part two, and $(u/\bar u)^{(p+1)/2}=(\mathrm Nu/p)=1$ in the residue field. Thus an odd $N$ can make $(u/\bar u)^N\equiv1\bmod p^s$ for any prescribed $s$, by successively multiplying by $p$; the other old parities just computed persist. The move at seven then has depth $3N$, with (4) still valid for its compact average. These two congruence conditions are compatible, for instance on the progression $p\equiv5\bmod84$. Equations (3) and (4) do not identify the value on one off-axis vector with its compact average. A test transported by $h$ acts on the study coordinate as well, and the full compact projection at seven must be paid if one uses (4) on an arithmetic reading.

## Centered supersingular contractions on the translated sections

Use the equianharmonic curve $C:y^2=x^3+1$, its additive parameter $z$ for $dx/(2y)$, the original reduced translations, and $r=p+1$, for sufficiently large inert $p$. For even degree $d$ put $B_d(z)=\sigma(z)^d x(z)^{d/2}$, $\beta_d=p[z^r]\log B_d=d\,\beta_p$. Work over the fixed good unramified integer ring of the finite alphabet. For a section $s$ in the physical degree-$d$ frame define
$$
 \begin{split}
 A_{d,k}(s)&=p^k[z^{rk}]\exp(-\beta_dz^r/p)s(z),\\
 \mathcal D_{d,s}(X)&=\sum_{k\ge0}(X)_k\beta_d^{-k}A_{d,k}(s),\\
 E(s)&=s(0),\qquad L_d(s)=p^{-1}\mathcal D'_{d,s}(0),\qquad
 m_d(s)=L_d(s)/s(0)\quad\text{if }s(0)\ne0 .
 \end{split}                                                        \tag{5}
$$
Here $(X)_k$ is the falling factorial. This $L_d$ is defined by the supersingular Tate interpolation and retains the actual physical degree. Its finiteness criterion on the three rank-two rows is that of [the Hermite interpolation, (3)–(7)](../notes/2026-12-08-joint-determinants-of-the-original-hermite-derivatives-at-two-and-three-supersingular-weights.md). In particular each bad row $s$ (infinite usual primary) has $E(s)=L_d(s)=0$. For $-648$ one uses the integer sequence $k=2p^h$ there. The inequality $v(\mathcal D(k))\ge2(1+h)$ and $E(s)=0$ give $\mathcal D'(0)=0$ by division by $k$ and passage to the limit.

The same coefficient bounds apply to every fixed translated factor needed below. Indeed $s/B_d$ is regular at zero in an integral rational frame outside fixed primes. In the displayed native mothers the initial three-division displacement in degree eight or two acquires trivial degree-zero twist after the physical pullback by 3 or 6. All later displacements are at divisors of the corresponding physical degree. Thus these ratios use the same fixed symmetric line. The proof for this factor uses only the height-two formal exponential estimate; the potentially nonintegral coefficient at degree $r$ belongs to $\log B_d$ and has already been removed. The proof gives $v(A_{d,k}(s))\ge\min(k,5)$ and a linear lower bound tending to infinity with $k$. This also applies when $s$ is not fixed by rotation: its elliptic quotient has the general integral formal-parameter expansion, and the sixfold support used in bounding $\log B_d$ is unchanged. Thus (5) is integral and invariant under $s(z)\mapsto s(\epsilon z)$ for each $\epsilon\in\mu_6$, since $6\mid r$. The ordinary derivative of the $k=1$ falling factorial at zero is one and the higher terms in $p^{-1}\mathcal D'(0)$ are divisible by $p$. It follows that
$$
       \beta_d L_d(s)\equiv
       [z^r]\exp(-\beta_d z^r/p)s(z)\pmod p.                        \tag{6}
$$
Centered contractions $L_d-m_d(s_*)E$ with nonzero-mass reference $s_*$ kill both that reference and any genuine bad rank-two row of degree $d$. They also kill the unary rows with a nontrivial sixth-root rotation character. Applied to a tensor they keep the entire complementary variable, by linearity on its fixed finite-dimensional space. No unit mask or ordinary Amice logarithm is used in (5) or (6).

We specify two nonzero-mass uses with their actual old marks. Put $R=\Omega/3,\ P=\Omega/18,\ Q=\Omega/9$ in the physical lattice; $G(z)=\sigma(3z)/(3\sigma(z))$ and $S(z)=\sigma(z)^2$. Write $s_0=G(3\,\cdot)$, $b_0=h_{-20000}(\delta\,\cdot)$, $b=h_{-200}(\delta\,\cdot)$, $a=a_{225}(2\,\cdot)$ and $a_0=a_{22500}(2\,\cdot)$. The native graph is the sum over $g\in\mu_6,j=1,2$, $h_j=-\omega^jg$, with coefficients $c_1=\omega,c_2=-\omega^2$, of
$$
   (\mathcal T_{-R}^8G)(3gz)\,(\mathcal T_R^2 S)(6h_jw).
$$
Let $M(z,w)=(z+2w,-2z+w)$ on arguments. Use $H_P$, the reduced translate of that graph by $(2P,P)$, and $g'_\pm$, the two first-output selectors followed by the translate $(Q,-2Q)$ in the native variables. Their finite Weyl multipliers, individual nonzero masses and all rotation projections are those of [the $(2P,P)$ translate, (1)–(7)](../notes/2026-12-08-two-centered-conditional-logarithms-of-the-same-positive-mass-three-division-translate.md) and [the $(Q,-2Q)$ translates, (1)–(7)](../notes/2026-12-09-the-first-coordinate-three-division-selector-and-its-two-complete-ordinary-tensor-rows.md). Those identities on sections are characteristic zero, independent of the ordinary choice of a study prime in the measure applications there.

For $F=H_P$ or either $g'_\pm$, the first native factors are the marked translates of $G(3\,\cdot)$ at the six centers
$$
        0,\quad(\omega-1)R,\quad-(\omega-1)R,\quad
        R,\quad\omega^2R,\quad\omega R.
$$
The middle two nonzero $\delta$-division centers have nontrivial rotation character, and the last three angular averages give multiples of the $-648$ row. This proves the native full-fiber vanishing below. For $H_P$ the first angular projection of $H_P\circ M$ has first factors exactly $b_0,b$, since the output displacement is only in the second slot. For $g'_\pm$ the second angular projection of $g'_\pm\circ M$ has second factors $a,a_0$, since both the selector and subsequent displacement are only in the first output slot. These facts give the full supersingular conditional identities
$$
 \begin{array}{ll}
 ((L_{72}-m_{72}(s_0)E)\otimes1)F=0
    &(-648\text{ bad}),\\
 ((L_{360}-m_{360}(b_0)E)\otimes1)(H_P\circ M)=0
    &(-200\text{ bad}),\\
 (1\otimes(L_{360}-m_{360}(a_0)E))(g'_\pm\circ M)=0
    &(225\text{ bad}).
 \end{array}                                                       \tag{7}
$$
In each line the other variable is a full section. Because each functional tested is invariant under sixth-root rotation, insertion of its own independent angular projector is legitimate on the raw section. The arguments above do not move that projector to the other coordinate system.

## The complete coefficient in total degree $p+1$

Put $\beta=\beta_{72}$, so $\beta_{360}=5\beta$. This nonzero residue is fixed per unit of degree at each study prime. For a native finite expansion $F(z,w)=\sum_\tau c_\tau U_\tau(z)V_\tau(w)$ in the specified physical theta coordinates, including all Weyl coefficients before rotation, let $m_*=F(0,0)$ and
$$
 u_{\tau j}=[z^j]e^{-\beta z^r/p}U_\tau(z),\quad
 v_{\tau j}=[w^j]e^{-\beta w^r/p}V_\tau(w),\quad
 C_j=\sum_\tau c_\tau u_{\tau j}v_{\tau,r-j}\quad(0\le j\le r).
$$
All coefficients through $r$ are integral: the normalized frame $\exp(-\beta z^r/p)B_{72}(z)$ and every elliptic quotient are integral in that range. The two-variable output compensation is $e^{-5\beta(z^r+w^r)/p}$. Write $D_i$ for the coefficient of $z^iw^{r-i}$ after multiplying $F\circ M$ by this output compensation. Define
$$
 \begin{split}
 K_{ij}&=[z^iw^{r-i}](z+2w)^j(-2z+w)^{r-j},\\
 \Pi_p(z,w)&=\frac{\beta}{p}
 \left((z+2w)^r+(-2z+w)^r-5(z^r+w^r)\right),
 \qquad \pi_i=[z^i w^{r-i}]\Pi_p .
 \end{split}
$$
Then the exact comparison over the fraction field, with all terms integral, is
$$
               D_i=\sum_{j=0}^r K_{ij} C_j+\pi_i m_*
                    \qquad(0\le i\le r).                            \tag{8}
$$
In fact the change of compensators is multiplication by $\exp(\Pi_p)$, whose first nonconstant term has total degree $r$. Hence its only contribution at that degree multiplies the actual mass. The other part is the ordinary homogeneous substitution on every pair of native Taylor coefficients. This proves (8) for the raw section before either angular projection. A separate output average keeps the $i\equiv0\bmod6$ entries; the same projection after substitution does not impose $j\equiv0\bmod6$ on the native coefficients.

For precision, set $q_p(2)=(2^{p-1}-1)/p$. The four boundary coefficients are
$$
 \pi_0=\pi_r=4\beta q_p(2),\qquad
 \pi_1=2(p+1)\beta q_p(2),\quad \pi_p=-2(p+1)\beta q_p(2).
$$
For $2\le i\le p-1$ the integral formula and its reduction are
$$
 \pi_i=\beta\frac{\binom{p+1}{i}}p\big(2^{r-i}+(-2)^i\big)
 \equiv\frac{\beta(-1)^i}{i(i-1)}
                 \big(4\cdot2^{-i}+(-2)^i\big)\pmod p.             \tag{9}
$$
The binomial quotient is integral throughout this interior range, with the displayed residue by cancellation of the single factor $p$ in its numerator. At $p\equiv11\bmod12$, every even interior coefficient in (9) is a unit, since its vanishing would give $2^{2i-2}=-1$ in $\mathbf F_p$. In particular all the interior angularly surviving $i=6,12,\ldots,r-6$ have a unit coefficient of $m_*$. For the original, untranslated scalar-five graph $m_*=0$, as follows directly from its two output products and the two zero centers. For the translated sections in (7) $m_*$ is a unit outside fixed primes by their marked nonzero centers. The remaining terms in (8) are still present in both cases.

For example if $-648,-200$ are both bad and $F=H_P$, equations (6)–(8) give the actual finite relation
$$
 \beta\big(5m_{360}(b_0)-m_{72}(s_0)\big)m_*
 \equiv 4\beta q_p(2)m_*+
                \sum_{j=0}^{r-1}(-2)^{r-j} C_j\pmod p.              \tag{10}
$$
If $-648,225$ are both bad, take $F=g'_\pm$ in its own raw Weyl expansion. The other output axis gives
$$
 \beta\big(5m_{360}(a_0)-2^r m_{72}(s_0)\big)m_*
 \equiv 4\beta q_p(2)m_*+
                    \sum_{j=0}^{r-1}2^j C_j\pmod p.                \tag{11}
$$
Indeed the native first contraction gives $C_r\equiv\beta m_{72}(s_0)m_*$, whereas the output first or second contraction gives $D_r$ or $D_0$ in its degree-360 frame. Inserting $K_{rj}=(-2)^{r-j}$ and $K_{0j}=2^j$ proves the two formulas. The centers on the left of (10) and (11) are themselves explicitly computable modulo $p$ from (6) on their three fixed rank-zero sections. The sums on the right generally have terms from degrees below $p+1$ in both slots. Neither their cancellation nor a violation of one of these necessary relations at infinitely many study primes follows from the unit coefficients in (9).
