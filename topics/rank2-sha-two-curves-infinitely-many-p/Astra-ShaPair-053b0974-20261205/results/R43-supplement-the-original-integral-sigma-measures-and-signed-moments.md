# R43 supplement. The ordinary integral sigma measure of each original signed square root

Let $P=P_d$, $d=137,219$, be the signed integral one-variable factor of the [actual old Jacobi section $J_d$](R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md), and write $P_m=P^{(m)}(0)$. Thus $J_d[m,m]=e_dP_m^2$, $e_{137}=1$, $e_{219}=-1$, and $b_dP(z)=\partial_2^4J_d(z,0)$, where $b_{137}=32640$ and $b_{219}=23040$. Fix a sufficiently large good split prime from R40, exclude the prime divisors of the fixed $b_d$, and keep its actual roots $\pi,\bar\pi$ and $a=a_p(E_1)$. The [all-multiples supplement to R42](R42-supplement-original-digits-on-every-multiple-of-the-ordinary-weight.md) proves
$$
 p^{1+v_p(k)}\mid P_{k(p-1)}\qquad (k\ge1).
$$

**Theorem.** The signs at the divided order are coherent, including when $p\mid k$. With $t=v_p(k)$ and $k_0=k/p^t$,
$$
 \frac{P_{k(p-1)}}{p^{1+t}}\equiv
       k_0a^{k-1}\frac{P_{p-1}}p\pmod p,\qquad k\ge1.                    \tag{1}
$$
In the ordinary formal frame the full fixed Jacobi factor defines a bounded measure on $\mathbb Z_p$ whose mass on $\mathbb Z_p^\times$ is exactly zero. Its Mellin series on those units has a simple zero modulo $p$ at the augmentation precisely when the original quadratic digit $s_d$ is nonzero.

## Integral source and coefficient ring

