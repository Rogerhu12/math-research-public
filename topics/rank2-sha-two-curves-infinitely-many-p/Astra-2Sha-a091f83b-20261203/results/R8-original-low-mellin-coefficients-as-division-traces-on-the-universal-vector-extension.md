# The original low Mellin coefficients as division traces on the universal vector extension

**Status: proved.** The theorem concerns the stated exact traces and convergence estimates; the infinite-prime nonvanishing goal is open.

Use the single complete norm-compatible unit $R_*$ from [the minimum-order theorem](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). Let $f=(d\log R_*)/dz$ on $E_1=\mathbf C/\beta\mathbf Z[i]$, $dz=dx/(2y)$, and let $M_f(U)=\mu_f(1_{\mathcal O^\times}\exp(NU\log\langle x\rangle))$, $N=p^2-1$, be its actual primitive Mellin function in this invariant frame. The fixed frame and the primitive dual generator affect the normalization; its order is the minimum in the cited result. This note gives traces on a fixed algebraic surface whose limits recover the second coefficient and, after it vanishes, the third. It does not prove nonvanishing of either limit.

## The algebraic functions underlying both finite packets

Use $M,r_T,R^\vee,H_c$ from the [fixed dual function formula](R7-fixed-dual-functions-for-every-original-additive-division-packet.md). Thus $M$ annihilates the marked support and $m=p^n,\ c=m\bmod M$. At a nontrivial additive frequency the packet of $f$ is
$
 \alpha_a=m^{-1}H_c(P),\qquad P=\beta [M^{-1}]_m\ell/m\in E[m].
 \tag{1}
$
Here $a$ is the Schneider–Teitelbaum additive label, $\ell$ the corresponding Gaussian frequency, and unit labels run over all primitive $P$ exactly once. Write $\beta_a$ for the identically normalized packet of $\partial f$, where $df=(\partial f)\,dz$. Set $S=\beta s/M$ and, for $s\ne0\bmod M$, define
$
 A_S(Z)=E_1^*(Z+S)-E_1^*(Z),\qquad
 J_c(Z)=\tfrac12\sum_{s\ne0}R^\vee(cs)
                  \{\wp_\Lambda(Z+S)-A_S(Z)^2\}.
$
Each $A_S$ and $J_c$ is rational on the fixed curve over a fixed number field by the completed zeta addition law and the algebraicity of $E_1^*(S)$. With $Z$ representing $P$, the exact second packet is
$
          \beta_a=J_c(Z)-iM H_c(Z) E_1^*(Z).                              \tag{2}
$

For the proof, the continuous nonzero Fourier coefficients of $\partial f$, interpreted as the distributional holomorphic derivative, are $(\pi/\beta^2)(\bar l/l)R^\vee(l)$. Indeed the Fourier multiplier of $\partial_z$ is $\pi i\bar l/\beta$, and the coefficients of $f$ in the previous formula were $R^\vee(l)/(i\beta l)$. Gaussian convolution of this derivative still tends to the ordinary derivative at each grid point, since it is smooth there and the grid avoids all poles. In grouping the frequencies $l=\ell+mj$ by $j\bmod M$ as in (1), the quotient $\bar l/l$ is unchanged by positive real scalings. On the unit square torus, for $u$ off the lattice one has
$
 \lim_{\delta\downarrow0}\sum_{h\in\mathbf Z[i]}
   \frac{\overline{h+u}}{h+u}e^{-\delta|h+u|^2}
   =\frac{\wp(u)-E_1^*(u)^2}{2\pi}.
$
In fact the $\bar\partial_u$-derivative of the heat sum consists of the heat sum of $1/(h+u)$ plus $\partial_u\sum_h e^{-\delta|h+u|^2}$. The latter tends smoothly to zero by Gaussian Poisson summation. The former tends to $E_1^*(u)$ with smooth error after retaining its common pole, as in the proof of (1). The derivative of the displayed right side is also $E_1^*(u)$; its apparent double pole cancels, and near $u=0$ its singular term is the bounded $\bar u/u$, which introduces no distribution supported at zero in this first derivative. The heat sum and the right side both change sign under $u\mapsto iu$ and have zero mean; inversion on nonzero Fourier modes of the smooth derivative error proves convergence. Rescale to $\Lambda=\beta\mathbf Z[i]$. The same class permutation as in (1) now gives $\frac12\sum_sR^\vee(cs)\{\wp_\Lambda(Z+S)-E_1^*(Z+S)^2\}$. Insert $E_1^*(Z+S)=E_1^*(Z)+A_S(Z)$ and $\sum_s R^\vee(cs)=0$. This proves (2) with all constants.

