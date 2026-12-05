# R57 supplement. Positive lower logarithmic density of study primes with polynomially many Cartan marks

**Status.** Proved intermediate supply result. Apply the exact simultaneous packet of the [preceding R57 supplement](R57-supplement-the-simultaneous-original-large-factor-cartan-packet.md), with both original curves, all six fixed points and $J=\mathbf Q(\sqrt{-311})$, $M=1244$. Every claim below concerns those actual marks. It does not assert first-coefficient primitivity or original horizontal nonvanishing.


Fix the original rows and the same imaginary quadratic mark of the thin-packet theorem. Write $a=667/1000$. Denote by $M$ its fixed modulus, divisible by $4$. The input amounts to constants $\kappa,\eta>0$ such that, for all sufficiently large real $X$, at least
$$
       {\kappa X\over\varphi(M)\log X}
$$
primes $\eta X\le q\le X$, $q\equiv-1\bmod M$, pass *all* of the packet's arithmetic and analytic tests and have a prime $p>X^a$ dividing $q+1$. Here and below a lower count counts each $q$ once. Such a $p$ is unique for large $X$. No assumption on the residue of $p\bmod4$ is made.

There are constants $\delta>0$ and $c,c'>0$ such that for all sufficiently large $X$
$$
 \sum_{\substack{X^a<p\le X^{1-\delta}\\
            m_X(p)\ge c X^\delta}} {1\over p}\ \ge\ c',
 \qquad m_X(p)=\#\{q\text{ passing the above tests}:p\mid q+1\}.
 \tag{1}
$$
Thus there is a single set $\mathcal P$ of study primes of positive lower logarithmic density among the primes, in the sense
$$
 \liminf_{T\to\infty}{1\over\log\log T}
        \sum_{\substack{p\le T\\p\in\mathcal P}}{1\over p}>0,
 \tag{2}
$$
each member having at least $c p^\delta$ distinct thin marks in one such window. Every such mark retains the original two rows, the common negative mark, and every order-$p$ angular nonvanishing and characteristic-zero trace granted by the thin-packet input.

## The upper sieve with a variable cofactor

For $h$ even and $Y\ge3$, consider $n\le Y$ such that $n$ and $hn-1$ are both primes exceeding $Q=\lfloor\sqrt Y\rfloor$. Their count is at most
$$
             C\,{Yh\over\varphi(h)(\log Y)^2}                       \tag{3}
$$
with absolute $C$. Here is a proof from the additive large sieve. At a prime $\ell\le Q$ delete the roots of $n(hn-1)$, numbering $\rho(\ell)=1$ if $\ell\mid h$ and $2$ otherwise. Define $f_\ell$ on residue classes to take the value $1$ on allowed classes and $-(\ell-\rho)/\rho$ on deleted ones. Its mean is zero, and its normalized Fourier coefficients have squared norm $(\ell-\rho)/\rho$. For squarefree $d\le Q$ form $f_d=\prod_{\ell\mid d} f_\ell$ by CRT. Its Fourier expansion uses only reduced frequencies of denominator $d$, and $f_d(n)=1$ throughout the set being counted. If the set has size $S$, Cauchy--Schwarz on each expansion followed by the additive large sieve at these $Q^{-2}$-separated frequencies gives
$$
 S^2G(Q)\le(Y+Q^2+1)S,\qquad
 G(Q)=\sum_{d\le Q}\mu^2(d)\prod_{\ell\mid d}{\rho(\ell)\over\ell-\rho(\ell)} .
$$
This includes $d=1$. The analytic input is the separated-frequency inequality of [H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, Theorem 1, (1.4)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=1).

