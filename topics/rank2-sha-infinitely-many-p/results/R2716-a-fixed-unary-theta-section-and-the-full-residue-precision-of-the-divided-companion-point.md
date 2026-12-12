# R2716 — A fixed unary theta section and the full residue precision of the divided companion point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-fixed-unary-theta-section-and-the-full-residue-precision-of-the-divided-companion-point.md)。以下保留全部证明正文。

# A fixed unary theta section and the full residue precision of the divided companion point

Let $K=\mathbf Q(\lambda)$ with $\lambda=\sqrt{-3}$, and let $A,B,C$ denote the curves $y^2=x^3+a$ for $a=225,2025,25$. We use the degree-$360$ sections on $E_1(\mathbf C)=\mathbf C/\Omega\mathcal O_K$ from [the split Weyl calculation](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md),
$$
 S_A(z)=-27s_{225}(2z)/64,\qquad S_C(z)=G_{25}(2\lambda z),\qquad
 S_A(0)=0,\quad S_C(0)=1 .
$$
Fix a sufficiently large prime $p$, a place of the markings above $p$, and write $\mathcal V=\mathcal O_{\mathbf C_p}$. On any finite product of split angular $p$-groups where $A$ and $C$ are residually nonanomalous, the actual integral angular sum of $S_A$ generates the same ideal in $\mathcal V[G]$ as the bounded cubic Brandt table, hence as the Selmer Pfaffian. This includes places anomalous for $B$. As an application the two reductions of the [globally divided point $Y_q$](../notes/2026-12-12-a-globally-divided-actual-companion-point-whose-two-residue-reductions-test-the-entire-original-primary.md) read the *full* first angular coefficient, on imposing a fixed prime-to-$p$ Frobenius condition. In particular any nonzero difference, even in the last digit at depth $h$, certifies finiteness of the usual original primary group.

## The unary reading on a split product

Let $S$ consist of good split rational primes $s$ different from $p$ with $p\mid s-1$ and $p\nmid\#A(\mathbf F_s)\#C(\mathbf F_s)$. Choose the arithmetic orientation at $\mathfrak s=(\pi_s)\mid s$. Write $G_S$ for the product of the $p$-parts of the split angular groups, and $G$ for any quotient. At each member of $S$ project the local units $x_s\in\mathbf F_s^\times$ to their angular labels $[x_s]_s$. At $s$ use the unnormalized translated vacuum $\phi_{x_s}(y)=\mathbf1_{\mathbf Z_s}(y+x_s/s)$. At other places retain the fixed old data. Let $f_D(\mathbf x)$ be the evaluation at one in row $D$ with these test vectors and the fixed old row normalization. Put
$$
 M_{D,S,G}=\sum_{\mathbf x\in\prod_{s\in S}\mathbf F_s^\times}
                  \left(\prod_s[x_s]_s\right)f_D(\mathbf x),
 \qquad X_{S,G}=M_{A,S,G}/M_{C,S,G}.                                    \tag{1}
$$
For a single letter $f_D(x)=\exp(-360|xv_s|^2/(2H))S_D(xv_s)$ with $v_s=(\bar\pi_s/\pi_s)a_s\Omega$ and $H=\operatorname{area}(\Omega\mathcal O_K)/\pi_{\mathbf R}$. Here $a_s$ fixes the nonzero coordinate on the chosen axis. For a product use the Weyl translations on the same section. Indeed in the rational displacement construction of the split Weyl calculation, choose each lift by the Chinese remainder theorem to satisfy its prescribed local axis condition, the fixed old divisibilities and high enough divisibility at all the other members to pair integrally there with their lifts, including the half in the Weyl product. The distinct Weyl operators then have trivial cross phase. This gives the reduced section reading at the sum of the displacements with the indicated rigidified lifts. Algebraicity and $p$-integrality follow from the prime-to-$p$ division-function argument there: the displacement has order supported on $S$, and the integral cubical norm applied to the section at that torsion point, with its Weyl marking, is integral at $p$. All sums in (1) are taken before dividing by any angular index.

Let $T_{S,G}$ be the actual cubic Brandt sum with the labeling for $L(\psi_A\chi,1)$ in [the bounded table comparison](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). We prove
$$
               (M_{A,S,G})=(X_{S,G})=(T_{S,G})
                     \quad\hbox{in }\mathcal V[G].                        \tag{2}
