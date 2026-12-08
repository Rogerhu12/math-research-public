# R1380 — 固定立方包的两个真导数行列式与全部正偶对角值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md)。以下保留全部证明正文。

# Two fixed jet determinants of the cubic packet and simultaneous central nonvanishing at every positive even diagonal weight

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, and let $C=E_d$ denote $y^2=x^3+d$. For the primitive marked CM rows on $D=E_{-648}$ and $D'=E_{-200}$ we have
$$
\begin{array}{c|rrr}
 &H(3)&H(6)&H(12)\\ \hline
D &629856&37035532800&348136901387680204800\\
D'&1143072&2286144000&1687651847481600000 .
\end{array}                                                        \tag{1}
$$
Transport to the common old level gives two invertible jet matrices, including one with only even derivatives. Both curves have finite whole usual $11$- and $13$-primary Tate–Shafarevich groups. For both curves
$$
 v_{13}H_C(12k)=2(1+v_{13}k)\quad(k\ge1),\qquad
 v_{13}H_C(12k+6)=0\quad(k\ge0).                                   \tag{2}
$$
Thus both primitive complex central values are nonzero at every positive diagonal index divisible by six. Below we also evaluate the original weighted row on each individual old two-isogeny quotient at every index.

## The common marked jets

The cubic extension $K(\sqrt[3]{15})/K$ gives $\phi_D=\phi_R\xi$, $\phi_{D'}=\phi_R\xi^{-1}$ for $R=E_{-45000}$, with primitive rational conductor generators $f_D=72,f_{D'}=120,f_R=360$. Write $\phi_C((b))=\epsilon_C(b)b$, so $\epsilon_C(\zeta)=\zeta^{-1}$ on $\mu_6$. The proven ranks of $D,D'$ are two, while $L(R,1)/\Omega_R^+=6$. These are the [actual three constituents](../notes/2026-12-08-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md); the signed comparison below uses the different reference $R_0=E_{5625}$.

For the Néron differential $dx/(2y)$ choose the positive generator $\Omega_C$ of $\Omega_C\mathcal O$. Write $\mathcal A_C=\sqrt3\,\Omega_C^2/(2\pi)$. On $y^2=x^3+t x+d_C$ use the primitive reduced-zeta row $F_C(t)$, its horizontal coefficients $A_C(0)=1,\ B_C(t)=t+O(t^4)$, and $s_C=B_C/(6d_CA_C)$. Then $U_C(s_C)=A_CF_C$ satisfies
$$
 m![s_C^m]U_C=H_C(m)
 =6m!(2\pi/\sqrt3)^m f_C\,\Omega_C^{-(2m+1)}
       L_K(\phi_C^{2m+1},m+1) \qquad(3\mid m).                      \tag{3}
$$
The horizontal deformation is $z\mapsto z-s_C\bar z/\mathcal A_C$. Rotation by $\mu_3$ kills every other coefficient, and on $3\mid m$ the finite character of the primitive power is unchanged. The signed comparison and [the adjacent weight calculation](../notes/2026-12-08-the-exact-cubic-contact-and-the-adjacent-original-central-weight-at-all-good-types.md) prove (3) on the original $\epsilon_C(b)^{-1}$ marks. Conjugating ideals exchanges $\phi_C$ and $\bar\phi_C$ in the complex series.

