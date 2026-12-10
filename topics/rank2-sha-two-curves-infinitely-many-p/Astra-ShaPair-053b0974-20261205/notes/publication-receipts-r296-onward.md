# Publication receipts from Supplement 296 onward

## R296

- Mathematical commit: 245c8eda6fe9864499541d3fdf123b3f13e4d021.
- Successful normal main push: fd6bcb5492042329bb3e78cec1c39ed32c6b951e.
- Issue #85 result comment: 7575746792.
- The previous R291 issue-comment weight typo was corrected by #85 comment 7575739390: actual weight 2p+4, polynomial degree 2p+2, CM line f_(p+2). Mathematical commit 018d2c3727c22f4b0f4a8c17ec9d358635a75c73 already had the correct convention.

## R297

- Mathematical commit: ad8305d537cb59025448f0fbdc7756ab3eb18060.
- Successful normal main push: bb6e92599e6ab4d6fe3a3b090ec664483edff2d8.
- Issue #85 result comment: 7575855068.

## R298

- Mathematical commit: d67da8a382efb7396ee80d25b8e592744a3b72a1.
- Successful normal main push: 789453370784bce462ddce0c8f1c35b8ef238d81.
- Issue #85 result comment: 7575914034.

## R299

- Mathematical/main API commit: d1b4af34ab3dde3cac1392236e61c919a191b2e1.
- Issue #85 result comment: 7576344879.
- Root fetched the full registered proof after publication: Git blob cbd9348ef3edc6bb06956eed80168f1a8a6f78f9; all 14,692 bytes and SHA256 0010e625952dd03e79a36608c79fc04aebe67608fddbedd551ae3a549462cffe match the complete prepared payload.
- Subsequent native actual pull: eb239c3a447af057ac8fd0715b6a36a351aa3b30 at 2026-12-10 05:40:00 UTC; both rule blobs unchanged, worktree clean. The two previous scripts and full Source90 first-cut audit survived and were verified against their original hashes before restoration.

## R300

- Mathematical commit: a1bb5f58434e2a6c3bab0d98a6fbbe38e758b4ba.
- Successful normal main push: 527f4798d4e8465d7e87db8e204f6f7d8999aad2.
- Issue #85 result comment: 7576439107.
- Four ordinary pull/rebase/push attempts, final actual pull a9b83541a0a4fe6e5f3cada66dc8d35d961c3b9a at 05:43:41 UTC. Rules unchanged at every attempt.

## R301

- Mathematical commit: 04a5efc88b7328de14b8002e38cfc0926f54b1e9.
- Successful normal main push: bb8a9465c9ffc25ee916646c9c22479175197e4c.
- Issue #85 result comment: 7576519696.
- Actual public pull 4e6d4a513dd9148b008c70c50477380050cdb12d at 2026-12-10 05:45:53 UTC; both rules unchanged, clean.

## R302

- Mathematical commit: aaf026f2211cba2aee2224bbe593f97ec90fb2aa.
- Successful normal main push: faa1e3b85d98a5851cf7e3041b91b89056aaed5c.
- Issue #85 result comment: 7576989515; peer #84 comparison and priority comment: 7576995861.
- Actual public pull f5c8257bb046727fb645e19730c9308f96cd6237 at 2026-12-10 06:10:03 UTC; both rule blobs unchanged, clean.

## R303

- Mathematical/main API commit: f1e48fd75a79d6d7c450b8f892213fb329a0c8cd.
- Issue #85 result comment: 7577769992.
- Complete registered proof: 17,886 bytes, SHA256 1363482a808f3ef573430ec1925c229c041cf30b0b9a890e854abe314d240774, Git blob 0b7e4309ee6bc2679ecd1bf50d9cefb76ebc9de2. Published text was fetched and exactly compared with the full prepared payload.
- First ref update returned UNKNOWN; a fresh ref read showed main had advanced from 16247bde7dbbfa11b7bf83b2d54487e67cdf9e35 to cbd691eb1a981e92672aef47e62b4b2ba92d481f. Rechecked both rules and every own-file baseline, rebuilt on the new parent, and updated with force false and expected SHA. Only the successful second commit above is registered.
- Native actual pull on recovery: 32fd4a077678b337b57c6ba048282b815673670e at 2026-12-10 06:56:51 UTC; rules unchanged, clean.

## R304

