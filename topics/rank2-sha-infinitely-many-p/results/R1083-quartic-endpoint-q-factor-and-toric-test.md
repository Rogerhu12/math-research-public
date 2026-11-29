# R1083：四次真端点q因子与conductor-q toric

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 原两CM finite types的完整Borel积分给αq=(q+1)^−2，活动βq=q/(q+1)^2，αq/βq=1/q；middle为0，端点全局函数仍在。仅局部Hermitian整式，不推原导数非零。

With the quartic constant-weight packet let q=-1 mod 16, C its odd p-primary ring group, and rho a NONTRIVIAL character of C. Write mu^2=rho. Put pi=pi_{E,q}, pi_1=pi_{g_mu,q} and pi_2=pi_{g_{mu^-1},q}, all in unitary normalization and with trivial central character. Use the actual common split-Cartan middle chart, the two native split-Cartan CM newvectors (with their 389 tests, which do not affect q), and at q a first E vector from ONE endpoint of the q^2 chain. The two choices of endpoint have the same Hermitian factor. Normalize each vector to Hermitian norm one, K_0=PGL_2(Z_q) to volume one in PGL_2(Q_q), and K_q^x/Q_q^x, the unramified quadratic torus, to volume one. At a rational inert unramified place these are the usual local volumes after the unramified convergence factors; in any other global convention the local Haar scalar must be restored on its own side. We compute the two normalized local functionals with these stated conventions.

## The actual split-Cartan vectors and their matrix coefficients

By Loeffler--Weinstein Theorem 3.6 as in the middle exclusion note, the two transported newvectors v_1,v_2 belong to the irreducible finite cuspidal types tau_1,tau_2 of G=GL_2(F_q), of dimension q-1, with trivial central character, and fixed by the full diagonal torus T_s. For nontrivial mu these types are not mutually contragredient. The compactly induced model of either pi_i can be taken with v_i supported on Q_q^x GL_2(Z_q). Indeed the subspace with that support realizes the inducing type, and its principal-congruence invariant space is exactly that type. Therefore the normalized matrix coefficient of v_i is zero outside the image of K_0. On K_0 each coefficient is the finite type coefficient.

Let B be the preimage of the Borel fixing the selected endpoint in the q+1 neighbors of the middle vertex. The restrictions of tau_1 and tau_2^vee to this Borel are irreducible and isomorphic. N=F_q additive acts with each nontrivial additive character once and with no trivial character; diagonal ratios act transitively on this single orbit and the stabilizer inside the diagonal is the scalar center, which acts trivially. Hence both are the same induced Borel representation. In particular the split-torus fixed line is unique in each (diagonal coordinates permute the q-1 eigencharacters regularly). A unitary Borel intertwiner between the two models identifies the actual two torus-fixed unit vectors up to a scalar of absolute value one. For the second endpoint the opposite Borel and the same torus give exactly this argument. Schur orthogonality, with volume(B)=1/(q+1), gives

    integral_B m_1(k)m_2(k) dk = 1/((q+1)(q-1)),

where m_i(k)=(pi_i(k)v_i,v_i). In contrast the integral on all K_0 is zero, by the nonisomorphism of the two G-types. The Borel computation uses their contragredient identification and hence is invariant under the phase of either intertwiner. It concerns the Hermitian product, not a choice of a square root of this integral.

## The E-neighbor matrix coefficient

Let f_0 be the unit spherical vector of E and f_1 its genuine translate to the selected neighbor. For the spherical coefficient at distance j write c_j with c_0=1. At distance zero and one the adjacency operator of the (q+1)-regular tree has eigenvalue a_q(E) for the unnormalized sum of translates. This gives (q+1)c_1=a_q(E), and 1+q c_2=a_q(E)c_1. Thus

    c_2=(a_q(E)^2-q-1)/(q(q+1)),
    1-c_2=((q+1)^2-a_q(E)^2)/(q(q+1)).