Put $u_C=(d_C/d_R)^{1/6}>0$. Under $(x_C,y_C)=(u_C^2x_R,u_C^3y_R)$, one has $t_C=u_C^4t_R$, $\omega_C=u_C^{-1}\omega_R$, $x_C\omega_C=u_Cx_R\omega_R$ and $\Omega_C=u_C^{-1}\Omega_R$. Horizontal continuation therefore gives $A_C(t_C)=A_R(t_R)$, $B_C(t_C)=u_C^4B_R(t_R)$ and $s_C=u_C^{-2}s_R$. The three original weight-one sections with all primitive labels modulo $360$ in this common frame are
$$
 {\mathscr U}_C(s_R)=r_Cu_C^{-1}U_C(u_C^{-2}s_R),\quad
 \alpha_{C,m}=m![s_R^m]{\mathscr U}_C=r_Cu_C^{-(2m+1)}H_C(m),\quad
 (r_R,r_D,r_{D'})=(1,6,3).                                         \tag{4}
$$
For $D$ the 25 preimages of each old mark under $[5]$ sum to five times its value by the degree-one reduced-zeta distribution. The labels divisible by 5 contribute $\epsilon_D(5)^{-1}=-1$ times the original sum, since $(5)$ has CM Frobenius $-5$. Subtracting gives 6. At $D'$ the degree is raised only at the already ramified 3; all nine preimages are primitive, giving the multiplier 3. The distribution holds on the deformed marked elliptic fibers, including the nonholomorphic completion of reduced zeta. This proves (4) as a germ identity. Equivalently the three common-level rows have weights $\epsilon_R(b)^{-1}\xi(b)^{-j}$, $j=0,1,-1$.

The differences, in the order $D$ minus $D'$, of $\alpha_{C,6}/\alpha_{C,3}$ and $\alpha_{C,12}/\alpha_{C,6}$ are respectively
$$
 d_R\left(-\frac{2450}{27}+10\right),\qquad
 d_R^2\left(\frac{261113281}{11664}-\frac{7382089}{400}\right)
       =d_R^2\frac{143286143}{36450}.                               \tag{5}
$$
Since only $R$ has nonzero mass, the matrices with rows $R,D,D'$ and columns $(0,3,6)$ or $(0,6,12)$ have nonzero determinant. In the second matrix we may take the even part of every original section. In particular the even part of $\mathscr U_D/\alpha_{D,6}-\mathscr U_{D'}/\alpha_{D',6}$ has exact order 12, with twelfth derivative the second number of (5).

## Exact arithmetic of the four new coefficients

The [integer-interval certificate](../scripts/check_fixed_cubic_packet_jets.py) reuses the outward real-interval and Euler routines of [the weight-26 certificate](../notes/2026-12-08-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md). For $f=f_C$, all $T_b=\Omega_C b/f$ have order $f$. The division polynomial gives $v(x_T)\ge-2v(f)$ (handle two-torsion by $x^3=-d_C$), hence $v(y_T)\ge-3v(f)$. The squared slope from $jT$ to $T$ is $x((j+1)T)+x(jT)+x(T)$ for $1\le j\le f-2$, with the tangent for $j=1$. Summing the zeta additions up to $-T$ gives $fa_T$ as a signed sum of those slopes, where $a_T=\zeta(T)-\bar T/\mathcal A_C$. Thus $f^2a_T,f^4x_T,f^6y_T$ are integral at every place. The fixed multiplication-function logarithmic derivative at any $c\equiv1\bmod f$ coprime to 6 expresses $c(c-1)a_T$ rationally at $T$. CM reciprocity reindexes by $\epsilon_C(b)b$, on which $\epsilon_C$ is 1. The weighted sum is therefore in $K$, and conjugation on ideals shows $H_C(n)$ is real, hence rational.

Let $u_1=-d_C/7,\ u_2=6u_1^2/78$. The nonzero $b_s=s![z^s]z/\sigma(z)$ through degree 13 are $b_0=1$, $b_6=6!u_1/30$ and $b_{12}=12!(u_2/132+(u_1/30)^2/2)$ by $x''=6x^2$ and $-(\log\sigma)''=x$. If $B_i=(\partial+a)^i1$, $\partial=d/dz$, the actual Bell formula sums
$$
    (n+1)^{-1}\sum_{s=0}^{n+1}\binom{n+1}{s}b_s\,\partial^n B_{n+1-s}
$$
over the old labels with their original weights. The differentiated $B$ is integral of weighted degree $2n+1-s$ in the CM coordinates, counting $d_C$ with weight six. Thus the rounding lattice is given before approximation by
$$
 (n+1)\,\underset{s\le n+1}{\operatorname{lcm}}\operatorname{den}(b_s)\,
                    f^{4n+2}H_C(n)\in\mathbf Z.                     \tag{6}
$$
The real generator is $\mathrm B(1/6,1/2)/(3|d_C|^{1/6})$. The alternative lattice $(\Omega_C/\sqrt{-3})\mathcal O$ would give real nonzero $\sqrt{-3}$-torsion with $x=0$, impossible for $d_C<0$.

The form attached to $\phi_C^{2n+1}$ has trivial nebentypus, level $N=3 f^2$ and weight $2n+2$. Its good Euler coefficient is the $(2n+1)$st power sum of the two Frobenius roots for $C$, and exactly the primes dividing $f$ are removed. The coefficients satisfy $|a_j|\le2j^{n+1}$. Every Fricke fixed-point interval excludes zero, so the central sign is positive. For $\lambda=2\pi/\sqrt N$ and $P_n(x)=\sum_{j=0}^n x^j/j!$, the central sum is $2\sum_{j\ge1}a_j e^{-\lambda j}P_n(\lambda j)/j^{n+1}$. The two positive tail majorants for this sum and the Fricke value have successive ratio at most $e^{-\lambda}/(1-(n+1)/J)<1$ from their first omitted term $J$. The script uses $J=6301$ through $n=6$ and $J=15001$ at $n=12$. Each outward interval after multiplication by (6)'s clearing factor contains exactly one integer. The Fricke brackets' lower endpoints for the four new entries, in script order, are $827420224647,5016341,-21966361241960,-28494795987625212122725622790$, with upper endpoints one greater. This gives (1).

[Actions run 48003860094, job 147265229142](https://github.com/Rogerhu12/math-research-public/actions/runs/48003860094/job/147265229142) succeeded. Source SHA-256 is **ad8be95e6e6f72ac4bf271be5b9204bbe6431f192df030e4a683872f869013c0** and stdout SHA-256 is **af806c28d1eac4423b3d686c50fd5e3c00f39079cec9b6fd030e99750ea8c234**. The two dependency hashes are **fe2e64c3383982cc5b151c7975b132b7535c2992bbcbf035376c8dbd0309779d** and **c913db340daae037d0ff514253572d3c532e744d92ff4a7e3c45c7f1d41a850f**.

## Both usual groups and all the even weights

For both curves the [ordinary interpolation and usual Selmer comparison](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md) at 13 uses an integral Katz series. Its augmentation order is at least the corank of the whole usual rational Selmer group, hence at least two. On $D'$ one counts $\#D'(\mathbf F_{13})=16$, giving $a_{13}=-2$. On $D$ the count is 19. Both are good ordinary, $13\nmid6\cdot360$, $K$ has class number one, and the control injection uses tame inertia of order 12 surviving the pro-13 anticyclotomic extension. For $m=12k>0$ both numbers subtracted from 1 in the ordinary Euler factors have valuation $m>0$. The evaluation at $T=u^k-1$ has valuation $v_{13}H_C(12k)$, where $u=(\widehat{\phi_C/\bar\phi_C})^{12}(\gamma)\in1+13\mathbf Z_{13}$ for an anticyclotomic generator $\gamma$. At $k=1$ that valuation is 2 by (1). Dividing the integral series by $T^2$ forces $v_{13}(u-1)=1$ and the quotient to have unit constant term. This gives the first assertion of (2). On the separate finite character through $m=6$, the original value in (1) is a unit, and every evaluation again has unit Euler corrections. This gives the second assertion. In particular the corank at 13 is exactly 2.

At 11 the same [signed Selmer control at the small prime](../notes/2026-12-08-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md) applies to $D'$ with primitive conductor $120$. Explicitly, $11>3$ is good supersingular, prime to the class number, to the old unit group modulo $360$, and to the smoothing constant $361(361-1)$. The additional power of the already ramified prime $3$ from $120$ to $360$ gives the unit factor 3 in (4). On $R_0=E_{5625}$ the change from 90 to 360 is also entirely at an already ramified prime and gives a unit. The coefficient ratio of $D'$ to $R_0$ is a sixth power in $\mathcal O_{K,11}^{\times}$: cubing on $\mathbf Z_{11}^\times$ is bijective and a rational unit is a square over the unramified quadratic extension. The local CM Tate lattice and differential frames thus match integrally up to units. The rank-zero certificate gives $L(R_0,1)/\Omega^+=3$ and $v_{11}H_{R_0}(12)=0$. Its integral signed series is a unit by BKO Corollary 4.11(i). In the transported signed quotient the two local regulator factors cancel, giving
$$
 v_{11}\mathscr L_{D'}((\rho/\bar\rho)^{12})
       =v_{11}(H_{D'}(12)/H_{R_0}(12))=2 .
$$
The global sign is positive. Base control on that signed branch and integrality bound the whole usual corank by two. The two independent rational points $(6,4),(9,23)$ on $D'$ supply the reverse bound at both primes. Together with the previous certificate at $D$, the usual Kummer sequence gives finiteness of the four primary groups. Their orders have not been determined.

## The original row on each of the three old two-isogeny quotients

Use $f=360$, $C=E_d$ any of the packet, and $\Lambda=\Omega_C\mathcal O$. For $h\in(\mathcal O/2)^\times=\mathbf F_4^\times$ write $H_h$ for the order-two subgroup generated by $\Omega_C h/2$ and $\Lambda_h$ for its inverse image in $\mathbf C$. Its area is $\mathcal A_C/2$. If the kernel point has coordinates $(r_h,0)$ with $r_h^3=-d$, Vélu's normalized quotient has equation $y^2=x^3-15r_h^2x+22d$, hence $j=54000$. Let $M_{C,h}(n)$ be the sum at the images of all $T_b=\Omega_C b/f$ with coefficients $e(b)=\epsilon_C(b)^{-1}$ of $n!(\mathcal A_C/2)^{-n}e^*_{n,n+1}(T_b,0;\Lambda_h)$. The lattice convention is the regularized sum of $\bar z^n/z^{n+1}$ over the translates of the marked lattice. Partition into the two cosets of $\Lambda$ in $\Lambda_h$. The result has the factor $2^n$ and coefficients $e(b)+e(b-180h)$ on the original lattice.

The old conductor exponent at 2 is exactly 3. Its character on $(1+4\mathcal O_2)/(1+8\mathcal O_2)$ is a nontrivial additive character of $\mathbf F_4$, with values in the signs. Since $\epsilon_C(\bar b)=\overline{\epsilon_C(b)}$, it is invariant under the residue-field involution. Thus it is $z\mapsto(-1)^{\operatorname{Tr}(z)}$. Translation by $180h$ preserves the components of $b$ at 3 and 5, while $180/4=45$ is odd. It follows that the sign ratio is $(-1)^{\operatorname{Tr}(h/b)}$. Among $\mathbf F_4^\times$ precisely $1$ has trace zero. This leaves twice $e(b)$ on the single class $b\equiv h\bmod2$, and zero on the other two.

Let $\chi_2:\mathbf F_4^\times\to\mu_3$ be the inverse of reduction at 2. All three curves are cubic twists of $C_0=E_{-8}$, and all of $C_0[2]$ is $K$-rational, with $x$-coordinates $2\mu_3$. Put $\phi_0=\phi_{C_0}$ and $\kappa_C=\phi_C/\phi_0$, of order dividing three. CM reciprocity gives $\epsilon_0(b)b=1\bmod2$ on the good ideals, whence $(\epsilon_0(b)\chi_2(b))^2=1$. Inserting $\frac13\sum_{j=0}^2\chi_2(b/h)^j$ for the indicator of $b=h\bmod2$, the rotation by $\omega\in\mu_3$ retains exactly $j=2n\bmod3$. In the sum over ideals the numerator $e(b)\chi_2(b)^{2n}\bar b^{2n+1}$ is exactly $\bar\phi_0((b))^{2n+1}\kappa_C((b))^{-1}$. Consequently
$$
 M_{C,h}(n)=\frac{2^{n+1}}3\chi_2(h)^{-2n}\,
   6n!\left(\frac{2\pi}{\sqrt3}\right)^n
   \frac{360}{\Omega_C^{2n+1}}\,
   L_K^{(360)}(\bar\phi_0^{\,2n+1}\kappa_C^{-1},n+1)
                 \qquad(n\ge0).                                    \tag{7}
$$
The superscript removes all primes dividing $360$, including when a character has smaller conductor. Both coset partition and unit rotation can first be done in an absolutely convergent half-plane with a norm parameter and continued. The source horizontal derivative uses $\mathcal A_C$ instead of the intrinsic target area, so divide (7) by $2^n$ in that frame.

For $3\mid n$ this gives $2^{n+1}r_C H_C(n)/3$. Every positive $n$ divisible by $p-\chi_K(p)$ therefore gives the same unshifted projection on each of the three individual quotients, up to the stated unit for $p>3$. The actual negative principal-unit source has this feature at every admissible $j$. In the [opposite-chart lattice sum](../notes/2026-12-08-the-opposite-period-chart-and-the-tame-central-values-of-the-original-supersingular-branch.md), add $H_h$ to each of the $p$-quotient lattices while keeping the source area fixed. The label $b'$ shifts by $180p h$, preserving the $p$-line and its complete weight $\operatorname{Teich}(b'/\bar b')^{j+1}$. At 2 the same sign calculation selects one residue class, up to the common old reindexing. The remaining term is invariant under $\omega$ because its unit factor is $\epsilon_C(\omega)\omega^{-(2j+1)}(\omega/\bar\omega)^{j+1}=1$. Thus each selected coset gives one third of the total, and the additional two-quotient gives $2/3$ of the complete source-area value. This calculation keeps the angular character at the study prime.

For fixed $p$ the three cubic characters in (4) are the Fourier transform on the three old cosets. If both nontrivial components of an original reading vanish modulo a common precision, inverse Fourier transformation makes all three coset readings equal there; the surviving component is the rank-zero row. This applies after division by 3, a unit for the study primes. The determinants (5) concern the full sections. A bound on either original rank-two augmentation order at infinitely many distinct study primes remains open.