On the universal vector extension $E^\natural$ use the zeta fiber coordinate $u$ over $E\setminus\{O\}$, and put
$
                      W_c=J_c/H_c-iM u .
$
This is a rational function over a fixed number field. Here the algebraic chart has addition correction $\tfrac12(\wp'(Z)-\wp'(S))/(\wp(Z)-\wp(S))$, the same rational expression as in zeta addition. Analytically the extension is the quotient of $\mathbf C^2$ by the periods $(\lambda,\eta(\lambda))$ of the first and second kind, with fiber coordinate $u=\zeta_\Lambda(Z)-v$ for $(Z,v)$ in its uniformization. This coordinate is unchanged by the period pairs and its addition correction is rational. In this description the nontrivial vector extension is the universal one: its extension class is nonzero since $\eta(\lambda)$ is not a complex scalar times $\lambda$ (the Legendre relation), and $H^1(E,\mathcal O_E)$ has dimension one. This is the usual zeta chart in the algebraic universal vector extension. [T. J. Fonseca–N. Matthes, *Towards algebraic iterated integrals for elliptic curves via the universal vectorial extension*, RIMS Kôkyûroku 2160 (2020), §4, pp. 120–121](https://arxiv.org/abs/2009.10433)

For a point $P$ of order $m$ represented by $Z$, its unique $m$-torsion lift $P^\natural$ has $v=\eta(mZ)/m$. Since the lattice is square, $\eta(\lambda)=\pi\bar\lambda/\beta^2$, hence $u(P^\natural)=E_1^*(Z)$. In particular the lift is an algebraic torsion point (multiplication by $m$ is invertible on the additive kernel). Equations (1)–(2) give
$
                 B_a:=\frac{\beta_a}{\alpha_a}=mW_c(P^\natural).           \tag{3}
$
Below the primitive masses $\alpha_a$ and the ratios $B_a$ are all nonzero for sufficiently large $p$. No global character having power-series coefficients over a number field is used.

## Quadrature with zero first centered moment

Fix such an inert prime. Normalize $v(p)=1$, let $\Omega$ be the derivative of the chosen primitive dual character, $c_0=v(\Omega)=p/(p^2-1)$, and set
$
        \epsilon_n=\nu_c/((p^2-1)p^{2(n-1)}),\qquad
        x_a^*=\Omega^{-1}B_a .
$
By (1) and the exact denominator calculation $v(\alpha_a)=-n+\epsilon_n$. For any Gaussian lift of the unit class $a$, the local moments satisfy
$
 b_{a,j}=\mu_f(1_a(x-a)^j),\quad
 v(b_{a,j})\ge n(j-1)-j c_0,\quad
 b_{a,1}=\Omega^{-1}\beta_a-a\alpha_a.                                   \tag{4}
$
For completeness, finite Fourier inversion and the homomorphism $\kappa_a$ of the formal group to the multiplicative group give the transform of the localized translated distribution as $D_a([p^n]T)$, where $D_a(Y)=p^{-2n}\operatorname{Tr}_{[p^n]}(\kappa_a^{-1}f)(Y)$. The monic Weierstrass equation for $[p^n]T=Y$ has derivative $p^n$ times a unit in its cover algebra because $[p^n]^*\omega=p^n\omega$. Lagrange interpolation identifies the trace with the top coefficient after multiplication by this derivative. Thus $p^nD_a$ has integral coefficients. Differentiating at the identity gives $b_{a,j}=p^{nj}\Omega^{-j}\partial^jD_a(0)$, hence the bound; differentiating the original finite inversion once gives the last equality of (4).

It follows that $v(x_a^*-a)\ge n-c_0-\epsilon_n>0$ after one fixed finite exclusion of primes, and $\mu_f(1_a(x-x_a^*))=0$ exactly. In particular $x_a^*$, hence $B_a$, is nonzero. Translating (4) gives for $j\ge2$
$
        v\big(\mu_f(1_a(x-x_a^*)^j)\big)
                 \ge n(j-1)-jc_0-(j-1)\epsilon_n.                         \tag{5}
$
The constant term in that translation uses the stronger equality $v(\alpha_a)=-n+\epsilon_n$. The other terms use (4).

For $k=Np^b$, $b\ge0$, Taylor-expand $x^k$ around $x_a^*$ on each ball. Degree one integrates to zero. Since $v\binom{k}{j}\ge b-v_p(j)$ and for sufficiently large $p$, $(j-2)(n-c_0-\epsilon_n)\ge v_p(j)$ for all $j\ge2$, (5) gives
$
 v\left(M_f(p^b)-\Omega^{-k}\sum_{a\ {\rm unit}}\alpha_a B_a^k\right)
                  \ge b+n-2c_0-\epsilon_n.                                \tag{6}
$
The finite sum is algebraic and fixed by the permutations induced on the whole finite character group by the Galois group of the fixed coefficient field of $f,\omega$. This follows directly from the two intrinsic finite packets and the fact that primitiveness is preserved; it also follows after enlarging the fixed field from (1)–(3). Since $kv(\Omega)=p^{b+1}$, the global algebraic number $p^{-p^{b+1}}\sum\alpha_a B_a^k$ has the same valuation as the approximation in (6). A zero of order four therefore implies valuation at least $\min(4b-O_p(1),b+n-2c_0-\epsilon_n)$ for these fixed-field numbers. Their heights need not be uniform as $k$ varies.

## Traces of logarithms on the fixed algebraic surface

Choose the branch $\log_p p=0$, put $\lambda_p=\log_p\Omega$, and, for $s=0,1,2,3$, set
$
 \mathcal T_{s,n}=\frac1{p^n}
   \sum_{\substack{P\in E[p^n]\\{\rm ord}(P)=p^n}}
     H_{p^n\bmod M}(P)\bigl(\log_p W_{p^n\bmod M}(P^\natural)\bigr)^s.
$
Then
$
 \lim_{n\to\infty}\mathcal T_{s,n}
     = \mu_f\!\left(1_{\mathcal O^\times}
                (\lambda_p+\log\langle x\rangle)^s\right),\qquad
 v\left(\mathcal T_{s,n}
     -\mu_f(1_{\mathcal O^\times}(\lambda_p+\log\langle x\rangle)^s)\right)
                  \ge n-O_{p,s}(1).                                       \tag{7}
$
Indeed (3) and $\log_p p=0$ show $\log_p W_c(P^\natural)=\lambda_p+\log_p x_a^*$. On each unit ball $\log_p x=\log\langle x\rangle$. Expand $(\lambda_p+\log_p x)^s$ at $x_a^*$ using $\log_p x=\log_p x_a^*+\log(1+(x-x_a^*)/x_a^*)$. For $n$ large all these centers satisfy $v(\log_p x_a^*)\ge1$; therefore the constants in the Taylor expansion are uniformly bounded at fixed $p,s$. The degree-$j$ coefficient for $j\ge2$ has valuation at least $-O_{p,s}(1)-s\log_p j$, by the ordinary logarithm series and the bound on each denominator. This expansion converges in the Banach space of functions analytic on the ball $a+p^n\mathcal O$: the centered variable there has supremum norm less than one. Thus it can be integrated term by term. Formula (5) proves the indicated estimate for the error after its constant term, since the linear term integrates to zero and the higher terms tend to zero with valuations at least $n-O_{p,s}(1)$. Summing balls preserves this lower bound. This proves (7).

The known vanishing of the constant and linear primitive moments now gives the actual coefficients
$
 \lim_n\mathcal T_{2,n}=N^{-2}M_f''(0),\qquad
 \lim_n\mathcal T_{3,n}
     =N^{-3}M_f'''(0)+3\lambda_p N^{-2}M_f''(0).                          \tag{8}
$
In particular both limits vanish if and only if both original second and third coefficients of this single minimum-order source vanish. The functions $H_c,W_c$ range over fixed finite lists, and one can restrict the limit to a residue subsequence $p^n\equiv c\bmod M$. The logarithm powers in the traces are supplied by the fixed unipotent connection built from $d\log W_c$ and its symmetric powers on the complement of its divisor in $E^\natural$. Equation (8) is a trace-limit formula on that surface. It does not imply that the connection has vanishing $p$-curvature, that an individual finite trace is nonzero, or that a zero limit is a pointwise algebraic identity on the surface.

Even though the ground field of the algebraic sum in (6) is fixed, each $B_a$ ranges over a growing torsion orbit and is raised to the exponent $Np^b$. For the logarithmic traces (7) the individual values are algebraic *before* taking logarithms, while (7) supplies only a lower valuation for the error of size $n-O_{p,s}(1)$. Showing that both limits cannot vanish for all sufficiently large inert primes remains the arithmetic step.

## One surface function for all inert primes and the first two exact transfer identities

In fact all functions in (7) can be fixed simultaneously for every $p,n$. The norm identity for the actual $R_*$ gives $r_{-pT}=r_T$ by its proved signed marking permutation, while parity gives $r_{-T}=-r_T$. Thus $r_{p^nT}=(-1)^nr_T$. Reindexing the finite divisor transform shows
$
 R^\vee(p^ns)=(-1)^nR^\vee(s),\qquad
 H_{p^n}=(-1)^nH_1,\quad J_{p^n}=(-1)^nJ_1,\quad W_{p^n}=W_1.
$
Write $H=H_1,\ W=W_1$. Then
$
     \mathcal T_{s,n}=(-p)^{-n}\sum_{P\ {\rm primitive}}
                            H(P)\log_p^s W(P^\natural).
 \tag{9}
$
In particular the same $H,W$ and the same algebraic surface serve for the whole inert-prime set. There are global rational identities at every such prime,
$
 \sum_{[p]Q=P}H(Q)=-pH(P),\qquad
 \sum_{[p]Q^\natural=P^\natural}H(Q)W(Q^\natural)
                               =-H(P)W(P^\natural).
 \tag{10}
$
In the second formula $P^\natural$ can be any generic point of the vector extension (the superscript here merely indicates its ambient group). Indeed both the $\alpha$- and $\beta$-packets add exactly under subdivision of unit balls. The finite compatible character generators and the multiplication inverse of $M$ commute with restriction from $p^{n+1}$ to $p^n$, so the corresponding primitive points $Q$ lie over $P$ under $[p]$. Products $H_c W_c$ equal $\beta_a$, and the signs just established give (10) first on primitive torsion lifts. The first identity is rational on $E$ and holds on infinitely many points. For the second, translating $P^\natural$ in the additive fiber by $v$ translates each preimage fiber by $v/p$. Since $W$ is affine with the same fixed slope on every fiber, the two sides have equal fiber slopes by the first identity. Their difference descends to a rational function on $E$, where it vanishes on the same infinite torsion set. This proves the full rational identity.

To compute explicitly what (10) does to the *target traces*, put
$
 D_p(Q)=W(Q^\natural)-p^{-1}W([p]Q^\natural),\qquad
 V_p(P)=\sum_{[p]Q=P}H(Q)D_p(Q)^2 .
$
The affine fiber coordinate cancels from $D_p$, so $D_p,V_p$ are rational functions on $E$. Equations (10) imply $\sum_{[p]Q=P}H(Q)D_p(Q)=0$. At a level $n$ primitive $P$ and any primitive $Q$ above it, set $L_P=\log_p W(P^\natural)$ and $z_Q=pD_p(Q)/W(P^\natural)$. If $a'$ lifts the class $a\bmod p^n$, (3) says $z_Q=B_{a'}/B_a-1$; the center estimates give $v(z_Q)\ge n-c_0-\epsilon_n$. Also $L_P=\lambda_p+\log_p x_a^*$ stays uniformly bounded at fixed $p$. Since $\log p=0$, the child logarithm is $L_P+\log(1+z_Q)$. The constant part of its $s$th power produces precisely the parent trace and its term linear in $z_Q$ sums to zero by (10). For $s=2,3$ this gives
$
 \begin{split}
 \mathcal T_{s,n+1}-\mathcal T_{s,n}
 ={}&(-p)^{-n-1}\sum_{P\ {\rm primitive}}
        C_s(L_P)\,\frac{p^2 V_p(P)}{W(P^\natural)^2}
       +O_v(p^{\,2n-O_{p,s}(1)}),\\
 &C_2(L)=1-L,\qquad C_3(L)=3L-\tfrac32 L^2 .
 \end{split}
 \tag{11}
$
Indeed these are the coefficients of $z^2$ in $(L+\log(1+z))^s$. For large $n$ all terms of degree at least three have valuation at least $3n-O_{p,s}(1)$ before multiplication by $(-p)^{-n-1}$, by (1), the boundedness of $H(Q)$ on this torsion tube, and the logarithmic coefficient bound used in (7). This gives exactly the stated error. Formula (11) exhibits the new rational variance on the base elliptic curve after linear cancellation in the desired traces. It leaves a logarithm-dependent leading trace and provides no sign or nonzero bound for the infinite limit.
