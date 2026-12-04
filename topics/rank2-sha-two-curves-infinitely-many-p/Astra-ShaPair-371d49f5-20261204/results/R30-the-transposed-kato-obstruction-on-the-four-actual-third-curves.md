# R30 — The specified angular Kato class on the transpose of the four actual paths

**已证明的中间结论。** Each original column has a nonzero rational global obstruction space. Its pairing with the specified Kato class is expressed through the actual unique global finite lifts from R12. This does not evaluate that pairing or bound either original usual Selmer group.

Fix a column $j$ of [R12](R12-actual-two-step-paths-and-the-original-strict-compact-row.md) and a sufficiently large good coefficient prime. Its notation is $W=(V_pE_{137}\otimes V_pE_{219})_{\mathrm{ang}}$. Put $V_D=V_{C_{1j}}\oplus V_{C_{2j}}$, $B=W^\vee(1)$, $f=(\lambda_1 f_{1j},\lambda_2 f_{2j})$, with the nonzero strict logarithmic coefficients and the actual $f_{ij}=\pm{\rm AJ}(\Gamma_{ij})/2$ in the marked convention of R12. Let $G=G_f^\vee(1)$. The test below uses the fixed normalized Kato class $z\in H^1(G_{\mathbf Q,S},B)$ of [#55 R8](../../Astra-ShaPair-83a984dc-20261204/results/R8-integral-angular-kato-detector-and-original-compact-cups.md) (or a specified scalar multiple as in the R23 comparison). It gives a nonzero, explicitly marked domain for the obstruction in *each* column.

## The four auxiliary curves and rational endpoints

Write $\lvert r/s\rvert=R/S_0$ in lowest terms using the R12 values, $g=\gcd(R-S_0,R+S_0)$, $A=\lvert R-S_0\rvert/g$, $B_0=(R+S_0)/g$. The four curves have the rational models $Y^2=X(X+A^2)(X+B_0^2)$. To compute the marked point, take $k=\sqrt{x(P_i)x(Q_j)}>0$, $L=R/\lvert r\rvert$, $x_0=L$, $w_0=L^2 y(P_i)y(Q_j)/k^3$, $U=2(w_0+x_0^2)-R^2-S_0^2$. Then $D_{ij}=(U/g^2,2x_0 U/g^3)$. The $+\infty$ of the marked quartic maps to the Weierstrass origin by the pole orders of $U$ and $2x_0 U$. In particular this uses R12's exact endpoint convention, including the sign of $y(Q')$.

| $ij$ | $A$ | $B_0$ | good $q$ | $D_{ij}\bmod q$ | $8D_{ij}\bmod q$ | $w(C_{ij})$ |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| 11 | 4033 | 24583 | 19 | (18,13) | (17,18) | +1 |
| 12 | 187934443033 | 317092199983 | 31 | (3,14) | (20,3) | +1 |
| 21 | 291787 | 1558763 | 23 | (5,17) | (0,0) | −1 |
| 22 | 12348121114363 | 20311127356187 | 31 | (24,11) | (9,6) | −1 |

Each curve has full rational two-torsion and the order-four point $(AB_0,AB_0(A+B_0))$ above $(0,0)$. The torsion classification over $\mathbf Q$ implies exponent at most eight. The displayed doubles thus prove all four $D_{ij}$ nontorsion. R9 had already shown this for $11$ with a four-torsion change of base point.

Here is the conductor and sign calculation. For odd $q\mid AB_0$ the cubic is nodal with rational tangent slopes, so $w_q=-1$. At odd $q\mid B_0^2-A^2$ the double root is $-A^2$, and $w_q=-(\frac{-1}{q})$. Both cases are multiplicative since $A,B_0$ are coprime. At 2 take the twist by $-1$, $y^2=x(x-A^2)(x-B_0^2)$, and substitute $x=4X+A^2,\ y=8Y+4X$. The resulting equation has $a_1=1,\ a_2=(2A^2-B_0^2-1)/4$ even, $a_4=A^2(A^2-B_0^2)/16,\ a_3=a_6=0$. Here $v_2(B_0^2-A^2)=4,4,6,6$, respectively. Its $c_4$ is odd and its discriminant valuations are $0,0,4,4$, so the twisted curves are respectively good, good, multiplicative, multiplicative. Twisting back by the ramified quadratic character $\chi_{-1}$ of conductor exponent two leaves no inertia invariants on the Weil representation. The monodromy correction is therefore one. Both unramified Weil characters acquire the same $\chi_{-1}$; the phases from their unramified twists cancel since the determinant is a positive norm character. Thus $w_2=w(\chi_{-1})^2=\chi_{-1}(-1)=-1$ and the conductor exponent is four. The archimedean sign cancels $w_2$. Accordingly $N=16\operatorname{rad}_{\rm odd}(AB_0(B_0^2-A^2))$ and the displayed quartet of global signs follows by counting split odd primes. The accompanying exact script checks the complete odd prime supports by division, the endpoint arithmetic and every reduction. PARI's independent $\mathrm{ellglobalred}$ and $\mathrm{ellrootno}$ give the same four conductors and signs.

