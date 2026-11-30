# R1082：单一固定Taylor序列精确读原BDP中心阶

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

续[固定CM Taylor展开](R1082-fixed-cm-taylor-hankel-readers.md)及[E137原BDP阶数桥](R1081-cm137-original-bdp-three-coefficients.md)。本结论把原测度的中心消失阶识别为同一固定代数序列在移动指标处的赋值增长率；包括原x⁻¹、完整驯方向和κ标记。没有证明该阶数对无穷p低于三。

Let $K=\mathbb Q(\sqrt{-7})$, and let $\phi:X_0(N)\to E$ be one fixed rational modular parametrization of an elliptic curve. All prime factors of $N$ split in $K$. Use the complete oriented conductor-one CM point $x_0$, a fixed algebraic uniformizer $s$ there, and a fixed Néron differential $\omega$. The newform of $E$ is $f$, normalized by $a_1=1$. The fixed scalar $c_\phi$ in $\phi^*\omega=c_\phi f(q)\,dq/q$ is nonzero. The cases of interest are $E=389\mathrm a1$ and $E:y^2=x^3-137^2x$. The fixed torsion normalization of $\phi$ may be made as in the original Heegner construction. No point at a nontrivial conductor is replaced by a free parent.

Choose the prime-to-level self-isogeny branch $\beta_0$ at $x_0$ from multiplication by one fixed non-real algebraic integer $\alpha\in\mathcal O_K$ with $\alpha/\bar\alpha$ of infinite order. For the two cases one can take $(1+\sqrt{-7})/2$ of norm two and $2+\sqrt{-7}$ of norm eleven, respectively. Its multiplier is $\delta=\alpha/\bar\alpha$ or its inverse according to the choice of tangent convention. Use the actual multiplier. The unique characteristic-zero formal coordinate with $W=s+O(s^2)$ and $W\circ\beta_0=\delta W$ exists by successive coefficient comparison. Its coefficients belong to the fixed number field of the branch and $s$. Define $a_n$ independently of the study prime by
$$
 \int_{x_0}^x\phi^*\omega=\sum_{n\ge1}a_n W(x)^n.
 \tag{1}
$$
The integral is the formal primitive with zero constant. Thus every $a_n$ is algebraic. Rescaling the constant differential or the tangent to $s$ by fixed algebraic scalars only changes the primes to exclude.

Consider any sufficiently large $p$ splitting in $K$. Choose the physical embedding, the ordinary Igusa frame of the CM source and the associated Serre–Tate coordinate $t$ with $t(x_0)=1$. Give each of the next two canonical quotient charts the induced frame. Their maps are $\Phi:t\mapsto t^p$ and $\Phi^2:t\mapsto t^{p^2}$. They transport the entire tame level. Let $G_i(t)$ be the formal primitive on chart $i$, zero at its center, and put $D=t\partial_t$, $g_i=DG_i$. The self-isogeny acts on chart zero by $t\mapsto t^\delta$ by Katz's Serre–Tate lifting criterion. Uniqueness in (1) gives $W=\lambda_p\log t$. Its tangent $\lambda_p=(ds/d\log t)(x_0)$ is a unit at every good prime of the chosen parameter. This identity of formal germs will be used only for differentiation at the center.

Write $a_p=a_p(E)$ and set
$$
 B(t)=G_0(t)-\frac{a_p}{p}G_1(t^p)+\frac1pG_2(t^{p^2}).
 \tag{2}
$$
This is an integral bounded Amice transform over the completed unramified coefficient ring. To see this, take the formal group sum of $[p]$ times the centered map on chart zero, $[-a_p]$ times the centered map on the first canonical quotient, and the centered map on the second quotient. Its special-fiber map is identically zero because the canonical quotient on the ordinary base is relative Frobenius and $F_E^2-a_pF_E+[p]=0$ on the target over $\mathbb F_p$. The same equality holds for the subtracted center values. Its formal parameter therefore belongs to $p(t-1)\mathcal W[[t-1]]$. The coefficients at degree $j$ of the normalized logarithm of any integral elliptic formal group have valuation at least $-v_p(j)$. The logarithm of this sum divided by $p$ is integral, and equals (2).

