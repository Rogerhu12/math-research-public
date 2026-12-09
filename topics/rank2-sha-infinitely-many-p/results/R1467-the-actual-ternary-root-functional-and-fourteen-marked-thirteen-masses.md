# R1467 — 真实三进根泛函与辅助十三的十四个标记质量

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-actual-root-functional-and-the-fourteen-marked-masses-of-the-ordinary-norm-thirteen-sphere.md)。以下保留全部证明正文。

# The actual root functional and the fourteen marked masses of the ordinary norm-thirteen sphere

Take $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, $B=K+jK$, $j^2=-1$, and $ja=\bar a j$. Use the complete local vectors and the corrected column convention $F_\chi(z)=\bar\chi(z)$ of [the norm-sixteen comparison](../notes/2026-12-09-the-complete-norm-sixteen-operator-on-the-two-reference-periods-of-the-curve-with-coefficient-750.md). Write $y=4+\omega$, $h=\delta+jy$, $n=j\delta\omega$, $n_0=j\delta y$, $s=\bar\omega+j\delta$ and $d=s\delta s^{-1}$. In the transfer of $\pi_{750}$ we use the two dyadic vectors $a_2,b_2$ of [the midpoint comparison](../notes/2026-12-09-two-native-rows-on-an-invariant-dyadic-plane-for-the-norm-sixteen-comparison.md), with the original ternary $v_-=(e_1-e_{-1})/\sqrt2$ and the quinary $F_{\gamma_5}$. On a straight sixth-root invariant test their two readings are those of the original ordered toric lines $(22500,25)$ and $(-180000,-200)$ in the fixed unitary frames. Write $U={\bf1}_{\mathbf Z_p^\times}$ and $L=U\log_p$ on the original physical split study tree.

## Passing from a unit-annulus mass to a value on the definite class set

Take the smaller split study ray for which the prime generators $\pi,\bar\pi$ are one modulo $720\cdot13$. This is a fixed principal ray of positive prime density. Write $\alpha$ for the ordinary stabilizing root used in the marked distribution, $a_p=\alpha+p/\alpha$, and write $\varphi_v(z)$ for the value of the corresponding definite form at study vertex $z$, with its other components specified by $v$. For each first shadow at $z$ its mass is $\alpha^{-1}\{\varphi_v(z)-\alpha^{-1}\varphi_v(o)\}$. Summing over the $p+1$ neighbors and using the Hecke equation gives $(1-\alpha^{-2})\varphi_v(o)$. The two removed axial shadows meet the neighbors $z_+,z_-$, whence
$$
 I_v(U)=(1+\alpha^{-2})\varphi_v(o)
           -\alpha^{-1}\{\varphi_v(z_+)+\varphi_v(z_-)\}.             \tag{1}
$$
The neighbors $z_\pm$ are obtained by the principal elements $\pi,\bar\pi$ of the embedded $K$. Their factors away from $p$ fix every vector used below. At two all the neighbor vertices of $so$ in use have distance at most three from the standard root and are fixed by the level-eight principal subgroup. The dyadic determinant twist is trivial there. At five the vectors are at depth one. At three the type is trivial on $1+9\mathcal O_{B,3}$. At thirteen the level-thirteen principal subgroup fixes all fourteen first neighbors. The indicated ray satisfies all four requirements, including after the finite rational old operations considered here. Thus $\varphi_v(z_\pm)=\varphi_v(o)$ and
$$
                         I_v(U)=(1-\alpha^{-1})^2\varphi_v(o).        \tag{2}
$$
This uses the actual root and parent subtraction. The function $U$ itself need not be fixed by any old rational transformation on the study slope. Since the two native toric masses have respectively nonzero and zero center, (2) gives the corresponding nonzero and zero root values.

## A unique functional on the twelve-dimensional ternary representation

Apply the global quadratic determinant twist $\chi_{-10}$. The resulting elliptic curve is $E_{-48}$ since $750(-10)^3/5^6=-48$. It is good at two and five: at two the required ramified part removed is $\chi_{-2}$ and the remaining $\chi_5$ is unramified. At five the required ramified part is $\chi_5$ and the remaining $\chi_{-2}$ is unramified. Away from three this is a good-reduction CM representation (the only possible prime divisors of the discriminant of its short model are two and three). At three the twist is the unramified quadratic on the determinant, taking $\delta$ to $-1$ since $N\delta=3$. At thirteen its unramified Frobenius value is one since $-10\equiv3\bmod13$ is a square. At the identity the original definite function and its global determinant twist have the same value under the twisting isomorphism. A choice of global embedding permits just one common scalar throughout.

