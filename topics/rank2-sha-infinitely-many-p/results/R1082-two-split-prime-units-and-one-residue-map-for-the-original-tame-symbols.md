# Two split-prime units and one auxiliary residue map for the original tame symbols

**已证明。** 对两角色 $K_2$ 符号的每个实际水平剩余值取到 $D=\mathbf Q(\sqrt{-959})$ 的范数与其共轭之比，所得数只在 $2,p$ 两处上方可能有非零估值。原研究素数子射线上该群有两个显式生成元。一个辅助素数的真实离散对数可在全部标记上同时读取这两个估值中的 $p$ 坐标，并保留原检验点和本原分母。这给出数与点的双重有限读数。其数坐标的非零没有给出雅可比点坐标的非零。

Use the notation, orientations, subray and full horizontal tame boundary of [the two-character symbol](R1082-two-character-tame-symbol-for-the-original-minus959-divisor.md). Thus $\Theta=\sum_{a,b}\chi(a)\psi(b)\{j_0-j_a,j_f-j_b\}$, $\chi\psi=\gamma=\chi_{137}\circ N$, $P=[\mathfrak p]=[\mathfrak l]$ with $\mathfrak l\mid2$ of order nine, and $L=[\mathfrak l]^5$. The comparison scalar is
$$
   u_p=(\psi(L)-\psi(L)^{-1})\!
       \left[-\frac32(y^3-y^{-3})
            +\frac{(y^2+y^{-2})(y^{-1}-y)}{2(p-1)}\right],
                   \qquad y=\psi(P);
$$
it is a $p$-unit. All norm, conjugation and valuation maps on a tame number act on its multiplicative factor and are extended linearly on the fixed formal character coefficients.

### The actual global unit group

At a noncuspidal supported geometric point $x$ at least one of its end curves has maximal $D$ multiplication. At the other end let $2^i p^l$ be the conductor, allowing $i=l=0$. If both ends are maximal these indices are zero. The cyclic isogeny, including all markings, is defined over the ring class field of conductor $2^i p^l$ over $D$. To see the local stabilizer, start from the maximal lattice. At a prime $s=2,p$, a unit in $\mathcal O_{D,s}^\times$ preserves the cyclic subgroup exactly when it preserves its endpoint superlattice as well. Its group is the unit group of the intersection of their multiplier orders, namely the endpoint order at $s$ since the first is maximal. At primes away from $2p$ there is no additional subgroup marking. The usual main theorem of CM applied to these marked lattices therefore gives the indicated ring class field; reversing from a maximal terminal endpoint is the rational full Atkin–Lehner involution. In particular we can use the single field
$$
       B_l=H_{D,32p^{\max(1,l)}},\qquad
       d_l=[B_l:D]=16h_D(p-1)p^{\max(1,l)-1}.
$$
The degree is the ring class number formula, using that $2,p$ split and the global units of $D$ are $\{\pm1\}$. The same auxiliary field is used for *all* $l=0,1$ points. The tame values at a common simple zero are ratios of leading coefficients over the field of that marked point, so the same field accommodates them.

For an individual nonzero algebraic tame value $t_x$ of one summand of $\Theta$ put
$$
        R_x(t_x)=
           N_{B_l/D}(t_x)\big/\overline{N_{B_l/D}(t_x)}.
