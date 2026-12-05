# R31. The exact pure Katz quadratic coefficient and the CLS logarithmic moment

**Proved comparison.** Let $d=137$ or $219$, $p=\pi\bar\pi$ a sufficiently large ordinary study prime, and $v=(\pi)$ the formal place of $E=E_1:y^2=x^3-x$. Write $\omega_E=dx/(2y)$, $\lambda=(1+i)^3$, $\epsilon=(p/d)$, $\mathfrak f=f_0\mathbf Z[i]$ with $f_0=d\bar\lambda$, and $\ell(x)=\log_p\langle x\rangle/\log_p(1+p)$. Use the individual original ray frame for $d$ in [a091 R46, (2)–(3)](../../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md) with the two study places renamed to put its formal place at our $v$. Let $a_d$ be its pure $X^2$ coefficient. Use $f=f_d=D_E\log R_d$ with the complete original signs of [R6, (1)](R6-first-division-moment-formula.md), and let $\mu_f$ be its ordinary additive Amice measure in the formal basis $\iota$ used for R6. Then, as an exact identity of unramified integral coordinates,
\[
             {\rm CW}_d(a_d)=\frac{p-1}{2}
                      \int_{\mathbf Z_p^\times}\ell(x)^2\,d\mu_f(x).
                                                                     \tag{1}
\]
The constant $p-1$ uses the unnormalized formal tame transfer in a091 R46. The relation holds at every sufficiently large split $p$ irrespective of the two old quadratic signs. For $m_0=p-1$ and $U_{d,p}=-4(\bar\lambda\sqrt d)^p\Omega_1^{m_0}m_0!$ of our R6, one obtains
\[
               U_{d,p}\,c_p(d)/p^2\equiv (p-1){\rm CW}_d(a_d)
                               \pmod p .                            \tag{2}
\]
In particular the first CLS digit and this first pure ordinary digit impose one condition on each original row.

## The finite transform in every conductor

Put $g=(f+f\circ[i])/(2\bar\lambda\sqrt d)$, the rational, $\mu_4$-invariant old projection of [c9c9 R46](../../Astra-ShaPair-c9c9d1e4-20261205/results/R46-one-wild-and-one-tame-direction-in-the-original-quadratic-mazur-tate-element.md), commit bf52da548b219191407724636ab31a042cefb50b. Retain all the old pole residues $r_A=\operatorname{res}_A(g\omega_E)$. At a unit label $a$ for $E[f_0]$, these are $\theta(a)/(\bar\lambda\sqrt d)$ for $\theta(a)=u(a)(Na/d)$, with $u(a)\in\mu_4$ its dyadic residue. Other labels have residue zero. In particular the primary $\pi$ satisfies $r_{\pi A}=\epsilon r_A$. This is not a selection of one orbit term. Fix an integer $N$ divisible by $f_0$ in $\mathbf Z[i]$ and prime to $p$, for example $N=4d$. Set $J_B^N$ to be the $[N]^*([B]-[O])$ function with simple-pole coefficient $1$ at $O$ in the invariant parameter. The characteristic-zero identity from c9c9 R46 (2)–(3) is
\[
                 \sum_A r_A J_{-A}^N=-N\,g\circ[N/f_0].
                                                                     \tag{3}
\]
Its factor and sign use the primitive Gaussian conductor transform $\tau_{f_0}=-f_0$ and the unnormalized old mark. The constant term is fixed by the full old divisor trace; there is no undetermined additive or scalar term.

Write $\phi_m=[\pi^m]$, $H_m=E[\pi^m]$. For $0\ne Q\in E[\bar\pi^m]$ use the $\phi_m^*([Q]-[O])$ function $K_{m,Q}$ with simple-pole coefficient $1$ at $O$, and its translation character $\chi_{m,Q}$ of $H_m$. The [mother R1138, Isogeny reciprocity, (1)–(3)](../../../rank2-sha-infinitely-many-p/results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) proves directly by tame-symbol reciprocity for arbitrary $m$ that
\[
              K_{m,Q}(B)=-\frac{\pi^m}{N}J_{\pi^m B}^{N}(Q/N)
          \quad(0\ne B\in E[N]).
\]
Both normalized simple poles meet at $O$, giving the minus sign. The norms in the two variables contribute respectively $N$ and $\pi^m$. This general isogeny assertion applies to the present Gaussian curve. Its application to our actual old residues is exactly the calculation of c9c9 R46 (6) at $m=2$; we retain $\pi^m$ at each step. Namely the Fourier projector at a nontrivial character is the meromorphic function $p^{-m}\sum_A r_A K_{m,Q}(Z-A)$, as one checks at all simple poles; a constant cannot lie in that nontrivial character. Let $Q_m^*$ match the Igusa chart by $\chi_{m,Q_m^*}(h)=1+\iota^{-1}(h)$ on $H_m$. For $a\not\equiv0\bmod p^m$ the corresponding Fourier mass is
\[
 \begin{split}
 \mu_g(a+p^m\mathbf Z_p)&=
   -\frac1{N\bar\pi^m}\sum_A r_A J_{-\pi^mA}^{N}([a/N]Q_m^*)\\
 &=\left(\frac{\epsilon}{\bar\pi}\right)^m
                         g([a/f_0]Q_m^*).                          \tag{4}
 \end{split}
\]
Here $-\pi^m A$ comes from evaluating $K_{m,[a]Q_m^*}$ at $-A$. Relabeling $B=\pi^m A$ gives $r_A=\epsilon^m r_B$, and (3) gives (4). Every integer or Gaussian division on the right is by a unit of the étale line. Formula (4) contains no additional study Euler multiplier.

