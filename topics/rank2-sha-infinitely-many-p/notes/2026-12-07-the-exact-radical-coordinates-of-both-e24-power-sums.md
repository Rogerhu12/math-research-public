# Exact radical coordinates of both marked $E_{24}$ power sums

Use all 36 original lifts $Y=Y_0+h$ and weights $c_Y$ of the [conductor-72 sum](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). Write
$$
 V_Y=\bar c_Y K(Y,6Y),\qquad W_Y=\bar c_Y K(2Y,3Y),\qquad V_0=V_{Y_0}.
$$
The [coordinate table](../scripts/data/e24_native_radical_coordinates.json) gives **every** coefficient of $V_Y/V_0$ and $W_Y/V_0$. The [exact BigInt script](../scripts/check_e24_radical_coordinates.js) reconstructs the table from torsion addition in characteristic zero, verifies all marked Miller powers and checks the linear ranks and unit assertions below. Run it with Node. These two arrays are precisely the arrays whose $p$th powers occur in the two paired [partial Fourier identities](2026-12-07-the-two-native-partial-fourier-identities-for-e24.md), for $p\equiv-1\bmod72$.

## Fields, orientation and coordinates

Let $\delta^2=-3$, $\omega=(\delta-1)/2$. In the chosen marking put
$$
 r^2=3,\qquad t^3-3t^2+1=0,\qquad u^3=2,\qquad v^2=2r.
$$
Use $K_0=\mathbf Q(\delta,r,t)=\mathbf Q(\zeta_{36})$ and $L=K_0(u,v)$. The two oriented points needed in the formulas are
$$
 P_4=\left(r-1,\frac{r(r-1)v}{2}\right),\qquad
 Q=\left(u^2 t,\frac{-9t^3}{t^3-2}\right).
$$
They satisfy $2P_4=D=(-1,0)$, $[\delta]Q=(-u^2,-\delta)$ and $[-3]Q=R=(0,1)$. Thus $P_4=\Omega/4$ and $Q=\Omega/\delta^3$ in a compatible embedding of the fixed division fields, as used in the table. For example the $\delta$-isogeny on $E_1$ is
$$
 (x,y)\longmapsto
 \left(-\frac{x^3+4}{3x^2},\,\frac{y(x^3-8)}{\delta^3x^3}\right).
$$
Its $x$-equation above gives $t^3-3t^2+1=0$. The cubic field is the real subfield of $\mathbf Q(\zeta_9)$ (translate $t$ by one and use the triple-angle equation). The choices of algebraic generators may equivalently be specified by the displayed torsion equations, requiring no choice by approximate complex magnitude.

In field terms $K(E_1[4])=K(i,v)$ with $K=\mathbf Q(\delta)$: the full dyadic degree is four, $r=x(P_4)+1$ supplies $i$ up to sign, and the above $y$ supplies $v$. At three, $K(E_1[\delta^3])=K(\zeta_9,u)$. The group has order nine, $K(E_1[3])=K(u)$ by $x^3=-4$, and the top kernel from $9$ to $\delta^3$ has norm one modulo nine, so fixes $\zeta_9$ by the Weil pairing. The cubic extensions $K(u)$ and $K(\zeta_9)$ are distinct since the former is nonabelian over $\mathbf Q$. These sizes also follow directly from CM reciprocity: $E_1[2\delta]$ is rational over $K$ and the ray action is the full unit group equal to $1\bmod2\delta$. The two local factors above are independent by CRT. In particular $[L:K_0]=6$ and $L=K(E_1[4\delta^3])$. A basis over $K_0$ is $1,u,u^2,v,uv,u^2v$.

An entry of the table consists of its mark $[m,n,a,b]$ and arrays $v,w$, each of size $6\times12$. Divide every integer by $72$. The outer index $d+3e$ denotes $u^dv^e$, and the inner index $i+2j+4k$ denotes $\delta^i r^j t^k$. For example the first $v$ is the vector for $1$. The common denominator works for both arrays. Among the 36 first-array entries, 34 have nonzero coefficients in all six radical directions, one has four and the base entry has one.

## Reconstructing the table without choosing sixth roots

Write
$$
 Y_0=[\delta]P_4+2Q,\qquad
 l=[m+n\omega]P_4+[a+b\omega]Q,\qquad h=[2\delta]l .
$$
Then $Y=Y_0+h$. Every $h$ is a six-torsion point. Put $\alpha(S)=K(S,-A)$ with $A=(2,-3)$ and always use the physical lift $h=2\delta l$. At $h\ne0$ its value or derivative is computed by the three actual signed dyadic translates:
$$
 \alpha(h)=(2\delta)^{-1}\sum_{j=0}^2\omega^{-j}F_D(l+jR),\qquad
 \alpha'(h)=(2\delta)^{-2}\sum_{j=0}^2\omega^{-j}\partial F_D(l+jR),
 \quad F_D=(-x^2-2x+2)/y .
$$
For $h\ne0,A$, write $m_h$ for the chord slope of $-h$ and $A$ (the tangent slope $-2$ when $-h=A$). The ratio of the two sections with equal multiplier is elliptic and is given by
$$
 \frac{\alpha(Y_0+h)}{\alpha(Y_0)}
 =-\alpha(h)\frac{x(Y_0)-x(A-h)}
 {y(Y_0)-y(A)-m_h(x(Y_0)-x(A))}.
