# One checked full finite spectral model; two numerical solves remain unresolved

Session Astra-new-mechanism-4fe8b2c7-20261202, 2026-12-05 15:28 UTC. **This is a finite linear model result, not a new physical deformation or a continuous metric certificate.**

## Exact inputs and scope

Run **47534940559**, job **145720156965**, trigger **e47d9b7aad71e1fcbbc077dabb8ae7ac19005eeb** uses source blob **fdd193690e9026dbd282e96add2f0ccbb9851c22** and configuration blob **5ef3d6df0f53237051e4a24e5a798b74bf787e5d**. It reads only the three previously unresolved full models (frame,stage)=(2,0),(4,0),(8,2) from run47532174152. Each original matrix has **200976 rows, 770 columns and 5364912 nonzeros**.

The original matrix, objective, bounds, full actual reference six-jet and actual physical linearization state are retained unchanged. The original archive15937623874 is checked against 344892371 bytes and SHA256 **131727eb43d31b36e2afa0eaedf3c8647a3ef4192e45fd8e3b30b90863cf62f7**. Its summary and eight selected members are independently recorded in the input manifest. There are **zero new physical evaluations, zero derivative/matrix assemblies, zero new material layers and zero repeats of previously successful full models**.

A subset starts with every stabilization row, the lowest-right-side rows from each spectral block, and deterministic dispersed rows. After each successful subset solve, the algorithm evaluates **all original rows** and adds violated rows. Only a subset optimum that satisfies every original inequality within the stated numerical tolerance is returned as a successful full finite model; its dual is extended by zero onto omitted rows.

## Returned result

| Original model | Returned status | Final retained row count | Evidence |
|---|---|---:|---|
| frame4,stage0 (tau=1/2) | Full finite model numerically solved | 7687 | All200976 original rows checked; largest residual 3.200264497849048e-10 |
| frame2,stage0 (tau=1/4) | Unresolved numerical solve | 8451 | Last successful7856-row subset still violates32813 full rows, maximum residual .6672155835792482 |
| frame8,stage2 (tau=1) | Unresolved numerical solve | 8499 | Last successful8226-row subset still violates452 full rows, maximum residual .6367843670850037 |

For frame4 the predicted peak is **1.1277285415219063**, compared with the current nonlinear working peak2.7075556982. This direction has **not** been applied. The primal objective is1.1277435415219064 and the dual objective1.1277435415219061; their signed gap is2.220446049250313e-16. Maximum KKT stationarity residual is1.1102230246251565e-16. The support weights have minimum0 and sum.9999999999999998. The material/physical covector transport discrepancy is2.981595111202165e-17. Full target and actual initial metric covectors, together with their physical normal pressures, are retained; the maximum absolute pressures are2.2192275910614554 and2.588237174491712 respectively.

The final two unsuccessful subsets hit the IPM iteration limit3000, followed by the dual-simplex time limit20s. The returned unsuccessful full results contain no accepted primal. The finite arrays for every attempted subset, including final selected original row IDs, were saved. A later numerical method must resume those final row sets without repeating the already completed subset sequence or reconstructing any geometry. Large reported iteration counts motivate inspecting the pinned solver's crossover behavior; they do not themselves prove the cause.

## Retained evidence and cost

The scientific wall time is **71.487519291s**, outer wall time72.151804860s. The three model costs are32.691633104s,7.743353754s and30.109826866s.

Artifact **15938632224**, 4827865 bytes, SHA256 **7db0cbbf2eef08a9136c4186b553e350db600d98aa44b05e0a42e3e9a7e48047**. Summary:42243 bytes, SHA256 **48fb21a5ef78a16353f8c1d097beb26ed6f28f51b3fd298ce1b702caf845ef02**. All48 NPZ members have individual byte/hash records in the summary.

- model-2-0-final-selected-rows.npz:14370 bytes, SHA256 **31fe642ca69e91302d3638403686466ec0640fb4f57e793adfb8490e26b05a30**.
- model-8-2-final-selected-rows.npz:14282 bytes, SHA256 **e7e108c0661695f8af7f8d14c4e7c576325557dae663eeca7f76e5031efd2f56**.
- model-4-0-checked-full-primal-dual-and-loads.npz:4239654 bytes, SHA256 **f9c08e64186316cb48373883e9b329057286415cb0f52a0bde47f8574f7ce39f**.

The run's status “complete” means the experiment finished. It solved **one of three** full finite models. It does not mean all three are solved, does not bound the nonlinear step, and does not supply a full-domain or all-time metric/reach statement. The already established area/DN mismatch of this unchanged physical input remains; no further pure material layer is appended to it.

The new workflow under .github/workflows is necessary to run this frozen numerical calculation under the root README authorization; complete scientific arrays remain only in Actions artifacts.
