# The one supersingular unary period and the full content of every balanced Hamilton shell

Fix the original coefficient-$225$ first-slot theta section $U$, the degree $d$ and differential, and the second-slot reference $V^{(6)}$ from [the integral theta difference equation](2026-12-09-an-integral-difference-equation-and-the-finite-norm-one-orbit-sums-for-the-supersingular-unary-theta-section.md). We use its true norm-one action on the integral formal line for $C$, with precisely the same mark and fixed old data. In particular $V^{(6)}(0)$ is a unit at the sufficiently large inert primes under consideration, $U(0)=0$, and the common fixed even pullbacks have already been absorbed in the two lines. Set $r=p+1$, fix the generator $g$ of the principal norm-one units, and put
$$
          T=\rho(g),\quad U_{\mathscr T}=\sum_{\epsilon\in\mu_r}
                     \rho(\epsilon)U,\quad
          c=-\frac{\log_p g}{p\delta},\quad\lambda=2\delta c .
$$
In these conventions there is an unconditionally defined integral unary period $J_p^{\rm in}$ with the following two exact descriptions:
$$
 J_p^{\rm in}=-\frac{2}{b}\,N_p^U(0)
       =\lim_{m\to\infty}
          \frac{(-1)^{m+1}\mathcal H_m(0)}
                     {24p^m V^{(6)}(0)}.                             \tag{1}
$$
Here $b=p[z^r]d\cdot\log(\sigma(z)/z)$ and $N_p^U$ come from the fixed characteristic-zero derivatives in [the two theta curvature recurrences](2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md), and $\mathcal H_m$ is the actual complete angular-logarithm section at norm $p^{2m}$. Its angular convention is $\log_p(t/\bar t)$, $t=y/x$. For every $m\ge1$ the congruence holds on the whole elliptic curve:
$$
          \mathcal H_m\equiv
               (-1)^{m+1}24p^m J_p^{\rm in}\,[p^m]^*V^{(6)}
            \pmod {p^{2m}H^0(\mathcal C,[p^m]^*\mathcal L_2)}.       \tag{2}
$$
In particular $N_p^U(0)\ne0$ if and only if the usual $p$-primary Tate–Shafarevich group of $y^2=x^3+225$ over $\mathbf Q$ is finite. The entire normalized interpolation, including its value at zero, retains the first-slot seven cutoff.

## The integral inverse on the invariant formal line

Write $\mathcal O$ for the good unramified coefficient ring and $\mathcal M$ for the integral formal sections. Make an integral parameter $t$ linearizing $\mu_r$ by averaging against the inverse tangent character, starting from a fixed Néron parameter. Its linear coefficient is a unit. In the line take the invariant frame $e_* =r^{-1}\sum_{\epsilon\in\mu_r}\rho(\epsilon)e$, where $e$ was the integral frame with $e(0)=1$. This is an integral unit frame with the same rigidification. Thus
$$
     \mathcal B=\mathcal M^{\mu_r}=\mathcal O[[s]]e_*,\qquad s=t^r .
$$
On $\mathcal B$ the operator $T$ has scalar expression $f\mapsto K_g(s)f(s_g)$, where $K_g(0)=1$ and $s_g=([g]t)^r$ denotes the coordinate $s$ evaluated at the translated formal point. We show that $T-1:\mathcal B\longrightarrow s\mathcal B$ is an isomorphism of integral topological modules.

Since $g-1=p\gamma$ with $\gamma$ a CM unit and the special formal group has height two, $[g-1]t$ starts in order $p^2$ modulo $p$. The formal addition law then gives $[g]t=t+O(t^{p^2})\bmod p$. Commutation with $\mu_r$ yields $s_g=s+O(s^p)\bmod p$. Next take any $R$ of exact order $p$ and use $B=t_*R$ in (4) of the difference-equation calculation at $m=1$. The point $R$ is fixed by $[g]$ and its fiber multiplier equals $\xi_1(B)^c$, a primitive $p$th root of unity. This statement is independent of the choice of frame because the point is fixed. All nonzero $p$-torsion parameters have valuation $1/(p^2-1)$, by the height-two CM torsion equation, hence $v_p(s(R))=1/(p-1)$. Comparing with $v_p(\xi_1(B)^c-1)=1/(p-1)$ proves that $[s]K_g$ is a unit. Denote its reduction by $\kappa_*$.

It follows that on the invariant formal ring in characteristic $p$,
$$
 (T-1)(h s^j+O(s^{j+1}))
             =\kappa_* h s^{j+1}+O(s^{j+2}).
$$
Indeed substitution of $s+O(s^p)$ first changes $s^j$ in order at least $j+p-1$. This triangular calculation proves bijectivity onto $s\,k[[s]]$, by recursively solving in increasing degree; the constant of the inverse is determined by the linear term of the target. Over $\mathcal O$, the target always has zero constant. Solve modulo $p$, subtract an integral lift from the equation, divide the new target by $p$ and repeat. Completeness gives a solution. Reduction and iteration give uniqueness. The constructions give continuity in the coefficient topology, equivalently the $(p,s)$-adic topology on this ring.

Consequently there is exactly one integral invariant solution $F_*$ to
$$
                   (T-1)F_*=\lambda U_{\mathscr T}.                   \tag{3}
$$
Its initial value is free of an imposed boundary condition. Define $J_p^{\rm in}=F_*(0)$. There is no nonzero integral invariant frame section in the kernel of $T-1$, although an arbitrary formal solution over the fraction field in reduced additive coordinates permits an additive constant. An integral solution on the full formal line with prescribed zero constant, if it exists, equals its $\mu_r$-average by uniqueness of the formal solution with that initial condition.

