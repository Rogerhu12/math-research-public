# R1082：原全Teich读数的三个短Picard–Fuchs系数区间

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条保同一固定E137、原f标记、真实Frobenius共轭角色、Honda角及晶体标量。先保留内点留数，再以原正角色临界值支付其消失；外环带的完整尾项给模p⁴严格精度。三段系数是一个规定组合，尚未取得其跨p非零或上界。

Use the actual \(E_{137}\) marks, the Honda parameter, \(h_0^2=274\) and the fixed weight-one forms \(F,h\) of R1082. Put \(p\ge11,\ p\equiv3\bmod4,\ m=p+1\). This calculation uses precisely the crystalline comparison \(U(\lambda_H)=0,\ \Delta_H=b_p V(\lambda_H)\) with a common unit \(b_p\), the Wronskian from the marked quartic, and the common first residue of \(\lambda_H/\rho_H\) with the chosen \(\rho_H\). These are the inputs from the [proved physical Picard–Fuchs comparison](R1082-fixed-jacobi-picard-fuchs-weighted-residue.md). The subsequent estimates and coefficient identities do not assume any nondivisibility.

In the Jacobi coordinate and its relative invariant differential, \(R(\lambda)\) denotes the modular function \(F/h\) at the horizontal lifts of the full original prime-to-\(p\) marking of the common special quotient, with the actual Frobenius transport on that marking. It is integral as a Taylor series in \(\lambda\) over a finite unramified coefficient extension. Indeed the level covers are finite étale on the good smooth chart, the section denominators are differences of distinct prime-to-\(p\) torsion points, and \(h^2=e_+-e_-\) is a unit there. At each quotient \(S_H=h_0\Delta_H R(\lambda_H)\). At the canonical \(\lambda=0\) lift the transported divisor is \(\sigma(D_+)\): the inert Frobenius sends the actual \(\epsilon\)-values to \(\bar\epsilon\) and transports the marked points at the same time. Since \(\bar\psi((a))/N(a)=\epsilon(a)/a\), the complete residue-class expansion gives
\[
 R(0)=\sigma\!\left(4f\,L(\bar\psi,1)/(h_0\Omega)\right)=0 .
\]
Here \(\Omega\) is the physical Gaussian period of \(E_{137}\), the Jacobi differential pulls back to \(h_0\omega\), and the zero follows from a rational point of infinite order and the analytic-rank-zero theorem. This supplies the required inside residue at the inert Frobenius transport without imposing on the transported divisor the sign rule of the original negative divisor.

**D1. The annulus.** Use the even solution \(U\) of \((4-\lambda^2)Y''-2\lambda Y'-Y/4=0\) and the odd solution \(V\) with \(U(0)=V'(0)=1\). Write \(U=A+\lambda^m B/p\), where \(A\) is its truncation in degrees \(<m\). One has
\[
 [\lambda^{2n}]U=\frac{\prod_{j=0}^{n-1}(4j+1)^2}{16^n(2n)!},
 \qquad v_p([\lambda^{2n}]U)\ge-\lfloor\log_p(2n)\rfloor .
\]
For each power \(p^r\), the number of multiples in \(4j+1,\ 0\le j<n\), is at least \(\lfloor n/p^r\rfloor\). This gives the lower bound by comparing with the multiples in \((2n)!\). The coefficient \(B_0=B(0)\) is a unit because the first denominator has one factor \(p\) and the numerator has none at \(2n=m\). On the closed disk \(v_p(\lambda)\ge1/(5m)\) both \(A\) and \(B/B_0\) are \(1\) plus a function of strictly positive spectral valuation. For \(A\) this follows from integrality. For the \(B\)-coefficient of degree \(j>0\) up to \(m+j<p^2\), the lower bound is zero; for \(m+j\ge p^2\), it is \(1-\lfloor\log_p(m+j)\rfloor\), and \(j/(5m)>\lfloor\log_p(m+j)\rfloor-1\) for \(p\ge11\). Weierstrass division at the boundary, with the \(\lambda^m\) term dominant, counts exactly \(m\) zeros of \(U\) inside, with their multiplicities. The \(m\) actual quotient roots have distinct first \(\rho\)-labels and distinct \(\lambda_H\), and already realize them all.

