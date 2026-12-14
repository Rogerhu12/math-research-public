# R4543 — Half-loss for a fixed second-kind Fermat primitive and rational residue approximants to the entire original inert derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-half-loss-for-a-fixed-second-kind-fermat-primitive-and-rational-residue-approximants-to-the-entire-original-inert-derivative.md)。以下保留全部证明正文。

# Half-loss for a fixed second-kind Fermat primitive and rational residue approximants to the entire original inert derivative

Fix $q=19$ or $37$. Write $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ with the original orientation, and let $p$ be a sufficiently large inert prime. We construct rational numbers $L_k=L_k(q,p)$ for every $k\ge1$ such that
$$
 v_p\left(L_k-
 \frac{288\deg\Phi}{qc_M}\frac{\log_p\gamma}{p^2\delta^2} B'_q(0)\right)
                 \ \ge\ \left\lfloor\frac{k-1}{2}\right\rfloor.       \tag{1}
$$
Here $B'_q(0)$ is the original signed derivative for the Fermat cubic, $\gamma$ its norm-one wild generator, and all the maps and period factors are those of the [proper trace formula](../notes/2026-12-14-a-single-fixed-proper-modular-parametrization-traces-the-true-inert-fermat-differential-to-its-original-rubin-derivative.md). A strict inequality $v_p(L_k)<\lfloor(k-1)/2\rfloor$ proves nonvanishing and the resulting finiteness of the entire usual primary for the original curve. Every nonzero derivative is eventually detected. The formula at $k=1$ below uses at most two regular jets at each supersingular point for the fixed modular maps. No nonvanishing as $p$ varies is assumed or obtained.

## Rational approximants to the differential

Use the fixed compact modular curve $X=X_0(N)$ and the actual overconvergent differential $\alpha=\mathcal H_{q,p}\,dQ/(p\delta Q)$ of the proper trace formula. Choose $X_0(27)$ itself as the target elliptic quotient with the cusp $\infty$ as origin $O$. In Fermat coordinates $E_0:y^2=x^3+C$, $C=-432$, take $\omega=dx/(2y)$. Any fixed rational change of differential is accounted for by $\pi^*\omega=c_M f_0\,dQ/Q$. Write $\pi_d:X\to E_0$ for the three degeneracies, $e_1=q$, $e_q=-a_q(f_0)$, $e_{q^2}=1$, and $\Phi=\sum e_d\pi_d$ in the group law. Only the cusps can map to $O$ under a $\pi_d$. The model follows also from the [conductor-27 identification](https://www.lmfdb.org/knowledge/show/ec.q.27.a3.top).

Let $A=E_{p-1}$ be the rational Eisenstein lift of the Hasse invariant with leading Fourier coefficient one, and put
$$
 d_k=(p^2-1)p^{k-1},\qquad M_k=2(p+1)p^{k-1}.
$$
In formula (5) of the [two-branch construction](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md), combine the two insertions within each convolution, writing $a,b$ for the elements in its first and second theta sums. Replace the doubly depleted insertion
$$
 \mathbf1_{p\nmid Na\,Nb}\frac{\log_p(b\bar a/(\bar b a))}{p\delta}
 \quad\text{by}\quad
 h_k(a,b)=\frac{(b\bar a)^{d_k}-(\bar b a)^{d_k}}{p d_k\delta}.
$$
Use the full old color difference and retain $M(F,H)=-FH+3(F^{9\mid}H+FH^{9\mid})$, the multiplier $36/\delta$, $\Pi_1(U_q+1)$ and the final $[3q]$ of that formula. The restricted $9\mid$ sums use the actual elements divisible by $3$, including their power in $h_k$. Denote the resulting form by $J_k$. Both monomials factor into two classical harmonic CM theta series, each of weight $1+d_k$ and fixed tame level: a power of $\bar a$ gives a holomorphic series after renaming the conjugate lattice variable. Since $6\mid d_k$, all unit choices and central finite characters agree. The old extractions, dilations and coefficient projections act at a bounded level independent of $k,p$, enlarged once as needed. Thus $J_k$ is a cusp form of weight $2+2d_k$. The old difference divided by $\delta$ and the antisymmetric power difference divided by $\delta$ are both rational. The operations used here preserve rational Fourier coefficients.

On $p$-units, put $w=b\bar a$. Then $\bar w^{d_k}=1\bmod p^k$ and $d_k\log_p(w/\bar w)\in p^k\mathcal O_{K_p}$. The exponential series gives $h_k\equiv\log_p(w/\bar w)/(p\delta)\bmod p^k$. If either norm is a nonunit both powers have valuation at least $d_k$, and $v_p(pd_k)=k$. Thus the same congruence holds for the depleted insertion at every pair of indices. In particular $J_k$ is integral at $p$. Since $A^{M_k}=1\bmod p^k$ at the Tate curve, the differential
$$
                       \alpha_k=(J_k/A^{M_k})\,dQ/Q
$$
has the same Fourier expansion as $\alpha$ modulo $p^k$. The quotient denotes a weight-two form under Kodaira–Spencer. At every cusp it is holomorphic. Its poles belong to the actual characteristic-zero divisor $Z(A)$.

There is an integral estimate on the curve behind this congruence. On the smooth proper integral model, $J_{k+1}-A^{M_{k+1}-M_k}J_k$ is an integral section divisible by $p^k$. This follows from the integral $q$-expansion principle, since its Fourier coefficients are all divisible by $p^k$ and the geometric special fibre is connected. One can equivalently check divisibility successively on that fibre at the smooth Tate cusp. Work away from the fixed exceptional primes for the tame model. The reduced Hasse zero divisor is simple on this modular curve (the tame level containing $\Gamma_0(27)$ removes elliptic stabilizers modulo the centre). Hensel lifting identifies each geometric supersingular point with exactly one zero of $A$, in its unramified residue disc. On its formal completion use an integral parameter $t$ vanishing at this actual lift. The Laurent coefficients of $\alpha_{k+1}-\alpha_k$ are all in $p^k\mathcal O$, with pole order at most $M_{k+1}$. No choice of torsion centre on $E_0$ enters this estimate.

## A primitive with explicit coefficient valuations

Set $\xi=x\omega$ on $E_0$ and $\eta_X=\sum_d e_d\pi_d^*\xi$. This is of the second kind; its class is $\Phi^*[\xi]$ since addition on an elliptic curve is primitive on $H^1$. At $O$ choose the integral parameter $u$ with
$$
 y=-u^{-3},\qquad x=u^{-2}(1-Cu^6)^{1/3},\qquad
 \omega=(1-Cu^6)^{-2/3}\,du .
$$
The choice with $u\sim-x/y$ is unique. A primitive of $\xi$ without constant term is
$$
 I(u)=-u^{-1}+\sum_{j\ge1}
       \frac{C^j(1/3)_j}{j!(6j-1)}u^{6j-1}.                           \tag{2}
$$
If $b=v_p(6j-1)$, its indicated coefficient has valuation at least $-\lceil b/2\rceil$. Indeed for each $m=p^i$ the progression $3l+1$, $0\le l<j$, contains at least $\lfloor j/m\rfloor$ multiples of $m$. For even $i\le b$, $m\equiv1\bmod6$, the least residue of $j$ is $(5m+1)/6$, and the root $(m-1)/3$ occurs in this last partial block. Summing over $i$ proves $v_p((1/3)_j/j!)\ge\lfloor b/2\rfloor$. It follows by integral substitution $u=u(t)\in t\mathcal O[[t]]$ that the regular series in (2) has $t^n$ coefficient of valuation at least
$$
                -\left\lceil\lfloor\log_p n\rfloor/2\right\rceil
                        \qquad(n\ge1).                                 \tag{3}
$$

The same bound holds for a primitive centered at any section $P$ with reduction different from $O$. To see this without a Frobenius estimate for arbitrary primitives, take $s_P=(y-y(P))/(x-x(P))$, with $x,y$ in the variable near $O$. The addition formula and invariant differentiation give
$$
                  \tau_P^*\xi=\xi-ds_P,\qquad
                         s_P=-u^{-1}+\mathcal O[[u]] .
$$
Indeed $D s_P=2x+x(P)-s_P^2$, $D=d/\omega$. Thus $I-s_P$ is regular with the same bound, and subtracting its constant fixes the centred primitive. At a zero $Z$ of $A$ use these primitives at $P=\pi_d(Z)$, with $u=u(\pi_d(Z+t)-P)$ in local notation, and sum with coefficients $e_d$. Write $B_Z$ for the resulting primitive of $\eta_X$ with $B_Z(Z)=0$. At every cusp $c$ where $\eta_X$ has a pole take a meromorphic primitive $B_c$ of its principal part with any regular primitive of the remainder. Only finitely many negative coefficients of $B_c$ will enter and these have bounded denominators at the fixed tame cusps, independently of $p$. For example they are the principal parts of $-1/u(\pi_d)$ at those branches with $\pi_d(c)=O$.

## An anchored residue pairing

Define a sum over geometric points with the indicated poles, counting all Galois conjugates:
$$
       L_k=\sum_{Z\in Z(A)}\operatorname{Res}_{Z}(B_Z\alpha_k)
             +\sum_c\operatorname{Res}_c(B_c\alpha_k).                  \tag{4}
$$
Every summand uses only finitely many coefficients. At $Z$ the primitive with prescribed constant is a formal series over the field of the actual algebraic zero; at a cusp its constant cannot change the answer. This construction commutes with Galois, so $L_k\in\mathbf Q$. The individual forms $\alpha_k$ can have nonzero residues. The anchors in (4) handle them before any cohomological comparison.

By (3), the pole-order bound and coefficientwise divisibility proved above give
$$
 v_p(L_{k+1}-L_k)\ \ge\
 k-\left\lceil\lfloor\log_p M_{k+1}\rfloor/2\right\rceil
 =\lfloor(k-1)/2\rfloor .                                              \tag{5}
$$
Here $M_{k+1}=2(p+1)p^k$ is between $p^{k+1}$ and $p^{k+2}$. The fixed cusp terms satisfy the stronger bound $k$ outside a fixed set of primes.

We justify passage to the proper cup product. On the $p$-adically completed ordinary integral open the forms $\alpha_k$ converge by the integral section estimate. Their limit equals $\alpha$: compare Fourier expansions and use injectivity on the completed ordinary ring, after clearing any fixed $p$-denominator of the given bounded section on the ordinary affinoid. At an end labelled by $Z$ this comparison also holds in the $p$-adic completion of $\mathcal O[[t]][t^{-1}]$. Indeed reduction on the ordinary open followed by restriction to the punctured formal neighbourhood gives this map modulo every $p^j$, and the Laurent expansion of an overconvergent restriction induces the same map on completion. For the coefficient of $t^{-n-1}dt$ let $l$ be the first index with $M_l\ge n+1$. For $l\ge2$ that coefficient is divisible by $p^{l-1}$ uniformly in all approximants and in their limit. Since $l-1\ge\log_p n-O(1)$, (3) gives valuation tending to infinity uniformly for the tail of the residue pairing. The coefficientwise limit therefore commutes with the residue sum. This argument uses neither uniform convergence of the approximants on a fixed strict neighbourhood nor a primitive estimate inferred from the slope of proper $H^1$.

For the actual overconvergent form $\alpha$ the supersingular annular residues are individually zero by the cited proper trace theorem. Thus the limit in (4) is its proper de Rham pairing with $[\eta_X]$, oriented by $\operatorname{Res}_O(I\omega)=-1$. Explicitly, take discs about the indicated cusps and supersingular points, and their wide-open complement. On a boundary annulus use the residue of the disc primitive times $\alpha$. Constants in the primitive pair with zero residues. An exact change $dF$ in $\alpha$ contributes $-\sum\operatorname{Res}(F\eta_X)=0$ by integration by parts and the residue theorem on the complement. Equivalently split a residue-free $\alpha$ there by subtracting the differential of its negative Laurent primitive at each end in the Čech–de Rham complex; the boundary term is precisely the displayed residue. At a cusp this gives the ordinary meromorphic principal-part formula. The annular residues are evaluated with the disc parameter orientation. The actual overconvergent Laurent series and the disc primitives converge on the overlap, and the uniform tail estimate identifies this formula with the algebraic approximations. The projection formula and the trace of $\alpha$ now give (1), with the plus sign from the negative scalar of the trace formula and the pairing $-1$ on $E_0$.

## The first digit on the special fibre

Write $g_p=C^j(1/3)_j/j!$ for $j=(p+1)/6$, a $p$-unit. In exponents at most $M_1-1=2p+1$, the only term of (2) that can contribute to $pB_Z\bmod p$ is the term of degree $p$: the next multiple $2p$ is outside the congruence class $5\bmod6$. Translation and the integral corrections above preserve this calculation. Put $u_{d,z}=u(\pi_d(-)-\pi_d(z))$ at each geometric supersingular point $z$ on the special fibre. We obtain
$$
 pL_1\equiv g_p\sum_{z}\sum_d e_d\,
   \operatorname{Res}_z\left(u_{d,z}^p\,\bar\alpha_1\right)
 =g_p\sum_z\sum_d e_d
   \left(\operatorname{Res}_z\left(u_{d,z}\,\mathcal C\bar\alpha_1\right)\right)^p
 \pmod p .                                                             \tag{6}
$$
The bar denotes reduction of the integral meromorphic presentation, and $\mathcal C$ is absolute Cartier. The cusp terms of $pL_1$ vanish modulo $p$. Each $\mathcal C\bar\alpha_1$ has pole order at most three. Formula (6) therefore uses only the first and second local coefficients of the fixed degeneracy maps. By (1) and (5) it gives the original signed derivative's residue with the unit $288\deg\Phi\,\log_p\gamma/(q c_M p\delta^2)$.

There is also an algebraic verification that the anchors in (6) introduce no hidden scalar. The residue of $\bar\alpha_1$ at each $z$ is zero, since restriction of the completed ordinary congruence modulo $p$ gives the residue of the true annular differential. The same holds after Cartier. In characteristic $p$ put
$$
 F_p=y\sum_{j=1,4,\ldots,(p-3)/2} a_j x^j,\qquad
 a_1=\frac{1}{2C},\qquad
 a_{j+3}=-\frac{(2j+3)a_j}{2(j+3)C}.
$$
Since $d(yx^j)/\omega=(2j+3)x^{j+2}+2jCx^{j-1}$, one has $dF_p=\omega$ and $F_p$ has just one pole, of order $p$, at $O$. At each $z$, the first two positive Taylor coefficients of $F_p\circ\pi_d$ agree with those of $u_{d,z}$: $\omega=(1+O(u^6))du$ in the translated parameter. The constants pair with zero residue. Consequently one can replace $u_{d,z}$ by $F_p\circ\pi_d$ in the last sum of (6), and then transfer the sum by the residue theorem to the fixed cusps over $O$, with a minus sign. There is no change of the old character or the study-prime marking in this transfer. It checks the first digit and does not give an upper bound for $v_p(B'_q(0))$ as $p$ varies.
