
NEUROCURATOR_ENABLED: bool = True
if NEUROCURATOR_ENABLED:
    NEUROCURATOR_TEXT = '🟢 Нейрокуратор: ВКЛЮЧЕН'
else:
    NEUROCURATOR_TEXT = '🔴 Нейрокуратор: ВЫКЛЮЧЕН'


MOCK_CHATS = {
    1: {"name": "Евгения и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    2: {"name": "Мария | Premium", "curator_id": 67890, 'chat_id': 2},
    3: {"name": "3 | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    4: {"name": "4 | Premium", "curator_id": 67890, 'chat_id': 2},
    5: {"name": "5 и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    6: {"name": "6 | Premium", "curator_id": 67890, 'chat_id': 2},
    7: {"name": "7 и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    8: {"name": "8 | Premium", "curator_id": 67890, 'chat_id': 2},
    9: {"name": "9 и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    10: {"name": "М10m", "curator_id": 67890, 'chat_id': 2},
    11: {"name": "11 и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    12: {"name": "12 | Premium", "curator_id": 67890, 'chat_id': 2},
    13: {"name": "13 и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    14: {"name": "14 | Premium", "curator_id": 67890, 'chat_id': 2},
    15: {"name": "15 и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    16: {"name": "16 | Premium", "curator_id": 67890, 'chat_id': 2},
    17: {"name": "17 и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    18: {"name": "18 | Premium", "curator_id": 67890, 'chat_id': 2},
    19: {"name": "19 и Айгул | BFD Premium", "curator_id": 12345, 'chat_id': 1},
    20: {"name": "20 | Premium", "curator_id": 67890, 'chat_id': 2},

}

MOCK_CLIENTS = {
    1: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
        {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    2: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    3: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
        {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    4: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    5: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
        {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    6: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    7: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
        {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    8: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    9: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
        {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    10: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    11: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
         {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    12: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    13: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
         {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    14: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    15: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
         {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    16: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    17: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
         {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    18: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],
    19: [{"name": "Евгения", "tg_id": 111111, "gender": "Женский"},
         {"name": "Айгул", "tg_id": 222222, "gender": "Женский"}],
    20: [{"name": "Мария", "tg_id": 333333, "gender": "Женский"}],

}
NEUROCURATOR_ENABLED_CHAT = {chat_id: True for chat_id in MOCK_CHATS.keys()}
WEEKLY_REPORTS_ENABLED = {chat_id: False for chat_id in MOCK_CHATS.keys()}

MOCK_CURATOR: dict[int, str] = {1: 'mock_curator'}
