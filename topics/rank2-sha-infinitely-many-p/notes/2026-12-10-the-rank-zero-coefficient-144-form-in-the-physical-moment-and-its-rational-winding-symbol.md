# The rank-zero coefficient-144 form in the physical moment and its rational winding symbol

Let $K=\mathbf Q(\omega)$, $\delta=1+2\omega$, $\omega^2+\omega+1=0$, and $E_d:y^2=x^3+d$. Keep the original degree-$90$ line on $E_1$, with CM differential $dx/(2y)$, the rank-two section $C=s_{225}$ and the unit frame $B=(x\sigma^2)^{45}$. Take the following two arithmetic reference sections on that same line,
$$
 R_0=a_{5625}/a_{5625}(0), \qquad R_*=a_{22500}/a_{22500}(0).
$$
We determine the form obtained with $R_*$ and a fixed rational modular symbol which reads the original first derivative from its Fourier rows. The associated triple product has the exact complex central order of $E_{225}$. The coefficients of $E_{144}$ supply a rank-zero form in this comparison.

## The physical reference and its Hecke character

The [two positive binary axes](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md) identify the original section $a_{22500}(z)=F_{22500}(c_*\delta z/4)$, of degree $480\cdot3/16=90$, in the same reduced theta frame as $a_{225}$. They identify its three old toric vectors and prove $a_{22500}(0)\ne0$, with $L(E_{22500},1)\ne0$. The ratio $22500/5625=2^2$ changes the actual cubic character at the old places. We keep this change in the compact action.

Fix an inert study prime $p$ satisfying the good-prime assumptions of the [signed comparison](2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md) and exclude the finitely many primes dividing the fixed denominators of the reference sections. Take $D_*>0$ clearing the physical pair for the [centered moment](2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md). The signed coordinates of the normalized sections satisfy
$$
 D_C(0)=0,\qquad D_B(0)=D_{R_0}(0)=D_{R_*}(0)=p+1.
$$
In the original marked variable $Y$ this gives
$$
 F_*=\frac{D_C}{D_{R_*}},\qquad F=\frac{D_C}{D_B},\qquad
 F_*'(0)=F'(0).                                                     \tag{1}
$$
The two complete quotients differ by the unit $D_B/D_{R_*}$. Formula (1) uses only its value at zero.

For a unit residue $\alpha$ of norm one modulo $180$ put $\tau=\alpha\bmod\delta\in\{1,-1\}$ and choose $b/\bar b=\tau\alpha$ modulo $180$. Write $\psi_d((b))=b\eta_d(b)$ in the holomorphic ideal convention. For $W(b)$ the oriented split isogeny correspondence and $w_R(b)$ its eigenvalue on the toric section $R$, the [two-slot factorization, (6)–(7)](2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md) gives multiplier $\tau/(w_C(b)w_R(b))$. It applies at every finite even centered level and in the complete limit. The selected $R_*$ is an eigenvector because its three compact toric character vectors occur on the specified physical axes. The global orientation calibration in [the coefficient-nine calculation, (2)–(5)](2026-12-10-the-single-coefficient-nine-cm-form-in-the-physical-first-moment-and-its-cubic-galois-projector.md) gives
$$
 \frac{\tau}{w_C(b)w_{R_0}(b)}=\eta_9(\alpha),\qquad
 \frac{w_{R_0}(b)}{w_{R_*}(b)}=\frac{\eta_{22500}(b)}{\eta_{5625}(b)}.
$$
For the latter identity, the change of the old Weil character in Yang's toric line is the inverse of the change of the finite ideal character. The comparison of the geometric and adelic torus actions uses the same global map of Heisenberg shifts $v\mapsto-\bar v\Omega/8$ on the common cover. The calibration fixes its sign $-1$ before specifying either label. Normalizing each section at zero leaves these eigenvalues unchanged.

