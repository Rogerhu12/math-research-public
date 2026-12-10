# The mixed Robin projection of the two signed root means

Use the original dephased R518 matching row at the real R607 lock. Its reference line at either end is $(1,1)$ in the Wronskian-one basis. For $n=3j>0$ write $\Omega=\pi/S,\ \kappa=n/\Omega,\ N=nS=-\pi j\alpha$. Let $y(s)$ be the R617 outgoing height with carrier $e^{ins}$. Write $W_j=iW(y,\bar y)>0$. If $L_n,R_n$ are the original southern and northern real reference heights, then
$$
 L_n=\sqrt{2/W_j}\Re(e^{-i\pi/4}y),\quad
 R_n=\sin N\,L_n+\cos N\,L_n^\perp,\quad
 L_n^\perp=\sqrt{2/W_j}\Re(e^{i\pi/4}y).
 \tag{1}
$$
In particular the exact product of the two original heights at **every** clock value is
$$
 W_jR_n L_n=\sin N\,|y|^2+\Re(e^{-iN}y^2).
 \tag{2}
$$
It equals the same product in the inward clock measured from the northern end. These statements concern each signed spatial Fourier diagonal. In the even space the two signed representatives also interact through the spatial coefficient of order $2j$.

To check (1), use the outgoing expression with $w=e^{2i\Omega s}$,
$$
y=e^{ins}(1-w)^{1/6}\,{}_2F_1(1/6,\kappa+1/6;\kappa+1;w).
$$
At the south root, $1-w\sim-2i\Omega s$. The slow and fast coefficients in the real basis $(f_{1/6},r_* f_{5/6})$ have phases $-\pi/12,7\pi/12$ and equal modulus. In the unscaled basis the quotient of the absolute fast and slow coefficients is
$$
2^{2/3}\frac{|\Gamma(-2/3)|}{\Gamma(2/3)}
\frac{\Gamma(5/6)}{\Gamma(1/6)}
\frac{\Gamma(\kappa+5/6)}{\Gamma(\kappa+1/6)}
=r_*
$$
by duplication and the definition of $r_*$ in the complete optical cosecant reference. Thus the first real part in (1) spans the required line with positive coefficient. Real series coefficients give $y(S-s)=e^{iN}\bar y(s)$ for the same inward branches. Also $W(\Re y,\Im y)=W_j/2$. The inwards reflection gives the second equation in (1) and the definition displayed there gives $W(L_n,R_n)=-\cos N$, which fixes the original normalization. At the irrational lock $\cos N\ne0$. Multiplication of the two real parts gives (2).

## A single reference diagonal in the original units

The physical first variation of the raw row on the $+j,+j$ diagonal, after removing the left unitary phase, is $-2j\int R_n U_0 L_n\,ds$, where $U_0$ is the angular mean in the common optical coordinate. In the directional mean term keep the R518 normalization $1/3$, with $\int U_0=-6\pi b$. For the root contributions take the two frozen leading means, including their pure third term, and extend their Bessel Mellin integrals over the whole positive line. Denote their sum by $\bar C_\Sigma$. This specifies the diagonal reference
$$
 T_j=2j\cos N+2\pi b\sin N-A_j\cos(N+\pi/6),\qquad
 A_j=(2j/W_j)(3j)^{-1/3} C_B\bar C_\Sigma .
 \tag{3}
$$
Indeed the R624 integrals of $x^{-2/3}(|a|^2-1)$ and $x^{-2/3}a^2e^{2ix}$ are $-C_B$ and $C_Be^{i\pi/6}$. Their real projection in (2) is $C_B[-\sin N+\cos(N-\pi/6)]=C_B\cos(N+\pi/6)$. The second integral includes the reflected plane, whose contribution would have to be reinserted if one started with the difference between the Bessel and plane kernels. Both roots have the same weight in this projection. Replacing $1/3$ by $2j/W_j$ in the exact signed mean gives an additional $2\pi b(6j/W_j-1)\sin N$, bounded by $2\pi b\,2.55/(6j+2.55)$. It is a separate error of (3).

