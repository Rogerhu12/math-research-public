# The ordinary native digit from special-fibre data and two CM divisions of square-root degree

Fix a sufficiently large ordinary split prime in the notation of [the single opposite-isogeny trace](2026-12-10-the-first-ordinary-logarithmic-digit-as-an-unweighted-trace-on-the-single-opposite-p-isogeny.md). In particular $p=\pi\bar\pi$ with $[\pi]$ equal to geometric $p$-power Frobenius on the reduction of $E_1:y^2=x^3+1$ (the endomorphism inducing arithmetic Frobenius on its geometric points), $\phi=[\bar\pi]$, and $C=\sigma^{90} R$ is the original coefficient-225 section. Write $d=90$, $D=d/\omega$, $s(P)=C_{\bar\pi}(P)$ for the true opposite-ray value, $B(P)=D^2\psi_\phi(P)/(2D\psi_\phi(P))$, and $\kappa=\eta_{\pi,C}/\bar\pi$. All operations in the final formula below are in characteristic $p$. The earlier trace uses the integral Fermat quotient of $B(P)$. Here a finite integration by parts removes that quotient completely.

The opposite kernel with its zero removed is a single orbit under $\mathbf F_p^\times$. Its quotient $\mathcal A$ by the geometric $\mu_6$ has size $m=(p-1)/6$. Let $G=\mathbf F_p^\times/\mu_6$ act by the scalar group of the opposite kernel. For two CM endomorphisms $a,b\in\mathcal O_K$ of norms prime to $p$ assume the residue of $a/b$ in $G$ is a generator $u$. For a point $P$ representing an element of $\mathcal A$, put
$$
              Y(P)=\frac1m\sum_{i=0}^{m-1} i\,s([u]^iP).
                                                                        \tag{1}
$$
Both $s$ and $Y$ are invariant under $\mu_6$. Since $\sum_{\mathcal A} s=0$ by the zero mass of the original target on the units, one has $Y([u]P)-Y(P)=s(P)$ and $\sum_{\mathcal A}Y=0$. There is no division by $p$.

The true normalized first logarithmic moment $M=\int\log\langle x\rangle/\log(1+p)\,d\nu_{\pi,C}(x)$ satisfies
$$
 M^p=6\kappa^p\sum_{P\in\mathcal A}
   \left[
    \frac{Y([a]P)}{B(P)}
       \left(\frac{D\log\psi_a(P)}{N a}
                           -\frac{D\log\psi_b(P)}{N b}\right)
            -\frac{s(P)}{d B(P)}\frac{DR(P)}{R(P)}
   \right]\quad\text{in the residue field}.                          \tag{2}
$$
The second product is evaluated by cancellation at a zero of the section as in the isogeny trace. The choice of $a,b$ can be made so that $N a,N b\ll\sqrt p$ for every study prime, with an absolute constant. On any set of primes where a fixed scalar $g$ generates $G$ one can take $a=g,b=1$, using a single fixed auxiliary division differential. Formula (2) detects exactly the same unit tangent as the mixed-characteristic trace. It does not compute any Fermat quotient of an integer or of a varying algebraic number.

## Proof of (2)

For any nonzero CM element $a$ used here, $\psi_a(z)=\sigma(az)/\sigma(z)^{Na}$ is an elliptic function with divisor $[a]^*[O]-Na[O]$. If its norm is even then $a$ is divisible by $2$ in this inert quadratic ring and both sigma signs in the quotient are trivial; for odd norm the action on the lattice modulo $2$ is invertible. The exponential multipliers cancel in either case. The leading coefficient $a$ fixes the normalization. In particular $\psi_a$ has nonzero finite value at every nonzero opposite $p$-point after good reduction for $p\nmid Na$.

From $B(P)=-p\zeta_{\bar\pi}(P)$ and the sigma identity one has in characteristic zero
$$
 B([a]P)=\bar a B(P)-\frac p a D\log\psi_a(P).
$$
Write $W(P)=(\bar\pi B(P)^{1-p}-1)/p$ at the study place; its integrality follows from $B(P)^p=\bar\pi B(P)$ in the special fibre. Since $\bar a$ is a unit with residue in the prime field, expansion of the preceding equality gives
$$
 W([a]P)-W(P)\equiv
      \frac{\bar a^{1-p}-1}{p}
            -\frac{D\log\psi_a(P)}{Na\,B(P)}
                                      \pmod p.                        \tag{3}
$$
Here $\bar\pi B(P)^{1-p}=1\bmod p$ and $(1-px)^{1-p}=1-px\bmod p^2$. Formula (3) is used only as a difference of weights. The function $W$ itself is invariant under the six rotations: the division function $\psi_\phi$ is invariant, $B([\epsilon]P)=\epsilon^{-1}B(P)$ in characteristic zero for $\epsilon\in\mu_6$, and $6\mid p-1$. The differential quotients divided by $B$ in (2) likewise descend to $\mathcal A$. On this quotient sum,
$$
 \sum_P s(P)W(P)=
              \sum_P Y([a]P)\big(W([b]P)-W([a]P)\big).
