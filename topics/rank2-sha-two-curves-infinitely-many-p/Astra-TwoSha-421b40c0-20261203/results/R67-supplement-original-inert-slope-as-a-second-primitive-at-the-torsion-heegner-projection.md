# R67 supplement. The original inert slope is a second primitive at the torsion Heegner projection

Use the fixed maps, finite markings, $c_e,u$ of [R67](R67-original-central-ratios-from-two-adjacent-elliptic-periods.md), the original $F_\theta,F_b,c_\theta$ of [R23](R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md) and the integral marked first fiber of [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md). Take a sufficiently large original inert prime $p$, $M=p+1$, and one simultaneous embedding of all the marks and coefficient fields into $\mathbf C_p$. Always use the first nodes in the **target** chart. If it is a Frobenius-conjugate chart, transport all the maps, constants, endomorphisms, and markings together. The nonzero original reference value is $a_0=F_b(0)$. Write $J_s$ for R67's elliptic primitive based at the target square. Its true node average is denoted by $J_{*,s}$. There is an analytic second primitive $K_\ell$ on the first radial disk, defined in (3) below, with $K_{*,\ell}=K_\ell(x_*)$. Then
$$
 J_{*,1}\ne0,\qquad J_{*,\ell}=0,\qquad
 \boxed{\quad
 \left(\frac{M c_\theta}{a_0}\,I_{*,F_\theta}\right)^2
              =c_e^2\left(\frac{K_{*,\ell}}{J_{*,1}}\right)^2 .
 \quad}                                                          \tag{1}
$$
In particular the numerator is taken at the actual torsion Heegner projection, and the reference is nonzero at every sufficiently large inert prime. No finiteness of a usual Tate–Shafarevich group is assumed here.

## 1. Separating the two coefficient embeddings at the same point

Recall R67's finite vector $f_s=f_{s,1}+i f_{s,2}$ in $\pi_{A_s,\mathbf Q}\otimes_{\mathbf Q}I$. The absolute heights imply that for $s=\ell$ both rational components of $f_s(O)$ are torsion in the rationalized group and for $s=1$ at least one is nontorsion. We now determine which linear combination of their **scalar elliptic logarithms** survives. Define $f_s^\dagger=f_{s,1}-i f_{s,2}$ by conjugating only the external coefficients in the rational representation. Apply it to the same square with the same holomorphic differential $\omega_s$ and the same positive archimedean raises. This is not antiholomorphic conjugation of a function of $\tau$. On the finite compact unit tori its character is now $\xi_{s,0}$, the inverse of that for $f_s$. For each $m>0$ divisible by four put $\xi^\dagger_{s,m}=\rho^{2m}\xi_{s,0}^{-1}$. This has trivial central restriction, the **same** required positive angular infinity character as before and, on units at every finite place, exactly the inverse of the character of this $f_s^\dagger$.

Base change of the same $\pi_s$ against $\xi^\dagger_{s,m}$ has factors
$$
             \rho^{2m+1}\chi_5,\qquad \rho^{2m-1}\chi_s .
$$
The first has sign $-1$ for every such $m$ by R67 §1. The primitive Rankin central value is zero. General Hermitian Waldspurger therefore gives zero for the period of the **specified** $m-1$ raise of $f_s^\dagger$. Indeed the formula on split $\mathrm{GL}_2$ for a vector paired with its complex-conjugate dual is its absolute period square times a fixed normalization; it equals the central $L$-value times the product of local integrals, finite for these tempered forms and unitary characters. Alternatively, wherever a local functional does not exist the global toric integral is already zero by equivariance. In the remaining case use the pure-tensor identity of Cai–Shu–Tian (2-3). These alternatives require no test-vector nonvanishing for $f_s^\dagger$. As in R67, the finite-unit eigenproperty cancels every ray-unit weight, so the vanishing of this whole period gives zero for the raised value at the actual square. This use of class number one takes place **after** the finite-unit projection. The period-frame Taylor formula in R67 §3 gives $[X^m]J_s^\dagger=0$ for every $4\mid m>0$. Also $J_s^\dagger(0)=0$ by its normalization.

