# Exact radical coordinates for the original ordered real 37-isogeny

Work with $E_0:y^2=x^3+1$, $R=(0,1)$, $D_i=(-\omega^i,0)$ and $S_i=D_i+R=(2\omega^i,-3)$. The cyclic group $H=E_0(\mathbf R)[37]$ is the chosen base line in the [six-mark Laurent recurrence](2026-12-07-the-ordered-six-mark-laurent-recurrence-and-the-native-kummer-coordinates.md). Its normalized Vélu quotient sends $R$ to $(r,b)$, with tangent slope $m$ and $3r=m^2$. Put $c_H=\sum_{M\in H\setminus\{O\}}x(M)$. The three fixed inputs to the original recurrence are
$$
 \tau=\lambda^6,\qquad M=m\lambda,\qquad E=(1+9c_H/m^2)/\lambda^3,
 \qquad \lambda=\sum_{i=0}^2\omega^i\frac{2b}{m(X_H(S_i)-r)} .
$$
The constant $1/3$ in each branch of the Laurent construction sums to zero here. Complex conjugation exchanges the two non-real old marks and inverts $\omega$, so these three inputs are real.

## Computation with the full cyclic kernel

Choose $P\in H$ so that $V=x(P)^3$ is the largest real root of the generic factor $F$ of the 37-division polynomial in the variable $V$. To see the marking, real positive $V$ lifts to a real point by taking the real cube root for $x$. All 37-torsion in the connected real elliptic group lies on $H$, and $H$ differs from both conjugate CM eigenlines. There are such positive roots since the least positive period divided by 37 lies before the points with $x=0$ (the order-three marks). The orbit of a 37-division point with both split components nonzero has $36^2$ members by the full split inertia image. The function $x^3$ quotients by all six CM units, giving the unique generic degree-$216$ factor. The certificate also checks the degree and factors the polynomial over $\mathbf Q$.

Write $x=x(P)$, $x_k=x([k]P)=xR_k(V)$ for $1\le k\le18$. Each multiple is obtained from the exact multiplication polynomials $A_k,B_k$ of the short curve, $x([k]P)=A_k(x)/B_k(x)$. The powers of $x$ in $A_k$ and $xB_k$ occur in the same residue class mod 3, so $R_k$ belongs to $\mathbf Q(V)$. Set
$$
 c_0=2\sum R_k,\qquad m_0=6\sum R_k^{-1},\qquad b=37+8\sum (V R_k^3)^{-1}.
$$
Then $c_H=xc_0$ and $m=m_0/x$. Indeed in the normalized vector extension $a_{\pi R}=-m/3=\sum_{M\in H}a_{R+M}$. The two slopes $(y(\pm[k]P)-1)/x_k$ add to $-2/x_k$ and the opposite vertical coordinates cancel. For $b$ sum the Vélu coordinates $y(R+M)$: the pair at $\pm[k]P$ contributes $2+8/x_k^3$ by the chord formula, and $y(R)=1$.

For a cube root of unity $t$ apply Vélu at $(2t,-3)$, and write
$$
 X_H(2t,-3)-r=xA+B t+x^2Ct^2
$$
in the ring $t^3=1$. With $U_k=2(VR_k^3+10)/(8-VR_k^3)^2$ the three coefficients are
$$
 \begin{aligned}
 A&=\sum R_k[U_k(VR_k^3+16)-4]-m_0^2/(3V),\\
 B&=2+\sum[U_k(4VR_k^3+16)-4],\\
 C&=12\sum U_kR_k^2.
 \end{aligned}
$$
For verification the contribution of the pair outside the original $2t$ is $2(x_k^3+10)/(2t-x_k)^2-4t-4x_k$. Multiplication by $(4t^2+2x_k t+x_k^2)^2/(8-x_k^3)^2$ computes the indicated denominator. The $t^2$ coefficient of the inverse of $a+bt+ct^2$ is $(b^2-ac)/(a^3+b^3+c^3-3abc)$. Hence
$$
 \lambda=xL,\qquad L=\frac{6b(B^2-VAC)}{m_0(VA^3+B^3+V^2C^3-3VABC)}.
