"""Restore records from fixed Git commits."""
from collections import defaultdict
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
from archive_restore_diagnostics_4f20805d import git_transfer, record_failure

def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def iteration_alias_records(task, registry):
    """Expand the original correction histories and their exact tracked relative links."""
    if not registry.exists():
        return []
    doc = json.loads(registry.read_bytes())
    owner = "Mech-q151-4f20805d-20261202"
    plan_path = "parameters/retired_free_phase_iteration_candidates_4f20805d.json"
    source = "873ff642c37d335a775f64b035b49e1f4b04e054"
    info = doc["regular_registration"]
    if (doc["schema"], doc["owner_session"], doc["source_commit"], info["path"]) != (
        "q151-exact-git-closed-phase-iterations-and-aliases-v1", owner, source, plan_path
    ):
        raise ValueError("Different phase iteration link registry")
    raw = (task / plan_path).read_bytes()
    if len(raw) != info["bytes"] or hashlib.sha256(raw).hexdigest() != info["sha256"]:
        raise ValueError("Different original iteration and accepted point registrations")
    plan = json.loads(raw)
    if plan["schema"] != "q151-closed-free-phase-iteration-candidates-v1" or plan["owner_session"] != owner:
        raise ValueError("Different original phase iteration owner")

    directories = doc["directories"]
    payloads = doc["relative_link_payloads"]
    for directory in directories:
        if not re.fullmatch(r"results/runs/[0-9]+/extension-1-[A-Za-z0-9._-]+/output/points", directory):
            raise ValueError("Out-of-scope phase iteration directory")
    rows = {(directory, i): (size, oid, digest)
            for directory, items in plan["histories"].items()
            for i, size, oid, digest, _, _ in items}
    records = []
    seen = set()
    num_links = 0
    sizes = {"100644": 0, "120000": 0}

    def append_record(path, size, oid, digest, mode, target=None):
        if path in seen:
            raise ValueError("Repeated phase iteration registration")
        seen.add(path)
        item = dict(path=path, bytes=size, git_blob=oid, sha256=digest, git_mode=mode)
        if target is not None:
            item["target"] = target
        sizes[mode] += size
        records.append((source, item, "retired_free_iteration_alias" if target else "retired_free_iteration"))

    for original, index, copies in doc["groups"]:
        if (type(index) is not int or index in (5, 6) or not 0 <= index <= 144
                or type(original) is not int or not 0 <= original < len(directories)):
            raise ValueError("Invalid archived phase control")
        directory = directories[original]
        suffix = f"/cycle_{index:03d}/progress.json"
        target = directory + suffix
        append_record(target, *rows[directory, index], "100644")
        for link_dir, payload in copies:
            if (type(link_dir) is not int or not 0 <= link_dir < len(directories)
                    or type(payload) is not int or not 0 <= payload < len(payloads)):
                raise ValueError("Invalid archived phase link indices")
            link = directories[link_dir] + suffix
            literal = os.fsencode(os.path.relpath(target, os.path.dirname(link)))
            size, oid, digest = payloads[payload]
            blob = hashlib.sha1(b"blob " + str(len(literal)).encode() + b"\0" + literal).hexdigest()
            if (len(literal), blob, hashlib.sha256(literal).hexdigest()) != (size, oid, digest):
                raise ValueError("Different archived relative link " + link)
            append_record(link, size, oid, digest, "120000", target)
            num_links += 1
    if (len(records) - num_links, num_links, sizes["100644"], sizes["120000"]) != (
        doc["regulars"], doc["relative_links"], doc["regular_bytes"], doc["relative_link_bytes"]
    ):
        raise ValueError("Incomplete archived iteration groups")
    return records

