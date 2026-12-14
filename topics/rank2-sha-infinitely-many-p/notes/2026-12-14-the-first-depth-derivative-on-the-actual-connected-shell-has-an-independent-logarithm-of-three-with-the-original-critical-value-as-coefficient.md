# The first depth derivative on the actual connected shell has an independent logarithm of three with the original critical value as coefficient

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $G$ be the original conductor-ninety rational source. At a sufficiently large split prime choose the connected generator $\pi$, put $e=p-1$, and write $D=d/dz$ for the invariant derivative. For $T\in E[\pi]$ set $L_T=D^eG(T)/e!$ and $L_p=L_O$. For every $b\ge1$ use the actual rational kernel and residues
$$
 K_b=\frac{\pi^{be}x^{p^be/2}}{\Psi_{\pi^b}^{\,e}},\qquad
 R_b(T)=\frac1e\operatorname{Res}_T (DG)K_b\,dz .
$$
Here $\Psi_\alpha=\sigma(\alpha z)/\sigma(z)^{N\alpha}$ on the physical lattice. The first depth variation on the *fixed* nonzero first layer exists:
$$
 \mathcal M_p=\lim_{b\to\infty}p^{-b}
       \sum_{T\in E[\pi]\setminus\{O\}}\big(R_b(T)-L_T\big).
$$
Let $\mathcal U$ be the $\overline{\mathbf Q}$-span of the $p$-adic logarithms of global algebraic units, for the distinguished embedding in $\mathbf C_p$. Then
$$
 \mathcal M_p\equiv
     -\frac{e}{4}\left(\frac{\pi^{p}}{t(\pi)}-1\right)
                   L_p\log_p3\pmod{\overline{\mathbf Q}+\mathcal U}.   \tag{1}
$$
Here $t$ is the finite old character in the original CM distribution formula. The class of $\log_p3$ is nonzero in this quotient. In particular $\mathcal M_p$ is transcendental for every sufficiently large split $p$. Formula (1) recovers the original algebraic critical value, including its full marked valuation, as the unique coefficient of this class. The estimate required for the usual-primary implication is $v_\pi(L_p)\le3$.

[Kernel and full-depth residue identity](2026-12-13-the-nonzero-connected-kernel-alone-reads-the-original-critical-value-at-arbitrary-depth-and-the-entire-old-remainder-has-one-exponential-denominator.md). [Physical source, critical value and usual-primary implication](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md).

## The ordinary sigma unit and its values at the first layer

Put $t_0=-x/y$ and $w=x^{-1/2}=t_0+\cdots$ on the formal group. The ordinary Mazur–Tate sigma for our differential equals the formal equianharmonic sigma, expressed in $t_0$. Indeed the integral odd normalized ordinary sigma and the constant $c$ in $-D^2\log\sigma=x+c$ are unique. Pullback by the order-three automorphism multiplies $t_0$ by a primitive cube root $\omega$ and $x$ by $\omega^{-2}$. After division by the leading scalar this gives another integral normalized solution with constant $\omega^2 c$, so $c=0$. The odd normalized formal solution is then the classical series in the elliptic logarithm. Integrality of $w/t_0$ follows from the equation and the formal square root at an odd prime. Thus
$$
                 B=\sigma/w\in1+t_0\mathbf Z_p[[t_0]]
$$
is an analytic principal unit at every connected division point. The division identities, which hold as power series at the origin, hold on this entire open disk. At $T\ne O$ in the first layer, differentiation of $\sigma([\pi]Z)=\Psi_\pi(Z)\sigma(Z)^p$ gives
$$
               B(T)^{2p}=\frac{\pi^2 x(T)^p}{(D\Psi_\pi(T))^2}.       \tag{2}
$$
In particular all the values $B(T)$ at this layer are algebraic.

