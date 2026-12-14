# R4128 — A cubic character of one projective line computes the full tame trace in the rank-two Fermat derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-cubic-character-of-one-projective-line-computes-the-full-tame-trace-in-the-rank-two-fermat-derivative.md)。以下保留全部证明正文。

# A cubic character of one projective line computes the full tame trace in the rank-two Fermat derivative

Use the native crossed test for the Fermat cubics $F_n:x^3+y^3=n$, $n=19,37$, of [the two fixed rank-two curves](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md) and [the common adjoint and crossed product](../notes/2026-12-14-one-unprojected-theta-product-gives-both-the-crossed-first-derivative-and-the-equal-weight-adjoint-derivative-for-two-rank-two-fermat-cubics.md). Put $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$. At $n$ the reciprocal primitive rational cubic twists make the two inducing characters inverse to one another and supported at the same single prime $\mathfrak n$ above $n$. Mark that prime as the plus embedding and denote the first character on principal generators by $\xi(a_+)$. Thus $\xi$ is one of the two nontrivial cubic characters of $\mathbf F_n^\times$. It is trivial on the six units since $n\equiv1\bmod18$. The class number one property identifies the theta coefficients with sums over generators divided by six. At $3$ the inducing characters are unramified. The old displacement contributes the factor $9$ and replaces $N(a)$ by $9N(a)$.

Define $w(0)=0$ and put $w(s:t)=\xi(s/t)$ when $st\ne0$, with $w=0$ on the two coordinate axes. For nonzero vectors also use $w$ of their projective line. Fix a generator $\bar\lambda$ of the other prime above $n$. For integral $A,B\in\mathcal O$ on the shell
$$
             9N(A)+N(B)=np^k,\qquad p\nmid N(A)N(B),                    \tag{1}
$$
write $x'=(3A_+,B_+)$ and $y'=(3A_-,B_-)$ for their residual vectors at $n$. They are orthogonal. At least one is nonzero, since simultaneous vanishing would force $n^2$ to divide the left side of (1). Define $L(A,B)$ to be the line of $x'$ if it is nonzero and $(y')^\perp$ otherwise. Equivalently it is the row line of the determinant-zero matrix with rows $(3A_+,B_+)$ and $(-B_-,3A_-)$. Put $[s]=\log_p(s)/\log_p(1+p)$ in the marked study embedding, for $p$-units $s\in K^\times$.

In the native critical branch with trivial fixed half-twist the unnormalized trace from level $27n$ to level $27$ has exact first coefficient at index $p^k$, $k>0$,
$$
              H'_{n,p^k}=\frac{9\,\xi(3)^{-1}}{36}
                          \sum_{(1)}w(L(A,B))[A/B].                     \tag{2}
$$
With a fixed central multiplier $\Theta_0$ on the second input, insert $\Theta_0(N(B)/n)$ in the sum. A convention averaging the tame trace multiplies (2) by the fixed index inverse. The calculation below sums the $n+1$ cosets.

## The split local trace

At $n$ use coordinates $x=(3a_+,b_+),\,y=(3a_-,b_-)$ and the hyperbolic quadratic form $x\cdot y$. The local Schwartz function of the product is
$$
         \xi(3)^{-1}w(\bar x)\,
         {\bf1}_{\mathbf Z_n^2}(x){\bf1}_{\mathbf Z_n^2}(y).
$$
Here the bar denotes reduction to $\mathbf F_n$. Take the Fourier transform in $y$ for the conductor-zero additive character and self-dual measure and call the dual variable $z$. It replaces the last indicator by $\mathbf1_{\mathbf Z_n^2}(z)$. In this mixed model $\mathrm{SL}_2(\mathbf Z_n)$ acts by right multiplication on the columns $(x,z)$. An upper unipotent translates $z$ by a multiple of $x$ and the Weyl element interchanges the columns with one sign. These formulas follow by partial Fourier inversion in the hyperbolic Weil representation. Signs in the choice of Fourier transform do not change the line sums.

Dropping the common scalar, the sum over the stabilizer cosets of the first column line has finite value
$$
             \sum_{(u:v)\in\mathbf P^1(\mathbf F_n)}
                              w(u\bar x+v\bar z).                        \tag{3}
$$
This is the compact trace from $K_0(n)$ to the maximal compact since that stabilizer reduces to the triangular subgroup. An invertible column pair permutes the projective line, on which the sum of $w$ is zero. For a pair of rank one there is one kernel direction and every other direction maps to the image line, giving $n w(\operatorname{im})$. The rank-zero value vanishes.

If $\bar x\ne0$, the allowed $z$ are the inverse image of $\langle\bar x\rangle$ in $\mathbf Z_n^2$. Its volume is $1/n$. Fourier inversion gives $w(\bar x)$ times the indicators $y\in n^{-1}\mathbf Z_n^2$ and $x\cdot y\in\mathbf Z_n$. When $\bar x=0$, (3) is $n w(\bar z)$ on $\mathbf Z_n^2$. On the same enlarged $y$-lattice its inverse transform is the finite sum
$$
         \frac1n\sum_{s,t\in\mathbf F_n^\times}
             \xi(s)\xi(t)^{-1}e_n(s\,\overline{ny_1}+t\,\overline{ny_2}).
$$
It vanishes if either coordinate of $\overline{ny}$ vanishes. Otherwise the product of the two Gauss sums is $n\xi(-1)=n$ before inserting the two reciprocal character values. The result is $w((\overline{ny})^\perp)$. This proves the complete local trace, including the branch where the first row disappears.

## Returning to the classical Fourier coefficient

For the global theta series, acting by a finite local linear combination at $n$ replaces exactly this Schwartz factor. This follows from the theta transformation law, or from the adelic theta sum and strong approximation for $\mathrm{SL}_2$ applied to the $n+1$ cosets. The old displacement at $3$ and the primitive characters at the study prime are unaltered. The new global support allows precisely $a,b\in\bar\lambda^{-1}\mathcal O$ with $9N(a)+N(b)$ integral at $n$. Multiplying by $\bar\lambda$ yields (1) at Fourier index $p^k$. The nonzero row $x$ or the nonzero perpendicular row from $ny$ changes by a common unit in its two coordinates, hence gives exactly $L(A,B)$. Deletion of $p$-multiples on the second input forces $N(b)$ to be a unit at $p$. Since $9N(a)+N(b)=p^k$ and $k>0$, the first norm is also a unit at $p$.

At a finite wild specialization $\chi$ the variable crossed factor of each summand is $\chi([a]-[b])=\chi([A/B])$. The one-sided tame characters have already been included in (3). This proves the ordinary bounded power-series coefficient identity on all finite wild characters and hence as power series. Alternatively one may form the theta series with coefficients in each finite cyclic group ring and pass to the inverse limit. Differentiating at its centre gives (2). The two divisions by six count the independent choices of the two generators in the original theta sum.

For precision $p^b$, substitute (2) into the four-coefficient projector in the first linked paper at $k=b+4,b+5,b+6,b+7$, with the actual ordinary root, its complementary root, and the indicated tame normalization at zero. For $b=1$ the two residual shells are $np^6$ and $np^8$. The finite character in (2) records the complete tame trace. Possible cancellation in the sums over these actual shells remains an arithmetic condition for the unmodified first derivatives.
