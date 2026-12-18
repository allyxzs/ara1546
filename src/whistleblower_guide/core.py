"""Core of ARA 1546 Whistleblower Guide.

Explains, generically and offline, which reporting channels tend to fit a
situation, how to preserve evidence, and what raises retaliation risk.
It is an explainer, not legal advice: it does not replace a lawyer or an
official body, does not guarantee protection or anonymity, and the user must
verify the official channel for their country/sector before reporting.
"""
FACT_TYPES = {"corruption", "fraud", "public_funds", "safety", "environment",
              "harassment", "discrimination", "data_privacy", "other"}
SECTORS = {"public", "private", "nonprofit"}
ANONYMITY = {"required", "preferred", "open"}
CHANNELS = ("internal_ethics", "ombudsman", "external_regulator",
            "audit_body", "prosecutor", "law_enforcement",
            "labor_inspectorate", "professional_body", "press")
BOOL_FIELDS = ("immediate_danger", "implicated_manager", "internal_trust",
               "sole_witness", "small_team", "prior_threats",
               "precarious_contract", "high_value")
EVIDENCE_ITEMS = ("timeline", "documents", "messages", "witnesses",
                  "amounts_dates", "copies_backed_up", "originals_untouched",
                  "own_notes")
DISCLAIMER = {
    "en": ("This guide does not replace a lawyer or an official body, does not "
           "guarantee protection or anonymity, and is not legal advice. "
           "Verify the official channel for your country and sector before reporting."),
    "pt": ("Este guia não substitui advogado nem órgão oficial, não garante "
           "proteção nem anonimato e não é aconselhamento jurídico. "
           "Verifique o canal oficial do seu país e setor antes de denunciar."),
    "es": ("Esta guía no sustituye a un abogado ni a un organismo oficial, no "
           "garantiza protección ni anonimato y no es asesoramiento jurídico. "
           "Verifica el canal oficial de tu país y sector antes de denunciar."),
}


def validate(case):
    if not isinstance(case, dict):
        raise ValueError("case must be an object")
    if case.get("fact_type") not in FACT_TYPES:
        raise ValueError(f"unknown fact_type: {case.get('fact_type')}")
    if case.get("sector", "private") not in SECTORS:
        raise ValueError(f"unknown sector: {case.get('sector')}")
    if case.get("anonymity", "preferred") not in ANONYMITY:
        raise ValueError(f"unknown anonymity: {case.get('anonymity')}")
    for f in BOOL_FIELDS:
        if f in case and not isinstance(case[f], bool):
            raise ValueError(f"{f} must be boolean")
    ev = case.get("evidence", [])
    if not isinstance(ev, list) or any(e not in EVIDENCE_ITEMS for e in ev):
        raise ValueError(f"evidence must be a list drawn from {sorted(EVIDENCE_ITEMS)}")
    return case


def _norm(case):
    validate(case)
    c = {"sector": "private", "anonymity": "preferred", "evidence": []}
    c.update(case)
    for f in BOOL_FIELDS:
        c.setdefault(f, False)
    c.setdefault("internal_trust", True)
    return c


def recommend_channels(case):
    """Rank generic reporting channels for the situation (score 0-100)."""
    c = _norm(case)
    scores = {ch: 20 for ch in CHANNELS}
    reasons = {ch: [] for ch in CHANNELS}

    def add(ch, pts, why):
        scores[ch] = max(0, min(100, scores[ch] + pts))
        if why not in reasons[ch]:
            reasons[ch].append(why)

    fact, sector, anon = c["fact_type"], c["sector"], c["anonymity"]
    # Fact-type fit
    fit = {
        "corruption": [("prosecutor", 35), ("audit_body", 30), ("ombudsman", 25)],
        "public_funds": [("audit_body", 40), ("ombudsman", 30), ("prosecutor", 25)],
        "fraud": [("external_regulator", 30), ("prosecutor", 25), ("internal_ethics", 20)],
        "safety": [("labor_inspectorate", 35), ("external_regulator", 30), ("internal_ethics", 15)],
        "environment": [("external_regulator", 40), ("prosecutor", 20), ("ombudsman", 15)],
        "harassment": [("internal_ethics", 30), ("labor_inspectorate", 25), ("ombudsman", 20)],
        "discrimination": [("ombudsman", 30), ("labor_inspectorate", 25), ("internal_ethics", 20)],
        "data_privacy": [("external_regulator", 40), ("internal_ethics", 20)],
        "other": [("ombudsman", 20), ("internal_ethics", 20)],
    }[fact]
    for ch, pts in fit:
        add(ch, pts, "fact_fit")
    if sector == "public":
        add("ombudsman", 20, "public_sector"); add("audit_body", 15, "public_sector")
    if sector == "nonprofit":
        add("external_regulator", 10, "nonprofit_oversight"); add("ombudsman", 10, "nonprofit_oversight")
    if c["immediate_danger"]:
        add("law_enforcement", 80, "immediate_danger")
        add("external_regulator", 15, "immediate_danger")
    if c["implicated_manager"] or not c["internal_trust"]:
        add("internal_ethics", -35, "internal_compromised")
        for ch in ("ombudsman", "external_regulator", "audit_body", "prosecutor"):
            add(ch, 15, "go_external")
    elif c["internal_trust"]:
        add("internal_ethics", 15, "internal_trusted")
    if anon == "required":
        # Internal channels rarely guarantee anonymity; external/official
        # channels more often accept anonymous reports (verify first).
        add("internal_ethics", -25, "anonymity_not_assured")
        for ch in ("ombudsman", "external_regulator", "audit_body", "prosecutor"):
            add(ch, 12, "anonymous_reports_often_accepted")
    elif anon == "open":
        add("internal_ethics", 10, "named_report_ok")
    if c["high_value"]:
        add("audit_body", 10, "high_value"); add("prosecutor", 10, "high_value")
    # Press: last resort, never the default first step.
    add("press", -10, "last_resort")
    ranked = sorted(CHANNELS, key=lambda ch: (-scores[ch], CHANNELS.index(ch)))
    return [{"channel": ch, "score": scores[ch], "reasons": reasons[ch]}
            for ch in ranked]


