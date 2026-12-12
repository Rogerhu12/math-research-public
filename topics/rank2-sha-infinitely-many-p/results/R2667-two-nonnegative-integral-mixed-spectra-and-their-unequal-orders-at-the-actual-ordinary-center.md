# R2667 — Two nonnegative integral mixed spectra and their unequal orders at the actual ordinary center

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-nonnegative-integral-mixed-spectra-and-their-unequal-orders-at-the-actual-ordinary-center.md)。以下保留全部证明正文。

# Two nonnegative integral mixed spectra and their unequal orders at the actual ordinary center

Let $A:y^2=x^3+225$, $B:y^2=x^3+5625$, and use $K=\mathbf Q(\sqrt{-3})$ and the sufficiently large split ordinary study primes. At wild order $p^i$ put $h=i+1$. Denote by $P_E(\eta)$ the actual unstabilized toric sum of the fixed integral definite test vector of $E$ at conductor $p^h$, using the compatible Gross representatives, and by $c_{\eta,E}$ the actual Robert Fourier coefficient in the common complex frames. Put
$$
 X_\eta=-J^2p^{-h}c_{\eta,A}c_{\eta^{-1},B},\qquad
 k_\eta=2-\eta(g)-\eta(g)^{-1} .
$$
There is one positive rational number $r$ independent of $p,i,\eta$ for which
$$
 X_\eta X_{\eta^{-1}}=r^2(P_A(\eta)P_B(\eta))^2 .
$$
The two explicit numbers
$$
 Y_\eta^\pm=X_\eta+X_{\eta^{-1}}\ \pm\ 2rP_A(\eta)P_B(\eta)         \tag{1}
$$
are algebraic integers in $\mathbf Q(\mu_{p^i})^+$ and nonnegative at every real embedding. Their primitive traces satisfy
$$
 D_{p,i}^\pm=\sum_{\operatorname{ord}(\eta)=p^i}\frac{Y_\eta^\pm}{k_\eta}
   \in p^{i-1}\mathbf Z_{\ge0},\qquad
 D_{p,i}^++D_{p,i}^-=4D_{p,i},                                     \tag{2}
$$
where $D_{p,i}$ is the [mixed Robert trace](../notes/2026-12-12-denominator-free-positive-integer-traces-of-the-mixed-robert-product-recover-the-original-ordinary-central-derivative.md). The two signs give distinct orders at the original ordinary center, allowing an identically zero branch.

