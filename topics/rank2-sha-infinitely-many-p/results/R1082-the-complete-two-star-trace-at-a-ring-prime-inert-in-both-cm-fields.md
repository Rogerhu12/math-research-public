# The complete two-star trace at a ring prime inert in both CM fields

**已证明。** 当环类素数在两个虚二次域中都惰性时，反参考角的未归一迹在整个整群环上等于两个射影直线的邻格和。这个等式包含零角、全部非本原范数以及全部 Fourier 指标。两个 Hilbert 球的 Hecke 迹各为零。模原环类阶的二次系数因此正好是两个一阶有向邻边读数的乘积在原函数上的取值。此处确定了椭圆首导所需的全局泛函，指定取值的非零仍待证明。

Take $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$, $F=\mathbf Q(\sqrt7)$ and $r=137$. Use the actual inverse-reference input of the [fixed upper trace](R1082-the-inverse-reference-angle-and-the-complete-trace-to-the-fixed-upper-theta-form.md). Thus $\nu$ is the quartic character at the original $136$ flags, $\nu^2=\gamma$, $\kappa=(p^2-1)p^b$, and the high theta form is $H_\kappa=\theta_K(\nu\Lambda)$, where $\Lambda((a))=(a/\bar a)^{\kappa/2}$. At a good odd ring prime $q$ **inert in both $K$ and $I$**, $F$ splits. Write $k=\mathbf F_q$, $E=\mathbf F_{q^2}$, $N=q+1$, $m=p^M\parallel N$, $h=N/m$, with $p>3$. Fix the surjective digit $d:E^\times/k^\times\to\mathbf Z/m$ with the prescribed orientation. Work in $\mathbf Z_p[C_m]$, with generator $Z$ and norm $N_C=\sum_{j=0}^{m-1}Z^j$. Retain the two physical length-five flags at $2$, the fixed local model at $7$, and all $136$ marked terms at $r$. A fixed flag transported with nonzero displacement is multiplied by its actual power of $Z$.

## The unnormalized trace on the full local lattice

Let $A=\mathbf Z_q$, $L=\mathcal O_{I,q}\oplus\mathcal O_{K,q}$, and $Q(X,y)=N_I X+N_K y$. Both summands are the integral anisotropic unramified binary norm plane. The resulting quaternary lattice is split and self-dual at $q$. On the low plane define
$$
 W_Z(y)=Z^{d(\bar y)}\quad(y\in\mathcal O_{K,q}^\times),\qquad
 W_Z(y)=hN_C\quad(y\in q\mathcal O_{K,q}),
$$
and set $W_Z(y)=0$ off $\mathcal O_{K,q}$. A bar on an argument of $d$ here denotes reduction. This is the complete sum of the $N$ inverse-image line lattices. The $hN_C$ value is essential already in characteristic zero.

For the two actual conductor-$q$ packets the incoming inverse-reference mass and trace are exactly those in the cited fixed upper trace. To check the change of ray, the interval lattice $A+qA\sqrt{-7}$, the two $\operatorname{End}$ shifts, the distance-two frame on the high representation, and the normalized low Whittaker test in that calculation all use $K_q$ only. The Gaussian input is used there as a sphere in the trilinear pairing. It remains a sphere when $I_q$ is unramified quadratic. The $q^2$ frame factor, the high-line binary Weil scalar $-1/q$, the $1/N$ common-similitude low Whittaker normalization, the two bare masses $N^2$ and the raw trace degree $qN$ therefore give the very same **outer minus sign** in formula (4) there. In the simultaneous translate of the remaining two binary Schwartz functions the unramified binary signs now have product $+1$. Thus the translated test at unit similitude is
$$
 \Psi(v)=q^{-2}{\bf1}_{q^{-1}L}(v) W_Z(qy),\qquad v=(X,y).
$$
The spherical Gaussian plane and every original finite flag away from $q$ remain in this test. The sum over the two Bruhat charts of the raw trace is
$$
 T(v)=q^2{\bf1}_{Q(v)\in A}\Psi(v)+
 q\,\mathcal F\big({\bf1}_{qQ(v)\in A}\Psi(v)\big)(v).                 \tag{1}
