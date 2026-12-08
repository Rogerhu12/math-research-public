# R1339 — 由同一相对晶体 Frobenius 矩阵读取完整原留数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-complete-heegner-residue-from-one-relative-crystalline-frobenius-matrix.md)。以下保留全部证明正文。

# One relative Frobenius matrix for the complete ordinary and supersingular Heegner residues

Let $\mathcal E_t:y^2=x^3+t x+1$, $\Delta=27+4t^3$, over the smooth base $\Delta\ne0$. Use the physical numerator $f(t)\,dt$ and old marked point at $t=0$ from [the full two-digit calculation](../notes/2026-12-08-three-fixed-cusp-logarithms-and-the-two-digit-picard-fuchs-differential.md), with its actual toric projector. In particular $f\in t^2\mathcal O[[t]]$. The elliptic target of this map is $E_{-72}$ after the fixed twists; the family whose relative Frobenius is used below is the **source deformation family** $\mathcal E_t$. At its central fibre the curve is $E_1$, even when the old target or the Hecke eigenvalue normalization is a twist. All identities are in the original marked frame before a change to a nonmaximal CM disk.

Take $p>7$ sufficiently large, let $\epsilon=(-3/p)$, and take the lift $\sigma(t)=t^p$ on the $p$-adic completion of the base; on the original rational coefficients $\sigma$ is the identity. Use the genuine pullback on relative $H^1_{\rm cris}$, or its rational rigid companion, evaluated in the algebraic de Rham frame $\omega=dx/(2y)$, $\eta=x\omega$:
$$
     (\Phi(\sigma^*\omega),\Phi(\sigma^*\eta))=(\omega,\eta)
         \begin{pmatrix}F_{11}&F_{12}\\F_{21}&F_{22}\end{pmatrix}.
$$
Thus horizontal sections go from the transported target at $t^p$ to the source at $t$. At ordinary $p$ let $\pi$ be the eigenvalue on $\omega(0)$ of the degree-$p$ CM lift on $E_1$ whose reduction is $p$-power Frobenius. Its companion $\bar\pi$ is the unit eigenvalue and $\pi\bar\pi=p$. At inert $p$ use $\Phi(\omega(0))=C_p\eta(0)$ as in [the single crystalline cusp scalar](../notes/2026-12-08-the-inert-cusp-scalar-and-the-original-cm-crystalline-frobenius.md), so $C_p/p$ is a unit. Put
$$
 g_p=\begin{cases}\bar\pi^{-2},&\epsilon=1,\\
              -36(C_p/p)^2,&\epsilon=-1,\end{cases}
 \qquad
 Z=-6\,\frac{\omega\wedge (\Phi(\sigma^*\omega)/p)}
                  {\omega\wedge\Phi(\sigma^*\eta)}
      =-\frac{6 F_{21}}{p F_{22}} .                                    \tag{1}
$$
The ordinary $g_p$ is also the inverse square of the unit eigenvalue on $E_{-8}$ because it is a quadratic twist of $E_1$. The inert expression uses the $E_1$ basis exactly as stated. Both normalizations are units, with the old markings transported by Frobenius.

## The two integral columns and the Hasse denominator

Relative proper crystalline cohomology is the evaluation of the elliptic de Rham crystal on this smooth lifted base. Its integral Frobenius acts horizontally and has determinant $p$ in the given basis. Indeed the relative cup product is scaled by $p$, and its value on $\omega,\eta$ is a constant unit up to the common sign of the residue convention. Near $O$ in the integral parameter $-x/y$, $\omega$ has leading differential $dz$ and $\eta$ principal part $z^{-2}dz$; the Serre pairing is therefore constant. The two forms are an integral basis at all the good primes here: $\omega$ spans the Hodge line and the image of $\eta$ in $H^1(\mathcal O)$ is a unit multiple of its dual. Modulo $p$, Frobenius annihilates the Hodge line. This follows from crystalline-de Rham comparison by functoriality for relative Frobenius: a local differential on the target pulls back to zero in characteristic $p$. It follows on this torsion-free integral module that the two entries of the first column are divisible by $p$. If desired one may see this divisibility on the proper de Rham Čech complex: the local Frobenius lifts pull a differential into $p\Omega^1$ and the comparison paths for two such lifts have coordinate difference divisible by $p$, so their integrals of an integral regular form are in $p\mathcal O$.

The induced map on $H^1(\mathcal O)$ is dual to relative Cartier on $\omega$. The latter coefficient in the physical frame is
$$
 H_p(t)=[x^{p-1}](../notes/x^3+tx+1)^{(p-1)/2},\qquad
                     F_{22}\equiv H_p(t)\pmod p.                         \tag{2}
