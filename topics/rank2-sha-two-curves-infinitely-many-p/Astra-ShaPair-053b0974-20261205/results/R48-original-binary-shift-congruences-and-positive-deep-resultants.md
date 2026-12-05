# R48. The original two Jacobi moment rows at 2 and positive deep resultants

**已证明的中间结论。** The two fixed original sources give a self-contained binary shift congruence, explicit characteristic-zero nonvanishing on a fixed prime progression, and positive deep integers without CRT interpolation or a target coefficient inserted by hand. Their original study-prime valuations remain to be bounded above.

Sources: [R43 signed original factors](R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md), [the complete fixed polynomials](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md), and [R44 exact-zero discs](R44-supplement-exact-zero-discs-and-deep-original-resultants.md).

Write $P_{d,m}=P_d^{(m)}(0)$ for the two signed factors of R43, with $b_{137}=32640,\ b_{219}=23040$. The supplement on the complete common divisor gives $s^2=1/\wp,\ t=s',\ t^2=1-s^4,\ U^2=\wp\Sigma^2$, with $s(0)=0,t(0)=U(0)=1$. The ordinary R44 exact-zero disc supplement uses these very $P_d$. We prove a characteristic-zero nonvanishing result for its two lowest columns, and construct nonzero positive integers at every admissible disc depth. All arithmetic sources precede the choice of study prime.

## A self-contained shift at 2

Set $\kappa=2^{-1/4},\ V(z)=U(\kappa z)$, and let
$$
 S(z)=\kappa^{-1}s(\kappa z),\quad T(z)=t(\kappa z),\quad C=S^2/2,\quad L=(\log V)' .
$$
The identity $(\log U)''=1/\wp=s^2$ follows by twice differentiating $U^2=\wp\Sigma^2$, using $(\log\Sigma)''=-\wp$, $\wp'^2=4\wp^3-4\wp,\ \wp''=6\wp^2-2$. Consequently the ordinary derivative $D$ on the polynomial expressions satisfies
$$
 DS=T,\qquad DT=-2CS,\qquad DC=ST,\qquad DL=C,\qquad DV=LV.                \tag{1}
$$
Here $S,C,L,T-1$ vanish at zero. These integer equations give all $V^{(j)}(0)\in\mathbf Z$: apply the operator $\nabla=D+L$ repeatedly to 1 and evaluate at that point. In particular no 2-adic integrality of ordinary Taylor coefficients is needed.

For any $e\ge3$ form the finite auxiliary algebra
$$
 A_e=(\mathbf Z/2^e)[S,T-1,C,L]/
 (S^{2^e},(T-1)^{2^e},C^{2^e},L^{2^e}).
$$
Work with the four independent polynomial generators here. The assignment (1) is a derivation and preserves the ideal because the derivative of each displayed generator of the ideal has the factor $2^e$. Its values on the concrete functions agree, so evaluation of any polynomial at the origin factors through $A_e$ modulo $2^e$, also after iterating $\nabla$.

In characteristic two $D^4$ is a derivation. It vanishes on all four generators: $DT=0$, $D^2S=0$, $D^2C=T^2$, $D^3C=0$, $D^4L=0$. Now $(D+L)^2=D^2+(DL+L^2)$ on the entire algebra. Squaring once more shows $\nabla^4$ is multiplication by $E=T^2+C^2+L^4$ modulo 2. By Frobenius and the four truncations $E^{2^{e-1}}=1$ in $A_e/2$. Thus $\nabla^{2^{e+1}}=1\bmod 2$ as a matrix in the finite free monomial basis of $A_e$. Squaring $e-1$ further times gives
$$
 \nabla^{2^{2e}}=1\bmod2^e,\qquad V^{(m+2^{2e})}(0)\equiv V^{(m)}(0)\pmod{2^e}
 \quad(m\ge0).                                                              \tag{2}
