# R142. Two marked torsion points in the original 137-kernel on a positive-density progression

Let $E=E_{137}$, let $E_1$ be the R138 lemniscatic model, and use the actual $P,T$ of R113. We use the fixed R356 function $h=\lambda g_{-P,T}$ on $E$, with $g$ monic at $O$ in the parameter $-x/y$ and
$$
 \operatorname{div}(h)=[-P]+[T]-[O]-[T-P],\qquad
 C_Q=\prod_{S\in2E(\mathbf F_Q)}h(Z+S).
$$
The last identity is the identity of rational functions of $Z$ proved in R355–R356; its right side is the canonical constant even at the apparent singular evaluations. We exhibit an actual intermediate norm of this function whose divisor belongs to the fixed old cyclic kernel of the angular source. The norm's multiplicative scalar will be retained.

## The ray and its marked fibres

Put $\delta=11-4i$. At a rational Gaussian split prime $Q=\pi\bar\pi$ retain the R42 orientation, in particular $[\bar\pi]$ is Frobenius at the chosen place. Consider
$$
 \bar\pi\equiv5\bmod8,\qquad \bar\pi\equiv1+\delta\bmod\delta^2,
 \qquad \pi\equiv129\bmod\delta,\qquad
 \gamma=(\bar\pi-1)/\delta,\quad \tau=\gamma/2 .
$$
Thus $Q\equiv9\bmod16$, $Q\equiv129\bmod137$, and $(Q/137)=1$. We have $\gamma\in4\mathbf Z[i]$, $\gamma\equiv1\bmod\delta$, and $Q$ is prime to $\mathrm N\tau$ for all sufficiently large $Q$. In the chosen reduction of $E$, its $(137/Q)=1$ twist makes Frobenius $[\bar\pi]$ as on $E_1$. Since $\delta$ is coprime to $\gamma$, with $I_E=E[\delta]$,
$$
 E(\mathbf F_Q)=I_E\oplus E[\gamma],\qquad
             2E(\mathbf F_Q)=I_E\oplus E[\tau].                            \tag{1}
$$
Here $[2]$ is bijective on $I_E$ and sends $E[\gamma]$ onto $E[\tau]$. The original $P,T$ are in $2E(\mathbf F_Q)$ by the explicit halves of R355 over $K(\sqrt2)$, $K=\mathbf Q(i)$. Consequently $p_0=[\tau]P,\ t_0=[\tau]T$ belong to $I_E$. Both points can be made nonzero with $t_0=9p_0$ on a positive-density subset, retaining $Q\not\equiv1\bmod p$ for every member of any given finite set of odd primes.

Here is a certificate for the nonempty Frobenius condition:
$$
 \begin{gathered}
 Q_0=24534089,\quad \bar\pi=-4867-920i,\quad \gamma=-364-216i,\quad
 i_0=16080490,\quad \#E(\mathbf F_{Q_0})=24543824,\\
        p_0=(21393481,13148725),\qquad
        t_0=(7862498,22904942)=9p_0,\qquad [\delta]p_0=O .
 \end{gathered}                                                            \tag{2}
$$
The coordinates in (2) are on the given $E_{137}$, using $[i](x,y)=(-x,i_0y)$ and the actual R113 sign of $T$. The attached elementary checker verifies primality, the Gaussian congruences, and the two elliptic multiplications from the given points.

For the transfer in $Q$, adjoin over $K$ the Gaussian ray field imposing the displayed congruences of the primary generator, $\sqrt2,\sqrt{137}$, $E[\delta^2]$, and the $\delta$-division fibres of each fixed point $P,T$. This finite Galois extension is unramified away from $2,137$: at every other finite place $E$ has good reduction, every point extends by properness, and the division map is étale over the integral model. For lifts $[\delta]\widetilde P=P$, $[\delta]\widetilde T=T$ we have
$$
 (\mathrm{Fr}-1)\widetilde P=2p_0,\qquad
               (\mathrm{Fr}-1)\widetilde T=2t_0