The true integral angular maps of R24 act in the formal period chart by $X\mapsto\zeta X$ for $\zeta\in\mu_M$. Construct them at the enlarged prime-to-$p$ marking, using Gaussian multipliers congruent to one on the entire marking as in R58. Their action permutes the $M$ actual first nodes and is transitive there, by the R24 first-node coordinate $Z(t_C)=d_0s_C$. The group contains $\mu_4$. The $\mu_4$-average of $J_s^\dagger$ vanishes as a germ by its just-computed coefficients. Each elliptic primitive itself is analytic on the open target residue disk: the difference of the two elliptic images lies in the formal group, or equivalently integrate the regular differential termwise on strict subdisks. All four angular substitutions are integral on this disk. Hence the zero germ has zero average at the actual first-node points without substituting a value into the period coordinate $X$ at one of its poles. In particular $J^\dagger_{*,s}=0$.

There is an independent exact formula for the mean of either elliptic primitive. For a rational component map $f$ in R67, clear denominators and fix the cusp normalization modulo torsion. Its differential has $T_p$ eigenvalue zero, since $p$ is inert in the inducing field $I$ and the finite vector is spherical at $p$. Thus the sum of $f$ on the full set of outgoing cyclic order-$p$ quotients, as a map of the source component, has zero differential in characteristic zero and is constant. At a cusp all its target terms are cusps, so its value is torsion. This proves that the full outgoing sum on **any** source component maps to zero under the elliptic logarithm. In particular use the source, including its full prime-to-$p$ marking, whose outgoing quotients lie at R27's first targets; this is the opposite Frobenius source when the target chart requires it. Subtract the constant value at the center of the *target* from all $M$ terms. The result, in the normalized elliptic frame, is
$$
 J_{*,s}=-\log(f_{s,1}(O))-i\log(f_{s,2}(O)),\qquad
 J^\dagger_{*,s}=-\log(f_{s,1}(O))+i\log(f_{s,2}(O)).             \tag{2}
$$
These are coefficient-linear equalities and the maps factor through the original congruence components. The sigma transport convention in the statement conjugates $i$ too. The logarithms are those of $A_s$ with $\omega_s$. They extend to points over each finite extension by division after multiplication into the formal group; the kernel on such points is torsion, since the logarithm is injective on a sufficiently small open subgroup. For $s=1$ the first and second expressions in (2) cannot both vanish: addition and subtraction would force both rational point components to be torsion, contrary to the Gross–Zagier calculation. Since the second is zero, the first is nonzero. For $s=\ell$ torsion of both components gives zero directly. With actual CM endomorphisms (and integer denominators cleared), (2) also says $f_{s,1}(O)-[i]f_{s,2}(O)$ is torsion, while $f_{1,1}(O)+[i]f_{1,2}(O)$ is nontorsion. This explicitly distinguishes the external tensor from contraction using either CM coefficient embedding.

## 2. The second integral and its exact scalar

Use the R24 integral tame coordinate $Z(t)$, with $Z(A_\zeta(t))=\zeta Z(t)$, and $x=Z(t)^M/p$. The group average of $J_s$ is an analytic function $V_s(x)$ with $V_s(0)=0$ and $V_s(x_*)=J_{*,s}$, where $x_*$ is the common value of the genuine first nodes. The analytic assertions needed here hold on a disk of radius greater than one in $x$. Indeed each $J_s$ is analytic on strict $t$-subdisks of the open unit disk, and integral tame maps preserve every such closed subdisk. Taking a slightly larger subdisk than $v(t)\ge1/M$ and passing to the invariant parameter gives the asserted convergence. By R27 in precisely this common $b$-chart,
$$
 \Phi=pX^{-M}=\frac{P(x)}x,\quad P(0)=1,\quad
 B_j=\operatorname{Res}_{x=0}\Phi^j\,dx/x=[x^j]P(x)^j .
