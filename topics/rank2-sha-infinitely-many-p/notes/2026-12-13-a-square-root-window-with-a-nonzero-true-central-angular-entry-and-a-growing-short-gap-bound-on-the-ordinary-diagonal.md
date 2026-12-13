# A square-root window with a nonzero true central angular entry and a growing short-gap bound on the ordinary diagonal

For the CM character of $E:y^2=x^3+225$ put
$$
  \mathcal L_n=L^{(90)}(\bar\psi^{\,n},(n+1)/2),\qquad n\equiv1\bmod6.
$$
These are the middle values in the [ordinary reciprocal square](2026-12-13-the-entire-growing-square-of-ordinary-angular-derivatives-is-reciprocal-and-its-prime-antidiagonal-reads-every-interior-critical-value-of-one-original-hecke-power.md). Write $\chi_K$ for the quadratic Dirichlet character of $K=\mathbf Q(\sqrt{-3})$, with $L^{(90)}$ omitting the conductor-ninety Euler factors. Uniformly for $1\le H\le N$, $N\ge2$,
$$
 \sum_{\substack{N<n\le N+H\\n\equiv1\ (6)}}\mathcal L_n
 =2L^{(90)}(1,\chi_K)\ \#\{N<n\le N+H:n\equiv1\bmod6\}
       +O(\sqrt N\log(2N)+H/\sqrt N).                                 \tag{1}
$$
Every interval of length $C\sqrt N\log(2N)$ starting at a sufficiently large $N$ therefore contains a permitted $n$ with $\mathcal L_n\ne0$. On one relative-density-one set of ordinary primes, for all sufficiently large $D$ with $D+C'\sqrt D\log(2D)\le\sqrt p/\log p$, there is a $k\in[D,D+C'\sqrt D\log(2D)]$, $3\mid k$, such that $\sum_{a\ne0}a^k\partial^kG([a]V)$ is a unit, with $V$ any generator of the original opposite first layer.

## The old Poisson sign

Set $\mathcal O=\mathbf Z[(1+\sqrt{-3})/2]$, $A_0=\operatorname{area}(\mathbf C/\mathcal O)/\pi_{\rm real}$, $f=90$, $c=1/(fA_0)$. Extend $t$ by zero off the old units. For
$$
         \Theta_n(y)=\sum_{m\in\mathcal O}t(m)\bar m^{\,n}e^{-cy|m|^2}
$$
the transformation is $\Theta_n(y)=y^{-n-1}\Theta_n(1/y)$. Indeed, the plane Gaussian transform of $\bar z^{\,n}e^{-t_0|z|^2}$ in the positive symplectic kernel $\exp((z\bar w-\bar z w)/A_0)$ is
$$
       \frac{\pi_{\rm real}}{t_0}
       \left(\frac{\bar w}{A_0t_0}\right)^n e^{-|w|^2/(A_0^2t_0)}.
$$
This follows by Gaussian differentiation. In Poisson summation over the old residue classes the finite coefficient at frequency $m/f$ then uses the negative kernel. The [original finite Gauss transform](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md) in the positive kernel is $-ft(m)$. In the negative kernel it equals $-ft(-m)=ft(m)$. Combining the covolume $f^2\pi_{\rm real}A_0$ and $t_0=cy$ proves the transformation, including the sign at every permitted weight.

Put $s_n=(n+1)/2$. Splitting the Mellin integral at $y=1$ and grouping the six associates of each ideal gives
$$
 \mathcal L_n=\frac{2}{6}\sum_{0\ne m\in\mathcal O}
      \frac{t(m)e^{-in\arg m}}{|m|}\,V_n(c|m|^2),\qquad
 V_n(x)=\frac{\Gamma(s_n,x)}{\Gamma(s_n)}
           =e^{-x}\sum_{i=0}^{s_n-1}\frac{x^i}{i!}.                   \tag{2}
$$
The weight belongs to $[0,1]$, decreases in its radial argument and increases in $n$ at fixed argument. For $N<n\le2N$, the tail $|m|>C_0\sqrt N$ contributes exponentially little per weight for sufficiently large fixed $C_0$, by $\Gamma(s,x)/\Gamma(s)\le2^se^{-x/2}$.

## Axes and transverse rows

On each of the six unit rays write $m=ua$, $a$ a positive rational integer. Then $t(u)e^{-in\arg u}=1$, and $t(a)$ is $\chi_K(a)$ with the old unit restriction. This follows from the rational central character $\psi((a))=a\chi_K(a)$ for $(a,f)=1$. These rays contribute $2L^{(90)}(1,\chi_K)+O(N^{-1/2})$ per weight. In fact $V_n(ca^2)=1+O(e^{-\eta N})$ for $a\le c_0\sqrt N$ with fixed sufficiently small $c_0>0$, by the exponential-series tail bound. Beyond this range the ordinary and weighted character tails are both $O(1/\sqrt N)$ by partial summation with the bounded sums of the fixed nonprincipal character, since $V_n(ca^2)/a$ decreases. The main constant is positive by the imaginary quadratic class-number formula and the omitted Euler factors.

For every other point rotate to a sector of angle at most $\pi/6$ from the positive real axis and write $m=a+b(1+\sqrt{-3})/2$, $b\ne0$. For its resulting argument $\vartheta$ we have
$$
            |1-e^{6i\vartheta}|\gg|\sin\vartheta|\gg |b|/|m|.
$$
Partial summation on the weight progression of step six, using monotonicity of $V_n(c|m|^2)$, bounds the total contribution of each $m$ by $O(1/|b|)$ independent of the interval length. At each $b$ there are $O(\sqrt N)$ possible $a$ in the truncated disk, and $|b|=O(\sqrt N)$. Summing over the sectors gives $O(\sqrt N\log(2N))$ for the entire transverse sum. This proves (1) without a sign assumption on individual central values.

Taking $H$ a sufficiently large multiple of $\sqrt N\log(2N)$ makes the main term strictly larger in magnitude than the error. For $n=2k+1$ the exact critical-value formula identifies $\mathcal L_n\ne0$ with $b_{k,k}\ne0$. The [simultaneous height and reduction bound](2026-12-13-one-fixed-kronecker-germ-bounds-the-global-height-of-every-ordinary-angular-entry-and-gives-simultaneous-units-in-a-growing-square-and-diagonal.md) transfers all of these conclusions through the stated growing range to the same ordinary prime. Restricting (1) to prime values of the angular weight would require an additional estimate.
