# R1544. Whole-period second-order conditions on a closed ruled band with a genuine first bend

**Status: proved** for the periodic, separated-support perturbations specified below. The two numerical runs at the end explore particular speeds on the twelvefold spherical indicatrix.

## The closed material input

Use the band of Ghomi–Qiu–Raffaelli–Zhang, *Nonrigidity of smooth tight surfaces*, §§2.1–2.3, Proposition 2.1. Here $s$ is spherical arclength with period $L$, $B(s)$ the binormal indicatrix, $N=B'$, $T=N\times B$, $T'=\kappa N$, $N'=-\kappa T-B$. The smooth positive periodic speed $v$ satisfies $\oint vT\,ds=0$ and $\oint \kappa'/\sqrt v\,ds=0$. Thus $\alpha'=vT$ and $\omega'=\kappa'/(2\sqrt v)$ admit periodic primitives. Set
$$
X=\alpha+uN,\quad w=v-\kappa u,\quad c=\sqrt v/u-\omega,\quad a=1/\sqrt v,\quad x=c+\omega.
$$
Choose a band with $u=1/(a x)>0$, away from $u=0$, and closed leaves for every $c$ in its material interval. For a nonzero smooth compact profile $\phi(c)$ the authors' bending field is
$$
Y_\phi=pT+qB,\qquad p=-\frac{u}{2\sqrt v}\phi',\qquad
q=u\phi-\frac{w}{2\sqrt v}\phi'.
$$
It has zero linearized strain in all three components. For their closed embedded extension take two nonzero profiles $\phi_A,\phi_B$ in disjoint compact leaf intervals. For sufficiently small $\epsilon\ne0$, the actual closed embedding $F_0=X+\epsilon Y_A$ has induced metric $g_\epsilon=I_X+\epsilon^2I_{Y_A}$. The field $Y_B$ is an infinitesimal bending of $F_0$ because the supports of the two differentiated fields are disjoint. Its compact support and nonzero derivative exclude an ambient rigid field. Its flux may be chosen nonzero by the authors' Proposition 2.3. This gives a genuine first direction on the changed metric.

The following necessary conditions are local in the *transverse* coordinate and use the whole longitudinal period. They hold whenever $F_0=X$ and the first velocity is $Y_\phi$ on one full annular neighborhood of the support, with open leaf collars on its two sides. Other parts of the closed surface may change at first and second order. Assume the existence of a spatially smooth periodic second field $Z$ with
$$
\langle F_{0,i},Z_j\rangle+\langle F_{0,j},Z_i\rangle=-2\langle Y_i,Y_j\rangle .
$$
In particular this follows from a twice differentiable isometric path in spatial $C^1$. The proof below can be read for $Z$ of spatial class $C^1$ because all leaf integrations that move derivatives to known coefficients are periodic integrations by parts. The endpoint argument differentiates the explicit integrals of the smooth first profile after the unknown constant-of-integration terms disappear.

## From three physical equations to one identity on every true leaf

Write $Z=PT+QB+hN$ and introduce $f$ by $Q=uf+wP/u$. Since $X_u=N$ and $X_s=wT-uB$, the $uu$ and $su$ equations give
$$
h_u=-|Y_u|^2,\qquad P=\frac{u}{2v}(u^2 f_u-h_s-2Y_s\cdot Y_u).
$$
The $ss$ equation is $u^2 f_s=|Y_s|^2-w_sP+(u-\kappa w)h$. Put $\ell=uw_s/(2v)$. Direct differentiation of $u=\sqrt v/(c+\omega)$ gives $\partial_s u|_c=\ell$. With $D=\partial_s|_c=\partial_s|_u+\ell\partial_u$ the result is
$$
u^2 Df=|DY|^2+\ell Dh+(u-\kappa w)h .
$$
Indeed the extra two $\ell^2$ terms combine to $\ell^2(|Y_u|^2+h_u)=0$. Integrate over one period. Since $\ell/u^2=-D(1/u)$,
$$
0=\oint \left(|DY|^2/u^2+L_c h\right)ds,\qquad
L_c=(a(c+\omega))''+(1+\kappa^2)a(c+\omega)-\kappa(c+\omega)^2 .
\tag{1}
$$
Here and below primes on coefficients of $L_c$ denote derivatives in $s$ holding $c$ fixed.