Put $U=Q^{1/8}$. In the Euler product on $\ell\le U$ for the displayed weights, choose each prime independently with probability $\rho(\ell)/\ell$. The expected logarithm of the product $d$ of the chosen primes is at most $2\sum_{\ell\le U}(\log\ell)/\ell=(1/4+o(1))\log Q$. Hence at least half the mass has $d\le Q$ for all sufficiently large $Q$, uniformly in $h$. Its total mass before truncation is $\prod_{\ell\le U}(1-\rho(\ell)/\ell)^{-1}$. The baseline over odd $\ell$, taking $\rho=2$, is $\gg(\log U)^2$ by Mertens. Each odd $\ell\mid h$ changes its factor by $(\ell-2)/(\ell-1)$, whose ratio to $1-1/\ell$ is $1-1/(\ell-1)^2$. Their product has an absolute positive lower bound. The factor at 2 is constant. Consequently $G(Q)\gg(\varphi(h)/h)(\log Q)^2$, proving (3) after increasing $C$ on bounded $Y$.

## Removing the largest $p$ and counting on the study side

Initially let $0<\delta<\min(1/8,(1-a)/2)$. If $p>X^{1-\delta}$ then $h=(q+1)/p\le 2X^\delta$ and $M\mid h$ for large $X$. In (3) use $Y=(X+1)/h$; both primes exceed $\sqrt Y$ and $\log Y\gg\log X$ with an absolute constant. We use
$$
 \sum_{\substack{h\le H\\M\mid h}}{1\over\varphi(h)}
 \le {1\over\varphi(M)}\sum_{u\le H/M}{1\over\varphi(u)}
 \ll {\log(2H)\over\varphi(M)} .
$$
Indeed $\varphi(Mu)\ge\varphi(M)\varphi(u)$, and $u/\varphi(u)=\sum_{d\mid u}\mu^2(d)/\varphi(d)$ with $\sum_d\mu^2(d)/(d\varphi(d))<\infty$. It follows that the discarded count is at most $C_0(\delta+1/\log X)X/(\varphi(M)\log X)$ with absolute $C_0$. Fix also $\delta<\kappa/(8C_0)$. For large $X$ the retained count is at least $3\kappa X/(4\varphi(M)\log X)$.

Since $\pi(X^{1-\delta})\le3 X^{1-\delta}/\log X$ for large $X$, the primes with $m_X(p)<c X^\delta$, where $c=\kappa/(12\varphi(M))$, account for at most $\kappa X/(4\varphi(M)\log X)$. All remaining $p$ are prime to $M$, and every one of their marks has $q\equiv-1\bmod Mp$. Brun--Titchmarsh at this actual modulus gives for sufficiently large $X$
$$
 m_X(p)\le {2X\over\varphi(M)(p-1)\log(X/(Mp))}
       \le {8X\over\delta\,\varphi(M)p\log X}.
$$
Comparison with the remaining count gives (1), for example $c'=\kappa\delta/16$. The Brun--Titchmarsh inequality with this logarithm is [Montgomery--Vaughan, loc. cit., Theorem 2, (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3).

Take $X_{j+1}=X_j^{3/2}$ from a sufficiently large $X_1$. The prime intervals of (1) are disjoint because $3a/2>1$. For $T$ between consecutive upper endpoints, summing the completed intervals gives (2), since $\log\log X_j=j\log(3/2)+O(1)$. Let $\mathcal P$ be the union of the retained prime sets on those intervals. As $p<X_j$, their multiplicity bound implies the stated $c p^\delta$ bound.

For any one such $p$, the Gaussian degree-$p$ ring class extensions for its different $q$ are linearly disjoint over $\mathbf Q(i)$. Each is totally ramified at its own conductor prime, whereas the compositum of the others is unramified there. This gives independent ramification characters. No comparison of the first $\lambda$-digits of the different full class traces enters (1)–(3).

## Arithmetic limitation

Linear disjointness here concerns the different ramification characters. Modulo the coefficient prime all those characters reduce to one, and the original residual modules are the same $E_d[p]$. Thus independent ramification does not imply independent nonzero original first digits. The actual horizontal formulas can make all such digits proportional to the same original $\Gamma_{d,J,p}$. No step above supplies a nonzero value of that scalar, and the claimed density concerns the complete characteristic-zero and fixed-point packet, not primes at which the original usual Sha primary group is already known finite.
