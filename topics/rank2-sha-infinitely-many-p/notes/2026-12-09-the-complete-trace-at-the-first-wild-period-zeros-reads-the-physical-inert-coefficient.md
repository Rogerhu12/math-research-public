# The complete trace at the first wild period zeros reads the physical inert coefficient

For the curve with coefficient $225$, retain $v=xt^3$, $x=-4/27$, $\theta=v\,d/dv$, $W=(1-v)^{-1}$, the periods $A,K=tB$, and the six-term weight-one form $F_2=t^6 f_2(v)$ with $f_2(0)=1$. Put
$$
 R=\frac{f_2 W A}{B^2},\qquad C=\frac{W}{AB},\qquad
 \mathfrak P=C(3\theta+5)^{-1}R .
$$
At each sufficiently large inert prime $p$, set $h=(p+1)/3$, $n=h-2$, $M=ph$. Let $b$ be any of the $M$ zeros of $B$ with $v_p(b)=1/M$, and let $L=\mathbf Q_p(b)$. In an expression evaluated at $b$, $\theta$ acts on the indicated function before evaluation. Write
$$
 C_{\le n}(v)=\sum_{j=0}^n C_jv^j,\qquad
 D_p(v)=\sum_{j=0}^n \frac{C_jv^j}{p-3j}.
$$
Thus $D_p(0)=1/p$, and all its nonconstant coefficients are $p$-integral. For $\tau_p=-1/(35^2\,6!(-540)^{p-5} x^n)$ we prove the following complete field trace:
$$
 \tau_p N_p(0)^2\equiv
 -\operatorname{Tr}_{L/\mathbf Q_p}
 \left[\frac{3b^{-n} A^2}{W}
   \left(3D_p(2+\theta)(f_2A)-C_{\le n} f_2 A\right)(b)\right]
 \pmod p .
 \tag{1}
$$
The trace belongs to $\mathbf Z_p$, although the individual local terms can have denominators. The cancellation needed at its unique divided coefficient follows from the global Cartier image of the complete binary theta section.

## The field of the first zeros and its trace

By [the Newton edges and transverse calculations](2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md), the first face of $B$ joins $(0,0)$ to $(M,-1)$ and there are exactly $M$ simple zeros on this circle. A zero of valuation $1/M$ has ramification index divisible by $M$, and all its conjugates belong to this set. Consequently $L$ is totally ramified of degree $M$, the zeros form its full conjugacy class, and $b$ is a uniformizer. Let $D$ be its Eisenstein minimal polynomial. On the first closed disk $pB=uD$ with a nonvanishing analytic unit factor $u$ whose values on the first circle are units and satisfy $u\equiv p B_M\bmod\mathfrak m$. Indeed after scaling $v=\varpi w$, $\varpi^M=p$, the reduced series $B(\varpi w)$ has just the terms $1+(pB_M)w^M$. Weierstrass preparation gives the degree-$M$ monic factor in $w$ and a unit with constant nonzero reduction, and the monic factor is $\varpi^{-M}D(\varpi w)$. This argument does not assume separability of the initial polynomial in $w$.