$$
In particular exact arithmetic in the one degree-$216$ quotient gives
$$
 \tau=V^2L^6,\qquad M=m_0L,\qquad
 E=\frac{1+9Vc_0/m_0^2}{VL^3}.                                    \tag{1}
$$

## The marked sextic values

For the **positive** real root $d$ of $d^6=37$, the answer in increasing basis $1,d,d^2,d^3,d^4,d^5$ is
$$
\begin{aligned}
 41430528\,\tau&=39503642+40124095d-2149885d^2+427720d^3-7000585d^4+541585d^5,\\
 M&=7+9d+4d^2+d^4,\\
 39135393\, E&=36556592+3107771d-262813d^2+3842528d^3+385343d^4+284477d^5 .
\end{aligned}                                                       \tag{2}
$$
In particular $M$ itself is an algebraic integer. The minimal polynomial of $\tau$ over $\mathbf Q$ is
$$
 T^6-\frac{533833}{93312}T^5+\frac{11439640595}{1289945088}T^4
 +\frac{2385520655}{47775744}T^3-\frac{2311418135}{14155776}T^2
 +\frac{173411631}{1048576}T-\frac{34869635163}{620756992}.
$$

The [PARI/GP certificate](../scripts/check_ordered_native_sextic_coordinates.gp) first obtains these values in $\mathbf Q[V]/(F)$. It constructs the $216$ by $6$ coefficient matrix of $1,\tau,\ldots,\tau^5$. It solves for $\tau^6,M,E$ on six independent rows, then verifies the three resulting polynomial identities on **all** coefficients. It checks irreducibility of the displayed sextic, maps both embeddings into $\mathbf Q[d]/(d^6-37)$, and verifies each embedding by substitution. To select the original one it separates the two real $\tau$ values by a rational cut. At the largest real root of $F$ it certifies the sign of the corresponding reduced polynomial against that cut by Sturm counts on a rational isolating interval, including a count above the interval. At the positive root of $d^6-37$ a second rational interval and Sturm test certify the matching sign for (2). The largest-root rule is used only to pick the real kernel; every reduction and every coordinate identity is exact.

Run the script from standard input with PARI/GP 2.17.3 and a 512000000-byte initial stack. The [Actions run](https://github.com/Rogerhu12/math-research-public/actions/runs/47795025174), job 146546500003 at workflow revision 1036c6fccf08c558307efa37f1033258e96936d9, completed the certificate at 09:59:23 UTC on 2026-12-07. Source SHA-256 is `bc1291b9b50e72c67869af86b0c817b2ac7fa67bbc56a787e110889833777b85` and stdout SHA-256 is `029a052ff7348f942c2b4529494ad75c56e3d3a26d55e6a87dd7b3e1cb0850db`.

At the inert progression $p\equiv5\bmod222$, in the complete residue algebra $\mathbf F_p[d]/(d^6-37)$ let $r^3=37$ with $r\in\mathbf F_p$. There is a unique such $r$, and $(37/p)=-1$ by reciprocity. Consequently the arithmetic Frobenius is
$$
                    d\longmapsto -r/d .
$$
Indeed $d^{p+1}=37^{(p+1)/6}$ has cube $-37$. This action exchanges Kummer components $1,5$ and negates the third component. Both actual $h_3$ projections of the preceding recurrence vanish exactly when its common integral element has zero coefficients at $d,d^3$ modulo $p$. Its odd part may then still be a multiple of $d^5$. Formula (2) makes the three input coordinates independent of $p$ and specifies the mark for the original rank-two readings. The recurrence and its Hasse and divided-power factors retain their actual dependence on $p$.
