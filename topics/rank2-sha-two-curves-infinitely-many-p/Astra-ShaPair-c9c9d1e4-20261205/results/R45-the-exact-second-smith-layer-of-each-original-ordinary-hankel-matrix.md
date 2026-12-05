# R45 — The exact second Smith layer of each original ordinary Hankel matrix

For $d=137,219$ take the actual rational function $g_d=(f_d+f_d\circ[i])/(2\bar\lambda\sqrt d)$ of R41. Let $p$ be a sufficiently large ordinary prime, $m=(p-1)/4$, and $u\ge1$ an arbitrary integer. For a relative-density-one set of split primes, simultaneously for both $d$ and all $u\ge1$, the $2m$ elementary divisor valuations over $\mathbf Z_p$ of the true matrix
$$
              \big(D^{4(u+i+j)}g_d(O)\big)_{0\le i,j<2m}
$$
are exactly $0$ with multiplicity $m$ and $2$ with multiplicity $m$. We identify every two-by-two conditional determinant, after removal of its two row/column divisors, with a unit times the $p$th power of a single fixed nonzero rational function at the corresponding etale point.

Here a conditional determinant means the two-by-two block at one nonzero additive spectral node; the stated elementary-divisor result has no additional arithmetic hypothesis on the usual Tate–Shafarevich group.

The fixed-division Miller normalization, the complete additive spectral expansion of the original $g_d$, and the first ordinary layer are given in R44. The integral operator and the Hasse translation on all Miller lines are from R41. The mother topic's [raw Hankel note](../../../rank2-sha-infinitely-many-p/notes/2026-12-05-raw-original-hankel-operations-and-their-conditional-blocks.md) gives the general conditional blocks and the full first-layer result on its Eisenstein CM example. Its R1138 establishes the fixed dual primitive and its isogeny self-duality there. The original Gaussian fixed Fourier kernels and the finite marked divisor transform already appear in [a091 R7](../../Astra-2Sha-a091f83b-20261203/results/R7-fixed-dual-functions-for-every-original-additive-division-packet.md) and [a091 R17](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md). The new fixed function below is the determinant of the second normalized layer.

### Integral operations on the original matrix

Keep the notation of R41 and R44, including $H=E[\bar\pi]$, $\alpha=a_p\bmod p$, $U=(D^p-a_pD)/p!$, and the R41 reduction $\bar U=\Delta+cD$. The numerator of $U$ maps the integral functions on the smooth regular open to $p$ times those functions. Thus $U$ is an integral operator, commutes with $D$, and can be iterated there. All our evaluations at $O$ take place in that integral regular open.

In both rows and columns subtract $a_p$ times each of the first $m$ indices from its index $m$ places later. These are unitriangular operations on the integral matrix. Index the resulting entries by $(a,j),(b,k)$ for $a,b=0,1$ and $0\le j,k<m$. Divide each later row and each later column by $p!$. The new matrix is *integral*: each entry equals in characteristic zero
$$
        \big(U^{a+b}D^{\,4(u+j+k)-a-b}g_d\big)(O).                    \tag{1}
$$
Indeed $4m=p-1$ and all displayed derivative powers are positive since $4u\ge4$. Reduction now commutes with applying each operator. In the first layer the factors $(\pm1)$ implicit in $p!/p$ were retained by using $p!$ throughout here.

Put $a_X=\operatorname{Res}_{-X}(g_d\omega)$ for the complete actual poles $-X$. In particular $a_X^{1/p}=(p/d)a_X$ at the ordinary prime by the explicit coefficients in R44. Let $N$ be the fixed prime-to-study-prime covering integer there, and $K_X$ its normalized division function. Write $W=[N]Z$ for $Z\in H-\{O\}$, $\lambda_W=Db_W/b_W$, $h_W(X)=(y(X)+y(W))/(x(X)-x(W))$, and $l_W=\lambda_W L(\lambda_W^4)$. Define three characteristic-zero rational functions of $Z$
$$
\begin{split}
 B_0&=\sum_X a_X K_X(Z),\\
 B_1&=\sum_X a_X K_X(Z)h_{[N]Z}(X),\\
 B_2&=x([N]Z)B_0+2\sum_X a_X x(X)K_X(Z),\\
                       F_d&=B_0B_2-B_1^2.                              \tag{2}
\end{split}
$$
All are rational over $\mathbf Q$ by Galois equivariance of the entire lists, the fixed cover and the chord. The point $W$ has order $p$, so $W\ne\pm X$, and these evaluations are regular at every nonzero $Z\in H$.

