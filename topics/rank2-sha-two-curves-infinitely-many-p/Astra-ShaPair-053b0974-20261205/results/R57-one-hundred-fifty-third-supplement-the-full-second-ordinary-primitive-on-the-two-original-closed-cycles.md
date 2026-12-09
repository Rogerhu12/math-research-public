# The second ordinary modular-symbol primitive on the two original closed cycles

**已证明的中间结论；两个原目标均未完成。**

Take a sufficiently large good split prime $p=\pi\bar\pi$ as in [the based ordinary line](https://github.com/Rogerhu12/math-research-public/commit/382b307b205769d80b34e5b1f016e1137a90057b) and [the first-digit reconstruction](https://github.com/Rogerhu12/math-research-public/commit/657c143a8df2009317c9e8ae4e9875dd85305af7). Fix the place at which $\pi$ is connected, put $\alpha=\bar\pi\in\mathbb Z_p^\times$, and choose $b_0=1+p$. Write $L_0=\log_p(1+p)$, $\ell(x)=\log_p(x)/L_0$ for $x\in\mathbb Z_p^\times$ with the logarithm killing Teichmüller units, and $s_\alpha=\ell(\alpha)$. The paths are $D_*=\{\infty,0\}$ and $C_D=\sum_{a\bmod D}\chi_D(a)\{\infty,a/D\}$ with $D=137,876$. Here $\chi_D$ is the primitive even quadratic character of discriminant $D$. Use the actual based $\Lambda$-valued symbol $c(D)$ of the cited ordinary line, where $\Lambda=\mathbb Z_p[[T]]$, $c(D_*)=1$ and its $U_p$ eigenvalue is $u=\alpha(1+T)^{s_\alpha}$. Both $C_D$ are closed already at every level $\Gamma_0(32)\cap\Gamma_1(p^n)$.

## The full measure and its second primitive

For every degree-zero rational cusp divisor $D$ put

$$

 g_{j,n}=\begin{pmatrix}1&j\\0&p^n\end{pmatrix},\qquad
 \Phi(D)(j+p^n\mathbb Z_p)=u^{-n}c(g_{j,n}D).                                      \tag{1}

$$

This defines a bounded measure with coefficients in the compact ring $\Lambda$. Changing $j$ by $p^n$ produces an integral horizontal translation, which acts trivially at every level. Compatibility under refinement follows from $g_{i,1}g_{j,n}=g_{j+ip^n,n}$ and $U_pc=uc$. Its total mass is $c(D)$. For $\gamma=(a,b;c',d')\in G=\Gamma_0(32p)$ put $r_\gamma(x)=(ax-b)/(d'-c'x)$. For continuous scalar tests one has

$$

 \Phi(\gamma D)(f)=\Phi(D)\big((1+T)^{\ell(d'-c'x)} f(r_\gamma x)\big).             \tag{2}

$$

To verify the level issue in (2), work first modulo any finite quotient $(p^h,T^b)$ of $\Lambda$. The bracket factors through a finite wild diamond quotient. Indeed some $(1+T)^{p^e}-1$ vanishes in this ring, by the binomial expansion. At levels $n$ sufficiently large, $j=(b+id')/(a+ic')\bmod p^n$ permutes the residue classes and

$$

 g_{i,n}\gamma=
 \begin{pmatrix}
 a+ic'&(b+id'-(a+ic')j)/p^n\\p^nc'&d'-c'j
 \end{pmatrix}g_{j,n}.

$$

The left factor belongs to $\Gamma_0(32)\cap\Gamma_0(p^{n+1})$ and acts on the path at the requisite finite diamond level by $[d'-c'j]$, by the same nebentypus convention as the based homology class. One may first take all wild characters at that level in characteristic zero, and then reduce their integral group ring. The remainder in the $\Gamma_1$ level acts trivially. Locally constant tests in (1), followed by continuity, prove (2). No determinant-$p$ matrix is inverted to act on the measure.

Substitute $T=\exp(z)-1$ and take coefficients only through $z^2$. This substitution is integral through the indicated degree for $p>2$. Write $\Phi_b=[z^b]\Phi$ and $H_b(D)=\Phi_b(D)(1)$. These are bounded measures and scalars respectively. Concretely

$$

 \Phi_b(D)(j+p^n\mathbb Z_p)
 =\alpha^{-n}\sum_{i=0}^b\frac{(-ns_\alpha)^i}{i!}\,H_{b-i}(g_{j,n}D).
                                                                                     \tag{3}

$$

For the unscaled $p$-adic logarithm one uses $z=L_0t$ instead. In particular the quadratic $t$-coefficient has the additional factor $L_0^2$.

Here is a cochain description that distinguishes the obstruction from its primitive. Let $M$ be the bounded $\mathbb Q_p$-valued measures on $\mathbb Z_p$. Let $\rho_0(\gamma)$ be pushforward by $r_\gamma$ and denote multiplication of a measure by a continuous bounded function by $M_f$. The representation furnished by (2) modulo $z^3$ is

$$

 \rho_z(\gamma)=(1+zA_\gamma+z^2B_\gamma)\rho_0(\gamma),\qquad
 A_\gamma=M_{-\ell(a+c'x)},\quad B_\gamma=\tfrac12 A_\gamma^2 .                    \tag{4}

$$

Indeed $(d'-c'r_\gamma^{-1}x)(a+c'x)=1$. Use the conjugation action of $\rho_0$ on the endomorphisms of $M$. Composition of the actual fractional linear maps gives $A_{\gamma\delta}=A_\gamma+\gamma A_\delta$. Their multiplication operators commute. Thus, for inhomogeneous group cochains,

$$

 dA=0,\qquad dB=-A\smile A,\qquad
 (A\smile A)(\gamma,\delta)=A_\gamma(\gamma A_\delta).

$$

Let $N=\operatorname{Hom}(\operatorname{Div}^0(\mathbb P^1(\mathbb Q)),M)$ with $(\gamma F)(D)=\rho_0(\gamma)F(\gamma^{-1}D)$. Evaluation of (4) on the genuine lifted symbol gives the identities of $N$-valued cochains

$$

 d\Phi_0=0,\qquad d\Phi_1=-A\smile\Phi_0,\qquad
 d\Phi_2=-A\smile\Phi_1-B\smile\Phi_0,                                            \tag{5}

$$

where $dF(\gamma)=\gamma F-F$ and $(A\smile F)(\gamma)=A_\gamma(\gamma F)$. In particular the last right side has trivial cohomology class. It is the ordinary, based choice of its primitive whose value we use. Its two mass evaluations are exactly

$$

 H_2(C_{137})=\frac{M_{2,137}}{\sqrt{137}\,\mathscr F_1(0)},\qquad
 H_2(C_{876})=\frac{2M_{2,219}}{\sqrt{219}\,\mathscr F_1(0)}
 \quad\text{in }\mathbb Q_p .                                                        \tag{6}

$$

This follows from the based-line identities and $H_2(D)=[T^2]c(D)+[T]c(D)/2$. The lower masses on both paths vanish. Multiplying a lift within this ordinary rank-one line by a series with constant coefficient $1$ leaves (6) unchanged. The vanishing cohomology class in (5) affords no independent nonvanishing of its evaluated primitive.

## An integral reconstruction at every precision

For every $h\ge1$, keep the $48(p+1)$ Manin representatives, the plus involution and the same scalar Hecke matrix as in the first-digit reconstruction, now over $\mathbb Z/p^h$ with the actual unit $\alpha\bmod p^h$. For $\gamma\in G$ set $l_\gamma(x)=\ell(d'-c'x)$. It is $1$-Lipschitz on $\mathbb Z_p$: the argument of the logarithm changes by a relative multiple of $p^{h+1}$ when $x$ changes by a multiple of $p^h$, and $v_p(L_0)=1$. The same holds for $l_\gamma^2/2$. The exact defects $\Delta_b(\gamma,D)=H_b(\gamma D)-H_b(D)$ are

$$

 \Delta_0=0,\qquad
 \Delta_1=\Phi_0(D)(l_\gamma),\qquad
 \Delta_2=\Phi_1(D)(l_\gamma)+\tfrac12\Phi_0(D)(l_\gamma^2).                        \tag{7}

$$

Each integral on the right reduces modulo $p^h$ to the true sum over cells $j\bmod p^h$ with the masses (3). The Hecke and base rows at step $b$ are

$$

 \sum_{i=0}^{p-1} H_b(g_{i,1}D)-\alpha H_b(D)
 =\alpha\sum_{i=1}^{b}\frac{s_\alpha^i}{i!}H_{b-i}(D),\qquad
 H_b(D_*)=\mathbf1_{b=0}.

$$

For the reversal, triangle and plus rows perform the marked continued-fraction reductions of the first-digit reconstruction with the defect at this step. In (3) the terms on the right needed in (7) involve only previously solved steps. Values on arbitrary moved paths at such a lower step are obtained by the same edge decomposition, with the already available still-lower defects. This terminates at the fixed old weight-two plus symbol $\sigma$. In particular

$$

 H_0(D)=\frac{\sigma(D)-\alpha^{-1}\sigma(d_pD)}
 {(1-\alpha^{-1})\sigma(D_*)},\qquad d_p:z\longmapsto pz.

$$

These formulas lift the finite first-digit system. When $h=1$, (7) uses moments only through the old six coordinates after the stated change to additive weight. For $h>1$ it uses the indicated finer cells. The number of columns of the scalar system is unchanged, even though the work to evaluate its right side grows. Modulo $p$ an ordinary scalar plus symbol with zero base value is zero, as proved in the first-digit reconstruction. Hence a maximal column minor is a $p$-adic unit, so uniqueness at each precision incurs no extra $p$-denominator. Existence is supplied by the full measure (1).

For clarity, at the first step all finite weighted logarithms can be multiplied before taking the logarithm. Clear a fixed common denominator of the old symbol $\sigma$ (there are finitely many tame Manin edges). For each $\gamma,D$ define

$$

 R_n(\gamma,D)=\prod_{0\le j<p^n}(d'-c'j)^{\sigma(g_{j,n}D)}\in\mathbb Q^\times,
 \qquad R_0=d'^{\,\sigma(D)} .

$$

All factors are $p$-units. Then

$$

 \Delta_1(\gamma,D)\equiv
 \frac{\alpha^{-n}\{\ell(R_n)-p\alpha^{-1}\ell(R_{n-1})\}}
 {(1-\alpha^{-1})\sigma(D_*)}\pmod{p^n}.                                           \tag{8}

$$

We omit the fixed primes dividing the cleared $\sigma(D_*)$. For the second term in the refinement of $H_0$, $d_p g_{j,n}D$ gives the same old symbol for all $j=j'+vp^{n-1}$, $0\le v<p$, since these differ by integral horizontal translations on the left. Write $u'=c'p^{n-1}/(d'-c'j')\in p^n\mathbb Z_p$. The total difference between the $p$ logarithms at those arguments and $p$ times the one at $j'$ is $\sum_v\log(1-u'v)/L_0\in p^n\mathbb Z_p$. The linear term gains a factor $p$ from $\sum_v v$ and all higher terms have valuation at least $n+1$ before division by $L_0$. This proves (8). No fixed set of prime divisors for these rational products is used. At step two the separate term $\Phi_0(l_\gamma^2)/2$ and the genuine $\Phi_1(l_\gamma)$ remain in (7).

## The one-prime characteristic series with its matched periods

Let $E_d:y^2=x^3-d^2 x$, $d=1,137,219$, with the differential $dx/(2y)$, and keep the periods of the original marked functions $f_d$ on $E_1$. We use the formal isomorphism $\theta$ of the based-line result with $\theta^*dz=\lambda_I\,dX/(1+X)$, and $\Omega\mathbb Z[i]$ as the complex period lattice of $E_1$. For $E_d$ use the actual isomorphism $(x,y)\mapsto(dx,d^{3/2}y)$ from $E_1$, with the same chosen square root in the complex and $p$-adic embeddings. Thus $\Omega_{\infty,d}=\Omega/\sqrt d$ and $\Omega_{p,d}=\lambda_I/\sqrt d$. The latter is the linear coefficient of the transported formal parameter $-x/y$ and is a unit over the completed unramified integers. Write $\bar\lambda=-2(1+i)$ for the fixed dyadic element; it is distinct from the formal period $\lambda_I$.

Define $H_{p,d}(X)$ by the exact convention of [Coates--Liang--Sujatha, Proposition 2.4, equation (28), and Theorem 2.5](https://arxiv.org/pdf/0901.3832). If $\psi_d$ is the Hecke character of $E_d$ with $\psi_d((\pi))=\chi_d(p)\pi$, this says, for $k\ge1$, $k\equiv1\bmod(p-1)$,

$$

 H_{p,d}((1+p)^k-1)=
 \left(\frac{\Omega_{p,d}}{\Omega_{\infty,d}}\right)^k
 (k-1)!\, L(\bar\psi_d^{\,k},k)
 \left(1-\frac{\psi_d((\pi))^k}{p}\right).

$$

The complex $L$-value in this expression, divided by its complex period, is taken in its algebraic realization before applying the chosen $p$-adic embedding. The conductor is primitive in this progression, including the dyadic place. In this normalization there is exactly the displayed Euler correction.

The [original first-division formula](https://api.github.com/repos/Rogerhu12/math-research-public/git/blobs/5d6dee71ae6b10db023076615340280e5d6102c5) gives
$D_z^{k-1}f_d(0)=-4(d\bar\lambda/\Omega)^k(k-1)!\,L(\bar\psi_d^{\,k},k)$ here. For $d=1$ the same formula follows from the primary dyadic sum in the based-line result. To compute the restriction of its measure to units, use the unweighted sum over the full kernel of $[\pi]$. The identity
$\sum_{W\in E[\pi]}w(z+W)=\pi w(\pi z)$ follows by residues at the preimages of $O,T_0$ (the primary $\pi$ fixes $T_0$), and by oddness. Reindexing the complete old residue system by multiplication by $\pi$ preserves the dyadic primary class and contributes the factor $\chi_d(p)$. Hence

$$

 \sum_{W\in E[\pi]} f_d(z+W)=\pi\chi_d(p)f_d(\pi z).

$$

The average over the $p$ translates of the Amice series at $\mu_p$ restricts its input measure to $p\mathbb Z_p$. Its $(k-1)$st multiplicative derivative at the identity is $\lambda_I^{k-1}$ times the corresponding elliptic derivative. For these $k$, the factor remaining on restriction to units is precisely $1-\chi_d(p)\pi^k/p$. It follows that the following identity of entire Iwasawa series holds, for the given normalization and marked square roots:

$$

 \mathscr F_d(T)=
 -\frac{4d\bar\lambda}{\lambda_I}
 (1+T)^{\ell(d\bar\lambda)}
 H_{p,d}\big((1+p)(1+T)-1\big).                                                    \tag{9}

$$

Indeed it holds at $1+T=(1+p)^{k-1}$ for all the above $k$. The Teichmüller part of $d\bar\lambda$ is killed by $k-1$, and $(\Omega_{p,d}/\Omega_{\infty,d})^k=(\lambda_I/\Omega)^k$ in period notation. These arithmetic points include a sequence of distinct points tending to $T=0$, which proves (9); all factors on its two sides are bounded.

Set $U(T)=(1+p)(1+T)-1$, and $e_{137}=1,e_{876}=2$. The numerator-to-reference comparison is therefore

$$

 \frac{c(C_D)}{e_D}
 =\sqrt d\,(1+T)^{\ell(d)}
       \frac{H_{p,d}(U(T))}{H_{p,1}(U(T))},\qquad
 (D,d)=(137,137),(876,219).                                                        \tag{10}

$$

Here $H_{p,1}(p)=-\lambda_I\mathscr F_1(0)/(4\bar\lambda)$ is a unit. Since the two numerator series vanish to order at least two at $T=0$, one may equivalently read

$$

 H_2(C_D)=
 \frac{e_D\sqrt d\,(1+p)^2}{2H_{p,1}(p)}
          H_{p,d}''(p).                                                             \tag{11}

$$

The primes in $H_{p,d}''$ denote formal derivatives in its own argument $X$. Formula (11) compares the actual primitive (5) with the one-prime analytic normalization. The one-variable main conjecture, in the convention of Theorem 2.5 just cited, equates the ideal of $H_{p,d}(U(T))$ with the characteristic ideal of the dual $\pi$-Selmer module over the unique $\mathbb Z_p$-extension of $K$ unramified outside $(\pi)$, after extension to the unramified coefficient ring. Its statement does not choose an absolute generator for that Selmer determinant.

The cyclotomic higher-rank Rubin formula of [Burns--Kurihara--Sano, Theorem 1.9(i), Theorem 6.2](https://doi.org/10.2969/jmsj/90699069) concerns the cyclotomic derivative of Kato's element. Replacing the one-prime deformation in (9) by the cyclotomic one would change its character on ideals. In [Castella, Section 1.3, Theorems B and C and Remark 1.3.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf), the explicit rank-two basis consisting of a generalized Kato class and a derived elliptic unit assumes finiteness of the usual primary group and exact orders on the two Katz branches. The existence of two independent rational points ensures nonzero localization of the usual Selmer group, but does not by itself verify the Selmer dimension in the rank-two converse. Neither comparison supplies the nonvanishing of (11) for infinitely many $p$.


## Verification and scope

The first-digit Manin system and its unit column minor are R57.150; the based ordinary line and the exact two closed cusp-cycle ratios are R57.148. Root read this proof in full and checked the cochain signs against the actual fractional-linear action, the factor $L_0^2$ for unscaled weight, and the unique Euler factor and shifted argument in Coates–Liang–Sujatha, Proposition 2.4(28) and Theorem 2.5, pp.6–7. The every-precision system is a proof of exact reconstruction; no new finite numerical sample is needed to establish it. The group-cohomology obstruction is already exact because the full ordinary family exists. The problem remains the nonvanishing of its actual ordinary, based primitive on at least one of these two fixed cycles for infinitely many distinct study primes.
