# The native $E_{24}$ array is fixed by both partial Fourier transforms

Use the fixed lifts and all 36 coefficients $c_Y$ in the [original conductor-72 computation](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). Write $A=D+R$, $D=(-1,0)$, $R=(0,1)$ and $B(t)=\sum_Y c_YK(Y-t,A)$. For **each** divisor $d$ of six and $e=6/d$ the following is an identity of meromorphic functions on the same marked cover:
$$
 \boxed{\quad B(t)=\sum_Y c_Y K(dY-dt,-eY).\quad}                 \tag{1}
$$
The coefficient of each of the 36 summands is the original one. In particular the two intermediate arrays are physically marked by $(2Y,-3Y)$ and $(3Y,-2Y)$. This uses the actual top multipliers and both bottom weights.

## The finite equality

Write $\langle \lambda,Q\rangle=\exp(\eta(\lambda)Q-\eta(Q)\lambda)$ for the lattice multiplier. For $dQ=A$ the translation law gives
$$
 \sum_{h\in d^{-1}\Lambda/\Lambda}
      \langle dh,Q\rangle^{-1} K(z+h,A)=dK(dz,Q).
$$
Corresponding principal parts at all the $d^2$ poles agree, including the residue one at $O$. The difference is a holomorphic section of the nontrivial degree-zero bundle with character $A$. Inversion of the finite Fourier transform gives the coefficient $1/d$ on the right when expressing a single $K(z+h,A)$ as a sum over $Q$. Spectral lifts may be changed by lattice periods without changing $K$, but such changes in the physical argument multiply it by the displayed character.

For clarity, the following integer coordinates specify the entire phase verification. Let $m,n=0,1$ and $a,b=0,1,2$. Put $h_2=\delta(m+n\omega)\Omega/2$, $h_3=-2(a+b\omega)\Omega/3$,
$$
 Y=(r+s\omega)\Omega/36,\quad
 r=17+18(m-2n)-24a,\quad s=34+18(2m-n)-24b,
$$
and $c=c_2c_3$ with $c_2=(-1)^{1+mn}$, $c_3=\omega^{h_{ab}}$ from the original table. For $d=2$, fixing $h_3$ gives four physical terms and the four distinct choices $Q=-3Y$ with $2Q=A$. Reframing the physical argument to the prescribed lift $2Y-2t$ gives the new coefficient
$$
 c'_Y=\tfrac12 c_3\sum_{h'_2}c_2(h'_2)\langle 2(h'_2-h_2),-3Y\rangle.
$$
For $d=3$ one gets
$$
 c''_Y=\tfrac13 c_2\sum_{h'_3}c_3(h'_3)\langle 3(h'_3-h_3),-2Y\rangle .
$$
For $d=6$ sum both indices with multiplier $\langle 6(Y'-Y),-Y\rangle$ and divide by six. In all three cases one obtains $c_Y$ at every label. The [exact certificate](../scripts/check_e24_partial_fourier.js) evaluates the $108$ equalities in the integral basis $1,\zeta_{36},\ldots,\zeta_{36}^{11}$, using only $\zeta_{36}^{12}=\zeta_{36}^6-1$ and $\langle(u+v\omega)\Omega,(r+s\omega)\Omega/36\rangle=\zeta_{36}^{us-vr}$. This proves (1). At the centre, $K(dY,-eY)=-K(eY,-dY)$ term by term, since the arguments are real multiples of the same complex point and joint inversion is odd. Thus the zero of the original $B(0)$ also follows directly from the paired identities.

## What reaches the single true weight

Let $p\equiv-1\bmod72$ be prime, $s=x^{-1/2}=t+O(t^2)$, $h=dt/ds=(1+s^6)^{-1/2}$, and
$$
 B_{d,Y}(t)=c_YK(dY-dt,-eY),\quad
 V_{d,Y}(s)=d sK(dt(s),eY),\quad S_{d,e}=\sum_Y c_YK(dY,eY)^p .
$$
The local series $V_{d,Y}$ has constant one. All $Y$ have order dividing $36$. Consequently $p(eY)\equiv-eY$ on the curve, so $K(\,\cdot\,,eY)^p$ has precisely the same line-bundle character as $K(\,\cdot\,,-eY)$. The principal-part expansion of its single pole, used in [(2) of the single-weight note](2026-12-07-the-single-e24-tame-coefficient-and-its-sixfold-trace.md), gives
$$
 [s^{p-1}]h(s)\sum_Y B_{d,Y}(t(s)) V_{d,Y}(s)^p=d^{p-1}S_{d,e}.
                                                                    \tag{2}
$$
Every term in (2) is algebraic as a function of $s$ on a fixed cover: to form the argument $dt$ one uses the group law $[d]$ on the fixed elliptic curve. For $H(s^6)=t(s)/s$ and $J_p=[t^{p-1}]B(t)$ this gives the four whole-source formulas
$$
 J_p=d^{p-1}S_{d,e}+
 [s^{p-1}]h(s)\sum_Y B_{d,Y}(t(s))
                 \left(H(s^6)^{-p}-V_{d,Y}(s)^p\right).             \tag{3}
$$
All four $\sum_Y B_{d,Y}$ equal $B$. Subtracting any pair in (2) therefore produces a complete relation between algebraic functions, without coefficients of the elliptic formal logarithm. In particular
$$
\begin{split}
 (6^{p-1}-1)S_{1,6}
 &= [s^{p-1}]h\sum_Y(B_{6,Y}V_{6,Y}^p-B_{1,Y}V_{1,Y}^p),\\
 (3^{p-1}-2^{p-1})S_{2,3}
 &= [s^{p-1}]h\sum_Y(B_{3,Y}V_{3,Y}^p-B_{2,Y}V_{2,Y}^p).
\end{split}                                                        \tag{4}
$$
Here $S_{d,e}=S_{e,d}$ because $K(dY,eY)=K(eY,dY)$ pointwise. The opposite row, obtained by conjugating its finite phases and reversing the spectral argument in the same finite Fourier proof, has centre $\sum\bar c_YK(dY,eY)=0$ for every $d$ (the actual $E_{24}$ rank-two centre). Thus both power sums in (4) are divisible by $p$ for sufficiently large primes on the ray. Their first surviving residues need not agree. Indeed, with the original marking at $71$, they are $324683,324186\bmod71^3$ for $S_{1,6},S_{2,3}$, respectively. To compute the second one from the first, the fixed rational change of individual spectral factor is
$$
 \frac{K(2Y,3Y)}{K(Y,6Y)}
     =\frac{\psi_5(Y)\psi_6(Y)}{\psi_7(Y)\psi_2(Y)\psi_3(Y)}        \tag{5}
$$
in the sigma division convention $\psi_j=\sigma(jz)/\sigma(z)^{j^2}$ (changing all the even signs to the usual division-polynomial convention cancels). All the denominators are nonzero. Formula (5) follows directly from the sigma quotient, with both sums of squared indices equal to $62$. The two residues divided by $71$ are $29,22\bmod71$. The genuine $q_p(2)$ and $q_p(3)$ enter (4) with these two different marked power sums. The common $J_p$ cancels upon taking the differences. An implication from these difference relations to nonvanishing of $J_p\bmod p^3$ for infinitely many $p$ remains to be proved.