For $C_{11}$ a second concrete point is
$$
R'=(3033319551769/4624,\;7412857512295265485/314432).
$$
The marked $D=(-44209201,-831840326016)$ and $R'$ are independent. Under the two-descent $(X,X+A^2)$, their squareclasses are $(-1,-3)$ and $(61\cdot109,5\cdot109)$. The point of order four above and $T=(-A^2,0)$ have squareclasses $(13\cdot31\cdot37\cdot61\cdot109,\ 2\cdot37\cdot73\cdot109)$ and $(-1,-3\cdot73\cdot137)$. The first coordinates at 13 and 61 remove the order-four generator and $R'$ in any dependence; the second coordinate at 73 separates $T$ from $D$. All four classes are independent. The injection of rational torsion modulo twice rational torsion into $C_{11}(\mathbf Q)/2C_{11}(\mathbf Q)$ follows because any rational half of a torsion point is itself torsion. Its image has dimension two, since the torsion classification leaves precisely two cyclic two-primary factors here. Thus the two displayed independent torsion classes span this image. Dividing a putative primitive relation modulo torsion by its largest common power of two now proves independence over $\mathbf Q$. The elliptic logarithm of a rational nontorsion point is nonzero: its kernel on the compact group $C_{11}(\mathbf Q_p)$ is torsion, by injectivity of the formal logarithm on a sufficiently small finite-index subgroup. The rational Kummer map is injective on $C_{11}(\mathbf Q)\otimes\mathbf Q_p$. Hence $u_p=\log_p(R')\kappa(D)-\log_p(D)\kappa(R')$ is a specified nonzero element of the fine Selmer space for every good $p$.

## The global obstruction and the actual local normalization

Use modified real local cochains. Write $s_{ij}=\dim_{\mathbf Q_p} H^1_f(\mathbf Q,V_{C_{ij}})$. At every finite $v$, $V_{C_{ij}}^{G_v}=0$ since local elliptic $p$-power torsion is finite. Local duality also gives $H^2(\mathbf Q_v,V_{C_{ij}})=0$. Away from $p$ the Euler characteristic implies $H^1(\mathbf Q_v,V_{C_{ij}})=0$. Compact-support duality and the compact localization triangle therefore give
$$
 H^2(G_{\mathbf Q,S},V_D)^\vee=H_c^1(G_{\mathbf Q,S},V_D)
 = \bigoplus_{i=1,2}\ker\bigl(H^1_f(\mathbf Q,V_{C_{ij}})\longrightarrow H_f^1(\mathbf Q_p,V_{C_{ij}})\bigr).