For a generic evaluation variable $Y$, R44 gives $\Pi_W g_d(Y)=\alpha^{-1}\sum_X a_X b_W(Y+X)$ (same comparison of the complete principal parts as R44 (3)). R41 gives $\Delta b_W/b_W=h_W^p-l_W$ and $\Delta(b_Wv^p)/b_W=(h_W^p-l_W)v^p+(Dv)^p$. The operators $D,\bar U,\Pi_W$ commute, as $\bar U$ reduces a polynomial in $D$ that commutes in characteristic zero and $\Pi_W$ is a residual polynomial in $D$. Set $s_W=c\lambda_W-l_W$, $k_d=\alpha^{-1}(p/d)$, and
$$
 M_j(W)=(\bar U^j\Pi_W g_d)(O),\qquad 0\le j\le2 .
$$
The chord equality $h_W(X)^2+D_X h_W(X)=2x(X)+x(W)$ now gives
$$
  M_0=k_d B_0^p,\quad
  M_1=k_d(B_1^p+s_W B_0^p),\quad
  M_2=k_d(B_2^p+2s_W B_1^p+s_W^2 B_0^p).
$$
Here (2) of R44 replaced every $b_W(X)$ by $K_X(Z)^p$. In particular
$$
                 M_0M_2-M_1^2=k_d^2 F_d(Z)^p .                        \tag{3}
$$
The universal $L$ coefficients and the translation-coordinate scalar cancel *in the determinant*, with the entire signed marking retained.

We specify the residual matrix reduction. Since $\bar U$ and $D$ commute, the $W$ component of (1) is
$\lambda_W^{4(j+k)}\lambda_W^{4u-a-b}M_{a+b}(W)$. The zero component vanishes by the positive powers in (1). Four $W$'s give each fourth power of $\lambda_W$ and the second factor is the same on the four. Indeed $[i]^*D=i^{-1}D[i]^*$ and $[i]^*\bar U=i^{-1}\bar U[i]^*$, the latter from the integral formula and $p=1\bmod4$. Since $g_d$ and $O$ are fixed, changing the eigenvalue from $\lambda$ to $i\lambda$ multiplies $M_j$ by $i^j$. Thus multiplying by $\lambda^{-j}$ removes the character. The common $m$-row Vandermonde in the distinct nonzero $\lambda_W^4$ is invertible, in both row blocks and column blocks. Over the residue algebraic closure the normalized matrix is consequently congruent to the direct sum over the $m$ orbits of
$$
        4\lambda_W^{4u}
         \begin{pmatrix}M_0&W_1\\ W_1&W_2\end{pmatrix},
        \qquad W_1=\lambda_W^{-1}M_1,\quad W_2=\lambda_W^{-2}M_2.       \tag{4}
$$

### A genuine simple pole of the complete signed determinant

We first record the common leading coefficient of $K_X$. The variable Miller function $M_{N,Z}(X)$ of R44 as $Z\longrightarrow O$ with $X\ne O$ fixed has leading term $(-1)^{N-1}N z^{1-N}$ in the invariant complex parameter $z$. For completeness it is the product of the normalized chords
$s([j]Z,Z)-s(X,-[j+1]Z)$, $1\le j<N$, with the tangent chord for $j=1$. Each factor has divisor $[[j]Z]+[Z]-[[j+1]Z]-[O]$ as function of $X$, with leading coefficient 1 at $X=O$, and leading coefficient $-(j+1)/j$ at degree $-1$ as function of $z$. For the latter use $x(z)=z^{-2}+O(z^2),y(z)=-z^{-3}+O(z)$; the two slopes give $-(j^2+j+1)/(j(j+1)z)$ and $1/((j+1)z)$, with the same tangent limit for $j=1$. Since $M_{N,X}(Z)$ has leading term $z^{-N}$, R44's formula yields
$$
                    K_X(Z)=-1/(Nz)+O(1)\quad (Z\to O)
$$
for every label. At $S\in E[N]$, therefore, its coefficient of $(Nz)^{-1}$ in local $Z=S+z$ is $-e_X(S)$, where $K_X(S+z)/K_X(z)=e_X(S)$. This is a perfect finite pairing: distinct $X$ give distinct characters of $S$ by (1) of R44, and the character of $X+Y$ is their product since $K_XK_Y/K_{X+Y}$ has divisor pulled back by $[N]$ from the principal divisor $[X]+[Y]-[X+Y]-[O]$ (with $X+Y=O$ use $K_XK_Y$). Thus every additive character on the subgroup carrying the labels is obtained by some $S$.

Write $w=Nz$ near $Z=S$, so $W=[N]Z$ has invariant parameter $w$. Put $C_x=\sum a_X x(X)K_X$, $C_y=\sum a_X y(X)K_X$. These have at most simple poles at $S$. Expansion of the chord as the *second* argument $W$ tends to $O$ gives
$$
 h_W(X)=w^{-1}+x(X)w-y(X)w^2+O(w^3),\qquad
 x(W)=w^{-2}+O(w^2).
