# The physical reference realizes the original signed derivative in twenty-seven rational cubic-twist rows

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$, $\delta^2=-3$, and work in the original line $L=\mathcal O_{E_1}(90[O])$ with differential $dx/(2y)$. Use the spherical first section $C=s_{225}$ up to its fixed normalization. Write $B=(x\sigma^2)^{45}$ for the original unit frame and
$$
               R_0=a_{5625}/a_{5625}(0)
$$
for the normalized physical reference in this same degree. Its origin value one and its actual old toric vectors at $2,3,5$ are given in [the scalar-five source](2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). At a sufficiently large inert prime set $r=p+1$ and let $D$ denote angular coordinates of tame sums in a common invariant frame, as in [the corrected quaternionic comparison](2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md). The two quotients
$$
            F=D_C/D_B,\qquad F_0=D_C/D_{R_0}
$$
satisfy $F_0'(0)=F'(0)$ because $D_C(0)=0$ and $D_B(0)=D_{R_0}(0)=r$.

For $\mathbf i=(i,j,k)\in\{0,1,2\}^3$ define $m_{\mathbf i}=2^i3^j5^k$ and
$$
                   f_{\mathbf i}=f_{E_{225m_{\mathbf i}^2}} .
$$
Sixth powers in the coefficient can be removed by rational isomorphism. We prove that the original derivative is, up to its stated scalar, the sum of twenty-seven coefficients $\beta_{\mathbf i,p}\in\mathbf Q_p$ of this explicit fixed list of CM newforms. More precisely the entire new limit has Fourier expansion
$$
 (\mathcal V_p^{\,0})_c
    =\sum_{\substack{n\ge1\\ (n,30)=1\\n\equiv c^2\bmod180}}
       \left(\sum_{\mathbf i}\beta_{\mathbf i,p}\,a_n(f_{\mathbf i})\right)q^n,
 \qquad
 \sum_{\mathbf i}\beta_{\mathbf i,p}
         =-\frac{24D_0(p+1)}{p\delta}F'(0).                          \tag{1}
$$
Here $D_0>0$ clears the fixed old weights for $(C,R_0)$, and $c$ runs over units modulo $180$. The twenty-seven coefficients are unique. In each finite centered even row, prior to its signed scalar normalization, the same expansion holds with rational coefficients. These assertions use the definite endomorphism $\sigma_p U_p^2$ on the old module of level $3\cdot180^2$.

## The partial signs act trivially on the physical pair

Let $Z$ be the eight-element group of rational unit residues modulo $180$ that are independently $+1$ or $-1$ modulo $4,9,5$. For $z\in Z$, the scalar $zI$ belongs to the finite special unitary image $S_0$. Indeed the specified local central matrices are images of the local quaternion norm-one group and may be approximated simultaneously by rational norm-one matrices via the Cayley parametrization; old congruence is open.

The old representation on the two-slot section space is a genuine action $\rho$ with its trace fixed in [the level-$180$ normalization, (1)–(5)](2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md). On the one-slot finite Heisenberg representation choose a unitary intertwiner $J_z$ implementing the partial inversions, normalized by $J_z^2=1$. This exists by uniqueness of the representation with its marked central character. Equivalently use the local inversions on the primary factors of the theta group, acting identically on the other factors. The action on lifted translations is determined modulo $180=2\deg L$; the dyadic signs are included in that statement. On the tensor product $\rho(zI)=a J_z\otimes J_z$ for some $a=\pm1$, since both intertwiners square to one.

We check the scalar. Take $k=\operatorname{diag}(e,\bar e)$ with $e=-\omega$ if $z=1\bmod3$, and $e=\omega$ otherwise. The residue $2-z(e+\bar e)$ is a unit at $2,3,5$, congruent to one at three. The integral rotation $k$ has operator $U_e\otimes U_e^{-1}$, where $U_e$ is the rigidified unitary rotation of a single slot. Formula (5) of the level-$180$ normalization thus gives
$$
       1=\operatorname{tr}(\rho(k)\rho(zI))
         =a\left|\operatorname{tr}(U_eJ_z)\right|^2 .
$$
Here $J_z$ is self-adjoint and the equality of the two single-slot traces under conjugation uses cyclicity. It follows that $a=1$.

Both $C$ and $R_0$ are eigenvectors of the single-slot partial inversions: those inversions come from the norm-one tori in their true old local tests. Whatever common splitting is used for a single slot, the quotient of their eigencharacters at each old place is a cubic character, since the rational parameters $15$ and $75$ differ by $5$. Its value at either local sign is one. Hence the two eigenvalues of $J_z$ agree. As they are signs, their product is one. We get
$$
                  \rho(zI)(C\otimes R_0-R_0\otimes C)
                               =C\otimes R_0-R_0\otimes C.           \tag{2}
$$
The normalized $R_0$ is defined over $\mathbf Q$ by the descent in the corrected comparison. In particular the old weight obtained by evaluating this alternating tensor, followed by multiplication by $D_0/\delta$, is integral for a fixed $D_0$.

## The norm-one group and the cubic twists

Repeat the proof of [the complete weight-two CM descent](2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md) with this alternating tensor. Its inert spherical identity holds on the whole evaluation functional, its Hecke factorization works for any test, and complex conjugation and the independent sixth-root rotations preserve the marked weights in the same way as before. The complete graph moment identity uses $D_C/D_{R_0}$. It therefore reads the same first derivative, with $D_0$ in the normalization. Write
$$
 U=(\mathcal O/180)^\times,\quad \mathcal N=\ker(N:U\to(\mathbf Z/180)^\times),
 \quad H=\mathcal N/\mu_6,\quad \chi_K=\chi_{-3}.