The Wronskian gives $3b B'(b)=W(b)/A(b)$, and $A_h b^h$ is the unique dominant term of $A(b)$, with $v_p(A_h)=-1$. Hence for $v_L(b)=1$,
$$
             d_{L/\mathbf Q_p}=v_L(D'(b))=2M-h-1 .
 \tag{2}
$$
Here the ring of integers is $\mathbf Z_p[b]$ since the extension is totally ramified and $b$ is a uniformizer. For comparison, let
$$
 L_0(b)= \left[\frac{A^2}{W}(2+\theta)(f_2A)\right](b).
$$
This is the local residue of $Y\,dZ/Z^2$ divided by $3t^5$ on any of the three branches, for $Y=AF_2$, $Z=K/A$. It satisfies $v_L(p^3 L_0(b))=3h$. The trace ideal for a power of the maximal ideal, obtained by dualizing with the inverse different, gives
$$
 v_p\operatorname{Tr}(p^3b^s L_0(b))
       \ge\left\lfloor\frac{2M+2h-1+s}{M}\right\rfloor .
$$
There is equality for $s\equiv-2h\bmod M$: at this grade the induced map on successive quotients is surjective and each side has dimension one over $\mathbf F_p$. For example at $s=-2h$ the trace has valuation exactly one. This oriented weighted trace concerns $L_0$. The derivative of the weight in (1) is also needed for the physical coefficient.

## Cartier for the binary theta form

Write $\mathcal H_p(t)=d_p t J(v)$ for the Hasse invariant of $E_t:y^2=x^3+tx+1$ modulo $p$, normalized by $J(0)=1$. Thus $J$ is the Jacobi polynomial of degree $\lfloor p/12\rfloor$ for the lower period. Take $\kappa=\operatorname{KS}(\omega^2)$ for $\omega=dx/(2y)$, a fixed nonzero constant times $W\,dt$. On the marked cover one has
$$
 \operatorname{Cartier}\left(F_2\,\kappa/\mathcal H_p\right)
            =\epsilon\, F_2^p\,\kappa/\mathcal H_p
 \tag{3}
$$
for some unit $\epsilon$ in the residue field with the indicated semilinear transport.

Here the cusp calculation uses both indices. The [joint Mehler section, (3a) and (4)](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) has initial coefficients
$$
  b_0(k,l)=\mathbf 1_{k=l\bmod 2}\ c_{(k+l)/2}c_{(k-l)/2}.
$$
The terms outside the indicated parity are assigned zero. On the second variable the determinant-three transform first applies the integral transform with matrix $\left(\begin{smallmatrix}-1&0\\2&-1\end{smallmatrix}\right)$ and then evaluates the resulting unary series at $(\tau+2)/3$. Hence the cusp expansion is $\sum b(k,l)q_N^{e(3k^2+l^2)}$ with periodic coefficients, after enlarging the fixed level to make $e$ integral and incorporating the translation phases. This is the same $F_2$ as in [the oriented six-term identification](2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md). For inert $p$ prime to the fixed level and $e$, $p\mid3k^2+l^2$ implies $p\mid k,l$.

We check the transported vector. For arithmetic Frobenius $\sigma$ on the coefficient ring, the [symmetric theta generators of the full section](2026-12-09-fixed-coefficients-for-the-complete-marked-angle-and-its-oriented-eisenstein-square-at-every-inert-prime.md) give $\sigma^2(c_i)=\lambda c_{pi}$ for a common unit. This gives the same projective identity for $b_0$. It is preserved by the integral change of theta basis: the finite matrices for the generators of the metaplectic action are Fourier matrices with bilinear exponents and diagonal matrices with quadratic exponents. On their prime-to-$p$ roots of unity $\sigma^2$ raises to the $p^2$th power. This is simultaneous multiplication of both matrix indices by $p$, up to the common normalization of a Fourier matrix. Products preserve this identity by permuting the intermediate indices modulo the finite level. The remaining shift in $(\tau+2)/3$ gives another quadratic phase and the dilated exponent is already included in $3k^2+l^2$. Half-characteristics may equivalently be represented as residue classes at a doubled level in this argument. Thus $\sigma^{-2}b(pk,pl)$ is proportional to $b(k,l)$, with a unit common to the entire vector.

For clarity, if the algebraic differential in the Tate frame is $g\,du/u$, then the marked weight-one coefficient is $g^{-1}$ times this binary series and $\kappa=g^2 dq/q$. The canonical isogeny multiplier $\mu=\Phi^*g/g$ reduces to $\mathcal H_p^{-1}$. Taking the full trace of $\mu F_2\kappa$ extracts the exponents divisible by $p$ and divides those exponents by $p$, with inverse Frobenius on coefficients. The surviving two indices are both divisible by $p$, and the result is $\mu\,\Phi^*F'_2\,\kappa$, with $F'_2$ the transformed section. This is the weight-one instance of the [Tate and Igusa differential calculation](2026-12-09-the-full-cartier-image-of-the-marked-unary-theta-form-and-its-canonical-isogeny-through-the-first-divided-coefficient.md). The cusp equality gives the equality on the marked ordinary component by the expansion principle, hence on its meromorphic function field after reduction. The transformed section is projectively the original by the preceding calculation. This proves (3). Passing to $v=xt^3$, the input and output of (3) are proportional to
$$
         v\, f_2 W\,dv/J,\qquad v^{2p-1} f_2^p W\,dv/J ,
$$
respectively. The nonzero constants have no effect on the following complete initial string:
$$
       [v^{lp-2}](f_2 W/J)=0\pmod p\qquad(1\le l<2p).
 \tag{4}
$$
The next coefficient, with $l=2p$, is a unit. These are statements for the full marked form, including the regular part of its Cartier image.

## The exterior Laurent coefficient through its first carry

Let $r_i^{\mathrm{out}}$ be the coefficient of $v^i$ in the Laurent expansion of $R$ on a circle with $v_p(v)=1/(8M)$. For large $p$, the $M$-term of $B$ dominates there and there is no intervening zero between this circle and the first zeros. Indeed all coefficients of $B$ with index below its next negative level $p^4$ lose at most one, and the logarithmic coefficient bound in the Newton-edge proof deals with all subsequent indices (the minimum possible index at that next level is $(p^4-1)/3$). On the same circle the $h$-term of $A$ is dominant. The Laurent Gauss valuation of $R$ is therefore $1+(h-2M)/(8M)$. It follows by the coefficient inequality and rationality that
$$
 r_i^{\mathrm{out}}\in p\mathbf Z_p\qquad(0\le i\le n).
 \tag{5}
$$

At $i=n$ there is one more factor:
$$
                       r_n^{\mathrm{out}}\in p^2\mathbf Z_p .
 \tag{6}
$$
To prove this, truncate $pA,pB$ at $8M$ and reduce their coefficients modulo $p$. Call lifts of the resulting polynomials $v^h A_*,v^M B_*$, where $A_*(0),B_*(0)$ are units. On the stated circle the difference from each original series has Gauss valuation at least $3/4$: the coefficients through $8M$ differ by multiples of $p$, and the subsequent terms have Gauss valuation at least $3/4$ by the raw prime-power bounds. Explicitly a second negative level for $A$ or $B$ can first occur at index at least $(p^3-1)/3$, while beyond this point the entire loss is at most $\log_p(12i+12)$. Replacing $(pA)/(pB)^2$ by $v^{h-2M} A_*/B_*^2$ therefore makes an error of Gauss valuation at least $3/8$; the denominator $pB$ and its approximation both have Gauss valuation $1/8$. Since $n/(8M)<3/8$, the coefficient of this error at $n$ vanishes modulo $p$, including the integral factor $f_2 W$.

In the relevant window the reduced polynomials have the forms
$$
             A_*(v)=J(v)a(v^p),\qquad B_*(v)=J(v)d(v^p)
 \quad\bmod (p,v^{2M+n+1})
 \tag{7}
$$
with $d(0)\ne0$. Here is a coefficient proof of the asserted precision. Both shifted reduced series satisfy the $B$ hypergeometric recurrence modulo $p$, since shifting the $A$ equation by $h\equiv1/3\bmod p$ gives the $B$ equation, and shifting the $B$ equation by $M\equiv0\bmod p$ preserves it. The earlier coefficients of $pA$ below $h$ and $pB$ below $M$ are zero modulo $p$. In each block of $p$ indices, starting with its coefficient of residue zero, the recurrence gives the Jacobi coefficients and then zero after the first vanishing numerator, up to the second denominator resonance at index congruent to $(2p-1)/3$. After that resonance no numerator vanishes before the next block. At the next index of residue zero the denominator vanishes while the numerator is a unit. Since the actual coefficients of both shifted series are integral through that next index, their preceding terminal coefficient must be zero. Running the invertible tail backwards kills the entire second segment. This proves (7), including the last block needed, because $8M$ exceeds $M+2M+n+p$. The normalized Jacobi coefficients here are exactly those of the Hasse polynomial $J$ by the lower-period formula.

Consequently (5), after division by $p$ at $i=n$, reads
$$
 r_n^{\mathrm{out}}/p
    \equiv [v^{2M-2}]\frac{f_2 W}{J(v)}
                    \frac{a(v^p)}{d(v^p)^2}\pmod p .
$$
Every contributing index of the first factor is $lp-2$ with $1\le l\le2h$. Since $2h<2p$, (4) proves (6). This is the cancellation on the entire first exterior annulus.

## Assembly of the original coefficient

For a polynomial $Q$ define $\rho(Q)$ to be the residue at $b$ of $Q(v)v^{-n-1}R(v)\,dv$. The residue on the outside circle minus the one at the center is the sum of the residues of the poles in between. In this situation it follows directly by subtracting the finite principal parts at the $M$ simple zeros of $B$ (the poles of $R$ have order at most two) and comparing Laurent expansions of each principal part inside and outside its circle. In particular
$$
 \operatorname{Tr}\rho(v^j)=r_{n-j}^{\mathrm{out}}-R_{n-j},
                 \qquad 0\le j\le n .
$$
The only nonintegral coefficient of $D_p$ is its constant. Equation (5) kills the exterior contributions from $j>0$ modulo $p$ and (6) kills the one divided by $p$. It follows that
$$
 \operatorname{Tr}\rho(D_p)\equiv
 -\sum_{j=0}^n C_j\,\frac{R_{n-j}}{3(n-j)+5}
 =-\mathfrak P_n \equiv-\tau_p N_p(0)^2\pmod p .
$$
This also proves integrality of the trace. Finally $t^4 R\,dt=Y\,dZ/Z^2$ and $dv/dt=3v/t$. Differentiating the full weight in the parameter $Z$ at its simple zero gives
$$
 \rho(Q)=\frac{3 b^{-n}A(b)^2}{W(b)}
          \left[(1-3n+3\theta)(Qf_2A)\right](b).
$$
Use $3n+5=p$ and $(p-3\theta)D_p=C_{\le n}$ to obtain (1). This step retains the derivative of the weight as well as the original double pole. The trace in (1) can still vanish. The computation identifies the first carry on the exterior annulus and the weighted trace on the full wild root field; it does not decide nonvanishing for infinitely many $p$.
