# R3257 — A weight-four eigenvalue for the exact Frobenius trace and recovery of the entire ordinary angular obstruction from arbitrarily sparse Cartier extractions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-weight-four-eigenvalue-for-the-exact-frobenius-trace-and-recovery-of-the-entire-ordinary-angular-obstruction-from-arbitrarily-sparse-cartier-extractions.md)。以下保留全部证明正文。

# A weight-four eigenvalue for the exact Frobenius trace and recovery of the entire ordinary angular obstruction from arbitrarily sparse Cartier extractions

Use the fixed rational $Y,V$ of the [two rational extractions](../notes/2026-12-13-two-rational-cartier-extractions-in-the-fixed-algebraic-parameter-recover-the-original-ordinary-moment-to-two-digits.md) with $V'=H(Y)Y'$, and let $\omega=dV$. Work at any sufficiently large split prime. Use the same connected Frobenius $\pi$, $\lambda=\pi/\bar\pi$, $u=\lambda/p$, $\eta=\eta_C(\bar\pi)/\bar\pi$ and $\Phi=Y^{-1}(\lambda Y)$. Then
$$
 \Phi\in t\mathbf Z_p[[t]],\qquad \Phi\equiv t^p\bmod p,\qquad
 c=\eta/u^2=\eta_C(\bar\pi)\bar\pi^3\in\mathbf Z_p^\times .
$$
The following statements use ordinary integral differentials $\xi=\sum_{n\ge1}a_n t^{n-1}dt$, with $a_n(\xi)=a_n$. Write $C_p$ for coefficient extraction $a_n(C_p\xi)=a_{pn}(\xi)$, without inverse Frobenius on the coefficients. For a lift $\Psi\equiv t^{p^e}\bmod p$ with $\Psi(0)=0$ put
$$
          a_n(T_\Psi\xi)=\operatorname{Res}_t\big(\Psi(t)^{-n}\xi\big),
$$
expanding the inverse in the $p$-adic completion of the Laurent series ring. Put $T=T_\Phi$. We prove:

1. The exact two-step trace and the ordinary supercongruences are
$$
 T^2\omega=c\omega,\quad T(dY)=u^{-1}dY,\qquad
        a_{p^2 n}(\omega)\equiv c\,a_n(\omega)\pmod {p^{1+v_p(n)}} .    \tag{1}
$$
2. There is a nonzero integral differential $\omega_\infty$ with $C_p^2\omega_\infty=c\omega_\infty$, obtained as the uniform limit of $c^{-b} C_p^{2b}\omega$. More precisely the difference from the limit at index $n$ has valuation at least $2b+1+v_p(n)$. In the other direction, for every $a,b\ge0$,
$$
 v_p\big(a_n(c^{-a-b}T^{2a} C_p^{2b}\omega-\omega)\big)
                                        \ge 2a+1+v_p(n).              \tag{2}
$$
One may also put $c^{-b}C_p^{2b}\omega=\omega_\infty$ on the left of (2), by passing to the limit.
3. At any prescribed depth $h\ge1$ the coefficients with indices divisible by $p^{2b}$ alone, for **any** $b\ge0$, recover $\min(h,t_p)$. Here $t_p$ is the valuation of the original angular derivative, finite exactly when the whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite. This test uses the rational series $\omega,Y$ and the algebraic $\lambda$. It does not require computing $c$, a local theta period, or any unit trace eigenvector.

## Integral traces on the disk

The factorization $\Psi=t^{p^e}(1+pR)$ with $R$ an integral Laurent series makes the residue definition meaningful. Modulo any fixed precision the negative exponents used are bounded. Substitution by $\Psi$ acts on the completed Laurent ring: the nonnegative part composes as power series and the negative tail tends to zero $p$-adically. The operators are integral contractions in the coefficient supremum norm. They satisfy
$$
      T_\Psi T_\Xi=T_{\Psi\circ\Xi},\qquad T_{t^p}=C_p .
$$
Indeed in the residue pairing the part of the test Laurent series of nonnegative degree pairs to zero and still has nonnegative degree after substitution. This proves the composition law, also when a map has order one and unit linear term, in which case the operator is just change of parameter on differentials. Such changes are allowed over the completed unramified integers in the proof.

If $\Psi_1,\Psi_2$ reduce to the same monomial and agree modulo $p^k$, $k\ge1$, then $\Psi_1/\Psi_2=1+p^k R_1$ with integral completed Laurent $R_1$. Raising to $-n$ gives
$$
  a_n((T_{\Psi_1}-T_{\Psi_2})\xi)\equiv0\pmod {p^{k+v_p(n)}} .          \tag{3}
$$
The conclusion holds for equal-order reductions that are a monomial times a power-series unit as well.

## The actual trace on the squared-variable measure