$$
For the coefficient, write $\omega=(2y)^{-p}(2^{p-1})(x^3+tx+1)^{(p-1)/2}dx$ in characteristic $p$. Its degree is strictly below $2p-1$, so only the exponent $p-1$ survives relative Cartier. The unit $2^{p-1}$ reduces to $1$; equivalently in absolute Cartier notation the multiplier is $H_p^{1/p}$ on a perfect coefficient field. Serre duality with the constant cup basis gives exactly (2) with no extra factor. Consequently $N=F_{21}/p$ and $D_\Phi=F_{22}$ are integral on the good affine base. At a supersingular root of $H_p$ the reduction of $N$ is nonzero: the determinant of the matrix with first column divided by $p$ is one. Thus all these roots appear as actual simple geometric poles of the reduction of the ratio in (1). This statement does not identify the two-digit global lifts of these roots with the earlier truncated Picard–Fuchs roots.

## An exact common projective transport

Use the two horizontal sections $e_1,e_2$ with initial values $\omega(0),\eta(0)/6$. In the puncture-free formal disk over the fraction field write
$$
 \omega=Ae_1+Be_2,\qquad \eta=Ce_1+De_2,\qquad
 C=\tfrac29(\Delta A'+t^2A),\quad D=\tfrac29(\Delta B'+t^2B).
