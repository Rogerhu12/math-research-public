# R1 — Exact norm-lifted Mellin coordinates for the original native denominator lattice

**Proved intermediate result, not a new successful study prime or either Sha goal.** This removes the length-two ambiguity of the preceding finite-jet two-moment compression (920e34b3), for the actual norm-compatible sources, by changing the integral cyclic generator, not the native determinant or the original sources.

## Setting and inputs

Use the actual $E:y^2=x^3-x$, original $f_d=D_E\log R_d$, $d=137,219$, and $Y_{j,d}=\Delta_b^{-j}f_d$ with centered characteristic-zero inverse, as in 93e06dda R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f). Fix a good split study prime $p\ge5$, the original unramified complete integral coefficient ring $\mathcal O$, the original integral formal multiplicative isomorphism $\iota$, and the same positive integer $b$ topologically generating $\mathbf Z_p^\times$. Normalize $v(p)=1$. Write $A_g(X)=g(\iota(X))$ for the Amice transform of a centered integral even germ, and $\nu_g^\times$ for its measure restricted to $\mathbf Z_p^\times$.

R32 supplies unconditional integrality of the actual $g_d=Y_{2,d}$, and integrality of $Y_{4,d}$ if the corresponding original usual primary group is infinite. Crucially it also supplies the actual norm identity
$$f_d^\times=f_d-\kappa_d f_d\circ[\pi],\qquad \kappa_d=(p/d)/\bar\pi\in\mathcal O^\times,$$
where $[\pi]$ has formal multiplicative exponent $\pi$ of valuation one. We keep the sign and unit of each row. We use these registered arithmetic inputs, not a new proof of their Selmer comparisons. The signed units $\kappa_d$ need not coincide; this matters for the two-source calculation below.

Put $h=(p-1)/2$, $V_H=u\mathcal O[u]/(u^{H+1})$, $u=1/x$, $m=\lfloor H/h\rfloor$ and assume $1\le m<p$. Let $R\subset V_H$ be the tame invariant summand and $T=\Delta_b|_R$. The integral cyclic presentation, proved in 274cea03 §1, is $R\simeq\mathcal O[Z]/P_m(Z)$ with $Z$ acting by $T$ and
$$P_m(Z)=\prod_{k=1}^m(Z-(b^{(p-1)k}-1)).$$
We will use another cyclic generator of the same actual native lattice.

## 1. Norm lift and actual unit measure

For any integral measure $\nu$ on units and any $\kappa\in\mathcal O^\times$, define its centered norm lift by the formal transform
$$\mathcal L_\kappa(\nu)(\iota(X))=\sum_{n\ge0}\kappa^n\int_\times ((1+X)^{\pi^n x}-1)\,d\nu(x).$$
This is integral coefficientwise: for each fixed $j>0$, $\binom{\pi^n x}{j}\to0$ uniformly for $x$ in the units, by the polynomial formula for the binomial and $v(\pi)>0$. The constant term is zero. The lift commutes with all unit dilations, including tame multiplication, and with $\Delta_b$.

Its actual restricted unit measure is $\nu$. Indeed for a finite partial sum the terms with $n\ge1$ are supported on $p\mathbf Z_p$, including the centering atom; the $n=0$ term restricts to $\nu$. The measures of these partial sums are uniformly integral and their Amice coefficients converge individually. For any continuous integral-valued test on $\mathbf Z_p$, its Mahler coefficients tend to zero, so finite approximation implies convergence of its integrals. Applying tests supported on the clopen unit subset proves the assertion.