Keep spherical vectors at every finite place other than three. Evaluation at the identity now defines a linear functional $\ell$ on the ternary representation $\rho'$. The order $\mathcal O=\mathcal O_K+j\mathcal O_K$ is maximal of reduced discriminant three. Its twelve units are $\mu_6$ and $j\mu_6$, by the norm $Nx+Ny=1$. Rational $\omega,j,\delta$ act trivially on $\ell$: all remaining finite components are units of spherical orders, including those of $\delta$ outside three, and the infinite component is projectively trivial. Thus it suffices to identify the common invariant covectors. All vectors below retain their physical ternary basis before twisting. Put $G_0=1+j\delta$ and $k=1+j$. Both have ternary unit norm. Write
$$
             e_{u,b}=R(k)^uR(G_0)^b e_0,\qquad 0\le u<4,\quad b=0,1,2.
$$
Here $b=2$ is also $b=-1$ projectively, and $k^2\sim j$. The twist does not change these particular unit operators. The induced ternary model and its inducing character on $J=K_3^\times(1+3\mathcal O_{B,3})$ are as established in the norm-sixteen comparison.

On the two real blocks ($u=0,2$), $X=1-\delta\sim\omega$ has trivial character exactly for $b=1,2$. In the untwisted model the inducing vector has $\delta$-sign $+1$. Twisting changes the action of $\delta$ to minus the interchange $b\leftrightarrow-b$ and $j$ interchanges the two blocks. This leaves the sum of their two differences. On the other two blocks ($u=1,3$), $k^{-1}Xk=1+j\delta=G_0$. Thus the $X$-fixed line of the first of these blocks is $R(k)(e_{0,0}+e_{0,1}+e_{0,2})$. The operator $j\delta=k\delta k^{-1}$ is minus on it after the twist. The second line is its $j$-translate; the corresponding product commutes projectively with $j$, so there too its sign is minus. There is no vector simultaneously fixed by $j$ and $\delta$ in this pair of lines. The representation is unitary and these bases are orthonormal, so the same computation describes the invariant covectors. Up to a scalar the complete answer is
$$
 \ell(e_{u,b})=
   \begin{cases}
      1&u=0,2,\ b=1,\\
     -1&u=0,2,\ b=2,\\
      0&\text{otherwise}.
   \end{cases}                                                      \tag{3}
$$
The actual functional is nonzero. Indeed the true native positive mass in (2) gives a nonzero root evaluation on a finite linear combination of translates of the good spherical vectors at two and five. As the principal representatives below show, each such value is an evaluation through this same $\ell$. Thus the choice $\ell(e_{0,1})=1$ fixes exactly one common scale.

For reproducibility, to compute $\ell(R(q)e_0)$ try each of the twelve representatives $k^uG_0^b$. Multiply $q$ on the left by its inverse, or by its adjugate since the center is trivial. Let $v$ be the three-adic norm valuation of the resulting quaternion. Remove $\delta^v$ on the left and write the unit result $x+jy$. Membership in $J$ means $y\equiv0\bmod 3$ and $x$ is a unit. Exactly one representative works. There is a unique $(i,t)\in(\mathbf Z/3)^2$ such that $x\sim\omega^i(1+3\delta)^t\bmod 9$ up to a rational unit. Indeed the projective unit quotient here has order nine and these two independent elements have order three. The depth-two character is trivial on the pure $3j\mathcal O_{K,3}$ remainder, as in the induced model. The actual multiplier after twisting is $(-1)^v\omega^{-i-t}$. Multiply this by (3). This evaluates all quaternionic words without numerical approximations.

## Recovering the original vectors from marked vertices

Let $C_j$ be the successive depth-$j$ shadows of $z_*=10+\omega$ in the dyadic compact picture, $C=C_2\setminus C_3$, and $m=so$. Its three neighbors have shadows toward the original root, the forward branch $C_3$, and the side branch $C$, respectively. The first of these vertices has distance one from the original root, the latter two have distance three. Write $V_{\rm back},V_{\rm forward},V_{\rm side}$ for their spherical translates in the good representation at two. All three are defined by their vertices since the stabilizer acts trivially on the spherical vector modulo the center.

For a vertex of distance $e$, the spherical translate has value $c_e(-2)^i$ on the part of the boundary whose common path to the vertex has length $i$. The ratio of its unramified Satake parameters is $-1$, and $c_3/c_1=-1/2$ by the normalized principal-series formula and trivial central character. Thus $V_{\rm back}=c_1(1-3{\bf1}_{C_1})$ and $V_{\rm forward}-V_{\rm side}=6c_1({\bf1}_{C_3}-{\bf1}_{C})$. In the corrected Fourier basis $a_2=\bar\omega(3{\bf1}_{C_1}-1)$ and $b_2=6\bar\omega({\bf1}_{C_3}-{\bf1}_{C})$. Consequently their common-scale coordinates are
$$
                 -V_{\rm back},\qquad V_{\rm forward}-V_{\rm side}.   \tag{4}
$$
An unramified quadratic twist changes the sign of every odd-distance spherical translate together. At five the six first-neighbor vectors are $c_5(1-6{\bf1}_{C_z})$ in their six projective residue directions, since $a_5=0$. If $z=(1+\delta)^i\delta^b$, the physical function with stripped label $\gamma_5$ is $\omega^{-i}$. The sum of the six character values is zero, so multiplying each spherical translate by $\omega^{-i}$ and summing gives the original function up to the single nonzero factor $-6c_5$. Finally $v_-$ is the real-block difference of the two $G_0^{\pm1}$-translates with a factor $1/\sqrt2$. These constants are common to both old rows and to every thirteen-neighbor. Their values do not change the arithmetic ratios or any nonvanishing test below.