$$
Hence $B_1=w^{-1}B_0+w C_x-w^2 C_y+O(w^2)$ and $B_2=x(W)B_0+2 C_x$. Substitution into (2) gives
$$
               F_d=2w B_0 C_y+O(1).
$$
Indeed the remainder in $B_1$ after retaining the displayed terms is $O(w^2)$, so its cross term with $w^{-1}B_0=O(w^{-2})$ is bounded. The coefficient of $w^{-1}$ in $F_d$ is therefore $2$ times the product of the two finite transforms
$$
                     \sum_X a_X e_X(S),\qquad
                     \sum_X a_X y(X)e_X(S).                            \tag{5}
$$

We prove both factors are nonzero for the same $S$. Work on the marked subgroup $E[d\bar\lambda]\cong\mathbf Z[i]/d\bar\lambda$ using the generator $\beta/(d\bar\lambda)$. The complete residue function $X\mapsto a_X$ is a nonzero constant times a primitive multiplicative character on this ring, extended by zero. In fact on classes $b\equiv1\bmod\bar\lambda$ the unprojected divisor has coefficient $2(Nb/d)$ at $b\beta/(d\bar\lambda)$ and the opposite coefficient at the negative mark; see R43 (1) and its original divisor, or a091 R17. The projection defining $g_d$ gives residues $r_{iP}=i r_P$. Also $r_{-P}=-r_P$. Thus the complete character is $\theta(b)=\epsilon(b)(Nb/d)$ up to a common constant, where $\epsilon(b)\in\mu_4$ is the unique unit congruent to $b\bmod\bar\lambda$. This is primitive at the dyadic place since its order is four and the unit group one conductor lower has order two. At each odd prime ideal over $d$, the norm Jacobi character is a nontrivial residue-field quadratic character (including the inert prime $3$ by surjectivity of the finite-field norm). The ideal $(d)$ is squarefree in $\mathbf Z[i]$, and these characters are all primitive.

The first expression in (5) is consequently nonzero at *every* primitive additive character on the marked ring. Indeed multiplication by units makes all these transform values proportional, a nonprimitive frequency is killed by primitivity of $\theta$ on the appropriate conductor kernel, and the finite Fourier transform of the nonzero $\theta$ cannot vanish identically. The CRT separates all local factors, including the dyadic conductor.

To show the second expression is nonzero at *some* such character, at each odd residue-field factor restrict its additive Fourier matrix to nonzero input and nonzero output. This square matrix is invertible: if a function extended by zero at zero has transform supported at zero, it is constant and hence zero. Their tensor product is invertible. At the dyadic factor the additive characters of full conductor are exactly those nontrivial on the unique minimal nonzero ideal $(1+i)^2/(1+i)^3$, of size two. On the marked curve its nonzero point is $T_0=(0,0)$ (the nonzero kernel point of $[1+i]$). If every all-primitive value of the second transform vanished, first invert the restricted odd matrices for each primitive dyadic frequency, using the support of $a_X$ on odd units. Fourier inversion in the dyadic coordinate would imply that $X\mapsto a_X y(X)$ is invariant under $T_0$ at each fixed odd-unit coordinate. But $a_{X+T_0}=-a_X$ at primitive $X$, since translation by this order-two ideal takes every dyadic unit class to its negative. The addition law gives $y(X+T_0)=y(X)/x(X)^2$. Therefore the difference of the two weighted values is
$$
                 a_X y(X)(1+x(X)^{-2})\ne0 .
$$
Indeed $X$ has nontrivial odd component of exact order $d$, whereas $y(X)=0$ forces order two and $x(X)^2=-1$ gives $2X=(0,0)$ by doubling. This proves the simultaneous nonvanishing in (5). The simple pole of $F_d$ is genuine.

### Lifting the second layer

The two fixed rational functions $F_d,B_0$ are nonzero for both curves; $B_0$ already has the nonzero primitive coefficients in (5). Their geometric zeros lie in a fixed number field. The argument of R44 (6) excludes only $O(\sqrt X)$ split primes up to $X$ for which any such zero reduces to a nonzero point of $H$, with implied constants depending only on the original data: a bounded power of the nonzero integer trace $a_p$ would be 1 modulo $p$, and the possible nonzero even traces in a dyadic window have size $O(\sqrt X)$. All omitted bad reductions are finite. For every remaining ordinary $p$, (3),(4) give a unit determinant for the integral normalized matrix and for the upper-left $m\times m$ block. In the original integral matrix after unitriangular operations the off-diagonal blocks are multiples of $p!$ and the lower-right block a multiple of $(p!)^2$. Its Schur complement with respect to the upper-left block is therefore $(p!)^2$ times an invertible integral matrix. This proves the asserted elementary divisors over $\mathbf Z_p$.

The original low logarithmic moments impose conditions on sums of conditional moments over the whole tame spectrum. The unit conditional determinants above do not establish a lower bound for that sum, or the requested infinitude of study primes.