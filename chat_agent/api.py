from .predict import predict
from .responses import reply
from .routing import route


def respond(payload):
    intent, confidence = predict(payload.get("text"))
    return {
        "intent": intent,
        "confidence": confidence,
        "action": route(intent),
        "reply": reply(intent),
    }