$$
This uses the principal polarizations. With lattices the corresponding statement first pairs the locally trivial $H^2$ with the discrete fine $H^1$ for the Cartier dual; the displayed rational formula also follows directly from the rational compact-support duality. Each Kummer $D_{ij}$ spans the one-dimensional finite localization, so the dimension of this space is $s_{1j}+s_{2j}-2$. By the proved $p$-parity theorem over $\mathbf Q$, $s_{1j}\ge2$ is even and $s_{2j}\ge1$ is odd. Each column therefore has an *odd, positive-dimensional* obstruction space for all such $p$. The first has the explicit $u_p$ above. [Dokchitser–Dokchitser, Th. 4.19](https://arxiv.org/pdf/math/0610290), [Lim–Sharifi, Theorem 4.5.1 and its localization triangle](https://ems.press/content/serial-article-files/26190).

The exact sequence $0\to V_D\to G\to B\to0$ sends $z$ to $\delta(z)$ in this group. Its two components are separately $\pm\lambda_i f_{ij}^{\,t}\smile z$; vanishing of the sum in this direct sum demands vanishing in each component. There is an explicit dual description. For every $u\in H_f^1(\mathbf Q,V_{C_{ij}})$, the extension with the single unscaled $f_{ij}$ has a unique global finite lift $\widehat u$ of $u$. Indeed at good $p$ the crystalline exponential lifts the finite class by surjectivity on filtered de Rham tangent spaces and absence of Frobenius-fixed parts in both graded pieces. At other finite $v$, $u_v=0$ and the zero lift exists. The restricted locally trivial $H^2(W)$ vanishes by the zero dual finite angular Selmer from #55 R8. Poitou–Tate adjusts an arbitrary global lift uniquely modulo the local finite conditions, using the vanishing of both finite angular Selmer groups from the same theorem. This is R12's lifting proof applied to a general $u$. If $u$ is fine, the localization $\widehat u_p$ comes from a unique element of $H_f^1(\mathbf Q_p,W)$ since $V_C^{G_p}=0$, with finite exactness also following from the crystalline exponential. Away from $p$ its class is zero. By the transposed connecting map in compact Poitou–Tate duality, or by subtracting the cochain of $\widehat u$ from the compact $f_{ij}$-cup of $u_c$,
$$
 \langle\delta(z)_{ij},u_c\rangle
     =\pm\lambda_i\langle{\rm loc}_p z,\widehat u_p\rangle_{\rm Tate}.
$$
Here $u_c$ is the unique compact lift. The image of the fixed $z_p$ generates the singular angular line by #55 R8, paired perfectly against this finite $W$-line. Thus a global lift of this *particular* $z$ exists exactly when the displayed $\widehat u_p$'s vanish for every fine $u$ in both actual blocks. The pure-class equality for $u_p$ at $C_{11}$ is an explicit first test; it is not evaluated here.

At a finite $\ell\ne p$, the map $H^1(\mathbf Q_\ell,G)\to H^1(\mathbf Q_\ell,B)$ is an isomorphism by the local elliptic vanishings. In addition $G^\vee(1)=G_f$ has no local invariant: $V_D$ has none, and $W$ has none by potential good reduction of the two original CM curves and their nonzero joint weight. Thus $H^2(\mathbf Q_\ell,G)=0$; the Euler formula gives $h^1=h^0$, precisely the dimension of the unramified group $H^1_f(\mathbf Q_\ell,G)$. This proves the full finite condition at every such place including the bad ones.

At $p$ the specified $z_p$ has nonzero singular projection, so its lift can have at most a **relative** finite normalization in the $V_D$-direction. For the split ordinary study primes $B^{G_p}=0$: its two Gaussian characters have nontrivial inertia, since the ordinary CM characters have inertia weights 1 and 0. Once a global lift exists, the set of localizations of all global lifts is therefore one affine translate of $H^1_f(\mathbf Q_p,V_D)$. Indeed the four nontorsion points give the whole finite space on their respective blocks, and the image of $H^1(G_{\mathbf Q,S},V_D)$ is orthogonal to that space by global reciprocity and the away-$p$ vanishing. Local finite elliptic conditions are self-annihilating, so that image is exactly the finite space. A candidate local geometric lift lies among the global localizations precisely when its class in the affine quotient by this space agrees with the class of one global lift. The transposed extension at this stage imposes neither that equality nor any upper bound on the two original usual Selmer groups.

## Exact arithmetic certificate

The [verification script](../scripts/verify_R30_transposed_auxiliary_curves.py) uses rational arithmetic, trial primality proofs, exact division of the complete odd prime supports, square tests and finite cubic group laws. It verifies every displayed endpoint and two-descent symbol, without numerical analytic ranks. Its SHA-256 is `83c79e66f4a7c06def58437f2e23ba8ba3327a6b27af13721d603f916afe010c`. The four conductors are respectively
$$
1665772975841520,\quad
811163335811901521323674656628779280,\quad
241264247849106072240,\quad
1401163669368428932292419115844115657393680.
$$
The proof of the signs is the local calculation above, with the exact odd supports checked in the script. The nontorsion proof uses the displayed reductions and the rational torsion classification; it does not infer rank from a numerical central value.
