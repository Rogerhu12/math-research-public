# R4007 — The true nonlinear ordinary readings are transcendental over the local algebraic closure at every sufficiently small nonzero scale

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-true-nonlinear-ordinary-readings-are-transcendental-over-the-local-algebraic-closure-at-every-sufficiently-small-nonzero-scale.md)。以下保留全部证明正文。

# The true nonlinear ordinary readings are transcendental over the local algebraic closure at every sufficiently small nonzero scale

Let $V$ be one of the nonzero full trivial-tame combinations of the actual primitive-shell spectra in the [all-orders theorem](../notes/2026-12-14-every-logarithmic-order-of-the-full-trivial-tame-primitive-shell-spectrum-survives-even-after-the-old-depth-term-is-eliminated.md). Fix one sufficiently large ordinary prime $p$. Let $\mu$ be the unit restriction of the actual untranslated elliptic Amice measure, and $\gamma=1+p$. Use its pushforward $\nu$ by $u\mapsto\log_\gamma\langle u\rangle$. This is a bounded measure with coefficients in the completed maximal unramified local field, up to a finite field of definition and a nonzero common scalar. It is nonzero: its Mellin transform is the original trivial branch, with [nonzero genuine positive-weight specializations](../notes/2026-12-13-the-first-positive-tame-critical-value-reads-the-inverse-cm-point-digit-and-bounds-the-full-original-anticyclotomic-order.md). Write $r$ for its finite central order. We do not assume $r=2$.

For $t$ sufficiently small in $\mathbf Z_p$ define the genuine nonlinear reading and its translates by
$$
       J(t,a)=\int_{\mathbf Z_p^\times}
                           V(a\langle u\rangle^t)\,d\mu(u),\qquad
                         I(t)=J(t,1).
$$
In particular for $t=p^n$ these are actual angular power changes in the spectral variable. For all sufficiently small $t\ne0$, the numbers
$$
              1,\quad J(t,1),\quad
                  (\Delta_a J)(t,1),\quad(\Delta_a^2J)(t,1),\ldots ,
                      \qquad \Delta_a=a\,d/da,                          \tag{1}
$$
are linearly independent over $\overline{\mathbf Q}_p$. All these quantities are taken with the actual period in the definition of $V$. The result excludes any expression for these measured values as finite algebraic linear combinations of logarithms of algebraic numbers, since those combinations belong to a finite local field. At $t=1$ the two Frobenius changes have the same scale, which explains why the old-splitting finite logarithmic calculation at linear spectral scale has no such consequence at these nonlinear scales.

## Convolution by the actual nonzero source

Choose $h_0$ so large that $f(x)=V(\gamma^{p^{h_0}x})$ is given by a single convergent analytic series on the closed unit $x$ disc, extending to a slightly larger radius. This is possible by shrinking at $1$ in the all-orders theorem. The argument following equation (4) of that theorem proves that $f$ satisfies no nonzero constant-coefficient differential equation on any subdisc. In the logarithmic kernel its analytic coefficient derivative cannot be a polynomial in $z$: the continued meromorphic expression has a nonzero residue at a highest primitive point, while a possible $A/z$ would introduce poles at arbitrarily deeper torsion. Thus infinitely many distinct Euler eigenvalues survive, excluding every nonzero polynomial in the Euler operator. For $t=p^{h_0}v$, $v\in\mathbf Z_p\setminus\{0\}$, one has exactly
$$
                  J(t,\gamma^{p^{h_0}x})=
                          \int_{\mathbf Z_p} f(x+v y)\,d\nu(y).         \tag{2}
$$
The measure $\nu_v$ obtained by multiplying $y$ by $v$ is nonzero since this continuous injection is a homeomorphism onto its closed subgroup. It has an integral bounded measure representative after scaling. Its coefficient ring may be taken to be a complete discrete valuation ring: the completed unramified field still has value group $\mathbf Z$, and a finite coefficient extension preserves discreteness.

