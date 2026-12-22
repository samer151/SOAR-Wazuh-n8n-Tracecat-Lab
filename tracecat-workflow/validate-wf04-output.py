import json
import sys

REQUIRED = {
    "incident_id",
    "incident_summary",
    "risk_assessment",
    "mitre_techniques",
    "evidence",
    "uncertainties",
    "confidence",
    "recommendation",
    "human_review_required",
    "automatic_response"
}

def validate(data):
    missing = REQUIRED - data.keys()
    assert not missing, f"Missing fields: {missing}"

    assert data["risk_assessment"] in {
        "LOW", "MEDIUM", "HIGH", "CRITICAL"
    }
    assert isinstance(data["confidence"], int)
    assert 0 <= data["confidence"] <= 100
    assert isinstance(data["mitre_techniques"], list)
    assert isinstance(data["evidence"], list)
    assert isinstance(data["uncertainties"], list)
    assert data["human_review_required"] is True
    assert data["automatic_response"] is False

    print("RESULT: AI OUTPUT VALID")

if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        validate(json.load(f))