For rational $a$ prime to the test ideal let $\vartheta_a=\eta_{d a^2}/\eta_d$. These are cubic Kummer characters, multiplicative in $a$ and independent of $d$, by the CM isomorphism over $\sqrt[3]{a}$. In particular $\eta_{22500}/\eta_{5625}=\vartheta_2$ and $\eta_{144}/\eta_9=\vartheta_4$. Since $\vartheta_4^2=\vartheta_{16}=\vartheta_2$, and $\eta_d(\alpha)=\tau\eta_d(b)^2$, the complete new multiplier is $\eta_{144}(\alpha)$. Write $f=f_{144}=\sum a_n q^n$ for the normalized primitive rational weight-two form of $E_{144}$. In the notation of the centered descent, every genuine finite even moment and its limit now satisfy
$$
 (\mathcal V_{p,h}^*)_c(q)=L_{p,h}^*(1)
       \sum_{\substack{n\equiv c^2\bmod180\\(n,30)=1}} a_n q^n,\qquad
 (\mathcal V_p^*)_c(q)=L_p^*(1)
       \sum_{\substack{n\equiv c^2\bmod180\\(n,30)=1}} a_n q^n,
 \qquad L_p^*(1)=-\frac{24D_*(p+1)}{p\delta}F'(0).                  \tag{2}
$$
Indeed the norm-one coefficient just found multiplied by the holomorphic generator gives the ideal coefficient $\psi_{144}$. The six generators contribute equally in the fixed norm class, as in (1) of the coefficient-nine calculation. Each identity remains valid when that level has zero first scalar; no division by a moment has been used.

## A fixed rational winding functional

Set $U=(\mathbf Z/180)^\times$. For an array $S=(S_c)_{c\in U}$ write $A(S)=\frac18\sum_{c\in U}S_c$. Its effect on the restricted rows in (2) is to retain each square residue once. Indeed $U\simeq C_2\times C_6\times C_4$ and $|U[2]|=8$. Write $f^{[30]}$ for the form with all coefficients at indices divisible by $2,3,5$ deleted. Multiplying the coefficients of this form by the indicator of squares gives the fixed oldform
$$
 f_{\square}=\frac18\sum_{\varepsilon\in\widehat U[2]}
                 f^{[30]}\otimes\varepsilon .
$$
The three independent generating characters are $\chi_{-4},\chi_{-3},\chi_5$. The twist by $\chi_{-3}$ fixes $f^{[30]}$ since $f$ has CM by $K$. At the split primes $7$ and $13$ its traces are $a_7=5$ and $a_{13}=2$. The pairs $(\chi_{-4}(\ell),\chi_5(\ell))$ are $(-1,-1)$ and $(1,-1)$ respectively. Thus the rational Hecke operator
$$
 \mathcal E=\frac14(1+T_7/5)(1+T_{13}/2)
$$
selects precisely the two twists $1,\chi_{-3}$ on the above span. The good Hecke operators commute with the fixed depletion. This proves
$$
             \mathcal E f_\square =\tfrac14 f^{[30]}.                 \tag{3}
$$

