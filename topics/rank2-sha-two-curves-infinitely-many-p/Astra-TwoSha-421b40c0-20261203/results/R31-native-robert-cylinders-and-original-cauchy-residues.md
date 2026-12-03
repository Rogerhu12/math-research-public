# Original Cauchy residues recover the native Robert distribution on even-level cylinders

**已证明（中间结论）。** Fix $d=137$ or $219$ and a sufficiently large inert prime $p$. Use its **original complete smoothed odd Robert unit** $g$, primitive frame $dz$, and the source and Frobenius-marked target charts of [R26](R26-theta-hecke-equation-on-the-entire-moving-division-fiber.md), [R27](R27-inert-signed-central-slope-and-actual-cauchy-period.md), and [R29](R29-original-robert-divisor-and-zero-moving-hecke-trace.md). Write $M=p+1$, $N=p^2-1$, $K=\mathbf Q_{p^2}$, $\mathcal O=\mathcal O_K$, and $C_n\subset E_d[p^n]$ for any cyclic group of exact order $p^n$. Put $C_{n-1}=p C_n$ and $C_0=\{0\}$. The actual normalized quotient isogeny has target parameter $t_n$ and primitive multiplier $\lambda_n$, with $t_0=0,\lambda_0=1$. Let $L_n=C_n^\perp\subset\mathcal O$ be the annihilator under the finite additive Lubin–Tate Fourier character of the original dual generator, and put $V_n=L_n\cap\mathcal O^\times$. Thus $V_n$ is the inverse image of a depth-$n$ cylinder of the angular quotient $\mathcal O^\times/\mathbf Z_p^\times$.

Let $\mu$ be the Schneider–Teitelbaum distribution of the full scalar $b=(d\log g)/dz$, and $\mu_0$ its $\mu_N$-invariant average. The latter is the actual scalar distribution of the weight-one differential branch in the [original native Mellin theorem](../../../rank2-sha-infinitely-many-p/results/R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md). In the norm convention $F(t_n)=(d\log\operatorname{Nm}_{\phi_n}g/\omega_n)(0)$, the exact formulas are
$$
 p^n\mu(L_n)=\lambda_nF(t_n),\qquad
 p^n\mu(V_n)=\lambda_n F(t_n)+\lambda_{n-1}F(t_{n-1}).              \tag{1}
$$
If one represents the marked original section by its oppositely signed divisor sum, use its negative for $F$ throughout. All smoothing and conductor factors stay in $g$.

Precisely, $\Delta=\mu_N$ acts by $x\mapsto\delta x$ on $\mathcal O$, and $\mu_0=N^{-1}\sum_{\delta\in\Delta}[\delta]_*\mu$. Its transform is $N^{-1}\sum_{\delta}b([\delta]w)$. Indeed $[\delta]^*(b\,dz)=\delta b([\delta]w)\,dz$, so dividing the differential projection $N^{-1}\sum_\delta\delta^{-1}[\delta]^*(b\,dz)$ by $dz$ gives this scalar. The local Mellin function is $\mu_0(1_{\mathcal O^\times}\exp(NU\log\langle x\rangle))$ in this convention. The group on the target parameter below is the quotient $\Delta/\mu_{p-1}$, identified by $\delta\mapsto\delta^{p-1}$ or its inverse with $\mu_M$. It is not a substitution of $\mu_M\subset\Delta$ for the full projector.

For the actual R24 tame coordinate $Z$, weight frame $J$ and projections, write $F^0=J\,\mathcal P_0(F/J)$, with projection in $Z$. At every positive even level $n=2h$,
$$
 \boxed{\quad
 \operatorname {Res}_{t=t_n}\left(F^0(t) B(t)\,d\log X(t)\right)
   =F^0(t_n) B(t_n)=(-p)^{-h} p^n\mu_0(L_n).\quad}                  \tag{2}
$$
This is the central R27 differential on the marked germ chosen for $\mu_0$, continued from the first disk. In particular, to use literally the displayed Frobenius-target germ of R27, start the cyclic tree and its native unit at that very marked square lift; its even targets return to its divisor. Equivalently one may start from the original source and apply the corresponding simultaneous unramified conjugation to the entire formula, including the unit and tame labels. The first-disk R27 primitive is defined on this germ before continuation. At odd levels it is regular. A zero on the right of (2) means a removable pole.