Use $E_1:y^2=x^3-x$, $\omega=dx/(2y)$, $t=-x/y$, and $z=z_E(t)=t+\cdots$ for its formal logarithm. Theorem 1.3 of Mazur, Stein and Tate, *Computation of $p$-adic heights and log convergence* (the Mazur–Tate ordinary sigma theorem), gives for good ordinary $p\ge5$ a unique pair consisting of an odd $\sigma_p(t)=t+\cdots\in t\mathbb Z_p[[t]]$ and $c\in\mathbb Z_p$ such that $-D^2\log\sigma_p=x+c$ for $D=d/\omega$. The Gaussian automorphism $[i](x,y)=(-x,iy)$ is defined over $\mathbb Z_p$ at the chosen split place, sends $t$ to $it$, and pulls $\omega$ back to $i\omega$. Therefore $i^{-1}\sigma_p(it)$ is another integral odd series with leading coefficient 1, satisfying the same equation with constant $-c$. Uniqueness gives $c=0$. Over $\mathbb Q_p((t))$ the formal complex Weierstrass expansion $\sigma(z_E(t))$ also solves this equation and is normalized odd with first term $t$. The quotient of two such solutions has logarithm affine in $z$, and oddness of the solutions and their normalization make the quotient 1. Thus $\sigma(z_E(t))=\sigma_p(t)$ integrally. [Mazur–Stein–Tate, §1.1, Theorem 1.3](https://bpb-us-e1.wpmucdn.com/sites.harvard.edu/dist/a/189/files/2023/01/Computation-of-p-Adic-Heights-and-Log-Convergence.pdf)

R42's $U$ satisfies $U(z)^2/\sigma(z)^2=\wp(z)=x$, by the sigma addition formula at $T$ with $\wp(T)=0$ and the leading term at zero. The square root $s(t)=x(t)^{-1/2}$ with leading term $t$ belongs to $t\mathbb Z_p[[t]]$ since $x(t)t^2\in1+t\mathbb Z_p[[t]]$ and $2$ is a unit. It follows that $U(z_E(t))=\sigma_p(t)/s(t)\in\mathbb Z_p[[t]]^\times$.

In $J_d$ every Gaussian integral linear substitution on logarithms is addition of the corresponding integral CM endomorphisms on the two formal groups. Hence the finite sum of the functions $U U$ with the original integer coefficients $\xi_y$ is integral in both formal parameters. The invariant derivation $d/\omega$ preserves the integral power-series ring, as $\omega/dt$ is a unit. Apply it four times in the second variable, set that parameter to zero and divide by the fixed $p$-unit $b_d$. We obtain $\widehat P(t)=P(z_E(t))\in\mathbb Z_p[[t]]$.

Put $W=W(\overline{\mathbb F}_p)$, the ring of integers of the completed maximal unramified extension of $\mathbb Q_p$. Choose the ordinary formal isomorphism $\iota:\widehat{\mathbb G}_m\to\widehat E_1$ over $W$ with $z_E(\iota(X))=\Omega\log(1+X)$, where $\Omega=\iota'(0)\in W^\times$. This is the inverse of the isomorphism in Bannai–Kobayashi, §3.1, immediately following Proposition 3.1, for a split CM prime of good reduction. Their measure correspondence, in one variable, gives a bounded $W$-valued measure $\mu$ with
$$
 \int_{\mathbb Z_p}(1+X)^x\,d\mu(x)=\widehat P(\iota(X)),\qquad
 M_j:=\int_{\mathbb Z_p}x^j\,d\mu(x)=\Omega^j P_j .                        \tag{2}
$$
The moment identity follows by applying $((1+X)d/dX)^j$ at zero. The same construction applies to $U$ with moments $\Omega^j u_j$. [Bannai–Kobayashi, *Algebraic theta functions and the $p$-adic interpolation of Eisenstein–Kronecker numbers*, §3.1, Proposition 3.1 and the paragraph following it](https://arxiv.org/pdf/math/0610163)

## Unit mass and the signed residue

Let $h=p-1$ and $m_r=hp^r$. On $\mathbb Z_p^\times$, $x^{m_r}\equiv1\bmod p^{r+1}$ uniformly, while on $p\mathbb Z_p$ it is divisible by $p^{m_r}$. Thus $x^{m_r}$ converges uniformly to $1_{\mathbb Z_p^\times}$. Since $\mu$ is integral and bounded, the difference between $M_{m_r}$ and $\mu(\mathbb Z_p^\times)$ lies in $p^{\min(r+1,m_r)}W$. By (2), the all-multiples divisibility and $\Omega\in W^\times$, $M_{m_r}\in p^{1+r}W$. Letting $r$ tend to infinity proves $\mu(\mathbb Z_p^\times)=0$. Also $P(0)=0$, so both $\mu(\mathbb Z_p)$ and $\mu(p\mathbb Z_p)$ are zero.

For a unit $x$, write $x^h=1+p q(x)$. Uniformly on those units the binomial expansion gives
$$
 \frac{x^{hk}-1}{p^{1+t}}\equiv k_0 q(x)\pmod p .
$$
Indeed the term of degree $j\ge2$ before division has order at least $t+j-v_p(j)\ge t+2$. On $p\mathbb Z_p$ the raw power has order $hk\ge t+2$. The vanishing of the unit mass now gives
$$
 \frac{M_{hk}}{p^{1+t}}\equiv k_0\int_{\mathbb Z_p^\times}q(x)\,d\mu(x)
                \equiv k_0\frac{M_h}{p}\pmod {pW}.                         \tag{3}
$$
Finally $x^{h+4}\equiv x^4\bmod p$ everywhere on $\mathbb Z_p$. Taking these two moments of the measure of $U$ and using $u_4=2$, $u_{h+4}\equiv a u_4$ from R42 shows $\Omega^{-h}\equiv a\bmod pW$. Substitute (2) into (3) to get (1). Its two sides are ordinary rational integers after division, and reduction of $\mathbb Z_p$ in $W/p$ is injective.

More explicitly put $\ell(x)=\log\langle x\rangle/\log(1+p)$ and
$$
 {\cal M}_{d,p}(S)=\int_{\mathbb Z_p^\times}(1+S)^{\ell(x)}\,d\mu(x)
                  \in S W[[S]] .
$$
Here $q(x)\equiv h\,\ell(x)\bmod p$. Therefore
$$
 h\,{\cal M}_{d,p}'(0)\equiv\Omega^hP_{p-1}/p\pmod{pW},\qquad
 2a\bar\pi\,s_d\equiv-e_d(P_{p-1}/p)^2\pmod p .
$$
All factors outside the square are units. These equalities give the stated simple-zero criterion. As a finite torsion consequence, $\sum_{\zeta^p=1}\widehat P(\iota(\zeta-1))=p\,\mu(p\mathbb Z_p)=0$ exactly, by the character projector and bounded convergence in the ramified extension. The specializations here are of the integral formal section. These results supply the signs and a unit-mass identity at each good split prime. They leave the horizontal nonvanishing of the specified linear Mellin coefficients open.