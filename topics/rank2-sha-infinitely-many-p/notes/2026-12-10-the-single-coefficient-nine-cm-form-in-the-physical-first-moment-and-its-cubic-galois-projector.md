# The single coefficient-nine CM form in the physical first moment and its cubic Galois projector

Write $E_B:y^2=x^3+B$, $K=\mathbf Q(\omega)$, $\omega^2+\omega+1=0$ and $\delta=1+2\omega$. Choose the holomorphic CM type, the invariant differential $dx/(2y)$, and the original normalized pair in degree $90$ on $E_1$,
$$
 C=s_{225},\qquad R_0=a_{5625}/a_{5625}(0).
$$
Let $p$ be an inert study prime satisfying the fixed good-prime assumptions of [the signed comparison](2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md). The original unit frame $B=(x\sigma^2)^{45}$ and the arithmetic reference $R_0$ give $F=D_C/D_B$ and $F_0=D_C/D_{R_0}$. Since $D_C(0)=0$ and $D_B(0)=D_{R_0}(0)=p+1$, their derivatives agree at zero. Work with the physical pair $(C,R_0)$ throughout the Hecke decomposition. Let $D_0$ be its fixed denominator in the integral centered-moment construction.

For every $c\in(\mathbf Z/180)^\times$ the complete limit and its first scalar satisfy
$$
 (\mathcal V_p^0)_c(q)=L_p(1)
       \sum_{\substack{n\equiv c^2\bmod180\\(n,30)=1}}
             a_n(E_9)q^n,\qquad
 L_p(1)=-\frac{24D_0(p+1)}{p\delta}F'(0).                 \tag{1}
$$
Each finite even centered row has the same restricted Fourier expansion, with its own rational first scalar. This identifies the Hecke system even at primes away from the full ray, on every retained index. The arithmetic product attached to the original pair retains a nontrivial order-three Artin character. It can be realized on a fixed cubic field by a degree-$27$ rational isogeny.

## The single-character calculation

Use the norm-one group $\mathcal N\subset(\mathcal O_K/180)^\times$ and its actual finite evaluation functional from [the full centered descent](2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md). For $\alpha\in\mathcal N$ write $\tau=\pm1$ for its residue modulo $\delta$, and choose $b$ with $b/\bar b=\tau\alpha$. A split prime generator $\lambda\equiv b\bmod180$ may represent it. In the reduced sigma frame the unary correspondence is
$$
 W(b)=\frac{1}{\bar\lambda}\operatorname{Tr}_{[\bar\lambda]}[\lambda]^*.
                                                               \tag{2}
$$
Here the pullback and transfer are between the symmetric theta lines with their common rigidification. A rational prime norm $\ell$ gives exactly $\ell$ points of the trace fiber. The factor $1/\bar\lambda$ includes the two factors $1/\sqrt{\ell}$, one from the unitary correspondence and one from its finite descent, and the factor $\lambda$. [The oriented split-shell factorization, (6)–(7)](2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md) on the two slots evaluates at $\alpha$ by the covector
$\tau(\operatorname{ev}_0W(b)^{-1})^{\otimes2}$. It holds for both orientations of the two-slot alternating input and for each centered finite row. Each of $C,R_0$ is an eigenvector for (2). Indeed at the old places it intertwines exactly the norm-one rotation on the finite Heisenberg translations. Its ratio to the common adelic Weil lift of this rotation is scalar by irreducibility. At the three nonsplit old places the specified characters in the scalar-five Schwartz model are one-dimensional. Denote the eigenvalues by $w_C(b), w_R(b)$. The complete centered functional therefore satisfies
$$
 L_{p,h}(\alpha)=\frac{\tau}{w_C(b)w_R(b)}L_{p,h}(1),\qquad
 L_p(\alpha)=\frac{\tau}{w_C(b)w_R(b)}L_p(1).                \tag{3}