$$
For the full symbol interpret $R_x(\partial_x\Theta)$ in $D^\times\otimes\mathbf Z[\chi,\psi]$. Each individual $R_x(t_x)$ has norm one and is supported only at the primes above $2,p$. Indeed at a nonsplit prime of $D$ its valuation vanishes identically by conjugation. At a split prime $r\nmid2p$, reduction of each end is ordinary and preserves the prime-to-$r$ conductor. A nonmaximal $2$ or $p$ conductor therefore prevents equality of its reduction with any maximal $j_a$. Distinct maximal $D$ values cannot meet at such a split prime either: both are canonical lifts of their ordinary reductions, and an isomorphism of the reductions would identify the canonical lifts. At an actual common zero the two $j$ coordinates are integral parameters up to units in the ordinary disc and the isogeny of degree $32p^3$ is a unit on both Serre–Tate directions at $r$. Here the ordinary reductions cannot be the elliptic branch values in characteristic $r\ge5$: that would give ordinary endomorphism algebra $\mathbf Q(i)$ or $\mathbf Q(\sqrt{-3})$, distinct from $D$. In the possible small split characteristic $3$ the elliptic branch value is supersingular, likewise excluded. Thus the derivative ratio has $r$-adic valuation zero. Other nonvanishing $j$ differences at a common end are units by the same canonical-lift argument. The double cusp terms already cancel in the weighted symbol, before any norm.

Take $w_2=(33+\sqrt{-959})/(33-\sqrt{-959})$ or its inverse so that $v_{\mathfrak l}(w_2)=9$. Let $(\lambda_p)=\mathfrak p/\mathfrak l$ and $w_p=\lambda_p/\bar\lambda_p$; this exists by the actual equality of ideal classes. For any norm-one $2,p$-unit $R$ of $D$ there is an exact expression
$$
     R=\pm w_p^a w_2^{(a+b)/9},\qquad
              a=v_{\mathfrak p}(R),\quad b=v_{\mathfrak l}(R).
                                                        \tag{1}
$$
In fact the class of its ideal is $[\mathfrak l]^{2(a+b)}$. Since this class is trivial and $[\mathfrak l]$ has order nine, $a+b$ is divisible by nine. Removing the two prescribed elements leaves a global unit of $D$. Formula (1) retains all $2$-valuation contributions, including points whose $32$ flag is not horizontal. No archimedean logarithm or unknown fundamental unit occurs.

### One residue map on the full set of scalars

Use the auxiliary ray of [the two real quadratic Hecke values](R1082-two-real-quadratic-primary-hecke-kernel-values.md), with $\eta(q)=\chi_5(q)=-1$, $\chi_{137}(q)=\chi_{-11}(q)=+1$. Thus $q$ is inert also in $D$ and $q=-1\bmod p$. In addition one can take a nonzero discrete logarithm $\ell_q:\mathbf F_{q^2}^{\times}\to\mathbf F_p$ with
$$
                    \ell_q(w_2)=0,\qquad\ell_q(w_p)=1.       \tag{2}
$$
The two classes over $D$ are independent modulo $p$ by their valuations $9,1$ at the two split locations. Their independence persists over $D(\mu_p)$, a prime-to-$p$ extension. Over it the Kummer translations are two copies of $\mu_p\chi_D$ as a quotient representation for the full rational action on these norm-one inputs. On the reference sign and torsion field one can take an element of inertia at $137$ acting trivially on $J$-torsion, on $\mu_p,\mu_{32}$ and on all other independent signs except $\chi_{137}$. It acts negatively on these two translations. In the previously used affine point translations from the $-7$ and $-55$ signs (and on the extra torsion kernels) it acts trivially by conjugation. Here the old Kummer fields retain the complete signed $D_*,D_-$ of character $\eta$, the $\chi_{-20}$ tester and the $\chi_5$ old point, with their specified projected variants. Individual division points of the marked $-959$ parents are not among the frozen translations. Their undivided reductions being defined over $\mathbf F_{q^2}$ follows from the ring class action below, without freezing any additional Kummer fields. The two new translations are therefore independent of the required old affine and high torsion data over the common base. The same argument separates any retained fixed real $\mathbf Q(\sqrt{35})$ norm-one conditions. On the two new translations the prescribed Frobenius has action $q\chi_D(q)=+1\bmod p$. Starting with an involution above the old finite involutive base on these new fields, its square can consequently be given an arbitrary new translation by varying the lift, since $2$ is invertible. This proves (2) by Chebotarev and the finite-field Kummer description, with a common scaling of $\ell_q$. The reductions of all marked points over $B_l$ individually lie in $\mathbf F_{q^2}$: an inert rational prime has principal prime ideal $(q)$ in every indicated order prime to $q$. Alternatively every lift of the nontrivial quadratic automorphism in a ring class group over $\mathbf Q$ has square one. For fixed $p$ one may avoid the finite prime divisors of the individual pre-norm tame numbers as well.

