
NEUROCURATOR_ENABLED: bool = True
if NEUROCURATOR_ENABLED:
    NEUROCURATOR_TEXT = '🟢 Нейрокуратор: ВКЛЮЧЕН'
else:
    NEUROCURATOR_TEXT = '🔴 Нейрокуратор: ВЫКЛЮЧЕН'


MOCK_CHATS = {
    1: {"name": "Евгения и Айгул | BFD Premium", "curator_id": 12345},
    2: {"name": "Мария и Иван | Premium", "curator_id": 67890},
}

MOCK_CLIENTS = {
    1: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
        {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    2: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
}
NEUROCURATOR_ENABLED_CHAT = {chat_id: True for chat_id in MOCK_CHATS.keys()}
WEEKLY_REPORTS_ENABLED = {chat_id: False for chat_id in MOCK_CHATS.keys()}

MOCK_CURATOR: dict[int, str] = {1: 'mock_curator'}
