# R10. The first Bockstein of the actual joint inert block is surjective

At each sufficiently large inert prime, the joint integral matrix of the first $p^2$ indices of the original two Kronecker arrays, with the common row $k=0$ deleted, has **exactly four nonunit elementary divisors, all equal to $p$ up to units**. It has full row rank over the local field. Its integral cokernel is $(\mathcal O/p)^4$. The same statement holds before deletion for the augmented matrix with the true row $h_{0,l,d}=f_d^{(l)}(0)$. This concerns the horizontal concatenation of the two inputs, with a separate source for each. The resulting elementary divisors leave open the determinant valuations of a fixed single-curve square minor as its size tends to infinity.

## Local model and the low coordinates of an actual divided column

Pass to a common unramified integer ring $\mathcal O$ containing the entries and the residue coefficients; it suffices to prove the assertions after faithfully flat unramified scalar extension. Write $\kappa$ for its residue field. Use [R5](R5-inert-kronecker-block-and-its-exact-rank.md) for the two original kernels $H_d$, their integral completed coefficient functions $H_{d,k}$, the commuting invariant derivations $\mathcal D,L$ on the fixed vector extension, $LH_{d,k}=k H_{d,k-1}$, and $\mathcal D^p\equiv\eta_p L\bmod p$. Fix one common integral unit lift $\eta$ of $\eta_p$, so $\Theta=(\mathcal D^p-\eta L)/p$ preserves the integral local algebra on the open where we apply it, and commutes with $\mathcal D,L$. This does not require a bound on the fiber degree: R5 proves integrality of every indicated $H_{d,k}$ on the same open, and the restricted derivation identity holds on its whole special fiber.

Write $k=a+pi$, $l=b+pj$ with digits in $[0,p-1]$. Put $t=p-1-i$, $v=p-1-b$. Let $M_d$ be the integral matrix of the entries $h_{k,l,d}$ divided by the common row unit $a!\eta^i$ and column unit $b!\eta^j$, labeling the target by $X^aY^t$ and the source by $X^jY^v$. Use $M=(M_{137}\ M_{219})$. Its reduction is multiplication and addition by $G_d$ in $T=\kappa[X,Y]/(X^p,Y^p)$, where
$$
   g_{u,w,d}=[X^uY^w]G_d=h_{u,w,d}/(u!w!)\bmod p
        \qquad(0\le u,w<p).
$$
Extend $g$ by zero outside these indices. By [R7](R7-original-pair-of-inert-blocks-with-four-dimensional-cokernel.md), the common quotient $Q=T/(G_{137},G_{219})$ has basis $1,X,Y,XY$, the classes of total degree at least three are zero, and the degrees $0,1,2$ have dimensions $1,2,1$. In the ordinary formal ring $B=\kappa[[X,Y]]$, using the displayed polynomial representatives, R7 also proves $\mathfrak m^3=\mathfrak m(G_{137},G_{219})$.

For any row $a+t\le2$ and source digit $j\in\{p-3,p-2,p-1\}$, all source columns in question have an integral entry divisible by $p$ in that row. Their exact divided value there is
$$
 \frac{M_d[(a,t),(j,v)]}{p}\bmod p
    =\eta_p^{-1}(t+1) g_{p+a-j,\,t+1-v,\,d}.                  \tag{1}
$$
In particular this value also records every vanishing for $v>t+1$. We verify it on the actual integral lifts. Discard $p<11$, so $j>a+1$ and $k\ge j$. On $H_{d,k}$, expand
$$
   \mathcal D^{pj+b}=(\eta L+p\Theta)^j\mathcal D^b .
$$
The term with one $\Theta$ contains $p(k)_{j-1}$, divisible by $p^2$ since the consecutive factors include $k-a=pi$. All terms with two or more $\Theta$ are zero modulo $p^2$. Thus the original unnormalized entry reduces to $\eta^j(k)_j h_{k-j,b,d}$ modulo $p^2$. Put $n=p+a-j$, so $k-j=n+p(i-1)$ and $0\le n<p$. R5's residual recurrence gives $h_{k-j,b,d}=\eta_p^{i-1}(b)_{i-1}h_{n,b-i+1,d}$ if $b\ge i-1$, and zero otherwise. The other factor has exactly one $p$ since $0<i<p$. It satisfies
$$
   (k)_j/p\equiv i\,a!(-1)^{j-1-a}(j-1-a)!\pmod p .
