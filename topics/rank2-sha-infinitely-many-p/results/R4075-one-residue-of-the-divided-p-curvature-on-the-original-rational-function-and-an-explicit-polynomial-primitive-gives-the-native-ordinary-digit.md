# R4075 — One residue of the divided p-curvature on the original rational function and an explicit polynomial primitive gives the native ordinary digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-residue-of-the-divided-p-curvature-on-the-original-rational-function-and-an-explicit-polynomial-primitive-gives-the-native-ordinary-digit.md)。以下保留全部证明正文。

# One residue of the divided p-curvature on the original rational function and an explicit polynomial primitive gives the native ordinary digit

On $E:y^2=x^3+225$ retain the actual untranslated $G$, $D$ dual to $\omega$, $c=-1/(p-1)!$, $h=p/\pi$, the geometric CM Frobenius $\Phi=[\pi]$, and the normalized polynomial $\Psi_\pi=1+\pi B$ of the [global affine comparison](../notes/2026-12-14-the-first-global-division-of-the-actual-old-eisenstein-vector-and-a-nonzero-fixed-cartier-image-on-the-original-cm-curve.md). For the coefficient ring at the ordinary split mark use the original normalization over the split CM field. Write $e=p-1$, $w=y^2/225$, and define
$$
        \delta_p G=\frac{cD^pG-hDG}{p},\qquad T=cD^{p-3}x.
$$
The first function is integral on the affine completion off the original primitive poles, because $D^p=\bar h D$ on the reduction and $\bar c=1$. This is the divided difference of the lifted invariant derivative and its ordinary restricted power, not an assertion that the operator is a derivation over characteristic zero.

The difference $T-B$ is constant modulo $p$. Choose the constant $\kappa_p=(T-B)|_{x=0}$ and put
$$
         A_p=\overline{(T-B-\kappa_p)/p}
                            +\frac{\overline B^{\,2}}{2\bar h}.
$$
Then the digit from the actual original second moment is
$$
 \boxed{\displaystyle
  h^2e^2\,M_2/p^2\equiv
      \operatorname{Res}_{O} A_p\,\overline{\delta_pG}\,\omega
                                 \pmod p,\qquad
       \mathcal C(\overline{\delta_pG}\,\omega)=-d\overline G.}         \tag{1}
$$
The residue in (1) is on the single special fiber of the original elliptic curve. There is no translate of $G$ in it. Both occurrences of the curve coordinate in $A_p$ are explicit algebraic operators: $T$ is a divided invariant derivative of $x$ and $B$ is the normalized division polynomial of the true connected CM isogeny.

Indeed $DT=F_p=\!-D^{p-2}x/(p-1)!$ and $\bar F_p=D\bar B$. Thus $\overline{T-B}$ is a $p$th power geometrically. Both polynomials have pole order at most $p-1$ at $O$ and no other poles, so this power is constant. The stated subtraction is integral. The [first derivative residue pairing](../notes/2026-12-14-a-residue-autocorrelation-of-the-actual-first-spectral-derivative-gives-the-entire-old-vector-and-removes-the-frobenius-power-from-every-native-digit.md) computes the function $v$ there as
$$
                    v=\overline{(F_p-DB)/p}
                                  +\bar h^{-1}\bar B\,D\bar B .
$$
It follows that $dA_p=v\omega$. The functions $T$ and $B$ are invariant under the six rotations, hence $A_p$ is a polynomial in $w$. Its degree is $(p-1)/3$ with leading term from $\bar B^2$, so it is a valid primitive in that pairing. The exact completed-zeta expansion of the original source, with $r_U$ labeling its actual poles, gives $\sum_U r_Ux(P+U)=DG(P)$ by differentiating $\sum_U r_UE_1^*(P+U)=-G(P)$ in the holomorphic direction. Consequently
$$
  \sum_U r_U\,\tau_U\!\left(\frac{DF_p-hx}{p}\right)
             =\frac{cD^{p-1}-h}{p}\,DG=\delta_pG
$$
in characteristic zero. This proves the residue identity by the cited pairing. Its individual old Cartier comparison $\mathcal C(\overline{(DF_p-hx)/p}\,\omega)=-x\omega$ commutes with translation. The residues $r_U=t(d)/90$ are fixed by residue Frobenius at the split study mark. Summing gives the second assertion of (1).

There is also a direct global Frobenius homotopy on $G$. Let $P$ denote the unit spectral projector for $L=cD^e/h$. On any ordinary disc $\bar L=\bar P$, and connected averaging gives $PG=G-h^{-1}\Phi^*G$ by the actual distribution relation. Therefore
$$
   H_G=(cD^eG-hG+\Phi^*G)/p
$$
is integral in the completion away from the original old poles, and
$$
        \delta_pG\,\omega=d H_G-h^{-1}(\Phi^*DG)\omega .
$$
Reduction and Cartier, using $\mathcal C(\omega)=\bar h\omega$, again give $-d\overline G$. At each original pole $U$, $\overline{\delta_pG}$ has exact pole order $p+1$ and leading coefficient $r_U$ in any integral parameter with invariant tangent $1$. To see this, differentiation raises the order of its simple pole $p$ times with top coefficient $(-1)^p p!r_U$. The factor $c/p$ makes that coefficient exactly $r_U$, while the term involving $DG$ has order at most two. Dividing the entire integral numerator by $p$ introduces no higher pole. Thus the divided curvature in (1) is genuinely nonzero at every large ordinary prime, with fixed Cartier image and every old top coefficient retained. Its pairing with $A_p$ at the designated origin is a separate scalar.
