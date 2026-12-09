# Two fixed even cusp symbols for the complete original Mellin numerators

**已证明的中间结论；两个原目标均未完成。**

Take the curve, differential and two marked functions of [the complete division-grid identity](https://github.com/Rogerhu12/math-research-public/commit/33ef88d116a8446106a6f967b8d94b737f9c7c08). Thus $K=\mathbb Q(i)$, $\mathcal O=\mathbb Z[i]$, $L=1+i$, $\lambda=L^3$, $\bar\lambda=-2L$ and $E:y^2=x^3-x=\mathbb C/\Omega\mathcal O$ has $dz=dx/(2y)$ and $T_0=\Omega L/2$. Let $p=\pi\bar\pi>5$ be a sufficiently large good split study prime, with $\pi$ primary and connected at the chosen embedding. Write $\chi_d(a)=(a/d)$, $\epsilon_d=(-1)^{(d-1)/2}$ and use these three actual rows

$$

 f_d(z)=2\sum_{b\bmod d\mathcal O}\chi_d(N(1+\bar\lambda b))\,
 w\left(z+\frac{\Omega(1+\bar\lambda b)}{d\bar\lambda}\right),\qquad
 w=y/x,\qquad d=1,137,219.

$$

Here $\chi_1=1$. Fix the same Igusa isomorphism $\theta:\widehat{\mathbb G}_m\to\widehat E$ and compatible complex and $p$-adic realizations of the marked points. For a unit $b_0$ with $v_p(b_0^{p-1}-1)=1$ put $\ell(x)=\log(x^{p-1})/\log(b_0^{p-1})$. Let $\mathscr F_d(T)$ denote the complete unit transform of the measure with Amice transform $f_d(\theta(X))$, with weight $(1+T)^{\ell(x)}$. Its quadratic coefficient for the two original rows is $M_{2,d}$.

## A common integral denominator

At $d=1$ the finite identity reads

$$

 \Phi_{1,n}=[2L]\bar\pi^{-n}\sum_{a\in(\mathbb Z/p^n)^\times}f_1(aS_n)[a]
 \quad\text{in }\mathcal O_p[(\mathbb Z/p^n)^\times/\mu_{p-1}],

$$

with exactly the generator $S_n$ and the inverse-Weil-pairing orientation in (1) of the division-grid identity. Indeed the proof of (2)--(7) there works for $d=1$: the odd Fourier sum is the singleton $1$ and the four dyadic residues and their signs are unchanged. At $O$ the values to be compared in its (7) are now $-f_1(0)/(2L)$ and $i(1+i)f_1(0)/4$, which agree. Formula (5) there gives $\bar\pi^{-1}f_1(0)$ for the mass on $p\mathbb Z_p$, so

$$

 \mathscr F_1(0)=(1-\bar\pi^{-1})f_1(0).

$$

For $P_0=\Omega/\bar\lambda$ one has $2P_0=T_0$, $x(P_0)=\pm i$ and $w(P_0)^2=x(P_0)-1/x(P_0)=\pm2i$. Thus $f_1(0)=2w(P_0)$ is a unit. The root $\bar\pi$ cannot reduce to $1$ or $-1$: it reduces to $a_p(E)$, which is even by the rational $2$-torsion, and $|a_p|\le2\sqrt p<p-1$. This proves that $\mathscr F_1$ is a unit in the integral Iwasawa algebra. Its value at every finite wild character is nonzero.

Use the positive complex square root with the chosen comparison embeddings. For the two original rows set

$$

 R_d(T)=\frac{\mathscr F_d(T)}{\sqrt d\,\mathscr F_1(T)}.                    \tag{1}

$$

Formula (9) of the division-grid identity gives the arithmetic Frobenius factor $\chi_d(p)(1+T)^{-\ell(\bar\pi)}$ on the whole numerator and $(1+T)^{-\ell(\bar\pi)}$ on $\mathscr F_1$ by the same reindexing. Frobenius acts on $\sqrt d$ by $\chi_d(p)$ since $p\equiv1\bmod4$. Thus $R_d\in T^2\mathbb Z_p[[T]]$ and

$$

 [T^2]R_d=M_{2,d}/(\sqrt d\,\mathscr F_1(0)).                               \tag{2}

$$

Both nonvanishing over $\mathbb Q_p$ and the valuation of the original coefficient are preserved.

## A one-sided cuspidal family with the true dyadic factors

Fix a wild character $\nu$ of exact conductor $p^n$, trivial on $\mu_{p-1}$. Write $S_n=\Omega u/\bar\pi^n$ with $u$ prime to $\bar\pi$. Let $\nu_{\bar\pi}$ be the ideal character evaluating $\nu$ on the residue of a generator at $\bar\pi^n$, using the identification with $\mathbb Z/p^n$ fixing rational integers. The Gaussian units are killed by $\nu$. Write $\psi$ for the Hecke character sending an ideal prime to $2$ to its unique primary generator. The theta series

$$

 g_\nu=\mathrm{AI}_{K/\mathbb Q}(\bar\psi\,\nu_{\bar\pi})

$$

is a weight-two cusp eigenform: the inducing character and its conjugate have different infinity types. One may conjugate the character and its ideal variable simultaneously to use the holomorphic infinity-type convention. The dyadic conductor is that of $\bar\psi$, giving tame level $32$; only $\bar\pi$ among the two places above $p$ is ramified. Its $U_p$-eigenvalue is $\bar\pi\nu_{\bar\pi}(\pi)$, a unit. The tame nebentypus is trivial. At the empty character the ordinary refinement of the level-$32$ form $g_1$ is used.

For the lattice $\Omega\mathcal O$ let $E^*_1(z)$ be the periodic odd Eisenstein kernel of residue $1$, given by continuation to $s=1$ of $\sum_\gamma\overline{z+\gamma}|z+\gamma|^{-2s}$. Its antiholomorphic linear part cancels in the difference. The residues, oddness and $2T_0=0$ give $w(z)=E^*_1(z-T_0)-E^*_1(z)$. Put

$$

 C=d\bar\lambda\bar\pi^n,\qquad c=\bar\pi^n(1+\bar\lambda b)+d\bar\lambda a u .

$$

The unshifted arguments are $\Omega c/C$. Their lattice translates give all $c$ with $c\equiv1\bmod\bar\lambda$ and the prescribed components modulo $d$ and $\bar\pi^n$, independently by CRT. The original old weight is $\chi_d(p)^n\chi_d(Nc)$ and the angle is $\nu(d\bar\lambda u)^{-1}\nu_{\bar\pi}(c)$. The nonunits at the odd modulus have weight zero. Shifting the argument by $-T_0$ adds $2id\bar\pi^n$ to $c$, preserves both odd weights and exchanges the dyadic class with $-1\bmod\bar\lambda$. Negation takes that class back to the primary class; the kernel is odd and $\nu(-1)=1$. The difference with the original factor $2$ gives exactly $-4$. In the absolutely convergent range $\Re(s)>3/2$ the scaling is $(C/\Omega)|C/\Omega|^{2s-2}$. Summation over primary generators gives the ideal sum with numerator $\bar c$, and $\chi_d(Nc)=\chi_{\epsilon_d d}(Nc)$ by quadratic reciprocity, with the character on the right primitive of the indicated discriminant. Continuation to $s=1$ proves

$$

 \sum_{a\in(\mathbb Z/p^n)^\times}\nu(a)f_d(aS_n)
 =-4(C/\Omega)\chi_d(p)^n\nu(d\bar\lambda u)^{-1}
      L(g_\nu\otimes\chi_{\epsilon_d d},1).                                 \tag{3}

$$

At $d=1$ there is no twist. The local Euler factor at $2$ is $1$. At $\bar\pi$ the ramified inducing character has no factor, while the unramified factor at the opposite place is retained. The omission of the old nonunits gives precisely the ramified places at $d$. Multiplying by the original grid factor $\nu(2dL)(\chi_d(p)/\bar\pi)^n$ and dividing by the $d=1$ analogue yields

$$

 R_d(\nu)=\sqrt d\,\frac{L(g_\nu\otimes\chi_{\epsilon_d d},1)}{L(g_\nu,1)} . \tag{4}

$$

In particular the denominator here is nonzero for every primitive wild $\nu$ under consideration.

## The two fixed plus cycles and the full ordinary algebra

For a rational cusp $r$ write $I_r(g)=\int_{i\infty}^{r}2\pi_{\rm circ}i\,g(z)\,dz$. For positive fundamental $D$ use $C_D=\sum_{a\bmod D}\chi_D(a)\{\infty,a/D\}$. Quadratic induction gives $g_\nu\otimes\chi_{-4}=g_\nu$, so the twist by $\chi_{-219}$ in (4) can equivalently use the primitive even character $\chi_{876}=\chi_{-4}\chi_{-219}$. No even coefficients have to be restored since the coefficients of $g_\nu$ at even indices vanish. For even $\chi_D$ the finite Fourier identity for these marked rational cusps is

$$

 I(C_D,g)=\sum_{a\bmod D}\chi_D(a)I_{a/D}(g)=\sqrt D\,L(g\otimes\chi_D,1).

$$

Indeed the primitive of $2\pi_{\rm circ}i\,g$ has Fourier coefficients $a_j(g)/j$ and the primitive quadratic Gauss sum for $\exp(2\pi_{\rm circ} i a/D)$ is $+\sqrt D$. Take a positive imaginary part and then approach the cusp by Abel summation. In particular $I_0(g)=L(g,1)$. Consequently

$$

 R_{137}(\nu)=\frac{I(C_{137},g_\nu)}{I_0(g_\nu)},\qquad
 R_{219}(\nu)=\frac{I(C_{876},g_\nu)}{2I_0(g_\nu)}.                         \tag{5}

$$

All primitive wild evaluations determine a bounded series over $\mathbb Z_p$ uniquely by Weierstrass preparation. The factor $2$ in the second ratio comes from $\sqrt{876}=2\sqrt{219}$.

Consider the fixed rational endpoint paths in (5) on $X_n$ of level $\Gamma_0(32)\cap\Gamma_1(p^n)$. The two $C_D$ on every $X_n$ are absolute plus cycles. Indeed one can first classify cusps at full level $32p^n$ by primitive columns modulo $32p^n$ up to sign, then quotient by the image of this level group. The mod-$32$ and mod-$p^n$ groups act independently by CRT and surjectivity of reduction of $\mathrm{SL}_2(\mathbb Z)$. At $p$ the upper unipotents act transitively on columns with the given lower entry $D$, which is a unit. At $32$ the usual $\Gamma_0(32)$ cusp classification gives a single class for $D=137$ and two classes, detected by $a\bmod4$, for $D=876$ since $\gcd(D,32)=4$. In either class the quadratic weights sum to zero: at $876$ fix $a\bmod4$ and sum the independent nontrivial $\chi_{-219}$ modulo $219$. The boundary at $\infty$ also vanishes. Complex conjugation $z\mapsto-\bar z$ fixes the sums because both characters are even. The same paths are exactly compatible under the forgetful pushforwards. On the tame $X_0(32)$ each of these two classes is already integral-homologically zero: it pairs to zero with the unique holomorphic differential by the original central $L$-value; integration of the differential on integral homology is injective for a genus-one curve.

The rank of the relevant full local ordinary cuspidal Hecke algebra can be checked before identifying symbols. Fix trivial tame nebentypus and the tame-at-$p$ weight component whose empty specialization at weight two has trivial nebentypus. In the convention of Hida's (C2) this fixed character is $\omega^2$; translate the weight coordinate to put the empty weight-two character at $T=0$ and to act on wild characters by the same $\ell$ as above. Localize at the maximal ideal of the unit-root refinement of $g_1$, including the $U_p$ operator. Finite freeness and integral specialization at weight two apply by [Hida, Hecke fields of analytic families of modular forms, JAMS 24 (2011), Section 1, (C1)--(C2)](https://www.math.ucla.edu/~hida/jamsOffP.pdf), including the control theorem of [Hida, Invent. Math. 85 (1986), Theorem 1.2](https://doi.org/10.1007/BF01390329). In this weight and character, at level $32p$ the $p$-old space comes from the one-dimensional cusp space of level $32$ (the index is $48$, there are eight cusps and no elliptic points, so the genus is $1+48/12-8/2=1$) and only the $\bar\pi$ root is ordinary. Every $p$-new weight-two trivial-nebentypus eigenform at this level has $U_p$-eigenvalue $+1$ or $-1$ by the squarefree-at-$p$ newform relation. These are incongruent to $\bar\pi$ by the bound above. Thus the full localized ordinary classical algebra acts on only one characteristic-zero line. The integral algebra in this line is torsion-free and equals $\mathbb Z_p$ since the eigenvalues lie in $\mathbb Z_p$ and the algebra contains $1$. The finite free local summand over $\Lambda=\mathbb Z_p[[T]]$ has rank one by specialization; its unit is a module generator. This proves that the full localized cuspidal algebra equals $\Lambda$. The family in (3) lies on this block since wild characters have trivial reduction and its ordinary $U_p$ root reduces to the specified one.

Let $\mathbf c_D$ and $\mathbf c_0$ be the actual ordinary localized plus classes of the two compatible $C_D$ and the relative path $C_0=\{\infty,0\}$. Use the homology Hecke convention paired with the action on modular forms by integration. The tame diamond quotient from $\Gamma_1(32)$ has order prime to $p$. The two CM characters on $G_K$ are distinct mod $p$ since their inertia restrictions at the chosen $p$-place are $1,\omega$; complex conjugation exchanges them. This gives absolute irreducibility on $G_\mathbb Q$ and $p$-distinction. [Emerton--Pollack--Weston, Variation of Iwasawa invariants in Hida families, Sections 3.1, 3.3--3.4, (3.1), (3.5), Proposition 3.3.1](https://www.math.uchicago.edu/~emerton/pdffiles/iwasawa.pdf) identify the localized compact and relative modules, prove that the signed ordinary inverse limit is free of rank one over this full localized Hecke algebra, and use exactly the compatible map of rational endpoint paths to it in Section 3.4.

For all sufficiently large split $p$ the class $\mathbf c_0$ is an integral basis of this line. To verify primitivity at the empty specialization, take $t=97\equiv1\bmod32$. On the old cusp group $T_t$ acts by $t+1$ (all branches retain the old cusp label; the possible diagonal factors are $1\bmod32$). The fixed cycle $D_0=(T_t-t-1)C_0$ on $X_0(32)$ is absolute and plus. Its period is nonzero since $a_t(g_1)\ne t+1$ by Hasse and $L(g_1,1)\ne0$: the same primary kernel computation as (3), with no $p$-congruence and $d=1$, gives $f_1(0)=-4(\bar\lambda/\Omega)L(g_1,1)$. A fixed nonzero integral cycle is primitive over $\mathbb Z_p$ outside finitely many primes. On $X_0(32p)$ let $d_1:z\mapsto z$ and $d_2:z\mapsto pz$ be the two degeneracy maps. The integral test map

$$

 (T_t-t-1)(d_{1*}-\bar\pi^{-1}d_{2*})

$$

takes relative plus homology to old absolute plus homology. Its pullback of the old differential is $(a_t-t-1)(g_1(z)-\pi g_1(pz))\,dz$, in the chosen ordinary block. Hence the test kills the complementary summands: after scalar extension this follows by pairing with the sole differential of the old plus target and its ordinary-refinement pullback, and the integral target is torsion-free. On $C_0$ it gives $(1-\bar\pi^{-1})D_0$, which is primitive. The first-level passage to trivial diamonds agrees with pushforward, or differs from transfer by a prime-to-$p$ degree, including the factor at $p$ dividing $p-1$. Thus the empty specialization of $\mathbf c_0$ is primitive, and integral control and Nakayama prove the assertion in the full line.

With the diamond convention specified in (5) one now has integrally

$$

 \mathbf c_{137}=R_{137}\mathbf c_0,\qquad \mathbf c_{876}=2R_{219}\mathbf c_0 .
                                                                            \tag{6}

$$

Indeed both sides can be written in the based $\Lambda$-line; at each primitive wild character their equality is the period ratio (5). A convention using inverse diamonds applies the same involution to both sides. Thus simultaneous usual-primary failure would put the projections of both fixed closed paths in $T^4\Lambda\mathbf c_0$. The Hecke-algebra rank calculation does not express these cusp integrals by any finite polynomial in good Hecke traces.

## A fixed field for the complete quarter-weight specializations

Let $r=(p-1)/4$ or $3(p-1)/4$, $k=r+1>2$, $\varepsilon(a)=\omega(a)^r\in\mu_4\subset K$, and $T_r=\langle b_0\rangle^r-1$, where $\langle b_0\rangle=b_0/\omega(b_0)$. Let $\zeta$ be a primitive $p$th root of unity, write $U=\theta(\zeta-1)=\Omega u/\pi$ with $u$ prime to $\pi$, and put

$$

 S_{d,r}=\sum_{a\in(\mathbb Z/p)^\times}\varepsilon(a)D_z^r f_d(aU),
 \qquad \tau(\varepsilon)=\sum_{a\ne0}\varepsilon(a)\zeta^a .

$$

If $\theta^*dz=\lambda_I\,dX/(1+X)$, differentiation of the Amice transform and finite character orthogonality give

$$

 \mathscr F_d(T_r)=\lambda_I^r S_{d,r}/\tau(\varepsilon),\qquad
 R_d(T_r)=S_{d,r}/(\sqrt d\,S_{1,r})\in K.                                 \tag{7}

$$

Indeed applying $((1+X)d/dX)^r$ multiplies the integration kernel at $x$ by $x^r$. Summing its evaluation at $\zeta^a-1$ with weight $\varepsilon(a)$ gives $\varepsilon(x)^{-1}\tau(\varepsilon)$ at units and zero otherwise. The resulting weight is exactly $\langle x\rangle^r=(1+T_r)^{\ell(x)}$. These torsion arguments are all inside the disk of convergence. An element of $G_K$ multiplies $U$ by a scalar $h$ modulo $\pi$, fixes $\mu_4$ and the differential, and fixes $f_d/\sqrt d$ by the marked old character calculation of the division-grid identity. Hence the three algebraic numbers $S_{d,r}/\sqrt d$ transform by the same character $\varepsilon(h)^{-1}$ of order dividing four. The common denominator is nonzero by the integral unit already proved. Their indicated ratios therefore belong to $K$ itself.

For the true complex size let $\xi_r$ evaluate $\varepsilon$ on the residue at $\pi$ of the **primary** generator of an ideal prime to $2\pi$; this defines an ideal character even when $\varepsilon$ is nontrivial on Gaussian units. In the following ideal $L$-series omit $2$ and the single prime $\pi$ throughout; the opposite place $\bar\pi$ is included. Then

$$

 R_d(T_r)=d^{k-1/2}\chi_d(p)\varepsilon(d)^{-1}
 \frac{L^{(2,\pi)}(\bar\psi^k\xi_r(\chi_{\epsilon_d d}\circ N),k)}
      {L^{(2,\pi)}(\bar\psi^k\xi_r,k)} .                                   \tag{8}

$$

Differentiate the reduced-kernel difference in (3) now using the connected point $U$. Each unshifted term is $(-1)^r r!(d\bar\lambda\pi/\Omega)^k/c^k$, with $c=\pi(1+\bar\lambda b)+d\bar\lambda au$. The shifted dyadic class is the negative of the unshifted class; $\varepsilon(-1)(-1)^k=-1$. Thus the common factor is $-4(-1)^r r!$, the old weight supplies $\chi_d(p)$, and the angle supplies $\varepsilon(d\bar\lambda u)^{-1}$. Divide by the $d=1$ row to obtain (8), with all the old multiplicities retained. Since $k>2$, both Euler products converge absolutely and are nonzero. Each evaluated local inverse-root parameter has absolute value at most $(N\mathfrak l)^{-k/2}$ and the smallest odd Gaussian prime norm is $5$. Bounding the logarithmic tail with the convergent ideal series at one fixed $k>2$ shows that the Euler-product ratio is $1+O(5^{-k/2})$ as $k\to\infty$, uniformly in these primes and characters.

The values (7) are consequently nonzero and belong to one fixed number field. Their archimedean approximation in (8) concerns a ratio with varying denominator $S_{1,r}$. Before division the lattice sums have scale $r!|d\bar\lambda\pi/\Omega|^k$, and the $r$th derivatives have pole order $r+1$ at the old simple poles. The fixed field and this complex estimate alone do not bound the $p$-adic valuation of the ratio by $3$. Since $v_p(T_r)=1$, a fourth-order zero at the origin is compatible with (7) by giving $v_p(R_d(T_r))\ge4$. Nonvanishing of the actual quadratic coefficient of at least one of the two path classes in (6) for infinitely many study primes remains to be proved.