$$
Wilson's theorem gives $(-1)^{j-1-a}(j-1-a)!n!=-1\bmod p$, because $j-1-a=p-1-n$. Canceling the row and column units and using $-i=t+1\bmod p$, $b-i+1=t+1-v$ proves (1). No transposed integral operator or commutation of two divided lifts has been assumed.

## Four genuine kernel inputs

For an exponent pair $(A,T_0)\in\{0,1\}^2$ set $U=X^AY^{T_0+1}$. Since $X^3\in(G_{137},G_{219})$ in $B$, fix ordinary integral-residue formal series $A_{137},A_{219}\in B$ with
$$
                  \sum_d G_d A_d=X^3 .                          \tag{2}
$$
For a Laurent series with at most three negative $X$-powers, use $[\ ]_{<0}$, $[\ ]_{\ge0}$ to discard respectively the nonnegative or negative $X$ powers. Define
$$
 \lambda_d=[X^{A-3}Y^{T_0+1}A_d]_{<0},\qquad
 \epsilon_d = X^p\lambda_d\pmod {Y^p}.
$$
The vectors $\epsilon_d$ lie in $T$, on the indicated three $X$-digits. Equation (2) gives an equality in the untruncated formal ring
$$
   B_U:=\sum_d G_d\lambda_d
       =U-Y^{T_0+1}\sum_d G_d [X^{A-3}A_d]_{\ge0}\in B .       \tag{3}
$$
The negative $X$-powers have canceled. Consequently $\sum G_d\epsilon_d=0$ in $T$: before the $Y$-truncation the product is divisible by $X^p$, and discarding $Y^p$ in the sources makes no change in $T$. Take arbitrary integral lifts of the finitely many coefficients of these two original source vectors, setting off-support coefficients to zero. Their joint image under $M$ is an actual **entire** column combination divisible by $p$. Its residue after division, taken in $Q$, is the Bockstein on the genuine kernel input. Changing any lift adds an element of the residual image.

To compute that class it suffices by R7 to determine the entries of total degree at most two. Equation (1) identifies them with the same entries of
$$
                    \eta_p^{-1}\partial_Y B_U .                  \tag{4}
$$
Indeed $[X^aY^{t+1}]G_d\lambda_d$ sums exactly $g_{p+a-j,t+1-v,d}$ with the chosen coefficients. For $t+1\le3$ the truncation at $Y^p$ cannot change the answer. The derivative in (4) is an ordinary formal derivative on the final residue polynomials. In deriving the divided entries in (1) all operators on the genuine functions were applied integrally first.

In (3) the last sum is in $\mathfrak m^2$ because both $G_d$ have order two. Hence the four outputs in $Q$ are respectively
$$
 \eta_p^{-1}\big((T_0+1)X^AY^{T_0}+O(\mathfrak m^{T_0+2})\big).   \tag{5}
$$
The error has strictly greater degree because $A\le1$. The leading terms of (5) give a basis on the associated graded of $Q$. Thus these four actual divided column combinations span $Q$.

## The integral cokernel

For a matrix over a discrete valuation ring, the map
$$
 \ker(\bar M)\longrightarrow\operatorname{coker}(\bar M),\qquad
        u\longmapsto M\tilde u/p\bmod (p,\operatorname{im}\bar M)
$$
has image on a Smith summand of exponent exactly one and zero image on a summand of exponent at least two or on a free cokernel summand. This follows by diagonalizing with invertible integral row and column operations or directly from the exact sequence of reduction modulo $p^2$. Equations (1)–(5) make this map surjective. Since $\dim Q=4$, all four positive elementary-divisor exponents are exactly one and there is no free cokernel.

For the genuine matrix with only positive $k$, deletion of $k=0$ is the integral projection by the corresponding one-dimensional coordinate line. By R7 its residue lies in the joint image: it is $Y^{p-1}\in\mathfrak m^3$. Its integral class in the augmented cokernel therefore belongs to $p$ times that cokernel, which is zero by what we just proved. The integral target projection consequently has the identical cokernel. Restoring an artificial identically zero raw row would add a free cokernel line; it is not the augmented matrix considered above.

This computes the first joint Bockstein and the full finite length without any assumption on either usual primary group. The source in (2) uses both original curves. It gives no individual upper valuation for the one-curve determinants from R4.
