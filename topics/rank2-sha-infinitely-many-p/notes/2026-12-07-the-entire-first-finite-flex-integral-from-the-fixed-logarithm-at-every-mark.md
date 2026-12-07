# The entire first finite flex integral from a fixed logarithm at every order-$74$ mark

Keep $p=6l-1>7$, $q=p^2$, $N=(p-2)/3$ and the whole finite binomial expression of [the true flex source](2026-12-07-a-finite-binomial-square-and-dilogarithm-for-the-true-flex-source.md). Write
$$
 T=(y-1)/(y+1),\quad P_n=4^{-n}T^{-n}(1-T)^{2n},\quad
 I_n=\sum_{i\ne0}[T^i]P_n\,T^i/i\quad (n<p).
$$
The first finite integral in that source is $I_N$. Put $A_k=(2/3)_k/k!$, $b=2N+1$, $M=(q-1)/3=pN+b$ and
$$
                       \lambda=4^N\,\overline{A_b/p}\ \in\mathbf F_p^\times .
$$
The numerator of $A_b$ has one multiple of $p$, since $2+3N=p$, and the denominator has none. Let $R=D^{p-2}x$, $K=-C_p^{-1}$, so $DR=-K$. With $\Phi=[-p]$ on the fixed elliptic curve, the following is an equality of rational functions on its special fibre:
$$
 \boxed{\displaystyle
 \overline{\frac{1}{p}\log\frac{T(\Phi P)}{T(P)^q}}
       =\frac{6R}{K x^q}-\lambda I_N(T)^p .}                       \tag{1}
$$
The logarithm means the usual integral first divided logarithm on the common good affine domain. The quotient reduces to $1$, since $\Phi$ is the $q$-power Frobenius, so the left side is also the reduction of the quotient minus one, divided by $p$.

In particular at every one of the actual characteristic-zero order-$74$ marks fixed by $\Phi$, including the original ray $p\equiv-1\bmod222$, there is the full evaluation
$$
 \boxed{\displaystyle
   \lambda I_N(T_X)^p
   = \frac{6\bar a_X^p}{K\bar x_X^q}
        -\overline{\frac{1-q}{p}\log_p T_X}.}                       \tag{2}
$$
Here $a_X$ is the canonical extension coordinate, $T_X=(y_X-1)/(y_X+1)$, and $T_X$ is a $p$-unit different from zero and infinity. For a general inert prime at the same marks the logarithm is $\log_p(T_{\Phi X}/T_X^q)/p$ instead. These formulas determine every first finite integral in the square on the original support; the separate $J(T_X)-J(1)$ term and the two divided derivatives of the whole expression remain.

## Proof on the degree-three quotient

Let $\Delta$ denote the left side of (1), $\partial=T\,d/dT$. Since the quotient by the cubic CM automorphism group $\mu_3$ has coordinate $T$ (it fixes $y$ and permutes the three choices of $x$), and $\Phi$ commutes with these automorphisms, $\Delta$ is rational in $T$. Its only possible special-fibre poles are at $0,\infty$: the simple zero/pole support of the flex unit is $\{\pm(0,1)\}$, and supersingular $\Phi$ fixes them and has no nonidentity geometric kernel. Inversion on the elliptic curve sends $T$ to $1/T$ and $\Delta$ to $-\Delta$. From $DT=6T/x$, one obtains
$$
             \partial\Delta=-x^{1-q}=-P_N^p P_b .
$$
The constant coefficient of $P_b$ is zero since $p\le2b<2p$ and $b<p$. Hence $\partial I_b=P_b$ and
$$
                      \Delta=-P_N^p I_b+B(T)^p                         \tag{3}
$$
for a rational $B$. We determine the entire undifferentiated $B$.

