"""Approved training exclusions for specific source variants."""

from hashlib import sha256
import json

from ._duplicate_variants import REVIEWED_VARIANTS


# D1 in 62339db:audit/occurrence_review/near-duplicates-after-J08/D1-applied.tsv.
# Preferred ID, redundant ID, SHA-256 of both source strings in that order.
_REVIEWED_PAIRS = (
    ("sent_002932", "sent_000261", "61ba80b187f956e2e3a75823fcbbd46bbfd461cb8a15ac68e459f92996bbb703"),
    ("sent_017792", "sent_001686", "2a101303ad647c80f0f310a50459cf5dc8df016cd2a2220d48dd95980a5a98d2"),
    ("sent_002237", "sent_006677", "de482cbcfc5759e2e06897db0d31a59eabc34c1b170945742c8c0304be975312"),
    ("sent_002474", "sent_024163", "260a6ce62e871a859aa855b7c171ce4ceb37cc53dce0b8f1893931b5bf3e9768"),
    ("sent_007010", "sent_002586", "daeba1c0cbad8c654056060c73af1af37aa0f9eac2432f2c69d1ff61e4640bd2"),
    ("sent_012411", "sent_003092", "aa3c5c7bd312dbf3e9a0dff9a8b4314fddcefe2ff13b91df750909a589c806eb"),
    ("sent_004549", "sent_010477", "377e6ababfb17977fba6e91c3d0985ba0e5be4d08553e44bfa17f90db0bb8911"),
    ("sent_005035", "sent_015190", "11664c26983d737cab03b9bc172bf27e17a750e31a75ac121cc5d4198a95f7de"),
    ("sent_005142", "sent_017978", "cf210af964f998307158b42d3619b2a9858e50352c0a582e7fe5f8e77fc8d671"),
    ("sent_005244", "sent_018711", "5cb2e8e3cc3470bdff084b85bdbdc3a541a95dc68ffdc36c217b823472a01f73"),
    ("sent_010239", "sent_007435", "6e4acf31c9b98a9c01712050378cbe21c08a049b6c8e69fe272fe05455d19d21"),
    ("sent_009718", "sent_016476", "c987372020ed2465d11e60594cc4941ef5cc4ee7c2ac7281b7e6e9d4129d9ced"),
    ("sent_020542", "sent_009972", "f9dd061af8a8bb48c63fe7e14be913775137a64c01a9bef5021cf45626ed9045"),
    ("sent_010948", "sent_022585", "b8dc6ba83aa0d91f7e9639cd2648a497cbdb2883ba6c1d76475b781c3c61d3a1"),
    ("sent_011464", "sent_014135", "e1cd32d7b794bb92bcd355ddc8993f1215decafa8cc68f973116646f62b5dfa9"),
    ("sent_011738", "sent_028716", "0bb0a7af691696d9836f91c54a790c404fa9e29aab1141b477873e33f56f021c"),
    ("sent_025043", "sent_016303", "d6debbb045603922e3c3c675891d7ba451adf704e9ba8a31e8752f082f6cd9e8"),
    ("sent_029565", "sent_017139", "d70ea623c86dbce426789b43a2e561235f48cb90674abf9dfe88468b40852cea"),
    ("sent_024749", "sent_028242", "e461f99a65be3f1cebdf0ef05b26547b2a03f1262e4186e56d04ab70d1ca06fb"),
    ("sent_028769", "sent_027711", "884daee5f94e8a795adc32e2975c6d5086a19c6bedb68755886ed3ccc986a77e"),
)