For a choice of one of the vertices in (4), a quinary direction, and optionally a thirteen-neighbor, choose a generator $q=x+jy\in\mathcal O$ of norm $2^e5\cdot13^f$ with $e=1,3$ and $f=0,1$ according to the choices. Its local column lattices must give precisely the prescribed vertices; all other local components are units. Rational invariance changes the value on the prescribed vertices to $\ell(R(q_3^{-1})v_-)$ on spherical vectors everywhere else. Any two generators of the specified local ideals differ by a right unit in $\mathcal O^\times$, under which $\ell$ is invariant. The exact enumeration below verifies existence and exactly twelve generators in every required cell. No unstated principal-ideal choices are needed. In particular the resulting numerical normalization is the same for the two original marked rows.

At two the semilinear compact column is $z\mapsto xz+r\bar y\bar z$, with $r=1+6\omega\bmod 8$. At five one takes $r=2\bmod5$. At thirteen choose $\omega\mapsto3\bmod13$ and use the matrix $(x,-\bar y;y,\bar x)$. For an integral primitive matrix with determinant of valuation $e$, its lattice is specified by its primitive image line modulo $\ell^e$. Either primitive column gives this line. This permits one to enumerate by $Nx+Ny=2^e5\cdot13^f$, with labels unaffected by a common integral unit.

## The dihedral projection at the thirteen-neighbor

The projective rational group $\mathcal D=\langle h,n\rangle$ of order twelve fixes the root at thirteen. Use the character $\lambda(h)=+1,\lambda(n)=-1$ and the projector $P_\lambda=12^{-1}\sum_{g\in\mathcal D}\lambda(g)R(g_{\rm old})$. Its generators are units away from two, three and five. At the true root value, with only a marked thirteen-vertex $e$ in addition to those old coordinates, rational left invariance gives
$$
        12\varphi_{P_\lambda v}(o;e)=
          \sum_{g\in\mathcal D}\lambda(g)\varphi_v(o;g^{-1}e).         \tag{5}
$$
The same statement for $I(U)$ follows by (1) and (2) on the fixed ray. On the fourteen directions there are a pair and two six-element orbits. In the coordinates conjugated by $s^{-1}$ the rotations are the six squares in $\mathbf F_{13}^\times$, and the reflection acts by $-1/t$. The two six-orbit stabilizers belong to the two reflection classes and the axis pair has the full rotation stabilizer. Only one of these six-orbits supports the signed sum (5).

This last selection is for one projected old vector at a prescribed thirteen-vertex observed through its root value. For a proposed Hecke identity on the original logarithm the old vector and the test may both transform by $\lambda$. Their stabilizer signs then multiply to one, so the same orbit elimination cannot be inferred for that twice-projected logarithmic integral. The norm-$39$ element $n_0$ sends $o$ to one of the marked axial thirteen-neighbors, and at the study place sends $t$ to $(\bar y/y)/t$. Its positive symmetrization gives a logarithm proportional to $\log_p(\bar y/y)$ times the mass with the two thirteen states included. It does not replace their two individual logarithms.

## Exact certificate and the calibrated edge