def check_export_manifest_outputs(task, root, relative, records, manifests):
    """Check each restored scientific export against its original producer member."""
    indexed = {info["path"]: info for info in manifests}
    original_hashes = {item["git_blob"]: item["sha256"] for _, item, member in records if member == "run.json"}
    outputs = {}
    for _, item, member in records:
        if member not in ("completed_k17_free_export", "early_family_probe_export", "grip_refinement_detail_export"):
            continue
        name = item["manifest_path"]
        if name not in outputs:
            info = indexed[name]
            local = task / name
            raw = local.read_bytes() if local.is_file() and not local.is_symlink() else b""
            def matches_manifest(data):
                oid = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
                return len(data) == info["bytes"] and oid == info["git_blob"]
            if not matches_manifest(raw):
                donor = info["publication"]
                if subprocess.run(["git", "cat-file", "-e", donor + "^{commit}"], cwd=root,
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
                    git_transfer(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", donor)
                raw = git(root, "show", donor + ":" + relative + "/" + name)
            producer_digests = (original_hashes.get(info["git_blob"]), info.get("sha256"))
            actual_digest = hashlib.sha256(raw).hexdigest()
            if not matches_manifest(raw) or any(expected and actual_digest != expected for expected in producer_digests):
                raise ValueError("Changed producer manifest: " + name)
            outputs[name] = json.loads(raw)["outputs"]
        entry = outputs[name][item["original_member"]]
        if (entry["bytes"] != item["bytes"] or len(entry["sha256"]) != 64 or
                hashlib.sha256((task / item["path"]).read_bytes()).hexdigest() != entry["sha256"]):
            raise ValueError("Restored result differs from its original manifest: " + item["path"])


def restore_catalog_locations(task):
    """Restore forty-three immutable bookkeeping catalogs before their original validators run."""
    source = "1256228ff0ef0bd5dffff5566b4d5afb287d76b3"
    entries = (
        ("results/source_receipts/archived_completed_transport_and_publication_reports_288_02_4f20805d.json", 99284, "11c871eb8cca76a09a27c7f242ce30e65cde604d47c71c5cc318282cfd35bb60", "1ec96062bc72563473203d3f5ebf792f087fccf5",
         583, "7b31ab72ab1295f7bdd132cff74c11d4aa3316d77c7b5e547399bc417a348dfe", "d6ea81ba033663bc58b81204f26ae149b8b674fc"),
        ("results/source_receipts/archived_completed_transport_and_publication_reports_288_01_4f20805d.json", 94112, "63c6a6601e8b1bf8c4a2f0b586069d72850cb8a9b68def595d643490b4cc4521", "d301913c60470890c44d907db23a8d62d0e9a574",
         583, "d6c1a192b9b6eaf8f5ca7596ed89204c7b134e19c9ff20b4e721fbcdc4c58149", "8e0b153d6a41a1c21d99cadb4afd77446a5de99f"),
        ("results/source_receipts/archived_completed_corrector_cache_read_receipts_4f20805d.json", 90118, "9e09a8c2fcd08b7b25a6b94091fb7e3306b0a5e262238f7f8dbf28e58f900ca4", "45d0489887d7ad4d10a884dddcf13b696f3ffc67",
         572, "fff779dbffc5c6fe5e54e8e69d970c84f13d86e4dd3cbe926d02ed46ca419951", "b461d221085ed94b1b7ddf2fb965ce45f1a5c6df"),
        ("results/source_receipts/archived_completed_run_operations_and_merge_receipts_4f20805d.json", 97391, "73079e332a121626045735b224f3dc5fbd452ea123296d444a3630a2c7464b95", "8ba9e4ebb568b801bf1620e470f2d55d1a5ef18b",
         576, "c21bb204609b2edb4006e144fe48c1b5cf31e8cf3f63d5eb96fb51317dce43bb", "bf05a5a855e356bc1e7678053628514466a682a0"),
        ("results/source_receipts/archived_completed_native_capture_environments_01_4f20805d.json", 52792, "20f541f9dfd15027721cb43c579a741a709a8dcc2543ab58ddac85c3e416ba98", "56bd972b8d9cb9922cdc659c1d929e0942449810",
         573, "3e13eea5e6bffab138e0185fb93866ac70b25ffb1bd5b874df7711fdc2f47e6c", "eb48b31e1749cbb99ff2ebcdddd72c83430e261c"),
        ("results/source_receipts/archived_completed_native_capture_environments_02_4f20805d.json", 52985, "b763b4cdf2db9144e5ded88c6a19f66d20aad4d75f76d6b47e5d8811a0a3d88f", "8eee739489d1f17a3d33e1598a37cb6121bd6b9f",
         573, "510b168de02b74e534490e8ab0077789002778f72730f8ebaa63b859816eaacd", "fc4ce93eb00af5f05be96b3ae7afa69ab8689d4c"),
        ("results/source_receipts/archived_completed_native_capture_environments_03_4f20805d.json", 53115, "739aac65d0c1cff9953d3d3c9b32414c14b54668fef722011ea6f2c4d2464b5d", "b6b01a940194506e179d8d204c8e2916020c3137",
         573, "e62c3b2f0c0571ce1160a1b26b4709ecffddab4f0c7be17488ccdc579afb35f0", "42edf76c48eb82dc679e1816656a0cc5b24cf8c3"),
        ("results/source_receipts/archived_completed_265_reference_copies_4f20805d.json", 79648, "1d77efaa64f25698aef960e3d7df4b40ee19d3fa8dede086cf66e415bf587aaf", "d3ef6a61053b364a149ef63c8bf9c9bc3eaabde5",
         563, "d5237252e2b1c987fe9da5cff461e8e17dc076e37476e3ff54ee65f2a28a094d", "50b22e652fb5d59b90ed8cd69023d092b5966792"),
        ("results/source_receipts/archived_completed_progress_bodies_4f20805d.json", 97922, "bc143c570630d448f7e438a405c425046a387cec27c494fdc0318c4f6ac15c61", "836862c67c64ea644d19c52772c9a1f5db61527d",
         558, "c626753d9726eb68dc0c749de4968160f3eddbfb67117334aeadaa807700b818", "231085dc54afd39400c1382e5a9d5c5782f1bc5d"),
        ("results/source_receipts/archived_completed_source_timing_and_cache_reports_4f20805d.json", 71442, "d5fae20b4b0cdd1be905fb0d53e694d8372cab22df8a5261c4032266b78b7ecb", "8d5c7e6b4de13b803f9e72c279982509c2fab2d1",
         574, "677527585bb4c847093271c5d338e2fadcfce312249601304ef07042c37af9f4", "5e2c6e8e8cfd057be8cf5412374ae0d6b92df54b"),
        ("results/source_receipts/archived_completed_numerical_block_member_indexes_276_4f20805d.json", 55516, "48d4d94001a2124fc6cb2951db8a3e54c01ba57c21da786265b856028902d321", "71fd745324d70d3e898241a7f62606c37537b616",
         577, "e1d2c1732a540de9f9f314e941759b1b59e2fcd617b18968817a80313c8e369a", "50502898241968208bbcc9692a28f7134ed50650"),
        ("results/source_receipts/archived_completed_fold_block_indexes_4f20805d.json", 51639, "f09e7c4457512a3b83f46b1870baf2ac28db0d2da47b088ca04b7dac093f548b", "434b3605eb158e351b6524c42548b0f93374fcb3",
         561, "8dde35f818785041de078ad6758aa2bc5ff806f876eeed41dc995d05ae1730c0", "9c25478d456f03d7537bee2cb054de2cddace68c"),
        ("results/source_receipts/archived_completed_native_capture_environments_04_4f20805d.json", 49171, "0a4670352909186934b6f456dd4d54701ffb55438b6fc60ed2c7b5ab53a107dc", "7f439bbbc4bb5305d443154c8f265cc7c685bc3e",
         573, "65cac57f67f3c128c06d6c26ff738726ccbeb332dffd8286f61df1e8407b1ebc", "255a1e8f15678150886048693970515dd0eaae28"),
        ("results/source_receipts/archived_completed_grip_replays_and_phase_plot_records_4f20805d.json", 48222, "3190cb125fb31aaf0bc04dcaf3389ce3952eca80e2b31565edd65db80a5a06a0", "548c79a2bce7964b7e217697b05323a700d14de2",
         578, "26c924aaef33a357a4d182d41f568f482ce40ba21fd01de645aa2a58c0a4373a", "c76fd33236da6a0e8b39636bb9010d7dc7e8f709"),
        ("results/source_receipts/archived_completed_numerical_block_member_indexes_279_4f20805d.json", 40835, "954ecaedb3bcb23ce0d4a0bad3b05315cd6b3865ab45c0897bb3a6862b16751f", "edd1e15035fcef2a56b9876937491a31081cd098",
         577, "a37f5229edaabea063595239c80bfdcc250e3390000ab67343257d36cc87eb87", "804f66d1b7b1a4fb6a059af8895a3e00ab09d69c"),
        ("results/source_receipts/archived_completed_runtime_and_coordinate_transport_checks_4f20805d.json", 34679, "013e8e7aa586fe6ea70ba85053df4fef20ca3bab0313f1cc552ff195fa1b03a2", "ed1f8f6865ec18baeeeb0e210d47142a77a292b5",
         582, "06f9eff0805e073f943def8997e6875eb9ca7ef154e840d1506091ff000ca81e", "b76f88fdbe91f475dca29fbf24535fd83084e0bc"),
        ("results/source_receipts/archived_prior_cache_and_closed_point_diagnostics_4f20805d.json", 83603, "c46c7dbc16438a8e6bb674ac4783417d19f6662cd80bf9c04142407ed53e0781", "603360aa53635f55e3fc41e6abb4003b9fafe1e5",
         573, "f706d1c5d9e895b6e840b3e2b99613ba7b7bedc567411f65242fc91653618dda", "f8808b79b6bc1cf2c863e324a87a8ae9dcd4f35c"),
        ("results/source_receipts/archived_retired_held_point_spectra_4f20805d.json", 78530, "0cba8c1cd5f9dfbe718c45928d5ea612e05f3eaebf9372fb566f1ea6a7c96f20", "13d7ebd3ec133d837e1c8aff7196a3a08d72f2ad",
         559, "68851eec32650a2ce4acafd9a5be058357f9faede7c4da7a9e027e7042274f8b", "a3f11ceb02d6fadc7d8b9267d66d670ffd1d5d7a"),
        ("results/source_receipts/archived_retained_sources_and_completed_operations_274_02_4f20805d.json", 78367, "5213d4ee89a42e8e443733a7404d62f3f97bd23818b59b054dfde058ad7027e1", "3554f7b71f1c1520858761847019a042d5f85771",
         581, "9a0d1f545847ea91e9f37b98708695057a3c0efd208339f020e6b887cedca94b", "14e771af81ba8a6413b6393248e6bf1316d66cea"),
        ("results/source_receipts/archived_copied_chronological_node_receipts_second_set_4f20805d.json", 77763, "98c499c4db57b2ceef8c86306850f5c115201ec75b5e86887c3726ae5e793957", "2c82fd0642aa42eb8fcacc9972eb8a97caa3a5bf",
         578, "bfff2bf475bb59e440c852a91e333b97ec2f6864ca4f05945c61e671d81f0f39", "66872412906dcf1e6a413792b0bcc9c09fcae128"),
        ("results/source_receipts/archived_retained_sources_and_completed_operations_274_01_4f20805d.json", 75937, "ac82cbe5b7211a8530678ecfdacd7cf6c93e3fc6759a75a10524d83df97d9f2c", "a22e4efe65d7e185f13c4243bc1ec16045272422",
         581, "1ab816316aa20b88dc837bf84e758856e47f350ec23f16896ddb17705c20df1f", "3c149c1b6175e4c4ad6cdb37e90df425d1828b0c"),
        ("results/source_receipts/archived_saved_field_index_members_and_completed_runtime_reports_276_01_4f20805d.json", 69078, "6379802bdd3cb4cff6222c48dbf9bc87c5a6f6acffef3ebdc54bd9531465e474", "c1a3db75c52ef001e5c199944b3ea798edd2467f",
         595, "342b110a67104086e8bc132b212000a3de52f2656de520ba49eee0b4a06c4e0a", "312a48a73b8b2fb5ff9196b1adda7bfa5486e2c4"),
        ("results/source_receipts/archived_accepted_phase_search_diagnostics_4f20805d.json", 61825, "c03fc61530781839e65cc8b40ad86bd658e5ba389491e4a2a5e9f614077ba40d", "42987aba357654efe5e8609f3dab67062a55c65a",
         566, "c90f7922180bcfe4d1400bb817efdd7934afd73ade0f30982a2b3c8ad03d7587", "4f2c99195bb2825ae6712389bdecf4180e575e6a"),
        ("results/source_receipts/archived_workflow_censuses_and_completed_transport_statistics_4f20805d.json", 61433, "af47ada88673787bcae8526f046b0feb4200c3c067e5fb3cd2d9ed7619ce173f", "97f027e575f8638c65aee9fce997efb524efa011",
         585, "6be502088ccb29632b05950ab3dd1b07639c1f916581be761f9b0fa4ffa52dbd", "2d8133ccc5b13346b9feb8e5a77bee0da48d959d"),
        ("results/source_receipts/archived_identical_registered_source_copies_270_01_4f20805d.json", 57806, "f950d3f936de4de8a8ab2e52152d86704bbeb64530ad5d8a160f43cc4b45ffa6", "72b8c690e841770bb1664c9e9026e1dea9916ade",
         574, "1226212c7fb11b506676a851b3c9aa6fd041b759776f19a75ee384fddeb73d27", "fb949b8da4e0a29ad8f66911aaad35a63f07f69f"),
        ("results/source_receipts/archived_identical_registered_source_copies_270_02_4f20805d.json", 55702, "bff812cfddf9e4d66b737dae7cb08611810079b622d26ab9cc786d87f20bcfdf", "4a51c3d9271286f471191c9ba4da0b881c24c0fd",
         574, "573895016f837594e33ef51bbf1f0d673a39e7a49c1a895a8c54d39705f2fe37", "37db59b071ba072039fb7f65261aac51f1c6c4e5"),
        ("results/source_receipts/archived_retired_work_diagnostics_4f20805d.json", 54517, "cd6c926bf9d9713bcdd4772ea91957c6f251e2b24fe4091dcbce6be692135998", "14fbf0f417f72a31dc892f61bfae66088a5d6bac",
         557, "5a3fbcd0d5da0bddf8e0816f7e27d1f54370ad008d614f353c72ede3bb87db1a", "26148ae84ff2dee52211703571e174cd35578ffc"),
        ("results/source_receipts/archived_identical_registered_source_copies_270_03_4f20805d.json", 39490, "56c9db9886767d2125938e34f40b40ff461f26b377fac3db4dad643d237fdd59", "c3dd91e001540d80f60e02a561b5d85961c3a42b",
         574, "cf24ad2c335ccaaff9ee542dbba83a2894ddf685f4843407d39d6768f7028845", "4a8553795503ecb1e561617d838cfec278fa28c8"),
        ("results/source_receipts/archived_free_phase_iteration_alias_groups_4f20805d.json", 38641, "88b8f59d5086853dfcef9df865112f0809a09695601b98d4be1b8681cc6065a8", "39c3632a6aff73bd2c46434fa98dfe0c471d74c1",
         566, "6daf084a61cbda29b07e7a3c01f3d3e51779010f376043b165df72092fd90c20", "ebcc9d35b5ea5b88529d32224eaad300e9d81ad9"),
        ("results/source_receipts/archived_retired_phase_search_groups_4f20805d.json", 36714, "d6c87abc318381818ef2842fb1b505619d58d12099dc049f402be1fecbd87dd0", "ddc994ef92748ad3d162411437f5584c6b16a732",
         560, "651ea1ff4fd2e12b193399823b0060a93f23b79511fd0f8d1599e23f6f95ff66", "bb9771692b0e18c842805c316cc277aa0833e00c"),
        ("results/source_receipts/archived_superseded_positive_contact_spectra_4f20805d.json", 35230, "e2815c0fbc801b06cf76a982962179dafc0c215d2dcbf924e8f52f946818e2c8", "a7e2d04ab8101308c68b0ca61f5e162045adf8fc",
         568, "02251ee27bd6f7af59f7e07f0656e51f18dd25337350103b388aab70ad7c08b1", "1102564a5b40a41ee8f5ecb971858d876fae26f1"),
        ("results/source_receipts/archived_saved_field_index_members_and_completed_runtime_reports_276_02_4f20805d.json", 34822, "765ab383fb51a2d180d557d00dc665d9e9edfabe1e927728b9f1aa20d5563101", "e0f2148bbb98d92b96abcc503ed14fa2830c2ca8",
         595, "21ca0fe67e7090984a1b5600336abdd35dbfbfb25106c4d1ac404621f4554481", "6a239543463d76fef4f5b6ac5b8eed6cd056daf1"),
        ("results/source_receipts/archived_superseded_partial_sweep_plots_4f20805d.json", 34398, "a54a13564a694bb55918d14879159bd1663cd12ee69c9e5f24463c585f0640c8", "dd7999a4238b611c023965e5dcb9735290269db2",
         563, "f975a3febf38cf9a233548e4d500e97e80fa24fb80d152b0af7561e9d02d99b4", "3a5bcaa91e3e106017d911aa9264bc872a2eea1a"),
        ("results/source_receipts/archived_early_publication_progress_and_applied_copy_registrations_4f20805d.json", 32075, "6c97715acff59d2046ca9b704d7cfd0b7e3537ea0a881c37e9d0d6d376c9d294", "afa178d1a9829dbe0f19d9ffbcd1d7a6ce588503",
         590, "a9ceba6323037bb2505792cb20d5ab70f87bebcc9e0d2f2daefc10387b85e243", "678e5554e06362d5112c611a3772116b85350585"),
        ("results/source_receipts/archived_copied_chronological_node_receipts_4f20805d.json", 31282, "0895cc40346d8b256bdc02cc8e7466936f6c5d7c57358843c6c078665b161c54", "773ba02e92926379bd9ec8dd18eca06a01456165",
         567, "8275505fa63899b5919e7566299d72c2664dee57ac588f9a7cd6e1f8a2e41ee4", "09231044c118c9671da3d0f8945f8d2fe2e4fdba"),
        ("results/source_receipts/archived_identical_registered_source_copies_284_02_4f20805d.json", 30279, "fb21021375a14dbfef2a01a3b61fdbd861659797216f57aa48618a17dedb3c39", "888df67b9c7fd7fa2926ee7e14a9c521d151c514",
         574, "e72e4e88e25725fe13802498bb6501209aae07b7a2af3a6c1fdab398775e57f3", "35c6753bcea14deb899322dd86ecbab121b1fc91"),
        ("results/source_receipts/archived_publication_input_transactions_133_to_205_4f20805d.json", 28035, "100ca8dc2d7a85485c6e042f9d539839643db8d31258e7b5f1b557911fac3f93", "050469a9c685778c7dfa7f90e201412fd14831f3",
         574, "62fabe83498506615931d95a055851654dba687b333ea4d03026f0a9938ce0ee", "0213743d94518dc9c1038ebe3ab764e83f5305b5"),
        ("results/source_receipts/archived_prior_joint_half_iteration_histories_4f20805d.json", 27046, "3c42753d8566ca96925f106cf02979f98c4335aaa7c5355edb335694a45a349f", "e066c2034e61486e65070b18061b6ddc61d3f83b",
         569, "5cf3d86948766deb6a75f24effa739ffbb6f290418ae568d55bf6128da7824ce", "ae005c2f0a41932fb4db29993f0b74f5f076f506"),
        ("results/source_receipts/archived_identical_registered_source_copies_284_01_4f20805d.json", 22567, "c0e074268536daf89c985dbdbadb1cd74bf17018ede1590aa7a14f5b615f6ffa", "7f32e347229d3b97de716c1e832c1d3daf1f1c0f",
         574, "e97b453659741d675b5fd54e3ecbac9481992a8db6e121cebc55719ec3905ae3", "9c0640c9d05a5ffe7987377f462adb2ac10d6d98"),
        ("results/source_receipts/archived_free_orientation_prefix_plots_after_complete_returns_4f20805d.json", 21333, "132c05197a3957afcd168adee79d265de1878dafe9cdb83b5732ee0324661873", "91a872f98d1b7b71e4c2b368bfdde7d1a2020db5",
         585, "3c25a1a9d6c5bbd7e9f2b4e57c2d45a81408e2da2357ebc239f73ed968be4759", "cf1957ead0c3b857e418c293f32f7ab1f2444cc9"),
        ("results/source_receipts/archived_identical_registered_source_copies_284_03_4f20805d.json", 20984, "52c7f78d47f9a2260c27ba414e20e036457c9086d2cc5b29d023cdfb12bc2be1", "17d2dbb1bd7f1e29afada0e4e6e47839a4c9b16f",
         574, "a4e128abeb3928b8efbf6d341e9c9615d4f939b914c6720d90357e23b63593aa", "850df2f5fa57082dfdd91a615854586b679b7978"),
        ("results/source_receipts/archived_identical_registered_source_copies_287_4f20805d.json", 20844, "a393dddcbff1425e502c7e1ca23f561d13052bae9471eb7a38cf76f607a7c616", "7300fda13ff54d4192e52f9bdf051aef2276298f",
         571, "3e8d7697de8a9192257a21dea643a14e71df032f7fa6218b3d36d771e66e804f", "bcbe80bd4ce49a8d46d55ce99581ef07b2d9af4c"),
        ("results/source_receipts/archived_extension_publication_progress_58_to_99_4f20805d.json", 18765, "75f2686d08436b7cc6b260458f4252a840d3932d1537cc7fa45c48e415886ba1", "ae80a72d09d2ecfdecf7f7e94ad87b2cb28ca675",
         572, "34fcd8a22c54c4757ab90b20c457b9d4cce2ddd633d2d5327cfdf13bad600dc1", "fb46df0d430cdf8f25cd2346a5ceb48269ecbce3"),
    )
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    relative = task.relative_to(root).as_posix()
    for directory in (task / "results", task / "results" / "source_receipts"):
        if directory.is_symlink() or not directory.is_dir():
            raise ValueError("Different recovery catalog parent directory")
    pending = []
    def identity(raw):
        return (len(raw), hashlib.sha256(raw).hexdigest(),
                hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest())
    for name, size, digest, oid, psize, pdigest, poid in entries:
        path = task / name
        if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_mode & 0o111)):
            raise ValueError("Different recovery catalog file mode: " + name)
        if path.exists():
            measured = identity(path.read_bytes())
            if measured == (size, digest, oid):
                continue
            if measured != (psize, pdigest, poid):
                raise ValueError("Changed recovery catalog or location record: " + name)
        pending.append((name, size, digest, oid))
    if not pending:
        return 0
    if subprocess.run(["git", "cat-file", "-e", source + "^{commit}"], cwd=root,
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        git_transfer(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", source)
    git_transfer(root, "restore", "--source=" + source, "--worktree", "--",
                 *(relative + "/" + name for name, _, _, _ in pending))
    for name, size, digest, oid in pending:
        path = task / name
        if path.is_symlink() or not path.is_file() or path.stat().st_mode & 0o111:
            raise ValueError("Restored recovery catalog has different mode: " + name)
        if identity(path.read_bytes()) != (size, digest, oid):
            raise ValueError("Recovery catalog differs from the immutable original: " + name)

    return len(pending)

def main():
    if os.environ.get("CASE") in ("rules-refresh", "retain-historical-reception-source-signatures",
                                  "receive-H040-soft270-pure-JSON-from-original-532-archive",
                                  "receive-rules-R25-JSON-from-original-successful-archive",
                                  "receive-rules-R27-JSON-from-original-successful-archive",
                                  "receive-H080-soft275-original-537-failed-reader-JSON",
                                  "receive-H080-soft275-original-541-successful-reader-JSON",
                                  "preserve-H080-pressure36-original-15823038465-ZIP-bytes",
                                  "receive-rules-R28-JSON-from-original-successful-archive",
                                  "receive-rules-R34-JSON-from-original-successful-archive",
                                  "receive-H080-sync657-original-558-successful-reader-JSON",
                                  "read-H080-free50-548-saved-model-scalars-and-ordinary-decisions",
                                  "receive-H080-free50-original-570-saved-model-JSON",
                                  "receive-H080-free265-original-577-saved-force-JSON",
                                  "receive-H080-free275-original-577-saved-force-JSON",
                                  "preserve-H080-fixed-free50-original-K32-and-K36-measured-archives",
                                  "preserve-H040-soft-free270-original-pressure-512-1024-2048-sources",
                                  "preserve-H040-sync-frame-and-accepted-fixed-return105-field",
                                  "preserve-H040-return105-fine-pad-weights-and-penalty-field",
                                  "plot-six-complete-Q3-C-alpha-histories",
                                  "preserve-H060-original-pressure-directions-and-the-twelve-phase-modes",
                                  "preserve-H080-sync-M20-original-15826895782-and-signed-H0",
                                  "receive-H020-free295-original-542-successful-reader-JSON",
                                  "read-H080-free-M20-A-H0-from-preserved-sync-bytes",
                                  "preserve-H080-return310-original-1024-source-before-expiry",
                                  "preserve-H080-plus12-plus3-original-inputs",
                                  "preserve-H080-native-phase-border-and-geometry-capture"):
        print(os.environ["CASE"] + ": no numerical archive restoration requested")
        return
    from restore_registered_historical_reception_sources_4f20805d import run as restore_registered_historical_sources
    restore_registered_historical_sources()
    from argparse import Namespace
    from restore_additional_completed_reception_programs_4f20805d import run as restore_additional_receivers
    restore_additional_receivers(Namespace(only=None, verify_only=False))
    task = Path(__file__).resolve().parents[1]
    from restore_original_H040_native_cycle_location_4f20805d import run as restore_h040_native_cycle
    restore_h040_native_cycle()
    from restore_unstationary_H040_return105_scalar_reports_4f20805d import restore as restore_unstationary_scalars
    restore_unstationary_scalars(task)
    restored_catalogs = restore_catalog_locations(task)
    receipts = task / "results" / "source_receipts"
    catalogs = (
        ("archived_run_manifest_bodies_4f20805d.json", "q151-exact-git-manifest-recovery-v1", "run.json"),
        ("archived_completed_held_material_search_manifests_428_4f20805d.json", "q151-exact-git-manifest-recovery-v1", "run.json"),
        ("archived_completed_progress_bodies_4f20805d.json", "q151-exact-git-progress-recovery-v1", "progress.json"),
        ("archived_completed_fold_block_indexes_4f20805d.json", "q151-exact-git-fold-block-index-v1", "index.json"),
        ("archived_old_held_ritz_summaries_4f20805d.json", "q151-exact-git-held-ritz-summary-v1", "ritz_summary.json"),
        ("archived_prior_joint_half_iteration_histories_4f20805d.json", "q151-exact-git-retired-fixed-half-iterations-v1", "prior_half_iteration"),
        ("archived_free_phase_iterations_with_retained_points_4f20805d.json", "q151-exact-git-retired-free-phase-iterations-v1", "retired_free_iteration"),
        ("archived_prior_history_restorations_4f20805d.json", "q151-exact-git-history-restoration-v1", "restoration.json"),
        ("archived_prior_boundary_replay_receipts_4f20805d.json", "q151-exact-git-boundary-replay-v1", "receipt.json"),
        ("archived_prior_cache_and_closed_point_diagnostics_4f20805d.json", "q151-exact-git-superseded-cache-and-accepted-progress-v1", "prior_case_diagnostic"),
        ("archived_completed_contact_details_with_retained_summaries_4f20805d.json", "q151-exact-git-completed-contact-details-v1", "completed_contact_detail"),
        ("archived_superseded_positive_contact_spectra_4f20805d.json", "q151-exact-git-superseded-positive-contact-spectra-v1", "earlier_positive_spectrum"),
        ("archived_completed_L2_amplitude_path_summaries_4f20805d.json", "q151-exact-git-finished-L2-path-summaries-v1", "finished_L2_path_summary"),
        ("archived_retired_work_diagnostics_4f20805d.json", "q151-exact-git-retired-work-diagnostics-v1", "retired_working_check"),
        ("archived_retired_held_point_spectra_4f20805d.json", "q151-exact-git-retired-contact-spectra-v1", "retired_held_spectrum"),
        ("archived_superseded_partial_sweep_plots_4f20805d.json", "q151-exact-git-retired-prefix-render-v1", "completed_output_record"),
        ("archived_positive_amplitude_plots_and_first_33_controls_after_complete_curves_4f20805d.json", "q151-exact-git-retired-prefix-render-v1", "completed_output_record"),
        ("archived_provisional_H060_K17_render_figures_4f20805d.json", "q151-exact-git-retired-prefix-render-v1", "completed_output_record"),
        ("archived_free_orientation_prefix_plots_after_complete_returns_4f20805d.json", "q151-exact-git-retired-prefix-render-v1", "completed_output_record"),
        ("archived_completed_grip_replays_and_phase_plot_records_4f20805d.json", "q151-exact-git-completed-grip-replay-render-and-storage-metadata-v1", "completed_output_record"),
        ("archived_prior_phase_summaries_4f20805d.json", "q151-exact-git-prior-measured-phase-summaries-v1", "path_summary.json"),
    )
    catalogs += (("archived_completed_source_timing_and_cache_reports_4f20805d.json",
                  "q151-exact-git-finished-source-timing-and-cache-reports-v1", "closed_source_statistics"),)
    catalogs += (("archived_historical_publication_merge_receipts_through_R42_4f20805d.json",
                  "q151-exact-git-completed-publication-merge-receipts-v1", "closed_source_statistics"),)
    catalogs += (("archived_historical_delivery_and_preservation_merge_receipts_590_4f20805d.json",
                  "q151-exact-git-completed-publication-merge-receipts-v1", "closed_source_statistics"),)
    catalogs += (("archived_historical_rules_refresh_publication_merge_receipts_R43_to_R48_4f20805d.json",
                  "q151-exact-git-completed-publication-merge-receipts-v1", "closed_source_statistics"),)
    catalogs += (("publication_merge_capacity_595_4f20805d.json",
                  "q151-exact-git-completed-publication-merge-receipts-v1", "closed_source_statistics"),)
    catalogs += (("archived_coarse_free_and_held_readbacks_4f20805d.json",
                  "q151-original-git-coarse-readbacks-v1", "coarse_compressed_readback"),)
    catalogs += (("archived_original_K17_fixed_amplitude_and_angle_paths_4f20805d.json",
                  "q151-registered-early-K17-free-path-exports-v1", "completed_k17_free_export"),)
    catalogs += (("archived_early_family_probes_and_feasible_paths_4f20805d.json",
                  "q151-early-family-probe-and-feasible-path-export-v1", "early_family_probe_export"),)
    catalogs += (("archived_early_measured_grip_refinement_details_4f20805d.json",
                  "q151-original-grip-refinement-detail-registry-v1", "grip_refinement_detail_export"),)
    catalogs += (("archived_measured_H060_grip_refinement_spectra_4f20805d.json",
                  "q151-held-refinement-spectral-export-v1", "grip_refinement_detail_export"),)
    catalogs += (("archived_publication_transactions_206_to_225_4f20805d.json",
                  "q151-completed-publication-transaction-snapshots-v1", "completed_publication_transaction"),)
    catalogs += (("archived_publication_input_transactions_133_to_205_4f20805d.json",
                  "q151-finished-publication-input-records-v1", "completed_publication_transaction"),)
    catalogs += (("archived_publication_transactions_226_to_245_4f20805d.json",
                  "q151-completed-publication-transaction-snapshots-v1", "completed_publication_transaction"),)
    catalogs += (("archived_extension_publication_progress_58_to_99_4f20805d.json",
                  "q151-completed-extension-publication-progress-v1", "completed_publication_transaction"),)
    export_manifests = []
    search_names = ("corrector_resume_cache_use.json", "material_increment_predictor.json",
                    "material_increment_preserved_source.json")
    records = []
    catalogs += (("archived_early_publication_progress_and_applied_copy_registrations_4f20805d.json",
                  "q151-completed-early-publication-and-applied-copy-registrations-v1", "completed_publication_transaction"),)
    catalogs += (("archived_workflow_censuses_and_completed_transport_statistics_4f20805d.json",
                  "q151-completed-publication-censuses-and-transport-records-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_runtime_and_coordinate_transport_checks_4f20805d.json",
                  "q151-completed-runtime-and-coordinate-transport-checks-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_corrector_cache_read_receipts_4f20805d.json",
                  "q151-finished-execution-and-publication-receipts-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_run_operations_and_merge_receipts_4f20805d.json",
                  "q151-finished-execution-and-publication-receipts-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_native_capture_environments_01_4f20805d.json",
                  "q151-completed-native-capture-runtime-receipts-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_native_capture_environments_02_4f20805d.json",
                  "q151-completed-native-capture-runtime-receipts-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_native_capture_environments_03_4f20805d.json",
                  "q151-completed-native-capture-runtime-receipts-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_native_capture_environments_04_4f20805d.json",
                  "q151-completed-native-capture-runtime-receipts-v1", "completed_publication_transaction"),)
    catalogs += (("archived_identical_registered_source_copies_284_01_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_identical_registered_source_copies_284_02_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_identical_registered_source_copies_287_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_five_completed_registered_reference_copies_290_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_transport_and_publication_reports_288_02_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_transport_and_publication_reports_288_01_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_identical_registered_source_copies_284_03_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_265_reference_copies_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_265_transactions_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_copied_chronological_node_receipts_4f20805d.json",
                  "q151-copied-signed-chronological-node-receipts-v1", "completed_publication_transaction"),)
    catalogs += (("archived_copied_chronological_node_receipts_second_set_4f20805d.json",
                  "q151-copied-signed-chronological-node-receipts-v1", "completed_publication_transaction"),)
    catalogs += (("archived_identical_registered_source_copies_270_01_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_identical_registered_source_copies_270_02_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_identical_registered_source_copies_270_03_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_retained_sources_and_completed_operations_274_01_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_retained_sources_and_completed_operations_274_02_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_saved_field_index_members_and_completed_runtime_reports_276_01_4f20805d.json",
                  "q151-retained-preservation-members-and-closed-run-operations-v1", "completed_publication_transaction"),)
    catalogs += (("archived_saved_field_index_members_and_completed_runtime_reports_276_02_4f20805d.json",
                  "q151-retained-preservation-members-and-closed-run-operations-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_numerical_block_member_indexes_276_4f20805d.json",
                  "q151-completed-fold-block-member-locations-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_numerical_block_member_indexes_279_4f20805d.json",
                  "q151-completed-fold-block-member-locations-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_numerical_block_member_indexes_286_4f20805d.json",
                  "q151-completed-fold-block-member-locations-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_numerical_block_member_indexes_281_4f20805d.json",
                  "q151-completed-fold-block-member-locations-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_rules_workflow_publication_receipts_308_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_rules_publication_and_transport_45_47_48_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_rules_publication_and_transport_49_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_rules_publication_and_transport_50_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_rules_transport_18_to_38_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_publication_sources_271_to_293_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_launch_sources_300_to_306_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    catalogs += (("archived_completed_launch_sources_307_to_310_and_313_4f20805d.json",
                  "q151-identical-reference-copy-and-publication-sources-v1", "completed_publication_transaction"),)
    for filename, schema, member in catalogs:
        registry = receipts / filename
        if not registry.exists():
            continue
        body = registry.read_bytes()
        if member == "closed_source_statistics":
            source_digests = {
                "archived_completed_source_timing_and_cache_reports_4f20805d.json": "d5fae20b4b0cdd1be905fb0d53e694d8372cab22df8a5261c4032266b78b7ecb",
                "archived_historical_publication_merge_receipts_through_R42_4f20805d.json": "02b6c3315a3809808e4e80e5d4d196c5902dd3d8f2b3e4c23345d0f7b90ef1dc",
                "archived_historical_delivery_and_preservation_merge_receipts_590_4f20805d.json": "31e5f8af88ec1fa98414bc7ccf379375331606a1fdb2ffca4c8672c405bd16ec",
                "archived_historical_rules_refresh_publication_merge_receipts_R43_to_R48_4f20805d.json": "66bbab14ea257ff8b22f96eb6cf86be67e5bf0a3080226292aac71dc4d2f628e",
                "publication_merge_capacity_595_4f20805d.json": "e33fd76d662e745243eddcd1872be9fb2eafac02a8a9c0e6be9359dd3d5e690f",
            }
            if hashlib.sha256(body).hexdigest() != source_digests[filename]:
                raise ValueError("Different registered source timing and cache reports")
        if member == "completed_publication_transaction":
            registered_digests = {
                "archived_completed_launch_sources_307_to_310_and_313_4f20805d.json": "b7e1e90ae204adfd009152bd7d8d813213f71daf2d891a8818337fcb5c1c3db1",
                "archived_completed_launch_sources_300_to_306_4f20805d.json": "ea0050a1fe66d2054443ae71be9326109597b1f7ea41af5fdf9af9af2cf28566",
                "archived_completed_publication_sources_271_to_293_4f20805d.json": "b6b46732e1434f0305b2db880ae2f8c8de5351c8e05b3e12877e7a7d56b81738",
                "archived_completed_rules_transport_18_to_38_4f20805d.json": "77209bd910862994d93082d918f4d7709425e10d177c728e435a9e5165f9356f",
                "archived_completed_rules_publication_and_transport_50_4f20805d.json": "bad773ab0b15fc94093ad6f97f7140dc988cdeddc31e6e3eec2ad0cac9ff0fa9",
                "archived_completed_rules_publication_and_transport_45_47_48_4f20805d.json": "e03b094c71abddc51b60d52833f9cc0fda1e23e2bb798ddbd4900fe473c923d9",
                "archived_completed_rules_publication_and_transport_49_4f20805d.json": "3e3d44b8e649abcb3cffcb61f6a920539af148864eef10d6c5ade48de5b277f4",
                "archived_completed_rules_workflow_publication_receipts_308_4f20805d.json": "24aaae58385b086421307e26e10de480b9ed1831f516a14c01c309e5c5d1a7fe",
                "archived_completed_numerical_block_member_indexes_286_4f20805d.json": "bcb7a3344f73245e7fb56371c56c271df6881b2c9d294f7dc0e6a20009c797c0",
                "archived_completed_numerical_block_member_indexes_281_4f20805d.json": "6e1d0fda3787229a33107223c4e80fbe7f8ca89d72b07bc3035f16c1dfbdd4e0",
                "archived_completed_numerical_block_member_indexes_279_4f20805d.json": "954ecaedb3bcb23ce0d4a0bad3b05315cd6b3865ab45c0897bb3a6862b16751f",
                "archived_completed_numerical_block_member_indexes_276_4f20805d.json": "48d4d94001a2124fc6cb2951db8a3e54c01ba57c21da786265b856028902d321",
                "archived_saved_field_index_members_and_completed_runtime_reports_276_01_4f20805d.json": "6379802bdd3cb4cff6222c48dbf9bc87c5a6f6acffef3ebdc54bd9531465e474",
                "archived_saved_field_index_members_and_completed_runtime_reports_276_02_4f20805d.json": "765ab383fb51a2d180d557d00dc665d9e9edfabe1e927728b9f1aa20d5563101",
                "archived_retained_sources_and_completed_operations_274_01_4f20805d.json": "ac82cbe5b7211a8530678ecfdacd7cf6c93e3fc6759a75a10524d83df97d9f2c",
                "archived_retained_sources_and_completed_operations_274_02_4f20805d.json": "5213d4ee89a42e8e443733a7404d62f3f97bd23818b59b054dfde058ad7027e1",
                "archived_copied_chronological_node_receipts_4f20805d.json": "0895cc40346d8b256bdc02cc8e7466936f6c5d7c57358843c6c078665b161c54",
                "archived_copied_chronological_node_receipts_second_set_4f20805d.json": "98c499c4db57b2ceef8c86306850f5c115201ec75b5e86887c3726ae5e793957",
                "archived_identical_registered_source_copies_270_01_4f20805d.json": "f950d3f936de4de8a8ab2e52152d86704bbeb64530ad5d8a160f43cc4b45ffa6",
                "archived_identical_registered_source_copies_270_02_4f20805d.json": "bff812cfddf9e4d66b737dae7cb08611810079b622d26ab9cc786d87f20bcfdf",
                "archived_identical_registered_source_copies_270_03_4f20805d.json": "56c9db9886767d2125938e34f40b40ff461f26b377fac3db4dad643d237fdd59",
                "archived_identical_registered_source_copies_284_01_4f20805d.json": "c0e074268536daf89c985dbdbadb1cd74bf17018ede1590aa7a14f5b615f6ffa",
                "archived_identical_registered_source_copies_284_02_4f20805d.json": "fb21021375a14dbfef2a01a3b61fdbd861659797216f57aa48618a17dedb3c39",
                "archived_five_completed_registered_reference_copies_290_4f20805d.json": "68d8c7fb3c278c1cf566e5844f6807a6706babab769842c3636603d4402b1428",
                "archived_identical_registered_source_copies_287_4f20805d.json": "a393dddcbff1425e502c7e1ca23f561d13052bae9471eb7a38cf76f607a7c616",
                "archived_completed_transport_and_publication_reports_288_02_4f20805d.json": "11c871eb8cca76a09a27c7f242ce30e65cde604d47c71c5cc318282cfd35bb60",
                "archived_completed_transport_and_publication_reports_288_01_4f20805d.json": "63c6a6601e8b1bf8c4a2f0b586069d72850cb8a9b68def595d643490b4cc4521",
                "archived_identical_registered_source_copies_284_03_4f20805d.json": "52c7f78d47f9a2260c27ba414e20e036457c9086d2cc5b29d023cdfb12bc2be1",
                "archived_completed_265_reference_copies_4f20805d.json": "1d77efaa64f25698aef960e3d7df4b40ee19d3fa8dede086cf66e415bf587aaf",
                "archived_completed_265_transactions_4f20805d.json": "a60f552f64ba726ae40b3b921cb737938ada8e03ac75936c432e6897c583f216",
                "archived_completed_native_capture_environments_01_4f20805d.json": "20f541f9dfd15027721cb43c579a741a709a8dcc2543ab58ddac85c3e416ba98",
                "archived_completed_native_capture_environments_02_4f20805d.json": "b763b4cdf2db9144e5ded88c6a19f66d20aad4d75f76d6b47e5d8811a0a3d88f",
                "archived_completed_native_capture_environments_03_4f20805d.json": "739aac65d0c1cff9953d3d3c9b32414c14b54668fef722011ea6f2c4d2464b5d",
                "archived_completed_native_capture_environments_04_4f20805d.json": "0a4670352909186934b6f456dd4d54701ffb55438b6fc60ed2c7b5ab53a107dc",
                "archived_completed_corrector_cache_read_receipts_4f20805d.json": "9e09a8c2fcd08b7b25a6b94091fb7e3306b0a5e262238f7f8dbf28e58f900ca4",
                "archived_completed_run_operations_and_merge_receipts_4f20805d.json": "73079e332a121626045735b224f3dc5fbd452ea123296d444a3630a2c7464b95",
                "archived_completed_runtime_and_coordinate_transport_checks_4f20805d.json": "013e8e7aa586fe6ea70ba85053df4fef20ca3bab0313f1cc552ff195fa1b03a2",
                "archived_workflow_censuses_and_completed_transport_statistics_4f20805d.json": "af47ada88673787bcae8526f046b0feb4200c3c067e5fb3cd2d9ed7619ce173f",
                "archived_early_publication_progress_and_applied_copy_registrations_4f20805d.json": "6c97715acff59d2046ca9b704d7cfd0b7e3537ea0a881c37e9d0d6d376c9d294",
                "archived_extension_publication_progress_58_to_99_4f20805d.json": "75f2686d08436b7cc6b260458f4252a840d3932d1537cc7fa45c48e415886ba1",
                "archived_publication_transactions_226_to_245_4f20805d.json": "c54b5bbe5286798fcfb90f260e1c6cab9eb5039a243e418cc789689ce5f315fe",
                "archived_publication_transactions_206_to_225_4f20805d.json": "87cd81f1ee621328162157351ffb21032ede5bf53a325a4301bb48cb4a5ed53a",
                "archived_publication_input_transactions_133_to_205_4f20805d.json": "100ca8dc2d7a85485c6e042f9d539839643db8d31258e7b5f1b557911fac3f93",
            }
            if hashlib.sha256(body).hexdigest() != registered_digests[filename]:
                raise ValueError("Changed publication transaction catalog")
        data = json.loads(body)
        if data["schema"] != schema or data["owner_session"] != "Mech-q151-4f20805d-20261202":
            raise ValueError("Different recovery schema or owner")
        if member == "completed_k17_free_export":
            if hashlib.sha256(body).hexdigest() != "92d27b878963b93ab0bde161627f0e8c60cef3929c71e0f1a7e42ce292166d76":
                raise ValueError("Changed registered K17 path exports")
            export_manifests.extend(data["original_manifests"])
        if member == "grip_refinement_detail_export":
            digests = {"archived_early_measured_grip_refinement_details_4f20805d.json":
                       "e9f07a538fb93abd2eda4a6265a4b9d2e2c65dce0c334d52698b68612d6474d0",
                       "archived_measured_H060_grip_refinement_spectra_4f20805d.json":
                       "98d28ae116115e321ecb06ae684b2453006854f1b34b60cdd43ac99db84947a0"}
            if hashlib.sha256(body).hexdigest() != digests[filename]:
                raise ValueError("Changed registered held refinement details")
            export_manifests.extend(data["original_manifests"])
        if member == "early_family_probe_export":
            if hashlib.sha256(body).hexdigest() != "e4d03263c32a7783745fa4aca4b0b2188077c854c6de75dcfed4beb567d106fb":
                raise ValueError("Changed early probe and feasible path catalog")
            export_manifests.extend(data["original_manifests"])
        for item in data["files"]:
            if member in ("run.json", "path_summary.json"):
                source = item["source_commit"]
            else:
                source = item.get("source_commit", data["source_commit"])
            records.append((source, item, member))
    from archive_retired_phase_search_groups_4f20805d import restored_records
    records.extend(restored_records(task))
    records.extend(iteration_alias_records(task, receipts / "archived_free_phase_iteration_alias_groups_4f20805d.json"))
    phase_search = receipts / "archived_accepted_phase_search_diagnostics_4f20805d.json"
    if phase_search.exists():
        data = json.loads(phase_search.read_bytes())
        if (data["schema"] != "q151-exact-git-accepted-phase-search-records-v1"
                or data["owner_session"] != "Mech-q151-4f20805d-20261202"
                or tuple(data["filenames"]) != search_names):
            raise ValueError("Different completed phase-search registry")
        for prefix, items in data["histories"].items():
            directory = Path(prefix)
            if (directory.parts[:2] != ("results", "runs") or len(directory.parts) != 6
                    or not directory.parts[2].isdigit() or not directory.parts[3].startswith("extension-1-")
                    or directory.parts[-2:] != ("output", "points")):
                raise ValueError("Different completed history directory")
            for index, kind, size, oid, digest in items:
                if not (0 <= index < 145 and 0 <= kind < len(search_names)):
                    raise ValueError("Invalid completed phase-search record")
                name = directory / f"cycle_{index:03d}" / search_names[kind]
                item = dict(path=name.as_posix(), bytes=size, git_blob=oid, sha256=digest)
                records.append((data["source_commit"], item, "accepted_phase_search"))
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    relative = task.relative_to(root).as_posix()
    pending = defaultdict(list)
    def verify(item, member):
        name = Path(item["path"])
        matches = name.name == member
        if member == "closed_source_statistics":
            parts = name.parts
            measured_case = (len(parts) >= 6 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                             and parts[3].startswith("extension-1-") and parts[4] == "output")
            cache = len(parts) == 6 and name.name in ("fixed_geometry_cache.json", "independent_geometry_cache.json",
                                                     "phase_sample_cache_stats.json")
            timing = name.name == "source_phase_times.json" and name.parent.name in ("G3", "G5", "G5_even")
            material_calls = len(parts) == 6 and name.name == "actual_material_search_call_times.json"
            transport = (len(parts) == 6 and parts[:2] == ("results", "runs") and parts[4] == "output"
                         and name.name == "registered_blob_prefetch.json" and (parts[2], parts[3]) in (
                             ("47601112973", "extension-2-rules-refresh"),
                             ("47604181157", "extension-1-read-a45-M11-actual-thinner-wall-minimum-and-connected-flanks")))
            merge = (item.get("record_type") == "publication_merge_receipt" and "pointer" in item
                     and len(parts) == 5 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                     and re.fullmatch(r"extension-[1-9][0-9]*-[A-Za-z0-9._-]+", parts[3]) is not None
                     and name.name == "source_manifest_merge_4f20805d.json")
            matches = (((measured_case and (cache or timing or material_calls)) or transport) or merge) and item.get("git_mode") == "100644"
        if member == "completed_k17_free_export":
            parts = name.parts
            matches = (len(parts) == 6 and parts[:3] == ("results", "runs", "46931697963")
                       and parts[3].startswith("extension-1-free-all-") and parts[3].endswith("-K17")
                       and parts[4] == "output" and item.get("git_mode") == "100644"
                       and name.name == item["original_member"]
                       and item["manifest_path"] == "/".join(parts[:4]) + "/run.json")
        if member == "grip_refinement_detail_export":
            parts = name.parts
            matches = (len(parts) == 6 and parts[:2] == ("results", "runs")
                       and parts[2] in {"47049154422", "47060890303", "47094511658", "47170403207"}
                       and parts[3].startswith("extension-1-contact-F15-") and parts[4] == "output"
                       and name.name in {"result.json", "order20_result.json", "ritz_result.json"}
                       and item.get("git_mode") == "100644" and name.name == item["original_member"]
                       and item["manifest_path"] == "/".join(parts[:4]) + "/run.json")
            if not matches:
                spectra = {
                    ("47224326225", "extension-1-contact-H060-out30-M28-finer-pads-source-roles", "current_fixed_spectrum.json"),
                    ("47235743285", "extension-1-contact-H060-fixed-out30-M28-kp128-to-256-same-fine-pads", "current_fixed_spectrum.json"),
                    ("47238973475", "extension-1-contact-H060-fixed-out80-M28-local-trials-at-actual-pressure-peaks", "local_loaded_spectrum.json"),
                    ("47256585748", "extension-1-contact-H060-fixed-out80-36-pressure-directions-G5-512-to-1024", "angular_spectrum.json"),
                    ("47284809603", "extension-1-contact-H060-fixed-out80-pressure36-actual-G5-2048-to-4096", "angular_spectrum.json")
                }
                matches = (len(parts) == 6 and parts[:2] == ("results", "runs")
                           and (parts[2], parts[3], name.name) in spectra and parts[4] == "output"
                           and item.get("git_mode") == "100644" and name.name == item["original_member"]
                           and item["manifest_path"] == "/".join(parts[:4]) + "/run.json")
        if member == "completed_publication_transaction":
            batches = {str(n) for n in range(206, 226)} | {"208a", "209a", "212a", "213a"}
            batches.update(str(n) for n in range(226, 246) if n not in (229, 239))
            batch = item.get("batch")
            original_sources = batch in batches and name.name == "public_batch_" + batch + "_sources_4f20805d.json"
            prior_inputs = (isinstance(batch, str) and batch.isdecimal() and 133 <= int(batch) <= 205
                            and name.name == "public_batch_" + batch + "_inputs_4f20805d.json")
            progress = item.get("progress")
            old_progress = (name.parent == Path("results") and type(progress) is int
                            and 58 <= progress <= 99 and name.name.startswith(f"extension_progress{progress}_")
                            and name.name.endswith("_4f20805d.json"))
            if item.get("record_type") == "early_publication_progress":
                old_progress = (name.parent == Path("results") and type(progress) is int and 16 <= progress <= 57
                                and re.fullmatch(rf"extension_progress{progress}_[A-Za-z0-9_]+_4f20805d\.json", name.name) is not None)
            applied_copy_registration = (item.get("record_type") == "completed_exact_copy_registration"
                                         and name.parent == Path("parameters")
                                         and re.fullmatch(r"exact_[A-Za-z0-9_]+_4f20805d\.json", name.name) is not None)
            if item.get("record_type") == "completed_publication_source":
                original_sources = (isinstance(batch, str) and batch.isdecimal() and 246 <= int(batch) <= 293
                                    and name.name == "public_batch_" + batch + "_sources_4f20805d.json")
            if item.get("record_type") == "completed_launch_source":
                original_sources = (isinstance(batch, str) and batch in {"300", "301", "302", "303", "304", "305", "306", "307", "308", "309", "310", "313"}
                                    and name.name == "public_batch_" + batch + "_launch_sources_4f20805d.json")
            workflow_census = (item.get("record_type") == "workflow_census" and name.parent == Path("results")
                               and name.name in ("extension_workflow_census_0133_4f20805d.json",
                                                 "extension_workflow_census_4f20805d.json",
                                                 "extension_workflow_census_delta_0133_4f20805d.json",
                                                 "extension_workflow_census_input_0133_4f20805d.json"))
            source_statistics = False
            if item.get("record_type") == "finished_transport_or_timing":
                parts = name.parts
                source_statistics = (len(parts) >= 6 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                                     and 47468397611 <= int(parts[2]) <= 47619107750
                                     and re.fullmatch(r"extension-[0-9]+-[A-Za-z0-9._-]+", parts[3]) is not None
                                     and parts[4] == "output"
                                     and ((len(parts) == 6 and name.name in ("actual_material_search_call_times.json",
                                                                           "predecessor_actual_material_search_call_times.json",
                                                                           "fixed_geometry_cache.json",
                                                                           "independent_geometry_cache.json",
                                                                           "fixed_source_cache.json",
                                                                           "fixed_tile_stats.json",
                                                                           "newton_fixed_sample_stats.json",
                                                                           "fold_sample_cache.json",
                                                                           "registered_blob_prefetch.json"))
                                          or (len(parts) == 9 and parts[5] == "points" and parts[6] in ("saddle-M11-02", "saddle-M11-03")
                                              and parts[7:] == ("G3", "source_phase_times.json"))))
            transport_members = {
                "signed_frame_transport_audit": ("archived_frame_replay.json",),
                "runtime_capture_without_new_fields": ("W1_native_material_capture", "capture.json"),
                "completed_corrector_timing": ("material_tangent_refreshes.json",),
                "completed_blob_transport": ("registered_blob_prefetch.json",),
            }
            suffix = transport_members.get(item.get("record_type"))
            if suffix:
                parts = name.parts
                original_case = len(parts) >= 4 and re.fullmatch(r"extension-1-[A-Za-z0-9._-]+", parts[3]) is not None
                rule_attempts = {
                    "completed_blob_transport": (10, 11, 12, 13, 14, 15, 16, 17),
                    "runtime_capture_without_new_fields": (2, 4, 5, 7, 11, 12, 14, 15, 16),
                }
                rules_rerun = (len(parts) >= 4 and parts[2] == "47601112973"
                               and any(parts[3] == f"extension-{n}-rules-refresh"
                                       for n in rule_attempts.get(item["record_type"], ())))
                source_statistics = (len(parts) == 5 + len(suffix) and parts[:2] == ("results", "runs")
                                     and parts[2].isdigit() and (original_case or rules_rerun)
                                     and parts[4] == "output" and parts[5:] == suffix)
            completed_operation_names = {
                "cache_use_receipt": ("corrector_resume_cache_use.json",),
                "closed_error_trace": ("failure_small.json", "failure_execute.json", "failure_chronological_archive.json", "failure_select.json"),
                "completed_cache_execution": ("cache_driver.json",),
                "completed_corrector_timing_summary": ("predecessor_material_tangent_refreshes.json",),
                "native_runtime_environment": ("native_runtime_probe.json", "native_runtime_attempts.json"),
                "publication_merge_receipt": ("source_manifest_merge_4f20805d.json",),
            }
            allowed_names = completed_operation_names.get(item.get("record_type"))
            if allowed_names:
                parts = name.parts
                in_case = (len(parts) >= 5 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                           and re.fullmatch(r"extension-[0-9]+-[A-Za-z0-9._-]+", parts[3]) is not None)
                case_document = (len(parts) == 5 and item["record_type"] == "publication_merge_receipt")
                output_document = (len(parts) >= 6 and parts[4] == "output"
                                   and item["record_type"] != "publication_merge_receipt")
                source_statistics = in_case and name.name in allowed_names and (case_document or output_document)
            if item.get("record_type") == "completed_fold_chunk_manifest":
                parts = name.parts
                source_statistics = (
                    len(parts) == 12 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                    and parts[3].startswith("extension-1-a") and parts[4:6] == ("output", "points")
                    and parts[7] in ("G3", "G5") and parts[8:10] == ("states", "blocks")
                    and re.fullmatch(r"(?:fast_inner_eg_[0-9a-f]{64}|full_section|embedded_incremental_material_work|directional_derivatives)", parts[10]) is not None
                    and parts[11] == "index.json" and item["index_schema"] == "q151-source-fold-blocks-v1"
                    and item["blocks"] == (328 if parts[7] == "G3" else 556)
                    and re.fullmatch(r"[0-9a-f]{64}", item["source_contract"]) is not None)
            if item.get("record_type") == "archived_field_shard_index":
                parts = name.parts
                source_statistics = (
                    len(parts) == 7 and parts[:3] == ("results", "runs", "47577725236")
                    and parts[3] == "extension-1-five-shells-625-original-amplitude-fields-and-same-state-source-gradients"
                    and parts[4:6] == ("output", "numerical")
                    and re.fullmatch(r"original_[0-9]+_(?:H010|H020|H040|H080|D060)_a(?:0|30|45|60|90)\.json", parts[6]) is not None
                    and item["archive_member"] == "/".join(parts[5:]))
            if item.get("record_type") == "closed_mapped_material_transport":
                parts = name.parts
                source_statistics = (
                    len(parts) == 6 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                    and re.fullmatch(r"extension-1-[A-Za-z0-9._-]+", parts[3]) is not None
                    and parts[4] == "output" and parts[5] in (
                        "mapped_samples.json", "connected_wall_mapped_samples.json", "M11_endpoint_work_mapped_samples.json",
                        "fold_mapped_samples.json", "zero_mapped_samples.json"))
            if item.get("record_type") == "completed_identical_reference_copy":
                parts = name.parts
                retained = Path(item["retained_regular_path"])
                approved_members = {
                    "D150_actual_material_reference_component_comparison.json",
                    "D150_original_reference_recovery.json",
                    "actual_30deg_connected_minimum.json",
                    "actual_30deg_connected_saddle.json",
                    "angular_summary.json",
                    "common_wall_M9_embedding.json",
                    "curve_identity.json",
                    "field/progress.json",
                    "field/terminal.json",
                    "fields/i11/correction/progress.json",
                    "fields/i11/material_midpoint_responses.json",
                    "fields/i13/correction/progress.json",
                    "fields/i13/material_midpoint_responses.json",
                    "history_identity.json",
                    "independent_275_replay.json",
                    "initial.json",
                    "minimum/minimum-M13-01.json",
                    "minimum/minimum-M13-02.json",
                    "minimum/same_middle_M13.json",
                    "phase_comparison.json",
                    "phase_history_start.json",
                    "points/cycle_001/point_result.json",
                    "points/cycle_002/point_result.json",
                    "points/cycle_003/point_result.json",
                    "points/cycle_004/point_result.json",
                    "points/cycle_005/point_result.json",
                    "points/cycle_005/progress.json",
                    "points/cycle_071/material_increment_predictor.json",
                    "registered_chord_field.json",
                    "return_face_135/original_point_result.json",
                    "saddle/same_middle_M13.json",
                    "signed_source_coordinate_replay.json",
                    "source_path_progress.json",
                    "D150_homothety.json",
                    "archived_frame_replay.json",
                    "archived_harmonic_control_replay.json",
                    "explicit_native_coordinate_frame.json",
                    "initial/point_result.json",
                    "material_registration.json",
                    "natural_references.json",
                    "reference/frame.json",
                    "reference_cache/full_F5/reference.json",
                    "reference_cache/retained_canonical_F15/reference.json",
                    "reference_matrices/206fd9390ae2538cc2a6ab0ba57428dd5da8051cd087943f0271b02b15f29caf/index.json",
                    "reference_replay.json",
                    "source_geometry_and_contact.json",
                    "thickness_reference_cache/full_F5/reference.json",
                    "thickness_reference_cache/full_F5_D150/reference.json",
                    "thickness_reference_cache/retained_canonical_F15/reference.json",
                    "thickness_reference_cache/retained_canonical_F15_D150/reference.json",
                    "verified_source_weights_48.json",
                    "verified_source_weights_96.json",
                    "canonical_natural_border/30a3055b3936457b472e3a71c9d27358b933073dc1b4df7df808810dd322b593/cursor.json",
                    "curve_sources/G3_complete.json",
                    "curve_sources/G5_complete.json",
                    "embedded_sources/G3_received.json",
                    "embedded_sources/G5_received.json",
                    "embedded_sources/i00.json",
                    "embedded_sources/i01.json",
                    "embedded_sources/i02.json",
                    "embedded_sources/i03.json",
                    "embedded_sources/i04.json",
                    "embedded_sources/i05.json",
                    "embedded_sources/i06.json",
                    "embedded_sources/i07.json",
                    "embedded_sources/i08.json",
                    "embedded_sources/i09.json",
                    "embedded_sources/i10.json",
                    "embedded_sources/i11.json",
                    "embedded_sources/i13.json",
                    "embedded_sources/i14.json",
                    "embedded_sources/i15.json",
                    "embedded_sources/i16.json",
                    "embedded_sources/i17.json",
                    "embedded_sources/i18.json",
                    "embedded_sources/i19.json",
                    "embedded_sources/i20.json",
                    "embedded_sources/i21.json",
                    "embedded_sources/i22.json",
                    "embedded_sources/i23.json",
                    "original_fields_in_the_full_material_space.json",
                    "original_fixed30_reference_recovery.json",
                    "original_fixed_curve_fields.json",
                    "physical_000.json",
                    "physical_001.json",
                    "physical_002.json",
                    "physical_003.json",
                    "physical_004.json",
                    "physical_005.json",
                    "physical_006.json",
                    "physical_007.json",
                    "physical_008.json",
                    "physical_009.json",
                    "physical_010.json",
                    "physical_011.json",
                    "physical_012.json",
                    "reference_matrices/50fad7c543f800883df2f47ce91181301ab6645eb2506840267c07007fab34fb/index.json",
                    "reference_matrices/8a2f2ae08fa4653c305f7511b866dfeba671d705de0a57bf81b1c9f9b51684b2/index.json",
                    "reference_matrices/c76587c7f104dc97f161fa8a35ae2a6b5c3faf79cabd755514f1b82e69a014e2/index.json",
                    "retained_material_reference_replay.json",
                    "source_step_000.json",
                    "source_step_001.json",
                    "source_step_002.json",
                    "source_step_003.json",
                    "source_step_004.json",
                    "source_step_005.json",
                    "source_step_006.json",
                    "source_step_007.json",
                    "source_step_008.json",
                    "source_step_009.json",
                    "source_step_010.json",
                    "source_step_011.json",
                    "source_step_012.json",
                    "source_step_013.json",
                    "source_step_014.json",
                    "source_step_015.json",
                    "source_step_016.json",
                }
                source_statistics = (len(parts) >= 6 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                                     and re.fullmatch(r"extension-1-[A-Za-z0-9._-]+", parts[3]) is not None
                                     and parts[4] == "output" and "/".join(parts[5:]) in approved_members
                                     and retained.parts[:2] == ("results", "runs") and ".." not in retained.parts
                                     and retained != name and item["git_blob"] == item["retained_regular_git_blob"])
            if item.get("record_type") == "copied_chronological_node_receipt":
                retained = Path(item["retained_regular_path"])
                def signed_node(p):
                    parts = p.parts
                    return (len(parts) == 7 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                            and re.fullmatch(r"extension-1-[A-Za-z0-9._-]+", parts[3]) is not None
                            and parts[4:6] == ("output", "path_objects") and p.name == item["sha256"] + ".json")
                source_statistics = (signed_node(name) and signed_node(retained) and retained != name
                                     and item["retained_regular_git_blob"] == item["git_blob"])
            current_receipt = name.parent == Path("results/source_receipts") and (original_sources or prior_inputs)
            matches = ((current_receipt or old_progress or applied_copy_registration or workflow_census or source_statistics)
                       and item.get("git_mode") == "100644")
        if member == "early_family_probe_export":
            parts = name.parts
            matches = (len(parts) == 6 and parts[:2] == ("results", "runs")
                       and parts[2] in {"46935118573", "46953509948", "46979793964", "46980273054"}
                       and parts[3].startswith("extension-1-") and parts[4] == "output"
                       and item.get("git_mode") == "100644" and name.name == item["original_member"]
                       and item["manifest_path"] == "/".join(parts[:4]) + "/run.json")
        if member == "coarse_compressed_readback":
            from archive_retired_coarse_readbacks_4f20805d import permitted
            parts = name.parts
            matches = (len(parts) == 6 and parts[:2] == ("results", "runs") and parts[4] == "output"
                       and permitted("/".join(parts[2:4]), parts[5]))
        if member == "retired_search_group_member":
            parts = name.parts
            matches = (len(parts) == 8 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                       and parts[3].startswith("extension-1-") and parts[4:6] == ("output", "points")
                       and re.fullmatch(r"cycle_[0-9]{3}", parts[6]) is not None
                       and int(parts[6][6:]) <= 144 and int(parts[6][6:]) not in (5, 6)
                       and parts[7] in ("progress.json", *search_names))
        if member == "prior_half_iteration":
            parts = name.parts
            cases = (
                "47464909476/extension-1-H080-five-half-fields-original-iterations-mapped-source-axis-replay",
                "47468397611/extension-1-H150-h010-five-actual-half-fields-mapped-source-trial-energy-resume",
                "47468397611/extension-1-H150-h020-five-actual-half-fields-mapped-source-trial-energy-resume",
                "47468397611/extension-1-H150-h040-five-actual-half-fields-mapped-source-trial-energy-resume",
                "47477186826/extension-1-H060-five-half-fields-continue-from-current-force-and-inverse",
                "47491015309/extension-1-H020-five-half-fields-short-G3-search-from-measured-force-and-inverse",
                "47504220341/extension-1-H010-five-half-fields-short-G3-search-from-measured-force-and-inverse",
                "47504220341/extension-1-H040-five-half-fields-short-G3-search-from-measured-force-and-inverse",
                "47504220341/extension-1-H060-a0-a30-half-fields-actual-coefficient-checkpoint",
                "47504220341/extension-1-H060-a45-a60-a90-half-fields-actual-coefficient-checkpoint",
                "47504220341/extension-1-H080-five-half-fields-short-G3-search-on-actual-material-axes",
                "47536379766/extension-1-H040-five-half-fields-four-G5-and-current-zero-degree-G3-readback",
            )
            matches = (len(parts) == 8 and parts[:2] == ("results", "runs")
                       and "/".join(parts[2:4]) in cases and parts[4:6] == ("output", "fields")
                       and parts[6] in ("a0", "a30", "a45", "a60", "a90") and parts[7] == "progress.json")
        if member in ("retired_free_iteration", "retired_free_iteration_alias"):
            parts = name.parts
            matches = (len(parts) == 8 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                       and parts[3].startswith("extension-1-") and parts[4:6] == ("output", "points")
                       and len(parts[6]) == 9 and parts[6].startswith("cycle_") and parts[6][6:].isdigit()
                       and int(parts[6][6:]) <= 144 and int(parts[6][6:]) not in (5, 6)
                       and parts[7] == "progress.json")
        if member == "path_summary.json" and item.get("kind") == "hash_only_restoration_ledger":
            from archive_prior_phase_summaries_4f20805d import RESTORATION_LEDGER
            expected = RESTORATION_LEDGER.get(item["path"])
            matches = bool(expected and expected == (item["bytes"], item["git_blob"], item["producer_script"]))
        if member == "completed_output_record":
            parts = name.parts
            own_output = (len(parts) >= 6 and parts[:2] == ("results", "runs")
                          and parts[2].isdigit() and parts[3].startswith("extension-1-")
                          and parts[4] == "output")
            run_id = int(parts[2]) if own_output else 0
            if item["kind"] == "original_provisional_H060_K17_plot":
                matches = (parts[:-1] == ("results", "runs", "46957360340",
                                          "extension-1-render-H060-K17-provisional-free-paths", "output", "figures")
                           and name.name in ("free_amplitude_energy_4f20805d.png",
                               "free_amplitude_partition_H150_h0p6_4f20805d.png",
                               "free_barrier_ratio_4f20805d.png", "free_fold_resolution_4f20805d.png",
                               "free_phase_cycle_4f20805d.png"))
            elif item["kind"] == "native_grip_resume":
                matches = (own_output and 46978155586 <= run_id <= 47149935428
                           and parts[3].startswith(("extension-1-contact-", "extension-1-resume-contact-"))
                           and parts[5:] == ("contact_resume.json",))
            elif item["kind"] == "retired_radial_detail":
                matches = (own_output and 47453163981 <= run_id <= 47498768423
                           and parts[3].startswith("extension-1-contact-H020-soft-free-out295-")
                           and parts[5:] == ("ritz_result.json",))
            elif item["kind"] == "superseded_plot_metadata":
                matches = (own_output and 47270394616 <= run_id <= 47453163981
                           and parts[5:] == ("phase_history_figures", "figures.json"))
            elif item["kind"] == "superseded_prefix_png":
                registered_prefix = 47270394616 <= run_id <= 47453163981 or parts[2:4] in (
                    ("47458606490", "extension-1-H060-actual-step2p5-return142p5-source-iterate32-to-original-zero"),
                    ("47462810417", "extension-1-H010-own-45-degree-zero-face-actual-outgoing-and-return-history"),
                    ("47470335805", "extension-1-H060-fine-return135-from-measured-137p5-and-stopped30-to-original-zero"),
                )
                matches = (own_output and registered_prefix
                           and len(parts) == 7 and parts[5] == "phase_history_figures"
                           and parts[6] in ("amplitude_vs_orientation.png", "energies_vs_orientation.png",
                                            "torque_and_strains_vs_orientation.png"))
            elif item["kind"] == "superseded_complete_curve_png":
                closed_amplitude = (
                    run_id == 47267791095
                    and parts[3] == "extension-1-H150-h010-a60-seven-actual-material-peaks-and-two-thickness-E-C-tables"
                    and len(parts) == 7 and parts[5] == "H150_positive_240"
                    and parts[6] in ("H150_h010_L2_120_positive_fixed_amplitudes.png",
                                     "H150_h020_L2_120_positive_fixed_amplitudes.png"))
                closed_phase = (
                    run_id == 47484218549
                    and parts[3] == "extension-1-H010-out160-actual-iteration65-mapped-current-source"
                    and len(parts) == 7 and parts[5] == "phase_history_figures"
                    and parts[6] in ("amplitude_vs_orientation.png", "energies_vs_orientation.png",
                                     "torque_and_strains_vs_orientation.png"))
                matches = own_output and (closed_amplitude or closed_phase)
            elif item["kind"] == "applied_storage_plan":
                matches = (own_output and run_id in (47461397725, 47470826871, 47475712151,
                                                     47485623108, 47487654057)
                           and parts[3] == "extension-1-archive-old-owned-run-manifest-bodies"
                           and parts[5:] == ("archival_plan.json",))
        if member == "retired_working_check":
            parts = name.parts
            old_case = (len(parts) >= 5 and parts[:2] == ("results", "runs")
                        and parts[2].isdigit() and int(parts[2]) <= 47414895521
                        and parts[3].startswith("extension-1-"))
            case_output = old_case and parts[4] == "output"
            historical_output = ("pad_replay_components.json", "native_runtime_attempts.json",
                                 "cache_driver.json", "single_force_progress.json",
                                 "accepted_field_replay.json", "sync_newton_progress.json")
            matches = (
                (old_case and len(parts) == 5 and name.name == "source_manifest_merge_4f20805d.json")
                or (case_output and len(parts) == 6 and name.name in historical_output)
                or (case_output and len(parts) == 8 and parts[5] == "native_runtime"
                    and parts[6].startswith("mode_") and name.name == "native_runtime_probe.json")
                or (case_output and len(parts) == 8 and parts[5] == "fields"
                    and parts[3].startswith("extension-1-contact-") and name.name == "initial.json")
                or (case_output and len(parts) == 7 and parts[5] == "moving_pad"
                    and parts[3].startswith("extension-1-contact-") and name.name == "same_field.json")
                or (case_output and parts[5:] == ("points", "D150_h060-a90-i00",
                                                  "corrector_resume_cache_use.json")))
        if member == "earlier_positive_spectrum":
            parts = name.parts
            case_output = (len(parts) >= 6 and parts[:2] == ("results", "runs")
                           and parts[2].isdigit() and int(parts[2]) <= 47501539093
                           and parts[3].startswith("extension-1-contact-") and parts[4] == "output")
            direct_names = ("compliant_spectrum.json", "thin_fixed_peak_spectrum.json",
                            "current_soft_spectrum.json", "spectrum.json")
            matches = case_output and ((len(parts) == 6 and name.name in direct_names)
                                       or parts[5:] == ("field", "spectrum.json"))
        if member == "finished_L2_path_summary":
            parts = name.parts
            matches = (len(parts) == 6 and parts[:2] == ("results", "runs")
                       and parts[2].isdigit() and 47156224346 <= int(parts[2]) <= 47249054908
                       and parts[3].startswith(("extension-1-D150-", "extension-1-H150-"))
                       and parts[4:] == ("output", "path_summary.json"))
        if member == "retired_held_spectrum":
            parts = name.parts
            in_case = (len(parts) >= 6 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                       and parts[3].startswith("extension-1-contact-") and parts[4] == "output")
            top_names = ("current_fixed_spectrum.json", "current_soft_spectrum.json", "finer_pad_spectrum.json")
            matches = in_case and ((len(parts) == 6 and name.name in top_names)
                                  or (len(parts) == 8 and parts[5] in ("branches", "fields")
                                      and name.name == "spectrum.json"))
        if member == "completed_contact_detail":
            parts = name.parts
            at_output = (len(parts) >= 6 and parts[:2] == ("results", "runs") and parts[2].isdigit()
                         and parts[3].startswith("extension-1-contact-") and parts[4] == "output")
            main_details = ("contact_grid_result.json", "penalty_result.json", "order20_result.json",
                            "compliant_source_result.json", "thin_fixed_peak_result.json",
                            "fine_pad_result.json")
            matches = at_output and ((len(parts) == 6 and name.name in main_details)
                                     or (len(parts) == 8 and parts[5] == "branches"
                                         and name.name == "branch_details.json"))
        if member == "accepted_phase_search":
            matches = name.name in search_names and name.parent.parent.name == "points"
        if member == "prior_case_diagnostic":
            old_record = name.parent.name == "output" and name.name in (
                "cache_driver.json", "captured_native_replay.json", "fixed_sample_transport.json",
                "material_registration.json", "source_phase_times.json", "fixed_geometry_cache.json",
                "phase_sample_cache_stats.json", "anchor_mapped_samples.json",
                "fixed_source_cache.json", "geometry_cache.json",
                "immutable_sample_cache.json", "mapped_samples.json",
                "mapped_source_cache.json", "material_sample_cache.json",
                "new_wall_mapped_samples.json", "sample_cache.json")
            source_timing = (name.name == "source_phase_times.json" and name.parent.name == "G3"
                             and "/output/" in item["path"] and "/extension-1-" in item["path"])
            closed_point = (name.name == "progress.json" and name.parent.name.startswith("cycle_")
                            and name.parent.parent.name == "points" and item["path"].startswith(
                                "results/runs/47481123765/extension-1-H020-return155-actual-iteration3-mapped-current-source/output/points/"))
            independent_cache = (name.name == "independent_geometry_cache.json" and len(name.parts) == 6
                                 and name.parent.name == "output" and (name.parts[2], name.parts[3]) in (
                                     ("47506555501", "extension-1-contact-H020-fixed-free-first-return-from-actual-3-chronological"),
                                     ("47506555501", "extension-1-contact-H020-soft-free-first-return-from-actual-3-chronological"),
                                     ("47506555501", "extension-1-contact-H080-fixed-sync-first-return-from-actual-5-chronological"),
                                     ("47522775808", "extension-1-contact-H060-soft-sync-real-i5-and-next-iterate-to-first-return"),
                                     ("47522775808", "extension-1-contact-H080-fixed-free-real-i8-and-next-iterate-to-first-return"),
                                     ("47527596385", "extension-1-contact-H020-soft-sync-real-i4-G5-material-carry-to-first-return"),
                                     ("47529887235", "extension-1-contact-H080-soft-sync-real-i12-from-measured-191-to-first-return"),
                                 ))
            matches = old_record or source_timing or closed_point or independent_cache
        allowed_root = (item["path"].startswith("results/runs/") or
                        (member == "completed_publication_transaction" and matches
                         and name.parent in (Path("results/source_receipts"), Path("results"), Path("parameters"))))
        if name.is_absolute() or ".." in name.parts or not allowed_root or not matches:
            raise ValueError(f"Out-of-scope recovery path {item.get('record_type', member)}: {name}")
        if member == "index.json":
            parts = name.parts
            fold_index = "/states/blocks/" in item["path"] and "/extension-1-fold-" in item["path"]
            full_section = parts[-5:] in (("G3", "states", "blocks", "full_section", "index.json"),
                                          ("G5", "states", "blocks", "full_section", "index.json"))
            zero_face = (len(parts) == 11 and parts[2] in ("47350839421", "47391155818", "47394422287", "47398014025", "47450905019", "47457971285")
                         and parts[3].startswith("extension-1-") and parts[4:6] == ("output", "tangents"))
            old_escape = (len(parts) == 12 and parts[2] in ("47161130215", "47180386168", "47228614340", "47238973475")
                          and parts[3].startswith("extension-1-escape-a90-")
                          and parts[4:6] == ("output", "points")
                          and parts[6].split("-")[0] in ("minimum", "saddle"))
            if not (fold_index or (full_section and (zero_face or old_escape))):
                raise ValueError("Out-of-scope completed section index")
        if member == "ritz_summary.json" and ("/extension-1-contact-" not in item["path"] or name.parent.name != "output"):
            raise ValueError("Out-of-scope held Ritz summary")
        if member == "path_summary.json" and name.parent.name != "output":
            raise ValueError("Out-of-scope archived phase summary")
        if member == "restoration.json" and name.parent.name != "output":
            raise ValueError("Out-of-scope completed history import")
        if member == "receipt.json" and name.parent.parts[-2:] != ("output", "boundary_replay"):
            raise ValueError("Out-of-scope completed boundary replay")
        path = task/name
        if item.get("git_mode") == "120000":
            if not path.is_symlink():
                if os.path.lexists(path):
                    raise ValueError("Expected original tracked relative link: " + item["path"])
                return False
            raw = os.fsencode(os.readlink(path))
            if raw != os.fsencode(os.path.relpath(task / item["target"], path.parent)):
                raise ValueError("Changed archived phase link target: " + item["path"])
        else:
            if item.get("git_mode") == "100644" and path.is_symlink():
                raise ValueError("Original phase iteration must be an ordinary file: " + item["path"])
            if not path.exists():
                return False
            if item.get("git_mode") == "100644" and (not path.is_file() or path.stat().st_mode & 0o111):
                raise ValueError("Changed original regular file mode: " + item["path"])
            raw = path.read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        if (member in ("completed_k17_free_export", "early_family_probe_export", "grip_refinement_detail_export")
                or (member in ("completed_publication_transaction", "run.json") and "pointer" in item)
                or (member == "closed_source_statistics" and item.get("record_type") == "publication_merge_receipt" and "pointer" in item)):
            pointer = item["pointer"]
            if len(raw) == pointer["bytes"] and blob == pointer["git_blob"] and hashlib.sha256(raw).hexdigest() == pointer["sha256"]:
                return False
            if len(raw) != item["bytes"] or blob != item["git_blob"]:
                raise ValueError("Changed original payload or location record: " + item["path"])
            if "sha256" in item and hashlib.sha256(raw).hexdigest() != item["sha256"]:
                raise ValueError("Changed original export SHA-256: " + item["path"])
            # The producer member SHA is checked for every existing or restored result before sealing.
            return True
        if len(raw) != item["bytes"] or hashlib.sha256(raw).hexdigest() != item["sha256"] or blob != item["git_blob"]:
            raise ValueError("Existing local body differs from the archived original: " + item["path"])
        return True
    for source, item, member in records:
        if not verify(item, member):
            pending[source].append((item, member))
    restored = 0
    restored_progress = 0
    restored_links = 0
    restored_indexes = 0
    restored_summaries = 0
    restored_history_records = 0
    restored_prior_diagnostics = 0
    restored_phase_summaries = 0
    restored_contact_details = 0
    restored_held_spectra = 0
    restored_readbacks = 0
    restored_old_output_records = 0
    sources = sorted(pending)
    if any(len(s) != 40 or any(c not in "0123456789abcdef" for c in s) for s in sources):
        raise ValueError("Invalid immutable source commit")
    from prefetch_registered_short_git_blobs_4f20805d import prefetch, complete as record_prefetch_complete
    blob_prefetch = prefetch(root, pending)
    missing = list(sources)
    if sources:
        # An ordinary cat-file probe may fetch a missing commit in a partial clone.
        # An older Git without this option uses the explicit shallow fetch for every donor.
        capability = subprocess.run(["git", "--no-lazy-fetch", "--version"], cwd=root,
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if capability.returncode == 0:
            queries = "\n".join(sources) + "\n"
            states = subprocess.check_output(
                ["git", "--no-lazy-fetch", "cat-file", "--batch-check=%(objectname) %(objecttype)"],
                cwd=root, input=queries, text=True).splitlines()
            missing = []
            if len(states) != len(sources):
                raise ValueError("Incomplete local donor probe")
            for source, state in zip(sources, states):
                if state == source + " missing":
                    missing.append(source)
                elif state != source + " commit":
                    raise ValueError("Unexpected archived donor object type: " + source)
    if missing:
        git_transfer(root, "fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", *missing)
    for source, items in pending.items():
        paths = [relative+"/"+item["path"] for item, _ in items]
        git_transfer(root, "restore", "--source="+source, "--worktree", "--", *paths)
        for item, member in items:
            if not verify(item, member):
                raise ValueError("Restoration did not produce the original body")
        restored += len(items)
        restored_progress += sum(member in ("progress.json", "retired_free_iteration", "prior_half_iteration") for _, member in items)
        restored_links += sum(member == "retired_free_iteration_alias" or
                              (member == "retired_search_group_member" and item["git_mode"] == "120000")
                              for item, member in items)
        restored_prior_diagnostics += sum(member == "retired_search_group_member" and item["git_mode"] == "100644"
                                         for item, member in items)
        restored_indexes += sum(member == "index.json" for _, member in items)
        restored_summaries += sum(member == "ritz_summary.json" for _, member in items)
        restored_history_records += sum(member in ("restoration.json", "receipt.json") for _, member in items)
        restored_prior_diagnostics += sum(member in ("prior_case_diagnostic", "accepted_phase_search", "retired_working_check", "closed_source_statistics") for _, member in items)
        restored_phase_summaries += sum(member in ("path_summary.json", "finished_L2_path_summary") for _, member in items)
        restored_held_spectra += sum(member in ("retired_held_spectrum", "earlier_positive_spectrum") for _, member in items)
        restored_contact_details += sum(member == "completed_contact_detail" for _, member in items)
        restored_readbacks += sum(member == "coarse_compressed_readback" for _, member in items)
        restored_old_output_records += sum(member in ("completed_output_record", "completed_k17_free_export", "early_family_probe_export",
                                                     "grip_refinement_detail_export", "completed_publication_transaction")
                                           for _, member in items)
    check_export_manifest_outputs(task, root, relative, records, export_manifests)
    record_prefetch_complete(blob_prefetch, len(records), len(sources), len(missing))
    print(json.dumps(dict(restored_original_manifest_bodies=restored - restored_readbacks - restored_progress - restored_links - restored_indexes - restored_summaries - restored_history_records - restored_prior_diagnostics - restored_phase_summaries - restored_contact_details - restored_held_spectra - restored_old_output_records,
                          restored_old_output_records=restored_old_output_records,
                          restored_retired_held_point_spectra=restored_held_spectra,
                          restored_completed_contact_details=restored_contact_details,
                          restored_prior_phase_summaries=restored_phase_summaries,
                          restored_prior_numerical_cache_and_accepted_point_records=restored_prior_diagnostics,
                          restored_original_history_import_and_boundary_replay_records=restored_history_records,
                          restored_original_held_ritz_summaries=restored_summaries,
                          restored_original_fold_block_indexes=restored_indexes,
                          restored_original_coarse_readbacks=restored_readbacks,
                          restored_original_relative_links=restored_links,
                          restored_original_progress_bodies=restored_progress,
                          restored_bookkeeping_catalogs=restored_catalogs,
                          verified_registered_bodies=len(records), immutable_donors_needed=len(sources),
                          immutable_donors_fetched=len(missing), numerical_recomputations=0)))

if __name__ == "__main__":
    if os.environ.get("CASE") in (
            "rules-refresh",
            "inspect-owned-publication-receipts-for-required-capacity",
            "inspect-exact-historical-material-body-duplicates-for-capacity",
            "inspect-historical-note-and-run-body-capacity",
            "read-actual-H060-second-cancellation-context",
            "read-actual-H060-observed-worker-cancellation-context",
            "read-H080-sync657-actual-592-failure-context",
            "read-H080-sync657-615-reader-failure-context",
            "read-H060-original-M28-recorded-runtime-and-frozen-source-identities"):
        print("This read-only administrative job does not consume numerical archive bodies.")
    else:
        with record_failure("archived_run_manifests"):
            from restore_exact_historical_material_body_aliases_4f20805d import restore as restore_material_aliases
            restore_material_aliases()
            main()
            from preload_preserved_H080_native_inputs_at_registered_paths_4f20805d import install
            install()
