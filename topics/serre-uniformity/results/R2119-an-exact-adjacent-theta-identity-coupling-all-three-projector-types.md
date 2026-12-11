# An exact adjacent theta identity coupling all three projector types

**Proved.** For the two [adjacent slopes](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md) $\alpha$ and $\beta=(\alpha-1)/(\alpha+1)$ use the products $F_\alpha,T_\alpha$ and the distinguished factor $S_{0,\alpha}$ of [the three projector types](R2119-three-separate-projector-types-their-individual-masses-and-the-forced-binary-line.md). They are taken in the elliptic pullback frames. With the three even elliptic characteristics numbered $0=00,1=01,2=10$, write $\theta_{ij}$ for the theta constant on the first graph in the marking with those two restrictions. Set
$$
           s=\frac{\theta_{01}\theta_{12}\theta_{20}}
                    {\theta_{10}\theta_{21}\theta_{02}},\qquad r=s^2 .
$$
In the compatible chart below one has
$$
       T_\alpha=T_\beta,\qquad
       \frac{(r-1)^8}{r^4}
                    =2^{16}\frac{S_{0,\alpha}^2 F_\beta}{T_\alpha}.   \tag{1}
$$
Equivalently $((s-s^{-1})/4)^8=S_{0,\alpha}^2 F_\beta/T_\alpha$. The right-hand ratio is a rational number at the actual point. The same formulas apply with the roles of the graphs reversed, using the transported labeling. In particular the three separating supports are constrained by an additive identity between two cyclic products before the eighth powers are taken.

## 1. A chart for both graphs

Put $M=\left(\begin{smallmatrix}1&1\\-1&1\end{smallmatrix}\right)$. Use the graph chart $\Omega=(\tau I+B)/p$ from [the cusp calculation](R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms.md), choosing $B$ symmetric with all entries divisible by $4$, possible since $p$ is odd. Then
$$
                 \Omega'=\tfrac12 M\Omega M^t
                         =(\tau I+MBM^t/2)/p
$$
is the compatible chart for $\beta$. Indeed the induced change of the graph on torsion is $M$ on the multiplicity coordinates, taking the matrix of real over imaginary coordinates modulo $p$ to $MBM^{-1}$. The new lift is still even. Both charts retain the original binary identification and the real-period differential frames.

Write $a_i$ for the four diagonal constants of $\Omega$, $b_i$ for those of $\Omega'$, adding $3=11$ for the odd elliptic characteristic. Thus $S_{0,\alpha}=a_3^8$, $F_\beta=(b_0b_1b_2b_3)^8$. We use the theta convention
$$
  \theta[\varepsilon;\delta](Z)
   =\sum_{n\in\mathbf Z^2}
         \exp\big(\pi i((n+\varepsilon/2)^t Z(n+\varepsilon/2)
                                      +(n+\varepsilon/2)^t\delta)\big)
$$
for binary column vectors. Put $(x,y,z,w)=(\Theta_{00},\Theta_{01},\Theta_{10},\Theta_{11})$ where $\Theta_v=\theta[v;0](2\Omega)$.

For the diagonal constant of $\Omega'$ with first vector $(e,e)$ and second $(f,f)$, change variables to $l=M^t(n+(e,e)^t/2)$. The two entries have sum of parity $e$, the sign is $(-1)^{f l_2}$, and the quadratic part becomes $l^t\Omega l/2$. Therefore
$$
                 (b_0,b_1,b_2,b_3)=(x+w,x-w,y+z,z-y).              \tag{2}
$$
On $\Omega$ use the direct duplication identity
$$
           \theta[\varepsilon;\delta](\Omega)^2
                  =\sum_{v\in\mathbf F_2^2}
                           (-1)^{v^t\delta}\Theta_v\Theta_{v+\varepsilon}.
$$
It follows by grouping the sum and difference of the two summation vectors by parity. It gives
$$
 \begin{split}
 a_0^2=x^2+y^2+z^2+w^2,\quad &a_1^2=x^2-y^2-z^2+w^2,\\
 a_2^2=2(xw+yz),\quad &a_3^2=2(xw-yz).
 \end{split}
$$
Consequently $(b_i^2)_i$ is the normalized Hadamard transform of $(a_i^2)_i$, with rows $(++++),(++--),(+-+-),(+--+)$ divided by two.

## 2. The cyclic products

Let $P,Q$ be the squares of the numerator and denominator of $s$, and put $A=x^2-w^2$, $B_1=y^2-z^2$. The same duplication formula gives
$$
 \begin{aligned}
 P&=4(A-B_1)(xy-zw)(xz+yw)
     =4(A-B_1)(Ayz+B_1xw),\\
 Q&=4(A+B_1)(xz-yw)(xy+zw)
     =4(A+B_1)(Ayz-B_1xw).
 \end{aligned}
$$
Subtracting gives
$$
           P-Q=8AB_1(xw-yz)=-4a_3^2 b_0b_1b_2b_3 .                 \tag{3}
$$
Also, for $D(X)=(X_0X_1-X_2X_3)(X_1X_2-X_0X_3)(X_0X_2-X_1X_3)$,
$$
              PQ=16(A^2-B_1^2)(A^2y^2z^2-B_1^2 x^2w^2)
                       =D((b_i^2)_i).
$$
The last equality follows from (2). Each of the three factors of $D$ is invariant under the displayed Hadamard transform, by difference of squares. Hence $PQ=D((a_i^2)_i)$ as well. This calculation applies to every period matrix, so the product of the six off-diagonal squares at $\Omega'$ is also $D((b_i^2)_i)$. Taking fourth powers proves the first assertion of (1). Taking the eighth power of (3) and dividing by $(PQ)^4$ proves the second.

The quotient on the right of (1) has elliptic weight $2\cdot8+32-48=0$. Its rational descent follows from the separate descents in the three-type and height identities. Each denominator is nonzero at a non-CM point. Finally applying the chart transformation twice uses $M^2/2$ equal to a signed quarter turn, which preserves the diagonal labels and interchanges the two cyclic lists up to signs. Thus the corresponding statement for the reverse adjacency follows as well.
