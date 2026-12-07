# A fixed weight $(2,1,1)$ tensor containing the rank-two curve and two rank-one curves

Let $K=\mathbf Q(\sqrt{-3})$. Write $A_j:y^2=x^3+17^j$ and let $\psi_j$ denote its ideals-normalized CM character, including $\psi_0$ for $y^2=x^3+1$. Fix the prime and phase conventions of [the six-sigma toric calculation](2026-12-07-the-degree-fourteen-six-sigma-section-and-the-definite-discriminant-seventeen-test.md). Then $\kappa=\psi_1/\psi_0$ has order six, $\kappa^c=\kappa^{-1}$, and $\psi_j=\psi_0\kappa^j$. On a principal ideal $(d)$ prime to $6\cdot17$, $\kappa((d))=\widetilde d^{-48}$, with $\widetilde d$ the fixed multiplicative lift at the inert prime $17$. In particular $\kappa^3$ is the quadratic character of $\mathbf Q(\sqrt{17})$ composed with the ideal norm. This follows by raising $d^{18}\in\mathbf F_{17}^{\times}$ to the eighth power.

## The four finite factors

Put $\xi((d))=s_\delta(d)\widetilde d^{9}$ and $\eta=\kappa/\xi$, where $s_\delta$ is the residue sign at $\delta=\sqrt{-3}$. The two signs at $-1$ cancel and the exponents kill the cubic roots of unity, so these define ideal characters. Since conjugation on the residue field raises to the seventeenth power,
$$
 \xi^c/\xi=\kappa^3,\qquad \eta^c/\eta=\kappa .
$$
Hence $g=\theta_\xi$ and $h=\theta_\eta$ are cuspidal, their nebentypes multiply to $1$, and we may take $f$ to be the rational newform of $A_0$. On restricting the induced Artin representations to $G_K$, choose the original or conjugate characters in the two weight-one slots. Multiplying by $\psi_0$ gives the following exact list. Inducing each character back to $\mathbf Q$ accounts for all eight dimensions of the tensor.
 
| $g$ | $h$ | CM curve |
|---|---|---|
| $\xi$ | $\eta$ | $A_1$ |
| $\xi$ | $\eta^c$ | $A_2$ |
| $\xi^c$ | $\eta$ | $A_4$ |
| $\xi^c$ | $\eta^c$ | $A_5$ |