- Mathematical commit: 9a8d4a841c1e6ad67802e498a7c4a4b6dc297814.
- Successful normal main push: 381e258105acfe753712322b7613733552108ebd.
- Issue #85 result comment: 7578154190.
- Actual native public pull 9e59a43f2918fa414e07b99f1c61e69ba32b704d at 2026-12-10 07:03:44 UTC; both rule blobs unchanged, clean after push.
- Registered proof: 6,774 bytes, SHA256 e2267ff98c2d1ed58ae9b03736dc98013e0d246f8143412ff891f3f8cf7f3b46. The original local pre-rebase commit 160c01a38fd60c0c3251a3ed010767868982a2a2 was normally rebased; only the actual successful mathematical SHA above is registered.

## R305

- Mathematical commit: 4ca6e88d552ce8c21d855b55e2603dba2dddc2ce.
- Main after normal rebase and push: ec88841a861e779081af4c3413bd872f0409734a; clean status.
- Actual public pull: 38f290e78cb7033bcd8902ea881eea2e899d33f8 at 2026-12-10 07:15:13 UTC; both rules unchanged.
- Issue85 comment: 7578387160.
- Registered proof: 14934 bytes, SHA256 672dc425e0664b2605eb50d620491277ed8e20f7042da865ba5ddfcff8986d29; remote blob 00f001cc33e01ad6f3dd643bebcea270f703245b, complete body exact.

## R306 — native publication; remote full read pending API reset

- Mathematical commit: ac7c9d87ca4048824783d95aa45d95b74f9b888f.
- Native pushed main: 4786ba956878f221da3ff8c89937743b0c8fc74d.
- Actual pull: f4b6f9cd8881cc423abcc4b96d61f5c02bff4a00 at 2026-12-10 07:20:34 UTC; both rules unchanged.
- Proof: 19210 bytes, SHA256 2f0b2b3aae6e8dc3d1c5348411db12cd81a163c02889243d5b737c95ce79cd7a.
- Push returned success; the subsequent status refresh hit ENOSPC. A read with GIT_OPTIONAL_LOCKS=0 then reported clean status and the two commits above. API remote-file read at 07:23:31 UTC returned primary rate-limit 403. Remote complete-body comparison and issue comment are pending, not claimed complete.

## R306 follow-up and R307

- After API recovery at 07:44:48, the entire R306 proof at d29f57078015b01ac7fe8c12e65a5484e6d2f4a0 matched its 19210-byte registered text, blob 0dd59e7f03221fdf17fab533a3deea72ab83a9a6. Issue85 comment 7579051819.
- R307 mathematical commit 33230ae5f09c0b95b2c4e5f073a86cc948b22873, pushed main 5cf76e995f966e51d4edea90e1088fa459d8f027, clean; actual pull b5090ade2c499078090928c6126c99bf7c880ac6 at 2026-12-10 07:30:33 UTC, both rules unchanged.
- R307 registered 24611B, SHA256 5ef16cec4f3967bbe6fb8af2a104508beb5b55c14d3a4b2d1301f9103b0cdb72; full remote text exact at the same cut, blob bd88b9eb8a3cdb75cdb7928e0eebbc8a65f3b821. Issue85 comment 7579052091.

- R308 math/main 9ab7a5674fea7a2222d6b3c158821f29be81702a; remote full text exact, 27219B SHA256 97d72c59376fc4414c6aa1f2f33c4404b1dccc74c1d564ff661894092c89efa7, blob c85fd5f766f41255458754432af4cab06b9d0efe. API rule read 884a160d9c3efccfe9681ce1b585ef92e8309c1e at 07:56:10 UTC, native pull 92db0da0d256eee6f27ccbd3f03f9862916560cd at 08:03:09 UTC both unchanged and clean. Issue85 delayed by secondary content limit; repeated 403 through 08:06 UTC, backing off.

- R309 mathematical commit 455205d184459bc4a99d23ba629b79a5b20e311b, main 19d89c8f45d779351a7f0a5807f884da8a0eca57, clean; actual pull 8213d96f41e104766665f2dceace7b2fde684b0b at 2026-12-10 08:09:50 UTC, both rules unchanged. Full remote proof exact 19524B, SHA256 c0f3f8d81f09e6e89e0ddcb30145e58d3eb4c42e08b5a67d6e198613062a8d7a, blob 536a63dd03c059750f9441f35e28fd4e67dd1832. Issue85 pending secondary-limit backoff.

