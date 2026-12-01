# The complete two-coordinate Eisenstein–Kronecker test at the split ring prime

**已证明。** 对固定曲线 $E_{137}$ 的原分裂射线，在任意预定模数 $p^b$ 上，原坏条件迫使一个显式的标量 Eisenstein–Kronecker 类满足整同余。辅助素数两边的有限范数、全部属标记及研究素数的两个局部坐标均保留。研究素数处所需的函数是 $1/(t\sigma(s))$。它可直接由有界测度的多项式矩积分，也可从有限层零阶几何类取部分 Fourier 和。后一种计算的各项含真实分母。本文给出第一层的精确乘法特征投影，尚未证明该投影在某个辅助素数处非零。

Use the original $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$, $H=KI$ and $\Sigma$ from [the full quartic boundary comparison](R1082-the-second-angular-coefficient-of-a-single-quartic-katz-measure-on-the-original-split-ray.md). The study prime $p>137$ splits in $K$, is $7$ modulo $8$, and has $\chi_{137}(p)=-1$. The auxiliary prime $q$ splits in $K$, is inert in $I$ and has $\chi_{137}(q)=-1$. Set $p^a\Vert q-1$ and retain the prescribed two study-prime Artin digits, the order-$p^a$ quotient $C$ and every prime-to-$p$ ray fiber. Use the same character convention as in the quartic comparison. All different, polarization and additive-character choices at $p$ are units. Write $r=137$, $\epsilon_0=\chi_{685}\circ N_{K/\mathbf Q}$ and $\gamma=\chi_{137}\circ N_{K/\mathbf Q}$. $\psi$ is the primary Gaussian character of the weight-two form of $X_0(32)$. At the boundary the full integrand on ideals of $H$ is
$$
 \lambda_\epsilon=(\overline\psi\circ N_{H/I})^{-1}
                         (\epsilon^{-1}\circ N_{H/K}).
$$
Here $\psi\overline\psi=\mathbf N_I$ and $\mathbf N_K\circ N_{H/K}=\mathbf N_I\circ N_{H/I}$. Denote by $A_q$, $B_0\ne0$ and $U_q$ the original one-flag elliptic log array, fixed conductor-$685$ depleted log square, and integral unit of the quartic comparison.

## An independent regularized quartic measure

In the construction of Kings and Sprang choose the same type $\Sigma$, the CM variety with homology $\mathcal O_H$, and fixed dual and direct frames at $p$. Use their regularized measure $\mu_{\mathfrak f,(3)}$ in step 1 of Theorem 5.27. Its smoothing is $f_{[3]}=81\,1_0-1_{A[3]}$. Here $\mathfrak f$ is the actual prime-to-$p$ modulus in each of the three packets $r,rq,5r$, with the original primary Gaussian conductor retained at $2$. The superscript $[3]$ denotes the ideal $(3)$ of $H$. At positive classical weights of the quartic comparison, and at their boundary, $\lambda((3))=1/9$ for every packet and every angle. Indeed $N_{H/I}(3)=(9)$, the primary Gaussian value there is $9$, $N_{H/K}(3)=(9)$, and the finite anticyclotomic characters as well as the anticyclotomic weight powers are trivial on the rational generator $9$. Thus the smoothing multiplier $N_H(3)-\lambda((3)^{-1})$ is always $81-9=72$.

Let $S_q\in\mathcal O[C]$ be the twist by the boundary $\lambda_\gamma$ and pushforward by the original angular character of this regularized measure. Put $S_0=\int\lambda_{\epsilon_0}\,d\mu_{\mathfrak f_0,(3)}$. The three moduli use identical ordinary CM, de Rham and complex period data. Then
$$
                         B_0 S_q=S_0 U_q A_q^2.                 \tag{1}
$$
In particular the old bad hypothesis implies $B_0 S_q=0$ in $(\mathcal O/p^a)[X]/X^3$, $X=Z-1$. The signed-to-one-flag comparison in the original proof applies to the same $A_q$.

