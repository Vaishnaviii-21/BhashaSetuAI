"""
History Service
Reads and writes conversation history to Firestore.
Every operation is scoped to the authenticated user's UID.
UID is always sourced from the verified token, never from user input.
Firestore Security Rules provide an additional safeguard for browser-direct access.
Stage 2 only. Not active in Stage 1.
"""