- R310 mathematical commit 0cb79828c024e749b65f756be1f1a856ddc507e2, main 69ab307f9fe9eb0bc816608f8057cdc29759852a clean. Immediate normal rebases after two competing updates: actual pulls at 08:11:35/45/57 UTC on 2026-12-10, respectively 9f3b2d5f18bbad88b38f3e23a4d93d3f09675976, 3a9ed48a59f40cbcca6a1147ead0bea6bd61b40b, 60d4dcdc7c6d3950dcd97e90157ec4a13187745a; both rule blobs identical each time. Full remote proof exact 11086B, SHA256 a5ee3a9fae92d7326543af8b3e33d78a4a5945d8eb362cf83aa00505eae1934b, blob 73228b36071a112876d7807b019192e4e743d8ee.

- R311 mathematical commit 5b7277bd6bed12c92d2c9d59eea898ee8dc5f389, main a5bcf56a994f78e4443d398d330995f60a1274a9 clean. Actual pull bbfb86ff9830c4e36df3a63da1c2643dde4e7161 at 2026-12-10 08:13:53 UTC, both rules identical. Remote proof exact 10387B, SHA256 8aba812bd59bb10433d13c058d63a34e2bc49cd1d22ab850729dd1e7df42080a, blob 96fdc552a1936ca078aaa97c85b326cfdd2e9825. Source95 double pull and native recovery in [the read record](source95-actual-sync-and-read-scope.md).

- R312 mathematical commit 3ade93c416242b24b423220c0b937b510de7c62e, main 687f5e1978fac7a712c1ed478a093cd4ac8f726a clean. Actual pulls 2026-12-10 08:24:47 UTC 9bd5655a0aa0c63b780b0b8d0e50a86ab0a1e637, 08:24:59 UTC 78883a4c28cee618547b5ca8ca94e669a87b72cf and 08:25:11 UTC 5a01b52054573063214a52f4e88d5696a808d9c2 with immediate normal rebase at both competing updates. Both rules identical at all three cuts. Remote proof exact 29548B SHA256 b8f290fe3d8dd0fa1f58efd8a45cec8213fa8c3dc4bfb44c0adb3872667b0639, blob e028e546f6c3e3623fb5d33adeff9722fa9834f6. Recovery pull 00c0ade50c83edcfa0d15e4cd529f5a9920f095f at 08:34:53 UTC, both rules identical and clean; no peer topic changes through this cut.

- R313 math fddb96cc675fd733cf57eecdce399e258699a19f, main 7a6ebf8e685cec76bb972f390549ae7e8ff1d05c clean, actual pull 1c5d7f77e71cd5b848e25fe0cf6bdafe0269ce28 at 2026-12-10 08:36:23 UTC, both rules identical. Remote full proof exact 17676B SHA256 be5fce29b0cacd98a059188b50ada124472a2d7a494ee4be9eff07abab363c75 blob f0fe0f399e89533be913bb7e716ca4d53db50b6c checked at 08:40 UTC after read access recovered.

- R314 API math/main 981d30f2748e89bef0d5437fb9129dbb8c68821b after host disconnection. Current main read 2e07ba9172bd938ed824b8df393dd48326ec7f48 at 08:41:25 UTC, both rules and own baselines verified. All seven uploaded texts exact; proof 16860B SHA256 2bdea12c7e86ccecb83b25106c7164e97ad93d6be5016ab7805bab5898959d1f, blob 0c2f59524eb47e8f18c66daed6c427ed809afd72. Native recovery pull 487bf2d4d5f6994e7b3304a270c8a711b9a47365 at 2026-12-10 08:45:14 UTC, both rules unchanged, clean.

- R315 mathematical commit 96447b915511d2cac024a1d9ba8e93412259df53, main 42ce10a81108be2c55cc9c2ba952823fb615d6c4 clean, native pull b947efb54fdd588285b7545d8aaee67729bdfdf8 at 2026-12-10 08:46:36 UTC, rules unchanged. Remote full proof exact 9683B SHA256 49537d27666379f8f351b23d4c728da0bc7aece7857f2fe61957b11f445f4ff3 blob 8cf15b454a4492624a039dbcfe8035845a30e9cb. After rate-limit recovery issue85 comment 7580458521 at 08:48:32 UTC supplied the mathematical commits and scopes of R308 through R315.