$$
on reduction, since $\bar\pi-1=\delta\gamma$. Frobenius fixes $I_E$, so these translations do not depend on the lifts. A Frobenius in the same class as (2) therefore gives the stated pair, up to simultaneous identification of the prime-to-$Q$ old torsion. One can choose the primes in the fixed field to give the same Frobenius element, fixing a pair of characteristic-zero old lifts $p_*,t_*=9p_*$. Degree-one primes of $K$ suffice. For a finite set of odd primes excluding $137$, the compositum of their rational prime-conductor cyclotomic fields is disjoint from this fixed extension over $K$: for each such prime its inertia group generates its own entire cyclotomic factor and has trivial image in the fixed extension. Prescribing a nonidentity residue in each factor gives the density claim by Chebotarev. At $137$ the required residue is already $129\ne1$.

## The old divisor, its scalar and the original source

Let $g_*=g_{-p_*,t_*}$ on $E$, in the same monic convention, with both old lifts chosen as above. Its divisor is supported on $I_E$. The four indicated points are distinct since $t_*=9p_*\ne O$. On the good reductions just obtained one has
$$
 \operatorname{Nm}_{[\tau]}h=\lambda_Q\,g_*,
 \qquad
 \lambda_Q=\lambda\,\tau
                 \prod_{w\in E[\tau]\setminus\{O\}}h(w),\qquad
 C_Q=\lambda_Q^{137} c_*,
 \quad c_*=\operatorname{Nm}_{[\delta]}g_*\in\overline{\mathbf Q}^{\,\times}.
                                                                            \tag{3}
$$
The final fixed constant is reduced at the chosen old place. Indeed, pushing forward $\operatorname{div} h$ under $[\tau]$ gives $\operatorname{div}g_*$. In the fibre above $O$ only $O$ is a zero or pole of $h$, specifically its simple pole with leading coefficient $\lambda$. The target parameter pulls back with tangent $\tau$, yielding the exact coefficient $\lambda_Q$ rather than just its divisor. Taking the further norm by $[\delta]$ gives (3) from (1), since the two composed kernels form exactly $2E(\mathbf F_Q)$, and $\operatorname{Nm}_{[\delta]}g_*$ has zero divisor already on the fixed characteristic-zero curve.

Use the twist isomorphism $\iota:E\to E_1$ over $K(\sqrt{137})$, and for this paragraph transport $g_*$ to $E_1$ by $\iota^{-1}$. Write $I=E_1[\delta]$ and $R=C(X)/B(X)$ as in R136. The divisor vector of the transported $g_*$ in the cyclic group ring of $I$ is
$$
 d=([-p_*]-[O])([O]-[t_*])
$$
where the abscissas and labels now refer to their images under $\iota$. Put $r_v=\operatorname{res}_{T_0+v}R\,\omega_1$ (zero at $v=O$); then $\sum_v r_v=0$. On the augmentation subspace of the order-$137$ cyclic group, each of $1-[-p_*],1-[t_*]$ is invertible with denominator at most $137$: if $S$ is either primitive translation, $(1-S)\sum_{j=0}^{136}jS^j=(1+S+\cdots+S^{136})-137$. Hence there are fixed coefficients $b_v$ over the old field, with denominators dividing $137^2$ times those of the residues, whose convolution with $d$ is the vector $r$. Translation and the invariant differential then give
$$
 R(Z)=c_1+\sum_{v\in I} b_v\,D\log g_*(Z-T_0-v).
                                                                            \tag{4}
