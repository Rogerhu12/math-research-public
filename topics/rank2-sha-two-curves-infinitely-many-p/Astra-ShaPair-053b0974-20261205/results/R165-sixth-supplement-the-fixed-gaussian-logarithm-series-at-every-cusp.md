# The fixed Gaussian logarithm series at every cusp

Keep the fixed meromorphic section $h_0$ and the fixed cusps of $X_1(4\ell)$ from the preceding residue identities. Write $M=4\ell$, $\mathcal O=\mathbf Z[i]$, and $\eta=\eta_\delta$. Use the same positive-density split ray, refined so that the chosen Gaussian Frobenius and its conjugate satisfy $\pi,\bar\pi\equiv1\bmod 2\ell$. Include the roots of unity and the finite coefficient field below in the splitting conditions. All lattice sums, group labels, and the meromorphic section in this note are fixed independently of the study prime.

## Finite Weil labels

On $K=\mathbf Q(i)$ take $Q(z)=N(z)$ and $(z,w)=2\operatorname{Re}(\bar z w)$. Set
$$
     L=\delta\mathcal O,\qquad L^\vee=(2\bar\delta)^{-1}\mathcal O,
     \qquad A=L^\vee/L,\qquad |A|=4\ell^2.
$$
Give $\mu\in A$ coefficient $c(\mu)=\tfrac14(\mu\bmod\delta\mid\ell)$ if $\mu$ is integral, zero otherwise. The symbol at zero is zero. The factor $1/4$ counts ideals once; all four Gaussian units have trivial finite sign. For $s\ge0$ divisible by four the primitive harmonic theta series $H_{\pm,s}$ have the same row $c$. Use $z^s$ for the plus series and $\bar z^s$ for the minus series.

For any chosen scaling matrix $\gamma\in\mathrm{SL}_2(\mathbf Z)$ at a cusp, write $c_\gamma=c\rho(\gamma)$, with the usual right slash convention. On the column of theta functions the two generating matrices are
$$
 \rho(T)_{\mu\nu}=\mathbf1_{\mu=\nu}\,e(Q(\mu)),\qquad
 \rho(S)_{\mu\nu}=\frac{-i}{2\ell}e(-(\mu,\nu)),\qquad e(t)=e^{2\pi i t}.
$$
To verify the convention, translate $\tau$ by one for the first identity and Poisson-sum on $L+\mu$ for the second. The dual volume factor is $(2\ell)^{-1}$ in the displayed metric. The Gaussian integral in real rank two gives $-i\tau$ under inversion. A homogeneous harmonic polynomial contributes $\tau^s$ for these degrees, by differentiating the Fourier transform of the Gaussian; the phase is the same for $z^s,\bar z^s$. The positive versus negative exponent in the finite Fourier matrix agrees on the even rows used here, by $\nu\mapsto-\nu$. Thus in the Tate frame
$$
       H_{\pm,s}|_{1+s}\gamma
       =\sum_{z\in L^\vee}c_\gamma(z)
                  \begin{cases}z^s,&+\\ \bar z^s,&-\end{cases}q^{N(z)}.  \tag{1}
$$
For $s>0$ the origin contributes zero. At $s=0$ it has zero total constant at all cusps since $G$ is cuspidal. Use the common parameter $t=q^{1/M}$ for every expansion, so $M N(z)$ is integral even before grouping terms by norm. If the effective cusp width is $w_c$, constant terms do not change on passing from $q^{1/w_c}$ to $t$, and the geometric residue factor remains $w_c$.

Let $F$ be the fixed coefficient field, containing all these finite coefficients and the tame data. Write $[x]$ for the additive symbol of $x\in K^\times/\mu_4$ in $V=F\otimes_{\mathbf Z}(K^\times/\mu_4)$. Define a fixed series for each cusp by
$$
     U_\gamma(t)=
       \sum_{0\ne z\in L^\vee}c_\gamma(z)[\bar z/z]\,t^{M N(z)}.          \tag{2}
$$
These symbols have norm one. Only split rational primes can occur in their divisors. Norm-one Gaussian elements of zero divisor are roots of unity, so the anti-invariant divisor coordinates determine all the symbols.

## The actual ordinary term

Use the original normalized $p$-adic logarithm $\ell_p(x)=\log_p(x)/\log_p(1+p)$ on units, extended by $\log_p p=0$ if needed and $F$-linearly after the fixed embedding. Put $(V_pU)(t)=U(t^p)$. There is an exact identity of $p$-adic Fourier expansions,
$$
                     D|_1\gamma=\ell_p\big((1-V_p)U_\gamma\big).         \tag{3}
