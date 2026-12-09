# R940 — Every sufficiently small physical Morse cell has principal curvatures below 2.04 lambda

The previously proved uniform Morse estimates hold for every n≥3,
where A≤1/8000 and B≤A^9. They give

\[
 .99<r<1.001,\quad V(X_i)>.37A,\quad
 V(X_R)=.01A^5,\quad V>0,\quad V<1.001A .
\]

The physical graph has r_phys=s r and w=lambda s V.
The old coarse derivative estimate |w_r|<12 lambda can be sharpened to

\[
 \boxed{|w_r|<\frac{51}{25}\lambda=2.04\lambda.}
\]

Both absolute principal curvatures obey the same bound, for every positive
physical scale s and positive lambda. The statement is about each entire
Morse cell. It does not include its joining interval.

## Proof on the complete cell

Put t=e^(−X), and let t_R be the small positive root of
A(t−t²)=B. Thus B/A=t_R(1−t_R).
The meridian derivative is exactly
w_r=−lambda rho r/V.

On the initial negative-potential interval, V≥V(X_i)>.37A and
|rho|≤.751A. Consequently

\[
 |\rho|r/V<.751(1.001)/.37<2.032.
\]

On the positive well, V(X)≥.99 times the integral of rho from X
to X_R. For t≥10t_R and y=t/t_R,

\[
 \frac1{At}\int_X^{X_R}\rho(s)\,ds
 =1-\frac{1+\log y}{y}-\frac t2
   +\frac{t_R}{2y}+\frac{t_R\log y}{y}
 \ge a_0-\frac t2,
 \quad a_0=1-\frac{1+\log10}{10}.
\]

Here (1+log y)/y decreases for y≥10. Since 0≤t≤1 and
a_0>1/2, the function (1−t)/(a_0−t/2) decreases.
The positive numerator rho is at most At(1−t). It follows that

\[
 \rho r/V
 \le\frac{1.001}{.99}\frac{1-t}{a_0-t/2}
 \le\frac{1.001}{.99a_0}<1.511 .
\]

For t≤10t_R, including the entire long negative ramp,
|rho|≤20B, V≥.01A^5 and r<1.001. Hence

\[
 |\rho|r/V\le2002A^4<1 .
\]

These three regions cover the complete cell and prove the boxed bound.
The meridian principal curvature is |w_r|/(1+w²)^(3/2).
The parallel curvature is at most w/r_phys=lambda V/r,
which is below (1.001/.99)lambda A and therefore below2.04lambda.

This uses the uniform radius and derivative estimates already proved
in the whole physical-tail result. It does not repeat or replace them.

## Consequence for a genuinely changed finite prefix

A finite cell with lambda=.3 now has both curvatures below.612,
even when it is part of a different finite head. The head's physical
scales, all joins and its total radius and height still require their
own enclosures.

For the separately specified new continuation that sets lambda_7=1e−7
and lambda_n=lambda_7 exp(7^(5/2)−n^(5/2)) afterward, the previously
proved wide-join formula gives

\[
 |w_r|\le12\lambda_7+12\lambda_8
       +2.1(1.01)\lambda_8/A_8<.1
\]

for every n≥7 wide join. Here
A_8≥1/(exp64+2), and lambda_(n+1)/A_(n+1) decreases afterward.
The uniform deep-join constant changes from12 to114 because
log(lambda_7)+7^(5/2)<114; the n≥200 deep-join derivative
estimate still has logarithm below−100000.

Thus the new finite lambda values need not destroy the old infinite
continuation's geometry. This does not certify the finitely changed
three-leg joins, the complete new reference, its low-mode field norms,
or a nonlinear movie.

## Sources and arithmetic check

The analytic input is
[R940, whole physical-tail geometry](R940-the-whole-physical-morse-tail-fits-inside-the-old-circle-and-preserves-the-thick-closed-reference.md),
and the literal deep joins and low-mode cone are fixed in
[the unique infinite-tail theorem](R940-the-actual-physical-morse-tail-has-unique-flat-low-mode-lines-with-a-uniform-cone-from-cell-seven.md).

The small directed check is
scripts/r940_check_the_sharper_complete_morse_cell_curvature_and_larger_finite_weights.py,
with input
computations/20261209-sharper-morse-cell-curvature-and-larger-finite-weights.json.
Its native receipt will record the actual source/configuration/output
identities. No unreturned numerical result is being substituted for the
three-region proof above.


## Actual directed receipt

All **nine** scalar checks passed in
**48351915304 / J148474509922**, trigger
**b1ff3e1764a9aa27f10ec2a288abfbcf7ccccb0c**.
The directed positive-well ratio is below1.509703557493;
the initial negative-well ratio is below2.031759459460;
the complete n≥7 wide-join derivative majorant for lambda7=1e−7
is below.064331166330.

Source blob **980218922fa82283283d5bce24a3c8e57b842a17**;
input blob **d58ecf8a878a5c2c3aafc276ac283c35a995abd8**,
input SHA256 **490bfd1570971a9c0b1370e4b6d49a410016443aec29bbf8caf04b026dbe5eaf**.
Artifact **16308738743**,1,617 bytes, SHA256
**55839b609bba3489a7164d7a16073b77858a3b6c305e69e6f33b322948e01522**.
Report SHA256:
**d097a95b5a10f174e9ea59e75368db6b4da0bd241e8d6c2414bebb357cad52e0**.
The actual scalar runtime was.000514609 seconds.