We claim the right side of (2) satisfies no nonzero constant-coefficient differential equation on any subdisc. Otherwise it does so on the entire $x$ disc by the analytic identity theorem and uniform convergence of the integrals and derivatives. If $P$ is its differential polynomial, then $\nu_v$ annihilates $g=P(d/dx)f$ by translation convolution. Under the usual bounded-measure isomorphism with the one-variable Iwasawa power-series ring, Weierstrass preparation writes $\nu_v$ as a nonzero scalar times a unit times a polynomial in $\tau-1$, where $\tau$ is translation by one. The unit has a bounded convolution inverse on continuous functions and on the chosen analytic disc. Indeed choose a closed $x$ disc about zero of radius strictly larger than one on which $f$ and its specified derivatives are analytic. Every translation by $y\in\mathbf Z_p$ preserves this disc and its supremum norm. Expanding uniformly in $x$ on any slightly smaller closed disc of radius still larger than one and integrating the coefficients against any bounded measure preserves convergence there. The same applies to the inverse unit measure, and its action agrees with the convolution identity on continuous functions. Thus $Q(\tau)g=0$ for a nonzero polynomial $Q$. A possible factor $\tau$ is harmless since translation is invertible. Positive and negative integer translates of $g$ consequently span a finite-dimensional vector space. This space is closed for the supremum norm, and continuity extends it to all $\mathbf Z_p$ translates. It is invariant under differentiation because the scaled difference quotients at nonzero integers tending to zero converge uniformly for functions analytic on the slightly larger disc. Cayley–Hamilton then supplies a nonzero constant-coefficient differential equation for $g$, and hence one for $f$. This contradiction proves the claim.

## The two Frobenius actions and the exact order

Let $\varphi$ be unramified Frobenius and choose a positive power fixing the relevant finite coefficients. In the physical formal chart its action on the variable is multiplication by $l$, where $l$ is a nonzero integral power of $\bar\pi$ or its inverse, and $l$ has infinite order. The Amice measure transforms by pushforward under $u\mapsto lu$, whereas the weight satisfies $\varphi V(a)=V(l^{-1}a)$ for this chosen Frobenius power. Indeed the measure identity follows from $P(T)^\varphi=P([l]T)$. The reciprocal action on the spectrum follows from the coefficients $\Omega^{-j}$ of its positive-integer differential polynomials, and is preserved by uniform interpolation. We use the notation $\varphi$ for the selected power. Full tame averaging of $V$ gives
$$
                      \varphi J(t,a)=
                               J(t,a\langle l\rangle^{t-1}).            \tag{3}
$$
This equality includes the integral's measure action. Both actions are essential.

A finite linear relation in (1) has its coefficients fixed by a further Frobenius power. To justify this also with ramified algebraic coefficients, extend Frobenius to the local algebraic closure and its completion; a power fixes any prescribed finite list of algebraic numbers. Applying (3) repeatedly then gives the same inhomogeneous constant-coefficient differential relation in $a$ on an infinite set tending to $1$. Indeed the principal unit $\langle l\rangle^{t-1}$ has infinite order when $t\ne1$. Its appropriate positive powers tend to one. Analytic continuation gives that relation on a full small disc, and one further derivative removes its constant. This contradicts (2). The purely constant relation is trivial. This proves (1).

Finally, independently of the transcendence assertion, analyticity at $(t,a)=(0,1)$ gives
$$
 \begin{aligned}
  [t^j]I(t)&=\frac{(\Delta^j V)(1)}{j!}
                 \int_{\mathbf Z_p^\times}\log^j\langle u\rangle\,d\mu(u),\\
      v_p I(p^n)&=nr+
          v_p\left(\frac{(\Delta^r V)(1)}{r!}
                    \int_{\mathbf Z_p^\times}\log^r\langle u\rangle\,d\mu(u)
              \right)\quad(n\text{ sufficiently large}).
 \end{aligned}
$$
The factor $(\Delta^jV)(1)$ is nonzero for every $j$. This is the exact slope of the true nonlinear sequence and leaves open an arithmetic upper bound for $r$ on infinitely many distinct primes.