$$
Both sides have the same simple poles with the same residues against $\omega_1$; the difference is constant. This equation holds on the fixed characteristic-zero curve. Applying the original complete $\Theta_\chi$ kills $c_1$. On the indicated special fibres each $D\log g_*$ in the result can literally be replaced by $D\log((\operatorname{Nm}_{[\tau]}h)\circ\iota^{-1})$ by (3). Thus (4) specializes inside the general old-exchange trace of the R136 supplement, equivalently the characteristic-zero input (2) of R138, with its original weights $w_b(t)$. This is before R138's additional distribution by $[\alpha]$: on the present ray $\alpha=\bar\pi-1$ kills $I$, whereas that later distribution used a different ray where $\alpha$ acts as the identity on $I$. That additional distribution is not used here. Logarithmic differentiation removes $\lambda_Q$ in this substitution, while the marked product in (3) retains its full power.

There is also an exact way to read $\lambda_Q$ from the complete table of signed arithmetic unary evaluations, preserving this distinction. On $A=E_1[\pi]$ let $p_t=P_{137,\rm ar}(t)$ and let $A_{137}(X)$ denote the fixed degree-$34$ numerator. Then $p_t=U_{\rm ar}(t)^{137}A_{137}(X(t))$. On every nonzero orbit with $A_{137}(X(t))A_{137}(X(\tau t))\ne0$,
$$
 B_\tau(X(t))^{137}
   =\frac{p_{\tau t}}{A_{137}(X(\tau t))}
                         \left(\frac{A_{137}(X(t))}{p_t}\right)^{\mathrm N\tau}.
                                                                            \tag{5}
$$
Here $B_\tau(X)=U(\tau z)/U(z)^{\mathrm N\tau}$ is a polynomial of degree $\mathrm N\tau/4$, since $\tau\in2\mathbf Z[i]$ kills $T_0$ and the quotient is $[i]$-invariant with its sole pole at $T_0$. Its constant coefficient is one. The original $U_{\rm ar}$ is a unit everywhere on this odd kernel at the chosen place. There are $(Q-1)/4$ distinct nonzero $X(t)$, and multiplication by $\tau$ permutes these orbits. At most $68$ are excluded by the fixed zeros. The polynomial in (5) has degree $137\,\mathrm N\tau/4=N/16$. For all sufficiently large $Q$ the admissible samples exceed this degree by the Hasse bound. Thus interpolation from the signed $p_t$ values determines this polynomial and its normalized root $B_\tau$, also after reduction at $\bar\pi$. In the special fibre the geometric zero divisor $D_\tau$ of $B_\tau(X(z))$ is the étale fibre $[\tau]^{-1}T_0$. For any $z_*\in D_\tau$, its translate $D_\tau-z_*$ is exactly $E_1[\tau]$, independently of the choice. Transporting this set back to $E$ in the original twist gives the full product in (3), with the fixed $h$ and the displayed leading scalar.

The interpolation uses the full signed table, whereas R132's principal first moment retains only its specified logarithmically weighted linear combination. Equations (3)–(5) establish the common marked divisor and precisely locate the remaining scalar; they do not identify that single linear combination with the resulting multiplicative moment.

## Sources, certificate and review

The fixed function h and its complete translated product are the registered private R356 (research `b49bb4fe603178ee13f779e21ba9c84d86153651`, proof `f27a0b704102795df2ad2630676fe7a2908304b8`), retaining the original marked half of private R355. The source exchange is the [R136 old projection](R136-supplement-the-original-trace-on-fixed-old-legendre-orbits.md) and [R138's characteristic-zero interpolation](R138-the-original-angular-trace-and-the-frobenius-minus-one-division-function.md). The [standalone witness](../scripts/r142-marked-old-progression.mjs) uses only exact BigInt arithmetic. The root read and ran it, including direct trial primality, the Gaussian congruences, the given rational points, and the marked 137-division relation. The global reviewer separately read the entire proof and ran the witness. The example proves nonemptiness of the fixed Frobenius condition; the progression and avoidance of any finite S follow by the stated ramification and Chebotarev argument. Recovery from the complete signed unary table is not recovery from its one specified first moment.
