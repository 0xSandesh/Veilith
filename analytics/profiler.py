
class VulnerabilityProfiler:
    """
    Generates a human security awareness profile from behavioral data.
    Used for training reports — shows what an attacker would learn.

    """

    WEIGHTS = {
        "avg_field_hesitation_ms": 0.30,
        "refresh_count": 0.25,
        "time_to_submit_s": 0.25,
        "wrong_attempts": 0.20,
        "idle_periods": 0.15,
    }

    def generate(self, session_data: dict) -> dict:
        score = 0

        hesitation = session_data.get("avg_field_hesitation_ms", 0)
        score += min(hesitation / 8000, 1.0) * self.WEIGHTS["avg_field_hesitation_ms"] * 100

        refreshes = session_data.get("refresh_count", 0)
        score += min(refreshes / 3, 1.0) * self.WEIGHTS["refresh_count"] * 100

        tta = session_data.get("time_to_submit_s", 60)
        score += max(0, (1 - tta / 120)) * self.WEIGHTS["time_to_submit_s"] * 100

        wrong = session_data.get("wrong_attempts", 0)
        score += min(wrong / 2, 1.0) * self.WEIGHTS["wrong_attempts"] * 100

        idle = session_data.get("idle_periods", 0)
        score += min(idle / 3, 1.0) * self.WEIGHTS["idle_periods"] * 100

        awareness = (
            "High" if score < 30 else
            "Moderate" if score < 60 else
            "Low"
        )

        return {
            "confidence_score": round(score, 1),
            "security_awareness": awareness,
            "most_effective_vector": self._recommend_vector(score, session_data),
            "training_priority": "High" if score > 65 else "Standard"
        }

    def _recommend_vector(self, score: float, data: dict) -> str:
        if data.get("refresh_count", 0) >= 2:
            return "Urgency / Account Suspension"
        if data.get("avg_field_hesitation_ms", 0) > 5000:
            return "Authority / IT Department impersonation"
        if score > 70:
            return "Generic credential harvesting"
        return "Spear-phishing with context"