$$
The same multiplier applies to the complete signed principal-character series of this physical pair by (7) of the oriented split-shell calculation. These equations also hold when a first coefficient is zero. The unit-rotation and rational-unit laws for $W$ make their right sides independent of the choice of $b$. The old coefficient on $\mathcal N$ is one character. By [the central sign and cubic character calculation](2026-12-10-twenty-seven-rational-cubic-twist-rows-for-the-original-derivative-with-its-physical-reference.md), it is among the restrictions $\eta_{225m^2}$ for $m=2^i3^j5^k$, $0\le i,j,k<3$, with
$$
 \psi_B((b))=b\,\eta_B(b)
$$
for prime-to-$30$ principal ideals. In particular $\eta_B(\alpha)=\tau\eta_B(b)^2$ on the representation above. This convention uses the ideal generator in the holomorphic CM type.

We identify the absolute character in (3) by an exact split calculation on the given geometric sections. The comparison line used to determine the orientation is the actual $E_{25}$ section
$$
 G_{25}=\sigma^{30} P_{25}(x^3),\quad
 P_{25}(X)=(X^2+20X-8)(X^3-96X^2+48X+64).
$$
Its realization and normalized central value one are proved in [the scalar-five construction, (1)–(10)](2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md). Pulling it back by $[\delta]$ puts it on the same degree-$90$ line as $C$ and $R_0$. The transfer in (2) commutes with this pullback because $N\delta=3$ is coprime to $\ell$. This follows directly from the bijection of transfer fibers and the normalized identities of symmetric theta lines. Thus its eigenvalue can be computed in degree $30$.

Here is why a common orientation for the relative characters suffices. In the scalar-five theory the splitting character is fixed as $\chi=\psi_{25}N^{-1/2}$. For each label the toric character satisfies $\chi\widetilde\eta_{B,0}=\psi_B N^{-1/2}$, where $\widetilde\eta(z)=\eta(z/\bar z)$. The old Weil eigenspace has character $\bar\eta_{B,0}$ by [Yang, (2.8) and Corollary 2.4](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). In any two labels the splitting scalar cancels. The geometric isogeny action and this adelic action have one common choice of direct or inverse torus convention at all three old places. To see the uniformity, apply the transfer to the rational Heisenberg shifts $D_v$. Their geometric shifts are $w=-\bar v\Omega/8$ on the degree-$480$ cover in (7) of the scalar-five construction, with the same formula for every rational $v\in K$. Passing to the given cover changes this by one fixed $K^\times$ scalar. Conjugation of that shift by $f(z)\mapsto f(tz)$ replaces $w$ by $w/t$. Transfer commutes with the same conjugation on the finite theta group for $t=\lambda/\bar\lambda$, since the denominator is invertible there. This yields the same rational torus map at every old place. The old good-vacuum factors outside the three old places cancel in ratios; the finite Hecke twist at a prime generator follows from the principal idele relation. Consequently there is one $\epsilon\in\{1,-1\}$ such that
$$
 \frac{w_B(\lambda)}{w_{25}(\lambda)}
   =\left(\frac{\eta_B(\lambda)}{\eta_{25}(\lambda)}\right)^\epsilon
                      \quad(B=225,5625).                           \tag{4}
$$
The next calculation fixes that common convention and independently tests it on three different generators. Each individual $w_B$ is in $\mu_6$: (2) has finite image, is defined over $K$, and acts on the corresponding $K$-line. For $C,G_{25}$ this also follows immediately from their rational polynomials. The six possibilities stay distinct under reduction at any of our testing primes.

## The three complete trace fibers

Let $\lambda=a+b\omega$ have norm $\ell$, and let
$$
 r_\lambda(z)=\frac{\sigma(\lambda z)}{\sigma(z)^\ell}
      =\lambda\prod_{T\in(E_1[\lambda]\setminus0)/\{\pm1\}}
                            \big(x(z)-x(T)\big).