The [verification script](../scripts/verify_ordinary_thirteen_midpoint_table.py) enumerates the ring elements in the norm equation and computes (3) in $\mathbf Z[\omega]$. The [GitHub Actions job](https://github.com/Rogerhu12/math-research-public/actions/runs/48206964569/job/147973183054) ran at head `db5f9bb7fa0f1a6ddbc43713a38900ae663ce18a`. The script commit is `a102d6ed82159fff589664c41e9260ab483d62b6`. Each required tuple of primitive vertices was checked to have twelve generators, all giving the same ternary value. The script also checked invariance of the functional under $\omega,j,\delta$ on every basis vector and the unweighted Hecke sum: both sums over the fourteen neighbors are $-7$ times the native root values, as required by $a_{13}(E_{750})=-7$.

The values at the initial root in the common scale are $(6\omega,0)$ for $(a_2,b_2)$. Here is the complete finite result. In each coefficient $(a,b)$ signifies $a+b\omega$. A direction is a column $(x,y)$ in the thirteen-residue model above. The first bracket gives the two native values and the last gives twelve times their projections by (5).

```text
(1, 0) [(6, 0), (0, 0)] [(12, 6), (0, 6)]
(1, 1) [(-3, -6), (3, 0)] [(12, 6), (0, 6)]
(1, 2) [(0, -3), (0, 3)] [(0, 0), (0, 0)]
(1, 3) [(0, 0), (0, 0)] [(0, 0), (0, 0)]
(1, 4) [(3, -3), (-3, -3)] [(0, 0), (0, 0)]
(1, 5) [(0, -3), (0, -3)] [(-12, -6), (0, -6)]
(1, 6) [(0, -3), (-6, -3)] [(0, 0), (0, 0)]
(1, 7) [(0, -3), (0, 3)] [(12, 6), (0, 6)]
(1, 8) [(0, -3), (-6, -3)] [(0, 0), (0, 0)]
(1, 9) [(3, -3), (3, 3)] [(-12, -6), (0, -6)]
(1, 10) [(0, 0), (12, 6)] [(0, 0), (0, 0)]
(1, 11) [(0, -3), (0, -3)] [(0, 0), (0, 0)]
(1, 12) [(-3, -6), (-3, 0)] [(0, 0), (0, 0)]
(0, 1) [(-6, -6), (0, 0)] [(-12, -6), (0, -6)]
```

In particular the direction $(0,1)$ is $n_0o$. Its unprojected pair is $(-6-6\omega,0)$ while twelve times its projected pair is $(-12-6\omega,-6\omega)$. Calling $v_a,v_b$ the full marked old tensors with the indicated dyadic choices, the result in the original period scales shared by these two vectors is therefore
$$
        I_{P_\lambda v_b}(U;n_0o)=-\frac1{12}I_{v_a}(U;o)\ne0,\qquad
 \frac{I_{P_\lambda v_a}(U;n_0o)}{I_{v_a}(U;o)}
       =-\frac{2+\omega}{12\omega}.                               \tag{6}
$$
Only old coordinates $2,3,5$ are moved in $P_\lambda$; the argument after the semicolon denotes the separate thirteen-vertex. In particular no arbitrary deep dyadic vector is required for (6).

There is a corresponding nonzero logarithmic sum in the physical normalization. Write $R(n_{0,235})$ for the translation at the three old places only. The matrices of $n_0$ outside the marked places, excluding thirteen and the study prime, fix the remaining levels; at thirteen it interchanges $o$ and $n_0o$. At the study prime its action on $L$ is $(\log_p(\bar y/y))U-L$. Rational transport thus gives, for $v=P_\lambda v_b$,
$$
 I_v(L;n_0o)+I_{R(n_{0,235})v}(L;o)
      =-\frac{\log_p(\bar y/y)}{12}\,I_{v_a}(U;o).                 \tag{7}
$$
Here $\bar y/y$ is a unit at the study prime and is not a root of unity because its two split thirteen-adic valuations are nonzero and opposite. Its $p$-adic logarithm is nonzero. Equation (7) gives an actual nonzero sum for each prime on the stated ray. The old projection mixes the complete old torus characters; the two terms of this sum have not been identified as logarithms of rank-two lines alone. In particular (7) does not establish nonvanishing of any one of the original marked rank-two derivatives for infinitely many primes.

There is a sharper description of (7) on each original toric line. At thirteen $n_0o=\bar y\,o$ since $n_0=\bar y j\delta$ and $j\delta$ is an integral unit there. For a component $w$ with full old compact character $\nu$ whose product on the principal sixth roots is one, put $a_\nu=\nu_{235}(y)$. Its value on $\bar y$ at these places is $a_\nu^{-1}$ since $y\bar y=13$ is rational and the central character is trivial. Rational transport by $\bar y$ acts at the study prime by $t\mapsto(\bar y/y)t$. It gives the two exact formulas
$$
 I_w(U;n_0o)=a_\nu I_w(U;o),\qquad
 I_w(L;n_0o)=a_\nu \{I_w(L;o)+\log_p(\bar y/y) I_w(U;o)\}.
$$
On the other term, $n_0=j\delta y$ and $\nu_{235}(\delta)=1$ on this component. The study action of the rational $j$ is $t\mapsto-1/t$, so $I_{R(n_{0,235})w}(L;o)=-a_\nu I_w(L;o)$. These formulas exhaust the straight test: the two thirteen-vertices are fixed by the compact original $K_{13}$ torus, and the test is invariant under its global sixth-root markings at $p$. Components with nontrivial sixth-root character give zero on both sides; inversion by $j$ preserves this exclusion. Thus the primitive logarithm $I_w(L;o)$ cancels separately on each contributing character in (7). The nonzero right side measures the weighted sum of their masses. A deduction about a primitive derivative requires an independent determination of one term beyond (7).


## 补证：一个原辅助十三向量及两个真正非零sextic中央分量

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-six-neighbour-centered-logarithm-at-thirteen-and-the-two-primitive-sextic-components-of-the-native-plane.md)。以下保留全部证明正文。

