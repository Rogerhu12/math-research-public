# Negative-square $c_4$ is impossible for every original curve with a cubic reduced numerator

Let $E/\mathbf Q$ be non-CM and let an exceptional prime $p>37$ have image in the normalizer of a nonsplit Cartan. Write $J=j(E)=m/n$ in lowest terms with $n>0$. If $m$ is an integer cube, then
$$
                            c_4(E)\notin-\mathbf Q^{\times2}.        \tag{1}
$$
This applies to every exceptional $p\equiv1\bmod3$, by [R15, §§5–6](../results/R15-ramification-splitting-and-cube-numerator.md). It permits any sign field of $E[2]$, any Cartan field and any denominator. The assertion is independent of the rational model: an admissible change of variables multiplies $c_4$ by a fourth power and a quadratic twist multiplies it by a square.

Indeed, as $J\ne0,1728$, the standard invariant identity gives
$$
              \frac{J}{J-1728}=\frac{c_4^3}{c_6^2}.
$$
If $c_4\in-\mathbf Q^{\times2}$, take positive relatively prime integers $U,V$ with this ratio equal to $-(U/V)^2$. The original invariant then satisfies
$$
                          J=\frac{1728U^2}{U^2+V^2}.
$$
In particular $0<J<1728$. The denominator on the right is relatively prime to $U$. It is also prime to $3$: a sum of two squares divisible by $3$ has both entries divisible by $3$. If $U,V$ are both odd, their two squares sum to $2\bmod 8$, and $v_2J=5$. The reduced numerator then has valuation five at two, contrary to its being a cube. This parity exclusion uses only the numerator hypothesis.

Consequently one of $U,V$ is even. The displayed fraction is now in lowest terms, since $U^2+V^2$ is odd and prime to both $3$ and $U$. Thus $m=12^3U^2$ and $n=U^2+V^2$. The first identity and the numerator hypothesis imply $U=X^3$ for a positive integer $X$. The second gives $n>1$. The original Tate denominator criterion says $n=B^p$ with $B>1$ an integer. We have obtained
$$
                           V^2+X^6=B^p,\qquad \gcd(V,X)=1 .
$$
Theorem 1 of Michael A. Bennett and Imin Chen proves that $a^2+b^6=c^n$ has no solution in positive integers with $\gcd(a,b)=1$ for any integer $n\ge3$. It applies with precisely the original denominator exponent and no residual factor of $2$ or $3$. This proves (1). [Bennett and Chen, *Multi-Frey $\mathbf Q$-curves and the Diophantine equation $a^2+b^6=c^n$*, Algebra & Number Theory 6 (2012), p. 709, Theorem 1](https://msp.org/ant/2012/6-4/ant-v6-n4-p04-s.pdf#page=4). [Original denominator criterion](../results/R2-exact-tate-local-criterion.md).

The conductor and class-group discussion in the [earlier Fermat literature note](2026-11-12-fermat-literature-and-quadratic-factorization-resume2.md) concerns different signatures and the restricted Frey curves of R19. The present application needs the complete $(2,6,n)$ theorem. It complements the positive-square argument using the signature $(p,p,3)$; no local root-number or level-lowering hypothesis from that argument is needed here.