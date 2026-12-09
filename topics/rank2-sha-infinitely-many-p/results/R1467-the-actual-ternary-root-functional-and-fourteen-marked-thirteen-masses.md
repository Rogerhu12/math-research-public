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
