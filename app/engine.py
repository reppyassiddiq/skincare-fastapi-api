from app.firestore_service import (
    get_all_aturan_skincare,
    get_all_aturan_solusi,
    get_skincare_by_codes,
    get_solusi_by_codes,
    get_jenis_kulit_by_codes,
)


def count_match(rule_items: list[str], user_items: list[str]) -> int:
    return len(set(rule_items).intersection(set(user_items)))


def forward_chaining(gejala_kode: list[str], kebiasaan_kode: list[str]):
    aturan_skincare = get_all_aturan_skincare()
    aturan_solusi = get_all_aturan_solusi()

    jenis_kulit_hasil = set()
    skincare_hasil = set()
    solusi_hasil = set()

    matched_skincare_rules = 0
    matched_solusi_rules = 0

    best_skincare_match = 0
    best_solusi_match = 0

    # aturan skincare: ambil rule dengan kecocokan terbaik
    for rule in aturan_skincare:
        rule_gejala = rule.get("gejala_kode", [])
        rule_jenis_kulit = rule.get("jenis_kulit_kode")
        rule_skincare = rule.get("skincare_kode", [])

        jumlah_cocok = count_match(rule_gejala, gejala_kode)
        total_rule = len(rule_gejala)

        # syarat minimal: 2 gejala cocok
        if jumlah_cocok >= 2:
            if jumlah_cocok > best_skincare_match:
                best_skincare_match = jumlah_cocok
                jenis_kulit_hasil.clear()
                skincare_hasil.clear()

                if rule_jenis_kulit:
                    jenis_kulit_hasil.add(rule_jenis_kulit)

                if rule_skincare:
                    skincare_hasil.update(rule_skincare)

                matched_skincare_rules = 1

            elif jumlah_cocok == best_skincare_match:
                if rule_jenis_kulit:
                    jenis_kulit_hasil.add(rule_jenis_kulit)

                if rule_skincare:
                    skincare_hasil.update(rule_skincare)

                matched_skincare_rules += 1

    # aturan solusi: ambil rule dengan kecocokan terbaik
    for rule in aturan_solusi:
        rule_kebiasaan = rule.get("kebiasaan_kode", [])
        rule_solusi = rule.get("solusi_kode")

        jumlah_cocok = count_match(rule_kebiasaan, kebiasaan_kode)

        # syarat minimal: 2 kebiasaan cocok
        if jumlah_cocok >= 2:
            if jumlah_cocok > best_solusi_match:
                best_solusi_match = jumlah_cocok
                solusi_hasil.clear()

                if rule_solusi:
                    solusi_hasil.add(rule_solusi)

                matched_solusi_rules = 1

            elif jumlah_cocok == best_solusi_match:
                if rule_solusi:
                    solusi_hasil.add(rule_solusi)

                matched_solusi_rules += 1

    jenis_kulit_detail = get_jenis_kulit_by_codes(list(jenis_kulit_hasil))
    skincare_detail = get_skincare_by_codes(list(skincare_hasil))
    solusi_detail = get_solusi_by_codes(list(solusi_hasil))

    return {
        "jenis_kulit": jenis_kulit_detail,
        "skincare": skincare_detail,
        "solusi": solusi_detail,
        "matched_skincare_rules": matched_skincare_rules,
        "matched_solusi_rules": matched_solusi_rules,
        "best_skincare_match": best_skincare_match,
        "best_solusi_match": best_solusi_match,
    }