# A single six-neighbour logarithm at thirteen and the two primitive sextic components of the native plane

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, and use the definite transfer of $\pi_{750}$ to $B=K+jK$, $j^2=-1$. Keep the actual compact toric functions $F_\chi=\bar\chi$ and the ternary and quinary marks of [the corrected midpoint plane](../notes/2026-12-09-two-native-rows-on-an-invariant-dyadic-plane-for-the-norm-sixteen-comparison.md). Write $f_A,f_D$ for the two complete native toric tensors, of respective characters $\Omega=\kappa_{30}$ and $\Omega\tau$ with $\tau=\chi_{-2}\circ N_{K/\mathbf Q}$. Their ordered elliptic pairs are $(22500,25)$ and $(-180000,-200)$. For the original straight study tests $U={\bf1}_{\mathbf Z_p^\times}$ and $L=U\log_p$, put $M_f=I_f(U)$ and $J_f=I_f(L)$. On the fixed ordinary split ray of [the fourteen marked masses](../notes/2026-12-09-the-actual-root-functional-and-the-fourteen-marked-masses-of-the-ordinary-norm-thirteen-sphere.md), $M_A\ne0$ and $M_D=0$. The original bad condition for $E_{-200}$ gives $J_D=0$. In the following formulas $m_A=J_A/M_A$ is the normalized *projective* center; it includes the scale of the primitive unit-annulus distribution. We distinguish the pure tensors $f_A,f_D$ from the native plane vectors $v_a,v_b$ with dyadic components $a_2,b_2$ and the same other factors. Their straight readings agree at the unmarked thirteen-root. This does not give equality on every marked thirteen-edge.

## The signed orbit in the actual residue coordinates

At thirteen fix $\omega\equiv3$, $\delta\equiv7$ and take the ordinary column slope $t=x/y$. Denote by $e_t$ the translate of the normalized spherical vector at the neighbour of slope $t\in\mathbf P^1(\mathbf F_{13})$. Write
$$
 y=4+\omega,\quad h=\delta+jy,\quad n=j\delta\omega,\quad
 s=\bar\omega+j\delta,\quad w=s\omega s^{-1},\quad d=s\delta s^{-1}.
$$
On $\mathcal D=\langle h,n\rangle$ projectively use $\lambda(h)=1,\lambda(n)=-1$. Conjugating by $s^{-1}$ makes the rotation subgroup the squares in $\mathbf F_{13}^\times$, and a generator acts by $4$, with $\lambda=-1$. Indeed the order-three rotation has value $+1$ and the central order-two rotation has value $-1$. The formula $s(t)=(9t+7)/(7t+3)$ gives $s^{-1}(0)=5$. Hence the native slopes $s(5\cdot4^r)$, in order, are
$$
                 0,\ \infty,\ 3,\ 2,\ 8,\ 1.                        \tag{1}
$$
The stabilizer of $0$ is generated by $h$, since $h(t)=t/(t-1)$ modulo thirteen. With $\lambda$ projected solely at thirteen we obtain the fixed single local vector
$$
 u=P_\lambda^{(13)}e_0
    =(e_0-e_\infty+e_3-e_2+e_8-e_1)/6.                              \tag{2}
$$
Its other components, including the whole study test, have not been rotated. The four directions off the two native axes do not vanish individually.

For either complete native toric line, observations on $3,1$ agree and observations on $8,2$ agree, for $U$ and for $L$. To see this, the rational elements $\omega,\delta$ act at thirteen by the squares, generated by $9,-1$. The changes of slope within the two pairs have ratios $3$ and $4$, both squares. At $p$ their slope multipliers are sixth roots, preserving both the unit indicator and the logarithm. The product of the old characters on either rational element is one since the global finite toric character is principal on it, including $\delta$'s uniformizer at three. All other components are spherical units. This proves the two cancellations via rational transport of the original period, including its parent subtraction.

To fix the sign of the axial reading take $a=y\omega^2=1+4\omega^2$, $z=a/\bar a$ in the study field. At our thirteen-place $a\equiv11\ne0$ and $\bar a\equiv0$, so $R(a_{13})e_{\rm sph}=e_\infty$ and $R(\bar a_{13})e_{\rm sph}=e_0$. The rational elements $a,\bar a$ are units at $p$. For an old toric line of local product $\nu_{\rm old}$ on $2,3,5$, put $\theta=\nu_{\rm old}(a)^{-1}$. For a test $\Psi$ on the native projective line, transport gives
$$
 I_f(\Psi;e_\infty)=\theta I_f(\Psi(z\,\cdot)),\qquad
 I_f(\Psi;e_0)=\theta^{-1}I_f(\Psi(z^{-1}\,\cdot)).
$$
The primitive subtraction on both sides is at the same root-fixing slope change. If $\Psi$ is sixth-root invariant, (2) is their signed difference divided by six. In particular
$$
 \begin{split}
  6I_f(U;u)&=(\theta^{-1}-\theta)M_f,\\
  6I_f(L;u)&=(\theta^{-1}-\theta)J_f
                  -(\theta^{-1}+\theta)\log_p(z)M_f .                \tag{3}
 \end{split}
$$
These are statements on the *unaveraged* local vector (2). They are compatible with the split axial Hecke identity but identify one specified signed orbit whose entire test has these values.