$$
The charts are $n(b)$ for $b\bmod q^2$ and $w n(qb')$ for $b'\bmod q$. The Fourier transform is for the polar form of $Q$, with self-dual measure $\operatorname{vol}L=1$ and the unramified conductor-zero additive character. The Weil index is $+1$ for this hyperbolic quaternary space. Changing the additive sign has no effect on the line sums below. The inverse-reference mixed integral pairs **$-T$** against the fixed high form with all the original non-$q$ factors.

Let $\mathscr D$ be the set of $k$-isotropic lines in $L/qL$. Both binary coordinates of each such line are nonzero. For $D\in\mathscr D$ put $f_D=Z^{d(y_D)}$ on any generator, and let $M_D$ be its self-dual $q$-neighbor. Then there is an equality of Schwartz functions
$$
                          T=\sum_{D\in\mathscr D}f_D{\bf1}_{M_D}.       \tag{2}
$$
Indeed take a lift $v_D$ of a generator with $Q(v_D)\in q^2 A$, which exists by nonsingularity. Write $L_D^0=\{v\in L:B(v,v_D)\in qA\}$. One has $M_D=L_D^0+Aq^{-1}v_D$. If $v\notin L$ contributes to either side then $qv\in L$ has nonzero reduction and $Q(v)\in A$. The reduction spans a unique $D$. Writing $v=cq^{-1}v_D+w$ with $c\in A^\times$, $w\in L$, integrality of $Q(v)$ is exactly $w\in L_D^0$. The second term of (1) is supported in $L$ by invariance of its input under translation by $L$. This proves equality off $L$.

For integral $v$ the first term in (1) gives $hN_C$. The second term on the zero residue class of $qv'$ gives $hN_C/q$. On each nonzero isotropic residue line, summation of the additive character over $k^\times$ gives $q{\bf1}_{D\perp v}-1$. Its contribution is $f_D(q{\bf1}_{D\perp v}-1)/q$. A fixed $k$-line of possible $y$ occurs for exactly $N$ isotropic lines: fix a generator $y$ and solve $N_I X=-N_K y$ in $E^\times$. Hence $\sum_D f_D=NhN_C$. The total is
$$
 hN_C+\frac{hN_C-NhN_C}{q}+
           \sum_{D\perp v}f_D=\sum_{D\perp v}f_D ,
$$
which proves (2) on $L$. This checks the entire old norm, including $Z=1$ and $q\mid Q(v)$. In particular (2) can be inserted in every Fourier coefficient before applying the fixed upper functional. [Cai–Fan–Jiang, §§2.1–2.2 and Theorem 3.2](https://arxiv.org/pdf/2310.02801)

## The two marked Hilbert edges

Use $D_7=(-1,-7)_{\mathbf Q}$ and the [twisted Shimizu isometry](R1082-the-hilbert-base-change-representation-and-the-torus-of-the-complete-inert-angular-shell.md)
$$ (X,y)\longmapsto y+Xj/s,\qquad s^2=7 .$$
Choose the first of the two places of $F$ above $q$ and its $s\in A^\times$. In the corresponding $\operatorname{End}_A(\mathcal O_E)$ model, $i$ is multiplication by $i$ and $j/s=t\,c$ where $c$ is unramified quadratic conjugation and $N(t)=-1$. Here $\mathcal O_E$ denotes the unramified quadratic integer ring with residue field $E$. Such a unit exists by unramified norm surjectivity. The lattice $L$ maps onto the matrix order: the linear and semilinear parts are integral, independent and recoverable integrally by conjugation with $i$ since $2$ is invertible. The model sends $v$ to the operator $u\mapsto yu+tX\bar u$.

For image line $a$ and kernel line $b$, use the rank-one residue operator
$$ u\longmapsto a\,\operatorname{Tr}_{E/k}(iu/b),\qquad
              a,b\in E^\times/k^\times .
$$
All rank-one projective operators occur once. Its linear coefficient is $ai/b$, so
$$                       d(y_D)=d(a)-d(b).                            \tag{3}$$
The class of $i$ has order two modulo $k^\times$. Formula (3) thus has no choice-of-lift phase. Reversing the convention of the given ring logarithm reverses the two displayed digits simultaneously. In the two split Hilbert factors take $g_a,g_b$ integral matrices of determinant exactly $q$ whose residue images are the indicated lines. Then
$$                     M_{a,b}=q^{-1}g_a L\,\operatorname{adj}(g_b).    \tag{4}$$
The rank-one reduction has image $a$ and kernel $b$ since $\ker(\operatorname{adj}g_b\bmod q)=\operatorname{im}(g_b\bmod q)$. The elementary divisors of the map in (4) are $q^{-1},1,1,q$ and its determinant-form multiplier is one. Thus (4) is the self-dual neighbor above; changing either integral representative with the same target line leaves the lattice unchanged.

Let $B(g_1,g_2)$ denote evaluation of the actual Hilbert theta function with **rational scalar component $1$**. Its two local representations are copies of the spherical $\pi_q$ of the fixed upper form. With this convention pairing the theta series of (4) gives
$$ (\omega_\pi\chi_F)(q^{-1})B(g_a,g_b)=-B(g_a,g_b),                  \tag{5}$$
up to the single common fixed global normalization of the previous comparison. This is the scalar factor of Hsieh–Yamana (2.1) and Proposition 2.9. Here $\omega_\pi=\chi_K$, $\chi_F(q)=1$, and $\chi_K(q)=-1$. The two minus signs from (5) and the outer inverse-reference formula cancel for the original mixed pairing. Equivalently keep the signed rational scalar inside every marked theta evaluation and retain the outer minus. [Hsieh–Yamana, §2.4, Propositions 2.9–2.11](https://www.math.ntu.edu.tw/~mlhsieh/research/Trilinear.pdf)

## The complete second coefficient

Both Hecke traces at the split places of $F$ are zero. The local inducing character $\nu\Lambda$ on $K_q^\times$ is unramified and takes the rational uniformizer to $1$ in the unitary convention, hence its two Satake parameters are $1,-1$. Each complete set of $N$ equal-determinant neighbor translates therefore sums to zero on the sphere. In particular
$$
            \sum_a B(g_a,g_b)=0,\qquad \sum_b B(g_a,g_b)=0
$$
for each fixed other flag, with the entire global test and with either fixed dyadic orientation. These identities apply in characteristic zero before taking angular coefficients.

In $(\mathbf Z_p/m)[U]/U^3$ substitute $Z=1+U$. This is well-defined since $m$ and $\binom m2$ vanish there. Equations (2)–(5) give the following coordinate of the original mixed input, in the convention of (5):
$$
 [U^2]\sum_{a,b} Z^{d(a)}Z^{-d(b)} B(g_a,g_b)
            =-\sum_{a,b}d(a)d(b) B(g_a,g_b).                         \tag{6}
$$
For a coefficient field or a fixed rational Fourier functional with denominators, the congruence means first performing these identities in its integral numerator, then paying its actual denominator. The terms with $\binom{d(a)}2$ and $\binom{-d(b)}2$ vanish by the complete column and row sums. The constant and linear terms vanish separately by the same identities, so a fixed shift $Z^c$ introduces no correction at the displayed order. This calculation also holds for each original tame input before taking its prescribed linear combination. In particular it retains the marked Gaussian unit average, both oriented $32$ flags, and the entire $137$ sum.

For the corresponding scalar logarithmic packets $A_\gamma(Z)$ and $B_1(Z)$ on this ray, the parent traces are zero after the specified torsion clearing: the reference trace at $q$ equals $a_q(E_1)B_{\max}=0$, and the genus trace is zero as well. Thus $[U^2](A_\gamma(Z)B_1(Z^{-1}))=-A_\gamma'(1)B_1'(1)$. Its comparison with (6) uses the actual Coleman constants and the common global Shimizu, Petersson, archimedean, and Hodge normalization of the mixed formula. Formula (6) supplies its complete marked automorphic test. Obtaining its nonzero value at the original evaluation, or deriving the elliptic conclusion from a reference derivative, also requires the relevant arithmetic input on this ray.