[Mazur, Stein and Tate, *Computation of $p$-adic heights and log convergence*, Theorem 1.3](https://ems.press/books/dms/254/5044).

We claim $3^{1/4}B(T)$ is a global unit for any algebraic choice of the fourth root. Formula (2) and the integral sigma prove valuation zero above the marked prime, where all conjugate first-layer points are formal. At any other place the isogeny $[\pi]$ has étale kernel on a good model, using potential good reduction at the old places. Write $x=u_v^2x'+r_v$ and normalize $v(\ell)=1$. The point $T$ has order $p$ in the reduction, including at the opposite place above $p$. The product
$$
    \Psi_\pi=\pi\prod_{S\in(E[\pi]\setminus\{O\})/\pm}(x-x(S))
$$
has derivative of valuation $p\,v(u_v)$ at $T$. In good coordinates the differences for $S\ne\pm T$ are units, and the derivative of $x'$ at $T$ is a unit because $T$ is distinct from its negative. The coordinate changes contribute $p-1$ factors of $u_v$ from the full polynomial's power of $u_v$, and one additional factor from the invariant derivative. With $U=(0,15)$, $x(T)=x(T)-x(U)$ has valuation $2v(u_v)$ away from three. At three the two nonzero points $\pm U$ of the connected degree-three kernel have good formal parameter of valuation $1/4$, by factoring the formal isogeny with derivative $\sqrt{-3}$. Hence $v(x(T))=2v(u_v)-1/2$ there. In (2) the factors $u_v$ cancel, giving $v(B(T))=-1/4$ at three and zero at every other place. At places above the conjugate characteristic-zero embedding of $K$ the same calculation exchanges $\pi$ and $\bar\pi$.

Furthermore $\prod_{T\ne O}B(T)^{2p}$ belongs to $K^\times$ by (2) and Galois permutation of the whole layer. Its fourth power multiplied by $3^{2pe}$ is a unit of the imaginary quadratic field $K$. It is a root of unity. Thus
$$
               \sum_{T\ne O}\log_pB(T)=-\frac e4\log_p3.              \tag{3}
$$

## Expansion of the genuine residues

At $T$ use a flat local parameter $u$ on $Y=Z-T$ and put $S(u)=\sigma(u)/u$. Since $[\pi^b]T=O$, the exact local expression for the rational kernel is
$$
       K_b(T+Y)=u^{-e}\,B(T+Y)^{p^be}\,S(\pi^b u)^{-e}.
$$
Only coefficients through degree $e-1$ enter the residue. The second unit factor is $1+O_p(p^{6b})$ in these jets by equianharmonic symmetry. For fixed $p,T$ the first unit factor is
$1+p^be\log B(T+Y)+O_{p,T}(p^{2b})$ in the same truncated algebra. This follows by using the convergent logarithm of the constant principal unit and the formal logarithm of the remaining unipotent jet. A possible torsion part of the constant is killed for all large $b$. Consequently
$$
 \lim_b p^{-b}(R_b(T)-L_T)
 = [u^{e-1}](DG)(T+Y)\log B(T+Y)
 =eL_T\log_pB(T)+A_T,\qquad A_T\in\overline{\mathbf Q}.             \tag{4}
$$
For the last assertion $D\log w$ is rational and $D^2\log\sigma=-x$. The only remaining constant derivative is $(D\log\sigma)(T)$. Choose the integer $n=1+p$, so $[n]T=T$ and $\Psi_n(T)\ne0$. Logarithmic differentiation of the multiplication identity gives $D\log\Psi_n(T)=(n-n^2)D\log\sigma(T)$. The quotient for even $n$ is also a rational division function by the classical integer multiplication law. This proves algebraicity of every positive-order coefficient of the logarithm in (4).

The old distribution law $\sum_{T\in E[\pi]}G(Z+T)=(\pi/t(\pi))G([\pi]Z)$ gives $\sum_{T\ne O}L_T=(\pi^{p}/t(\pi)-1)L_p$. Substituting $\log B(T)=-\log_p3/4+\log_p(3^{1/4}B(T))$ in (4) now proves (1). The Euler product for the absolutely convergent original $L(\bar\psi^p,p)$ shows $L_p\ne0$ for $p>2$. The other factor in (1) is a marked unit.

## Independence of the nonunit coefficient

For any finite list of global units choose a multiplicative basis modulo torsion of the group generated by the list and $3$. The marked values are local units, and a local unit with zero logarithm is torsion. The valuation at a place above three makes $3$ independent of the global-unit subgroup. The logarithms of a rational basis, together with $1$, are independent over $\overline{\mathbf Q}$ by the $p$-adic analytic subgroup theorem applied to $\mathbf G_a\times\mathbf G_m^r$. Indeed a sufficiently divisible power of the multiplicative tuple and a nonzero additive coordinate give a Zariski-dense cyclic subgroup of this product: independence gives the full torus projection and there is no nontrivial algebraic homomorphism from a torus to $\mathbf G_a$. The analytic subgroup theorem excludes an algebraic tangent hyperplane containing the resulting logarithm. Taking the union over finite lists proves the asserted independence. This last argument applies solely to algebraic coefficients. It gives no uniform upper bound on the marked valuation of the coefficient in (1).

[Fuchs and Pham, *The $p$-adic analytic subgroup theorem revisited*](https://arxiv.org/abs/1502.00768).
