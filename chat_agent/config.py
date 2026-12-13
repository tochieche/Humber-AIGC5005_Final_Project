from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'clinc150.json'
MODEL = ROOT / 'models' / 'intent.joblib'
METRICS = ROOT / 'models' / 'metrics.json'
SEED = 42
INTENTS = frozenset({
    'accept_reservations', 'cancel_reservation', 'confirm_reservation',
    'restaurant_reservation', 'restaurant_suggestion', 'restaurant_reviews',
    'how_busy', 'schedule_meeting', 'meeting_schedule', 'greeting',
    'goodbye', 'thank_you'
})
