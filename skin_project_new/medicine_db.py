# medicine_db.py  –  Disease × Medicine-type recommendation database
# Each disease has allopathic, ayurvedic & homeopathic medicines.
# Each medicine carries flags so the get_medicines() helper can filter
# based on the patient's health-form answers (pregnancy, diabetes, allergies, age).

MEDICINE_DB = {
    "Acne": {
        "allopathic": [
            {"name": "Adapalene Gel 0.1%", "brand": "Deriva / Differin", "type": "Topical Retinoid",
             "dosage": "Apply thin layer on affected area at night", "price": "₹180–250",
             "description": "Unclogs pores, reduces inflammation and prevents new acne.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Clindamycin Phosphate 1% Gel", "brand": "Clindac A", "type": "Topical Antibiotic",
             "dosage": "Apply twice daily on pimples after washing face", "price": "₹120–180",
             "description": "Kills acne-causing bacteria on the skin surface.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Benzoyl Peroxide 2.5%", "brand": "Benzac AC", "type": "Antibacterial Agent",
             "dosage": "Apply once daily, increase gradually", "price": "₹200–350",
             "description": "Reduces bacteria and excess oil. May cause mild dryness.",
             "warning": "Start with lower strength to avoid irritation", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Isotretinoin 10 mg", "brand": "Tretiva / Sotret", "type": "Oral Retinoid (Rx only)",
             "dosage": "1 capsule daily after food – doctor supervision required", "price": "₹350–500",
             "description": "For severe cystic acne. Shrinks oil glands dramatically.",
             "warning": "STRICTLY CONTRAINDICATED in pregnancy. Requires blood tests.", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "ayurvedic": [
            {"name": "Kumkumadi Tailam", "brand": "Kottakkal / Kerala Ayurveda", "type": "Facial Oil",
             "dosage": "Apply 3-4 drops on face at night, massage gently", "price": "₹250–450",
             "description": "Saffron-based oil that clears blemishes and brightens skin.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Neem Capsules", "brand": "Himalaya / Organic India", "type": "Blood Purifier",
             "dosage": "2 capsules twice daily after meals", "price": "₹150–220",
             "description": "Purifies blood and fights bacterial skin infections naturally.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Mahamanjisthadi Kwath", "brand": "Baidyanath", "type": "Herbal Decoction",
             "dosage": "15 ml with equal water, twice daily before meals", "price": "₹180–280",
             "description": "Classical blood purifier for chronic acne and skin eruptions.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "homeopathic": [
            {"name": "Berberis Aquifolium Q", "brand": "SBL / Dr. Reckeweg", "type": "Mother Tincture",
             "dosage": "Apply externally on acne spots twice daily", "price": "₹100–180",
             "description": "Clears acne marks and reduces new eruptions.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Hepar Sulph 30C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "4 pellets thrice daily for pustular acne", "price": "₹80–120",
             "description": "Best for pus-filled acne that is sensitive to touch.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Kali Bromatum 30C", "brand": "Dr. Reckeweg", "type": "Oral Pellets",
             "dosage": "4 pellets twice daily", "price": "₹80–130",
             "description": "For acne on face, chest & shoulders, especially in young adults.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
    },
    "Eczema": {
        "allopathic": [
            {"name": "Mometasone Furoate 0.1% Cream", "brand": "Elocon", "type": "Topical Corticosteroid",
             "dosage": "Apply thin layer once daily on affected patches", "price": "₹150–250",
             "description": "Reduces redness, itching and inflammation rapidly.",
             "warning": "Do not use on face for more than 5 days", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Cetirizine 10 mg", "brand": "Cetzine / Zyrtec", "type": "Antihistamine",
             "dosage": "1 tablet at night", "price": "₹30–80",
             "description": "Controls itching and allergic response.", "warning": "May cause drowsiness",
             "unsafe_pregnant": False, "unsafe_drug_allergy": True},
            {"name": "Tacrolimus 0.03% Ointment", "brand": "Tacroz / Protopic", "type": "Immunomodulator",
             "dosage": "Apply twice daily on eczema patches", "price": "₹350–550",
             "description": "Non-steroidal option for sensitive areas like face and neck.",
             "warning": "Avoid sun exposure on treated areas", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "ayurvedic": [
            {"name": "Mahatiktaka Ghritam", "brand": "Kottakkal", "type": "Medicated Ghee",
             "dosage": "1 tsp with warm water twice daily before meals", "price": "₹280–400",
             "description": "Classical Ayurvedic remedy for chronic eczema and dermatitis.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Panchavalkala Kwath (external)", "brand": "AVP", "type": "Herbal Wash",
             "dosage": "Boil, cool and wash affected area twice daily", "price": "₹120–200",
             "description": "Five-bark decoction that soothes inflamed, oozing skin.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Aragwadhadi Kashayam", "brand": "Kottakkal", "type": "Herbal Decoction",
             "dosage": "15 ml with warm water twice daily", "price": "₹160–250",
             "description": "Detoxifies blood and reduces chronic skin inflammation.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "homeopathic": [
            {"name": "Graphites 30C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "4 pellets thrice daily", "price": "₹80–120",
             "description": "For oozing, sticky eczema with cracked skin, especially behind ears.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Sulphur 200C", "brand": "Dr. Reckeweg", "type": "Oral Pellets",
             "dosage": "Single dose weekly – consult homeopath", "price": "₹80–130",
             "description": "For dry, itchy eczema worsened by heat and bathing.",
             "warning": "High potency – take under guidance", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Petroleum 30C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "4 pellets thrice daily", "price": "₹80–120",
             "description": "Best for deep cracked, bleeding eczema worse in winter.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
    },
    "Melanoma": {
        "allopathic": [
            {"name": "Surgical Excision (Primary Treatment)", "brand": "Hospital Procedure", "type": "Surgery",
             "dosage": "Consult oncologist IMMEDIATELY for biopsy and excision", "price": "Varies",
             "description": "Primary treatment – removes melanoma with margin of healthy tissue.",
             "warning": "DO NOT SELF-MEDICATE. See an oncologist TODAY.", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Pembrolizumab", "brand": "Keytruda", "type": "Immunotherapy (Rx)",
             "dosage": "IV infusion every 3 weeks – oncologist administered", "price": "₹1,50,000+/cycle",
             "description": "Checkpoint inhibitor that helps immune system fight melanoma cells.",
             "warning": "Hospital-administered only. Serious side effects possible.", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Dabrafenib + Trametinib", "brand": "Tafinlar + Mekinist", "type": "Targeted Therapy (Rx)",
             "dosage": "Oral – as prescribed by oncologist", "price": "₹2,00,000+/month",
             "description": "For BRAF-mutated melanoma. Targets specific cancer cell pathways.",
             "warning": "Requires genetic testing first. Strictly under oncologist.", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "ayurvedic": [
            {"name": "Kanchanara Guggulu", "brand": "Baidyanath", "type": "Herbal Tablet",
             "dosage": "2 tablets thrice daily – ONLY as supportive care alongside oncology", "price": "₹180–280",
             "description": "Traditional anti-tumour formulation. Supportive role only.",
             "warning": "NOT a substitute for medical treatment. See oncologist first.", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Ashwagandha Capsules", "brand": "Organic India", "type": "Adaptogen",
             "dosage": "1 capsule twice daily for immune support", "price": "₹200–350",
             "description": "Supports immunity and helps cope with treatment stress.",
             "warning": "Use as supplement only, not primary treatment", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "homeopathic": [
            {"name": "Consult Oncologist First", "brand": "—", "type": "Critical Advisory",
             "dosage": "Seek immediate medical attention before any alternative treatment", "price": "—",
             "description": "Melanoma is life-threatening. Homeopathy may be used ONLY as supportive care alongside conventional treatment.",
             "warning": "DO NOT delay conventional treatment for any alternative therapy.", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Arsenicum Album 200C", "brand": "SBL", "type": "Supportive Remedy",
             "dosage": "As prescribed by homeopath – supportive use only", "price": "₹80–130",
             "description": "May support general wellbeing alongside oncology treatment.",
             "warning": "Supportive only. Not a cancer treatment.", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
    },
    "Psoriasis": {
        "allopathic": [
            {"name": "Clobetasol Propionate 0.05% Cream", "brand": "Tenovate / Clobevate", "type": "Potent Steroid",
             "dosage": "Apply thin layer on plaques twice daily for max 2 weeks", "price": "₹80–160",
             "description": "Rapidly reduces thick, scaly psoriatic plaques.",
             "warning": "Do not use on face or groin. Taper gradually.", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Calcipotriol + Betamethasone", "brand": "Daivobet / Xamiol", "type": "Topical Combination",
             "dosage": "Apply once daily on plaques for 4 weeks", "price": "₹400–650",
             "description": "Vitamin D analog + steroid reduces scaling and inflammation together.",
             "warning": "Avoid applying on more than 30% body surface", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Methotrexate 7.5 mg", "brand": "Folitrax", "type": "Immunosuppressant (Rx)",
             "dosage": "Once weekly – strict doctor supervision with blood tests", "price": "₹50–120/week",
             "description": "For moderate-severe psoriasis. Slows rapid skin cell growth.",
             "warning": "CONTRAINDICATED in pregnancy. Requires liver/kidney monitoring.", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "ayurvedic": [
            {"name": "Panchatikta Ghrita Guggulu", "brand": "Kottakkal", "type": "Medicated Ghee Tablet",
             "dosage": "2 tablets twice daily with warm water", "price": "₹220–350",
             "description": "Classical formulation for chronic psoriasis and autoimmune skin issues.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Kaisora Guggulu", "brand": "Baidyanath", "type": "Herbal Tablet",
             "dosage": "2 tablets thrice daily after meals", "price": "₹140–220",
             "description": "Anti-inflammatory formulation for skin and joint issues in psoriasis.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Neem + Turmeric Capsules", "brand": "Isha / Himalaya", "type": "Blood Purifier",
             "dosage": "2 capsules daily on empty stomach", "price": "₹150–250",
             "description": "Natural blood cleanser that reduces psoriatic flare-ups.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "homeopathic": [
            {"name": "Arsenicum Iodatum 30C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "4 pellets thrice daily", "price": "₹80–120",
             "description": "For dry, scaly psoriasis with intense itching.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Graphites 30C", "brand": "Dr. Reckeweg", "type": "Oral Pellets",
             "dosage": "4 pellets thrice daily", "price": "₹80–130",
             "description": "For psoriasis behind ears, scalp and skin folds.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Sulphur 200C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "Single dose weekly", "price": "₹80–130",
             "description": "Constitutional remedy for psoriasis worsened by heat and washing.",
             "warning": "Take under homeopath guidance", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
    },
    "Ringworm": {
        "allopathic": [
            {"name": "Clotrimazole 1% Cream", "brand": "Candid / Canesten", "type": "Topical Antifungal",
             "dosage": "Apply on ring patches twice daily for 4 weeks", "price": "₹60–120",
             "description": "Kills dermatophyte fungi causing ringworm.",
             "warning": "Continue 1 week after symptoms clear", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Terbinafine 250 mg", "brand": "Tyza / Lamisil", "type": "Oral Antifungal (Rx)",
             "dosage": "1 tablet daily for 2–4 weeks", "price": "₹150–300",
             "description": "Systemic antifungal for widespread or resistant ringworm.",
             "warning": "Monitor liver function during treatment", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Luliconazole 1% Cream", "brand": "Lulican / Lulifin", "type": "Topical Antifungal",
             "dosage": "Apply once daily for 2 weeks", "price": "₹180–280",
             "description": "New-generation antifungal effective against resistant dermatophytes.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
        "ayurvedic": [
            {"name": "Gandhak Rasayana", "brand": "Baidyanath / Dabur", "type": "Sulphur-Based Tablet",
             "dosage": "2 tablets twice daily after meals", "price": "₹120–200",
             "description": "Purified sulphur tablet – potent antifungal in Ayurveda.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Dadruvidravana Lepa", "brand": "Kottakkal", "type": "Herbal Paste",
             "dosage": "Apply on ringworm patches twice daily", "price": "₹100–180",
             "description": "Traditional external paste for fungal ring lesions.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Karanja Oil (Pongamia)", "brand": "Kerala Ayurveda", "type": "Medicated Oil",
             "dosage": "Apply on affected area twice daily", "price": "₹120–200",
             "description": "Natural antifungal oil that also soothes itching.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
        "homeopathic": [
            {"name": "Tellurium 30C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "4 pellets thrice daily", "price": "₹80–120",
             "description": "Specific remedy for ringworm with well-defined circular patches.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Sepia 30C", "brand": "Dr. Reckeweg", "type": "Oral Pellets",
             "dosage": "4 pellets thrice daily", "price": "₹80–130",
             "description": "For ringworm in isolated spots, especially in spring season.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Chrysarobinum 6C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "4 pellets twice daily", "price": "₹80–120",
             "description": "For ringworm with dry, scaly patches and intense itching.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
    },
    "Vitiligo": {
        "allopathic": [
            {"name": "Tacrolimus 0.1% Ointment", "brand": "Tacroz Forte", "type": "Immunomodulator",
             "dosage": "Apply twice daily on white patches", "price": "₹350–550",
             "description": "Stimulates repigmentation without steroid side effects.",
             "warning": "Avoid excessive sun after application", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Methoxsalen (8-MOP) 10 mg", "brand": "Melanocyl", "type": "Psoralen (Rx)",
             "dosage": "1 tablet 2 hours before controlled sun exposure", "price": "₹100–180",
             "description": "Increases skin sensitivity to UV for repigmentation therapy.",
             "warning": "STRICTLY avoid excess sun. Risk of burns.", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Betamethasone Valerate 0.1%", "brand": "Betnovate", "type": "Topical Steroid",
             "dosage": "Apply once daily on small patches for 2-3 months", "price": "₹60–120",
             "description": "Steroid that may help repigment recent, small vitiligo patches.",
             "warning": "Not for face. Use under dermatologist guidance.", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
        "ayurvedic": [
            {"name": "Bakuchi (Psoralea) Tailam", "brand": "Kottakkal / AVP", "type": "Medicated Oil",
             "dosage": "Apply on white patches + 15 min morning sun exposure", "price": "₹150–280",
             "description": "Classical Ayurvedic photosensitizer for vitiligo repigmentation.",
             "warning": "Avoid midday sun. May cause redness initially.", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Arogyavardhini Vati", "brand": "Baidyanath", "type": "Herbal Tablet",
             "dosage": "2 tablets twice daily after meals", "price": "₹100–180",
             "description": "Liver detox and skin rejuvenation for vitiligo management.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
            {"name": "Manjishtha Capsules", "brand": "Himalaya", "type": "Blood Purifier",
             "dosage": "2 capsules twice daily", "price": "₹150–230",
             "description": "Promotes even skin tone and supports melanocyte recovery.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "homeopathic": [
            {"name": "Arsenicum Sulph Flavum 6C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "4 pellets thrice daily for 3-6 months", "price": "₹80–130",
             "description": "Top homeopathic remedy for vitiligo – promotes repigmentation.",
             "warning": "Results take months – be patient", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Syphilinum 200C", "brand": "Dr. Reckeweg", "type": "Nosode",
             "dosage": "Single dose monthly – under homeopath guidance", "price": "₹90–150",
             "description": "Constitutional nosode used for deep-seated vitiligo.",
             "warning": "High potency – homeopath supervision needed", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Calcarea Carb 30C", "brand": "SBL", "type": "Oral Pellets",
             "dosage": "4 pellets twice daily", "price": "₹80–120",
             "description": "For vitiligo in fair, overweight individuals with sweaty hands.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
    },
    "Normal": {
        "allopathic": [
            {"name": "Sunscreen SPF 50+", "brand": "La Shield / Neutrogena", "type": "Sun Protection",
             "dosage": "Apply generously 20 min before sun exposure, reapply every 2 hours", "price": "₹350–600",
             "description": "Essential for preventing sun damage, pigmentation and premature ageing.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Niacinamide 10% Serum", "brand": "Minimalist / The Ordinary", "type": "Skin Serum",
             "dosage": "Apply 3-4 drops on face morning and night", "price": "₹300–500",
             "description": "Minimizes pores, controls oil, evens skin tone.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Cetaphil Moisturizing Lotion", "brand": "Cetaphil", "type": "Moisturizer",
             "dosage": "Apply after washing face, twice daily", "price": "₹250–450",
             "description": "Gentle, dermatologist-recommended daily moisturizer.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
        "ayurvedic": [
            {"name": "Kumkumadi Tailam", "brand": "Kottakkal", "type": "Facial Oil",
             "dosage": "3-4 drops at night, massage upward", "price": "₹250–450",
             "description": "Saffron-based night oil for radiant, glowing skin.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Triphala Churna", "brand": "Organic India", "type": "Herbal Powder",
             "dosage": "1 tsp with warm water at bedtime for detox", "price": "₹100–180",
             "description": "Digestive cleanser that reflects in clearer skin.",
             "warning": "", "unsafe_pregnant": True, "unsafe_drug_allergy": False},
        ],
        "homeopathic": [
            {"name": "Berberis Aquifolium Q", "brand": "SBL", "type": "Mother Tincture",
             "dosage": "Mix 10 drops in moisturizer, apply at night", "price": "₹100–180",
             "description": "Promotes clear, blemish-free, glowing complexion.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
            {"name": "Natrum Mur 6X", "brand": "SBL", "type": "Biochemic Tissue Salt",
             "dosage": "4 tablets thrice daily", "price": "₹60–100",
             "description": "Maintains skin hydration balance and reduces dryness.",
             "warning": "", "unsafe_pregnant": False, "unsafe_drug_allergy": False},
        ],
    },
}


def get_medicines(disease, medicine_type, health_data):
    """Return filtered medicines based on disease, type & patient health form."""
    meds = MEDICINE_DB.get(disease, MEDICINE_DB.get("Normal", {}))
    available = list(meds.get(medicine_type, meds.get("allopathic", [])))

    is_pregnant = health_data.get("pregnant", "") in ("Pregnant", "Breastfeeding")
    has_drug_allergy = health_data.get("allergies", "") == "Drug Allergy"
    is_child = health_data.get("age_group", "") == "Under 18"

    filtered = []
    for m in available:
        med = dict(m)  # copy so we don't mutate original
        skip = False
        warnings = []

        if is_pregnant and med.get("unsafe_pregnant"):
            skip = True
            continue
        if has_drug_allergy and med.get("unsafe_drug_allergy"):
            skip = True
            continue

        # Add contextual warnings
        if is_child and "Oral" in med.get("type", ""):
            warnings.append("Paediatric dosage required – consult doctor for child-safe dose.")
        if health_data.get("diabetes", "No") != "No" and "steroid" in med.get("type", "").lower():
            warnings.append("Steroids may raise blood sugar – monitor closely if diabetic.")
        if is_pregnant and not skip:
            warnings.append("Verify safety during pregnancy/breastfeeding with your doctor.")

        if warnings:
            existing = med.get("warning", "")
            med["warning"] = (existing + " " if existing else "") + " | ".join(warnings)

        # Remove internal flags before sending to template
        med.pop("unsafe_pregnant", None)
        med.pop("unsafe_drug_allergy", None)
        filtered.append(med)

    return filtered[:4]  # max 4 medicines