At the flex over $T=0$ take $w=T^{1/3}$ and the branch with $x=4^{1/3}w(1-w^3)^{-2/3}$, choosing the cubic root of $4$ in $\mathbf Z_p^\times$. In the parameter $s=-x/y$ at $O$, the series $f=[-p]_E$ has linear term $-ps$ and reduction $s^q$, since the square of geometric-coordinate Frobenius is $[-p]$. Thus $f$ and $g(s)=-ps+s^q$ both belong to $\mathcal F_{-p}$ over the integers of the unramified quadratic field. The one-variable case of [Lubin and Tate, Lemma 1 and (4)–(5), pp. 381–382](https://math.bu.edu/people/jsweinst/AWS/Files/LubinTateFormalCMinLocalFields.pdf) gives the integral intertwiner $[1]_{g,f}(s)=s+O(s^2)$, with linear coefficient exactly one. As $\eta/ds=1$ at $O$, this matches the Néron normalization. Translation from the flex then gives the strict elliptic parameter $Y$ normalized by the Néron differential, with $\Phi(Y)=-pY+Y^q$. Since $T$ has order three here, $T(Y)=cY^3 U(Y)$ for an integral invertible series $U$. In the divided logarithm the regular factors contribute no negative powers: $U(\Phi Y)/U(Y)^q$ is an integral unit with constant residue $1$ after the constant $c$ is removed. The only polar term after reduction is
$$
                  \tfrac3p\log(1-pY^{1-q})\equiv-3Y^{1-q}.
$$
Equivalently this calculation may use $(T(\Phi Y)/T(Y)^q-1)/p$ on the outer annulus. In particular the order of $\Delta$ as a Laurent polynomial in $T$ is at most $M$ at each end, so $B$ in (3) is a Laurent polynomial with exponents in $[-N,N]$.

Now $\eta=x\,d\log T/6$ gives the Néron log
$$
 z(w)=a_0\sum_{k\ge0}\frac{A_k}{3k+1}w^{3k+1},
                       \qquad a_0=4^{1/3}/2.
$$
The strict logarithm in $Y$ has linear term $Y$ and no further term through degree $q-1$. Thus $z(w)$ and $Y(w)$ agree through that degree and all displayed coefficients used below are integral. In characteristic $p$, $Y(w)^q=a_0^qw^q+O(w^{2q})$, and $\bar a_0^{1-q}=1$. Taking the negative powers in $-3Y/Y^q$ gives, for $1\le i\le N$,
$$
 [T^{-pi}]\Delta
       =-3\,\overline{\frac{A_{M-pi}}{p(p-3i)}} .                    \tag{4}
$$
The coefficient of $T^{-pi}$ in $P_N^p I_b$ is zero since $I_b$ has no constant term and its remaining exponents have absolute value $<p$.

For $0\le h\le N-1$ the elementary complete-block calculation is
$$
        A_{ph+b}/p\equiv (A_b/p)\,(4/3)_h/h!\pmod p .
$$
Indeed the exceptional numerator factors divided by $p$ are $1/3,1/3+1,\ldots,1/3+h$, and the corresponding complete denominator factors are $1,\ldots,h$. Each complete block of the remaining units has the same product in the numerator and denominator modulo $p$, and the final partial block is that in $A_b$. With $h=N-i$ one has $(4/3)_h/h!=(-1)^h\binom{2N}{h}$ modulo $p$. Equation (4) consequently gives
$$
             [T^{-i}]B=\lambda [T^{-i}]P_N/i
                         =-\lambda[T^{-i}]I_N .
$$
Oddness under $T\mapsto1/T$ fixes every remaining coefficient. Therefore $B=-\lambda I_N$.

Finally $I_b=-6R/(K x^{2p})$. The two sides have the same $\partial$-derivative because $DR=-K$ and $P_b=x^{1-2p}$. The right side is invariant under cubic units and is rational in $T$, with possible poles only at $0,\infty$, of order at most $b<p$. Indeed $R$ has pole of order $p$ at $O$ and a simple zero at each flex by $DR=-K$. Thus no nonconstant $p$th-power ambiguity occurs, and inversion kills the constant. Since $P_N=x^{2-p}$, (3) is (1). At the true marks $R(X)=a_X^p$ by the marked addition law, and $\Phi X=X$ on the stated ray. This proves (2).

## The actual square core on the whole extension

In fact $\lambda=C$. To see this directly, remove from $A_b$ the exceptional numerator $2+3N=p$ in the sequence $2+3j$, $0\le j\le2N$. The remaining residues pair as $-3j,3j$, $1\le j\le N$. Hence
$$
 \lambda=4^N(-1)^N(N!)^2/(3(2N+1)!),\qquad
 \lambda K=1/(3(2N+1))=-1\pmod p .
$$
Let $\mathcal B=u/x^p+I_N/6$, the entry actually squared in the finite binomial formula, and let $\iota$ denote the marked Atiyah substitution $x,y\mapsto x^p,y^p$, $u\mapsto R$. Equation (1) now gives on the full special fibre
$$
 \mathcal B^p=(u^p-R)/x^q+(K/6)\Delta,\qquad
 \iota(\mathcal B)=(K/6)\Delta,\qquad
 D\mathcal B=-K/x,\quad V\mathcal B=1/x^p .                          \tag{5}
$$
For the derivative use $DI_N/6=x^{1-p}-K/x$. In particular at every original mark fixed by $\Phi$ the complete core, including the extension coordinate, satisfies
$$
       \mathcal B(X,a_X)^p
                  =\frac K6\,\overline{(1-q)\log_p(T_X)/p}.          \tag{6}
$$
On the actual regularized strict arc $u=Z=(C R-Y)^{1/p}/C$ one has $u^p-R=K Y$. The same identity survives translation by each of the original marks because $u^p-R$ is additive and vanishes at their canonical lifts. Thus (5) is also an equality of the entire marked germs, with first term $K Y/x(P+X)^q$. Applying the [fixed connection identity](2026-12-07-four-derivatives-and-the-marked-fixed-connection-for-the-complete-lame-value.md) $-L_{\rm ell}\iota(F)=\iota(DF)$ to (5) gives $L_{\rm ell}\Delta=6/x^p$. This checks a full derivative as well as the marked value.