Here $\theta_A=\omega^2$ and $\theta_D=-\omega^2$. At two $a$ is scalar modulo four and belongs to the nontrivial last digit modulo eight. Its restored determinant sign is $\chi_{-2,2}(13)=-1$. The dyadic factors $f_A,f_D$ have eigenvalues $-1,+1$ since the additional quadratic $\tau_2$ takes value $-1$. At three $a=-1-2\delta\sim X(1+3\delta)\bmod9$ with $X=1-\delta$ and $X(1+3\delta)=10+2\delta$. Both native vectors have $X=1$ and depth-three value $\omega^{-1}$. At five $a\equiv1-\omega^2=-\delta\omega$. The actual native character is $\epsilon_5\gamma_5$, with $\gamma_5(\omega)=\omega^{-1}$, $\gamma_5(\delta)=1$ and $\epsilon_5(\delta)=-1$. Multiplying these three eigenvalues gives $\omega$ and $-\omega$. Alternatively $\Omega^2=\eta_{30}$ has nontrivial cubic Frobenius at $13$, since $30^4\equiv9\bmod13$.

It follows from (3) that the projected orbit has a nonzero mass on $f_A$ and the exact nonzero centered logarithm
$$
       I_A(L;u)-m_A I_A(U;u)=\frac{\log_p(z)}6 M_A.                 \tag{4}
$$
The ratio $z$ is a study unit with opposite nonzero valuations at the two thirteen-places of $K$. It is not a root of unity, hence its $p$-adic logarithm is nonzero. In contrast (3) gives zero for both readings on $f_D$ when $E_{-200}$ is bad. This distinguishes (4) from the two-logarithm sum for the raw dyadic vector $v_b$.

## The actual auxiliary characters on the native plane

For a unit-torus character $\chi$ on the native split thirteen-place, its residue action on slopes is by multiplication in $\mathbf F_{13}^\times$. On the twelve off-axis directions this is a regular orbit. Use the idempotent $P_\chi^{(13)}=12^{-1}\sum_t\bar\chi(t)R(t)$ on it. Relative to $e_1$, the coefficients of the four off-axis directions in (2) have Fourier polynomial
$$
 T^4+T^3-T-1=(T+1)(T^3-1),                                        \tag{5}
$$
up to the common $1/6$. Indeed $2$ generates $\mathbf F_{13}^\times$, $3=2^4$ and $8=2^3$. In (5) $T=\chi(2)$ on an eigenvector of eigenvalue $\chi$, while the formula for $P_\chi e_1$ itself uses $\bar\chi$. First impose at thirteen only the even parity $P_+=(1+R(-1))/2$ on (2), so that $T^6=1$. The two axes remain, cubic and quadratic nontrivial characters disappear by (5), and the only off-axis components left have exact character order six. Each has nonzero coefficient. This is a cut of the auxiliary vector; no odd-parity component of a general logarithmic distribution has been asserted zero.

On the unchanged native ternary and quinary marks the old dyadic circular characters of $a_2$ are $\gamma,\gamma^2$ and those of $b_2$ are all three cubics times one of the two conductor-three quadratics. In these stripped characters $\gamma(\omega)=\omega^{-1}$. The native character is $\gamma^2$ for $a_2$ and $\tau_2\gamma^2$ for $b_2$. The $\delta$-even auxiliary condition forces the genuine dyadic $\delta$ value of the native character; this leaves only the quadratic $\tau_2$ among the two conductor-three dyadic quadratics. An auxiliary primitive sextic is nontrivial on the order-three native rational rotations, so only the *other* cubics enter these terms. The matching full characters are
$$
 \Omega\,\tau^t\,\eta_{26}^{\,j}\,(\chi_{13}\circ N),
 \quad (t,j)=(0,-1),\ (1,1),\ (1,-1).                            \tag{6}
$$
In fact $26=2\cdot13$ gives the actual extra $\gamma$ at two, is a cube at three since $26\equiv-1\bmod9$, and is an unramified cubic parameter at five, with trivial units and trivial value on the central uniformizer there. The extra $\chi_{13}\circ N$ is trivial at the other old places: its unramified values are trivial after the norm on the inert unit-torus, and $(13/3)=1$ at the ramified uniformizer. It supplies exactly the quadratic part of the primitive sextic at thirteen. The principal $\omega$ fixes the cubic part, and class number one removes any unramified finite ambiguity. In our branch this gives $\chi(9)=\omega^j$ since $\omega/\bar\omega=9$ at thirteen. Returning to the two CM factors gives the actual ordered elliptic coefficients
$$
\begin{array}{c|c}
 (t,j)&\text{ordered pair}\\\hline
 (0,-1)&(73125,100\cdot13^5)\\
 (1,1)&(-11250\cdot13^5,-650)\\
 (1,-1)&(-585000,-800\cdot13^5).
\end{array}                                                        \tag{7}
$$
Indeed the first member of the native toric pair is multiplied by $26^{2j}13^3$ and the second by $26^{-2j}13^3$, reducing by a positive rational sixth power when needed. The spherical axial term retains its genuine primitive and local unramified factors. It gives just the two native readings (3). An auxiliary nontrivial quadratic trivial on the square subgroup has zero coefficient in (5), so it produces no extra diagonal row here.

