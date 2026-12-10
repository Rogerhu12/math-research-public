# The Gaussian spectrum on each native congruence class of the original Hermite indices

Let $C=s_{225}$ in the fixed additive coordinate of $E_1$, with period lattice $\Lambda=\Omega\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$. Use the Gaussian type $\tau=90\pi/(2\operatorname{area}\Lambda)$ and disk inner product
$$
 \langle f,h\rangle_R=\frac1{\pi R^2}\int_{|z|\le R}
                         \overline{f(z)}h(z)e^{-2\tau|z|^2}\,dA(z).
$$
The preceding [fixed-direction calculation](2026-12-10-concentrating-the-original-integral-double-difference-in-one-cm-direction.md) controls all rotations by powers of $u=(1+2\sqrt{-3})/(1-2\sqrt{-3})$. Its denominator and numerator ideals lie over 13. Write $U_\lambda f(z)=f(\lambda z)$ for $|\lambda|=1$. The canonical entire primitive $Z$ has no constant term, has Hermite coefficients $108h_n(C)/(u^n+u^{-n}-2)$ at positive indices divisible by six, and is zero in all other degrees. It satisfies
$$
                      (U_u+U_u^{-1}-2) Z=108C.                      \tag{1}
$$
The lower bound for the algebraic rotation divisor in the fixed-direction calculation gives its order two and type $\tau$. No choice of integral lift occurs in this definition.

For every $6\mid d$, and $a\bmod d$ with $6\mid a$, set
$$
          P_{d,a}f=\frac1d\sum_{\zeta^d=1}\zeta^{-a}U_\zeta f .
$$
This retains exactly the original Taylor indices $n\equiv a\bmod d$. For every $v\in K$ of norm one the following limits exist, and
$$
 \lim_{R\to\infty}\langle P_{d,a}C,U_vP_{d,a}C\rangle_R
          =\frac6d\lim_{R\to\infty}\langle C,U_vC\rangle_R .         \tag{2}
$$
We also prove absolute constants $c,C_1>0$, for this fixed original section and $u$, such that
$$
 \|P_{d,a} Z\|_R\ge
       \frac{c}{\sqrt d}\left(\frac{\log R}{\log(2d)}\right)^{3/2}
 \quad\text{if}\quad \log R\ge C_1(\log(2d))^2 .                    \tag{3}
$$
These estimates include $d=(p-\chi_K(p))p^j$ for both study-prime types. They also isolate $n=(p-\chi_K(p))p^j$ modulo $(p-\chi_K(p))p^{j+1}$, where the multiplier has exactly the prescribed $p$-adic valuation.

## The rotation correlations outside the CM field

Write $F=C$, $G=U_t C$ for $|t|=1$. The normalized functions $|F|e^{-\tau|z|^2},|G|e^{-\tau|z|^2}$ have the same uniform bound. The same holds for every magnetic translate
$$
                 T_vh(z)=e^{-2\tau\bar v z-\tau|v|^2}h(z+v).
$$
In the infinite-plane mean inner product these translations act isometrically. The section $F$ is fixed by $\Lambda$ and $G$ by $\Lambda'=t^{-1}\Lambda$, in their respective magnetic actions. The commutator pairing for $T_v,T_w$ is $\exp(\pm 2\pi i\,90\,\operatorname{Im}(\bar v w)/\operatorname{area}\Lambda)$.

