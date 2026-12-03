# R14 — The dyadic involution and a single primitive five-division translate of both minimal marked units

**已证明；中间进展。** 以下保持两条原曲线的最小标记单位，未证明无限素数处的原中央低阶非零。

Let $I=\mathbf Q(i)$, $\lambda=(1+i)^3=-2+2i$, $E_1:y^2=x^3-x$, $\beta>0$ the generator of the real periods of $dz_1=dx/(2y)$, and $d=137,219$. On $E_1$ put $v=y/x$, $t=-1/v$ and $Y=\bar\lambda t$. The finite functions $F_d(Y)$, $G_d(Y)$ and $R_d=F_d(Y)$ carry the original signs and marks in [the two complete marked sums, §§1–2](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and [the rational Coleman unit, (2)–(7)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). Specifically
$$
 P_b=\frac{\beta(1+\bar\lambda b)}{d\bar\lambda},\quad
 \gamma_b=\left(\frac{N(1+\bar\lambda b)}d\right),\quad
 u_b=v(P_b)/\bar\lambda,\qquad
 F_d(Y)=\prod_{\gamma_b\ne0}\left(\frac{1+u_bY}{1-u_bY}\right)^{\gamma_b},
 \quad d\log F_d=2G_d(Y)\,dY .
$$
All symbols $b$ range over $\mathbf Z[i]/d$ with the original multiplicities. In particular $F_d(0)=1$ and $F_d(-Y)=F_d(Y)^{-1}$. Here the prime-to-$p$ translation statements concern these same rational functions. Via their primitive Fourier comparison they also apply to the locally normalized original elliptic units. We keep $dz_1$ as the differential when evaluating a rational function on $E_1$; the Mellin functions $M_{R_d}$ use the earlier frame $Z=\bar\lambda z_1$.

## 1. The exact dyadic involution

Write $A=\beta/2=(1,0)$, $B=iA=(-1,0)$ and $T_0=A+B=(0,0)$. The coordinates of $A$ are also seen directly on the real identity component of $E_1$: it contains precisely one nonidentity point of order two, namely $(1,0)$. Translation by $T_0$ followed by negation is the deck involution of $v$. A single factor of $R_d$ has zeros $P_b,T_0-P_b$ and poles $-P_b,T_0+P_b$ before multiplication by its exponent $\gamma_b$. Indeed that factor equals $(v-v(P_b))/(v+v(P_b))$. The first two marks have dyadic numerator class $1\bmod\bar\lambda$ and equal Jacobi signs. Negation produces the distinct dyadic class $-1$. This is the full marked divisor, including repeats.

Under translation by $A$, the positive dyadic numerator becomes $1+d\bar\lambda/2\equiv-i\bmod\bar\lambda$, since $\bar\lambda/2=-1-i$ and $d$ is odd. The odd numerator is unchanged modulo $d$. The pullback $[i]^*R_d$ has positive numerator class $-i\bmod\bar\lambda$ as well. Its odd numerators are multiplied by $-i$, which permutes all invertible residues and preserves every Jacobi sign. The two translated multisets of positive marks therefore agree by the Chinese remainder theorem, with unchanged multiplicities. The same holds for the negative marks, as $A=-A$. It follows that $\tau_A^*R_d$ and $[i]^*R_d$ have the same divisor, where $\tau_T(P)=P+T$.

At $A$ the coordinate $Y$ has a pole. The sum $\sum_b\gamma_b$ is zero because $1+\bar\lambda b$ runs over all residues modulo $d$, and the norm-Jacobi character on the units is nontrivial at an odd prime factor (the finite residue-field norm is onto, including at the inert prime $3$). Hence $F_d(\infty)=1$. Evaluating the quotient of the two functions at $O$ now gives the exact identity $\tau_A^*R_d=[i]^*R_d$. For $P=(x,y)$ the addition law gives
$$
 x(P+A)=(x+1)/(x-1),\qquad y(P+A)=-2y/(x-1)^2,\qquad
 v(P+A)=-2/v(P).
$$
Also $v(iP)=-iv(P)$ and $\bar\lambda^2=8i$. Thus $Y(P+A)=-4i/Y(P)$, $Y(iP)=iY(P)$ and substitution into the preceding function identity gives
$$
 \boxed{\quad F_d(4/Y)=F_d(Y),\qquad
            -4Y^{-2}G_d(4/Y)=G_d(Y).\quad}                       \tag{1}
$$
In particular $F_d(Y)$ is rational in $Y+4/Y$ over its field of definition: this parameter has degree two and $Y\mapsto4/Y$ is its nontrivial deck transformation. There is no pole of $G_d$ at $Y=\pm2$. In fact its poles arise only from the indicated marks of odd annihilator $d$. On the other hand $Y=\pm2$ makes $(dt/dz_1)^2=1+4t^4=1-Y^4/16$ vanish, hence gives a ramification point of $v$ with $2P=T_0$. Such a point has $2$-power order. Equation (1) then gives $G_d(2)=G_d(-2)=0$. Define
$$
 A_d(Y)=\tfrac12(G_d(Y)+G_d(iY)),\qquad
 B_d(Y)=\tfrac12(G_d(Y)-G_d(iY)).
$$
Since $G_d$ is even, (1) gives
$$
 A_d(4/Y)=-Y^2 B_d(Y)/4,\qquad B_d(4/Y)=-Y^2 A_d(Y)/4.          \tag{2}
$$
The two marked parts account for the powers $0$ and $2$ modulo $4$, respectively. This swaps their expansions at zero and infinity on the rational $Y$-line.

## 2. The four nonzero five-division shifts collapse to one projected translate

Use the additive notation $[R]$ in the tensor product of the multiplicative group of nonzero rational functions with $I$, over an algebraic closure of the coefficient field sufficient for the translated functions. Integral multiples before tensoring are genuine powers of functions, and logarithmic differentiation extends linearly. Define
$$
          e=\tfrac14\sum_{\delta\in\mu_4}\delta^{-1}[\delta]^*
$$
on this tensor space. Then $[\delta]^*e=e[\delta]^*=\delta e$. Set $\alpha=-1+2i$, of norm $5$, with $\alpha\equiv1\bmod\bar\lambda$. The same facts hold for $\bar\alpha$. For either endomorphism let $\epsilon_{137}=-1$, $\epsilon_{219}=+1$. Indeed the sign on the marked norm is $(5/d)$, with $(5/137)=-1$ and $(5/219)=(5/3)(5/73)=+1$ by quadratic reciprocity. The exact Gaussian distribution of the marked unit, formula (7) in the cited rational-unit result, gives $\operatorname{Norm}_{[\alpha]}R_d=R_d^{\epsilon_d}$. Concretely the pushforward permutes the complete primitive numerator orbit with this sign, and the constant is fixed by evaluating at $O$ and pairing the four nonzero kernel points by negation. No five-division point meets the original tame divisor.

Pull back this norm identity by $[\alpha]$. It states
$$
                 \sum_{T\in E_1[\alpha]}\tau_T^*[R_d]
                           =\epsilon_d[\alpha]^*[R_d].
$$
The sum operator commutes with multiplication by $\mu_4$, which permutes the kernel. On the four nonzero points $\mu_4$ acts transitively because its reduction is all of $(\mathbf Z[i]/\alpha)^\times=\mathbf F_5^\times$. For such $T$ the conjugation identity $(\tau_{\delta T})^*=[\delta^{-1}]^*\tau_T^*[\delta]^*$ gives $e\tau_{\delta T}^*e=e\tau_T^*e$. Multiplying the norm equality by $e$, also inserting $e$ on its commuting side, therefore proves, individually for every nonzero $T\in E_1[\alpha]$,
$$
 \boxed{\quad 4e\tau_T^*e[R_d]
                 =(\epsilon_d[\alpha]^*-1)e[R_d].\quad}          \tag{3}
$$
It holds equally for $\bar\alpha$. The right side consists of actual norm-fixed functions tensored by Gaussian scalars. It commutes with $\operatorname{Norm}_{[-p]}$ for every sufficiently large inert $p$: pullback by the prime-to-$p$ isogeny $[\alpha]$ commutes with that norm since $[\alpha]$ permutes $E_1[p]$, and the same holds for the Gaussian units in $e$. Thus the single *doubly projected* translate on the left of (3) is an actual norm-fixed vector. This assertion does not require each unprojected translate to be norm-fixed separately.

In the common Fourier kernel set $N=p^2-1$ and take the actual weight-one tame branch. There $e$ acts identically. By pullback on the moments at $n=1+Nm$ and analytic interpolation, $[\alpha]^*$ acts on the Mellin function by $\alpha\exp(U\log(\alpha^N))$. Consequently (3) gives
$$
 4M_{e\tau_T^*e[R_d]}(U)=
        \{\epsilon_d\alpha\exp(U\log(\alpha^N))-1\}\,M_{R_d}(U).   \tag{4}
$$
For $\alpha=-1+2i$ the two constant coefficients of the bracket are $-2i$ and $-2+2i$, respectively. For $\bar\alpha$ they are the conjugates. These are units at every odd prime. Since $\alpha^N\in1+p\mathcal O_\Phi$, the bracket is an analytic unit on the entire closed unit weight disk. In particular the single projected translate preserves the local zero order and leading valuation at every $U\in\mathbf Z_p$.

## 3. A fixed common zero factor in the individual original marked rows

Define the meromorphic function on $E_1$
$$
       H_d=\frac{d\log(e[R_d])}{dz_1}
            =\tfrac14\sum_{\delta\in\mu_4}
                    \left(\frac{d\log R_d}{dz_1}\right)\circ[\delta].
$$
It is $\mu_4$-invariant. One has $H_d(O)=0$ in characteristic zero: $G_d(0)=0$ for each full marked orbit by [the weight-one marked sum and central vanishing](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md), and $d\log R_d=2G_d(Y)\,dY$. Apply the additive evaluation $a(F)=(d\log F/dz_1)(O)$ to (3). It satisfies $a(eF)=a(F)$ and $a([\alpha]^*F)=\alpha a(F)$. The invariant differential is unchanged by translation. Therefore
$$
 4H_d(T)=(\epsilon_d\alpha-1)H_d(O)=0
$$
at each nonzero point in either kernel. These evaluations are regular: the poles of $d\log R_d$ are contained in its tame zeros and poles, all with odd annihilator $d$, even after rotation by units.

The two four-element sets are disjoint, since their Gaussian annihilators are coprime. If $T$ belongs to either one, $[2]T=[\pm i]T$, as is seen modulo the corresponding Gaussian prime. Hence $x([2]T)=-x(T)$. The duplication expression $(x^2+1)^2/(4x(x^2-1))$ gives
$$
                           5x^4-2x^2+1=0.                         \tag{5}
$$
Its four distinct roots have $x\ne0,\pm1$ and each has two points over it, so the eight points already obtained exhaust this locus. In particular the rational function $H_d$ on the quotient by $\mu_4$, with coordinate $X=x^2$, has numerator divisible by $5X^2-2X+1$ after cancellation of common numerator and denominator factors.

We now express the common factor in the actual $Y$ of the marked rows. Writing $Y'=dY/dz_1$, one has $Y'(iP)=Y'(P)$ since $Y(iP)=iY(P)$. The displayed average defining $H_d$ and the evenness of $G_d$ give
$$
             H_d(P)=Y'(P)\{G_d(Y(P))+G_d(iY(P))\}.
$$
Here $(Y')^2=\bar\lambda^2(1-Y^4/16)$. Also $Y^4=-64X/(X-1)^2$. Substituting the two distinct roots $X=(1\pm2i)/5$ of (5) gives $Y^4=16\mp32i$, where $Y'$ is nonzero. For each of the two values of $Y^4$, multiplication of the original point by $\mu_4$ supplies all four distinct $Y$ roots. None is a pole of $G_d(Y)$ or $G_d(iY)$: its degree-two $Y$-fiber consists of $T,T_0-T$, with odd part of order five, and rotation by $i$ preserves that odd order. No point in such a fiber has the original odd annihilator $d$. Thus, in the reduced numerator over the field of definition,
$$
 \boxed{\quad Y^8-32Y^4+1280\ \mid\
         \operatorname{num}\{G_d(Y)+G_d(iY)\}
                     \qquad(d=137,219).\quad}                    \tag{6}
$$
The eight roots in (6) are distinct. The series $W(Y)$ of the marked comparison depends only on $Y^4$. All weights $n\equiv1\bmod4$ therefore read the part $A_d(Y)$ in $[Y^{n-1}]G_d(Y)W(Y)^n$, including the whole original inert weight-one tame branch. Equations (1)–(6) are geometric identities on the specified functions. A common zero factor of the rational input in (6) and the unit comparison in (4) give no upper bound for the common Mellin zero order at the arithmetic weight.