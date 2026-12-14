# R3726 — The primitive cubic exchange at the old prime identifies the two actual adjoint diagonal periods on the entire original oldspace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-primitive-cubic-exchange-at-the-old-prime-identifies-the-two-actual-adjoint-diagonal-periods-on-the-entire-original-oldspace.md)。以下保留全部证明正文。

# The primitive cubic exchange at the old prime identifies the two actual adjoint diagonal periods on the entire original oldspace

Let $q=19$ or $37$, $p$ a sufficiently large study prime inert in $K=\mathbf Q(\sqrt{-3})$, and $f=f_0$ the elliptic newform of conductor $27$. Use the genuine ordinary families $g_e(s),h_e(s)$, $e=+,-$, and the explicit tame test of the [trace-free diagonal limit](../notes/2026-12-14-a-limit-of-two-trace-free-diagonal-abel-jacobi-values-at-balanced-weights-gives-the-original-inert-fermat-regulator.md). With its normalizations, **either one of its two étale diagonal evaluations alone** satisfies
$$
 \lim_{j\to\infty}\frac{Z^{\rm et}_{\alpha,e}((p-1)p^j)}
                      {p^{(p-1)p^j}((p-1)p^j)!}
   =-\frac{L_C\log_p\gamma}{N pK_\alpha}\,B'_q(0)
                    \qquad(e=+,-).                                     \tag{1}
$$
In fact the two evaluations are equal at every positive arithmetic weight in that sequence lying on the disc. This is an exact old-prime identity before taking a limit. The preceding theorem proved (1) for the mean. Here the difference is eliminated by the actual $U_q$ action. We also give the exchange identity with two independent input weights and the resulting restriction on all complementary small-slope systems.

## Exchanging the true primitive branches

Put $\epsilon=\epsilon_K$ and let $\varphi=C_{\mathbf Q}$ be the cubic Dirichlet character of prime conductor $q$ used in the preceding theorem. The nebentype of the original $g$ is $\varpi=\epsilon\varphi$. The two primitive $g$ branches and their matched primitive $h$ branches satisfy
$$
 g_- = g_+\otimes\epsilon=h_+\otimes\varphi,\qquad
 h_- = h_+\otimes\epsilon=g_+\otimes\varphi^{-1}.                       \tag{2}
$$
These equalities specify primitive new systems and their selected ordinary roots. To check the first one at weight one, $F_C$ is induced from $K$ and hence has self-twist $\epsilon$. Since $\epsilon(p)=-1$, this self-twist interchanges its two regular roots. At the positive arithmetic weights the twisted system remains ordinary and has the same minimal tame level: at three the two distinct inertia characters $1,\epsilon_3$ are exchanged, and at $q$ the twist is unramified and $\epsilon(q)=1$. The uniqueness of the two ordinary branches at weight one therefore proves the first identity, or one can realize the primitive twists at raised tame level and use the same local conductor calculation for the classical specializations. The identities for the $h$ follow from the primitive matching $h_e=g_e\otimes\varpi^{-1}$. Thus the second descriptions in (2) exchange the two inputs at the cost of opposite **cubic** characters supported at the one old prime. At the study prime their refinement factors agree because $\varpi(p)=-\varphi(p)$.

Take the weight-normalized depleted rows
$$
       X_e(s)=\nabla^{-s/2}g_e(s)^{[p]},\qquad
       Y_e(s)=\nabla^{-s/2}h_e(s)^{[p]} .
$$
Their Tate coefficients are the actual coefficients away from $p$ times $\langle n\rangle^{-s/2}$. The normalized roots at $q$ are
$$
 a(s)=\langle q\rangle^{-s/2}a_q(g_+(s))
     =\langle q\rangle^{-s/2}a_q(g_-(s)),\qquad
 b(s)=\langle q\rangle^{-s/2}a_q(h_+(s))
     =\langle q\rangle^{-s/2}a_q(h_-(s)).
$$
They satisfy $a(s)b(s)=1$. Indeed at classical weights $1+s$ with $p-1\mid s$, the local $g$ parameter has one unramified and one cubically ramified line. Twisting by $\varpi^{-1}$ gives $h$ and makes the other line unramified. Their two unramified eigenvalues have product $q^s$, by the determinant $\varpi\,\varepsilon_{\rm cyc}^{s}$. This also follows by writing the ramified character as $\varpi$ times an unramified character, then multiplying its Frobenius parameter by that of the unramified line. The unramified part of $\epsilon$ at $q$ is trivial. These calculations include every positive $q$-power of the primitive newvector. The equality extends to the small disc by analyticity, with normalization as above. Write $u(s,t)=a(s)b(t)=a(s)/a(t)$.

Use
$$
 M(P,Q)=-PQ+3\big((\mathcal D_9P)Q+P(\mathcal D_9Q)\big),\qquad
               D_e(s,t)=M(X_e(s),Y_e(t)),
$$
where $\mathcal D_9$ is extraction of the indices divisible by $9$. On the full Fourier series there is the two-variable identity
$$
            (U_q-u(s,t))D_+(s,t)
                =(U_q-u(t,s))D_-(t,s).                                 \tag{3}