$$
The last ideal admits the Selmer Pfaffian description of that comparison. Inverting all angular labels throughout gives the corresponding reverse convention.

First work on the full product. Forgetting $s$ in a row multiplies the smaller reading by
$$
                H_{D,s}=\psi_D(\mathfrak s)\rho_s-1,
$$
where $\rho_s$ is the Frobenius label in the remaining product. Indeed summing the translated vacua, including zero, gives $\mathbf1_{s^{-1}\mathbf Z_s}$, and moving the rational norm-one uniformizer as in (3)–(5) of the split Weyl calculation gives $\psi_D(\mathfrak s)\chi(\rho_s)$ at every character of the smaller product. At another split place its action on the weighted vector is precisely the local character; this applies also to the trivial unit character there. Fourier inversion gives the formula. Thus $M_C$ is a unit: the augmentation is $\prod_s(\psi_C(\mathfrak s)-1)$ and $\mathcal V[G]$ is local. The augmentation of $M_A$ vanishes.

On a character $\chi$ nontrivial in each of its displayed coordinates, the local ratio calculation in (4) of that source gives
$$
              L(\psi_A\chi,1)/L(\psi_C\chi,1)=d\,|X_{S}(\chi)|^2 .        \tag{3}
$$
For detail, the ramified vector at $s$ is $\sum_{x\ne0}\chi_s(x)\phi_x$ with support the shell of valuation $-1$, norm squared $s-1$, toric matrix coefficient supported on units and the prescribed unit eigencharacter. The resulting factor is common to the two rows. Taking the product of these local computations in Yang's global [Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf) leaves the old constant $d$ unchanged. The denominator is nonzero by the same formula for the individual $C$ row and the unit $M_C$.

There is also a phase identity on this exact conductor. Simultaneously Fourier-transform in all the split coordinates, changing the Weyl labels to the opposite axes. At $s$ the Fourier calculation on the units produces the same nonzero Gauss sum in both rows, followed by the vacuum uniformizer factor of the split Weyl calculation. Rational transport by $\prod_s\pi_s/\bar\pi_s$ contributes only additional unit-coordinate rescalings at other split coordinates. Their character factors are identical in the two rows. Global complex conjugation exchanges *all* axes and conjugates the weights; the old sections have the same real structure used in (5) of that calculation. Explicitly, sum the product Fourier kernel against $\prod_s\chi_s(j_s)^{-1}$ for all $j_s\ne0$: the terms with any $x_s=0$ vanish, and the product of Gauss sums multiplies $M_D(\chi)$. The opposite-axis side is a common scalar times $\prod_s\psi_D(\mathfrak s)$ times $\overline{M_D(\chi)}$. The factors from the remaining characters' Frobenii in single-axis transport, if those transports are made successively, are also common. Therefore with $\delta_s=\psi_A(\mathfrak s)/\psi_C(\mathfrak s)$ one obtains
$$
       \overline{X_S(\chi)}=\left(\prod_s\bar\delta_s\right)X_S(\chi).
$$
Together with (3) this determines the algebraic *square* before any finite-group inversion.

Here are the divisibilities needed to pass between conductor strata. Use the imprimitive marked arrays $Z_A,Z_C$ for the indicated common labeling, after removing the fixed normalizations and group-ring units in [the integral Robert comparison](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md). The ratio of primitive values after period normalization has a fixed nonzero algebraic scale in the squared comparison, a $p$-unit outside fixed primes. Algebraicity also follows by evaluating at one of the nonzero primitive ratios of the split Weyl calculation. At a missing $s$ write $\alpha_D=\psi_D(\mathfrak s)$ and
$$
 E_{D,s}=(1-\alpha_D\rho_s/s)(1-\bar\alpha_D\rho_s^{-1}/s),\qquad
 V_s=(H_{A,s}/H_{C,s})^2/(\delta_s E_{A,s}/E_{C,s}).