## The single exceptional fiber

For a point $R$ of exact order $p^h$ use (4) of the difference-equation proof at $m=h$. It gives, for every section $S$ in the formal line,
$$
              (T^{p^{h-1}}S)(R)=\xi_h(t_*R)^c\,S(R).
$$
The phase is a primitive $p^h$th root of unity. In a marked CM basis an $R$ of exact order $p^h$ corresponds to a unit modulo $p^h$; its quadratic norm is a unit as well. The same relation holds after applying any power of $T$. Summing first along this stabilizer gives
$$
      \sum_{j=0}^{p^{2h-1}-1}(T^jS)(R)=0
                  \qquad(R\text{ of exact order }p^h>1).             \tag{4}
$$
This holds in characteristic zero, before any normalization by the orbit length. At the origin the corresponding mean instead equals $S(0)$.

Write $n=p^m$. In the preceding note $F_m(R)$ is the scalar of the normalized graph coefficient at $B=t_*R$, after the common factor $24(-1)^m$ was removed. The integral function
$$
            \widehat F_m(R)
              =H_c(\xi_m(t_*R)-1)F_*(R),\qquad
              H_c(Y)=\frac{(1+Y)^c-1}{cY}\in\mathbf Z_p[[Y]]^\times
$$
is written in the same integral first-slot frame as that coefficient. Substitution of $\xi_m-1$ is legitimate on the finite flat group since it is topologically nilpotent there. At $\xi_m\ne1$ telescoping (3) as in the previous note gives $F_m=\widehat F_m$. At $\xi_m=1$ a nonzero $R$ has order $p^h$ with $2h\le m$. Substituting (3) now gives $F_m=F_*-p^{1-m}\sum_{j=0}^{p^{m-1}-1}T^jF_*$. The sum vanishes at $R$ by (4) and periodicity. At the origin $F_m(0)=0$ by the original angular sum and $U(0)=0$, while $\widehat F_m(0)=F_*(0)$. Thus the discrepancy in the generic finite group is exactly $-J_p^{\rm in}\,1_{\{O\}}$.

The full-scheme graph descent and isogeny trace, applied to the integral $\widehat F_m$, produce a shell section divisible by $n^2$. Every scalar coefficient was normalized by dividing its original character coefficient by $n$ and by the common first-slot lift. Restoring these, the correction at $B=0$ contributes $-nJ_p^{\rm in}[n]^*V^{(6)}$; choose the lift $P=0$, for which both the symmetric translation and the first-slot rigidified scalar are one. Restoring the $24$ generators and the even spherical sign gives exactly (2). The use of canonical labels modulo $p^{2m}$ in constructing $F_m$ was made on the original integral sections, so it preserves this precision. The unit $V^{(6)}(0)$ now gives
$$
   \min(2m,\operatorname{cont}_p\mathcal H_m)
          =\min(2m,m+v_p(J_p^{\rm in})).                             \tag{5}
$$
It also gives the limit on the right of (1), with error in $p^m\mathcal O$ at depth $m$. The content at every $m$ equals $2m$ after truncation exactly when $J_p^{\rm in}=0$. The original signed Bockstein and balanced comparison in the preceding note prove that this happens exactly when the usual primary group is infinite.

## The limit in the actual derivative sequence

For any integral formal section $S$ of the first line, put $w_i^S=[z^i]e^{-bz^r/p}S_{\rm hol}(z)$. The corrected sigma estimate already proved applies to it with arbitrary constant: $v_p(w_i^S)\ge-\lfloor i/(5(p-1))\rfloor$. Indeed the fixed algebraic frame in reduced coordinates is $(\sigma(z)/t_0(z))^d h_e(t_0(z))$ for the fixed algebraic Néron parameter $t_0$; a section in any integral unit frame adds just an integral power series in $t_0$. Define
$$
             M_p^S(X)=\sum_{l\ge0}(X)_l(p/b)^l w_{lr}^S
                          \in\mathcal O\langle X\rangle .
$$
The estimate proves restricted convergence. Direct multiplication by the removed exponential gives $M_p^S(0)=S(0)$ and
$$
       M_p^S(a)=\frac{p^a a!}{b^a}\,
                    \frac{S_{\rm hol}^{(ar)}(0)}{(ar)!}
                      \qquad(a\in\mathbf Z_{>0}).
$$
Since $U(0)=0$, this interpolation satisfies $M_p^U(X)=(p/b)X N_p^U(X)$. At every positive integer (3) gives $(g^{ra}-1) M_p^{F_*}(a)=\lambda r M_p^U(a)$. As $g\in1+p\mathcal O_{K,p}$, $g^{rX}=\exp(rX\log g)$ is restricted analytic. The equality at positive integers gives the series identity. Comparing linear terms yields
$$
  \frac p b N_p^U(0)=\frac{\log g}{\lambda}F_*(0)
                              =-\frac p2F_*(0).
$$
This proves the first equality of (1). In particular the period is independent of the chosen generator $g$ with the angular normalization above. Explicitly it is read in the fixed sequence at indices $(p+1)p^a$ by
$$
 N_p^U(0)=\lim_{a\to\infty}
      \frac{p^{p^a-1}(p^a-1)!}{b^{p^a-1}((p+1)p^a)!}
                           u_{(p+1)p^a}.
$$
Infinitude of primes where this limit is nonzero remains to be established. For an individual inert prime a nonzero value of the limit in any precision now measures the true original angular period, including the full seven normalization, and (5) determines the content of every even shell.