Indeed, at any of the positive classical weights the two exponents in $\alpha-1$ of Kings–Sprang are $j,j+1$ and the exponents in $\beta$ give the same original infinity type. Theorem 5.27 allows these unequal entries. Its factorial is $\Gamma(j+1)\Gamma(j+2)$. At either conductor and every angular character the study character is unramified, and Definition 5.26 has $\mathrm{Local}(\lambda,\Sigma)=1$ with the unit different and normalized partial transform. In dimension two there is one pair of study primes of residue degree two. Both Euler factors are those of the original quartic packet. All global period powers and the smoothing factor cancel on cross multiplication for the two tests at this one weight. The unaveraged conductor quotient is the one computed using Cai–Shu–Tian, Proposition 3.12, in the corrected comparison. It gives $5/q$ times the marked finite phase at the boundary, including the six descending lines at the fixed inert prime $5$. Passing to the boundary gives the primitive comparisons for all nontrivial characters. Comparing $r$ with $5r$ the same way gives $S_r=0$, since the one-flag genus base has zero logarithm. The augmentation at $rq$ is $(1+q^{-1})^2S_r=0$ by the two genuine imprimitive Euler factors. As in the full comparison, $X$ kills the difference of the two sides of (1), and taking the augmentation kills the remaining multiple of $N_C$. This proves (1) without an identification of the two systems of periods between the two authors or a division by $S_0$. Boundedness of $S_0$ suffices for the necessary condition.

