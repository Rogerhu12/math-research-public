# The positive matrix of the first wild layer and its fixed-conductor correction

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Write $\psi$ for its primitive CM ideal character of infinity type $(1,0)$, with the convention $\psi(\bar{\mathfrak a})=\overline{\psi(\mathfrak a)}$. Its conductor is $(90)$, and its modular level is $N=3\cdot90^2$. The conductor computation at $2,3,5$ is in [the original Robert comparison](2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). We use the established $L(1,\psi)=0$ and Fricke sign $+1$. Put $A=\sqrt N/(2\pi)$. All sums below use the *same* character $\psi$, including its three old local factors.

For an inert prime $p>5$ prime to the level, put
$$
 G_p=(\mathcal O_K/p^2)^\times/
       \bigl((\mathbf Z/p^2)^\times\,\mu_{p^2-1}\bigr).
$$
Here the second factor denotes the reduction of the Teichmüller units of the unramified quadratic local field. Thus $G_p$ is cyclic of order $p$. For $(\mathfrak a,90p)=1$, write $d_p(\mathfrak a)$ for the image of a generator in $G_p$, written additively after choosing an isomorphism with $\mathbf F_p$. This is independent of the generator since $\mu_6$ lies in the Teichmüller group. Class number one and local reciprocity identify the nontrivial characters of $G_p$ with precisely the pure anticyclotomic characters of order $p$. Each has conductor $(p^2)$ and the root number of $\psi\xi$ is $+1$. This agrees with the conductor and sign formula of Burungale, He, Kobayashi and Ota, §1.1.1, and with the original signed interpolation. [Hecke $L$-values, definite Shimura sets and mod $\ell$ non-vanishing](https://arxiv.org/pdf/2408.13932).

Define, for $j\in G_p$,
$$
 H_j=\sum_{\substack{(\mathfrak a,90p)=1\\d_p(\mathfrak a)=j}}
     \frac{\psi(\mathfrak a)}{N\mathfrak a}
     \exp\!\left(-\frac{N\mathfrak a}{Ap^2}\right),\qquad
 B(x)=\sum_{(\mathfrak a,90)=1}\frac{\psi(\mathfrak a)}{N\mathfrak a}
                        e^{-N\mathfrak a/x}.
$$
There is a positive semidefinite Hermitian matrix, indexed by $u,v\in G_p$,
$$
             M_{uv}=2H_{v-u}+\frac{2}{p}B(A/p^2).                 \tag{1}
$$
Its eigenvalue on constants is zero. Its other $p-1$ eigenvalues are precisely $L(1,\psi\xi)$ for the nontrivial $\xi\in\widehat G_p$. Consequently the whole first primitive layer is zero if and only if the single real number $H_0$ satisfies
$$
     H_0=-p^{-1}B(A/p^2)
         =-p^{-1}e^{-p^2/A}\bigl(1+O_E(e^{-p^2/A})\bigr).          \tag{2}
$$
In that case *every* $H_j$ is equal to this same negative number for large $p$. In particular a nonnegative $H_0$ at any sufficiently large $p$ certifies survival of the first primitive layer without testing all $p-1$ characters. At a surviving prime the projective-height bound for the original degree-ninety sections gives $\lambda(\mathscr L_{225})/2\le(3/4+\epsilon)(p-1)$ for sufficiently large $p$. [Heights of the primitive torsion values of the original theta quotient](2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md).

## Fourier calculation and the exact error

If $f=\sum_{n\ge1}a_nq^n$ is the normalized weight-two newform of a self-dual character under consideration, put $A_f=\sqrt{N_f}/(2\pi)$ and $B_f(x)=\sum_{n\ge1}(a_n/n)e^{-n/x}$. With sign $+1$, the Fricke identity and integration on the positive imaginary axis give
$$
              B_f(x)+B_f(A_f^2/x)=L(1,f).
$$
Indeed $B_f(x)$ is the integral $2\pi\int_{1/(2\pi x)}^\infty f(iy)\,dy$. Substituting $y\mapsto1/(N_fy)$ in the part of the full integral below $1/(2\pi x)$ gives the other term. For $f=f_\psi$ this gives $B(A)=0$ and $B(Ap^2)=-B(A/p^2)$. For $\psi\xi$ with $\xi\ne1$, conductors are coprime away from the three old places and $\psi$ is unramified at $p$. The exact modular level is $Np^4$, hence $A_f=Ap^2$. We obtain
$$
            2\sum_{j\in G_p}\xi(j)H_j=L(1,\psi\xi).               \tag{3}
$$
For the trivial character the conductor drops. Removing multiples of the unique ideal $(p)$, whose norm is $p^2$ and whose $\psi$-value is $-p$, gives instead
$$
       \sum_j H_j=B(Ap^2)+p^{-1}B(A)=-B(A/p^2).                  \tag{4}
$$
Thus (1) has exactly the stated spectrum. Also $\bar H_j=H_{-j}$. Automorphic induction of $\psi\xi$, with its unitary normalization, is cuspidal because the two archimedean weights are distinct. Its central character is trivial because $\xi$ is anticyclotomic and the central character of the initial CM form is trivial. The nonnegativity theorem for the central value of a symplectic cuspidal representation applies, since in degree two trivial central character is exactly the symplectic condition. Therefore (3) is nonnegative for every $\xi$. A positive semidefinite Hermitian matrix with zero trace is zero, and its trace is $2pH_0+2B(A/p^2)$. Finally $a_1=1$ and polynomial growth of $a_n$ give the asymptotic in (2). [Lapid and Rallis, Theorem 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf).

## The rational ideals and the transverse contribution

For $\mathfrak a=(z)$ prime to $90p$ the condition $d_p(\mathfrak a)=0$ is exactly
$$
                    (z/\bar z)^{p+1}\equiv1\bmod p^2.             \tag{5}
$$
Indeed $z\mapsto z/\bar z$ gives all norm-one units modulo $p^2$ with kernel the rational units. Its tame and wild factors have orders $p+1$ and $p$. In particular all rational ideals coprime to $90p$ occur in $H_0$. Conversely, among ideals coprime to $90$ the conjugation-fixed ideals are rational, because the sole ramified rational prime divides $90$. Their contribution is
$$
 T_p=\sum_{\substack{m\ge1\\(m,90p)=1}}\frac{\chi_{-3}(m)}m
                      e^{-m^2/(Ap^2)}
     = L^{(30)}(1,\chi_{-3})+O_E(p^{-1}).                         \tag{6}
$$
To see the error, the fixed periodic sequence $\chi_{-3}(m)1_{(m,90)=1}$ has bounded partial sums and mean zero. Partial summation with $(1-e^{-m^2/(Ap^2)})/m$, whose total variation is $O_E(1/p)$ by scaling, removes the cutoff. Deleting the multiples of $p$ from the smoothed sum contributes $O_E(1/p)$ directly. The fixed constant in (6) is positive. If $\mathcal N_p=H_0-T_p$ is the sum over conjugation-nonfixed ideals satisfying (5), then
$$
       \mathcal N_p\ \ge\ -T_p-p^{-1}B(A/p^2),                    \tag{7}
$$
and equality characterizes exact vanishing of the whole first primitive orbit. In particular a sequence with $\liminf (\mathcal N_p+L^{(30)}(1,\chi_{-3}))>0$ supplies a sequence of surviving primes.

The usual fixed-prime nonvanishing theorems allow an exceptional first layer for each $p$. Jia's theorem fixes a finite set of ramification primes, while Theorem 1.1 of Burungale, He, Kobayashi and Ota fixes $p$ before removing finitely many positive-sign characters. At the level used here the local kernel in (5) already has $p+1$ projective directions, one above every direction modulo $p$. Equations (2) and (7) identify the horizontal estimate needed for this family. They leave open strictness of (7) at infinitely many inert primes and the separate usual-primary assertion at a surviving prime. [Jia, Theorem 1](https://doi.org/10.4064/aa241210-23-10).