If $t\notin K$ then $\Lambda\cap (90^{-1}\Lambda')=\{0\}$. Fix $v=\Omega$. The magnetic translates $T_{jv}G$, for arbitrary distinct integers $j$, belong to distinct characters of $\Lambda'$. They are orthogonal in any translation-invariant mean of the normalized products. All their pairings with $F$ have the same absolute value. Bessel's inequality with arbitrarily many translates makes this absolute value zero. This also gives convergence of the ordinary disk mean: for any subsequence on which the original pairing converges one can take a further diagonal subsequence for the countably many translates under the two lattice bases. The disk boundary error vanishes under each fixed translation, and the resulting mean has the invariance just used. If $t\in K$ the cross product is periodic on $\Lambda\cap\Lambda'$ after inserting the Gaussian, by the common degree-90 multiplier, so its disk mean exists.

Now $U_v$ commutes with the orthogonal disk projector $P_{d,a}$. Its mean pairing in (2) averages the correlations for $t=\zeta v$. Exactly the six $\zeta\in\mu_6$ lie in $K$. At those rotations $U_\zeta C=C$ and $\zeta^a=1$. All others have zero mean. This proves (2).

## A finite disk bound for the non-CM terms

Let $\zeta^d=1$, $\zeta\notin\mu_6$, and $t=\zeta u^k$. For an integer $L\ge2$ consider $T_{j\Omega}G$ for $1\le j\le L$. To distinguish two of their characters on $\Lambda'$, test its two basis vectors $t^{-1}\Omega$ and $t^{-1}\omega\Omega$, where $\omega=(-1+\sqrt{-3})/2$. For $1\le m<L$ the larger of the distances from one of their two commutator phases to one is, up to fixed metric constants, the torus distance from $90mt$ to $\mathcal O_K$. This follows by writing $m\Omega$ in the basis of $\Lambda'$ and using the integral symplectic area pairing, whose dual lattice is $\Lambda'$ itself.

Uniformly in $m,d,k$, this distance is at least
$$
         \exp\big(-C(1+|k|+\log(2L))\log(2d)\big)=:\eta .           \tag{4}
$$
Indeed take a nearest $\beta\in\mathcal O_K$. If $N\beta\ne(90m)^2$, the integer norm difference bounds the distance below by a fixed constant times $1/m$. In the equal-norm case $w=(\beta/(90m))u^{-k}$ belongs to $K$ with norm one and logarithmic height $O(1+|k|+\log(2L))$. If $w$ is a root of unity it belongs to $\mu_6$, and its distance from $\zeta$ is $\gg1/d$. Otherwise use $|\zeta-w|\ge|1-w^d|/d$ and the two-logarithm bound of [Baker and Wüstholz](https://doi.org/10.1515/crll.1993.442.19). Apply it to $d\log w-2h\log(-1)$ with $|h|\ll d$, taking the principal argument. The number field has degree two and the bound is uniform with the stated linear factor in the logarithmic height of $w$. This proves (4).

The disk average changes by $O(1/R)$ under translation by either basis vector of $\Lambda'$. The constant is uniform since their lengths and the normalized sup norms are fixed. Applying either translation multiplies an off-diagonal inner product of $T_{j\Omega}G$ and $T_{j'\Omega}G$ by the commutator phase, up to this boundary error. By (4), the off-diagonal entry is $O(1/(R\eta))$. The diagonal entries are bounded. The pairings of $F$ with these translates have absolute value at least $|\langle F,G\rangle_R|-O(L/R)$, using $T_{j\Omega}F=F$ and the translated disk. The Gram norm bound for these $L$ vectors, or Bessel's inequality for their synthesis map, gives
$$
           |\langle F,G\rangle_R|
                \ll L/R+ L^{-1/2} + (R\eta)^{-1/2}.                  \tag{5}
$$

## Uniformity in the selected indices

Write $v_0=\lim_R\|C\|_R^2>0$. For an integer $M\ge1$ consider $0\le j\le2M$. The Gram matrix of $U_u^jP_{d,a}C$ is an average of the correlations just estimated, with $|k|\le2M$. Its six CM terms have infinite-plane Gram matrix $(6/d)G$, where $G$ has diagonal $v_0$ and off-diagonal absolute entries bounded by $v_0\,13^{-|k|/2}$, as proved by the index-$13^{|k|}$ magnetic translate calculation. The difference between the CM disk and plane entries is $O(13^M/R)$ before the factor $6/d$, when $13^M\le R$. Therefore $G$ has lower bound $(1-2/(\sqrt{13}-1))v_0>0$, independently of $M$.

For the other roots choose $L=\lceil B d^2(M+1)^2\rceil$ with a sufficiently large fixed $B$. Formula (5) makes each such entry at most $\varepsilon/(d(M+1))$ for a sufficiently small prescribed $\varepsilon>0$, provided
$$
                \log R\ge C_2(M+\log(2d))\log(2d).
$$
Here (4) absorbs $\log L=O(\log(2d)+\log(M+1))$, and $C_2$ is fixed after choosing $\varepsilon$. Averaging over the non-CM roots preserves the entry bound. The row norm of this error matrix is $O(\varepsilon/d)$. The CM boundary error is smaller than a fixed small multiple of $1/d$ under the same condition, by enlarging $C_2$. This gives a lower Gram bound $c_2/d$.

Take $M=\lfloor c_3\log R/\log(2d)\rfloor$ with $c_3>0$ sufficiently small and the constant in (3) sufficiently large. The polynomial $P_M(t)=(1+t+\cdots+t^{M-1})^2$ has squared coefficient norm $\gg M^3$, whereas $P_M(t)(t+t^{-1}-2)=t^{-1}(1-t^M)^2$ has coefficient norm four in $\ell^1$. Apply $P_M(U_u)P_{d,a}$ to (1). The lower Gram bound and the isometry of rotations in the disk give (3).

## The local reading of the same fixed primitive

Let $p\notin S$, $p\ne13$, $r=p-\chi_K(p)$ and $t_p=v_p(u^r-1)-1$. The valuation is at a place over $p$, normalized by $v_p(p)=1$. It is unchanged by conjugation. The integer $t_p\ge0$ is finite since $u$ is not a root of unity. For $n=rp^j$ the canonical rotation multiplier has valuation $2(1+j+t_p)$. The [fixed-divisor comparison](2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md) gives the two conclusions
$$
 \begin{aligned}
 s_p<\infty,\quad 1+j>s_p:\quad&
   v_p(h_n(Z)/\Lambda_n)=s_p-1-j-2t_p,\\
 s_p=\infty:\quad&
   v_p(h_n(Z)/\Lambda_n)\ge-2t_p \quad(j\ge0).
 \end{aligned}
$$
For the first assertion its positive denominator exponent gives $v_p(H_n/\Lambda_n)=1+j+s_p$; for the second it gives $v_p(H_n/\Lambda_n)\ge 2(1+j)$. The same statements hold with $j=v_p(n/r)$ for every positive multiple $n$ of $r$. Thus unbounded negative valuations on the native indices of this fixed entire primitive detect finiteness of the whole usual primary group. The loss $2t_p$ is constant for each $p$; neither full residue order nor a nonzero first principal digit of $u$ is required. The complex estimate isolates those same congruence sectors, but does not bound their local valuations from above.
