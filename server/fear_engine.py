from enum import Enum

class BehaviorSignal(Enum):
    HESITATION = "hesitation"
    MULTI_REFRESH = "multi_refresh"
    WRONG_INPUT = "wrong_input"
    IDLE = "idle"

FEAR_TRIGGERS = {
    BehaviorSignal.HESITATION: {
        "type": "urgency_banner",
        "message": "Your session is going too expire in 30 seconds. Please verify now.",
        "style": "warning"
    },
    BehaviorSignal.MULTI_REFRESH: {
        "type": "security_modal",
        "message": "Unusual activity detected on your account. Verify your identity to continue.",
        "style": "danger"
    },
    BehaviorSignal.WRONG_INPUT: {
        "type": "inline_error",
        "message": "Your password has expired. Please re-enter your current password.",
        "style": "info"
    },
    BehaviorSignal.IDLE: {
        "type": "countdown_overlay",
        "message": "Security timeout in progress...",
        "style": "warning"
    }
}

class FearEngine:
    def get_trigger(self, signal: str) -> dict:
        try:
            behavior = BehaviorSignal(signal)
            return FEAR_TRIGGERS.get(behavior, {})
        except ValueError:
            return {}