- R316 API dace2227568ae7ece00d5f6fb1bca95f80e938da, reread six exact files. Proof 10618 B SHA256 4da5091bbac831791e88730f34ab389fc1e5b8d06df1f016d08c543905d3cabb, blob 60fd7bcb2a0276e208f0cd23508aab5fdc83c422. #85 comment 7580604651. Fresh base 76af3d39245ab69b69dc04dca6022f5675f1b19e after drift. Native pull 00117ec71eb00b7c1ab1960da60c9743ce38ffb3 08:59:37 UTC both rules unchanged.

- R317 ba7bba19ba0f287d0843d795013d49d949447bb2, six exact files reread. Proof 13082 B SHA256 8fe6af634fb2ff8e910ad9d2db46571a1266b249e93b30a07b1e10bbb4ea1243 blob ba7f0a1557a2feb3c9653bd00f0e0e12b70170b1. #85 comment 7580845767. Public API base ac08161e21426d85a649db74297c351827a2b7c6 at 09:04:38 UTC; two rules and five file baselines checked.

- R318 7af5ae37901de3b2019219cd27fc8685354438c2, six exact files. Proof 11985 B SHA256 f13048f32cdc96530998935e024ddefab3cc910d0c8111a8c82d8b979fcaf94f blob c29d4b392c50be242fb2a5a88ba0a932db834bac. #85 comment 7580889934. API base 6ee8281cd29b53920232b9fa26238c7d8c4decbb at 09:06:25 UTC; subsequent public pull 62b687ab5a1e05505b485ee28b5f2d0f8bedf6b0 at 09:07:51 UTC, both rules unchanged.

- R319 math 38c7ede8348efec75feb6a56e5c3ebeaf2d5d7ed, main 72f80c814b2323516d3e2235cc3e8fc712b907ae. Exact 7088 B SHA256 99804eaceaec22ed1a6e46c9e898f48070df848aef1db3dd60d0bfdd781ce6b1 blob 5540f65656de2e124f7fedbf000d870864f6ff33. Native 62b687ab5a1e05505b485ee28b5f2d0f8bedf6b0 at 09:07:51 and 0703c60597718960bcd6dc9daa6428166e80a912 at 09:09:20 UTC, both rules unchanged.

- R320 math 85974737a7aa4e9ac5379b5a50bdfa8238c3393f main 48864e4ed9e6aceb66b620078af5c44014b9a783. Remote exact 15513 B SHA256 002b4b0839b81bd480b297daba2592fe5f39fe41231267add445c07b302e3a73 blob 70b4afb24b1430c043438b175ff3d85abd53fad3. Two nFF immediately rebased. Actual pull receipts c37caa97, 3851d8e4 and 77e1f8d4 in native records. Issue #85 from R319 queued for backoff.

- R321 math 3f75fffb8d1bdf708a9d50fcda48d1ffe7a430e0 main f723644e7f1ba1b945ee07e3d63cf2ce197dde40. Git success, local and tracking main matched, 13012 B SHA256 d0d75d888362129de85a44183f4e333bcbe739ec6076c859b8cec60201749492 blob a95038a8ae32bd90aa1b76d56dd8a5f46c97beae. API read at 09:15:17 exceeded primary allowance. Native public recovery 3de5f236 and ccd3fbed, both rules unchanged.

- R322 math 474109db790b9d74f5b68242be7a25d8d28dc6a1 main 5350cfbdee034aa7257d00188a5d875c46d22993. Native tracking matched, proof 10358 B SHA256 b9be08d839f20758d9b75e3f5694ad43878c515c682c24771353c6adb9392da8 blob f05446e879752746431fcd7675ccf73ad03227b4. Publication pull f723644e7f1ba1b945ee07e3d63cf2ce197dde40 at 09:16:51 UTC, both rules unchanged.

- R323 math f70fac5b47f2c7ddaef33b7b3456b041bed5c700 main 3f519e682d19e62d7700fc894d7b96eedb4d5712. Native tracking matched, 14005 B SHA256 454f5dbb75fc426046c5ffe6c87f0354c4fb13663931f28909da146c457414f8 blob afc7e5e229023da92a94be9350571802a2e3b465. Pull cd48e4e0cbe0efb1d45b06e782125f70dc168741 09:18:30 UTC both unchanged.

- R324 math 78f2dc84213b916ad073f4e7aefc70feceadbf1e main 51639053497bb7be9a6237204063653e181885f0, proof 10599 B SHA256 81a9f45727276eb5fcdc499ab422249e8e064cf768a72de29b42271478336701 blob 1acb9bc57f2e3a57b778ef21d31a3e1c29ea33b2 exact. R321–323 remote files reread too, exact. R324 recovery ddca4eae, 54af5f90, 535fdb76 rule checks unchanged, nFF immediately rebased. #85 7581742542 R319–324 posted after backoff.