$$
To see this take the weights $s=12(p-1)p^j$ and divide the difference in (1) by $T_s=(1+p)^s-1$. The earlier congruence and the expansion of $E_{p-1}$ at every cusp show coefficientwise convergence to $D|_1\gamma$. For a norm of valuation $k\ge0$ write the lattice points in disjoint strings
$$
                    z=\pi^j\bar\pi^{\,k-j}z',\quad 0\le j\le k,\quad
                    v_p(Nz')=0 .
$$
Here $p$ is prime to the fixed lattice denominator. Both multiplications act identically on $A$, since $(2\ell)L^\vee=L$, so the whole string has common coefficient $c_\gamma(z')$. When $k>0$, only the two endpoints contribute unit powers in the high-weight limit. Their difference is $\bar\pi^{ks}(\bar z'{}^s-z'{}^s)$ up to terms divisible by $\pi^s$, which disappear after division by $T_s$. This gives $\ell_p(\bar z'/z')$. For $k=0$ the same formula is immediate. In the fixed symbol series (2) the corresponding sum is $(k+1)[\bar z'/z']$, because the coefficients of $[\bar\pi/\pi]$ sum to zero. Subtracting the preceding string at index divided by $p$ removes exactly $k[\bar z'/z']$. This proves (3) at every index, including all the indices divisible by $p$. The proof does not transport an unstabilized $V_p$ past the original additive translation.

## A common series and the index read at $p$

Put $e=p^{a-1}$ and $m=(p-1)e$ for precision $a$. Define the following fixed array for integers $m\ge0$, $b_0\ge1$:
$$
   B_{m,b_0}=
    \sum_c w_c\operatorname{CT}_t\!
        \left[h_c(t)\Delta(t^M)^{-m}\,U_{\gamma_c}(t^{b_0})\right].       \tag{4}
$$
Use the same choice of lifts of the cusps everywhere. Each entry is a finite sum in $V$. Inserting (3) into the fixed-cusp residue congruence, using the integral cuspwise congruence for $J_s$ with $s=12m$, gives
$$
         b^{-1}\bar\pi^{12e}M'_d(0)
             \equiv-\ell_p\big(B_{m,1}-B_{m,p}\big)\pmod{p^a},
           \qquad b=(2\sqrt2\,i)^{-1}.                                   \tag{5}
$$
All the cusp integrality comparisons exclude the fixed bad primes of $h_0$. The period has been removed by the preceding finite-precision Frobenius formula. The scalar $b$ in (5) is the original fixed normalization.

At precision one define a single $p$-independent sequence and fixed expansions
$$
 H_c(t)=h_c(t)\Delta(t^M),\qquad
 A_n=\sum_c w_c[t^{Mn}]\,H_c(t)U_{\gamma_c}(t),\qquad
 u_{c,r}=[t^r]U_{\gamma_c}(t).
$$
Then (5) reads
$$
 b^{-1}\bar\pi^{12}M'_d(0)\equiv-\ell_p\!
 \left(A_p-\sum_c w_c\sum_{0<r<M} u_{c,r}\,[t^{p(M-r)}]H_c(t)\right)
 \pmod p.                                                                \tag{6}
$$
The correction samples only finitely many fixed symbols, but the displayed scalar coefficients vary with $p$. The absence of the $r=M$ term follows from $H_c(0)=0$.

One formal generating series describes each column of (4). Average $h_c(t)U_{\gamma_c}(t^{b_0})$ over $t\mapsto\zeta_Mt$, sum with the weights $w_c$ and denote the resulting series in $q=t^M$ by $W_{b_0}(q)$. If $q(x)$ is the formal inverse of $x=\Delta(q)=q+O(q^2)$, change variables in the constant-term residue to get
$$
       \sum_{m\ge0}B_{m,b_0}x^m
        =W_{b_0}(q(x))\,\frac{x q'(x)}{q(x)} .                           \tag{7}
$$
This identity uses formal power series at the cusp. No modularity of the universal symbol series is needed.

## The rational-prime coordinates

For a split prime $r=\lambda\bar\lambda$ outside $2\ell$ the valuation coordinate at $\lambda$ of the series (2) is
$$
  v_\lambda U_\gamma=
       \sum_{k\ge1} V_{r^k}
       \left(\Theta_{c_\gamma(\bar\lambda^k\,\cdot)}
                        -\Theta_{c_\gamma(\lambda^k\,\cdot)}\right),
 \quad \Theta_b(t)=\sum_{0\ne z\in L^\vee}b(z)t^{MN(z)}.                \tag{8}
$$
Indeed $v_\lambda(\bar z/z)=v_{\bar\lambda}(z)-v_\lambda(z)$, and each indicator of divisibility is obtained by the indicated reindexing. Multiplication by $\bar\lambda/\lambda$ on the finite module $A$ is an isometry of $(A,Q)$, since its norm is one modulo the level. It commutes with both finite Weil matrices. On the original row $c$ it acts by $\eta(\bar\lambda/\lambda)=(r|\ell)$. The same covariance therefore holds at every cusp. Formula (8) vanishes identically at primes with $(r|\ell)=1$. At $(r|\ell)=-1$ only odd $k$ survive, each with factor $-2$ on $\Theta_{c_\gamma(\lambda^k\,\cdot)}$. Thus each surviving prime coordinate uses a fixed finite collection of ordinary theta series with varying index dilations. Primes at the old level may instead be read directly from (2).

In particular the symbols on the right of (5) and (6) have zero divisor at the indicated split study prime. Their other split prime coordinates are not known to have fixed finite support. At precision one they have support only at rational primes at most $M p$ apart from the fixed old primes, since $MN(z)\le Mp$ and $N(2\bar\delta)=M$. Formula (6) is a common arithmetic sequence of logarithmic symbols with its explicit stabilization correction. It gives neither a fixed algebraic unit nor a proven nonvanishing of the original signed cusp sum.