For each $p$, one sign has exactly the same central order and leading-coefficient valuation as the original mixed branch before division by $k$. The other gains at least two orders; when finite its gain is twice an odd integer. In particular if the genuine unary derivative is nonzero, precisely one sign gives zero mass after division by $k$ and the other gives mass of valuation $2v_p(U_A'(0))$. The sign assertion remains an assertion about the analytic orders when the derivative is zero.

## The global square and its rational sign choices

Use the primitive Robert formula in [the exterior-independent derivative](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md) and [Burungale–He–Kobayashi–Ota, Theorem 3.12 and Proposition 4.3](https://arxiv.org/html/2408.13932v3#S3). At a nontrivial primitive native character the back edge in the stabilized test vector sums to zero. The toric formula for $p^{-h}P_E(\eta)^2$ involves the two complex Hecke central values for $\eta$ and $\eta^{-1}$: conjugating the ideal variable switches the two CM characters of the rational elliptic curve. The fixed primes $2,3,5$ are inert or ramified in $K$, so there is no old split character phase; any omitted old local correction is fixed on the odd-order angular quotient. At $p$ the character is ramified, the automorphic representation unramified, and there is no surviving Euler factor. All fixed complex and Robert period factors are therefore independent of $p,i,\eta$. Both curves have root number $+1$. In these frames $P_E(\eta)^2$ is real and nonnegative; $P_E(\eta)$ is consequently real, and equality $P_E(\eta^{-1})=P_E(\eta)$ also follows by conjugating its integral class sum. The Robert phase is the same purely imaginary phase on the two curves.

In particular for $E=A,B$ there is a fixed positive constant $q_E$ with
$$
        -J^2p^{-h}c_{\eta,E}c_{\eta^{-1},E}=q_E P_E(\eta)^2 .
$$
Use a nonzero primitive orbit to see $q_E\in\mathbf Q$: both sides before taking their ratio descend to $K(\mu_{p^i})$, and the primitive Galois conjugates over $K$ have the same constant ratio. It is real. Nonvanishing at all $i\ge2$ is supplied by [the genuine cubed-conductor result](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md). Multiplying the two identities gives $X_\eta X_{\eta^{-1}}=q_Aq_B(P_AP_B)^2$.

Here is an independent way to see the relative square class. Write $\beta=\alpha_A\alpha_B$ for the product of the ordinary roots and let $\vartheta_E$ be the [ordinary stabilized toric measure](../notes/2026-12-12-one-unstabilized-integer-cm-orbit-recovers-every-native-ordinary-taylor-coefficient-with-logarithmic-precision-loss.md) of its fixed vector. At the primitive tests $\vartheta_E(\eta)=\alpha_E^{-h}P_E(\eta)$. Thus $\vartheta_E^*=\vartheta_E$, where star means angular inversion. Let $F$ be the integral branch with $F(\eta)=\beta^{-h}X_\eta$ in the mixed Robert theorem. It has coefficients in $\mathbf Z_p$. Indeed they initially lie in the completed unramified integers. Each primitive specialization lies in $\mathbf Q_p(\mu_{p^i})$ since $X_\eta\in K(\mu_{p^i})$ and the marked $K$ embeds in $\mathbf Q_p$. Unramified Frobenius extended to fix the $p$-power roots of unity fixes all these values. A nonzero bounded integral power series over the unramified discrete valuation ring has finitely many zeros on the open disk by Weierstrass preparation. Consequently Frobenius fixes the series, giving the descent. The same uniqueness justifies the star identity above and now gives
$$
              FF^*=q_Aq_B(\vartheta_A\vartheta_B)^2 .               \tag{3}
$$
The exact central order of $F$ is even: it is twice the order of the physical target unary series since the reference is a unit. It is finite since the primitive cubed-conductor layer is nonzero. Equating the first nonzero coefficients in (3) proves $q_Aq_B\in\mathbf Q_p^{\times2}$ at every sufficiently large split $p$. By Chebotarev the quadratic field of its square root must be contained in $K$ (otherwise there are split primes of $K$ inert in that field). Its positive rational square class therefore is trivial because $K$ is imaginary quadratic. This proves that $r=\sqrt{q_Aq_B}$ is positive rational.

## Positivity, integrality and the two central orders

The actual $X_\eta$ is real in $K(\mu_{p^i})$, integral away from $p$ by $J$, and integral at the marked place by the mixed comparison. All its cyclotomic conjugates have the same property, and complex conjugation interchanges the two study places and fixes this real element. Thus it is an algebraic integer. The element $rP_AP_B$ is integral as well since its square is $X_\eta X_{\eta^{-1}}$. The involution $\eta\mapsto\eta^{-1}$ fixes each expression (1); together with reality this puts it in the real cyclotomic field. Nonnegativity at every embedding follows from $X_\eta,X_{\eta^{-1}}\ge0$ and the arithmetic-geometric mean inequality, with both signs of the actual real $P_AP_B$ allowed.

Write $G=r\vartheta_A\vartheta_B$ and $K_0(T)=-T^2/(1+T)$, so $K_0(\eta)=k_\eta$. The two bounded integral measures with series
$$
           H_\pm=(F+F^*\pm2G)/K_0
$$
have primitive evaluations $\beta^{-h}Y_\eta^\pm/k_\eta$. For sufficiently large $p$, $r$ is a unit; the division is integral since all three numerators separately have order at least two. The finite Fourier identity and its consecutive difference give the divisibility in (2), just as for the mixed Robert trace. Rationality follows from summation over the real cyclotomic conjugates, and integrality away from $p$ from the unit denominator $k_\eta$ there. Their sum is the stated multiple of the original primitive trace by inversion of $\eta$.

Put $d=\operatorname{ord}_T F$ and work over $\mathbf Q_p$ in the local ring at zero. By (3) the ratio $w=F/G$ is a unit in the formal power series ring with $ww^*=1$. Set $\varepsilon=w(0)\in\{1,-1\}$. Then
$$
 F+F^*+2\varepsilon G=G(w+\varepsilon)^2/w,\qquad
 F+F^*-2\varepsilon G=G(w-\varepsilon)^2/w .
$$
The former has order $d$ and leading coefficient four times that of $F$. If $w$ is constant, the latter is identically zero. Otherwise write $w(e^s-1)/\varepsilon=1+as^m+\cdots$ with $a\ne0$. Its value at $-s$ is its inverse, so $m$ is odd. The latter order is therefore exactly $d+2m$. Division by $K_0$ subtracts two from the finite orders and proves the central assertions, including the unit factor four at sufficiently large $p$.

The rational integer Frobenius weights of [the fixed abelian surface](../notes/2026-12-12-one-fixed-abelian-surface-supplies-positive-integral-frobenius-weights-for-the-unshifted-ordinary-derivative-at-every-split-prime.md) apply without alteration to both $D_{p,i}^\pm$. Thus on the sign with the higher order the finite convolutions are always divisible by $p^n$. On the other sign their truncated valuations are $\min(n,2v_p(U_A'(0)))$. This distinguishes two true nonnegative spectra even if the leading mass vanishes; obtaining a surviving mass for infinitely many different study primes remains open.
