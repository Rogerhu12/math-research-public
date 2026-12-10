# R1788 — A fixed Hankel sequence and the indispensable corner at infinity in the original inert test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md)。以下保留全部证明正文。

# A fixed Hankel sequence and the indispensable corner at infinity in the original inert test

Use the notation of [the level one projection](../notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md) at sufficiently large inert primes for $E_{225}$. We reduce that full projection to a single Hankel determinant and a column replacement, and give the exact rank of the long part away from the corner. Put $Q=E_4$, $R=E_6$, $\Delta=(Q^3-R^2)/1728$, $z=\Delta/Q^3$ and $I=R Q^{-1/2}$. All the series in $z$ below use the inverse of $z(q)=q+O(q^2)$. Put
$$
 \begin{array}{c|ccc|c}
  p & a&b&N& W(z)\\ \hline
 12m+5 & 2m & m &3m+1 & E_2^2 Q^{-3/4}\\
 12m+11&2m+1&m+1&3m+3&E_2^2 Q^{3/4}/R
 \end{array}
$$
where $E_2=q\,d\log\Delta/dq$. Each $W$ is a **fixed** series in $\mathbf Z[1/2][[z]]$ and $w_k=[z^k]W$. Write $F=d^{-1}\operatorname{Tr}(M_c\phi^p)$ as before. Form
$$
     L=(w_{m+1+i+j})_{0\le i,j\le b},\qquad
     y_i=[z^{a+1+i}](F/I),\qquad 0\le i\le b.
$$
Let $L[y]$ replace column $b$ by $y$. Then
$$
   \boxed{\quad \det L\ne0\bmod p,\qquad
           \mathcal B_{p,c}(\phi)=-144 d\,\frac{\det L[y]}{\det L}.
       \quad}                                                      \tag{1}
$$
The determinant without replacement admits an exact description. Modulo $p$, through degree $p-1$, $W$ has a partial fraction representation
$$
             W(z)=T(z)+\sum_{\nu=1}^b \frac{v_\nu}{1-\lambda_\nu z}
                                                  \pmod {z^p},      \tag{2}
$$
where the $\lambda_\nu$ are distinct and nonzero, $v_\nu\ne0$, and $\deg T=m+1$ **exactly**. The finite poles represent all supersingular moduli with $j\ne0$ and $\lambda_\nu$ are their $j$-invariants. Consequently
$$
       \det L=[z^{m+1}]T\ \prod_{\nu=1}^b v_\nu\lambda_\nu^{m+3}
                   \prod_{\nu<\mu}(\lambda_\mu-\lambda_\nu)^2.       \tag{3}
$$
Deleting only the polynomial contribution in the corner $(0,0)$ makes the rank $b$ identically. The arithmetic rank loss in (1) uses the actual $y$ and retains that corner.

## Descent to multiplication

There is a modular form $C$ of weight $p+1$ with expansion $E_2$ and restriction $12 A'$ at $A=0$. Indeed take on the noncuspidal locus
$$
                   C=12\,dA + A\,d\log\Delta
$$
in a local frame, using Kodaira–Spencer. On changing frame the correction is a multiple of $12(p-1)+12$, zero in the residue field. The logarithmic derivative is regular in the logarithmic cotangent sheaf at the cusp. The expansion follows from $A(q)=1$. Thus $C$ is a unit on the Hasse divisor in any local frame. We may use the direct sum
$$
              M_{3p+3}= A M_{2p+4}\ \oplus\ C^2 M_{p+1}.
$$
Intersection zero follows from the simple Hasse zeros and $M_2=0$, as for the theta square. The dimensions on both sides are $N+1=a+b+2$. Write $F=A H+C^2 h$ in this decomposition, with **both** $H,h$ allowed constants. At supersingular points division by $A'^3$ gives $144 h/A'$. The residue calculation on the fine curve in the level one projection proves
$$
                    \mathcal B_{p,c}(\phi)=-144 d\,[q^0]h .
$$
In particular the normalization has changed from that of the theta-square decomposition.

Take $I_p=R Q^{(p-1)/2}$, $J_p=R Q^{(p-5)/4}$ in the first case and $I_p=R Q^{(p-1)/2}$, $J_p=Q^{(p+1)/4}$ in the second. We have
$$
       H=I_p P(z),\quad h=J_p B(z),\quad
              \deg P\le a,\ \deg B\le b
$$
by the level one bases. Consequently in expansions
$$
         F/I_p=P(z)+\frac{C^2 J_p}{A I_p}B(z).
$$
Up through $z^{p-1}$ the left side agrees with $F/I$, and the multiplier of $B$ with $W$, because the discarded factors are fractional powers of $Q^p$ with constant term one. This use of Frobenius is valid in either $q$ or $z$. Taking rows $a+1$ through $N$ gives $L$ times the reversed coefficient column of $B$, since $a+1-b=m+1$. The coefficient sought is the last one. This proves (1) once invertibility is shown.

## All poles and the rank at the two edges

By the level one polynomial ring, in the two respective cases write
$$
 \begin{array}{c|cc}
  & A & C\\ \hline
 12m+5 & Q^{3m+1}U(z) & R Q^{3m}V(z)\\
 12m+11& R Q^{3m+1}U(z) & Q^{3m+3}V(z).
 \end{array}
$$
Here $U(0)=V(0)=1$, $\deg U=m$, $\deg V=b$. For the degrees, the exponents give the upper bounds immediately, and $A$ already has the factor $Q$. At $Q=0$ it has simple order on a full prime-to-$p$ level, and $C$ is nonvanishing. Thus neither leading term can be lost. More explicitly one may use the short Weierstrass chart with a frame, where $Q,R$ are independent and one can take an étale cover adding the level. At $R=0$ the same argument gives $U(1/1728)\ne0$ in both cases. In the first case this follows from the factor $R$ of $C$, and in the second from the simple zero of $A$. In the second case also $V(1/1728)\ne0$. The other roots of $U$ are simple and disjoint from the roots of $V$ by the same divisor argument. It follows that
$$
           \frac{C^2 J_p}{A I_p}=
             \begin{cases}
              (1-1728z)V(z)^2/U(z),\\
              V(z)^2/\big((1-1728z)U(z)\big)
             \end{cases}
$$
has $b$ distinct finite simple poles, none at zero, and the polynomial part has degree $m+1$. This proves (2) including the possible elliptic modulus $1728$. The modulus zero is at infinity.

The proper fraction in (2) contributes rank $b$ on the square of size $b+1$ by the Vandermonde factorization. Its minor deleting the first row and column is the product of the two factors following $[z^{m+1}]T$ in (3). The polynomial part contributes only at the upper left, proving (3) and invertibility. In fact any consecutive square of side $s\ge b$ with starting suffix $k\ge m+2$ and $k+2s-2<p$ in this same Hankel array has rank exactly $b$, since it factors through the same nonzero weights multiplied by $\lambda_\nu^k$, and its initial $b$-square is invertible. This latter rank bound is universal. It cannot by itself imply the additional vanishing of $\det L[y]$ or produce a prime of nonvanishing.