For the original $f_d$, the displayed norm identity and centeredness give $f_d=\mathcal L_{\kappa_d}(\nu_{f_d}^\times)$ by iterating the norm identity, since $f_d\circ[\pi^n]$ tends coefficientwise to zero. Since unit restriction commutes with $\Delta_b$, $\Delta_b^2\nu_{g_d}^\times=\nu_{f_d}^\times$. Consequently
$$g_d=\mathcal L_{\kappa_d}(\nu_{g_d}^\times). \tag{1}$$
Indeed the right side is centered and its $\Delta_b^2$ equals $f_d$; in the invariant characteristic-zero formal logarithm coordinate, each positive-degree diagonal entry of $\Delta_b^2$ is $(b^j-1)^2\ne0$. Thus the centered inverse is unique. No assumption about the actual mass of $\nu_{g_d}^\times$ is needed.

## 2. A common cyclic generator and the row-dependent unit

Let $\eta=(p-1)^{-1}\sum_{\omega\in\mu_{p-1}}\delta_\omega$ and $e_\kappa=\mathcal L_\kappa(\eta)$, truncated to $R$. Its first nonzero native coefficient, at degree $h$, is a unit. In the multiplicative coordinate the coefficients of $\int((1+X)^x-1)d\eta(x)$ of degree $1,\ldots,p-2$ vanish by the sum of Teichmuller powers and the zero constant of $\binom{x}{j}$; its degree $p-1$ coefficient is $1/(p-1)!$. Composition by the integral formal isomorphism with unit linear coefficient preserves this first unit coefficient. Under $[\pi^n]$ this first coefficient is multiplied by $\pi^{n(p-1)}$, hence the norm lift multiplies it by $(1-\kappa\pi^{p-1})^{-1}$, a unit.

In the integral tame-linear coordinate of 274cea03 §1, multiplication by $T$ sends $U^k$ to $k\alpha U^{k+1}+O(U^{k+2})$ modulo $p$, with $\alpha\ne0$, $U$ of native degree $h$. Thus $e_\kappa,Te_\kappa,\ldots,T^{m-1}e_\kappa$ form an integral basis for $m<p$. It follows that $e_\kappa$ is an integral cyclic generator, with annihilator $P_m$.

Take the common generator $e_0=\int((1+X)^x-1)d\eta(x)$ transported to $E$ and truncated; the same first-unit argument shows it too is cyclic. The operator $S=[\pi]^*$ on $R$ commutes with $T$ and hence is multiplication by a unique $Q_m(Z)\in\mathcal O[Z]/P_m$ in this basis. This does not require inverting a nonintegral coordinate. Modulo $p$, $[\pi]$ has formal order $p$ since it is the connected height-one isogeny; therefore on positive-degree tame jets with $m<p$, $S$ is zero modulo $p$. In particular $Q_m\in pR$, and $1-\kappa Q_m$ is a unit. The geometric sum defining the lift now proves
$$e_\kappa=(1-\kappa Q_m(T))^{-1}e_0. \tag{2}$$
Here $Q_m$ is obtained from the single actual integral matrix $[\pi]^*$, using the cyclic basis. It is common to both rows. Replacing the two different $\kappa_d$ by one without proof would be incorrect; their factors are retained below.

## 3. Exact finite-jet Mellin coordinates

For $x\in\mathbf Z_p^\times$, put $\ell_b(x)=\log_p(x^{p-1})/\log_p(b^{p-1})\in\mathbf Z_p$. The tame projection of a unit measure is represented in the completed group algebra of the principal units by
$$F_\nu(Z)=\int_\times (1+Z)^{\ell_b(x)}\,d\nu(x)\in\mathcal O[[Z]].$$
On the tame invariant summand $Z$ acts by $\Delta_b$. Equivariance of the norm lift implies that the native projection of $\mathcal L_\kappa(\nu)$ equals $F_\nu(T)e_\kappa$. For a direct justification, first verify this for finite linear combinations of Dirac masses: after the tame projection a unit $x$ acts by the principal component of $b^{\ell_b(x)}$. Approximation by locally constant functions on the compact unit group, or finite sums of masses on residue cosets, gives the identity for all integral measures. The substitution in the finite lattice is continuous since $T$ is nilpotent modulo $p$ and $\mathcal O$ is complete. Thus in the **same** common cyclic basis $e_0$ the two actual source polynomials have exact classes
$$G_d(Z)=(1-\kappa_d Q_m(Z))^{-1}F_{\nu_{g_d}^\times}(Z)\pmod {P_m(Z)}. \tag{3}$$

