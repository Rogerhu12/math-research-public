# The second finite flex integral and the whole square source from one fixed Coleman function

Keep $g=1/x$, $R_3=(0,1)$ and the notation of [the original binomial source](2026-12-07-a-finite-binomial-square-and-dilogarithm-for-the-true-flex-source.md) and [the normalized first finite integral](2026-12-07-the-entire-first-finite-flex-integral-from-the-fixed-logarithm-at-every-mark.md). Write $F=D^{p-1}(u^2g)$, $R=D^{p-2}x$, $K=-C_p^{-1}$, $q=p^2$ and $\Phi=[-p]$. The operator $D$ is relative to $\eta=dx/(2y)$. Define the fixed Coleman function
$$
 H(P)=\tfrac12\big(E^{\rm col}_{2,1}(P-R_3)-E^{\rm col}_{2,1}(P+R_3)\big).
$$
Use [Bannai–Furusho–Kobayashi, Definition 4.10 and (16)–(17)](https://doi.org/10.1215/00277630-2891995), including their integration constants. On the good complement of the two flex discs one has $D^2H=g$ and $DH=\log_p(T)/6$, $T=(y-1)/(y+1)$. The second identity follows from [the signed cubic translation formulas](2026-12-07-the-two-cubic-translates-of-the-fixed-coleman-dilogarithm.md). The following equality holds on the entire good special fibre:
$$
 \boxed{\displaystyle
 \iota(F)=-2K^2\,\overline{\Omega_p},\qquad
 \Omega_p(P)=\frac{H(\Phi P)+p^3H(P)}{p^2}.}                       \tag{1}
$$
The bar is reduction of the indicated *whole* integral rigid function. In particular, for every original order-$74$ mark fixed by $\Phi$, $H(X)\in p^2\mathcal O_{\mathbf C_p}$, and
$$
 \begin{aligned}
 F(X,a_X)^p &=-2K^2\ \overline{H(X)/p^2},\\
 J(T_X)^p-J(1)
 &=\frac{36K}{\bar x_X^q}\,\overline{H(X)/p^2}
       -\frac K2\left(\overline{(1-q)\log_p(T_X)/p}\right)^2.       \tag{2}
 \end{aligned}
$$
Here $I,J$ are the full Laurent polynomials of the original flex formula. Thus the other complete term in that formula has been evaluated at every original mark in terms of one fixed elliptic Coleman primitive and the same flex logarithm as in the square. The full finite-$p$ arithmetic test still applies two divided differential operators before this marked evaluation.

## The whole Faber function and the order of its pole

The marked Atiyah substitution sends $u$ to $R$, and elliptic coefficients to their $p$th powers. Thus $\iota(u^2g)=R^2g^p$, regular at $O$, since the pole of $R$ there has order $p$ and $g$ vanishes to order two. At $\pm R_3$ one has $R=0$ and $DR=-K$. In the translated strict integral parameter $Y$, $\eta=dY$ after reduction, and $R=-KY+O(Y^p)$. The residues of $g\eta=d\log T/6$ at these flexes are $\pm1/2$. Consequently the sole negative terms of $R^2g^p$ in these two coordinates are $\pm(K^2/2)Y^{2-p}$.

Now $\iota F=(-L_{\rm ell})^{p-1}\iota(u^2g)$ with $L_{\rm ell}=D^p/p$ lifted integrally, by [the marked fixed connection](2026-12-07-four-derivatives-and-the-marked-fixed-connection-for-the-complete-lame-value.md). At each step the pole order, including the final pole order $q-2$, stays below $q-1$. The strict logarithm begins with $Y$ and its next term is $\alpha Y^q$ with $\alpha=-1/(p(1-p^{q-1}))$. Thus $D$ differs from $\partial_Y$ by a multiplier in $pY^{q-1}\mathcal O[[Y]]$ through all degrees needed for these negative terms. Applying $L_{\rm ell}$ to a principal term of order $m$ can use $\partial_Y^p/p$: the corrections begin at least $q-1$ orders above the new leading pole and do not create further polar terms. Integral regular parts stay regular. The successive pole orders are $(j+1)p-2$, $0\le j\le p-1$, and the leading coefficients remain nonzero, since for $j\le p-2$ the single factor divisible by $p$ in the rising product is $(j+1)p$.

Write $\mathscr F_{q-2}$ for the odd elliptic Faber function with sole principal term $Y^{2-q}$ at $O$. The normalized first-integral result gives $VF=-2\mathcal B$ and $\iota(\mathcal B)=K\Delta/6$, with $\Delta=\overline{\log(T(\Phi P)/T(P)^q)/p}$. Since $D\iota(F)=C_p^{-1}\iota(VF)$, this yields $D\iota F=K^2\Delta/3$. Its principal part at $R_3$ is $-K^2Y^{1-q}$ by the strict division calculation for $\Delta$. Inversion gives the other coefficient. The common nontrivial cubic-unit character excludes a constant. We have proved the full function identity
$$
 \iota F(P)=-\tfrac{K^2}{2}\big(\mathscr F_{q-2}(P-R_3)-\mathscr F_{q-2}(P+R_3)\big).
$$
For any point $X$ off the two special discs, the residue theorem applied to $\mathscr F_{q-2}(P)g(P+X)\eta$ then gives
$$
                    \iota F(X)=-K^2 [Y^{q-3}]\overline{g(P(Y)+X)}.    \tag{3}
$$

## Unit projection, including its scalar

Use the [order-$q-3$ calculation and its Fourier normalization](2026-12-07-the-surviving-linear-lame-term-as-one-fixed-elliptic-dilogarithm-sum.md) and [Bannai–Kobayashi, Proposition 5.3(ii)](https://doi.org/10.5802/aif.3018). Here are the details for arbitrary tame $X$ away from the two discs. The integral series $g_X(Y)=g(P(Y)+X)$ is the Fourier transform of the locally analytic distribution $\mu_X$, with normalized Lubin–Tate period $\varpi$, $v_p(\varpi)=p/(q-1)$. The restriction to units is the operator $\mathcal U=1-q^{-1}\sum_{A\in E[p]}t_A^*$. From the poles and the cubic character, $\sum_Ag(P+A)=-p g(\Phi P)$. For $H$ the distribution relation gives $\sum_A H(P+A)=-p^{-1}H(\Phi P)$, because $\Phi$ fixes both flexes in characteristic zero. Thus
$$
          (\mathcal U H)(X)=H(X)+p^{-3}H(\Phi X)
            =\varpi^{-2}\int_{\mathcal O^\times}v^{-2}\,d\mu_X(v).
$$
Indeed both unit-projected local functions have second derivative $\mathcal U g_X$, and any remaining affine function of the elliptic logarithm is killed by $\mathcal U$. For $d=q-3$ the strict logarithm agrees with $Y$ through degree $d$. The correction from replacing $g_X$ by its unit part in the positive coefficient is $\pm p^{d-1}[Y^d]g_{\Phi X}$ and has positive valuation. The cited proposition bounds the valuation of the difference of the unit moments at $d$ and $-2$ below by $-p/(q-1)$, using positive powers tending to $-2$ on the unit disks. After multiplication by $\varpi^d/d!$ the bound becomes $1-3p/(q-1)>0$. Therefore
$$
      [Y^d]\bar g_X=\operatorname{red}\big(A_p(\mathcal U H)(X)\big),
          \qquad A_p=\varpi^{q-1}/(q-3)! .
$$
There is no residual unspecified period unit. Indeed the coefficient of $Y^q$ in the integral series $\exp(\varpi\ell(Y))$ is $\varpi(\alpha+\varpi^{q-1}/q!)$. Since $v_p(\varpi)<1$, it follows that $p\varpi^{q-1}/q!\equiv-p\alpha\equiv1$ in the residue field. Consequently $A_p/p\equiv(q-1)(q-2)\equiv2$. This shows that $\Omega_p(X)$ is integral and $[Y^d]\bar g_X=2\overline{\Omega_p(X)}$. Each tame residue point lies on a finite $\Phi$-orbit. Applying this same bound around the orbit gives $v_p(H(X))\ge2$: if the least valuation there were $h<2$, use a predecessor of a point attaining $h$ in $\Omega_p$. The two terms would have respective valuations $h-2$ and at least $1+h$.

For completeness $\Omega_p$ is overconvergent on the good affinoid. Its differential is $-\Delta_{\rm int}\eta/6$, where $\Delta_{\rm int}=\log(T(\Phi P)/T(P)^q)/p$ is overconvergent. For any integer $m>1$ prime to $3p$ and congruent to $1$ modulo three, $\sum_{A\in E[m]}\log T(P+A)=\log T(mP)$ by the divisor and inversion, so $[m]_*(\Delta_{\rm int}\eta)=m^{-1}\Delta_{\rm int}\eta$. These identities are on sufficiently punctured domains and hence in rigid cohomology. Its only possible boundary residues are at the two flex discs. Each flex is fixed by $[m]$, whose other preimages carry zero residue, so each residue equals $m^{-1}$ times itself and is zero. The cohomology class comes from the proper elliptic curve, where $[m]_*$ acts by $m$; the displayed eigenvalue therefore makes the class zero. The overconvergent differential has an overconvergent primitive, as in the rigid-cohomological criterion of [Bannai–Kobayashi–Tsuji, §3.2](https://doi.org/10.24033/asens.2119). Its difference from the specified Coleman primitive is a constant. Every geometric point of the good special affine curve has a tame torsion lift, by supersingularity. An overconvergent function bounded by one at one lift of every such point has integral affinoid norm: otherwise its normalized nonzero reduction would have a nonzero value at one of them. Pointwise equality of the reductions in (3) thus gives (1) as rational functions on the special fibre. Finally $\iota F=-x^q(K^2\Delta^2/36+K(J(T)^p-J(1))/18)$ gives (2).