$$
Indeed its divisor as a function of $Y_0$ is $(A-h)+(O)-(-h)-(A)$ and its expansion at $O$ starts with $\alpha(h) z$. At $h=A$ the formula becomes $\alpha'(h)/(x(Y_0)-2)$ by the double zero at $O$. At $h=0$ the ratio is one. These identities fix the actual magnetic phase independently of the sixth-power check. Multiplication by $\bar c_Y/\bar c_{Y_0}$ gives the first array. For the second, multiply each entry by the exact division-polynomial ratio $\psi_5\psi_6/(\psi_7\psi_2\psi_3)(Y)$ from the preceding partial Fourier note.

The $K_0$-span of the first array has dimension six. In the printed order the rows with zero-based indices $0,1,2,3,4,9$ have determinant with coefficient vector
$$
 \tfrac1{1728}(-15,-15,11,7,33,27,-17,-19,-6,-12,2,8)
$$
in the displayed twelve-dimensional basis of $K_0$. Over $\mathbf Q$ the 36 first-array entries instead have rank 35; their sole rational linear relation is $\sum_Y V_Y=0$. For the lower bound use the rank modulo 71 of the integer matrix of coordinates; the upper bound is the exact zero sum. The combined 72 elements of the two arrays have rational rank 43 by integer row reduction.

There are explicit linear transitions between the arrays, before taking powers. On a fixed $(a,b)$ slice write the first array in the four dyadic rows as $(x+h,x-h,y+k,y-k)$. The second array is $(x+ik,x-ik,y-ih,y+ih)$ with $i=-\delta/r$ in the chosen orientation. This is Fourier inversion on the four points with the actual multiplier $\langle2(h'_2-h_2),3Y\rangle^{-1}$ and the two old phases. The ternary analogue, normalized by $1/3$, has entries $\zeta_9^{m_{ab}}$ as obtained in the partial Fourier certificate. Explicitly, if $\xi=(\omega+1-t)/((1-t)^2-1)$, the $\zeta_9$ consistent with these coordinates is $\xi^7$. Thus the norms of the four-term and nine-term additive carries can be checked in the same field.

## The real units in the actual coefficients

Take $N_{L/K_0}$ of each normalized array entry. In each column there are six distinct norms, all in the totally real field $F=\mathbf Q(r,t)$ of degree six. Each is an ordinary algebraic unit. One direct certificate is the following characteristic-polynomial table, giving coefficients in increasing powers from the constant to the monic leading coefficient (one polynomial for each distinct norm, in order of first occurrence). All have constant one.

| | $N(V_Y/V_0)$ | $N(W_Y/V_0)$ |
|---|---|---|
| 1 | $1,-6,15,-20,15,-6,1$ | $1,-18,105,-230,162,-24,1$ |
| 2 | $1,-6,-246,520,-201,12,1$ | $1,-18,15,40,-9,-6,1$ |
| 3 | $1,12,-201,520,-246,-6,1$ | $1,-18,96,-68,-477,138,1$ |
| 4 | $1,6,-417,884,-417,6,1$ | $1,-18,33,122,-54,-12,1$ |
| 5 | $1,6,-30,20,15,-12,1$ | $1,-18,87,-40,-225,-102,1$ |
| 6 | $1,-12,15,20,-30,6,1$ | $1,-18,96,-148,-45,6,1$ |

For example the first column has norms in $\mathbf Z[r,t]$ and the second in $\tfrac13\mathbf Z[r,t]$. Since $3$ has a single prime above it in $\mathbf Q(\zeta_{36})$ ($\zeta_9$ gives total ramification and $i$ an unramified quadratic extension), it has a single prime in $F$ as well. Combined with absolute norm one, this gives a second check of integrality at $3$. The polynomial proof already treats all places.

The six second-column units generate a group of rank five, the maximum allowed by Dirichlet. For the first column the same test gives rank at least four. To see this, evaluate at the six distinct embeddings $F\hookrightarrow\mathbf Q_{71}$ obtained from
$$
 r=256,4785\bmod71^2,\qquad t=585,1735,2724\bmod71^2
$$
in lexicographic pair order. For each actual unit take $(a^{70}-1)/71\bmod71$ at each embedding. This is the logarithmic homomorphism on the reduction of ordinary units modulo $71^2$. The rows for the second column are
$$
 \begin{pmatrix}
25&31&42&61&32&22\\22&64&12&30&47&38\\55&34&9&45&63&7\\
8&57&50&7&6&14\\48&1&66&4&39&55\\63&17&35&37&9&52
 \end{pmatrix}.
$$
Their rank is five over $\mathbf F_{71}$. The first-column ranks and all polynomials are recalculated by the script. Thus the actual relative norms already contain a full-rank group of real units. The pure basis $u^3=2,\ v^4=12$ alone does not express the Fermat logarithms of its general linear combinations as multiples of the rational Fermat quotients of 2 and 3. The native criterion still involves the complete logarithm and quadratic carries of the original marked weight.