$$
The descent gives a unique function $\mathcal L_p$ supported on $\mathcal N$, with $\mathcal L_p(ea)=e^{-1}\mathcal L_p(a)$ for $e\in\mu_6$. For the present pair (2) implies $w_{zc}=w_c$, since $(Q/(zc))^{-1}$ and $(Q/c)^{-1}$ differ by the central $zI$ and have the same support. Thus the entire old vectors agree at $zc$ and $c$, including their finite-row analogues after the $\sigma_p^h$ relabeling. The binary expansion (9) in the descent then gives
$$
             \mathcal L_p(za)=\chi_K(z)\mathcal L_p(a)
              \quad(z\in Z,\ a\in\mathcal N).                        \tag{3}
$$
For example at $c=1$, the two coefficient sequences at $1,z$ coincide; uniqueness of the supported binary-coordinate expansion gives (3). This step uses the changed reference; the conclusion proved for the original frame itself is the equality of the marked scalar in (1).

The local norm kernels at the inert primes $2,5$ modulo $4,5$ are both cyclic of order six. At $2$ the six roots of unity give all six residues, as at five. At $3$ the kernel modulo $9$ has order eighteen and is the direct product of the six roots of unity with the order-three subgroup generated by $1+3\delta$. Its norm is $1\bmod9$, and $1+3\delta$ is trivial modulo $3$ whereas neither nontrivial cubic root of unity is. Consequently
$$
               H\simeq C_6^2\times C_3,\qquad H[2]=Z/\{\pm1\}.
$$
The norm image has order $24$; only the local norm at three has index two in the corresponding rational unit group. Let $\eta_{225}$ denote the finite unit character in $\psi_{225}((\alpha))=\alpha\eta_{225}(\alpha)$. Its value on rational units is $\chi_K$, since $f_{225}$ has trivial nebentype. Thus (3) says precisely that $\mathcal L_p/\eta_{225}$ is a function on $H/H[2]\simeq C_3^3$.

For each $m_{\mathbf i}$ let $\xi_{\mathbf i}$ be the relative finite character for $E_{225m_{\mathbf i}^2}$ versus $E_{225}$. This is the cubic Kummer character of $m_{\mathbf i}$ or its inverse, consistently throughout. Each conductor divides $180\mathcal O$. At $2$ and $5$ these prime-to-residual-characteristic cubic characters are tame, and they are unramified at every other place away from $3$. At three, local class field theory and the logarithm show that every element of $1+\delta^4\mathcal O_3$ is a cube in $K_3$: the logarithm and exponential are mutually inverse on $1+\delta^2\mathcal O_3$ and $\delta^2\mathcal O_3$, and $3\delta^2\mathcal O_3=\delta^4\mathcal O_3$. This gives the asserted conductor. All these characters are trivial on global units in the finite idelic unit product, have $\xi^c=\xi^{-1}$ and take values in $\mu_3$. They restrict to characters of $H/H[2]$.

The restrictions are distinct. A relative character $\xi$ trivial on $\mathcal N$ satisfies $\xi(u)^2=\xi(u/\bar u)=1$ on all finite residue units. It is consequently unramified everywhere, hence trivial by $h_K=1$. The corresponding Kummer parameter must be a cube in $K$. At primes above $2,3,5$, its valuations are the exponent at two, twice the exponent at three and the exponent at five, respectively. Thus all three exponents are zero modulo three. Counting gives exactly all twenty-seven characters of $H/H[2]$.

## Recovery on the full congruence classes

Write $\eta_{\mathbf i}=\eta_{225}\xi_{\mathbf i}$. The finite Fourier expansion just proved is
$$
          \mathcal L_p(a)=\sum_{\mathbf i}\beta_{\mathbf i,p}
                                      \eta_{\mathbf i}(a)
             \quad (a\in\mathcal N).
$$
On rational unit residues every $\eta_{\mathbf i}(c)=\chi_K(c)$, by the trivial nebentype. In the binary theta formula
$$
        (\mathcal V_p^{\,0})_c(q)
       =\frac{\chi_K(c)}6\sum_{(\alpha,30)=1}
            \alpha\mathcal L_p(\alpha/c)q^{N\alpha}
$$
the support condition is exactly $N\alpha=c^2\bmod180$. On that support the factors at $c$ cancel. Summing the six generators of each ideal gives precisely the Fourier coefficients of the primitive CM forms on the prime-to-$30$ indices. This proves (1). For $c=1$, the congruence filter can equivalently be written as the average of the twenty-four norm-image Dirichlet characters; extensions differing by $\chi_K$ give the same CM twist.

For the centered finite rows their integral Fourier coefficients determine $\mathcal L_{p,h}(a)\in K$ from two split prime-norm indices in each old residue, as in the descent. Since the coefficients are rational, conjugating the binary expansion and replacing $\alpha$ by $\bar\alpha$ gives $\overline{\mathcal L_{p,h}(\bar a)}=\mathcal L_{p,h}(a)$ by uniqueness. Every rational-curve character has $\overline{\eta_{\mathbf i}(\bar a)}=\eta_{\mathbf i}(a)$. Therefore all its finite-row Fourier scalars belong to $\mathbf Q$. Taking the signed coefficientwise limit over $h$ proves $\beta_{\mathbf i,p}\in\mathbf Q_p$. Finally the coefficient of $q^1$ is the sum in (1) because every normalized newform has $a_1=1$. Formula (10) of the weight-two descent with the new physical pair yields its stated scalar.

Here $E_{225}$ and the reference $E_{5625}$ occur among the same twenty-seven explicit curves; the latter is obtained with $m=5$. The numbers $\beta_{\mathbf i,p}$ are the coefficients of the primitive centered logarithmic projection in this basis. Identifying an individual coefficient with a regulator or obtaining nonvanishing of their required sum for infinitely many $p$ requires a further arithmetic input.
