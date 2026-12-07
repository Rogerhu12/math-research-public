# R128 supplement — The third digit of the original scalar at 29

**Status: exact finite calibration, intermediate progress.** This determines one more digit at the already successful study prime 29. It gives no new infinite set of study primes and proves no all-prime scalar identity.

Use the original positive outgoing Hamilton table, the marked points, and the original compatible scalar normalized by
$$
 j_Q(\mathcal B_{\mathrm{Im},Q})=c_{29}\,\xi_Q\,j_Q(Z_Q).
 \tag{1}
$$
The fixed-29 validity of this comparison at all required integral depths, including its ordinary, old-type and marked-point hypotheses, is supplied by private R361/R363/R365 and is explicitly used in [private R390](https://github.com/Rogerhu12/math-research/blob/3311b13a9544f5d1b3c8a0f8aeebfff95ccca2f0/topics/bsd-rank-two-sha-finite/Astra-Sha2-95751727-20261202/results/R390-original-angular-two-digit-comparison.md). That source already proves $c_{29}=631=1/4\bmod29^2$. The new result is
$$
                 c_{29}=18292=1/4\pmod{29^3}.
 \tag{2}
$$
We do not use a statement with an unspecified sufficiently-large-prime bound to justify the substitution $p=29$.

## The auxiliary prime and the original objects

Set
$$
 p=29,\quad m=p^3=24389,\quad Q=585337=24m+1.
$$
Trial division through $\lfloor\sqrt Q\rfloor$ proves primality. Use $i_Q=18756$, the smaller positive square root of $-1$ in $\mathbf F_Q$, and
$$
 \pi=749+156i,\qquad \pi\bmod(Q,i-i_Q)=0,\qquad
 N=\#E_{137}(\mathbf F_Q)=Q+1-2\cdot749=583840.
$$
Here $\pi$ is the prescribed primary generator, $(Q/137)=+1$, and $29\nmid N$. The old ray character is
$$
      \xi_Q=\left(\frac{749+37\cdot156}{137}\right)=-1.
$$
For the fixed original data put
$$
 P=(-3136/25,77112/125),\quad
 P'=(-38025/289,2151240/4913),\quad T=[i]P',
 \quad c=\frac{1073-840i}{1073+840i}.
$$
At this fibre $c=17491$. Define the actual generalized-Jacobian coordinate by
$$
 Z_Q=c^N\,\frac{f_{N,P}(T)}{f_{N,P}(-T)},
 \qquad \operatorname{div}(f_{N,P})=N([P]-[O]).
 \tag{3}
$$
The normalized Miller function is the one in [R113](R113-a-fixed-quartic-character-table-for-the-generalized-jacobian.md); its ratio has no arbitrary multiplicative constant.

## Two independent evaluations of the marked coordinate

The accompanying checker regenerates the original primitive 142-dimensional Hamilton vector using the unchanged [R108 certificate](../scripts/brandt137-certificate.mjs). It checks that certificate's immutable blob hash
e3e66d78e0f00218e54be153288b3a7fe2c8f5e2 before execution. The exact old eigenrelations, slope coverage, quartic phases and zero augmentation are checked by that certificate. At $Q$ it gives
$$
     (\mathcal B_{\mathrm{Re},Q},\mathcal B_{\mathrm{Im},Q})=(1,63814).
$$

The marked coordinate is then computed twice. Binary Miller addition and doubling uses the ratio of the line through two current points at $T$ and $-T$; their vertical-line factors cancel because these two evaluation points have the same $x$-coordinate. The final accumulated point is verified to be $[N]P=O$. Independently, the checker evaluates the complete finite-slope quartic formula of R113: if $P=(x,y)$ and $T=(u,v)$, it enumerates every $r\in\mathbf F_Q$ with the exact sign of
$$
        r^4-6xr^2+8yr+4\cdot137^2-3x^2.
$$
The two exceptional slopes $(v-y)/(u-x)$ and $(-v-y)/(u-x)$ are restored using their signed tangent leading terms, as required by R113. No poles are silently omitted. These two evaluations give the same value:
$$
 \frac{f_{N,P}(T)}{f_{N,P}(-T)}=569989,\qquad
                        Z_Q=416485.
$$
Both are independent of the Hamilton enumeration.

## Reading the third digit

The map $a\mapsto a^{24}$ from $\mathbf F_Q^\times$ has image $\mu_m$. Direct modular exponentiation gives
$$
 z:=Z_Q^{24}=562561,\qquad
 b:=\mathcal B_{\mathrm{Im},Q}^{24}=350105.
$$
The tests $z^m=1$ and $z^{m/29}\ne1$ prove that $z$ has exact order $m$, so this fibre gives a primitive logarithm coordinate at the full depth three. Exhaustive multiplication in the group of order $m$ gives
$$
                       b=z^{6097}.
$$
Taking the logarithm with $j_Q(Z_Q)=1$ in (1), and retaining the old sign $\xi_Q=-1$, gives
$$
           c_{29}=-6097=18292\bmod24389,\qquad
                     4\cdot18292=1\bmod24389.
$$
This proves (2). It specializes to the previous $631\bmod841$.

## Reproducibility, review and scope

Run the [complete checker](../scripts/the-third-digit-of-the-original-scalar-at-29.mjs) with Node, passing the original R108 certificate path as its optional first argument. Its default is the certificate in the same scripts directory. The script checks all displayed values and both independent marked-coordinate formulas, and performs the exact-order and discrete-log tests. Every numerical multiplication in its field arithmetic is below $2^{53}$; there is no floating-point rounding in those integer products.

The author, root and separate global reviewer each executed the native checker against the immutable original certificate and obtained exit code zero. The original angular calculation was additionally reproduced in a separate V8 enumeration. The reviewers read the complete script, its old sign, the tangent corrections, the Miller orientation and its application to the fixed-29 comparison theorem. Reproducible raw output is not committed.

The source result at precision two and the already known first digit at 233 retain their prior attribution. Equation (2) neither proves $c_p=1/4$ as $p$ varies nor proves the complete finite-field equality $\mathcal B_{\mathrm{Im},Q}^4=Z_Q^{\xi_Q}$ at all auxiliary primes.
