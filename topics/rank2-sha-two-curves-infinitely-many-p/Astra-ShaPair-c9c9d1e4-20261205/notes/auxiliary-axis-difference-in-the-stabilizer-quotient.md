# Two axis orbits in the stabilizer quotient of the R22 coefficient

This note keeps the original genuine R22 coefficient $G=(2D-a)Ku+2\alpha(au-2)$ and the R24 character $\psi$ with kernel $\{0,i\}$. At all six Gaussian axes one has $u=1$, because the norm-$Q$ generator is $s+tJ$ for $J=i,j,k$ and $4\mid t$ on the family $Q=1\bmod8$. There are two $S_\psi$-orbits, namely $\{0,\infty\}$ and $\{\pm1,\pm i\}$. Indeed the element $1+i$ gives the rotation by $i$ on the affine row and $j$ gives inversion with a sign. These generate the order-eight projective stabilizer.

In the second orbit $\iota X=-X$, as the two opposite eigenvalues of $j$ or $k$ switch under conjugating $s+tJ$ to its adjugate. R21's rank-one scalar is $\alpha_X=\lambda(s)$ there: the upper-right entry is $-t$ or $-it$, and $t=\pm i s\bmod Q$ since $Q=s^2+t^2$. In the first orbit $\alpha_X=\lambda(2s)$ by R24. The two $K u$ values in the first orbit are zero. On the second orbit they are equal throughout. In fact $Y\mapsto iY$ permutes the affine chart, preserves $u(Y)$, and $\lambda(i)=0$, so the sum defining $Ku$ is unchanged by this rotation. Consequently
$$
  P_\psi G(1)-P_\psi G(\infty)
              =(2-a)\big((Ku)(1)+2\lambda(2)\big).
$$
This difference kills both constant functions and multiples of $u$, against which the original $t_\psi$ has zero pairing. The moving trace logarithm from R24 has cancelled. Writing $\mathcal S_Q$ for the canonical norm-$Q$ quaternion set, $x_\beta$ for its projective kernel, and using the original $u$ at every row, the remaining logarithm is that of
$$
  4\prod_{\beta:\ x_\beta\notin\{1,\infty\}}
                   (1-x_\beta)^{u(x_\beta)}
       \quad\text{in }\mathbf F_Q^\times .
$$
The omitted diagonal uses $K(1,1)=0$ and the infinity determinant is $-1$. For $\beta=s_0+b i+cj+e k$ in the R3 normalization, $u(x_\beta)=(-1)^{(c+e)/2}=(-1)^{b/2}$ since $Q=1\bmod8$. If $s_0+bi\ne0\bmod Q$, then
$$
 1-x_\beta=\frac{s_0+c+i(b-e)}{s_0+bi}\pmod Q.
$$
The excluded Gaussian denominator row is the infinity axis by the norm argument in R24. These expressions retain the moving quaternion dependence. They do not establish nonzero projection modulo the two orthogonality directions for infinitely many study primes, or nonzero complete pairing.