The dual labels in (4) are compatible under $[\bar\pi]$. For $Q$ of exact order $p^{m+1}$, compare on $H_m$ the characters of $K_{m+1,Q}$ and of $K_{m,[\bar\pi]Q}$. In $\operatorname{Pic}^0(E)$, the pullback $[\pi]^*([Q]-[O])$ represents $[\bar\pi]Q$. Subtracting $[[\bar\pi]Q]-[O]$ therefore gives a principal divisor. After pulling back by $\phi_m$, the ratio of the two $K$-functions is a constant times a $\phi_m$-pullback. Their characters agree on $H_m$. The particular Igusa characters themselves restrict compatibly, and the perfect character labeling gives $[\bar\pi]Q_{m+1}^*=Q_m^*$. If $P_m$ are the individual original étale generators of a091 R46, there is consequently one $\kappa\in\mathbf Z_p^\times$ with $[1/f_0]Q_m^*=[\kappa]P_m$ for all $m$. There is no choice of unrelated scalar at each level.

## The actual tame projection and the two lower moments

For $F=f$ or $g$, let $\nu_F$ on $\mathbf Z_p^\times$ be the bounded measure with masses $(\epsilon/\bar\pi)^mF([a]P_m)$ on the balls of unit $a$ modulo $p^m$. For $f$ the compatibility is the original differentiated norm identity
\[
       \sum_{C\in E[\bar\pi]} f(Z+C)=\epsilon\bar\pi\, f([\bar\pi]Z)
\]
of a091 R46 after (3). For $g$ it follows by averaging the same identity. Equation (4) identifies the restriction of $\mu_g$ to the units with the pushforward $(\times\kappa^{-1})_*\nu_g$.

On the formal side $[i]\circ\iota=\iota\circ[i_v]_{\widehat{\mathbf G}_m}$ where $i_v\in\mu_4\subset\mathbf Z_p^\times$ is its tangent scalar. Hence $\mu_{f\circ[i]}=(\times i_v)_*\mu_f$. On the étale side $[i]$ acts by the conjugate scalar $i_{\bar v}\in\mu_4$, so $\nu_{f\circ[i]}=(\times i_{\bar v}^{-1})_*\nu_f$. Both scalars have zero $\ell$. Thus for every continuous weight $\Phi$ of the principal logarithm, multiplication by $2\bar\lambda\sqrt d$ in the two $\mu_4$-averages and cancellation of the two identical terms on each side give exactly
\[
 \int_{\mathbf Z_p^\times}\Phi(\ell(x))\,d\mu_f(x)
       =\int_{\mathbf Z_p^\times}
                 \Phi(\ell(y)-\ell(\kappa))\,d\nu_f(y).            \tag{5}
\]
In particular no old period, divided tame average or choice of the root $\sqrt d$ remains in (5). Changing the Igusa basis translates the logarithmic variable by a scalar; the normalization of (1) below is insensitive to that translation. R6 (5) proves the exact zero mass and first logarithmic moment on the left, by interpolation at $1+(p-1)p^j$ and rank two. Therefore the same two moments vanish exactly for $\nu_f$, and (5) identifies the two uncentered quadratic moments, with no $\kappa$ left.

In the complete original rectangular system of a091 R46 with the present names, the actual unit is
\[
 R_d([\bar\pi^{-m}]P^{\rm form}_r+
                  [\pi^{-r}][a]P_m)^{\epsilon^{r+m}} .
\]
Untwisting by its inverse Tate frame and evaluating the formal Coates–Wiles coordinate gives $(\epsilon/\bar\pi)^m f([a]P_m)$ before the formal tame transfer. The latter multiplies by $p-1$. In applying a091 R46 one uses its unsmoothed $f_d=D\log R_d$ directly. If this layer is recognized from the norm-five determinant basis, the fixed smoothing factors are first transferred back to this same unsmoothed $R_d$, as in the local comparison of R28 and R30. They are study units on the original branch and supply no extra scalar in the coordinate explicitly normalized by a091 R46 (3). The factor $1-\epsilon/\bar\pi$ in that result belongs to the primitive *formal Mellin evaluation* used for its mixed coefficient. It does not enter its Coates–Wiles formula for the pure coefficient. The use of the individual ray frame avoids the relative $d^{-1}$ that occurs upon changing simultaneously to the common paired frame.

For every $h$, a091 R46 (3) at $m=h+1$ therefore reads
\[
 {\rm CW}_d(a_d)\equiv (p-1)\int_{\mathbf Z_p^\times}
            \frac{(\ell(y)+2)(\ell(y)+1)}2\,d\nu_f(y)\pmod {p^h}.
\]
The integrand modulo $p^h$ is constant on the stated balls. Taking all $h$ and removing the two zero lower moments proves (1), including its sign. Finally R6 (4) says $U_{d,p} c_p(d)=\int_{\mathbf Z_p}x^{p-1}d\mu_f$. The nonunits contribute a multiple of $p^{p-1}$. On the units $x^{p-1}=\exp((p-1)\log_p(1+p)\ell(x))$. With the two exact lower zeros, reduction after division by $p^2$ leaves
\[
 \frac{(p-1)^2}2\left(\frac{\log_p(1+p)}p\right)^2
          \int\ell(x)^2\,d\mu_f(x)\pmod p .
\]
Since $\log_p(1+p)/p\equiv1\bmod p$, (1) gives (2). The true $p$-adic period $\Omega_1$ remains exactly in the CLS normalization $U_{d,p}$ of R6. Nothing in this identity bounds the number of primes with a nonzero quadratic moment.
