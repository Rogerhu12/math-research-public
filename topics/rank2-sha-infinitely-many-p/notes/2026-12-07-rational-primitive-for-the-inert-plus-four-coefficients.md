# A rational parameter for the four coefficients of the original inert plus function

Keep the hypotheses and normalization of the [four-coefficient formula](2026-12-07-four-native-coefficients-for-the-inert-plus-quadratic-term.md). In particular $p\ge5$ is inert in the CM field, $E$ has good reduction, $q=p^2$, $M=q-1$, and the rational function $G=G_{\rm native}$ is marked by the original finite character. Write $k=\mathbf F_q$, enlarging the residue field if needed for a particular presentation. The reduced curve has short equation $y^2=f(x)=x^3+Ax+B$ and invariant differential $\omega=dx/(2y)$. For $K=\mathbf Q(i)$ or $\mathbf Q(\sqrt{-3})$ let $w=4$ or $6$ respectively. Assume the rank lower bound two used in the four-coefficient formula.

The original first digit can be computed on the special fiber, without constructing a strict Lubin–Tate coordinate or lifting rational coefficients to characteristic zero. Write $N=(2p+1)M$. In the coordinate algebra of $E[p^2]$ over $k$, let $e_\Delta$ be the normalized sum of pullbacks by the Teichmüller subgroup $\Delta\subset(\mathcal O_K/p^2)^\times$ of order $M$. Put
$$
 R=\frac{1}{2y^p}\sum_{n\ne p-1}
    \frac{[X^n]f(X)^{(p-1)/2}}{n+1}\,x^{n+1}.
 \tag{1}
$$
Only terms with nonzero numerator are included. This is a rational parameter at $O$, with poles supported on the three fixed nonidentity points of $E[2]$. Write
$$
 H_j=[R^{jM}]\,e_\Delta G\qquad (jM\le N).
$$
Then the scalar in the four-coefficient formula is exactly
$$
 B_p=H_{2p+1}+2H_{p+2}+H_3+2H_2.                     \tag{2}
$$
Thus the previous normalization of $[T^2]L_p^+(E,T)\bmod p$ applies unchanged to (2). The order of the finite group scheme and the four coefficient indices still vary with $p$.

## The available rational primitive

Put $c_n=[X^n]f(X)^{(p-1)/2}$. Its degree is $3(p-1)/2<2p-1$, and $c_{p-1}=0$ by supersingularity. For the latter, apply the Cartier operator to $dx/(2y)=f(x)^{(p-1)/2}dx/(2y^p)$: exactly the monomial $x^{p-1}dx$ can survive, while Cartier kills the invariant differential of a supersingular elliptic curve. Formula (1) therefore makes sense. Differentiation gives $dR=\omega$. At $O$ the numerator's top-degree term is $x^{(3p-1)/2}/((3p-1)/2)$; together with the factor $1/(2y^p)$ this gives $R\sim -x/y$. Consequently it is a strict local parameter there. Its other possible poles are where $y=0$.

For each $\nu\in\mu_w$, the CM automorphism on our model acts by $(x,y)\mapsto(\nu^{-2}x,\nu^{-3}y)$. A nonzero $c_n$ satisfies $\nu^{-2n}=\nu^{-3(p-1)}$, as follows by substitution in $f(X)^{(p-1)/2}$. Hence $[\nu]^*R=\nu R$ globally.

## Coefficients under a change of primitive

Let $Y$ denote the true strict Lubin–Tate coordinate over the local unramified base, reduced modulo $p$. Its invariant differential reduces to $dY$: the equation $\ell(Y^q-pY)=-p\ell(Y)$ gives $\ell'(Y)=(1-pY^{q-1})\ell'(Y^q-pY)$ and $\ell'(Y)\equiv\ell'(Y^q)\equiv1\bmod p$. The tame projector selects the series
$$
 F(Y)=e_\Delta G(Y)=\sum_{j\ge0} h_jY^{jM}.
$$
By the two proved lower-order identities in the preceding note,
$$
 h_1=0,\qquad h_{p+1}+h_2=0.                         \tag{3}
$$
Every strict primitive of $\omega$ regular at $O$ with value zero has the shape $R=Y(1+e(Y))$, $e(Y)=\sum_{d\ge1}a_dY^{pd-1}$. For (1), equivariance under $\mu_w$ gives $a_d=0$ unless $pd\equiv1\bmod w$. Since $p\equiv-1\bmod w$ and $w\ge4$, the first possible $d$ is $w-1\ge3$. Thus $\operatorname{ord}_Y(e)\ge3p-1$ and $\operatorname{ord}_Y(e^q)>N$.

