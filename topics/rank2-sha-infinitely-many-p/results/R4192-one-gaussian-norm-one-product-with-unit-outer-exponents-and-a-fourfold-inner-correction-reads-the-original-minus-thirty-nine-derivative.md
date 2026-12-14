# R4192 — One Gaussian norm-one product with unit outer exponents and a fourfold inner correction reads the original minus-thirty-nine derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-gaussian-norm-one-product-with-unit-outer-exponents-and-a-fourfold-inner-correction-reads-the-original-minus-thirty-nine-derivative.md)。以下保留全部证明正文。

# One Gaussian norm-one product with unit outer exponents and a fourfold inner correction reads the original minus-thirty-nine derivative

Use the exact two-shell table of [the inert-three trace](../notes/2026-12-14-the-complete-inert-three-table-removes-the-tame-trace-and-its-odd-part-is-exactly-one-half-of-the-original-gaussian-derivative.md). Its two-shell coefficients after removing the fixed normalization are $9S_{9n}+c_k S_n$, and the only rank-two central constituent is that of $E_{-39}:y^2=x^3+39x$. Let $n=p^r$ with $p$ splitting in $\mathbf Z[i]$ on the distinguished set of the linked comparison. Exclude the fixed bad primes. Incorporate the factors $9,c_k$ into the character value $W$, leaving out the common factor $8/16$. More explicitly the outer shell is $8Na+Nb=117n$ and the inner shell is $8Na+Nb=13n$. Both require Gaussian units at $3$ and $p$ (meaning units in the respective local algebras), with the one-sided thirteen character $W_{13}$ of that calculation. The two character values are respectively
$$
 W=9W_{13}\omega^{k+4}(a)\omega^{-k}(b),\qquad
 W=c_k W_{13}\omega^{k+4}(a)\omega^{-k}(b).
$$

Let $\Gamma=\xi_{13}(-1/8)=\pm i$. Define an ordinary integer at each pair by
$$
         e(a,b)=\frac{W-\Gamma\bar W}{9(1-\Gamma)}.
$$
A zero projective character gives zero exponent. Every nonaxis outer exponent is $\pm1$, and every inner exponent lies in $\{0,4,-4\}$. Form the genuine norm-one rational torus point
$$
    Z_{p,r}=\prod_{a,b}
             \left(\frac{a\bar b}{\bar a b}\right)^{e(a,b)}
                    \in\mathbf Q(i)^\times,\qquad Z_{p,r}\bar Z_{p,r}=1.   \tag{1}
$$
The product includes both shells. The following statements retain the entire finite precision of the actual projected derivative. Write $[u]=\log_p(u)/\log_p(1+p)$ in the marked split embedding, $R=b_0+4$ and $\beta$ for the nonunit Frobenius root of the common level-$32$ weight-two form. Put
$$
  \mathscr P_R z=z_{R+3}-\beta z_{R+2}-z_{R+1}+\beta z_R.
$$
Up to the previously specified central unit factors, the projected unnormalized derivative has the congruence
$$
  \mathscr P_R\big((9S_{9p^r}+c_kS_{p^r})'(0)\big)
        \equiv\frac{9(1-\Gamma)}8\,\mathscr P_R [ Z_{p,r}]
                                       \pmod {p^{b_0}} .                  \tag{2}
$$
Here the indicated prefactor is a unit for $p>3$. The left side is the numerator before division by the known unit denominator of the ordinary projector. The fixed multiplier $9s(1/9)$ from the radial adjustment is also a unit. As in the original raw comparison, the congruence generator and the tame unit normalize the projected scalar, and a nonzero reading gives a nonzero original derivative.

## The conjugate and the norm

The single split-thirteen character satisfies
$$
          W_{13}(\bar a,\bar b)=\Gamma\,\overline{W_{13}(a,b)}.
$$
Indeed complex conjugation sends the chosen row line to its perpendicular followed by scaling its first coordinate by $t_+/t_-$, where $Nt=8$. The perpendicular inverts the ratio and inserts a minus sign. Including $\xi(t_+)^{-1}$ gives exactly $\xi(-1/8)$. This also handles a zero first row using the other row, and interchanges axes. In $\mathbf F_{13}$ the element $-1/8=8$ is the cube of the generator $2$, so a primitive quartic character has value $\pm i$ there.

At three the Frobenius is cubing. Conjugating the bare part there gives its complex conjugate times $\theta(a/b)$ for $\theta=\omega^4$, since $3=-1+4$ on odd exponents modulo eight. The latter quadratic character equals $+1$ outside and $-1$ inside, as the corresponding norms of $b/a$ modulo three are $1$ and $-1$. The inner constant $c_k$ is purely imaginary. Hence the **completed** values on both shells satisfy
$$
                        W(\bar a,\bar b)=\Gamma\bar W(a,b).               \tag{3}
$$
The outer values are in $9\mu_4$, on the nonaxis support. The inner values are in $18(1+i^k)\mu_4$, since $b/a$ is in $(1+i)\mu_4$ modulo three. These two lists and $\Gamma=\pm i$ give the asserted integer exponents directly. On the inner list the projection vanishes on one opposite pair of phases and is $\pm4$ on the other. The formula does not assume equal numbers of the phases on any particular norm shell.

The norm equation gives $Na/Nb\equiv-1/8\bmod p^r$, so
$$
 [Na/Nb]\equiv[-1/8]\pmod {p^{r-1}}.
$$
Thus a partition by this rational norm modulo $p^{b_0}$ has only one occupied bin for the four required radii. Its contribution to the projected first derivative is zero to this precision. Indeed the weight-$0$ coefficient after the same four-term projection is exactly zero: it is the level-$32$ projection of the central test with $L(E_{-39},1)=0$ in the true factorization. The [finite ordinary projector](../notes/2026-12-14-the-gaussian-rank-two-quartic-block-has-a-one-sided-triple-product-and-an-exact-dyadic-eight-projective-trace.md) at the trivial character gives that equality for every $R$ used here.

Now $[a/b]=([Na/Nb]+[a\bar b/(\bar a b)])/2$. The latter logarithm changes sign under $(a,b)\mapsto(\bar a,\bar b)$ in each physical shell. Applying (3) to this part gives another factor $1/2$ and replaces $W$ by $W-\Gamma\bar W$. Including the common $8/16$ gives (2).

For a test entirely in the Gaussian integers, take an integer $b_\beta$ representing $\beta\bmod p^{b_0}$. Set
$$
   Z^*=\frac{Z_{p,R+3}}{Z_{p,R+1}}
                        \left(\frac{Z_{p,R}}{Z_{p,R+2}}\right)^{b_\beta}.
$$
Then (2) is nonzero at the specified precision exactly when $(Z^*)^{p-1}\not\equiv1\bmod\mathfrak p^{b_0+1}$. Since its conjugate is its inverse, the congruence holds or fails simultaneously at both primes over $p$. The choice of the lift of $\beta$ does not affect this test. At $b_0=1$ one can take $b_\beta=0$, leaving only the ratio of the norm-one products at radii eight and six. The existence of infinitely many successful primes or depths, which would imply finiteness of the full usual primary on a fixed rank-two curve, remains open.
