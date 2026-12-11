# R2097 Signed shoulders with two simultaneous moving polar caps

The product-cap equations below preserve exact length and height in the circular model. They use the signed shoulders of R2089 and address the remaining crossing at each pole. Six complete inclination scans yield admissible arm shots at all sampled phases. This is a numerical result on the arms. It does not certify either their full continuation margins or a metric on the eight sectors.

## A product cap on the signed clock

At the pole use the R1993 cap with starting allowance m and active length $R a$. Set
$$
 I=m+Ra,\quad \lambda=\lambda_0+(1-\lambda_0)(q/Q)^2,\quad \mu=\lambda_0^2/\lambda ,
 \quad f=f_0+(f_1-f_0)(q/Q)^2 .
$$
The long and short exits have inclinations $\alpha=\arcsin(\lambda\sin a)$ and $\eta=\arcsin(\mu\sin a)$, radial positions $X,Y_1$ and drops $D,D_1$ as in R1993. The long side has a final straight of length f into this exit. Replace the R2085 long equations by
$$
 b=L-I-f-\psi+\alpha,\quad \cos\beta=(A-X-f\cos\alpha+\sin\alpha)/b ,
 \quad H=C+b\sin\beta+D+\cos\alpha-1+f\sin\alpha.
$$
Here H is pole height minus one. On the other arm write $a_0$ for the length of its initial straight, with Z, W, M, V the corresponding centre data of R2085. The straight ahead of this second cap now has length t. Set
$$
 T=L-a_0-I+P+\eta-2r,\quad E=T\cos\eta+Y_1-\sin\eta-M,\quad
 J=H-D_1-\cos\eta+1-V-T\sin\eta .
$$
Then
$$
 j=2\arctan(E/J)-\eta,\qquad e=E/(\cos\eta-\cos j),\qquad t=T-e .
$$
The first branch has $r=P$, the other $r=j$. Use $\Delta=E\cot((P+\eta)/2)-J$ at $r=P$. It is again independent of $a_0$ because
$(\cos\eta-q)\cot((P+\eta)/2)=h-\sin\eta$.
Use the same R2085 rule $a_0=a_*\min(1,\max(0,1-\Delta/\Delta(0)))$. The residual $E\cot((r+\eta)/2)-J$ has r derivative $-E/(2\sin^2((r+\eta)/2))$ by direct differentiation. At positive E this has the sign needed for enclosing the root. The short positive interval for $\Delta<0$ obeys $P-j\le 2|\Delta|\tan((P+\eta)/2)/J$. Thus the old stagger test has exact counterparts in this larger system.

## Numerical results

Run 48827403900, job 150132286437. Restore [the sources](../notes/r2097-150.json) and [verify.py](../notes/r2089-149.json) with the R1839 loader to one directory. Use Python 3.11, NumPy 2.2.6, one BLAS thread. Both outputs are untracked.

* tail.py restricts the bracket proposal of verify.py to the positive G range and uses only the final interval treated analytically in R2089. Both boxes passed all tests. The minimum certified extra transverse width above 1.47 exceeded .141, the early switch clearance .00809, and the last short turn clearance .0205. The output stagger_verified.json has SHA-256 `4dfe96cffd057b0aad76ac98fb4748c1f78e2e2bf94f6bb8aa4ba91646578902`.
* signed_cap.py uses $L=7.4076$, 40-point Gauss–Legendre integration and 52 bisections on each of eight parameter sets, with 18001 uniformly spaced q each. All eight completed. The output signed_cap.json has SHA-256 `5166eca79dae99113f22b11a6028aea485f3192abfcd9f1e79837e2b173a47d1`.

Number the sets from zero in source order. Rows 0 and 2 reach the search limit $r=2.68$ with negative E and e on the last slice. The floating bisection does not enforce the positive E condition along its full path, so these failures do not exclude other roots. Rows 1 and 3 through 7 have positive sampled tests with marked score above 2.096. The reported diameter columns are preliminary box screens.

For example, row 1 uses
$$
 (\lambda_0,R,a,m,f_0,f_1)=(.06,1.004,.58,.08,.03,.006) .
$$
Then $I=.66232$. On the sample, $E>.2486$, $J>.0971$, $e>.1434$, $t>.0299$ and the long initial clearance exceeds .00750. The last short turn clears the reverse window by more than .0875. The two transverse widths for the R2093 area calculation exceed 1.57. The cap support depth comparison at the circle exit has sampled margin above .0351, using the two-coordinate bound of R1997. Each cap itself has the R1993 exact metric and tangent-ball inequality since $R(1-\lambda_0^2\sin^2a)>1.0029$. The complete seams would still require the checks of R1997 with the new supports. These trial figures do not replace the continuous certificate for R2089 on its own input.