$$
On a sufficiently small enlargement of $|x|\le1$ the divisor of $\Phi$ consists of the simple pole at $0$ and a zero of order $M$ at $x_*$. On the unit circle $\Phi$ and $x\Phi'$ have Gauss norm at most one. The reduction of $B_j$ is $(c_b^{\rm node})^j\binom{Mj}{j}$, hence it is a unit whenever $j=p^\nu$. This $B_j$ is a radial residue, distinct from the period function $B(t)$.

Since $V_\ell(0)=V_\ell(x_*)=0$, define
$$
                  dK_\ell=V_\ell\,d\log\Phi,\qquad K_\ell(0)=0.   \tag{3}
$$
Both possible simple poles are canceled. The resulting primitive is analytic on a still slightly enlarged disk, since termwise integration shrinks the available radius by an arbitrarily small amount. Set $K_{*,\ell}=K_\ell(x_*)$. In particular (3) first averages the genuine elliptic logarithm with its original marking. Unaveraged values at individual nodes need not vanish.

For clarity put $m=Mj$ and $j_{s,m}=[X^m]J_s$, with *no* factorial or power of $p$ included. Formal residues and the $M$-fold tame descent give
$$
        p^j m j_{s,m}
          =\operatorname{Res}_{t=0}\Phi^j\,dJ_s
          = M\operatorname{Res}_{x=0}\Phi^j\,dV_s.                \tag{4}
$$
Here $dJ_s$ has weight two as a modular differential, while $J_s$ is an actual based scalar primitive. This accounts for the extra divisor $m$ on the left of (4).

For any such analytic $V$ with $V(0)=0$, put $A=V(x_*)$ and define $W(0)=0$ by $dW=(V-A)d\log\Phi-A\,dx/x$. The residues at $0$ cancel, and the zero of $V-A$ at $x_*$ cancels its pole. Thus $W$ is analytic on a slightly enlarged disk. Using $\operatorname{Res}\Phi^j d\log\Phi=0$ and integrating by parts gives
$$
 \operatorname{Res}\Phi^j dV=-j A B_j-j\operatorname{Res}\Phi^j dW.
$$
An additional integration by parts bounds the last residue by $O_p(j)$: the coefficient of $\Phi^{j-1}W\,d\Phi$ is bounded independently of all positive $j$ by the Gauss bounds on the unit circle. Here $O_p(j^k)$ means valuation at least $k v_p(j)-C_p$ for a constant independent of $j$. Apply this first to $V_1$ and then twice to $V_\ell$, where its first $W$ is $K_\ell$. With $j=p^\nu$ this proves
$$
 \frac{p^j j_{1,Mj}}{B_j}=-J_{*,1}+O_p(j),\qquad
 \frac{p^j j_{\ell,Mj}}{B_j}=jK_{*,\ell}+O_p(j^2).              \tag{5}
$$
In particular the reference on the left is nonzero for all sufficiently large $\nu$ at this fixed $p$.

At these indices both (1) of R67 and (2) of R23 give the identical original arithmetic square. In the square of the elliptic expression, divide by $j^2$ and take $\nu\to\infty$ using (5). In the square of the signed weight-one expression use [R27(1)](R27-inert-signed-central-slope-and-actual-cauchy-period.md) in the identical marking, namely $\lim R^\theta_{Mp^\nu}/p^\nu=-M c_\theta[\bar u^M] I_{*,F_\theta}/a_0$. The common limit of $\bar u^{Mp^\nu}$ is $[\bar u^M]$, since its residue is $\ell\bmod p$. It cancels on both sides. This proves (1), including its relative normalization and the absence of a hidden power of $p$. Reversing the orientation on the common chart conjugates both sides of the calibrated identity.

The fixed reference factor is therefore nonzero. Determining the nonvanishing of (3) for infinitely many inert primes on at least one of the two original rows remains necessary for this approach.