$$
All these factors other than the harmless scalar are units by regularity. In the entire group ring of the remaining letters, $V_s\equiv1\bmod (s-1)$. Indeed modulo this ideal $u_D=\alpha_D\rho_s$ has inverse $\bar\alpha_D\rho_s^{-1}$, and $(u_D-1)^2=-u_D(1-u_D)(1-u_D^{-1})$. Taking the ratio for the two rows gives precisely $\delta_s$. Lift the remaining-coordinate factors with the $s$ coordinate trivial, put $N_s=\sum_{g\in G_s}g$, and insert the integral unit
$$
                         1+ N_s(V_s-1)/|G_s|.
$$
It equals $V_s$ on the missing stratum and $1$ when the $s$-coordinate is ramified. The factors for all missing letters are evaluated with compatibly projected $\rho_s$. Thus their product corrects the primitive square formula on every stratum. At the trivial character both original values vanish. Since $Z_C$ is a unit by its rank-zero augmentation and unit Euler deletions, Fourier inversion and the bounded table comparison give
$$
                        (X_S^2)=(Z_A)=(T_S^2).                            \tag{4}
$$
This argument works at every regular $S$ with the same fixed exclusions. Projecting gives (4) also on any quotient.

## Removing the square for algebraic Weyl values

A bounded coefficient field for all the auxiliary Weyl values is unnecessary. Fix an old full product $G$. For each $n$ append a fresh regular split axis and retain its order-$p^n$ quotient with coordinate $1+Y$. Choose residual $A$ Frobenius $-1$ and invertible alternating first obstruction, by [the prescription on an auxiliary axis](../notes/2026-12-12-the-integral-pfaffian-of-the-two-source-point-quotient-on-arbitrary-simultaneously-regular-ring-class-groups.md). The $C$ roots are $-1$ times cubic roots, so the comparison applies. Write $X_n,T_n$ for the enlarged readings. By (4), $X_n^2=u_n T_n^2$ with an actual unit $u_n$ in the finite group ring (associate generators of principal ideals in a local ring). Choose $v_n^2=u_n$ there. Indeed lift a square root of its augmentation in $\mathcal V^\times$ and use the binomial series on the remaining augmentation ideal. For each fixed finite $p$-group this ideal is topologically nilpotent $p$-adically, since it is nilpotent after reduction modulo $p$; the coefficients of $(1+t)^{1/2}$ are $p$-integral.

Use a nonprincipal ultrafilter on the positive integers. In the ultrapower of $\mathcal V$ quotient by the ideal of sequences for which $v_p(z_n)>k$ along the ultrafilter for every fixed integer $k$. Call the resulting ring $D$. The removed ideal is prime, since the sum of two valuations bounded above along the ultrafilter stays bounded there. Thus $D$ is a local domain, $\mathcal V$ embeds locally, and $D$ is faithfully flat over $\mathcal V$: it is torsion-free over a valuation ring, and its maximal ideal contracts to the maximal ideal.

Lift the three finite-group elements to polynomials of degree less than $p^n$ in $Y$ over $\mathcal V[G]$. Take their coefficientwise classes in $D[G][[Y]]$. The multiple of $(1+Y)^{p^n}-1$ in the squared identity has integral polynomial quotient because the relation is monic. Every fixed coefficient of this relation tends to zero $p$-adically, so the resulting series satisfy $X^2=V^2T^2$. The constant augmentation of $V$ is a unit. At trivial old character the reduction of $T$ modulo the maximal ideal of $D$ has nonzero coefficient of degree $d/2$, where $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. Indeed the bounded table generates the true Pfaffian on each enlarged quotient; after old augmentation the minimal residual matrix has zero constant and invertible linear coefficient on the fresh axis. For every sufficiently large $n$ that coefficient of the Pfaffian, and hence the first surviving coefficient of the table, is a unit.

Evaluate at any old character into $D[[Y]]$. This is a domain, so $X_\chi=\pm V_\chi T_\chi$. Every old character has trivial reduction in the residue field of $D$, and the reduced $VT$ there is the same nonzero series. As $p$ is odd, all signs coincide. Character evaluation is injective on $D[G]$ by character orthogonality in characteristic zero, hence $X=\pm VT$. At $Y=0$ the two projected readings are respectively $X_{\rm old}$ times the unit $H_A/H_C$ and $T_{\rm old}$ times the unit split trace factor $a_s(B)-\Omega(\mathfrak s)\rho_s-(\Omega(\mathfrak s)\rho_s)^{-1}$ of the bounded table calculation. The latter is a unit by regularity of $A,C$; these units may vary with $n$, and their coefficientwise classes still have unit augmentation. Consequently the old ideals coincide after base change to $D[G]$. Faithfully flat descent gives (2) over $\mathcal V[G]$. Projection gives the result for general $G$. This extraction also covers the case of zero old readings.