The real bounds on the complete regular leading coefficients are $1.0786008<C_S<8.4869815$ and $37.3286809<C_N<55.8219911$. The factor $(2/3)^{2/3}(r_0\sqrt{\mu_0})^{-4/3}$ of the physical pure term is less than one since $r_0>.7369748,\ \mu_0>2.1964$. At the southern root $|a_0|<1.898482,\ |h_{\tau\tau\tau}|<3.206395\,10^{-7}$. At the northern root the corresponding bounds are $.728048,1.065889\,10^{-6}$. Consequently $38.40<\bar C_\Sigma<64.32$. The original gamma interval, the exact Mellin constant and the Wronskian bounds give $1.103056<C_B<1.103057,\ 6j\le W_j<6j+2.55$. [Complete mixed root reference](2026-12-09-e68bc6c3-R624-complete-two-temporal-root-reference.md) · [True fourth jets](2026-12-09-e68bc6c3-R624-original-physical-root-fourth-jets.md) · [Whole-cylinder basis](2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md).

## All orders and the actual finite list

For $j\ge4096$, $0<A_j<1.04$. Set
$$
 b_j=\frac{j}{\pi}\arctan\frac{\pi b+A_j/4}{j-\sqrt3 A_j/4}.
$$
With $\alpha=-3S/\pi$, (3) is a positive amplitude times $\cos(\pi(j\alpha+b_j/j))$, and $.69447<b_j<.789$. Suppose the distance of $j(j\alpha-t/2)+b_j$ from zero is at most $.093$ for an odd $t$. Write $h=j(j\alpha-t/2)$. The locked quadratic equation gives the integer
$$
1693t^2+4456jt+2932j^2=-24\sqrt3\, h+6772h^2/j^2 .
$$
The assumed interval places it strictly between 25 and 37. Its residue is 1 modulo 4 and $(t+5j)^2$ modulo 9; neither of the two possibilities 29 and 33 survives. Taking the nearest half-integer and using monotonicity of sine up to $\pi/2$ gives
$$
 |T_j|\ge(2-\sqrt3\,1.04/(2\cdot4096))
 \big[\pi\cdot.093-(\pi\cdot.093)^3/(6\cdot4096^2)\big]>.58427 .
$$
This lower bound applies to all positive integer $j\ge4096$, including discarded coordinates. For $355\le j<4096$ the directed checker tests every integer. It also reconstructs the 37,380 actual coordinate traces from the original 61,385 retained file, checking both SHA-256 digests before evaluating (3). Each number below is rounded down from an outward Q192 enclosure.

| Original retained orders | Count | Least lower endpoint at $j$ | Lower endpoint, rounded down |
|---|---:|---:|---:|
| 355–4095 | 3741 | 355 | 1.284499887 |
| 4096–24575 | 20480 | 10356 | .785104751 |
| 24576–524287 | 7143 | 48740 | .936958031 |
| $2^{19}$ through $2^{28}-1$ | 4806 | 959955 | .634415737 |
| $2^{28}$ through $2^{38}-1$ | 855 | 2593798055 | .588358492 |

Orders zero through 354, the two noncoordinate directions and the three controls do not enter this diagonal test. A lower bound for the complete physical row still needs the actual angular cross terms, the finite-clock waveform and remaining density errors, all intervening angular and temporal histories, and both polar graphs. [Directed checker](r508_physical_material_integral/r634_mixed_mellin_root_diagonal.py).


Reproduce with Python and the single argument retained-material-probe-indices.txt from run 48440279300, artifact 16351097741, ZIP SHA-256 014c65216b029c83e6127d1ab312388212b4d21fbace913bdfa70c5c904396f9. The reader asserts the original input digest. Standard output SHA-256 ca3c8b585c345e5ed25e947922f54eb88829fae911d548a29c0adc2e04f18f8b.