$$
Its divisor and leading term give this equality since $\ell$ is odd. For the invariant section $V=\sigma^d P(x^3)$ the eigenvalue in (2) can be evaluated at $[\bar\lambda]Z$ by
$$
 w_V(\lambda)=
 \frac{\sum_{S\in E_1[\bar\lambda]}
    \left(\frac{r_\lambda(Z+S)}{r_{\bar\lambda}(Z+S)}\right)^d
                     P\big(x([\lambda](Z+S))^3\big)}
      {\bar\lambda\,P\big(x([\bar\lambda]Z)^3\big)}.                \tag{5}
$$
We use the degree-fourteen $P_{225}$ of [the original division divisor, (2)](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). At a good testing prime the reduced expression (5) reads the characteristic-zero eigenvalue exactly as a sixth root. The certificate finds four denominator-unit fibers for each $\ell$, sums every point of each kernel and checks that every fiber gives the same two values. The reduction primes are split of the form $r=N(1+6m\ell\omega)$. All $E_1[2\delta]$ are rational at such primes: $x^3+1$ splits and $(0,\pm1)$ are the nonzero $\delta$-torsion. Thus the CM Frobenius, up to complex conjugation, is the generator congruent to $1$ modulo $2\delta$, giving $E_1[6m\ell]$ rational there. The script also constructs and checks all points of the two order-$\ell$ kernels directly, including their disjointness away from the origin.

| $\ell$ | $\lambda$ | $r$ | $\omega\bmod r$ | $w_{225}$ | $w_{25}$ | $(w_{225}w_{5625})^{-1}$ |
|---:|---|---:|---:|---|---|---|
| $7$ | $3+\omega$ | $1723$ | $1681$ | $\omega^2$ | $1$ | $\omega$ |
| $13$ | $4+\omega$ | $6007$ | $5929$ | $-1$ | $-\omega$ | $1$ |
| $19$ | $5+2\omega$ | $207481$ | $207025$ | $\omega^2$ | $\omega$ | $\omega$ |

For each coefficient $B$ and each of the three $\ell$, direct counting on $y^2=x^3+B$ over $\mathbf F_\ell$ gives the trace of $\eta_B(\lambda)\lambda$. Exactly one of the six unit multiples of $\lambda$ gives this trace. This follows also because equality of two traces for distinct units would make one element the conjugate of the other, with the wrong prime ideal. Comparing the first two measured columns in (4) selects $\epsilon=-1$ uniquely. The last column then follows from (4) with $B=5625$.

