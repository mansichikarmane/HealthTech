
PATIENT_HISTORY = {
    "name": "Sarah Mitchell",
    "age": 35,
    "symptoms": [
        "Persistent fatigue",
        "Difficulty concentrating",
        "Reduced exercise tolerance"
    ],
    "symptom_duration": "6 months",
    "clinical_notes": [
        {
            "date": "2026-06-12",
            "note": "Patient reports persistent fatigue."
        },
        {
            "date": "2026-09-15",
            "note": "Patient reports reduced exercise tolerance."
        },
        {
            "date": "2026-11-20",
            "note": "Patient reports heavy menstrual bleeding."
        }
    ],
    "previous_diagnoses": []
}

LAB_RESULTS = {
    "complete_blood_count": {
        "date": "2026-10-15",
        "hemoglobin": {
            "value": 10.8,
            "unit": "g/dL",
            "reference_range": "12-16"
        },
        "MCV": {
            "value": 73,
            "unit": "fL",
            "reference_range": "80-100"
        }
    },
    "iron_studies": {
        "date": "2026-12-01",
        "ferritin": {
            "value": 9,
            "unit": "ng/mL",
            "reference_range": "15-150"
        }
    },
    "other_tests": {
        "TSH": {
            "value": 2.1,
            "unit": "mIU/L",
            "reference_range": "0.4-4.0"
        },
        "vitamin_B12": {
            "value": 450,
            "unit": "pg/mL",
            "reference_range": "200-900"
        }
    }
}

MEDICAL_KNOWLEDGE = [
    {
        "id": "E1",
        "topic": "Iron deficiency anemia",
        "keywords": "iron ferritin fatigue hemoglobin anemia exercise",
        "evidence": (
            "Iron deficiency anemia can cause fatigue, weakness "
            "and reduced exercise tolerance. Low ferritin "
            "can indicate depleted iron stores."
        ),
        "source": (
            "https://www.nhlbi.nih.gov/health/anemia/"
            "iron-deficiency-anemia"
        )
    },
    {
        "id": "E2",
        "topic": "Blood loss and iron deficiency",
        "keywords": "menstrual bleeding blood loss iron anemia",
        "evidence": (
            "Heavy menstrual bleeding can contribute to iron "
            "deficiency. The underlying cause of blood loss "
            "requires clinical evaluation."
        ),
        "source": (
            "https://www.nhlbi.nih.gov/health/anemia/"
            "iron-deficiency-anemia"
        )
    },
    {
        "id": "E3",
        "topic": "Microcytic anemia",
        "keywords": "mcv microcytic hemoglobin anemia thalassemia",
        "evidence": (
            "A low MCV indicates smaller than average red "
            "blood cells. Iron deficiency is one possible "
            "cause, but other explanations exist."
        ),
        "source": "Simplified educational hematology summary"
    },
    {
        "id": "E4",
        "topic": "Alternative causes of fatigue",
        "keywords": "fatigue sleep thyroid b12 nutrition",
        "evidence": (
            "Fatigue is nonspecific and can have multiple "
            "causes, including sleep disorders, thyroid "
            "disorders and nutritional deficiencies."
        ),
        "source": "Simplified educational clinical summary"
    }
]