## Final digit of the actual reduction difference

Use the single-letter conditions of the globally divided point theorem. In particular $\delta_q\ne1$, $\pi_B(q)\equiv1+p^h\bmod p^{h+1}\mathcal O_K$, and $Q=(-9,36)$ generates the two marked residue groups over $\mathcal O_K\otimes\mathbf Z_p$. Put $m=p^h$, $x=\sigma-1$ and let $\eta_0$ be the one fixed odd-layer inert character of the split Weyl calculation. Impose $\eta_0({\rm Fr}_{\mathfrak q})\ne1$. By (11) of [the point-module comparison](../notes/2026-12-11-a-single-poincare-fiber-at-every-split-auxiliary-including-partially-anomalous-places.md),
$$
                   M_{C,q}U_q=a_0 k\delta_q M_{A,q}U'_q,                \tag{5}
$$
with $a_0k$ fixed and a unit outside fixed primes. The comparison is on the *points* before reducing or multiplying by the anomalous norm. In the notation of the globally divided point theorem, $U_q=\Xi U'_q$, with $\Xi=x\widetilde\Psi$. The rational group-ring module generated by $U'_q$ is regular: its trivial projection is $u_AQ\ne0$, and its projection onto the complement of the trivial idempotent generates the regular nontrivial part with generator $Z'$. Thus one can cancel $U'_q$ in (5) over characteristic zero. Since $M_{C,q}$ is a unit, this gives the integral equality $\Xi=a_0 k\delta_q X_q$ in the extended coefficient ring.

The difference of the two reductions of $Y_q=m^{-1}\sum_{i=0}^{m-1}i\sigma^i U_q$, in the residue markings $Q\mapsto1$, is
$$
        y_q=\frac{(q-1)(\delta_q-\bar\delta_q)}m
                   \frac{a_0 k\delta_q}{\psi_C(\mathfrak q)-1}
                 \sum_{t\in\mathbf F_q^\times}\ell_q(t)
                   \exp(-360|tv_q|^2/(2H))\,S_A(tv_q)\pmod m,           \tag{6}
$$
up to exchanging the two residue places. Indeed the reduction difference of $Z'$ is the first displayed prefactor, a unit, and the linear coefficient of $\Xi$ is $\Psi\bmod x$. Both row $A$ and $\Xi$ have augmentation zero. Taking a linear coefficient modulo $m$ is well-defined because $[x]((1+x)^m-1)=m$. This proves (6) without the factor $a_q(A)+1$, which itself is divisible by $m$ at these primes.

At either coefficient place (2) now gives the exact identity
$$
            \min(h,v_p y_q)=\min(h,v_p\log M(q)),                        \tag{7}
$$
where $M(q)$ is the single bounded multiplicative residue, in the orientation of its order-$m$ quotient. The fixed integer coordinate on the first coefficient of the Brandt table preserves this valuation by its conjugation rule. Equivalently the two sides generate the same ideal modulo $p^h$ after coefficient extension. Hence the usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite if and only if at some such $q,h$ one has $y_q\ne0$. If it is infinite then $y_q=0$ at every indicated prime. If its order is $p^{t_p}$, the conditional frequency of $v_p(y_q)=t_p/2$ is $1-1/p$ for *every* $h>t_p/2$. Indeed the linear Pfaffian is $p^{t_p/2}$ times a unit times the one alternating entry on the two compact point directions. The independent markings and uniform commutator increments giving the frequency are proved in the globally divided point theorem. The extra fixed odd inert layer is totally ramified at its own good prime whereas the $p$-governing, division, cubic and $Q$-Kummer fields used here are unramified there (exclude this one $p$). Its nontrivial Frobenius condition is independent. These identities leave the infinitude of distinct original primes with a nonzero residue difference open.
