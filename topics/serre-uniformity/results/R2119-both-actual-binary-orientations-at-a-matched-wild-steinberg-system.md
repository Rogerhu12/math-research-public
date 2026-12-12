# Both actual binary orientations at a matched wild Steinberg system

**Theorem (proved).** Use an actual pair, $m=p^n$, $L=m^2$, the character $\psi$ of $G_K$ and the matched inducing data of [the doubled-depth theorem](R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md). Suppose $\mathbf Q(E[2])$ has group $S_3$ with quadratic subfield $K$. Take **either** nontrivial cubic character $\beta$ of this binary action over $K$, and set $\theta=\beta\psi$. For every normalized weight-two newform $f$ of exact level $2L^2$, trivial nebentype and matched $p$-type, with optimal quotient $A_f$ and $F=\mathbf Q(E[2L])$, we have
$$
   j(E)\notin\mathbf Z \quad\Longrightarrow\quad
   e_f(A_f(F)\otimes\mathbf C)^{\theta^{\pm1}}\ne0 .
$$
If two is inert in $K$, $\theta$ is unramified at two and $\operatorname{ord}(\theta^2)>2$, this gives $L(f/K,\theta,1)=0$ in the nonintegral case by [the wild comparison](R2119-simultaneous-central-zeros-at-every-matched-wild-supercuspidal-system.md). Indeed $\beta$ is trivial on rational idèles by dihedral transfer. No compatibility of $\beta$ with the coefficient field of $f$ is required.

## 1. Binary lines and the radius at a true pole

Let $q$ be a pole of $j(E)$, and write $d=-v_q(j(E))$. The projective inertia at $q$ modulo $m$ is trivial by the Tate argument of the doubled-depth theorem, so $K$ is unramified and $m\mid d$. The binary sign cuts out $K$. A Tate transvection at two-torsion has sign $(-1)^d$ on a tame generator, and a scalar twist acts trivially. Thus $2m\mid d$. At a Tate marking with
$$
          x=q_E^{1/(2L)},\qquad v_q(x)=d/(2L)\ge1/m>1/(q-1)
$$
the last inequality follows from $q\ge2m-1$.

On the full $2L$ marking curve take the $L$-basis $A=\zeta_L,B=x^2$ and the three binary lines generated in multiplicative notation by $-1,x^L,-x^L$. For any binary line $i$ take the chain
$$
      E/\langle B\rangle\longrightarrow E\longrightarrow E/\langle A\rangle
$$
and on its source take the line corresponding to $i$ under the odd isogeny to $E$. This defines a map to $X_0(2L^2)$. Subtract infinity and pass to $A_f$, calling the resulting map $\Phi_i$. As in [rational detection, §1](R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient.md), changes of the $L$-basis act in the prescribed $V_\lambda$ on the pulled-back differentials with each binary label fixed.

In this chart the source of the chain is $\operatorname{Tate}(x^2)$, the $L^2$ kernel is multiplicative and the corresponding binary lines are $-1,x,-x$. Indeed the map to $E$ raises to the $L$th power. For the multiplicative binary line the normalized differential starts at index two in $x$. For the other lines the marked points are $W_2$ applied to the infinity charts of parameters $x,-x$ respectively. Quotienting by $\mu_2$ squares the Tate parameter, replaces the binary line by its dual, and preserves the multiplicative odd kernel. Since $f$ is new at two, its Atkin–Lehner eigenvalue $\epsilon_2$ is a sign. The three coefficients at $dx$ are therefore
$$
                            0,\quad \epsilon_2,\quad -\epsilon_2.       \tag{1}
$$

## 2. Evaluation at one embedding

Label the three binary lines with $u_i=1,\zeta_3,\zeta_3^2$ in the order for which $u_{\sigma i}=\beta(\sigma)u_i$ over $K$. Evaluate at the actual marking $P$, averaging $\Phi_i$ with coefficients $u_i^{-1}$. Independently average on the $L$ marking as in [rational detection, §§2–3](R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient.md), first in the notation of pullbacks applying the primitive digit $e_1$ then the inducing projector $P_{\widetilde\lambda}$. The unipotents here fix all binary labels and multiply $x$ by all $L$th roots of unity. Choose a simultaneous conjugate of $f,\lambda,\beta$ making the inducing progression contain digit one for this rotation. Absence of the original joint point character implies absence for this conjugate, with its own binary orientation. Left reindexing the inducing sum and permuting the binary lines show that the averaged point has character $\theta$, even when the two actions are dependent. In each summand subtract the image of the corresponding cusp at $x=0$. This does not change the rationalized class by Manin–Drinfeld, and all points and cusps are defined over $F$.

Suppose the indicated joint component is zero. Its inverse component is equivalent by conjugation over $\mathbf Q$. Fix an embedding of the joint algebraic coefficients into $\overline{\mathbf Q}_q$, also choosing the above Tate marking locally. The abelian logarithm paired with the differential $f$ kills our averaged difference. Indeed this pairing is a linear functional on points extended to the local coefficient field and acts through the single embedding projector $e_f$, by compatibility with Hecke endomorphisms. The vanishing after algebraic scalar extension suffices since the projectors and characters are algebraic. There is no need to annihilate the other embedding projectors.

The same logarithm is the integral from $0$ to $x$ of the averaged pullback differential. This follows from the formal logarithm on the reduction kernel by differentiating in the cusp disc with zero constant of integration. All differential coefficients are integral at $q$: the normalized newform is integral by the expansion at infinity and good reduction as in rational detection §4, the marking maps extend at the prime-to-level cusps, and $q>p+1$ divides no averaging denominator. For each binary label the coefficient at index one is multiplied by $1/m$ by the projector calculation of the doubled-depth theorem, since only the first additive digit contributes at this index. By (1) the resulting leading term of the integral is
$$
                    \frac{\epsilon_2}{m}
                  (u_{x^L}^{-1}-u_{-x^L}^{-1})x .
$$
Its coefficient is a unit. Each term of index $k>1$ has valuation at least $kv_q(x)-v_q(k)>v_q(x)$ since $v_q(k)\le(k-1)/(q-1)$. This contradicts zero and proves the theorem for each choice of orientation.