Here the winding period is nonzero. Indeed the integral model $y^2+y=x^3+2$ gives $E_{144}$ by $X=4x$, $Y=8y+4$. Its primitive conductor is $243$ and its functional equation has sign $+1$. The model, Euler factors and Fricke data are recorded for [243.b2](https://www.lmfdb.org/EllipticCurve/Q/243/b/2/) and [its primitive form](https://www.lmfdb.org/L/2/3e5/1.1/c1/0/3). Positivity can be checked with a rational margin. Put $t=\exp(-2\pi/\sqrt{243})$, so $3/5<t<7/10$. Splitting the Mellin integral at the Fricke midpoint gives $L(f,1)/2=\sum a_n t^n/n$. Among $1\le n\le7$ the only nonzero terms are $t,-t^4/2,5t^7/7$. Deligne's bound gives $|a_n|/n\le d(n)/\sqrt n\le2$, hence
$$
 L(f,1)/2 > 3/5-(7/10)^4/2-2(7/10)^8/(1-7/10)>0 .
$$

Take the winding integral on the result of (3), normalized by the same integral of $f$. Equivalently apply $L(\,\cdot\,,1)/L(f,1)$ to the finite rational forms after $\mathcal E A$. The Euler polynomials at $2,3,5$ evaluated at $\ell^{-1}$ are respectively $3/2,1,6/5$. Consequently the resulting functional on the rational line of arrays in (2) has the exact value $9/20$ on its normalized generator. It therefore extends algebraically to the study completion. Writing this extended rational modular-symbol functional as $\mathcal W$, we obtain
$$
 \mathcal W(\mathcal V_{p,h}^*)=\frac9{20}L_{p,h}^*(1),\qquad
 \mathcal W(\mathcal V_p^*)=\frac9{20}L_p^*(1)
        =-\frac{54D_*(p+1)}{5p\delta}F'(0).                          \tag{4}
$$
This constructs the fixed path and both good Hecke projectors before passing to the $p$-adic limit. In particular (4) does not apply a complex integration procedure to $p$-adic coefficients.

## The rank-zero factors and the usual Selmer group over a cubic field

Let $w=\sqrt[3]{10}>0$, $M=\mathbf Q(w)$, $H=K(w)$ and $\rho=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\xi$ where $\xi$ is either nontrivial character of $\operatorname{Gal}(H/K)$. Complex conjugation fixes $w$ and sends $\sigma:w\mapsto\omega w$ to its inverse. Thus $\rho$ is the two-dimensional standard representation of $S_3$. Its classical weight-one theta series is denoted by $g$. The local conductor of $\xi$ is $(10)$ in $K$: the cubic extension is tame ramified at each of $2,5$ since $v(10)=1$ there, is split at $3$ since $10\in1+9\mathbf Z_3$ is a cube, and is unramified away from $2,3,5$. The discriminant-conductor formula gives the primitive level $3N(10)=300$ for $g$.

Put $u_1=w/2$, $u_2=w^2/2$. The maps $(x,y)\mapsto(u_j^{-2}x,u_j^{-3}y)$ identify $E_{225}$ and $E_{22500}$, respectively, with $E_{144}$ over $M$. Here $u_1^6=225/144$ and $u_2^6=22500/144$. Over $K$ their CM characters differ from those of $E_{144}$ by the two opposite cubic characters $\xi,\xi^{-1}$. It follows, including inertia at the old places, that for the rational Tate representations
$$
 V_{144}\otimes\rho \simeq V_{225}\oplus V_{22500},\qquad
 \rho\otimes\rho \simeq 1\oplus\chi_K\oplus\rho .
$$
The quadratic twist $E_{144}^{\chi_K}$ is rationally $3$-isogenous to $E_{144}$; this also follows from CM induction. Thus the *primitive* triple product, with every local factor, is
$$
 L(f\otimes g\otimes g,s)
       = L(E_{144},s)^2\,L(E_{22500},s)\, L(E_{225},s).              \tag{5}
$$
The first three factors counted with multiplicity have nonzero central values. In particular the order at $s=1$ is exactly $\operatorname{ord}_{s=1}L(E_{225},s)$, with explicit leading-coefficient multiplier $L(E_{144},1)^2 L(E_{22500},1)$. The three Artin parts $1,\chi_K,\rho$ have respective orders $0,0,\operatorname{ord}_{s=1}L(E_{225},s)$.

The sum of the identity on $E_{144}$ and the above two maps induces a rational isogeny
$$
 E_{144}\times E_{225}\times E_{22500}\longrightarrow
             \operatorname{Res}_{M/\mathbf Q}E_{144}.
$$
After identifying the elliptic factors over $H$, the three embeddings give the length-three Fourier matrix $(\omega^{ij})_{0\le i,j\le2}$. Its conjugate transpose times itself is $3I$ and the norm of its determinant is $27$. The isogeny has degree $27$, with kernel killed by $3$. At every $p>3$, the maps on $p^n$-torsion and the local Kummer images are isomorphisms, since the quasi-inverse composes to multiplication by $3$. Global and local Shapiro, followed by the Mordell–Weil quotient, identify the *whole* usual primary group over $M$ with
$$
 \Sha(E_{144}/M)[p^\infty]\simeq
 \Sha(E_{144}/\mathbf Q)[p^\infty]\oplus\Sha(E_{225}/\mathbf Q)[p^\infty]
                   \oplus\Sha(E_{22500}/\mathbf Q)[p^\infty].        \tag{6}
$$
The two rank-zero analytic factors have finite Tate–Shafarevich groups by the analytic-rank-zero theorem for modular elliptic curves. For all sufficiently large $p$ the middle term is therefore the whole right hand side. This identifies a fixed cubic field in which the only possible infinite primary group in (6) comes from the original target. It does not settle whether the scalar in (4) is nonzero for infinitely many study primes.