The respective rational ranks are $2,1,1,0$. For $A_1$ see [R294](../results/R294-jzero-exact-rank-two-by-rational-three-isogeny.md). For the other three, the models are [10404.g2](https://www.lmfdb.org/EllipticCurve/Q/10404/g/2), [10404.j2](https://www.lmfdb.org/EllipticCurve/Q/10404/j/2), and [10404.h2](https://www.lmfdb.org/EllipticCurve/Q/10404/h/2). The rank-one generators are $(-4,15)$ and $(42,397)$. The first two complex functional equations have sign $-1$. The third model has the exact nonzero rational modular-symbol value $L(A_5,1)/\Omega^+_{A_5}=6$, with the real period of the displayed minimal model.

Here is an elementary bound certifying that the derivatives of the two sign-minus curves really are nonzero. Write $c=2\pi/102$ and $E_1(x)=\int_x^\infty e^{-t}dt/t$. The central Mellin integral gives $L'(A_j,1)/2=\sum a_n E_1(cn)/n$. For $n\le99$ the negative pairs $(n,a_n)$ are

- $j=2$: $(7,-1),(19,-1),(25,-5),(31,-7),(37,-1),(49,-6),(61,-1),(73,-10),(79,-4),(91,-5),(97,-19)$.
- $j=4$: $(13,-7),(19,-7),(25,-5),(43,-13),(61,-13),(73,-10),(79,-4),(91,-35)$.

These lists follow by using $a_\ell=-\sum_{x\bmod\ell}(\frac{x^3+17^j}{\ell})$ at good primes, $a_2=a_3=a_{17}=0$, multiplicativity and the good-prime recurrence $a_{\ell^r}=a_\ell a_{\ell^{r-1}}-\ell a_{\ell^{r-2}}$. Since $1/17<c<1/16$, the absolute negative contribution through $99$ is bounded by $17\sum_{a_n<0}|a_n|/n^2<1.47$ for each list. The absolute tail is at most $34e^{-100/17}/(100(1-e^{-1/17}))<0.02$, by $|a_n|/n\le d(n)/\sqrt n\le2$ and $E_1(x)\le e^{-x}/x$. The first term exceeds $\log16-1>1.77$ by integrating $(1-t)/t$ between $c$ and $1$. Both derivatives are positive. The elliptic-curve rank-one theorem gives the finiteness of their usual Tate–Shafarevich groups.

## Both cyclotomic first derivatives

At a sufficiently large good split prime $p$, write $K_j(t,z)$ for the Katz germ at $\psi_j$ in its interpolation CM type, with logarithmic cyclotomic and anticyclotomic coordinates $t,z$. All four use compatible embeddings and coordinates. A nonzero change of scale in either coordinate makes no difference to the following orders. On the two odd-sign branches,
$$
 K_2(t,z)=tB_2(t,z),\qquad K_4(t,z)=tB_4(t,z),
 \qquad B_2(0,0)B_4(0,0)\ne0.
$$
The divisibilities follow from the sign-minus anticyclotomic vanishing of Agboola–Howard. For strict nonvanishing at the trivial character use Rubin's CM rank-one formula. For $\nu=\psi_j$ the complementary Katz value at $\nu^c$ is a nonzero period multiple of the square of the logarithm of a non-torsion point. Rubin's formula for the logarithm of the elliptic-unit class $\kappa_A$ makes that class nonzero. The ordinary rational Selmer space is one-dimensional by the analytic rank-one theorem, so $\kappa_A$ is a nonzero scalar multiple of the point class. Its cyclotomic self-height is nonzero by Bertrand: the anticyclotomic self-height vanishes for a rational point, and the CM height of a non-torsion point is nonzero. Rubin's height formula now identifies this nonzero quantity with $(1-\alpha_p^{-1})^{-2} B_j(0,0)L_p(\nu^c)$, up to the fixed coordinate normalization. The good Euler factors are nonzero by the Weil bound. See [Bertolini–Darmon–Prasanna, Theorem 1 and (1.2)–(1.3)](https://dept.math.lsa.umich.edu/~kartikp/research/bdp2.pdf) and [Agboola–Howard, introduction and Appendix A, Theorem A.1 and Lemmas A.2, A.4](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf).

## Local branches and central normalization

Restrict to primes splitting completely in the fixed field cut out by the projective representations of $g,h$ and in $K$, omitting the finitely many bad primes. This set has positive Chebotarev density. Both weight-one roots are then double. Betina–Dimitrov, Proposition 3.2, give the completed local ring of the $K$-CM locus as $\Lambda\times_k\Lambda$ over $k=\overline{\mathbf Q}_p$, $\Lambda=k[[X]]$. The induced characters on the two components are $\xi\lambda$ and $\xi^c\lambda$ for the universal single-place character $\lambda$, and the same statement holds with $\eta$. Put $C=\lambda\lambda^c$, $A=\lambda/\lambda^c$, in logarithmic weight coordinates; $C$ is cyclotomic. Let $u,v$ be the weights measured from one. Label the branch choices by $\epsilon,\epsilon'\in\{1,-1\}$. After relabeling the two summands in the induced representation by their finite characters, a summand in slot $a\in\{1,-1\}$ of $g$ deforms by $\lambda^u$ if $a\epsilon=1$ and by $(\lambda^c)^u$ otherwise. The analogous rule for $h$ uses $b\epsilon'$.

The central twist $C^{-(u+v)/2}$ therefore gives the four twists $\psi_j C^t A^{z_j}$ with an independent common displacement $t$ and
$$
 (z_1,z_2,z_4,z_5)
 =\tfrac12(\epsilon u+\epsilon'v,\ \epsilon u-\epsilon'v,\
             -\epsilon u+\epsilon'v,\ -\epsilon u-\epsilon'v).
$$
All logarithmic coordinates here mean germs at the fixed character. The determinant twist is the standard self-dual normalization of the tensor. Reversing the conventions for both universal characters replaces the coordinates by their negatives. Allowing $f$ to vary in its $\psi_0$ CM branch by weight $w$ adds $w/2$ to each $z_j$ after centering. In particular none of the CM branch changes interchanges $t$ with an anticyclotomic weight.

The completed tensor product of the two CM local rings has presentation $k[[u_+,u_-,v_+,v_-]]/(u_+u_-,v_+v_-)$. An extra independent $t$ simply adjoins one variable. Its four restrictions agree on each common axis. On the common face $v=0$, for instance, the full germ in $(t,u)$ agrees across the two $h$ branches, but the displayed inputs there already coincide term for term. The four mixed $u_{\pm}v_{\pm}$ terms are independent in this local ring. These statements use a quotient of the full Hecke algebra and do not impose any regularity of a period-normalized triple-product functional on that algebra. In the $g$ slot even the full ring is four copies of $\Lambda$ meeting only at the origin, by the biquadratic case of Betina–Dimitrov, Theorem B. The other two branches have CM by $K'=\mathbf Q(\sqrt{-51})$. On $K\mathbf Q(\sqrt{17})$ the character $\kappa^3$ is trivial. Over $\mathbf Q(\sqrt{17})$ the ranks of $A_1,A_2$ are therefore respectively $2+1=3$ and $1+0=1$, by quadratic descent using the twists $A_4,A_5$. See [Betina–Dimitrov, Theorem B and Proposition 3.2](https://arxiv.org/pdf/1907.09422).

## A shared second derivative, with its remaining factor

Form the product $H=\prod_{j=1,2,4,5}K_j(t,z_j)$ of the four indicated Katz germs. Its second normal derivative on the self-dual slice is exactly
$$
 \left.\partial_t^2 H\right|_{t=0}
 =2 B_2(0,z_2) B_4(0,z_4) K_5(0,z_5) K_1(0,z_1).
$$
In particular the first three factors on the right are units at the central character. For $K_1$, the anticyclotomic restriction is a unit times the square of the original six-sigma germ $G_p$, by [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md). It vanishes to order at least two there. The cyclotomic restriction has order at least two by the usual Selmer lower bound in the algebraic $p$-adic leading-term theorem and the CM main conjecture; its rational Mordell–Weil rank is two. Thus $K_1(t,z)$ belongs to $(t,z)^2$. Writing $Q_1(t,z)$ for its degree-two term, the degree-four term of $H$ is
$$
 t^2B_2(0,0)B_4(0,0)K_5(0,0)\,Q_1(t,z_1).
$$
In particular the $t^2u^2$ coefficient is a nonzero scalar times $G'_p(0)^2$. Multiplication of $H$ by any analytic unit changes this lowest potential term only by that unit's value at the origin. These assertions concern the explicitly defined four-Katz product. A further comparison would have to evaluate this coefficient independently or identify a suitable genuine automorphic functional with specified periods and test vectors that evaluates it. The branch ring only identifies restrictions that already agree on their common face.

## The irregular point regulator

Darmon–Lauder–Rotger first apply one chosen local elliptic logarithm to each of two equivariant point vectors, then project their exterior product to $\operatorname{Ad}^0(g)$. The nonclassical generalized-eigenform comparison concerns this specific regulator. For any fixed $\overline{\mathbf Q}$-isogeny $\phi:E\to E'$ and rational points $P,Q$ on $E$, fix invariant differentials. For every Galois conjugate $\sigma\phi$ there is a scalar $c_\sigma$ with
$$
 \log_{E'}((\sigma\phi)(P))=c_\sigma\log_E(P),\qquad
 \log_{E'}((\sigma\phi)(Q))=c_\sigma\log_E(Q).
$$
This follows by pullback of the invariant differential and functoriality of the group logarithm. When the two equivariant vectors are assembled by the same finite orbit coefficients, their localized vectors are consequently proportional and their exterior product is zero. This applies both to two rational points in a single one-dimensional Artin constituent and to their images under the fixed sextic-twist isomorphism carrying $A_1$ to $A_5$. The mixed anticyclotomic height on the original two rational points uses a different pairing. See [Darmon–Lauder–Rotger, §3.2, (12)–(13)](https://web.mat.upc.edu/victor.rotger/docs/DLR5%2B6.pdf) and [the mixed-height calculation](2026-12-07-the-eisenstein-mixed-height-on-the-two-marked-rational-points.md).

Darmon–Lauder–Rotger also compute a different component in the same rank pattern as the present tensor. For the curve 1288b and their irregular weight-one data with multiplicities $(0,2,1,1)$, their numerical projection has a nonzero coefficient on the classical form $g(q)$. They report a similar observation for 1909a. Their two examples with multiplicities $(1,1,1,1)$ gave zero to the calculated precision. They present the construction of a nonvanishing rank-four Selmer class as a prospective application. The classical coefficient is a separate possible arithmetic input from the nonclassical adjoint regulator. Its relationship to the coefficient $[t^2u^2]H$ above, and its nonvanishing for infinitely many primes of this fixed tensor, remain unproved. See [Darmon–Lauder–Rotger, Examples 3.5 and 3.9, in particular the conclusion of Example 3.9](https://people.maths.ox.ac.uk/lauder/papers/DLR5.pdf).

Rohit Kumar's [2026 Duke dissertation record](https://dukespace.lib.duke.edu/items/cac8d19f-d066-4070-ba51-12c72e0ef9cf) distinguishes a CM leading-term comparison and a proportionality for two theta series induced from an unramified cubic character. The [author's seminar statement](https://artsandsciences.fsu.edu/event/irregular-elliptic-stark-conjecture-cm-theta-series) formulates the dimension-two input using the equivariant Mordell–Weil space. The present $K$ has class number one and the displayed finite characters are ramified. This note uses no theorem from that dissertation: its PDF was not independently retrieved, and these abstracts do not specify the scalar in its proportionality statement. The pointwise equivalence of [R1227](../results/R1227-the-original-anticyclotomic-derivative-detects-whole-primary-finiteness.md) still requires nonvanishing of the original derivative at infinitely many distinct primes.