It follows that at the same $q$, $\ell_q(R)=v_{\mathfrak p}(R)\bmod p$ for every number in (1). Define the actual finite weighted divisor
$$
       \mathcal V_q=\sum_x
                  \ell_q\big(R_x(\partial_x\Theta)\bmod q\big)[x]
                \quad\bmod p .
$$
This notation for the full value includes all original class weights. It first takes the indicated individual norms in characteristic zero and then reduces. The geometric point label is retained outside this norm.

For an individual number the $p$ coordinate of its norm quotient is
$$
  v_{\mathfrak p}(R_x(t_x))
    =d_l\big(\operatorname{avg}_{w\mid\mathfrak p} v_p(t_x)
             -\operatorname{avg}_{w\mid\bar{\mathfrak p}} v_p(t_x)\big).
$$
The absolute valuations have $v_p(p)=1$; the average is over the local embeddings with their ordinary local degrees. Within one side of $D$ the valuations appearing in the complete $S_{\mathbf Z}$-sum have the same description as in the preceding proof: the two connected/étale directions of a fixed marked CM lattice depend only on the chosen prime of $D$, and the canonical endpoint after a descent is fixed by those directions and its connected length. Changing a lift of that place within a ring class field changes neither length nor the canonical ideal-class label. Equivalently one may apply the previous proof at each such place and then take the stated averages. Switching the side of $D$ replaces $P,y$ by $P^{-1},y^{-1}$ and exchanges the two $p$ directions; after positive reversal the bracket is $A_{y^{-1}}=-A_y$. The tame class $L$ and the geometric action $1-c$ on labels stay as specified.

For the deep strata $l=2,3$, $d_l/\varphi(p^l)$ is an integer constant on each whole last or first fiber and $S_{\mathbf Z}$ kills that fiber exactly. One must not first reduce $d_l$ modulo $p$ and divide by $\varphi(p^l)$. For $l=0,1$ we have the single identical $p$-unit $d_0=16h_D(p-1)$. For any nonhorizontal $2$ path the $p$ coordinate is zero by the prime-to-$p$ conductor test, independently of its possible nonzero $2$ coordinate. Thus the true complete identity over $\mathbf F_p$ is
$$
        (1-c)e_+S_{\mathbf Z}\mathcal V_q
                   =2d_0 u_p\, S_{\mathbf Z}e_+D_* .          \tag{3}
$$
The two comes from subtracting valuations at the conjugate $D$-place. This argument treats every noncuspidal horizontal tame value, using the full ring class norm at its actual conductor bound.

In particular with the original finite Kummer tester $T_5=\kappa_p(e e_+\beta_*D_5)(\mathrm{Fr}_q^2)$ we obtain
$$
 [T_5,(1-c)e_+S_{\mathbf Z}\mathcal V_q]_{\mathbf F_{q^2}}
       = \Lambda^{\,2d_0 u_p},\qquad
  \Lambda=[S T_5,D_*]_{\mathbf F_{q^2}}
          =\Lambda_0^{\,4H'(0)} .
$$
This uses the same actual complementary Weil-pairing inputs and the primitive $\Lambda_0$ of the original two-packet result. It pairs the adjusted divisor with $T_5$, not with $S T_5$ a second time. Degree-zero readings can equivalently take $[x]-[\infty]$ on every individual label before the indicated correspondence.

The left side first norms the **number** and subsequently evaluates the retained **point**. A Somekawa or étale corestriction transports the two factors simultaneously, so their identification requires an additional comparison. At this good place units and good-reduction point Kummers are both unramified, whose ordinary local cohomological cup is zero. No assertion that the displayed double residue is that cup, or that (2) alone forces the unknown $\Lambda$ to be nontrivial, is needed for (3).