Let $t\ge1$ and $B_t=\mathcal O[Z]/(Z^t,P_m)$. Formula (3) holds in $B_t$, where the factor multiplying each $F_d$ is a unit. The ideal generated by the two original sources is consequently **exactly**
$$(G_{137},G_{219})=(F_{137},F_{219})\subset B_t.$$
There is no loss from the different norm signs or from the cyclic coordinate change. Writing
$$M_{j,d}=\int_\times\binom{\ell_b(x)}j\,d\nu_{g_d}^\times(x),$$
the original two-source inverse-layer lattice of 274cea03 is therefore of exact index length
$$\boxed{\delta=t m-\operatorname{length}_{\mathcal O}\frac{\mathcal O[Z]}{(Z^t,P_m,\sum_{j<t}M_{j,137}Z^j,\sum_{j<t}M_{j,219}Z^j)}.} \tag{4}$$
Indeed multiplication by $T^t$ identifies the inverse-layer superlattice modulo $R$ with the generated ideal in $B_t$, whose full length is $t v(P_m(0))=tm$. This proves the formula for the actual original lattice, with no enlargement of the set of inverse layers. It also gives the exact annihilator exponent, by testing the two moment polynomials divided by $P_m$ in $\mathcal O[Z]/Z^t$ over the fraction field, as in 274cea03 (4). Multiplication by either unit in (3) preserves both the ideal and its annihilator.

For the remaining two layers $t=2$, write $P_0=P_m(0)$, $P_1=P_m'(0)$, $A_d=M_{0,d}$ and $B_d=M_{1,d}$. In particular
$$\delta=2m-\min\{2a,v(P_0 B_{137}-P_1 A_{137}),v(P_0 B_{219}-P_1 A_{219}),v(A_{137}B_{219}-B_{137}A_{219})\},$$
where $a=\min(m,v(A_{137}),v(A_{219}))$. The formula follows by taking the maximal minors of the six columns $(P_0,P_1),(0,P_0),(A_d,B_d),(0,A_d)$ for $d=137,219$. This uses the actual original moments, rather than arbitrary ambient interpolation measures. It is exact, not a bound with error two.

The individual pair of moments need not be determined componentwise at uniform precision $p^m$ by an arbitrary jet. What is exactly determined for the actual norm-compatible lift is its class modulo the joint ideal $(Z^2,P_m)$, after the explicit norm factor in (3). This distinction preserves the full integral structure. Neither (3) nor (4) claims a finite-jet moment map of this precision on arbitrary germs without the original norm identity.

## 4. Implication and remaining gap

For the same native Padé pivot and each shift $a$ of 274cea03 §4, the local exterior cost is now given by (4) for $H=J-a$ whenever $m<p$. The nontrivial tame part remains invertible; the change of cyclic generator is internal to the unshifted lattice and does not modify the selected pivot. Under simultaneous usual-primary infinity the original depth-four inverse is integral by R32, so the two unit moment pairs vanish exactly. Conversely, if both unit moments of an actual row vanish, the norm lift of its integrally divided unit measure supplies an integral depth-four inverse. This is a converse for formal integrality only, not for Sha infinitude; finite Sha may coexist with extra vanishing.

No cross-prime nonvanishing of either original moment pair is established. In particular the formula does not supply a new positive net product-formula budget, nor a proof that a chosen actual original moment is nonzero at unbounded study primes. The first and second goals remain open.

Sources: 93e06dda R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f), full proof and norm formula; 274cea031c4641c454e0e2bce3ab8303a756f57c §§1–4, full proof and exact native lattice; 920e34b3153e0e9ef6bb7343efe12867ded7485f, full proof and scope of preceding moment compression. No new external conjecture or Lean axiom is used.