# D2 in 62339db:audit/occurrence_review/near-duplicates-after-J08/D2-applied.tsv.
# Both scripts differ only in whitespace for these reviewed pairs.
_REVIEWED_SPACING_PAIRS = (
    ("sent_007511", "sent_001059", "819d85affcfbf60c17b0d9f00dea1ebc27136d8b69ffc74ad9fb1ec7b2f2be7b"),
    ("sent_005137", "sent_001079", "2fe670578066c6ec9609b2a90804475b93ad27b6ad156e7a159f07b37aa69328"),
    ("sent_002551", "sent_008236", "da26e9393c888e181d432464a3cdabd2099afaf7ad16240f9817d79a9e27e080"),
    ("sent_008151", "sent_003963", "17496449599407b2a30c4e2cf2725f7fe88ccc81af3cd54c4c0d857b13cbb5c7"),
    ("sent_004256", "sent_008413", "0c2e4d4ca73aad96a0a3d4ac7cdd57801071819d3ccd60a37d86c00b09b5d125"),
    ("sent_013046", "sent_005864", "1531056f22fe06660e2296818c5f107543160f447c4213983eca4039d05fbd5b"),
    ("sent_009850", "sent_006375", "2b5a51bb1f5e5e437115663accd02f3ea51d4c45e70666752dab73accfb465ba"),
    ("sent_006946", "sent_011485", "7db003235d995b539e41704d70203449c52e60f6d92671c9a58e1a0301030368"),
    ("sent_027119", "sent_007128", "8ec25e0f4ccda47694da51c0429a8ef4040893142a8ac5837f91d20792c24254"),
    ("sent_009133", "sent_016249", "39e72c5aeb8732330834a969c61388f15d181a1ac1200526bd888683784ab118"),
    ("sent_009833", "sent_018483", "e758d61f18f11f732d52bc42b7ab1a516a4a841d9b90ad33af200dea3dfc54cf"),
    ("sent_012673", "sent_009867", "3db69b665daa1412ce61cb6d651bc476c2e5dd9b4f7c229d017b116e567c4dea"),
    ("sent_015856", "sent_010424", "116dabaf6fdc5203edab33fcaaeb10f6ce34f40f8a3c76a39a1b742a485b0f87"),
    ("sent_025327", "sent_012105", "5ef623fd0b6a9954866a136f78610bc79ec2e43ecbc97ff071010aeec3eff418"),
    ("sent_025327", "sent_015549", "cb7a75b9bcd7376817be2e86edd91b101ebd79381e7eb416272f08ffa80d9fce"),
    ("sent_025327", "sent_018265", "d2867bc2d994b317aef52f804eacb4623cbc9f120ec6682249912345bb9e1f5b"),
    ("sent_012198", "sent_018593", "de1fa59fa68a89be38d39fb105aaa950dfd78b8d637b8077a873474ece659d24"),
    ("sent_027434", "sent_012234", "24f66dc2ebdad414fadeb5880c58a3ebc13c562b3eba5e28b0c8aa262e1b4fb6"),
    ("sent_012283", "sent_017383", "a801751b4de7609b739cc26117ebef139f7074e9be697e7ffe315c71caa999f9"),
    ("sent_012855", "sent_017473", "03b6322d5356d815b8c0898581a72092588ae8c6c9a1692dc9ea2c54eaf35dce"),
    ("sent_019219", "sent_012946", "3243340325946419d1b1d387bff03b9db4dbb60ec23ab2395d4325de7af090c9"),
    ("sent_013334", "sent_028449", "1a75488081ca674152c3df25de44ed242e24e7b7626396296dbca525a296f0a5"),
    ("sent_019741", "sent_014112", "d81228eee014df4149c8b59e2da9b49c68d134b194a28f16a5f1866f6e272037"),
    ("sent_022512", "sent_015423", "8124671c72744e4dec85ce7706544aece66c5479df68e47ca6a0969696456f62"),
    ("sent_022125", "sent_016158", "c3effa017bd3882fc2721a9cc5c12a9a18cce830d4988ed04d5bd1eccf0a0b38"),
    ("sent_024708", "sent_016198", "8ba3aa06459578bf88ec5f243e461e9bf01163440cca3686dec0474b2a6c6c8b"),
    ("sent_020657", "sent_016587", "2ee02f6ed23e8f7962f5f8adccd4a182b930afae4ec997052d71ac0d066ff70e"),
    ("sent_027648", "sent_017916", "78fff96aa00ff1f3c9c7a1612e6bbcab7ce480606a5bf2e731d26ec17ad77be7"),
    ("sent_029622", "sent_019153", "bce0177d37ce4a11285898d11b471847aa1aa24c348c40a72f1dbe896c40d956"),
    ("sent_024768", "sent_019378", "3c4a82d97de6beb4103cdc810e52a685a31b7227c3c28adce07e10fe879443b2"),
    ("sent_022183", "sent_019544", "49fd94affa13fc3ab2278d68223153be050a6dea15ab2dd0abd0e9cb80bb0207"),
    ("sent_025878", "sent_021088", "c94657f59603fc0bace70221846cd1e5ded1a9e449edb458ac0b8c9a512ed679"),
    ("sent_022024", "sent_028415", "0df07f1c800438934f082d6cf55a93f9d21906821130f48428e33891ed7de9e2"),
    ("sent_023290", "sent_029803", "46dccee2339629eb0dbc8e1f05a556417cbdeeb1074f4acd37635a2fb95e50b2"),
    ("sent_025901", "sent_024541", "c1756c9706513c9881380c4e7c631c0a37829b96887f0dea1886d5093e716f5d"),
    ("sent_025396", "sent_027300", "cefbfce82b0f57a81cdab87424ee63539ea69fd30be13d51a28d9145e85b0361"),
    ("sent_027493", "sent_026653", "4daaddd0e07cc978b2804549a5135230f3ec5bde30da88e889c940fa4dd9840c"),
    ("sent_027493", "sent_028235", "d50d8c6c390b601472fdb1657e02f7d67ba614534f5c0c207475fc1bf41bf28f"),
    ("sent_027354", "sent_028638", "9d5aeb8520854aa596b9190476276b9c44dfa4f90dc331dddb924b61c1a21f96"),
    ("sent_029976", "sent_028480", "135591eac30d96fbe7e8fd46f7e4ddb4d08f9766d1ef8aa9664628db4afdb8aa"),
)


def source_pair_digest(preferred: str, redundant: str) -> str:
    sources = json.dumps([preferred, redundant], ensure_ascii=False)
    return sha256(sources.encode("utf-8")).hexdigest()


def variant_digest(preferred: tuple[str, str], redundant: tuple[str, str]) -> str:
    """Bind the D3–D7 selection to both source texts and their individual readings."""
    texts = json.dumps([preferred, redundant], ensure_ascii=False)
    return sha256(texts.encode("utf-8")).hexdigest()


def reviewed_duplicate_ids(pairs: dict[tuple[str, str], str]) -> set[str]:
    """Apply a decision only when both reviewed rows survive exact deduplication."""
    decisions = _REVIEWED_PAIRS + _REVIEWED_SPACING_PAIRS
    reviewed = {sid for keep, omit, _ in decisions + REVIEWED_VARIANTS for sid in (keep, omit)}
    available = {sid: pair for pair, sid in pairs.items() if sid in reviewed}
    excluded = set()
    for keep, omit, digest in decisions:
        if keep not in available or omit not in available:
            continue
        source, target = available[keep]
        other_source, other_target = available[omit]
        if source_pair_digest(source, other_source) != digest:
            continue
        if (keep, omit, digest) in _REVIEWED_SPACING_PAIRS:
            target = "".join(target.split())
            other_target = "".join(other_target.split())
        if target == other_target:
            excluded.add(omit)
    for keep, omit, digest in REVIEWED_VARIANTS:
        if keep in available and omit in available and variant_digest(available[keep], available[omit]) == digest:
            excluded.add(omit)
    return excluded