$$
Here $A(0)=B'(0)=1$, $A'(0)=B(0)=0$ and $\tau=B/A$ is the original normalized horizontal ratio. The equations for $C,D$ follow from the actual Gauss–Manin matrix on the marked family. Horizontal Frobenius applied to the sections pulled back along $t^p$ is determined by its values at zero. At a split prime it sends these two sections to $\pi e_1,\bar\pi e_2$. At an inert prime it sends them to $6C_p e_2,-p e_1/(6C_p)$ by $\Phi^2=[-p]^*$ on the rational central fibre. This is the usual deformation identity for a horizontal Frobenius on a family, with the direction explicitly specified; compare [Lauder, the deformation identity (2)](https://people.maths.ox.ac.uk/lauder/papers/HomotopyLauderAAECC.pdf).

Let $\tau_{\rm ar}=p g_p\tau^\epsilon$ and $W=F_{21}/F_{22}=-pZ/6$. Expanding the wedged columns in (1) in this single horizontal basis gives in **both** cases
$$
 W=\frac{B(t^p)-\tau_{\rm ar} A(t^p)}
          {D(t^p)-\tau_{\rm ar} C(t^p)},\qquad
 g_p\tau^\epsilon=
 \frac{B(t^p)/p+(D(t^p)/6)Z}{A(t^p)+(p/6)C(t^p)Z}.                   \tag{3}
$$
For example the ordinary numerator of the first wedge is $A(t)\bar\pi B(t^p)-B(t)\pi A(t^p)$. In the inert case it is $6C_p A(t)A(t^p)+(p/(6C_p))B(t)B(t^p)$. The two denominators have the same respective expressions with $A(t^p),B(t^p)$ replaced by $C(t^p),D(t^p)$. This proves (3) in characteristic zero without raising a single marking to a power or independently normalizing the opposite period.

The initial expansions have $A=1+O(t^3)$, $B=t+O(t^4)$, $D=6+O(t^3)$, and $C=t^2/36+O(t^5)$. For the last coefficient $A=1-7t^3/648+O(t^6)$ in the Picard–Fuchs recurrence. Since $Z$ starts in degree $\epsilon$, (3) gives, as a statement about *orders in $t$ over characteristic zero*,
$$
 g_p\tau^\epsilon=Z+\frac{t^p}{p}
              -\frac{p}{216}t^{2p}Z^2+O(t^{3p-1}) .                    \tag{4}
$$
At degree $3p-1$ or later there are other terms, so the displayed correction $t^{2p}Z^2$ is read together with this error. In particular through degree $p-3$, $Z/g_p$ is exactly $\tau^\epsilon$. The first omitted $t^p/p$ cannot be omitted if using a longer window.

The global differential identity makes the role of the supersingular denominator explicit:
$$
 Z'=\frac{27}{\Delta(t)\,F_{22}^2}
   -\frac{t^{p-1}}{\Delta(t^p)}
       \left(27+2p t^{2p} Z-\tfrac14 p^2t^p Z^2\right).              \tag{5}
$$
Indeed with $(\omega,\eta)$ as row frame the connection matrix is
$M=\Delta^{-1}\left(\begin{smallmatrix}-t^2&3t/2\\9/2&t^2\end{smallmatrix}\right)$.
Horizontality gives $F'=p t^{p-1}F M(t^p)-M(t)F$. Differentiate $F_{21}/F_{22}$ and use $\det F=p$. In particular on the good ordinary locus in characteristic $p$
$$
             d\overline Z=\frac{27\,dt}{\Delta H_p^2}
                         - t^{p-1}\Bigl(\frac{27}{\Delta}\Bigr)^pdt .
$$
Both sides are rational, hence this equality has the corresponding meromorphic continuation. By Cartier the first summand has Cartier image $(27/\Delta)dt$ in the rational frame. This identity of whole differentials includes the supersingular principal parts. A single cusp-residue computation would not determine (3) or (5).

## A global linear pole bound at the required precision

Modulo $p^2$ the pair $(N,D_\Phi)$ has representatives with common denominator $\Delta^{C_0p}$ and numerator degrees at most $C_1p$, where $C_0,C_1$ are absolute constants for this fixed family. This assertion concerns reduction modulo $p^2$ over the good affine line; neither a global pole-order bound on the untruncated characteristic-zero Frobenius matrix nor a clearing with constant degree is claimed.

Here is a direct proof. On the anti-invariant affine cohomology of the Weierstrass curve with its branch points removed use the lift $x\mapsto x^p$, $t\mapsto t^p$ and the binomial series for $1/y^\sigma$. This realizes the same proper elliptic $H^1$: the punctures are fixed by $[-1]$, so its anti-invariant part has no additional residue quotient (and $2$ is invertible). Put $P=x^3+tx+1$, $pE=P^\sigma(x^p)-P(x)^p$. This $E$ is integral and its $x,t$ degrees are $O(p)$. The terms for $\Phi(\sigma^*\omega)/p$ and $\Phi(\sigma^*\eta)/p$ are
$$
 \binom{-1/2}{k}p^k\,x^{(i+1)p-1} E^k
             \frac{dx}{2 y^{(2k+1)p}},\qquad i=0,1,\quad k\ge0.
$$
For the second column restore its factor $p$ after the computation. Expand the polynomial numerator in powers of the monic cubic $P$, each coefficient polynomial of $x$-degree $\le2$. This introduces no scalar or discriminant denominator. The powers of $P$ and the resulting $t$-degrees are $O((k+1)p)$. To see both bounds without counting the cost of repeated dense long divisions, introduce $v=P$, replace $x^3$ by $v-tx-1$, and reduce descending $x$-degrees over the polynomial ring in $v,t$. Along each monomial path a replacement lowers $x$-degree and adds at most one to either the $v$-degree or the $t$-degree. The resulting summands have the form $a(x)y^m dx$ with $m$ odd and $|m|=O((k+1)p)$.

For good finite fibres the cohomological reduction loses at most $\lfloor\log_p(C_2(k+1)p)\rfloor$ digits for an absolute constant $C_2$. For negative powers this is [Kedlaya, Lemma 2 and the reduction just before it](https://arxiv.org/pdf/math/0105031). The possible $x^2dx/y$ term at power $-1$ is reduced by $dy=(3x^2+t)\omega$. For positive powers one may use the local-at-infinity argument of his Lemma 3 with the coarse constant above: write $x=v^{-2}$, $y=-v^{-3}\sqrt{1+tv^4+v^6}$. The polar part has length $O((k+1)p)$ and integral coefficients. Its termwise primitive loses at most the displayed logarithm. Odd negative primitive powers $v^{-b}$ for $b\ge3$ are removed successively by a multiple of $x^{(b-3)/2}y$ with unit leading coefficient and integral expansion. The possible last $v^{-1}$ primitive gives the fixed second-kind class $\eta$. The remaining regular differential is a multiple of $\omega$; all these operations respect the same bound. This also proves the needed bound without a sharp positive-power estimate.

These estimates apply uniformly at every Teichmüller lift with good reduction over every unramified extension. They imply the same valuation estimate over $\mathbf Z_p[t,1/\Delta]$: after clearing a power of $\Delta$ and the minimal power of $p$, a nonzero reduction of a polynomial can be detected at a point of $\overline{\mathbf F}_p$ outside the three cusps. For all sufficiently large $p$ and every $k\ge3$, $k-\lfloor\log_p(C_2(k+1)p)\rfloor\ge2$. Hence only $k=0,1,2$ need be retained at this precision, allowing cancellation between these terms. The full divided first column is integral by the preceding Hodge argument. For the second column it suffices even if an individual retained term before restoring $p$ has a denominator.

For completeness the remaining rational reductions have only linearly many discriminant factors. At each negative step, express $a(x)=b(x)P+c(x)P'$ with $\deg c\le2$ by inverting $P'$ modulo the monic cubic. The determinant of this fixed-size system is the discriminant up to a sign, and its inverse uses at most one factor of $\Delta^{-1}$; its numerator $t$-degree increase is bounded absolutely. The reduction step uses $b+2c'/(s-2)$ at denominator $y^{s-2}$ if the original denominator was $y^s$. There are $O(p)$ such steps for the retained $k$. For positive powers one can equivalently reduce the resulting polynomial $x$ powers by subtracting multiples of $d(x^a y)$; this uses rational integer denominators only and at most one additional $t$ in each of $O(p)$ steps. A common denominator for all summands can be their same largest power of $\Delta$, not the product of all terms' denominators. These facts give the asserted pole and degree bounds. If the common numerator after summing had any uncancelled $p$ denominator at precision two, the preceding good-fibre and integrality argument would detect it. Thus integral polynomial representatives exist with these bounds.

## The native numerator from these two entries

Let $g=g_p$, $j_0=(1-\epsilon)/2$ and put $Q=-6N/(gD_\Phi)=Z/g$. In the original marked window $Q=\tau^\epsilon$ through degree $p-3$ by (3). Its leading coefficient at $t^\epsilon$ is one. One therefore has
$$
 I_p=\operatorname{Res}_{0} t^{-p} f(t) Q(t)
       \bigl(1-\epsilon p\log(t^{-\epsilon}Q(t))\bigr)\,dt
                      \pmod{p^2}.                                     \tag{6}
$$
The logarithm through degree $p-4$ (split) or $p-2$ (inert) uses only coefficients supplied by that window. The complete numerator starts in degree two. In particular the term $t^p/p$ of (4) does not affect (6).

Take integral polynomial representatives $n(t),d(t)$ of $-6N/g,D_\Phi$ with their common cleared denominator as above. The scalar $g$ is a unit; equivalently it is obtained from the leading marked Laurent coefficient of $Z$. By the actual centre matrix, $d(0)$ in the split case and $[t]d$ in the inert case are units. In the inert case choose its constant exactly zero, as permitted by the exact centre value; in the split case choose $n(0)=0$. Integral division mod $p^2$ by $d_0=d/t^{j_0}$ is now valid on the marked disk. Normalize the representative of $t^{-\epsilon} n/d$ at zero to have constant one, which it has modulo $p^2$. Set
$$
 \mathscr S_p=t^{-p-j_0}n(t)[1/d_0]_{\le p+1}
 \left(1-\epsilon p[\log(t^{-\epsilon}n/d)]_{\le p-2}\right).        \tag{7}
$$
All coefficients are integral, using positive logarithm indices $<p$. After multiplication by the complete $f$, (7) has exactly the same residue as (6). Its only poles on the $t$ line are at $0,\infty$, with orders at most $p+1$ and $C_3p$, respectively. It thus replaces $S_p^\circ$ in [the fixed-map trace formulas (9)–(11)](../notes/2026-12-08-the-complete-two-digit-heegner-residue-at-one-fixed-two-torsion-target.md) upon taking the prescribed fixed zeros of the auxiliary single-pole functions over $0,\infty$ larger than $(C_3+2)\deg(t)$. Their fixed Riemann–Roch pole order can be increased accordingly. This yields the same bounded-degree top coefficient and the original usual-primary necessary condition; no independent supersingular lift, modular polynomial or independently normalized cusp logarithm is needed.

The source of $N,D_\Phi$ is a fixed elliptic crystalline cohomology group, but (6) uses their **ratio**, the prescribed formal logarithm of its regularized value, and the original marked Heegner map. A trace formula or a nonzero individual eigenvalue of this elliptic crystal does not by itself prove nonvanishing of that coefficient across primes.

## The exact power residue before reduction

In characteristic zero write $m=p-\epsilon$ and $Q=Z/g_p$ in the physical maximal CM frame, so $Q$ has leading term $t^\epsilon$ with coefficient one. Let $h_{B,m}=[\tau^m]L_B(t(\tau))$ for the original centered projected map and differential $dL_B=f(t)\,dt$. Then
$$
       m h_{B,m}=\operatorname{Res}_{P} Q(t)^{1-\epsilon p}\,f(t)\,dt .
                                                                          \tag{8}
$$
Indeed coefficient differentiation and change of local coordinate give $m h_{B,m}=\operatorname{Res}_P\tau^{-m} f(t)\,dt$. In (4) the discrepancy $Q-\tau^\epsilon$ starts at degree $p$, with coefficient $-1/(p g_p)$. Thus $Q/\tau^\epsilon=1+O(t^{p-\epsilon})=1+O(t^m)$ as a formal series over the fraction field. The same estimate holds after raising the ratio to the integer power $1-\epsilon p$, positive or negative. Since $(\tau^\epsilon)^{1-\epsilon p}=\tau^{-m}$ has pole order $m$, the difference $Q^{1-\epsilon p}-\tau^{-m}$ is regular at $P$. Multiplication by the regular original differential changes no residue. This proves the exact identity before any two-digit truncation, without asserting integral coefficients for the uncancelled $t^p/p$ correction. The ordinary residue uses $Q^{1-p}$, and the supersingular residue uses $Q^{p+1}$. Expanding the regular unit $t^{-\epsilon}Q$ in (8) to the required two digits recovers the entire logarithmic correction of (6).