$$
For its proof, write a summand of the coefficient at $qn$ as a pair $i+j=qn$. When $q\nmid i$, $q\nmid j$ and $\varphi(i)=\varphi(-j)=\varphi(j)$. By (2) the exchanged coefficients on the right at $(j,i)$ therefore equal exactly the coefficients on the left at $(i,j)$; both powers of the study-prime unit part and the symmetric $9$-mask are preserved. For pairs with $q\mid i,j$, put $(i,j)=(qI,qJ)$. The upper sum is $u(s,t)$ times the original coefficient at $n$, by the true one-dimensional Euler factors, and the lower sum is $u(t,s)$ times the exchanged coefficient. Since $q$ is prime to $3$, the $9$-mask is identical after division. This proves (3), also when $n$ is divisible by $q$ or $p$. In particular
$$
                  U_q\big(D_+(s,s)-D_-(s,s)\big)
                          =D_+(s,s)-D_-(s,s).                           \tag{4}
$$
Applying any finite $p$-slope projector to these identities is legitimate: $U_p$ commutes with $U_q$, the finite $p$-slope part is in finite nearly holomorphic filtration, and that filtration injects into expansions. More explicitly, an identically zero expansion gives zero under each finite-slope projection by the strict two-cutoff argument of the [noncritical projection theorem](../notes/2026-12-14-two-ordinary-weight-one-branches-at-the-inert-study-prime-project-to-the-single-original-fermat-line-throughout-the-noncritical-spectrum.md). One need not assume an expansion principle on the whole unfiltered space.

## Removal of the eigenvalue one and the single cycle

The original output first applies $\Pi_1(U_q+1)$, then depletes at $3q$. The mod-three index projector $\Pi_1$ and the three-depletion commute with $U_q$ since $q\equiv1\bmod3$. The final $q$-depletion is $1-V_qU_q$. It need not commute with $U_q$; it preserves the underlying tame automorphic system away from $q$ and is applied only after excluding the unwanted system. On the $q$-old tower of an unramified weight-two newform $F$ with trivial character, the nonzero $U_q$ roots are exactly the roots of
$$
                         x^2-a_q(F)x+q .
$$
On higher degeneracies one also has nilpotent zero blocks. For $F=f$ the value at one is $\#E_0(\mathbf F_q)>0$, so $U_q-1$ is invertible on the entire original oldspace at our fixed positive $q$-level. The same holds in every sufficiently large integral study characteristic on the old degeneracy lattice, since its only possible nonzero determinant obstruction there is the fixed integer $\#E_0(\mathbf F_q)$. This statement about the old lattice requires no integral isotypic projection.

Applying (4) now gives identical $f$-packet projections of the two expressions after all original tame tests. One can use a projector away from $q$ on a fixed noncritical weight-two classical space and then use $U_q$ on the resulting old lifts before applying the last $V_q$. This description also works if the tame levels of the correspondences have been further enlarged. The one-sided and symmetric products have the same slope-$<1$ projection on the diagonal by the all-indices integration-by-parts argument of the trace-free limit. Consequently, for the two genuine one-sided period germs of that theorem one has
$$
                        A_{\alpha,+}(s)=A_{\alpha,-}(s)
$$
throughout a disc, for either root $\alpha$ and every allowed tame old functional. Their individual derivatives are therefore the original value $-L_C\log_p(\gamma)B'_q(0)/p$. At the positive crystalline weights the product of the two ordinary roots at $p$ is also identical on the two branches, since both roots acquire the same multiplier $-1$ under the first twists in (2). All four Euler factors in the Bertolini–Seveso–Venerucci formula thus agree individually or as a pair, as do the fixed tame level and factorial. This proves $Z^{\rm et}_{\alpha,+}(s)=Z^{\rm et}_{\alpha,-}(s)$ for the specified combined tests and yields (1). It identifies numerical evaluations on the two systems, without identifying their unprojected cycles.

In the full bidisc (3) gives a more precise exchange before the final $q$-depletion. On the original oldspace, after applying $\Pi_1$ and the finite study-slope projector, the transition is
$$
                 (U_q-u(s,t))^{-1}(U_q-u(t,s)).
$$
Both factors are invertible near $(0,0)$ on that finite-dimensional space. For example on a $q$-root $\lambda$ the transition factor is $(\lambda-u(t,s))/(\lambda-u(s,t))$. All original projections of the two baseline rows vanish at $(0,0)$ by the classical central period calculation in the preceding theorem. Thus the first derivatives in the two separate weight variables exchange there as well, with no derivative of the transition factor contributing.

There is a restriction on possible noncritical contaminants before projecting to one elliptic packet. At the first jet the two tame-tested vectors are holomorphic overconvergent: differentiate each normalized input at zero and use the reflected Bol divided difference separately for each refinement. Coleman classicality applies to every slope $<1$ in weight two. Before final $q$-depletion, the difference of their vectors is in the $U_q=1$ eigenspace by (4). No unramified cuspidal weight-two system with trivial character at $q$ can occur there: the bound $|a_q(F)|\le 2\sqrt q<q+1$ rules it out. A primitive form of trivial character with $q^2$ dividing its conductor has $a_q=0$, and further old lifts have no new nonzero roots. Thus any difference which survives is a translate of a conductor-exponent-one Steinberg system with $U_q=+1$. This assertion permits $p$-new contributions in the fixed study characteristic. The final $q$-depletion still preserves these underlying packets. Since the mean of the two derivatives on slopes $<1$ has only the known original $f$ line, each individual branch has exactly the same $q$-unramified contribution there. The unresolved arithmetic question is whether this common contribution is nonzero for infinitely many study primes.
