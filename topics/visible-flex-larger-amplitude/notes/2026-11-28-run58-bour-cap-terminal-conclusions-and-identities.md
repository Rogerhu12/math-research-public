# Run 58. Two retained and two released Bour-cap sphere fits

[Public run 46193302572, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/46193302572) used source `165435d75a27fdb3a91b5245f08eb999bfd15359`. [Job 141128779705](https://github.com/Rogerhu12/math-research-public/actions/runs/46193302572/job/141128779705) succeeded at 2026-11-28T23:38:22Z. The retained24, retained46, released24 and released46 processes (PIDs 2868, 2869, 2870 and 2871) all returned exit zero. Each produced three physical refinements of its shoot, cap, guide-geometry and closed-stage reports. At each resolution the seven material time nodes and the six distinct midpoints give 13 physical phases spanning 0 to 0.9. All 48 logical reports returned.

## The four closed surfaces

Each Gram value in the next table is the maximum of the whole-surface stage quantity over all 13 returned phases at that resolution. The finer fields do not approach the required $10^{-6}$ tolerance. Even the lowest finest-level maximum was 3139.46332.

| Original program | Coarse Gram at phase | Middle Gram at phase | Fine Gram at phase | Fine maximum absolute principal curvature at phase |
| --- | --- | --- | --- | --- |
| retained24 | 2367.5649 at 0.9 | 3812.3342 at 0.6 | 3139.4633 at 0.75 | 5389807.1 at 0.225 |
| retained46 | 4404.6889 at 0.825 | 4249.3942 at 0.825 | 4080.8894 at 0.9 | 443166.16 at 0.525 |
| released24 | 19661.855 at 0.825 | 13510.89 at 0.825 | 13781.328 at 0.825 | 74229040 at 0.825 |
| released46 | 43467.804 at 0.9 | 37655.584 at 0.9 | 38404.783 at 0.9 | 35249797 at 0.825 |

The full-stage physical chord exceeded the initial material-graph path length in every branch. Each positive entry below identifies an observed short material path whose endpoints are too far apart on that fitted surface. The retained programs slightly reduced some defects of the guide. The two independently shot central poses and the physical cap alignment still had measurable residuals. Held values are the solver's sampled distances from its initial witness.

| Program | Fine graph chord excess at phase | Fine preband chord excess at phase | Maximum central endpoint defect at phase | Maximum cap six-jet mismatch at phase | Sampled held value at phase |
| --- | --- | --- | --- | --- | --- |
| retained24 | 1.6257705 at 0.9 | 1.035038 at 0.9 | 0.82336853 at 0.525 | 0.0018696722 at 0.9 | 0.88145382 at 0.9 |
| retained46 | 1.7114962 at 0.9 | 0.95265757 at 0.9 | 1.0037087 at 0.825 | 0.006101884 at 0.9 | 0.87133407 at 0.9 |
| released24 | 2.5072588 at 0.9 | 1.3256175 at 0.825 | 0.82336853 at 0.525 | 0.0018696722 at 0.9 | 0.89873239 at 0.9 |
| released46 | 2.3931884 at 0.9 | 1.7822398 at 0.9 | 1.0037087 at 0.825 | 0.006101884 at 0.9 | 0.87130438 at 0.9 |

These residuals exclude each returned finite candidate from the simultaneous metric and reach target. The data compare these four original constrained spaces and leave other cap and central inputs open.

## Complete original identities

The signed source and phase parameters are recorded in the original public run index `r795-run58-bour-caps-and-both-rolls-46193302572-1-index.json` (56994 bytes, SHA-256 `c4dee1d004c473b880b79f49b910b1df5ffa17be4a01eb713c6d23ee139d9ac9`, Git `5076b50d871a2838768337ed605c7281214dba11`). The original read ledger `r795-run58-bour-caps-and-both-rolls-46193302572-1-reads.json` has 1418 bytes, SHA-256 `911a96a0f3e77d26d9ba2aceb51591307e40c6905242ea6a9a52be32d3d10a60`, Git `931685bfc770ba66e2e7a42232146bd58c9c210f`. The last checked public commit was `69666dacc1c004223487c4668e14206e7dd9ceed`.

In the following table the original filename is `r795-run58-bour-caps-and-both-rolls-46193302572-1-<program>-<report>.json`. Each SHA-256 identifies one complete original scientific report.

| Program | Report | Bytes | Whole SHA-256 |
| --- | --- | ---: | --- |
| retained24 | shoot-0 | 64944 | `f42e7cd33150b1b1076c67a6a1a725ca38e11083862dc21aec44c3abed8c0c22` |
| retained24 | caps-0 | 19309 | `5cfb905de0626ff31e70076b2d199ef61aea96c8eb3dcd7f6e651d1cb845bf0b` |
| retained24 | geometry-0 | 48450 | `7baaa42425dd8833dbd03252eb2d3e6cdd486001c4876d279c68e7ae55cb1462` |
| retained24 | stage-0 | 48307 | `22cd3da5c81820526e196ed6d1372c292bd108dd9f517b482bb0419d9804c9ea` |
| retained24 | shoot-1 | 64928 | `c73bcddbba1b02ac1b1a96da05f4e9e1f0bc87b5a4eb7060c3edd5775b432425` |
| retained24 | caps-1 | 19363 | `367e50bba9763e1bbb81107317540a4dbd4a7b1ca3e3055679f1402072ebc242` |
| retained24 | geometry-1 | 47819 | `6cc60ec49fffe471ec3bff10b6dc6fc9db1a108ab8cb00fc53de7b449782d2c6` |
| retained24 | stage-1 | 47518 | `35ee3a51ca86a6c8f5a8d59fdbf7513407969f94a57116617aaf4bceacdac8bf` |
| retained24 | shoot-2 | 65055 | `105c7653e260b2fac0bf630be68e857441df5b01fcceaf7a0ab672590cab9fa2` |
| retained24 | caps-2 | 19390 | `13b119bae11ce9404f0f5d597b65078f60f2434d3083f10e7f8b1cdfa70ce01c` |
| retained24 | geometry-2 | 48227 | `7e8c2efbce4986e39c4c82debb6c502099f0038b7e9edfa4138a7bfaf4b8e6dc` |
| retained24 | stage-2 | 47798 | `ffccd58965080d99a1bb3bb6eac2ca47829f21cf111f54a23ed801dcbb608ca7` |
| retained46 | shoot-0 | 64882 | `cac3a6ada3ad26a92147384dd3be51950c2df7bcdfe9f507152a948defcc7927` |
| retained46 | caps-0 | 19256 | `4c497387fbed8bd4b78a0e7e1e36d6644ab33dac6cc0de4cced75741524cbca8` |
| retained46 | geometry-0 | 48465 | `893741b179649056415143e343506617d9a9a71a793fdfd52effe6b1749b5a2e` |
| retained46 | stage-0 | 48190 | `45efc21f6940317c47e14ea1901e81316fb9f556c5a0fad51724d0ca8b25b354` |
| retained46 | shoot-1 | 64894 | `f7e3ad6a3de01bfed4518d447e6b5487a2315ff82995b5c1b330c1d5e6726949` |
| retained46 | caps-1 | 19357 | `e1a88116e33ffc7d610fe25d32be1a8fde28a13ad72705dd1f593a35089fa1ab` |
| retained46 | geometry-1 | 47690 | `23c27dbda81bd3d53803efaf93cf444a5f6bc1c89e4ab082e7d0c98bcce9c3e6` |
| retained46 | stage-1 | 47432 | `c0d5a546e84469784cbce064c8aa14f36ae2bc7d7b57f591fabf5b49b65c456f` |
| retained46 | shoot-2 | 64947 | `0c112ac6df643fe6bf1cd2f749c20094192c9da3c060a803b17d318f8e9677a0` |
| retained46 | caps-2 | 19319 | `0752e0a8a9ab5361695b92264df49a096978e36f84ceb08d9c3bcc2b3c2567be` |
| retained46 | geometry-2 | 48156 | `e061dfb07a31386c87e87d07ce13e5c6dcda39fe5b741b4bd26575c7662b91bf` |
| retained46 | stage-2 | 47878 | `2a1e48fb666fe921e938d062ae00a6af29e431dda538d8ad15a46a67409cfe91` |
| released24 | shoot-0 | 64944 | `fe56530736d68cacd2ccfe46e9f8a410a5b3c8c92523eb4ea36e34fd32d978e4` |
| released24 | caps-0 | 19309 | `456be4c405be55db601d34c5efacbb47e66113ac5fd79dc5cfbeb83f453fad27` |
| released24 | geometry-0 | 48450 | `6ecb4361298dfce54d488ca380cc03ab8fb622a9f0933c1c12ce7dc9b202fab7` |
| released24 | stage-0 | 48744 | `a01a84a37c4bf696086f00dc0183c673c712852d14a841354993f7a646e48dc8` |
| released24 | shoot-1 | 64928 | `e4198cd738275413a7cc77d513224569d67de8c3e6b66599aa601eb02cde1b1e` |
| released24 | caps-1 | 19363 | `2faf6880de4badfc19e9148606e71f6d1881cba56890b4377d5cc26140cb37a6` |
| released24 | geometry-1 | 47819 | `bfcc77cf9cf03d12a5b6de62e30a64d4c1ae9d00c81ac8873618268834af328f` |
| released24 | stage-1 | 47635 | `2fe8f5936eacf717a6906ecef2485b2a4f1573ddd50d937b3ab7636c4c255ccb` |
| released24 | shoot-2 | 65055 | `dfd69bb807ca194b262971dbd62c583231b0affe0559074b625d91d59f26c75a` |
| released24 | caps-2 | 19390 | `fbd829378514e21e4355ec59367a87eaa6e84dd1c470dee920657953043dd7f6` |
| released24 | geometry-2 | 48227 | `970b88bf3fbbd7769140cee9c51213a53fbcff7b30cfe0dcfbce481bf59603c9` |
| released24 | stage-2 | 48013 | `ace2586bd4f86fa53e85e6541e0a1c9f4840068a1f970add6dd263099e3f0966` |
| released46 | shoot-0 | 64882 | `b1d25eafd823bdad9982c5ee76bf3795c36fcccb67aaede7c4518905e57b0ce9` |
| released46 | caps-0 | 19256 | `30feb797340c186e5825238aa86b66c08dff27322d7e421b8e746c7ad7c2539d` |
| released46 | geometry-0 | 48465 | `f129d282bd2eaf0bbfcd8b2cc29108df44a869d555a685aa35ff9bdec06c6042` |
| released46 | stage-0 | 48715 | `5d0c564ae94f82f91613bd656a4e67d9c04ae52fa652bbe2dfc61258b8b2c600` |
| released46 | shoot-1 | 64894 | `8db44b73ce8ddda49d83a673661c0b73eab4fde362cacd85a303805eb96196f7` |
| released46 | caps-1 | 19357 | `5838b95f30b749c40f753459b84df495f651c937a393f2c2c036df2f209f24d6` |
| released46 | geometry-1 | 47690 | `6eb7f6656b9fb03b43dcd756aa306634a87668c2689e5ef02bda23b7ae3a43d4` |
| released46 | stage-1 | 47508 | `507523056fc9e99210c598da7b19d26454bd01801e6b12ce535fddbedb9c492a` |
| released46 | shoot-2 | 64947 | `646ee6f72cf8c8157e4f6101a32d28cceee4f67214913ae0408ef57f07010449` |
| released46 | caps-2 | 19319 | `2cb19f4212ea1518e65ee8f6488ef13f4d42abefe761a3d0539f0129f254d0ef` |
| released46 | geometry-2 | 48156 | `fa461ee47326dd4a7fc8495a38d91340e98c68bc06d2c1023a7de42d358e6ed7` |
| released46 | stage-2 | 48001 | `ff4d143b85fc43f3de6dd701cda9bb8595cf4ecfae2f70daab5fb10e22a955ee` |