Checking the three last-column entries against $\eta_{225m^2}(\lambda)^2$ gives **exactly** $(i,j,k)=(0,0,2)$. Its curve has $B=140625=9\cdot5^6$, hence is rationally isomorphic to $E_9$. This checks all twenty-seven characters by direct finite-field counts. Independently the cubic symbols of $2,3,5$ at the three primes distinguish the twenty-seven vectors because their exponent matrix over $\mathbf F_3$ has full rank. The data and comparisons are reproducible in the [certificate](../scripts/verify_three_split_traces_of_the_physical_e225_section.py). The [Actions job](https://github.com/Rogerhu12/math-research-public/actions/runs/48466108038/job/148878441299) at head $c8a97ce9ab7e258786171ccb38e4897bf42abcb1$ produced report SHA-256 $b0a81f6f050d1ac74182474d001c0f2630f0ec6772f92956892be2d65d2c4aac$. Inserting the resulting $\eta_9$ into the norm-one Fourier formula and summing the six generators of each ideal proves (1).


## The order-three character on the fixed cubic field

Let $u=\sqrt[3]{5}$ be the real root, $M=\mathbf Q(u)$ and $H=K(u)$. Write $\sigma u=\omega u$ and let $\sigma$ fix $K$. Complex conjugation fixes $u$ and inverts $\sigma$. The Galois group of $H/\mathbf Q$ is $S_3$. The order-three character $\xi$ of $\operatorname{Gal}(H/K)$ occurs in the standard representation $\rho=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\xi$. The two choices $\xi,\xi^{-1}$ give the same induced representation. The original two CM characters differ from $\psi_9$ by these opposite cubic characters: $225/9=5^2$, $5625/9=5^4$. Restriction to $G_K$ and induction give the exact equality of representations and primitive Artin $L$-functions
$$
 V_p(E_9)\otimes\rho \simeq V_p(E_{225})\oplus V_p(E_{5625}),\qquad
 L(E_9,\rho,s)=L(E_{225},s)L(E_{5625},s).                         \tag{6}
$$
In particular checking the holomorphic carrier in (1) does not remove the cubic character at $5$ in (6).

There is an explicit integral form away from $3$. Over $M$ the maps
$$
 i_1(x,y)=(u^{-2}x,u^{-3}y),\qquad
 i_2(x,y)=(u^{-4}x,u^{-6}y)
$$
identify the last two curves with $E_9$. The map $(R,P,Q)\mapsto R+i_1(P)+i_2(Q)$ induces a rational homomorphism
$$
 E_9\times E_{225}\times E_{5625}
               \longrightarrow \operatorname{Res}_{M/\mathbf Q}E_9. \tag{7}
$$
Over $H$, identify all source and target factors with $E_9$. On the three embeddings $u,\omega u,\omega^2u$ its matrix is
$$
 \begin{pmatrix}1&1&1\\1&\omega&\omega^2\\1&\omega^2&\omega\end{pmatrix}.
$$
Its conjugate transpose composed with it is $3I$. Its determinant is $\pm3\delta$ of norm $27$, giving degree $27$ on the complex uniformization, with kernel killed by $3$. Consequently for every $p>3$ (including good split and inert primes) (7) induces isomorphisms on the full $p$-power Tate modules and on each $p^n$-torsion. It identifies the respective local Kummer images since its quasi-inverse has composition $[3]$. Shapiro globally and over each completion therefore identify the usual finite-level Selmer groups and, after the Mordell–Weil quotient, the entire usual $\Sha[p^\infty]$ over $M$ with the direct sum of the corresponding three groups over $\mathbf Q$. This includes primes of bad reduction. The degree argument requires no prior finiteness of a primary group.

For example, for every $p>3$ one can explicitly remove the $E_9$ component by the Galois idempotent $1-(1+\sigma+\sigma^2)/3$ on the three embedded copies over $H$. Over $K$ the two CM eigenspaces then separate by the idempotents $3^{-1}\sum_{j=0}^2[\omega]^{-kj}\sigma^j$ for $k=1,2$. In Mordell–Weil points, the two independent original rational points map to
$$
 i_1(-6,3)=(-6/u^2,3/5),\qquad i_1(6,21)=(6/u^2,21/5).             \tag{8}
$$
They satisfy $\sigma P'=[\omega]P'$. The opposite eigencharacter comes from $E_{5625}$. Its rational rank is zero and its $K$-rank is zero as well: the quadratic twist by $K$ is the rational $3$-isogenous CM curve $E_{-27\cdot5625}$. Meanwhile any rational point of $E_9$, including $(3,6)$, is killed by the displayed nontrivial projector.

At an inert $p>5$, $u$ has a unique value in $\mathbf Q_p$ and all three roots lie in $K_p$. The pullback of $dx/(2y)$ along $i_1$ has multiplier $u$. Thus for either $P=(-6,3)$ or $P=(6,21)$ the three Galois logarithms of (8), in this order, are
$$
 u\log_{E_{225}}(P)\,(1,\omega,\omega^2).                           \tag{9}
$$
The formula is exact after multiplication into the formal group, hence also for the group logarithm. Any two fixed linear functionals of this three-place logarithm give a matrix on the two points of rank at most one. In particular its determinant vanishes. The nonzero arithmetic scalar required by (1) cannot be deduced from two independent evaluations of these linear logarithms. A height or a derived reciprocity formula on the nontrivial cubic component would have to address the same original rank-two group identified by (6)–(8). The finite trace calculation gives no nonvanishing assertion across infinitely many study primes.