$$
For comparison Krattenthaler–Müller, arXiv:2304.11471v4 (October 2024), Theorem 1(3), printed p. 3, and Theorem 34, printed p. 43, prove the stronger $2^{e-1}$ period for the unsparsed Romik sequence $2^{-n}U^{(4n)}(0)$. Its sparse derivative period would be $2^{e+1}$. The proof and the progression below use only (1)–(2). [Authors' manuscript](https://arxiv.org/pdf/2304.11471)

## Transfer through all old marks

For $4\mid m$ put
$$
 B_{d,m}=b_d\,2^{-(m+4)/4}P_{d,m}.
$$
These are the $(m,4)$ derivatives of the complete Jacobi sum $J_d(\kappa z,\kappa w)$. In each original term with $g_y^t$, the two factors are $V(az+cw)V(bz+fw)$ for some Gaussian integers $a,b,c,f$. The first column has $|a|^2+|b|^2=d$, which is odd. Thus one coefficient is a unit at $1+i$, and the other is in $(1+i)$; exchange their names if needed so $a$ is the unit. The full Jacobi weights are the original rational integers. The scaled derivative is a Gaussian integer, real by R43, hence belongs to $\mathbf Z$.

Let $S_1,S_2$ shift the derivative index on the first and second $V$ sequences. The summand is obtained by applying $(aS_1+bS_2)^m(cS_1+fS_2)^4$ to the product sequence and evaluating at $(0,0)$. Modulo $2^e$ both shifts have period $L_e=2^{2e}$ on this sequence and its translates by (2). Moreover $a^{L_e}=1\bmod2^e$: every Gaussian unit at $1+i$ squares to 1 modulo 2, and repeated squaring lifts the congruence. In the mixed binomial terms $1\le j<L_e$, the $2$-adic valuation normalized by $v_2(2)=1$ is at least
$$
 2e-v_2(j)+j/2\ \ge e.
$$
This uses $v_2\binom{2^{2e}}j=2e-v_2(j)$ and $v_2(b)\ge1/2$. The last term $b^{L_e}S_2^{L_e}$ has valuation at least $L_e/2$, including the case $b=0$. Thus the first-column operator to power $L_e$ is the identity modulo $2^e$ on the translated product sequences; the independent second-column operator commutes with it. Summing the original signs gives
$$
 B_{d,m+2^{2e}}\equiv B_{d,m}\pmod{2^e} \qquad(4\mid m).                    \tag{3}
$$

To compute the seed, R43's exact polynomials give $P_{137}=U^{137}A_{137}(s^4)$, $P_{219}=U^{219}tA_{219}(s^4)$. The linear/quadratic coefficients of the two $A$'s are $(1360,674016)$ and $(-960,1140864)$. Since $s=z-z^5/10+\cdots,\ U=1+z^4/12+\cdots,\ t=1-z^4/2+\cdots$, this gives
$$
 (P_{137,4},P_{219,4})=(32640,-23040),\qquad
 (P_{137,8},P_{219,8})=(27780426240,45328066560).
$$
Write $\Delta_h=P_{137,h}P_{219,2h}-P_{219,h}P_{137,2h}$. Then $\Delta_4=2119569113088000=2^{20}\cdot2021378625$. The determinant in the normalized $B$'s is $b_{137}b_{219}2^{-2-3h/4}\Delta_h$; its valuation at $h=4$ is 31, as $v_2(b_{137})=7,v_2(b_{219})=9$. Taking $e=32$ in (3) yields
$$
 h\equiv4\pmod {2^{64}}\quad\Longrightarrow\quad
 v_2(\Delta_h)=3h/4+17,\quad
 v_2(P_{137,h})=h/4+6,\quad v_2(P_{219,h})=h/4+8.                         \tag{4}
$$
For the single columns $v_2(B_{137,4})=12,\ v_2(B_{219,4})=16$, both below 32. Thus the true degree-one binary resultant of the two $r=3$ polynomials from R44 is nonzero on this infinite arithmetic progression. It includes $h=p-1$ for the positive-density prime class $p\equiv5\bmod2^{64}$. The exact usual bad hypothesis at such a prime separately implies $v_p(\Delta_h)\ge5$.

## Nonzero integers from the complete deep discs

Keep any positive $h$ as in (4), and any integer $r\ge3$. Put $R=r-2,\ l=\operatorname{lcm}(1,\ldots,r-1)$ and take the binary forms $f_d$ of formal degree $R$ obtained by homogenizing the integer polynomials
$$
 l\sum_{j=1}^{r-1}\frac{(-1)^{j-1}}{j}\binom{r-1}{j}P_{d,jh}X^{j-1}.
$$
Both are nonzero by their constant terms and (4), whether or not either leading coefficient vanishes. With $a,b=0,\ldots,R^2$, define
$$
 M_{a,b}=\begin{pmatrix}1&a(h+1)\\ b(h+1)&1\end{pmatrix},\qquad
 Z_{h,r}=\sum_{a,b=0}^{R^2}\operatorname{Res}_{R,R}
             (f_{137}, f_{219}\circ M_{a,b})^2.                               \tag{5}
$$
All these rational matrices are invertible: their determinant is $1-ab(h+1)^2$, which is never zero for the displayed nonnegative integer $a,b$ and $h\ge4$, and is a unit at $p=h+1$ when that is a prime. This positive integer uses only the two original fixed theta sequences, $h,r$. To prove strict positivity, over $\mathbf C$ factor the first homogeneous form into its projective roots (with multiplicity). At each fixed root $[u:v]$ the map $(a,b)\mapsto[u+a(h+1)v:b(h+1)u+v]$ is nonconstant; its generic values avoid the finite set of roots of $f_{219}$. This also holds at $0,\infty$ by varying $a,b$, respectively. Thus the resultant as a polynomial in $a,b$ is nonzero and has degree at most $R^2$ in each variable, by homogeneity. It cannot vanish on this whole grid. Squaring and summing gives $Z_{h,r}>0$, including the case of a common root at infinity before transformation.

If $h=p-1,\ 3\le r<p-1$, and both true split-prime Mellin derivatives vanish, the R44 exact-zero disc result says $p^{-2}f_d(U+pY,1)\in p^{R} W[Y]$ at the common unit $U=\Omega^{p-1}$. Every $M_{a,b}$ is the identity modulo $p$. The transformed first affine coordinate $(X+ap)/(bpX+1)$ carries $U+pW$ into itself, and the homogeneous denominator factor $(bpX+1)^R$ is a unit throughout this disc. Thus the same divisibility holds for the second transformed normalized form (coefficientwise by the infinite residue field of $W$). Applying binary resultant covariance under $(X,Z)=(pY+UZ,Z)$ as in R44 gives
$$
  v_p(Z_{p-1,r})\ge2(R^2+4R).                                                 \tag{6}
$$
No positivity hypothesis on a local residue and no congruence prescribed using the unknown original scalar occurs in (5).

The largest theta derivative in (5) has order $(r-1)h$. R44's bound $|P_{d,j}|\le C^j\sqrt{j!}$, the $2R$-square Sylvester determinant, and the change of variables of coefficient size $O(r^2(h+1))$ give $\log Z_{h,r}=O(r^2h\log(2rh))$, including the $O(\log r)$ cost of the grid size. The divisibility in (6) contributes $O(r^2\log p)$ to the lower bound for its size. Positivity removes the possible vanishing of the integer, but the current size bound at $h=p-1$ still has an additional factor of order $p$. This proves no horizontal good-prime assertion.