For the unprojected distribution there is an exact valuation at every level:
$$
 v_p(\mu(V_n))=-n+\frac p{p^2-1}
                       +\frac{p(p-2)}{p^2-1}p^{-n}.                \tag{3}
$$
For the actual native $\mu_0$, its masses on $V_n$ have upper growth $O(p^n)$ in absolute value, and attain $p^{n-O_p(1)}$ on at least one full parity of depths. These assertions apply to every cylinder of that depth. In particular neither angular restriction on locally constant functions extends to a bounded measure on the compact angular quotient. They identify the original finite angular mass in a true residue, while the native Mellin derivatives additionally test the variation *inside* the cylinders.

## From original Fourier duality to marked cyclic quotients

For $T\in E_d[p^n]$ let $\chi_T$ be the finite additive character of $\mathcal O$ obtained by evaluating the primitive Fourier kernel at $T$. The characters identify the full $p^n$-torsion with the dual of $\mathcal O/p^n\mathcal O$, compatibly with multiplication by $\mathcal O$. In particular $L_n$ is an index-$p^n$ rank-two $\mathbf Z_p$ lattice with cyclic quotient. For a primitive generator its defining linear form is primitive modulo $p^n$, so its reduction modulo $p^n$ is a free rank-one summand. Orthogonality and the definition of the transform give
$$
    p^n\mu(L_n)=\sum_{T\in C_n} b(T).
$$
The origin is disjoint from the tame divisor on the quotient. The norm of $g$ along $\phi_n$ has exactly its transported divisor, including every smoothing point since $p\nmid n_0$. The elliptic logarithmic derivative of its fiber product gives the first equality of (1). The differential of the complete Coleman norm gives $\mu|_{p\mathcal O}=-p^{-1}[-p]_*\mu$ also before tame averaging, by the full translation identity in the native Mellin theorem. Now $[-p]^{-1}L_n=L_{n-1}$ by duality and $[-p]C_n=C_{n-1}$. This proves the second equality. Multiplicative changes of the primitive dual generator relabel annihilators by the same unit. These statements use no claim that the locally analytic distribution acts on arbitrary continuous tests.

## Depth, differential and finite marking

Write $e_n=Mp^{n-1}$ for $n\ge1$ and
$$
 l_n=\frac p{p^2-1}(1-p^{-n}).