Use the [integral multiplicative coordinate](../notes/2026-12-13-every-denominator-jump-of-the-other-period-primitive-at-split-primes-and-the-two-digit-return-of-the-original-angular-moment.md) $S=\exp(Y/(4\Omega_p^2))-1$, the measure $\mu$ with moments $\Omega_p^n u_n$, and the multiplicative endomorphism $[a]S=(1+S)^a-1$. In this parameter $\Phi$ is $[\lambda]$, while
$$
 dY=4\Omega_p^2\,d\log(1+S),\qquad
 \omega=4\Omega_p^2\int (1+S)^{x^2}d\mu(x)\,d\log(1+S).
$$
For $z\in\mathbf Z_p$, put $e_z=(1+S)^z d\log(1+S)$. Then
$$
 T_{[\lambda]}e_z=u^{-1}{\bf1}_{p\mid z}\,e_{z/\lambda}               \tag{4}
$$
where the right side is zero when $p\nmid z$. To prove it first use $[p]$. For positive integer $z$, the coefficient at $n$ is the residue of
$$
        (1+S)^{z-1}\,dS/\big((1+S)^p-1\big)^n
$$
on the outer annulus of the open disk. This is the sum of the residues at $S=\zeta-1$, $\zeta^p=1$: expand the rational function by partial fractions outside those poles, which all have absolute value less than one. Equivalently the expansion there is the Laurent inverse used above on taking the radius sufficiently close to one. In the local variables $Z=(1+S)^p-1$ the sum is
$$
           \frac1p\sum_{\zeta^p=1}\zeta^z\binom{z/p-1}{n-1}.
$$
The result extends by continuity to every $z\in\mathbf Z_p$ since modulo fixed precision each residue pairing uses only finitely many binomial coefficients. Change of variable by $[u]$ proves (4).

Apply (4) twice. The support condition is $p^2\mid x^2$, equivalently $p\mid x$. On this subball $\mu$ is exactly $\eta$ times its pushforward by $\lambda$. Thus the exponent $x^2/\lambda^2$ returns to the original square variable with factor $\eta$. Integration commutes with these residue tests by the same finite-precision observation. This proves the trace identities of (1). Comparison with $t^{p^2}$ by (3) proves the supercongruence, with no restriction on $n$.

## Forward convergence and reverse recovery

The supercongruence applied at $p^{2b}n$ bounds the difference of two successive normalized extractions by $p^{-(2b+1+v_p(n))}$ in absolute value. The limit therefore has the indicated precision and eigenvalue, and is nonzero because $a_4(\omega)$ is a unit and the limit agrees with $\omega$ modulo $p$. For the reverse bound observe that two series agreeing modulo $p^j$ with $j\ge1$ agree modulo $p^{j+1}$ after composition on the outside by $\Phi$. This follows from $\Phi'\equiv0\bmod p$. Starting with $t^{p^{2b}}\equiv\Phi^{\circ 2b}\bmod p$ therefore gives
$$
 \Phi^{\circ 2a}(t^{p^{2b}})
                       \equiv\Phi^{\circ(2a+2b)}(t)\pmod {p^{2a+1}} .
$$
Equations (3) and (1) prove (2).

## A finite functional at arbitrary depth

Put $m=(p-1)p^{h-1}/2$ and $D_Y=(Y')^{-1}d/dt$. Form the scalar
$$
 R_{h,b}=
    \left.D_Y^m\left(\frac{T^{2h} C_p^{2b}\omega}{dY}\right)\right|_{t=0}.
$$
Through precision $2h$ this is a finite construction. For example to obtain index $n\le m+1$ of $T^{2h}$ modulo $p^{2h}$, expand $(\Phi^{\circ 2h})^{-n}$ using at most $2h-1$ nonconstant powers in its binomial expansion about $t^{p^{2h}}$. No exponent below $-(n+2h-1)p^{2h}$ occurs. The input indices of $\omega$ are thus at most $(m+2h)p^{2h+2b}$ and all are divisible by $p^{2b}$. The iterated lift is $Y^{-1}(\lambda^{2h}Y)$ and the needed coefficients are algebraic. Since $Y'$ is integral with unit constant, $D_Y$ and division of differentials by $dY$ preserve coefficientwise precision. Equation (2) gives
$$
             R_{h,b}\equiv c^{h+b}\,u_{2m}/4^m\pmod {p^{2h+1}} .
$$
Here $u_{2m}$ is the actual derivative of the degree-ninety section by the definition of $H$. The [minimum-weight denominator formula](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md) at $2m=(p-1)p^{h-1}$ gives
$$
              \min(2h,v_p(R_{h,b}))=h+\min(h,t_p).                   \tag{5}
$$
All unknown normalizations disappear in this equality. In particular the original usual finiteness criterion is unchanged if one passes to the limiting Cartier eigenform alone and uses $T^{2h}$ to read (5). The missing assertion is that at infinitely many distinct $p$ some $h$ gives a strict inequality with $2h$.