## Separating the three central products

The following readings use only the certified fourteen root values in [the original table and its full enumeration](../notes/2026-12-09-the-actual-root-functional-and-the-fourteen-marked-masses-of-the-ordinary-norm-thirteen-sphere.md). They share its common normalization, in which $v_a$ and $v_b$ at the original root have values $6\omega$ and $0$. Write $A(t),D(t)$ for the actual *plane* values at the thirteen-neighbour $t$ of these two vectors. In particular $D(t)$ here is not the table of the single pure vector $f_D$. Extract the six even readings $[W(2^k)+W(-2^k)]/2$ for $k=0,\ldots,5$, remembering that the source column $(1,i)$ represents $t=1/i$. In these coordinates they are
$$
 \begin{array}{c|rrrrrr}
 W &0&1&2&3&4&5\\\hline
 A&-3-6\omega&-3\omega&0&-3\omega&3-3\omega&-3\omega\\
 D&0&-3&6+3\omega&-3-3\omega&0&0 .
 \end{array}                                                       \tag{8}
$$
For example the second pair in the second row uses the values $3\omega$ and $-6-3\omega$ at slopes $2,-2$. The raw, unaveraged $u$ has observed $D$-mass $-6\omega/12$ before multiplication by the universal primitive factor $(1-\alpha^{-1})^2$. The same value comes from the even part: its signed off-axis combination on (8) is $(-3\omega)/6$, and both original axial $D$-masses are zero. This equality of two masses does not permit omission of odd characters in a transported logarithmic test.

For a primitive sextic at thirteen put $Z=\bar\chi(2)$. The Fourier-reading scalar at $P_\chi e_1$ is $1/6$ times the polynomial of its row in (8) evaluated at $Z$. In the two cases the polynomials reduce, at such $Z$, to
$$
 A:\ -3-6\omega+(3-3\omega)Z^4,\qquad
 D:\ -3Z+(6+3\omega)Z^2-(3+3\omega)Z^3.
$$
Here $Z+Z^3+Z^5=0$. At $Z=-\omega$ both values are zero; at $Z=-\omega^2$ the values are respectively $9\omega^2$ and $3(\omega-1)$. Since $\chi(9)=\chi(2)^8$, the latter is $j=-1$ in the true label (6). Formula (5) multiplies these two nonzero readings by nonzero local Fourier factors on the orbit $u$. The former ($j=+1$) occurs in the $D$ row but has zero root reading. The $A$ row has no matching dyadic cubic at that $j$.

We explain why these are tests of individual central products rather than a linear combination of central products. First the rational $\omega,\delta$ and the auxiliary $\chi$ isolate a unique actual dyadic character among the old constituents of the indicated plane vector. Its coefficient is nonzero: the midpoint calculation gives $\bar\omega\chi_2(z_*)$ on every supported stripped character. The full compact toric lines at two, three and five are nonzero and each is one-dimensional for its marked character. At a compact nonsplit torus modulo center the corresponding normalized local toric squared pairing of such a vector is nonzero by orthogonal projection.

At thirteen the split torus is not compact modulo center. To check the local factor take the spherical principal-series boundary picture on $\mathbf P^1(\mathbf Q_{13})$ for the unramified representation. The translate attached to $e_1$ has one value on the first-level shadow with residue slope one and another value on its complement; the multiplier uses the normalized Busemann function of that first edge. The two values are distinct: if they coincided, this spherical vector and its translate would span the same line, which by the maximal compact and one Cartan step would give a one-dimensional representation. The weight-two cuspidal unramified representation is infinite-dimensional. Each neighbour translate has the same two values on its corresponding shadow and complement. Thus $P_\chi e_1$ for nontrivial $\chi$ vanishes away from the twelve residual unit disks and restricts to a nonzero common multiple of $\bar\chi(t)$ on slope units. This verifies its support on $\mathbf Z_{13}^\times$, also on the two disks containing zero and infinity where it vanishes. For a verification by the local toric functional, use the open split-torus orbit with parameter $t\in\mathbf Q_{13}^\times$. In a flat principal-series trivialization its equivariant integral against the full character is integration against $\chi(t)$ times unramified modulus and inducing factors. On the support, these extra factors are constant and the local integral is the nonzero scalar times $\int_{\mathbf Z_{13}^\times}\bar\chi(t)\chi(t)d^\times t$. This is independent of the character's unramified value on $13$. More intrinsically, the two closed orbits $0,\infty$ have only unramified unit characters in their principal-series fibers. A toric equivariant functional for the ramified $\chi$ must therefore restrict nontrivially to the open orbit. Indeed the quotient of the smooth induced space by compactly supported sections on the open orbit is the sum of the two endpoint fibers; local constancy after trivialization proves this by cutting off endpoint neighborhoods. On the open orbit equivariance determines Haar integration up to one constant. This proves nonvanishing for the stated marked vector in the actual local toric model.