$$
Then $v_p(t_n)=1/e_n$ and $v_p(\lambda_n)=l_n$. For the first assertion, after unramified base change the original square lift is the canonical lift of the height-two formal group with its unramified quadratic order. Under a basis $T_pE=\mathcal O$, a primitive generator of $C_n$ gives the over-lattice $\mathcal O+p^{-n}a\mathbf Z_p$ with $a\in\mathcal O^\times$. Scaling by $p^n/a$ gives $\mathbf Z_p+p^n\mathcal O$. Hence the quotient is precisely the level-$n$ quasi-canonical lift of the canonical formal group, with the special framing transported by the degree-$p^n$ arrow. Its characteristic-$p$ quotient reduces to relative Frobenius to the $n$th power, using the canonical target identification, since each degree-$p$ arrow on the supersingular fiber has the connected Frobenius kernel. The embedding of the unramified quadratic order in the target special endomorphisms is conjugated $n$ times. Its canonical lift is still the marked square center. By Gross, *On canonical and quasi-canonical liftings*, Invent. Math. 84 (1986), §5, Prop. 5.3, the quasi-canonical moduli parameter is a uniformizer of the extension of degree $e_n$. See also the rank-two unramified formula in [J.-K. Yu, On the moduli of quasi-canonical liftings, §6, Theorem 2 and the height-two example on p. 302](https://www.numdam.org/item/CM_1995__96_3_293_0/). Here and below the valuation of $p$ is one.

Serre–Tate identifies the elliptic deformation in the smooth fine-level chart with this formal deformation. The tame marking has a unique lift once its reduction is specified. The chart $y^2=x^3-d^2x+t$ uses the unique fourth-root rescaling inducing the specified identification on the reduced target. It is a uniformizing deformation parameter by the nonzero weight-frame Kodaira–Spencer Wronskian of R26 (or the short Weierstrass deformation with the unit coefficient of $x$ fixed, in residue characteristic greater than three). Changing between the canonical formal parameter and this one has integral unit linear term, and sends the canonical center to zero; even an unramified constant in $p\mathcal O$ has valuation larger than $1/e_n$. Thus the formula applies to this $t_n$ on the actual marked target.

For the second assertion a primitive point of order $p^k$ in the source strict Lubin–Tate coordinate has valuation $1/((p^2-1)p^{2(k-1)})$, by $[-p](w)=-pw+w^{p^2}$ and induction. The power series of the primitive normalized quotient isogeny is a unit times its Weierstrass polynomial on the formal disk: its special map is Frobenius of degree $p^n$, and its roots are exactly $C_n$. The valuation of the linear term is the sum of the valuations of its nonzero roots. There are $(p-1)p^{k-1}$ of order $p^k$ in this cyclic kernel. Summing gives $l_n$ and $l_n-l_{n-1}=1/e_n$.

Here $l_0=0$. At a target center the entire divisor is the prime-to-$p$ Frobenius transport of the source divisor. Its section therefore has a simple zero with unit linear term by the fixed transverse results for $137$ and $219$ and their unramified conjugates, excluding finitely many primes. The full series is integral. It follows that $v_p(\lambda_n F(t_n))=l_n+1/e_n$. This strictly decreases for $n\ge1$, and $F(0)=0$. Thus the two terms in (1) cannot cancel and their smaller valuation gives (3).

## Continuing the genuine two-period isogeny equation

Put $T(t)=tU(t)$, $X=T/B$. Both $B,T$ converge throughout the open unit disk. For instance the Pochhammer progressions of their fixed rational parameters in each positive power of $p$ have counting error bounded independently of the degree, by periodicity of an invertible-denominator arithmetic progression modulo $p^k$. Only $O(\log(m+2))$ such powers can contribute to a coefficient of index $m$. This gives subexponential coefficient growth. The Wronskian is $B T'-B'T=1/(1-z(t))$, a unit on this disk.

For an outgoing degree-$p$ isogeny with source $s$, target $t$, and multiplier $\lambda$, R26, with denominators cleared, gives the two analytic equations
$$
       \lambda B(s)=L_p T(t),\qquad
       \lambda T(s)=-p B(t)/L_p.                                 \tag{4}
$$
The second follows by multiplying the first by $X(s)$ and using the formula for $1/X(t)$. Although initially obtained as germs above $s=0$, they extend on the full residue tube of this supersingular point of the fine tame-level $\Gamma_0(p)$ correspondence. In fact the primitive frames and the isogeny multiplier are analytic on the tube, and both projections land in the open deformation disks. The Deligne–Rapoport semistable local description at a fine supersingular point gives a geometrically connected annular tube (the strict completed ring is $W[[u,v]]/(uv-p)$, up to units). The identity principle for functions on this connected smooth analytic curve gives (4). See [Deligne–Rapoport, Les schémas de modules de courbes elliptiques, Ch. V](https://publications.ias.edu/node/367). Fine prime-to-$p$ markings remove the extra stabilizer at $j=1728$.

The scalar $L_p$ is the same for each successive step. To see the frame choice, start each tube at its canonical source lift with primitive $dx/(2y)$. The **underlying** pointed Weierstrass model there is the same rational equation, with reduction defined over $\mathbf F_p$, at every stage. For each of its $p$-lines the source, quotient, dividing polynomial, normalized target parameter and pullback multiplier are unchanged on forgetting the tame basis: the normalized quotient identification reduces to the relative Frobenius target, not its composition with an automorphism. The value $\lambda/(tU(t))$ at any of these center-source arrows defines $L_p$ by R17. This description has no dependence on the starting tame basis. The actual tame labels on the iterated arrows still travel under each quotient, as in R29. Consequently (4) twice composes to $-p$ times the identity on the column $(B,T)$. At the original source $(B,T)=(1,0)$, and hence
$$
 \begin{array}{ll}
 n=2h: & T(t_n)=0,\quad \lambda_n=(-p)^h B(t_n);\\[2pt]
 n=2h+1: & B(t_n)=0,\quad \lambda_n=(-p)^h L_p T(t_n).
 \end{array}                                                     \tag{5}
$$
These equalities hold for every cyclic chain with the indicated total kernel. In particular even positive levels give simple zeros of $T$ at nonzero $t_n$, and odd levels give simple zeros of $B$, by the Wronskian.

## The native tame average at all depths

After two steps the target tame marking on the special fiber is multiplied by $[-p]$, since Frobenius squared on the square supersingular curve is $[-p]$. The unique lifts of the tame torsion points at the canonical center have the same relation. The rational scalar $-p$ preserves the complete original divisor even on the entire transported marked family by R29. Thus, in these normalized target charts, the two section germs $F_{\rm ev},F_{\rm od}$ depend only on the parity. They are the original germ and its simultaneous unramified Frobenius transport. The periods, $Z$ and $J$ use the same unmarked equation.

Set $f_\epsilon(Z)=F_\epsilon(t(Z))/J(t(Z))$ for these two germs, and $\mathcal P_k f=M^{-1}\sum_{\xi\in\mu_M}\xi^{-k} f(\xi Z)$. Then
$$
 \begin{split}
 p^n\mu_0(L_n)&=\lambda_n J(t_n) g_\epsilon(Z(t_n)),\\
 g_{\rm ev}&=\mathcal P_0 f_{\rm ev},\qquad
 g_{\rm od}=\mathcal P_{-1} f_{\rm od}.                           \tag{6}
 \end{split}
$$
To verify the parity and the sign, use the actual prime-to-$p$ Gaussian branch for $\alpha$ equal to $1$ on the common fixed tame level and with $\bar\alpha/\alpha$ of primitive angular residue. On the quotient by $C_n$ the canonical target branch reduces to $[\beta]$ with $\beta=\alpha$ for even $n$ and $\beta=\bar\alpha$ for odd $n$, by the relation with the $n$-fold relative Frobenius on the special fiber. The isogeny square carries the deformed target to the target of $\alpha C_n$ with all its labels. Its target branch multiplier divided by $\beta$ is $q(t)/q(A(t))$, and the period-coordinate multiplier for $A$ is $\beta/\bar\beta$ in the target convention of R24 (thus $A=X^{-1}((\beta/\bar\beta)X)$ before continuing the integral series). Here $\beta$ denotes the derivative of the actual target endomorphism at its center; with this convention the period equations are $\lambda B(t)=\beta B(A(t))$ and $\lambda T(t)=\bar\beta T(A(t))$, so the multiplier of $X$ is $\beta/\bar\beta$. The same comparison for the iterates is R24, conjugating its named generator when its derivative convention is $\bar\alpha$. The multiplier at the source center is $\alpha$. Take integer powers $j p^{2k}$ as $k\to\infty$. The scalar multiplication on $C_n$ stabilizes modulo $p^n$ to the Teichmüller action. On any fixed node $|t_n|<1$ the integral series converge coefficientwise and uniformly on its closed disk. With $\xi=[\beta/\bar\beta]^j$ the limiting target parameter is $A_\xi(t_n)$, the new $Z$ value is $\xi Z(t_n)$, and the new primitive multiplier is
$$
          \lambda_n\, [\beta/\alpha]^j b_\xi(t_n).
$$
The angular action ranges over all $M$ line permutations from $\mu_N/\mu_{p-1}$, each equally often; tame scalars in $\mu_{p-1}\subset\mathbf Z_p^\times$ fix the line. The factor $[\beta/\alpha]^j$ is $1$ at even depth and $\xi$ at odd depth. Now use $b_\xi J(A_\xi)=J$ to obtain (6) by averaging (1). In particular the projected section on even levels in (6) is **exactly** $F^0$ of R27 on that marked germ. When using R27's original outgoing first-division nodes, take the same Frobenius-transported initial labeling as specified after (2).

The raw Cauchy differential has the meromorphic continuation
$$
                F^0 B\,d\log X=\frac{F^0(t)\,dt}{(1-z(t))T(t)}
$$
on the whole open disk, since its projected section is integral there. At every even node $X$ has a simple zero and $B$ is nonzero. Consequently its residue is $F^0(t_n) B(t_n)$, proving (2) by (5)–(6). Odd nodes are regular by (5). This argument continues the *differential*. It does not assign an unbranched continuation of its first-disk primitive across its poles.

## Exact angular growth after the genuine tame projection

The even series $g_{\rm ev}$ is nonzero for all sufficiently large inert $p$: the true central coefficient $\kappa_{d,M}$ is nonzero by the registered [four central nonvanishings](../../Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md), and the projection in characteristic zero retains that coefficient. Its field and that of the odd series are unramified. For each nonzero parity series $g_\epsilon$ let $H_\epsilon$ be the minimum of the integer valuations of its coefficients and $k_\epsilon$ the first exponent attaining that minimum. At every sufficiently large level of that parity,
$$
 v_p\big(p^n\mu_0(L_n)\big)=l_n+H_\epsilon+k_\epsilon/e_n .
$$
Indeed $Z(t_n)$ is again a uniformizer of valuation $1/e_n$ and $J(t_n)$ is a unit. Higher degrees at the minimum have strictly larger valuation, and the finitely many earlier terms have greater coefficient valuation. This proof also shows that the Cauchy residue in (2) is genuinely nonzero at every node of every sufficiently large even depth.

Use (1) after averaging to compute $p^n\mu_0(V_n)$ as the sum of the two successive quantities. If the odd series is zero, only the even term remains on each parity for large $n$. If both series are nonzero, their valuations are unequal eventually on at least one parity. For equality on both parities to persist as $n$ grows, one needs both $H$'s equal, and then $1+k_{\rm ev}=p k_{\rm od}$ and $1+k_{\rm od}=p k_{\rm ev}$ from $l_n-l_{n-1}=1/e_n$. Their only rational solution is $k_{\rm ev}=k_{\rm od}=1/(p-1)$, impossible for nonnegative integers. Thus on at least one parity, for all large $n$, the smaller of the two computed valuations is the valuation of the sum. In particular $v_p(\mu_0(V_n))=-n+O_p(1)$ there, uniformly over all nodes. The bound in the other direction follows at every depth from integrality of the two averaged numerators. A bounded measure would have uniformly bounded cylinder masses, so it cannot realize even the native tame angular restriction.

## Finite native reconstruction of the R27 endpoint

There is a convergent quadrature for the *interior* primitive in terms of the same even-level native data. Use the selected R27 marked chart, put $Y=Z^M$, and write $g_{\rm ev}(Z)=g(Y)$, $g(0)=0$. For $n=2h$ let $\mathcal Y_h$ be the distinct $Y_C=Z(t_C)^M$ for all cyclic kernels of order $p^{2h}$, and define $Q_h(Y)=\prod_{y\in\mathcal Y_h}(Y-y)$. Here $\mathcal Y_h$ has $p^{2h-1}$ elements and $Q_h$ is Eisenstein over the unramified marking field. Indeed (6)'s tame action gives one common $Y_C$ on each orbit of $M$ lines. There are $e_n$ lines. On the other hand $Y_C$ has valuation $1/p^{n-1}$, so its minimal polynomial over an unramified field has degree at least $p^{n-1}$. The full node set is Galois stable by the original marked isogeny construction; thus all these bounds are equalities. Distinct levels have different valuations. The integral values to interpolate are
$$
    A_y=g(y)=\frac{p^{2h}\mu_0(L_{2h})}{\lambda_{2h}J(t_{2h})}
       \qquad(y=Y_C\in\mathcal Y_h).                              \tag{7}
$$
One may compute $\mu_0(L_n)$ using the actual unit-cylinder masses $\mu_0(V_n)$, recursively by $\mu_0(L_n)=\mu_0(V_n)-p^{-1}\mu_0(L_{n-1})$ and $\mu_0(\mathcal O)=b(0)=0$.

For $r\ge1$ put $D_r(Y)=Y\prod_{h=1}^rQ_h(Y)$. For $y$ a nonzero root of $D_r$ write
$$
    l_{y,r}(Y)=\frac{D_r(Y)}{(Y-y)D'_r(y)},\qquad
    P_r(Y)=\sum_{y\ne0,\ D_r(y)=0} A_y\,l_{y,r}(Y).
$$
By formal Weierstrass division of the actual integral $g$ by the monic distinguished polynomial $D_r$, $P_r$ is integral and $g-P_r=D_r H_r$ with $H_r$ integral. Indeed the unique remainder agrees at every simple root, including zero. Fix a closed $Y$-disk of radius $\rho$ with $p^{-1}<\rho<p^{-1/p}$, close enough to $p^{-1}$ that the R27 first-disk period estimates and its two-pole subtraction apply on that disk and a neighborhood. Such a radius exists by the strict margins in R27. On $|Y|\le\rho$ every individual factor $Y-y$ has constant norm $|y|$, whence $\|Q_h\|_\rho=p^{-1}$. Thus $\|g-P_r\|_\rho\le p^{-r}$ *independently of the number or sizes of the interpolation coefficients*.

Define a linear functional $\mathcal J(H)$ for an analytic test $H(Y)$ on this disk satisfying $H(0)=0$. Use $F_H(t)=J(t)H(Z(t)^M)$ and let $I_H(x)=\int_0^x\omega_{x,H}$, the radial primitive of $F_H B\,d\log X$ with $x=Y/p$. Then use precisely the R27 regularization
$$
  \mathcal J(H)=\int_0^{x_*}\left[
     (I_H(x)-I_H(x_*))\,d\log\Phi(x)-I_H(x_*)\,\frac{dx}{x}\right].
$$
This definition applies to the individual $l_{y,r}$ even if their first primitives at $x_*$ do not vanish. It is continuous for the indicated Gauss norm. The fixed analytic factors in passing to the radial form are bounded, and $H(0)=0$ removes the pole at zero. A first integration from a disk of radius $R>1$ to a strictly smaller disk of radius $R'>1$ is bounded coefficientwise since $\sup_k|1/k|_p(R'/R)^k<\infty$. At the simple logarithmic pole $x_*$ one divides $I_H(x)-I_H(x_*)$ by $x-x_*$, a bounded difference quotient on a smaller disk, as seen on monomials. At zero the subtraction cancels its residue and division of the vanishing numerator by $x$ is bounded there. The factors in $d\log\Phi$ left after these poles are removed are fixed analytic functions. A second integration on a still smaller disk of radius greater than one and evaluation at $x_*$ are bounded by the same estimate. This proves continuity with a fixed-$p$ constant. For $H=g$ the first primitive at $x_*$ is zero by R27 and $\mathcal J(g)=J_{*,d}$ exactly. Consequently the native angular reconstruction is
$$
 \boxed{\quad
 J_{*,d}=\lim_{r\to\infty}\ \sum_{h=1}^r
      \sum_{y\in\mathcal Y_h}
         \mathcal J(l_{y,r})\,
         \frac{p^{2h}\mu_0(L_{C(y)})}{\lambda_{C(y)}J(t_{C(y)})},
 \quad}                                                           \tag{8}
$$
where $C(y)$ is any representative of the corresponding tame orbit. The finite-sum error has valuation $\ge r-O_p(1)$. Together with R27 this gives the calibrated square $C\ell M c_\theta^2 I_{*,F_\theta}^2/a_0$ from the complete angular restriction of the same original native distribution. The boundedness of the interpolation remainder used here follows from the *actual global marked section* $g$. Boundedness of individual data at the nodes of arbitrary local columns alone would not justify this estimate. In particular (8) is an exact recovery of the R27 second primitive from original finite tests, without identifying the resulting functional with the native radial quadratic Mellin test.

The new even-level residues are on the actual Robert Mellin source and the same projected central differential. Formula (2) uses a locally constant annihilator test, whereas the native quadratic coefficient uses $1_{\mathcal O^\times}(\log\langle x\rangle)^2$; even its dependence on principal rational units within a fixed angular direction is retained in that test. The nonzero residues at arbitrarily deep nodes for each fixed $p$ do not imply a nonzero native second or third coefficient, nor a nonzero average of the theta primitive at the first-division points. No comparison of these residues with a cuspidal Stark logarithm is implicit in (2).