Katz's Kodaira–Spencer identity in the compatible frame gives $g_0=c_\phi\widehat f(t)$ and the corresponding identities in charts one and two. Indeed the square of the normalized invariant differential maps to $d\log t$. On Tate curves the canonical-quotient operator $V$ takes $f(q)$ to $f(q^p)$, normalizing the divided pullback of the invariant differential by $p$. Hence $g_1(t^p)$ and $g_2(t^{p^2})$ are $c_\phi V\widehat f$ and $c_\phi V^2\widehat f$ as functions in this chart. Both identities also follow by the ordinary Igusa $q$-expansion principle applied to these canonical quotients. Consequently
$$
 DB(t)=g_0(t)-a_p g_1(t^p)+p\,g_2(t^{p^2})
       =c_\phi\,\widehat {f^\flat}(t),
 \qquad f^\flat=(1-a_pV+pV^2)f .
 \tag{3}
$$
Here the derivative acts on each composition. The complete $p$-neighbor relation, with the single upward edge distinguished from the $p$ reverse images, yields $\sum_{\zeta^p=1}B(\zeta t)=0$. Equivalently (3) and $p$-depletion show that $x\,dB(x)$ has support on $\mathbb Z_p^\times$. The possible remaining atom of $dB$ at zero is excluded by the neighbor identity. For that identity, the trace of the uncentered logarithms on chart zero equals $a_pG_1(t^p)-G_2(t^{p^2})$ up to the constant supplied by the parent. In our marked applications all three conductor-one centers have $\phi$-value zero after the one fixed multiplication, as $\operatorname{Pic}(\mathcal O_K)=1$. The centered trace constant is then zero by the actual Hecke point relation. The Mellin formula below uses only the restriction to units, so an atom at zero in a different normalization would not affect any of its positive moments.

Katz, *Serre–Tate local moduli*, Theorem 2.1 and the fundamental compatibility (3.7.2). https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf

Use the original anticyclotomic BDP square root at its central character. Write $\widehat\psi$ for the avatar of the unramified Hecke character of type $(1,-1)$ entering the weight-two construction. The class number one and the units $\{\pm1\}$ permit this choice and give a single representative $\mathfrak a=\mathcal O_K$. In the convention of Castella–Hsieh the central specialization is at $\rho=\widehat\psi^{-1}\chi$, where $\chi$ is the varying character of the pro-$p$ anticyclotomic group. The local smooth character of $\psi$ is trivial on units. Its avatar on $\mathrm{rec}_{\mathfrak p}(x)$ for $x\in\mathbb Z_p^\times$ is $x$. Thus the original local factor in Definition 3.7 is $x^{-1}\chi(\mathrm{rec}_{\mathfrak p}x)$. The finite tame part of $\chi$ is trivial here. With the exact CM marking $\kappa=(-7)^{-1/2}$ in (3.8) of that paper, the pushed-forward measure of $DB(t^\kappa)$ is the image of $x\,dB(x)$ under $x\mapsto\kappa x$ (here $DB(t^\kappa)$ denotes evaluation of $DB$ at $t^\kappa$). Putting this test into their formula gives
$$
 \mathcal L_{\mathrm{central}}(\chi)
 =c_\phi^{-1}\kappa^{-1}\chi(\mathrm{rec}_{\mathfrak p}\kappa)
       \int_{\mathbb Z_p^\times}\chi(\mathrm{rec}_{\mathfrak p}x)\,dB(x).
 \tag{4}
$$
The full weight $x^{-1}$ cancels precisely the multiplicative normal variable from differentiating the original measure. Finite prime-to-$p$ classes in $x$ are all included. Here $\kappa=1/\sqrt{-7}$ with the chosen embedding and sign as in that formula. The pro-$p$ part of $\mathrm{rec}_{\mathfrak p}:\mathbb Z_p^\times\to\Gamma$ is an isomorphism because $h_K=1$ and the ring group is the ratio of the two split local units modulo the diagonal. Choosing inverse reciprocity simply changes the group coordinate by inversion. No choice in (4) changes the order at the center or the integral divisibility below. The root-side normalization of a different fixed modular or Néron period is a unit outside fixed primes when using the geometric definition just given.

Castella and Hsieh, *Heegner cycles and $p$-adic $L$-functions*, §3.1, Lemmas 3.1–3.2, (3.8), Definition 3.7 and Theorem 3.9. https://web.math.ucsb.edu/~castella/HeegnerCycles-print.pdf