For k in K_0 the two endpoints k f_1 and f_1 are either the same (if k in B) or at distance two. Therefore (pi(k)f_1,f_1)=c_2+(1-c_2)1_B(k). Since each cuspidal coefficient vanishes outside K_0, the full trilinear matrix-coefficient integral on PGL_2(Q_q) is

    I_raw=(1-c_2)/((q+1)(q-1))
         = #E(F_{q^2})/(q(q+1)^2(q-1)).

For the middle vector f_0 instead it is exactly zero. The two values are thus different in characteristic zero even though the projected integral Kummer values on the supersingular horizontals differ only by an automorphism of the finite field in the earlier analysis.

Write the unitary Satake parameters of E as alpha,beta with alpha beta=1 and sqrt(q)(alpha+beta)=a_q(E). This gives L_q(1,Ad pi)=q^3/((q-1)#E(F_{q^2})). The adjoint of each cuspidal dihedral parameter has the unramified quadratic line and the induced square angle; the latter has no inertia invariant because the order-four part squares nontrivially. Hence each L_q(1,Ad pi_i)=q/(q+1). The two possible characters on inertia of the tensor pi_1 x pi_2 have angles a^2 and mu^2 or their inverses, both nontrivial. The first factor pi is unramified, so L_q(1/2,pi x pi_1 x pi_2)=1. Multiplying I_raw by the prescribed L(1,Ad triple)/(zeta_q(2)^2 L(1/2,triple)) gives the normalized endpoint result

    alpha_q(f_1,v_1,v_2)=1/(q+1)^2.

## The actual Gross--Zagier conductor-q toric test

The conductor-q optimal order in the unramified quadratic torus for the old spherical E is obtained by moving a maximal-order vertex to its neighbor. Thus its vector is again f_1 for the torus fixing the middle vertex. Modulo the scalars, F_{q^2}^x/F_q^x acts simply transitively on these q+1 neighbors (identify them with the F_q lines in F_{q^2}). The character rho factors through this quotient and is nontrivial. In the toric integral m_E(t) is 1 on the stabilizer and c_2 away from it; the character sums to zero on the full quotient. Therefore

    beta_raw=(1-c_2)/(q+1)
            =#E(F_{q^2})/(q(q+1)^2).

Here L_q(1,eta_K)=q/(q+1), and the local Rankin factor of the unramified pi restricted to K_q against the ramified rho is 1. With the normalized CST toric functional L_q(1,eta_K)L_q(1,Ad pi)/(zeta_q(2)L_q(1/2,pi_K x rho)), the multiplier is q^2/#E(F_{q^2}). Consequently

    beta_q(f_1,rho)=q/(q+1)^2,
    alpha_q/beta_q=1/q.

These equalities hold for every nontrivial character of the entire p-power ray, including characters of lower p-exponent: each still has q-conductor exactly one. No saturation or global height comparison is inferred from Euler factors alone. The q+1 denominators cancel in the relative Hermitian functional. In particular the surviving globally defined endpoint test is not disposed of by the middle compact argument, while this local computation alone gives no nonzero Kolyvagin derivative and no assertion about infinitely many p.

Primary sources: D. Loeffler and J. Weinstein, *On the computation of local components of a newform*, Theorem 3.6, https://wrap.warwick.ac.uk/id/eprint/43666/1/WRAP_Loeffler_S0025-5718-2011-02530-5.pdf . X. Yuan, S.-W. Zhang, W. Zhang, *Triple product L-series and Gross--Kudla--Schoen cycles*, section 1.3, definition immediately before Conjecture 1.3.1, https://web.math.princeton.edu/~shouwu/publications/triple2023.pdf . L. Cai, J. Shu and Y. Tian, *Explicit Gross--Zagier and Waldspurger formulae*, section 3 (local toric test vectors and integral beta), https://arxiv.org/pdf/1408.1733 .