Write \(\mu=1/m\). Let \(d_0^m=-1/B_0\) with the residue of the true \(\lambda_H/\rho_H\), and put \(\mathcal D=d_0(A B_0/B)^\mu\), taking the binomial expansion in the disk just bounded. The common unit \(d_0\) is chosen in the unramified coefficient field, after enlargement if necessary. At every root \(U(\lambda_H)=0\), the equation for its \(m\)-th power and the first residue give \(\mathcal D(\lambda_H)=\lambda_H/\rho_H\). The residue theorem and \(\Delta_H=-4b_p/((4-\lambda_H^2)U'(\lambda_H))\) give
\[
 C^{\rm norm}=-\frac{4h_0b_p}{p^2-1}
 \left(\mathrm{CT}_{\rm outer}
     \frac{R\mathcal D}{(4-\lambda^2)U}
      -\frac{R(0)d_0}{4}\right).
\]
Here the exterior constant term is the residue after multiplication by \(d\lambda/\lambda\). This retains the original \(\rho_H^{-1}\) on every individual line.

**D2. All terms at precision \(p^4\).** On that outer boundary,
\[
 \frac1U=\sum_{j\ge1}(-1)^{j-1}p^j\lambda^{-jm} A^{j-1} B^{-j}.
\]
The \(j\)-th term has Gauss valuation at least \(4j/5\). For \(j=4\) its constant term is already divisible by \(p^4\): to take it one needs only Taylor coefficients through \(4m\) of integral series and their inverses or integral binomial powers. Indeed \(m+4m<p^2\) for \(p\ge11\). The rest with \(j\ge5\) has Gauss valuation at least four. Therefore, with \(R(0)=0\),
\[
 C^{\rm norm}\equiv -\frac{4h_0b_p d_0}{p^2-1}
 \sum_{j=1}^3(-1)^{j-1}p^j
 [\lambda^{jm}]\frac{R(\lambda)\,A(\lambda)^{j-1+\mu}}
 {(4-\lambda^2)\,B(\lambda)^j\,(B(\lambda)/B_0)^{\mu}}
 \pmod {p^4}.
\]
Every exponent acts on a unit with first coefficient \(1\), apart from the displayed explicit factors \(B_0^{-j}\). The three prescribed coefficient ranges end at \(p+1,2p+2,3p+3\). The \(p^4\) condition is imposed on this one combined value.

**D3. The first denominator is the physical Hasse invariant.** Let \(s=(p-1)/2\) and
\[
 H(\lambda)=\sum_{t=0}^{(s-1)/2}
   \frac{s!}{(s-2t)!(t!)^2}\lambda^{s-2t},\qquad H_1=H'(0).
\]
This is the coefficient of \(v^{p-1}\) in \((1+\lambda v^2+v^4)^s\), namely the Hasse invariant in the actual Jacobi frame, and \(H_1\) is a unit. For all \(0\le l\le m/2\),
\[
 [\lambda^{2l}](B/B_0)\equiv [\lambda^{2l}]H(\lambda)/(H_1\lambda)\pmod p .
\]
Through the last nonzero coefficient at \(l=(p-3)/4\) the successive ratios of the two sides are \((4l+3)^2/(16(2l+3)(2l+2))\), from the even solution after shifting its Fourier exponent by \(p+1\). Thereafter the original even numerator has hit \(p\) twice and its factorial denominator has at most two factors \(p\) before \(2n\le2p+2\); the extra factor \(p\) in \(B\) ensures the coefficients in the rest of the range vanish. Finally \(\mu=1-p+p^2-\cdots\), and the first nonconstant degrees in \(A,B/B_0\) are at least two. Frobenius therefore shows that \((A B_0/B)^\mu\equiv A B_0/B\bmod(p,\lambda^{m+1})\). The coefficient multiplying \(p\) in D2, reduced modulo \(p\), is exactly
\[
 B_0^{-1}[\lambda^{p+1}]
 \frac{R(\lambda)\,A(\lambda)}
 {(4-\lambda^2)\,[H(\lambda)/(H_1\lambda)]^2}.
\]
The already-known rank-two lower bound can kill this first coefficient. The higher Witt lifts of the first range and both subsequent ranges in D2 remain necessary for the requested upper bound.


## 原正角色常数的逐标核对

Let D_+^J=sum_t epsilon(t)[-kappa T_t] on the fixed Jacobi model. With the same individual Miller normalization as in the [complete original CW calculation](R1082-full-companion-cw-integral-bound.md), its logarithmic derivative at O is

R_+^J(O)=h0^(-1) sum_t epsilon(t) E1^*(Omega t/f,Omega O_I).

The factor h0^(-1) is forced by kappa^*(dv/w)=h0 omega. For each primitive residue t modulo f the regularized reciprocal sum is

sum_(a congruent t mod f) 1/a = (Omega/f) E1^*(Omega t/f,Omega O_I).

Also bar-psi((a))/N(a)=epsilon(a)/a. The four Gaussian generators of each nonzero ideal contribute equally, giving R_+^J(O)=4f L(bar-psi,1)/(h0 Omega). The minus sign on the divisor point gives the plus E1^*(T_t) argument; no independent character or local frame was introduced.

At an inert prime the actual Frobenius sigma has sigma(i)=-i. Thus the transported divisor with unchanged bar-epsilon coefficients is exactly sigma(D_+^J), and its value at zero is sigma of the whole displayed algebraic number. Coates–Wiles, *On the conjecture of Birch and Swinnerton-Dyer*, Theorem 1 ([original article and DOI](https://doi.org/10.1007/BF01402975)), applies to E/Q with full Gaussian CM and its already-proved positive rational rank; it forces L(E,1)=L(bar-psi,1)=0. This is the reason R(0) vanishes. It is separate from the old negative-character unit symmetry.

The scalar lower bound and residual comparison remain those of the [primitive integral Tate test](R1082-primitive-cup-finite-sha-residual-condition.md). Rank two already accounts for the first vanishing coefficient; the p² and p³ ranges, together with the required higher lifts of the first range, must all be controlled to obtain the requested infinite set.