def retaliation_risk(case):
    c = _norm(case)
    weights = {"implicated_manager": 22, "sole_witness": 18, "small_team": 14,
               "prior_threats": 24, "precarious_contract": 14, "high_value": 8}
    factors = [f for f in weights if c[f]]
    score = min(100, sum(weights[f] for f in factors))
    if c["anonymity"] == "required":
        score = min(100, score + 5); factors.append("anonymity_required")
    level = ("low" if score < 20 else "moderate" if score < 45
             else "high" if score < 70 else "very_high")
    mitigations = []
    if score >= 20:
        mitigations += ["keep_copies_outside_work", "write_timeline_now"]
    if c["implicated_manager"] or not c["internal_trust"]:
        mitigations.append("prefer_external_channel")
    if c["prior_threats"] or score >= 70:
        mitigations += ["seek_legal_advice_first", "document_every_retaliation"]
    if c["anonymity"] == "required":
        mitigations.append("verify_anonymous_route_before_sending")
    mitigations.append("verify_official_channel")
    return {"score": score, "level": level, "factors": factors,
            "mitigations": mitigations}


def evidence_checklist(case):
    c = _norm(case)
    have = set(c["evidence"])
    items = [{"item": item, "done": item in have} for item in EVIDENCE_ITEMS]
    done = sum(1 for i in items if i["done"])
    return {"items": items, "done": done, "total": len(items),
            "percent": round(done / len(items) * 100),
            "missing": [i["item"] for i in items if not i["done"]],
            "warnings": ["do_not_take_originals", "do_not_break_the_law_to_get_evidence",
                         "do_not_alert_suspects"]}


def analyze(case):
    c = _norm(case)
    channels = recommend_channels(c)
    return {
        "agent": "ara1546", "date": "2026-12-18",
        "fact_type": c["fact_type"], "sector": c["sector"],
        "anonymity": c["anonymity"],
        "channels": channels, "top_channel": channels[0]["channel"],
        "risk": retaliation_risk(c), "checklist": evidence_checklist(c),
        "disclaimer": DISCLAIMER,
    }


def demo_case():
    return {"fact_type": "public_funds", "sector": "public",
            "anonymity": "required", "implicated_manager": True,
            "internal_trust": False, "sole_witness": True, "small_team": True,
            "prior_threats": False, "precarious_contract": False,
            "high_value": True, "immediate_danger": False,
            "evidence": ["timeline", "documents", "amounts_dates", "own_notes"]}


def chart_svg(case):
    result = analyze(case)
    rows = result["channels"][:6]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Channel fit chart">',
           '<rect width="880" height="460" fill="#1a0e04"/>',
           '<text x="40" y="46" font-family="monospace" font-size="23" font-weight="700" fill="#fff7ed">ARA 1546 — Channel fit (demo case)</text>',
           '<text x="40" y="74" font-family="monospace" font-size="13" fill="#fdba74">Explainer only — verify the official channel; no guarantee of protection or anonymity.</text>']
    for i, r in enumerate(rows):
        y = 105 + i * 56
        w = int(r["score"] / 100 * 480)
        out.append(f'<text x="40" y="{y + 22}" font-family="monospace" font-size="15" fill="#ffedd5">{r["channel"]}</text>')
        out.append(f'<rect x="300" y="{y}" width="480" height="26" rx="13" fill="#431407"/>')
        out.append(f'<rect x="300" y="{y}" width="{w}" height="26" rx="13" fill="#f97316"/>')
        out.append(f'<text x="795" y="{y + 20}" font-family="monospace" font-size="16" font-weight="700" fill="#ffffff">{r["score"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