$$
Each constant from (3) multiplies the zero sum of $Y$. In the fixed old term of the previous isogeny trace, $\bar\pi/B(P)^p=1/B(P)$ after reduction. The six representatives in the full kernel make identical contributions. These give (2).

## Actual special-fibre and degree bounds

The opposite values in (1) and (2) need only their reductions. At a nonzero root $P$ of $\psi_\phi$ differentiate $\sigma_{\bar\pi}(\phi(P+z))=\psi_\phi(P+z)\sigma_{\bar\pi}(P+z)^p$ at zero in mixed characteristic. It gives the exact identity
$$
                      \sigma_{\bar\pi}(P)^p
                             =\frac{\bar\pi}{D\psi_\phi(P)} .
$$
The denominator is a unit at the study place. Thus in the finite étale kernel algebra the reductions of $s$ are the unique $p$th roots of $(\bar\pi/D\psi_\phi)^dR^p$. This finite algebra over the perfect residue field is perfect. Every occurrence of $\psi_\phi$ in (2) now needs only its reduction modulo $p$.

Explicitly set $X=x^3$, $H=x^2y$, $L(X)=X^4(X+1)^3=H^6$. Write $\psi_\phi=\bar\pi D_\phi(X)$, with $D_\phi$ monic of degree $m$. Indeed the $p-1$ nonzero simple roots form free orbits of $\mu_6$, their divisor is that of the function up to its pole at $O$, and $X$ has pole order six. All roots avoid $E[2]\cup E[\sqrt{-3}]$. Then in the degree-$m$ reduced étale algebra one computes
$$
 b(X)=3\,\frac{D_\phi''}{D_\phi'}+\frac{7X+4}{2X(X+1)},\qquad
 B(P)=H(P)b(X),\qquad
 s(P)^p=\frac{R(X)^p}{6^{90}L(X)^{15}D_\phi'(X)^{90}}.              \tag{4}
$$
The expression for $B$ follows from $DX=6H$ and $D^2X=6x(7X+4)$. For each auxiliary multiplier $a$, $(D\log\psi_a)/H$ is rational in $X$ by the six rotations, and $DR/(HR)=6R'(X)/R(X)$. Thus every entry of (2) is obtained on this one reduced degree-$m$ algebra, including the reindexing in (1).

To obtain the uniform auxiliary degree bound, prescribe any generator $\bar u$ of $G$ and lift it to a nonzero class in $\mathcal O_K/(\bar\pi)$. In $\mathcal O_K^2$ the subgroup $a-\bar u b\in(\bar\pi)$ has index $p$. Viewed in $\mathbf C^2$, its covolume is a fixed constant times $p$. Minkowski's convex body theorem on a product of complex disks yields a nonzero pair with $|a|,|b|\le C p^{1/4}$. If one entry vanished, the other would be a nonzero multiple of $\bar\pi$ and have absolute value at least $\sqrt p$, impossible for large $p$. Neither is divisible by a prime over $p$ for the same reason. Hence the prescribed residue is represented by $a/b$, with both isogeny degrees at most $C^2\sqrt p$. The poles of each logarithmic division differential are supported on the corresponding kernel, whose degree is exactly the indicated norm. This does not assume a fixed integer is a primitive root for infinitely many primes.

There is also a version for a collection of fixed multipliers $g_i$ whose residues jointly generate $G$ at a particular $p$. Over the residue field, the group algebra of $G$ is semisimple as $p\nmid m$. Its augmentation ideal is the sum of the ideals $(\sigma_{g_i}-1)$. The trace-zero function $s$ on the $G$-torsor can therefore be written $\sum_i (\sigma_{g_i}-1)Y_i$, with each $Y_i$ having mean zero (subtract its constant mean). These are finite linear equations over the residue field of the marked points. Substitution in the proof of (2) replaces its auxiliary term by the sum of $Y_i([g_i]P)\,D\log\psi_{g_i}(P)/(Ng_i B(P))$. This alternative keeps the actual shifts and all their old multipliers without postulating joint generation on an unspecified prime set.

## The fixed correspondence when an integer generates the quotient

For $u=g$ a fixed positive integer, the iteration in (1) uses only the reductions of fixed algebraic maps. In the original $E_1$ variable let $U=s(P)$, $L_0=B(P)$ modulo $p$ and let $Y$ have mean zero on the orbit. The updates are
$$
  P\longmapsto[g]P,\qquad L_0\longmapsto g L_0,\qquad
  U\longmapsto U^{g^2}\frac{\psi_g(P)^d R([g]P)}{R(P)^{g^2}},
       \qquad Y\longmapsto Y+U .
$$
The third identity is the genuine sigma multiplication law, with the section values understood in their line frames at their zeros. Summing the increments $(Y+U)D\log\psi_g(P)/(g^2L_0)-U D\log R(P)/(dL_0)$ gives the scalar in (2). The sum of $U$ is zero; this is what makes the $Y$ update periodic. When tracking the base point itself and $L_0$ one can run the full $p-1$ steps, which repeats each invariant contribution six times. This representation keeps the prescribed opposite $p$-torsion initial data. The remaining assertion needed for infinitely many primes is a nonzero return of this particular marked sum, or detection by a later native logarithmic digit.