The identity $dR=dY$ converts each coefficient to an ordinary residue. For $l\in\{2,3,p+2,2p+1\}$ and $lM\le N$, it gives
$$
 H_l=\sum_{j=0}^l h_j[Y^{(l-j)M}]
        (1+e)^{l-1}(1+e^q)^{-l}.
 \tag{4}
$$
The constant term $h_0$ contributes zero when $l>0$, as is also immediate from the expansion in $R$. We may discard the factor $(1+e^q)^{-l}$ to this precision. In $(1+e)^{l-1}$ the four numerators are $1+e$, $1+2e+e^2$, $(1+e)(1+e^p)$ and $1+2e^p+e^{2p}$ respectively. Since the exponents in $e$ are $-1\bmod p$, and its least exponent exceeds $2p$, (3) gives the following entire list of contributions:
$$
 \begin{aligned}
 H_2&=h_2,\\
 H_3&=h_3+2a_p h_2,\\
 H_{p+2}&=h_{p+2}+a_p h_{p+1}+a_p^p h_2,\\
 H_{2p+1}&=h_{2p+1}+2a_p^p h_{p+1}.
 \end{aligned}                                                    \tag{5}
$$
In detail, a term $e$ can contribute to $(l-j)M$ only if $l-j\equiv1\bmod p$. For $l=p+2$, this leaves $j=p+1$ after $h_1=0$; then only $[Y^M]e=a_p$ contributes, because $\operatorname{ord}(e^{p+1})>M$. A term $e^p$ requires $p\mid l-j$; for the last two rows the remaining $j$ is respectively $2$ and $p+1$, and $[Y^{pM}]e^p=a_p^p$. For $e^{2p}$ in the last row, $[Y^{pM}]e^{2p}=([Y^M]e^2)^p=0$ by the exponent modulo $p$. The lower rows follow by the same degree test directly. Adding (5) with weights $1,2,1,2$ in descending order cancels the correction $2(a_p+a_p^p)(h_2+h_{p+1})$. This proves (2).

## Working on the finite group scheme

The special-fiber equality $[-p]=\operatorname{Frob}_{p^2}$ on $E$ gives $[p^2]=\operatorname{Frob}_{p^4}$, with the usual identifications for the model over $\mathbf F_p$. Hence $E[p^2]$ is supported at $O$ and its coordinate algebra is $k[[R]]/(R^{q^2})$. Here $N<q^2$. All terms required by (2) can therefore be computed in this algebra or further truncated at $R^{N+1}$.

For $t\in\mathbf F_q^\times$, choose any $b\in\mathcal O_K$ lifting it. The residue class of $b^q$ modulo $p^2$ is its multiplicative Teichmüller lift: the factor in $1+p\mathcal O_K/p^2$ is killed by the $q$th power, and $q\equiv1\bmod M$. The CM endomorphism $[b^q]$ on $E[p^2]$ is consequently independent of $b$. Its pullback is determined by the algebraic group law and the given CM action after good reduction. Thus explicitly
$$
 e_\Delta G=M^{-1}\sum_{t\in\mathbf F_q^\times}[b_t^q]^*G
 \pmod {R^{N+1}}.
$$
The projection in this equation is part of the formula. The proof of (5) uses the absence of exponents outside $M\mathbf Z$ in $F$.

A [finite-field certificate](../scripts/certify_inert_rational_primitive_four_coefficients.mjs) independently inverts a strict primitive, composes polynomials and tests the four coefficients for $p=5,7,11$. It includes a nonzero $[Y^p]R$ as a sensitivity check. In the latter case, with $a=a_1$, the two additional entries in row three are $a^{p+1}h_{p+1}-2a^{p+q}h_2$, and in row four the additional entry is $-2a^{p+q}h_{p+1}$. Indeed the missing numerator term is $[Y^M]e^{p+1}=a^{p+1}$; the denominator contributes only the minimal-degree cross term $e^pe^q$ at $pM$, with the displayed multipliers. This gives $-2a^p(a+a^q)h_2$ for the total correction when (3) holds. Formula (1) always has $a=0$. The certificate tests a formal identity and involves no search over curves or primes.