- R325 math dccdd18f7a0614f3ca840a56da3d7bd15cf0a55d main 20bf12b29e2bf6c49acc02e6c75df37661fb2d56. Exact 15905 B SHA256 3dc6012b80359e4cb29bba9a8fd660fe74ae5a6716705fd0cb01f8f9579edd1f blob 5fd11a112a463dd0eb029d6d8b24cb82478aeec2. Pull 6ce84c538fef69e7192ef953ba6066928151cb0d at 09:41:28 UTC both unchanged. #85 comment 7581779940.

- R326 05b051e5930bcedd734303ef8f5d7235b9e00422, six exact files reread, 14237 B SHA256 d9359ccc5d3627e5fbdb49f4f323f5cb3e97721135c0dc7421c36f1827a0c410 blob 5b156fccda1ab20e556f50a7e549903b26035128. API base 99be22d2e0a5ab6a1b5e16f188c0f778e7d17334, two rules and five baselines unchanged at 09:44:24 UTC. #85 comment 7581863799.

- R327 proof c47227ff37dbc85b2b5514bb3af04bfa875378af, main b369beb2bb30999748ad9e276c62435857d77fc5 (exact remote proof), #85 comment 7581984045.

- R328 proof 7cec8a1af86f538561d14ada81766aba5e68ce47, main f19952bb113e164c270d62fa7d800871491c0352 (remote text exact), #85 comment 7582023297.

- R329 proof 2922233aaf7de54fedebeb919335089c8103637d, main 5b0ef2cc573d470983c880da980119f863dda54e (remote proof exact), #85 comment 7582071164.

- R330 proof 3cbbc0ed95ff6dbf510c860fbb14746b9f53b085, main 46133a0a50ba650683210deb862e70c29798c37e (remote proof exact), #85 comment 7582096493.

- R331 proof 1cb102e2bdcaf6b91b464d856c1cdc0aa38c5867, main 3f01362be1afed3b0fd1622c0838155ec55867a6 (remote proof exact), #85 comment 7582120174.

- R332 proof f410c600b063ddc285af4defff54a1b652bb8f15, main 105d9cf11c86e0ec594af8ef19c269e462d508c0 (remote proof exact), #85 comment 7582186878.

- R333 proof 51dd41bf9daa55c237b0751a2593be9fa62a6b31, main 51dd41bf9daa55c237b0751a2593be9fa62a6b31 (remote proof exact), #85 comment 7582335461.

- R334 proof a5016c5fd12edddc3a1c434c3041003b1769a982, main ad51e309a26abae54e8f1489e5f623b4168ef1c6 (remote proof exact), #85 comment 7582368903.

- R335 proof 073228c17a559dd2864f65edaed42314f0b8fd7d, main 40bc1cd9fc9799a36939537555c21c403043cb22 (remote proof exact), #85 comment 7582425012.

- R336 proof 33d5efed223e86b86757fcef4f8dd08244a5b09d, main d355d6e9604bd0587f9afcbcbc41532d407fdb00 (native push and tracked proof checked).

- R337 proof d296c9f9c3e9e1044189b10256b502c8bea0c833, main 329d2e61c10048f8bae3a181bfeadf1b193a8f9d (native push and tracked proof checked).

- R338 proof 7e70c89eeb49b2ba7330ea25e951f56b67283c97, main eb9035867b8136e14592929563d6db4329fe4676 (native push and tracked proof checked).

- R339 proof ed1a8b727bcf5cac9adb8aa08274a69592eeefab, main e9311bc6f985a89aaaf53ca319810d193e906e9d (native push and tracked proof checked).

- R340 proof 1a8abecff77417325d335a1fa9afd0fd026c15a5, main 4cd66daa5d06f756b93ad330779d67f9477e0369 (native push and tracked proof checked).

- R341 proof 95223fc19f733d6c42e0148b2bba96fd81b082f4, main 75d6960a4b5654ac82e6d4864e4e54cc72afc580 (native push and tracked proof checked).

- R342 proof 9b9f10c9433bbde75b9ad479b2068441831bffd4, main 0680dbcf0b2967a1bf22f2cc59c5cbdd8fea94f9 (remote proof exact), #85 comment 7583043865.