Put $\ell=p-1$ and $n_j=\ell p^j$ for $j\ge0$. Let $A_p(T)$ be the Mellin transform of the unit measure on the right of (4), using $(1+p)$ as group generator, $T=[1+p]-1$. With the inverse convention one composes with $T\mapsto(1+T)^{-1}-1$. For each $j$ evaluate at the character $\mathrm{rec}_{\mathfrak p}(x)\mapsto x^{n_j}$. It factors exactly through the wild group and gives
$$
 z_j=(1+p)^{n_j}-1,\quad v_p(z_j)=j+1,\qquad
 A_p(z_j)=D^{n_j}B(1).
 \tag{5}
$$
There is no contribution at zero since $n_j>0$. Differentiating (2) yields the exact all-orders identity
$$
 A_p(z_j)=
   \lambda_p^{n_j} n_j!\,a_{n_j}
   -a_p p^{\,n_j-1}D^{n_j-1}g_1(1)
   +p^{\,2n_j-1}D^{n_j-1}g_2(1).
 \tag{6}
$$
Both displayed derivatives of $g_i$ are integral, since $D$ preserves the integral ring. In the supersingular case with $p>3$, $a_p=0$ exactly. This bound is uniform even when $j$ grows. In particular no CM period, reduction Frobenius, or change of local differential can contribute a varying valuation to the fixed coefficient in (6).

Write $d=\operatorname{ord}_{T=0}A_p$ and first suppose $A_p\ne0$. Factor $A_p(T)=T^d H_p(T)$ with $H_p(0)\ne0$ and $H_p$ integral. For $j+1>v_p(H_p(0))$ one has $v_p(H_p(z_j))=v_p(H_p(0))$. The two error terms in (6) have valuation at least $n_j-1$, which eventually exceeds $d(j+1)+v_p(H_p(0))$. Thus for all sufficiently large $j$ there is the exact equality
$$
 v_p(n_j!a_{n_j})=d(j+1)+v_p(H_p(0)).
 \tag{7}
$$
In particular $d$ is the limit of these valuations divided by $j+1$, or the eventual successive difference of the valuations. If $A_p$ vanishes identically, (6) instead implies that the quotient tends to $+\infty$. This includes the statement without any nonvanishing hypothesis.

For all $p\ge7$, provided the fixed integral scale and tangent are units there, (6) also gives the all-orders valuation test
$$
 d\ge3\quad\Longleftrightarrow\quad
 v_p(n_j!a_{n_j})\ge3(j+1)\ \text{for every }j\ge0 .
 \tag{8}
$$
Indeed $n_j-1\ge3(j+1)$ already for $j=0$ and continues to hold thereafter. For the reverse implication, (7) excludes $d\le2$, and the identically zero case has already been covered. The checked global Selmer-to-BDP implication $s_+\ge4\Rightarrow d\ge3$, whenever available for the curve and prime in question, therefore forces (8) for this one fixed algebraic sequence. This last use of the global input is separate from (1)–(8). No infinitely-often failure of (8) has been proved here.


## The full set of exceptional indices

For every positive integer \(n\) divisible by \(p-1\), the same calculation gives
\[
 A_p((1+p)^n-1)=\lambda_p^n b_n+E_{p,n},
 \qquad b_n=n!a_n,\qquad v_p(E_{p,n})\ge n-1.
\]
For the supersingular target the stronger error bound is \(2n-1\). At \(p\ge7\), \(n-1\ge3(1+v_p(n))\). Therefore \(T^3\mid A_p\) forces
\[
 v_p(b_n)\ge3(1+v_p(n))
 \quad\text{for every } n>0,\ p-1\mid n.
\]
The subsequence \(n=(p-1)p^j\) is sufficient for the reverse implication, by the eventual affine valuation formula (7). This is an infinite family of exact tests; no bounded range of \(j\) has been claimed sufficient.

The root checked the compatible Kodaira–Spencer factors in Katz Theorems 2.1 and 3.7.2, and the central avatar in Castella–Hsieh Definition 3.7 and (3.8). The proof includes the possibility \(A_p=0\) identically, so it does not require a generic nonvanishing theorem on a separately translated tame branch.
