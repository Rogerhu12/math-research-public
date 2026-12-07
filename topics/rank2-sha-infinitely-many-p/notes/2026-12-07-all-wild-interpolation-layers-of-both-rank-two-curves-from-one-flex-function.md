# Both rank-two anticyclotomic leading coefficients from finite moments of one local flex function

Let $K=\mathbf Q(\sqrt{-3})$, $E_*:y^2=x^3+1$ and $E_j:y^2=x^3+37^j$ for $j=1,3,5$. Take a sufficiently large prime $p\equiv-1\bmod222$ and the inert anticyclotomic tower in [the full integral-depth criterion](2026-12-07-the-full-second-anticyclotomic-elliptic-unit-at-every-integral-depth.md). The first two curves have rank two. The last has a unit signed Rubin function for the stated sufficiently large primes. Use compatible period and local choices below for the three positive-sign functions $\mathscr L_j$. Let $R_j=\mathscr L_j/\mathscr L_5$. For $j=1,3$, $R_j\in t^2\mathcal O[[t]]$ and $[t^2]R_j\ne0$ implies finiteness of the full usual $\Sha(E_j/\mathbf Q)[p^\infty]$.

## Transporting the local factor at every wild conductor

Fix $r=37^{1/6}>0$ in the complex embedding. It has an embedding into $\mathbf Q_p$: cubing is bijective on the residue units, $(37/p)=(p/37)=(-1/37)=1$, and the roots are simple. Fix the corresponding prime. The maps $\iota_j(x,y)=(x/r^{2j},y/r^{3j})$ are integral isomorphisms $E_j\to E_*$ over $\mathbf Z_p$, with $\iota_j^*\eta_* = r^j\eta_j$. Use a common Betti generator transported by these maps over $\mathbf C$, giving $\Omega_j=r^{-j}\Omega_*$. At $p$ use $v_{+,j}=\iota_j^*v_{+,*}$ on the contravariant lattice $T_j^\vee(1)$. The integral local isomorphism respects the complete tower, dual exponential and the signed submodules defined by the vanishing of the opposite-parity functionals. The scalar of $\exp^*v_{+,j}$ in the basis $\eta_j$ is $r^j$ times its scalar in the base-curve frame. Thus $\delta_{\chi^{-1},j}(v_{+,j})=r^j\delta_{\chi^{-1},*}(v_{+,*})$ for every interpolating $\chi$. The product $\Omega_5\delta_5/(\Omega_j\delta_j)$ is one, after taking the specified embeddings of the algebraic period ratios. [Burungale–Kobayashi–Ota, (2.5), (2.8), (2.9), (3.3), Definition 3.13 and Lemma 3.14](https://doi.org/10.1017/S147474802300021X) now give
$$
 R_j(\chi)=
 \frac{L_{p\mathfrak f}(\overline{\varphi_j\chi},1)}
      {L_{p\mathfrak f}(\overline{\varphi_5\chi},1)}.                \tag{1}
$$
The denominator is nonzero for every positive-branch $\chi$ in (1). A different original integral signed basis changes $R_j$ by an Iwasawa unit and its first possible coefficient by the augmentation of that unit.

## Keeping the original tame markers and every wild phase

For $\chi$ primitive of conductor $p^m$ in (1), use the finite **ideal** character $\chi((a))$ on a principal ideal prime to $p$. Let $\theta$ be the resulting character of $(\mathcal O_K/p^m)^\times$ with $\theta(a)=\chi((a))$. This fixes the Artin-map convention once in both sums. Let $f=2\sqrt{-3}\,37$ and $\mathfrak f=(f)$. With [the original ideal-character convention and its conductor lattice](2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md), put $T_b=\Omega_* b/f$, $A_m=\Omega_*/p^m$ in $\mathbf C/\Omega_*\mathcal O_K$, transported by the fixed $p$-adic embedding, and $w_j(b)=\overline{\varphi_j((b))/b}$. The latter is the finite factor of the conjugated Hecke series; equivalently it is the weight giving the original residues $-w_j(b)$ at $T_b$. Fix $c_{j,X}$ as in [the order-$74$ source](2026-12-07-three-exact-kronecker-functions-on-the-original-order-seventy-four-marks.md), with $c_{j,X}=-w_j(X+R_3)^{-1}$ and $R_3=(0,1)$, using $w_j$ on torsion labels. Write $\bar c_{j,X}$ for complex conjugation, equal to the Teichmüller lift of $c_{j,X}^p$. Define
$$
 N_j(\theta)=\sum_{a\in(\mathcal O_K/p^m)^\times}\theta(a)^{-1}
              \sum_X\bar c_{j,X}\frac{1}{x(X+[a]A_m)}.
 \qquad R_j(\chi)=\frac{N_j(\theta)}{N_5(\theta)}.                 \tag{2}
$$

To verify (2), group the principal-ideal series for $L_{p\mathfrak f}(\overline{\varphi_j\chi},s)$ by residue modulo $fp^m$ for $\operatorname{Re}s$ large and continue to $s=1$. Each lattice class equals the completed weight-one Kronecker value at its torsion point with the common scalar $\Omega_* /(6fp^m)$. This follows by scaling the lattice sum $\sum \bar a/|a|^{2s}$; the factor six is the number of units. Equivalently use the [completed Eisenstein–Kronecker normalization](https://doi.org/10.24033/asens.2119) at weight one. Write the mixed residue uniquely as $p^m b+fa$ modulo $fp^m$. The remaining finite factors outside the double sum are $w_j(p)^m\theta(f)^{-1}$. Here $w_j(p)=-1$ for all three curves: Frobenius squared at a good supersingular inert rational prime is $[-p]$, so $\varphi_j((p))=-p$. These constants cancel between the two absolutely specified markings. The remaining tame sum is $\sum_b w_j(b)\mathcal E_1^*(P+T_b)$. Its poles have residues $-w_j(b)$ at $P=T_b$. Pair $T_b=X\pm R_3$; at the centre $a_{R_3}=0$ and the difference of the two zeta slopes is $-2/x(P+X)$. With $w_j(X+R_3)=-\bar c_{j,X}$ this gives exactly $2\sum_X\bar c_{j,X}/x(P+X)$. Any constant choice would also vanish in the primitive wild sum. In particular the rank-zero denominator uses its actual tame column.

## The degree-two shift in the finite Fourier transform

Keep the [same normalized Coleman function](2026-12-07-the-second-finite-flex-integral-from-one-fixed-coleman-function.md)
$$
 H(P)=\tfrac12(E^{\rm col}_{2,1}(P-R_3)-E^{\rm col}_{2,1}(P+R_3)),
 \qquad D^2H=1/x .
$$
Let $\mu_{H_X}$ be the Schneider–Teitelbaum locally $K_p$-analytic distribution whose transform is $Y\mapsto H(X+P(Y))$, and write $\mu_j=\sum_X\bar c_{j,X}\mu_{H_X}$. The ST period is $\varpi$ for the same strict parameter, and evaluation at $A_m$ gives a primitive additive character $\Psi_m(v)$ of $\mathcal O_K/p^m$. Twice applying $D$ multiplies by $\varpi^2v^2$ inside the transform. For the complete primitive multiplicative Gauss sum $\tau(\theta^{-1})=\sum_{a}\theta(a)^{-1}\Psi_m(a)$, finite additive orthogonality gives
$$
 N_j(\theta)=\varpi^2\tau(\theta^{-1})
                  \int_{\mathcal O_{K_p}^\times}\theta(v)v^2\,d\mu_j(v).
                                                                    \tag{3}
$$
Indeed the transform over $a$ is $\theta(v)\tau(\theta^{-1})$ on units and zero on nonunits, by primitivity. Thus the quotient of the two moments in (3) equals (1) with no surviving conductor-dependent comparison factor. The test includes the factor $v^2$ from the two derivatives. It does not identify a global elliptic-dilogarithm class with a class for the elliptic-curve Tate module.

In particular put $a_i=2i-1$, $b_i=\zeta_{p^{a_i}}-1$, $P_i(t)=\Phi_{p^{a_i}}(1+t)$ and choose the original positive-branch character $\chi_i(\gamma)=1+b_i$. Insert (2) into the integral interpolation formula of the full-depth criterion. For every $s\ge1$ it gives the actual leading coefficient modulo $p^s$:
$$
 [t^2]R_j\equiv
 \sum_{i=1}^{s}\operatorname{Tr}
 \left(\frac{-p^i N_j(\theta_i)}
 {b_i^3 P'_i(b_i)\prod_{l<i}P_l(b_i)\,N_5(\theta_i)}\right)
 \pmod {p^s}.                                                       \tag{4}
$$
The trace is from adjoining $b_i$ to the unramified coefficient field. A nonzero full sum for any $s$ is sufficient. The locally constant tests in (3) are legitimate for the ST transform. The function $\log(v/\bar v)$ depends on the other embedding of $K_p$, so direct integration of its square against a locally $K_p$-analytic distribution needs a separate extension argument. No simultaneous horizontal nonvanishing of (4) is established here.