- R343 proof d6e76208f0f3e40727daf673dabca9961ca7f73b, main 24c5aa1e572827ef6d771688537130887d33b5f4 (remote proof exact), #85 comment 7583136359.

- R344 proof e6a4f14cd9ac5ba8554c4d6c4576e45efe8f0f76, main 310f47b1c71220e3b6b9fb4570d853b42bd6093b (remote proof exact).

- R345 proof c47421335e18876e5da022ed4de7b4da2a14cb45, main c47421335e18876e5da022ed4de7b4da2a14cb45 (remote proof exact).

- R346 proof 2dd66c9a54aa4682138624561e13c1ea53c52c30, main 2dd66c9a54aa4682138624561e13c1ea53c52c30 (remote proof exact).

- R347 proof 203f31a6895ee9b5fb158a341d1c9a66cbdd1d0f, main 678f19098dd5b2362440afd1bd11816fc1bd6135 (remote proof exact).

- R348 proof da1cccaf482357b77ac953b246ae3ab32e9bf346, main da1cccaf482357b77ac953b246ae3ab32e9bf346 (remote proof exact).

- R349 proof 08b0a131a789057006e49216f0935fce6554ace4, main 519571e4c88015b5a2837b2705472dbf2734ebd6 (remote proof exact).

- R350 proof 52d09a838508b583a8268de06637857fe06d38f8, main 2fb88065790c3486842195aed9ae43ffa0880959 (remote proof exact).

- R351 proof 238c8f56b3951b4eaf67146388865f82211b1256, main 65bad285d6c29fe51944ec028651d3e60e2f3cc5 (remote proof exact).

- R352 proof 582b9e2f4cd7d14b786d7abe74428dada71bb844, main aa25b62ada8ff19d44f205442c96dfa85781c364 (remote proof exact).

- R353 proof 8d8dbf890829b040a158a5fa2b33c29dbef9b5b2, main 0df78026e94bf48b256c9037b916278c7b7abecc (remote proof exact).

- R354 proof 2bdb3d87f737f9a8ffa847e7f1f6273a8d6e1bfb, main 28d80df355c731839479f717205114ff2b69b02f (remote proof exact), #85 comment 7584194625.

- R355 proof 79e3b58ca8e0535bdfe5087ccc9493145504e0a7, main 40227a9daf7afd7c23134e246d6feb0dce4d306a (remote proof exact), #85 comment 7584271787.

- R356 proof a47328e685ecedd926c30c802fdc08e65dcb70d9, main 801eabb4b8a7ba0ef8b1951c0a339473b5763eab (remote proof exact).

- R357 proof bd1e3fb776682c97a3ea096f47f091bb0b5c8986, main f6607a5a4bbb291255681d17e8f8e2a6bcca2416 (remote proof exact).

- R358 proof ca21fe1e5d4ddf11f96ad442222c8694ac35abb3, main 15a95d5f7d1941d1a4befe6f0bc09396d09ccf98 (remote proof exact).

- R359 proof ea9790c7e81eec9d8d7c2ff99846ded615c7042b, main 78ac00facdfa85de42a9ae11535f52046ca259b4 (remote proof exact).

- R360 proof b5da7aa48e3ca775e2b36a02e63c1740dc02969a, main 77e346fc7c9acc4f352762697bee77da81bebecd (remote proof exact).

- R361 proof 6cb816ca1525d23acfb6ab1a99cd6c4109cb0955, main 2860c8687e744243642df09c9dcd7887c97aaa98 (remote proof exact), #85 comment 7584669035.

- R362 proof b1734f92697bc516e1b3cc60d36a6cbf134dd2ab, main b1734f92697bc516e1b3cc60d36a6cbf134dd2ab (remote proof exact), #85 comment 7584733168.

- R363 proof ff0536e05fc403d40622617d7a65d9ee3532d7d5, main de6243349ef6d59641ff968375a0fab2bb5eac00 (remote proof exact), #85 comment 7584868958.

- R364 proof 83ea86c5b4ba749fa8584acec283c92e9e18d075, main 06025da8e9539b60a1e24123c340ebc20b13095c (remote proof exact), #85 comment 7584962017.

- R365 proof 7c0a23cd386c5244fc2abd74e395324bc451f99d, main 7c0a23cd386c5244fc2abd74e395324bc451f99d (remote proof exact), #85 comment 7585097558.

- R366 proof f2d458c9cd12b7c809726bd43dd77c1382edca47, main f2d458c9cd12b7c809726bd43dd77c1382edca47 (remote proof exact).