At all remaining good places the unramified test is spherical. A global toric period with the indicated old vector and matched $P_\chi e_1$ is its actual root reading up to a single nonzero Haar and normalization constant. The finite idèle classes can be represented by compact units since $h_K=1$; the complete characters on those units cancel against the integrand, including the rational-unit relation across the markings. Equivalently use right eigenvector $\nu$ and integrate against $\nu^{-1}$. The ramified ternary $\delta$ value has been fixed and the infinite component is projectively trivial. The unramified distinguished local spherical factors are nonzero, as in the original norm-sixteen comparison. The toric central-value formula, with these local factors, now tests $L(\phi_{750}\nu,1)L(\phi_{750}\nu^{-1},1)$ for the CM normalization. See [Cai, Shu and Tian, *Explicit Gross--Zagier and Waldspurger formulae*, toric period formula and local test vectors](https://arxiv.org/abs/1408.1733). In particular the two $j=-1$ products in (7) are nonzero, and every individual elliptic curve in those two pairs has nonzero central value and rational rank zero by the analytic-rank-zero theorem for modular elliptic curves. The product for $(1,1)$ is zero. No rational rank is assigned to that pair here.

In fact all six elliptic signs in (7) are positive. At thirteen the extra exponents one or five have local root number $(-1/13)=1$; five retains its original exponent, and the ternary units change by factors congruent to one modulo nine before any sixth-power reduction. At two the positive pair has odd part congruent to $1\bmod4$ and the two valuations zero and two are exchanged relative to the native pair. For the negative pairs the odd parts are $3\bmod4$, where the dyadic root number is $-1$ at every valuation in question. Hence the native positive signs are preserved by the local formulas. See [Várilly-Alvarado, Lemma 4.1 and Proposition 4.4, formula (12)](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf). The zero product yields at least one positive even analytic order of vanishing in its two factors.

## Two norm-thirteen transformations of the same fixed old space

The choice $a=1+4\omega^2$ does more than determine its physical logarithm in (3). At two it fixes the initial two-edge path to the midpoint and interchanges the forward and side neighbour there, since its last level-three digit is nontrivial. On $(a_2,b_2)$ the stripped permutation has eigenvalues $+1,-1$ and the restored determinant character at $13$ contributes $-1$. Thus its true matrix in that basis is $\operatorname{diag}(-1,1)$. After conjugation by $s^{-1}$ this dyadic space is the two-dimensional sum-zero space in the three first-neighbour spherical vectors. The midpoint stabilizer preserves it. At three the entire twelve-dimensional representation is preserved. At five $a,h,n$ are maximal-order units and preserve the five-dimensional space spanned by the six spherical neighbours modulo their sum, with the fixed removed twist restored. The full rational group $\langle a,h,n\rangle$ consequently preserves the product of these three spaces at the old places, of dimension at most $120$, even though the thirteen-place action of $a$ is not compact. This does not license dropping any study-prime slope map.

There is a second split torus in this group. In $B$ one has the exact equalities
$$
                   a=w g,\qquad g=2+3h/4=s(2-3j)s^{-1}.             \tag{9}
$$
For a direct product check $w=s\omega s^{-1}$ has $K$-part $(-3-2\omega)/4$ and $j$-part $\delta\omega(\omega-\bar\omega)/4=-3\omega/4$ in the convention $x+jy$. More explicitly its $j$-part is $\bar x_s y_s(\omega-\bar\omega)/(N s)$, with $\bar x_s=\omega,\ y_s=\delta$. Multiplying its inverse by $a$ then gives $K$-part $(11+6\omega)/4$ and $j$-part $3y/4$ since $\omega a=y$. These are exactly the two parts of $2+3h/4$. The last equality uses $sjs^{-1}=-h/4$. It follows that $aha^{-1}=w h w^{-1}=hw$ projectively. The two norm-thirteen translations $a,g$ belong respectively to $K^\times$ and $s\mathbf Q(j)^\times s^{-1}$. At thirteen these native and Gaussian apartments share the direction $0$: the native axes are $0,\infty$ and the two fixed slopes of $h$ are $0,2$. The factors $s,w$ have unit determinant at the study prime, but $w$ still transports the actual projective integral there.

For example, in the Gaussian residue coordinate $t/(t-2)$ the four entries of (1) away from the Gaussian axes are $1,3,-3,-1$ with signs $-,+,+,-$. The original Gaussian unit rotation alone does not interchange the two pairs. Although the trivial global Gaussian toric period in this representation vanishes (the rational central factors for $\mathbf Q(j)$ are those of $E_{750}$ and $E_{-750}$, both with root number $-1$ by the same local formulas), it uses the complete Gaussian torus projection at the other places. One cannot impose that projection on the native rows of (6) without analyzing its effect. Equations (3) and (4) give an actual centered nonzero logarithm in one fixed thirteen-component. Equations (5)–(8) explain which additional elliptic periods are seen when the even auxiliary sector is attached to the raw native plane. Neither statement identifies an original rank-two derivative as nonzero for infinitely many study primes.