The full ordinary measure, its smoothing, gamma factors, local transform and coset charts are in [Kings–Sprang, Annals of Mathematics 202 (2025), Theorem 5.27, step 1, Definitions 5.24, 5.26 and (5.7.1)–(5.7.3)](https://arxiv.org/pdf/1912.03657). The unregularized target uses the actual ordinary type in [Hara–Ochiai, Theorem 2.19](https://doi.org/10.1215/21562261-2017-0018).

## All the tame points on one square

Since the discriminants $-7$ and $-4$ are coprime, $\mathcal O_H=\mathcal O_K[i]$. Thus the basic abelian variety is the Serre tensor $\mathcal O_H\otimes_{\mathcal O_K}E_K$ for the CM elliptic curve with lattice $\mathcal O_K$ and its chosen differential. In the basis $(1,i)$ it is $E_K^2$. The class number of $H$ is one: its discriminant is $784$, its degree-four Minkowski bound is $(4!/4^4)(4/\pi)^2\cdot28<4.26$, and each ideal of norm at most four is principal. At $3$ the residue degree is two. The two primes above $2$ have norm two. The element $((1+\sqrt{-7})/2)+i$ has relative norm to $I$ equal to $1+i$ (its conjugate product is $2+i-1=1+i$), of absolute norm two. The automorphism that fixes $I$ and acts nontrivially on $K$ sends this element to a generator of the other prime above $2$. This proves the class-number assertion and gives the required principal ideal charts.

Write the tame ray classes as $(\mathcal O_H/\mathfrak f)^\times/\mathrm{im}(\mathcal O_H^\times)$. For each choose an integral representative $y$ of the residue class with $y=1\bmod p^b\mathcal O_H$ and $y$ prime to $3$, using the Chinese remainder theorem. Then $\mathfrak a_y=(y)$ represents the class in the direct Artin convention; use its inverse in all coordinates if using the inverse convention. The Kings–Sprang chart is
$$
 A_y=\mathfrak f(y)^{-1}\otimes_{\mathcal O_H}A,\qquad
                 x_y=1\bmod\mathfrak f(y)^{-1}.
$$
Multiplication by $y$ identifies this pair with $(A_{\mathfrak f},y\bmod\mathfrak f)$, $A_{\mathfrak f}=\mathfrak f\otimes_{\mathcal O_H}A$. At the study prime it acts as the identity on the mod-$p^b$ label and on the two frames modulo that precision. One can keep the original charts in all exact characteristic-zero formulas. In the moving family $A_{q\mathfrak f_*}$ itself identifies by $1/q$ with $A_{\mathfrak f_*}$, carrying the point to $y/q$; $q=1\bmod p^b$ when $b\le a$. The smoothing kernel and its distinguished zero section are carried along these isomorphisms. In particular the varying flag is encoded by actual torsion coordinates on a fixed square of CM elliptic curves.

At the two places over $q$, write the residue of $y$ as $(z_+,z_-)\in(\mathbf F_{q^2}^\times)^2$. The digit of the ray class in the quartic measure is
$$
 e_q(y)=\pm\big(d_q(z_+^{q+1})-d_q(z_-^{q+1})\big)\pmod{p^a}.
$$
The common sign is determined by the Artin convention. All residues occur in the ray-class parametrization, with the quotient by the global units as specified above. The tame coefficient at $(y)$ modulo $p^b$ is the product of the actual primary Gaussian factor at $2$ and the original four quadratic $137$-components, in the ideal formula $\lambda_\gamma((y))$. Indeed the nonfinite part from $N_{H/I}(y)$ is $1$ modulo $p^b$. An element of $\mathcal O_H^\times$ has relative norm to $K$ in $\{\pm1\}$. Thus at $q$ its reduction has order dividing $2(q+1)$ in each of the two factors. Each of these orders is prime to $p$. The digit descends to the quotient since the two norms of a global unit are the same rational sign. This unit quotient leaves every prime-to-$p$ subgroup intrinsic to the prescribed digit in the original sum.

The infinite unit $\varepsilon=8+3\sqrt7$ has norm one to $K$ and is represented, after possibly replacing $\varepsilon$ by its inverse, by
$$
 U=\begin{pmatrix}8&-3\sqrt{-7}\\3\sqrt{-7}&8\end{pmatrix}
 \quad\text{in the basis }(1,i).
$$
Its determinant is one. The group $\langle\varepsilon\rangle$ has fixed finite index in the full unit group by Dirichlet's theorem. One may take a fixed power $u=\varepsilon^h$ to fix the unchanged tame frames, including $A[3]$. The index is a fixed integer, and any prime dividing it can be excluded if this replacement is used. In the exact formula below one can always retain the full stabilizer $\Gamma=\mathcal O_{H,\mathfrak f}^\times$ and there is no index. If expressing the scalar class instead on the oriented infinite cyclic group $\langle u\rangle$, one sums all primitive marks together. For an orbit of the full unit group, its decomposition under $\langle u\rangle$ has $[\mathcal O_H^\times:\langle u\rangle\Gamma]$ terms; restriction of the period of each stabilizer to $\langle u\rangle\cap\Gamma$ multiplies it by $[\Gamma:\langle u\rangle\cap\Gamma]$. Their product is the one fixed index. For the torsion-free ray stabilizers this identity is evaluation of a degree-one group cocycle on $u^d$, namely the sum of the translates of its evaluation on $u$ from exponent zero through $d-1$. In this use include the coefficient action on *both* the tame and the study coordinates.

## The boundary distribution at the study prime

Identify the two completions of $H$ over the two study primes of $K$ with $L=I_p=\mathbf Q_{p^2}$ by their maps from $I$, and let $\sigma$ denote its nonidentity local automorphism. For a local unit $(w,s)$ its relative norm to $I_p$ is $ws$. For a fixed prime-to-study ray coset, the restriction of the algebraic avatar of $\lambda_\gamma$ to the subgroup of such local units is $(\sigma(w)\sigma(s))^{-1}$ in the principal-generator convention of Kings–Sprang (5.6.1). Replacing $w$ by $t^{-1}$ and multiplying by their $t^{-\mathbf 1}=N_{L/\mathbf Q_p}(t)^{-1}$ as required in (5.7.1) gives the weight
$$
                       g(t,s)=\frac1{t\,\sigma(s)}.                 \tag{2}
$$
Extend it by zero off the two unit factors. The angular character is trivial on these local units. For $\varepsilon$ with components $\varepsilon_+,\varepsilon_-$ one has $\sigma(\varepsilon_-)=\varepsilon_+$. Hence (2) is unchanged by $(t,s)\mapsto(\varepsilon_+^{-1}t,\varepsilon_- s)$. This permits the joint transfer of the finite study test and the tame orbit above. If an exactly invariant characteristic-zero lift of a finite test is wanted, lift the single residue $(t\sigma(s))^{-1}\bmod p^b$ by any fixed section, taking the same lift every time that residue occurs.

Let $\mu_y$ denote the integral Eisenstein measure $\mu_{\mathrm{Eis}}(f_{[3]},x_y)$ in the original chart with its ordinary frames. Then at any depth $1\le b\le a$ the complete moving element satisfies
$$
 S_q\equiv
 \sum_{y}\lambda_\gamma((y))Z^{e_q(y)}
        \int_{\mathcal O_L^2}g_b(t,s)\,d\mu_y(t,s)\pmod {p^b},     \tag{3}
$$
where the sum is over the ray classes just described, and $g_b$ is an arbitrary integral lift of (2) modulo $p^b$ on the two-coordinate grid. This is (5.7.1)–(5.7.2) with the local factors multiplied before any projection. Source suffices for the same expression at conductor $685$ if it is needed for calibration.

There are two concrete ways of evaluating each integral in (3).

* Put $e_b=(p-1)p^{b-1}-1$. An integral polynomial lift is $\sigma(t)s\,(N(t)N(s))^{e_b}$, since multiplication by $t\sigma(s)$ gives $(N(t)N(s))^{(p-1)p^{b-1}}$. The latter equals one modulo $p^b$ on units. If either input is not a unit, the former polynomial is zero modulo $p^b$, including $b=1$ since $p>137$. The exponents in the two embeddings on each of the direct and dual variables are $e_b,e_b+1$, with the ordering specified by the two displayed linear factors. This gives a single ordinary moment without a partial-Fourier denominator. In particular modulo $p$ the individual factorials $(p-2)!$ and $(p-1)!$ in the classical comparator are units.
* Alternatively use an algebraic lift of the locally constant $g_b$. Kings–Sprang Corollary 5.25 at both differential indices zero computes the *exact* lifted integral divided by $\Omega_p^{\mathbf1}$ as
$$
 \sum_{\tilde s\in A_{y,(b)}[p^b]}
       P_{A_y}(g_b)(\tilde s)\,
       \mathrm{EK}^{0,0}_{\Gamma,A_{y,(b)}}
            (f'_{[3]},x'_y+\tilde s)
             \big(\omega(A_{y,(b)})^{[\mathbf1]},1\big).
$$
The coordinates and frames are those transported along $[p_\Sigma^b]$ in that corollary. Definition 5.24 normalizes the partial Fourier transform by dividing by $\deg[p_\Sigma^b]=p^{2b}$ and uses the actual dual isogeny pairing on its full first argument. This sum is evaluated before reduction, or with enough extra absolute precision for the denominator. Its product with $\Omega_p^{\mathbf1}$ is integral by the measure definition. The section $x'_y$ and the smoothed function are both lifted as in their Theorem 5.23. An assertion of termwise integrality of incomplete translated rows would require additional information. For the Bianchi torus evaluation of this zero-index class on the CM square with unit action, see [Du, *Algebraic Eisenstein classes for GLn with applications to the Bianchi case*, Propositions 3.52–3.53, Corollary 3.54 and Remark 3.55](https://arxiv.org/html/2610.08375v1#S3.SS6); Kings–Sprang Theorem 3.27 also gives it without a change of basis. Here zero holomorphic index is justified by using the *locally constant boundary integrand* in Corollary 5.25. The original positive infinity types are nonparallel on the two embeddings and are treated by Theorem 5.27 directly.

## Critical characters of weights two and one at every finite precision

There is also a finite comparison on the *original Hida–Tilouine measure*. It requires no prior identification with the regularized measure $S_q$. Let $\omega$ denote the Teichmüller lift on $\mathbf F_{p^2}^\times$ in $\mathcal O_L$, using the fixed $p$-adic embedding. On $K$ define the Hecke character $\phi$ on ideals prime to $p$ by
$$
       \phi((a))=a/\omega(a\bmod\mathfrak p),
$$
where $\mathfrak p$ is the chosen $p$-adic place of $K$. It is well-defined since $K$ has class number one and its units are $\{\pm1\}$. It has type $(1,0)$ and conductor $\mathfrak p$. Define the finite character $\xi$ on ideals $\mathfrak b$ of $I$ away from $2p$ by
$$
      \xi(\mathfrak b)=\omega\big(\overline{\psi(\mathfrak b)}
                                       \bmod p\big)^{-1}.
$$
Its infinity type is zero. It has finite conductor at $2,p$ and its local residue character at $p$ has conjugates of distinct exponents $1,p$ up to the choice of inverse. Put
$$
 \lambda^*_\gamma=(\phi^{-1}\gamma^{-1})\circ N_{H/K}
                         \cdot \xi\circ N_{H/I},\qquad
 R=\lambda_\gamma/\lambda^*_\gamma .
$$
The ratio is a continuous character on the full ray field away from the study prime, extending to the original Galois group of modulus $\mathfrak f p^\infty$. On prime-to-$2p137$ ideals $\mathfrak A$ its value is
$$
 R(\mathfrak A)=\frac{\langle a\rangle}
               {\langle\overline{\psi(N_{H/I}\mathfrak A)}\rangle}
     \in 1+p\mathcal O_L,\qquad N_{H/K}\mathfrak A=(a).
$$
Here $\langle z\rangle=z/\omega(z\bmod p)$. This ratio is independent of $a$ up to sign. It is independent of $q$ and has trivial finite inertia away from $p$. For the Gaussian factor its finite primary multipliers belong to $\mu_4$ and disappear on passage to principal units. It follows directly from these two ideal formulas that the connected part factors through the two displayed norms on the whole ray group. The tame digit is still the original $Z^{e_q}$.

Fix a $\mathbf Z_p$-basis $(e_1,e_2)$ of $\mathcal O_L$ and $v_i=\exp(pe_i)$. Write
$$
             R(g)=v_1^{x_1(g)}v_2^{x_2(g)},\qquad
             (x_1,x_2)\text{ the coordinates of }p^{-1}\log R(g).
$$
Fix $b\ge1$, $M=p^{b-1}$. For each $\zeta\in\mu_M$ define
$$
 c_i(\zeta)=\frac{1}{M}\sum_{a=0}^{M-1}v_i^a\zeta^{-a}
           =\frac{v_i^M-1}{M(v_i\zeta^{-1}-1)}.
$$
For $\zeta=1$ its valuation is zero. For $\zeta$ of exact order $p^j>1$ the valuation is $1-1/\varphi(p^j)>0$: $v_p(v_i-1)=1$, $v_p(v_i^M-1)=b$, and $v_p(v_i\zeta^{-1}-1)=v_p(\zeta-1)=1/\varphi(p^j)$. The value for $\zeta=1$ is also $1$ modulo $p$ for odd $p$, though only integrality is needed. Thus **the whole transformation is integral**, including at arbitrary $b$. The fractional positive valuations for the other terms need to be retained at their actual precision.

Let $\mathcal K_q[\lambda]$ mean the original bounded Hida–Tilouine measure at its original tame modulus, tested against the avatar of $\lambda$ with the whole running angular group recorded. Then one has the coefficientwise congruence in the ramified coefficient extension
$$
 \mathcal K_q[\lambda_\gamma]\equiv
 \sum_{\zeta_1,\zeta_2\in\mu_M}
 c_1(\zeta_1)c_2(\zeta_2)\,
 \mathcal K_q[\lambda^*_\gamma\,\zeta_1^{x_1}\zeta_2^{x_2}]
                                                    \pmod{p^b}.      \tag{5}
$$
Indeed $v_i^{x_i(g)}\equiv v_i^{[x_i(g)]_M}\bmod p^b$ pointwise and the latter is exactly $\sum_\zeta c_i(\zeta)\zeta^{x_i(g)}$ by finite Fourier inversion. Integration against a bounded integral measure, including restriction to each fiber of $C$, preserves this congruence. Every multiplier $\zeta_i^{x_i}$ is an actual finite order character and has conductor at $p$ dividing $p^b$: local units congruent to one modulo $p^b$ map under $p^{-1}\log$ into $p^{b-1}\mathcal O_L$. It factors as a product of a character pulled back from $I$ and a character pulled back from the $\mathfrak p$-side of $K$, by the two norm formulas for $R$. Thus every integral on the right is an actual critical Hecke test of the parallel type $\alpha=(1,1),\beta=(0,0)$, equivalently a Rankin critical value using the contragredient of the weight-two $K$-CM parameter and a finite Gaussian Artin parameter. The type-$(1,0)$ $K$ character retains an unramified place $\bar{\mathfrak p}$ with unit characteristic root. If one writes the central complex value at $s=1$ using the complex-conjugated holomorphic parameter, its local slope in the fixed $p$-adic embedding may instead equal one. Equation (5) uses the critical ordinary-type Katz functional. It makes no ordinary-projector assertion for the Artin vector or for that conjugated holomorphic form.

At $b=1$ there is a single term and (5) says that the original *entire* array modulo $p$ is the array of $\lambda^*_\gamma$. At larger $b$ the same finite set of low-weight characters works for every permitted $q$, with no loss from $M^2$. At either place above $p$ the original residual tame character of $\lambda^*_\gamma$ is nontrivial and is not removed by the $p$-power twists. In evaluating a critical integral by complex interpolation one must include the local Gauss constants, the unramified factors of the angular character on the local uniformizers, all the fixed tame data, and the original CM periods in Theorem 2.19 of Hara–Ochiai. They are retained by the definition of each summand in (5). Dropping a uniformizer factor depending on $Z$ could change the lower moments. The formula transports the original second coefficient to these fixed low-weight inputs simultaneously. It does not select one arbitrary complex central value from that sum.

## The exact first-layer eigenspace and the unresolved scalar

For $b=1$, let $D_y(t,s)$ be the reductions of the masses on the residue classes in $\mathbf F_{p^2}^2$, in the original integral measures. On the union of the two unit coordinates one obtains a function
$$
 D(t,s)=\sum_y\binom{e_q(y)}{2}\overline{\lambda_\gamma((y))}\,D_y(t,s).
$$
A bar on the scalar in this display means reduction modulo $p$. No ambiguity in choosing $0,\ldots,p^a-1$ survives at this precision. Since the augmentation in (1) vanishes for $S_q$ when multiplied by the fixed nonzero scalar, it is zero itself. The second moment in (3) is exactly
$$
              \sum_{t,s\in\mathbf F_{p^2}^\times}
                       t^{-1}s^{-p}D(t,s).                            \tag{4}
$$
The multiplicative group acting by scaling the two coordinates has order $(p^2-1)^2$, invertible modulo $p$. Formula (4), divided by this order, is the Fourier coefficient of the specific character $(t,s)\mapsto t\,s^p$. For example on a monomial $t^i s^j$ it is one exactly when $(i,j)\equiv(1,p)\bmod(p^2-1)$ and zero otherwise. This proves exactly what the polynomial moment and the ordinary Cartier relations can read. In multiplicative formal coordinates the moment operators satisfy $D_\iota^p=D_{\sigma\iota}$ on residue-class functions; this permutes the Mellin exponents and introduces no extra mass. Unit-orbit invariance alone cannot select the displayed coefficient. For instance the constant function on the two unit factors obeys the same norm-one unit symmetry and has (4) equal to zero. Distinct residual angular components of the actual measure can also be orthogonal to this character. The surviving value requires evaluation of the displayed *weighted* ray-class sum. A specified summand in another Fourier expansion at $q$ cannot be inserted for that sum. A nonzero value of (3) in the quadratic slot with valuation less than $a-v_p(B_0)$ would contradict the original bad hypothesis by (1). No such nonzero value is assumed or established here.