On either open collar $Y=0$ and $h=H_\pm(s)$ by the $uu$ equation. Equation (1) makes $\oint L_c H_\pm\,ds=0$ for all $c$ in that collar. The expression is a polynomial of degree at most two, so each identity holds for *every* $c$. Crossing the support along a ruling gives $H_+-H_-=\pm J_\phi$, where $J_\phi(s)=\int |Y_u|^2du$ uses increasing $u$ and the sign depends on collar order. Consequently
$$
\oint L_c J_\phi\,ds=0\quad\hbox{as a polynomial in }c. \tag{2}
$$
Unknown second-order motion in either exterior collar has canceled.

## Exact reduction to two profile moments

Let $M_j=\int c^j(\phi'')^2dc$ for $j=0,1,2$, $A_1=\int(\phi')^2dc$, and set
$$
m=M_1/M_0,\qquad \sigma=M_2/M_0-m^2+2A_1/M_0>0,\qquad z=a\kappa-\omega .
$$
A direct evaluation gives
$$
J_\phi=\frac{M_0}{4}\left(a+\frac{(z-m)^2+\sigma}{a}\right)>0 \quad\hbox{at every }s. \tag{3}
$$
For verification, $p_u=(x\phi''-\phi')/(2\sqrt v)$, $q_u=\phi-x\phi'+x^2\phi''/2-\kappa p_u$ and $|du/dc|=\sqrt v/x^2$. With $F=\phi''-\phi'/x$ and $G=\phi/x-\phi'+x\phi''/2$, integration by parts gives
$$
\int F^2=M_0,\quad \int FG=(M_1+\omega M_0)/2,\quad
\int G^2=(M_2+2\omega M_1+\omega^2 M_0)/4+A_1/2 .
$$
For example $\int (\phi'^2)'/x=\int\phi'^2/x^2$, $\int\phi\phi''/x=-\int\phi'^2/x+\int\phi\phi'/x^2$, and $\int x\phi'\phi''=-A_1/2$. These identities and $\int(\phi^2/x)'=0$ yield the three displayed formulas on expansion. Substitution into $\int\sqrt v\{F^2/(4v)+(G-\kappa F/(2\sqrt v))^2\}\,dc$ proves (3).

Write $L_c=\sum_{i=0}^2 l_i(s)c^i$. Define
$$
(U_0,U_1,U_2)=(a+z^2/a,-2z/a,1/a),\qquad
M_{ij}=\oint l_i U_j\,ds\quad(0\le i,j\le2).
$$
Equation (2) is exactly $M(1,m,m^2+\sigma)^\mathsf T=0$. A nonsingular matrix rules out such a second field. The pair of moments has a simple realization within the available leaf interval. If $\psi$ is any fixed nonzero even smooth compact profile, then $\phi(c)=b\,\psi((c-m)/d)$ has the indicated center and $\sigma=d^2[\operatorname{Var}_{(\psi'')^2}(y)+2\int(\psi')^2/\int(\psi'')^2]$. Choosing the scale realizes any positive $\sigma$ whose resulting support fits. Multiplying by $b\ne0$ changes only the overall strength.

## A quartic condition at *both* support edges

Define the same real, degree-at-most-four polynomial for all profiles on this base:
$$
4P(c)=\oint L_c\,[a+(z-c)^2/a]\,ds
=(1,c,c^2)\,M\,(1,c,c^2)^\mathsf T. \tag{4}
$$
Let $e_-<e_+$ be the extreme points of the nonzero smooth profile's support. Both must be multiple roots of $P$ unless $P\equiv0$. Thus the only other possibility is $P(c)=\lambda(c-e_-)^2(c-e_+)^2$ with a real nonzero $\lambda$.

Here are the endpoint estimates. Fix either exterior collar and subtract its $H_\pm$ from $h$ in (1). The polynomial identity on that collar permits this subtraction everywhere. Use the inward parameter $r=|c-e_\pm|$. From $h_u=-|Y_u|^2$, the remainder is a signed integral from the edge of $|du/dc|\,|Y_u|^2$. This density is a smooth quadratic form in $\phi,\phi',\phi''$ on a compact leaf neighborhood. The coefficient of $(\phi'')^2$ is $[a+(z-c)^2/a]/4$, by the same unintegrated $p_u,q_u$ formulas. The term $|DY|^2/u^2$ in (1) is a smooth quadratic form in $\phi,\phi'$ because $Dc=0$. Differentiate (1) in the inward parameter. The only endpoint term proportional to $(\phi'')^2$ has coefficient $\pm P(c)$. A derivative of $L_c$ on the integrated term contributes an integral of the same quadratic density with smooth bounded coefficients.

Let $G(r)=\int_0^r|\phi''|^2\,dr$. Flatness at the edge gives $|\phi'|\le\sqrt{rG}$, $|\phi|\le r^{3/2}\sqrt G$. On a sufficiently short fixed neighborhood the differentiated balance and Cauchy–Schwarz imply
$$
|P(c)|G'\le C\{\sqrt{rGG'}+G\}. \tag{5}
$$
The quadratic terms without $\phi''$ are bounded by $CrG$, the terms linear in $\phi''$ by $C\sqrt{rGG'}$, and the bounded integral by $CG$. If $P(e)\ne0$, or if $P$ has a simple zero at $e$, then $|P(c)|\ge c_* r$ for $0<r<r_0$. Young's inequality in (5) gives $rG'\le C'G$. For $0<b<r$, integration yields $G(r)\le(r/b)^{C'}G(b)$. Since $G(b)$ vanishes to all orders at $0$, $G$ must vanish on the neighborhood. This contradicts the definition of the extreme support point. Two distinct repeated real roots use up all four degrees.

There is also a strict geometric range for the two profile moments,
$$
e_-<m<e_+,\qquad 0<\sigma<(m-e_-)(e_+-m). \tag{6}
$$
For the upper bound set $j=\phi'$. Its integral vanishes. On the interval $[e_-,e_+]$ the Legendre spectral inequality is $\int(c-e_-)(e_+-c)(j')^2\ge2\int j^2$. Affinely transforming to $[-1,1]$ and expanding in the Legendre polynomials proves this from eigenvalues $n(n+1)$ and absence of the constant component. Equality requires an affine $j$, which cannot be a nonzero smooth profile derivative flat at the two ends. Rearranging yields (6).

For comparison, on the original unbent $X$ itself an entire straight ruling with both endpoints held fixed cannot change in any isometric embedding: its length equals its endpoint distance. For the changed $F_0$ its ruling length strictly exceeds its unchanged endpoint distance by (3) for the nonzero $A$ profile. This eliminates that straight-segment argument. The $uu$ part of the second-order equations on $F_0$ even has an explicit fixed-exterior correction. Put $C(s)=J_B/J_A$, $H_u=C|(Y_A)_u|^2-|(Y_B)_u|^2$ and take the primitive zero at the first endpoint. It is zero at the other endpoint as well. Then $Z=HN-(C/\epsilon)Y_A$ solves the $uu$ equation since $N\cdot (Y_A)_u=0$. The full necessary conditions (2), (4) and (6) come from the coupled system. They do not establish a continuation across the band.

## A five-scalar reconstruction of the full periodic second-order equation on the active annulus

Equation (1) can be tested for every leaf without an unknown field over the annulus. Use the increasing $c$ direction from its left exterior collar. Since $h_c=|du/dc|\,|Y_u|^2$, its derivative is $a(1+\kappa^2)F^2/4-\kappa FG+G^2/a$. At fixed $s$, primes in the following three identities denote $c$ derivatives:
$$
\begin{aligned}
F^2&=(\phi'')^2-(\phi'^2/x)',\\
FG&=x(\phi'')^2/2+(\phi\phi'/x-3\phi'^2/4)',\\
G^2&=x^2(\phi'')^2/4+\phi'^2/2+(-\phi^2/x+\phi\phi'-x\phi'^2/2)' .
\end{aligned}
$$
They follow by the product rule and $x'=1$. Put $p_*=\phi'$ and define the three cumulative real variables $y$ by their zero values on the left collar and
$$
y'=\big((p_*')^2,\ c(p_*')^2,\ c^2(p_*')^2+2p_*^2\big)^\mathsf T .
$$
Write $r(c)=(1,c,c^2)$ as a row and $U=(U_0,U_1,U_2)$ as before. Then
$$
h=H_-(s)+Uy/4+\mathcal B,\quad
\mathcal B=-\frac{a(1+\kappa^2)p_*^2}{4x}
-\kappa(\phi p_*/x-3p_*^2/4)
+\frac1a(-\phi^2/x+\phi p_*-x p_*^2/2).
$$
All remaining coefficient functions are known from one period of the base. Specifically let
$$
\mathcal Q(c,\phi,p_*)=\oint[|D Y_\phi|^2/u^2+L_c\mathcal B]\,ds .
$$
This is homogeneous quadratic in the displayed values $\phi,p_*$, since $Dc=0$. Equation (1) on *all* leaves becomes the single scalar condition
$$
\mathcal Q(c,\phi,p_*)+r(c)M y/4=0. \tag{7}
$$
The unknown $H_-$ cancels by its open-collar polynomial identity. With $\phi'=p_*$, the differential form of (7) is the quadratic equation for $q_*=p_*'$,
$$
P(c)q_*^2+\mathcal Q_{p_*}q_*+
\mathcal Q_c+\mathcal Q_\phi p_*+r'(c)My/4+(r(c)M)_2p_*^2/2=0,
$$
where the last subscript is column 2 in zero-based indexing. Together with the equations for $y'$ and $\phi'$, this involves five scalar states. A smooth solution with zero data on the left collar satisfies (7) by integration even at a degenerate quadratic coefficient. Division by $P$ at an edge is unnecessary.

Conversely, suppose a smooth compactly supported profile on the annulus satisfies (7) on every leaf. Choose $H_-=0$ and form the displayed $h$. At fixed $c$ integrate the right side of
$$
Df=[|DY|^2+\ell Dh+(u-\kappa w)h]/u^2
$$
from one fixed longitudinal basepoint with initial value $f=0$. Equation (7) makes its full integral zero. This gives a smooth single-valued periodic $f$. Return to $(s,u)$ and calculate $P$ and $Q$ of the second field from the two displayed reconstruction formulas preceding (1). The equivalences used to derive (1) then verify the three second-order metric equations at every point of this entire annulus. The reconstructed $Z$ vanishes on the left collar. Its right trace is determined by the construction. Matching that trace to the surrounding closed surface, constructing a nonzero solution of (7) for a particular base, and continuing it past second order are separate problems.

## The twelvefold model and the two original diagnostic runs

Take the paper's explicit spherical curve with $q=12$. Write $\theta$ for its plane angle parameter, $\tau=q\theta$, $r=1+\sin\tau/q$, $p_0=1+2\cos\tau$, $h_0=1+r^2$, and $D=\cos^2\tau+r^2 h_0p_0^2$. Its spherical parametrization is $B=(\beta,1)/\sqrt{h_0}$ where $\beta=r(\cos(\theta+2\sin\tau/q),\sin(\theta+2\sin\tau/q))$. Then $ds/d\tau=\sqrt D/(q h_0)$ and
$$
\kappa=(h_0/D)^{3/2}[2\cos^2\tau\, p_0+r q\sin\tau+r^2p_0^3].
$$
These follow by differentiating the parametrization and using $\det(B,B_\theta,B_{\theta\theta})/|B_\theta|^3$ for signed geodesic curvature with the stated frame. Use the new periodic speeds
$$
W=1-\cos\tau+\tfrac14\cos2\tau,\quad
v_0=h_0W/r^2,\qquad a=v_0^{-1/2}(1+b\cos n\tau+d\sin n\tau),\qquad b^2+d^2<1 .
$$
The twelvefold rotation cancels the horizontal part of $\oint vT\,ds$. The vertical part is proportional to the integral of $Wp_0/(1+b\cos n\tau+d\sin n\tau)^2$. For $n\ge4$ this is identically zero throughout the disk. Indeed $Wp_0$ has degree three and mean zero, and the reciprocal squared factor is $2\pi/n$-periodic. The other closure condition is linear in $(b,d)$, with coefficients $\int\kappa_\tau v_0^{-1/2}(1,\cos n\tau,\sin n\tau)d\tau$. Thus the intersection of its zero line with the positivity disk gives a real one-parameter family satisfying both period equations whenever nonempty. The speeds are independent of the unspecified smooth cutoff used for existence in the authors' proof.

The original [source](../scripts/20261210-gqrz-periodic/gqr_periodic.py) has 4518 bytes, Git blob e335f47a4a933f56db37008551bba11256e6428d, SHA-256 8a3b266429deafdd1c1caace95f691aaf3b0741ab08348a5d8cf20d42a8609c9. Native run 48458194021 used Python 3.12, NumPy 2.2.6 and SciPy 1.15.3, with TEST_MODE low and high, GLOBAL_RETURN set to the matching mode-return.json. The two jobs actually pulled 02:39:17Z and 02:39:18Z on 2026-12-10 at 3fa666fdba2ee7024eef871c6a87ce4e0fd8e7b7 with three governing README comparisons unchanged. They sampled 129 locations along each positivity chord at grids 4096 and 8192, then audited the candidates selected on the finer grid independently at 16384. The per-job original records are:

| Modes | Job | Artifact | Complete return bytes | SHA-256 |
|---|---|---|---:|---|
| 1–6 | 148851578139 | 16360750287 | 82028 | cf84ee59fd332510b37525533ce79456bf54c4916401e3b17746b16e698acb47 |
| 7–12 | 148851578563 | 16360337639 | 147078 | c20507c9f23350ebc77ef67ee370c33cc970b50ac57bcda0fd29d558a4545c33 |

The candidate counts for $n=1,\ldots,12$ were $0,0,0,24,38,31,39,28,29,24,19,28$. For $n\ge4$ the sign brackets in the frozen code select sample locations according to floating-point quadrature of the identically zero vertical integral. They have no interpretation as isolated roots or an exhaustive sampling of the positive line segment. The original $260$ selected matrices had lowest singular values from $.0041475840$ to $.738648203$ after the program's row and column normalizations. The determinants had both signs for each $4\le n\le12$. These are numerical diagnostics of the matrix on selected speed inputs. They supply no directed nonvanishing certificate, no compatible profile and no common-metric second-order path. The scalar called sampled center diameter is a quadrature observation only. An exact movie whose first field or unbent leaf collars differ from these hypotheses remains open. Whole closed embedding bounds, all-time reach and macroscopic motion for the changed input remain open.

The source construction and closed extensions are from Ghomi, Qiu, Raffaelli and Zhang, *Nonrigidity of smooth tight surfaces* (2026), Theorem 1.1 and §§2.1–2.5, [arXiv:2611.17269](https://arxiv.org/abs/2611.17269). The paper constructs isometric pairs and uncountably many embeddings and leaves continuous flexibility open.
