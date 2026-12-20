order = {"customer": "Ana", "product": "chuletas", "kilos": None, "pickup_time": None}

""" Takes the information of which field is missing"""


def missing_info(order):
    need_att = []

    for items, object in order.items():
        if object is None:
            need_att.append(items)

    return need_att


def next_question(order):
    missing = missing_info(order)
    question = []
    if "customer" in missing:
        question.append("Please tell me your Name")
    if "product" in missing:
        question.append("Please tell me what you would like to order")
    if "kilos" in missing:
        question.append("How many kilos did you want?")
    if "pickup_time" in missing:
        question.append("When would you like to pick this up")
    if len(missing) == 0:
        question.append("Order Complete")

    return question


order = {"customer": "Ana", "product": "chuletas", "kilos": None, "pickup_time": None}

""" Takes the information of which field is missing"""


def missing_info(order):
    need_att = []

    for items, object in order.items():
        if object is None:
            need_att.append(items)

    return need_att


def next_question(order):
    missing = missing_info(order)
    question = []
    if "customer" in missing:
        question.append("Please tell me your Name")
    if "product" in missing:
        question.append("Please tell me what you would like to order")
    if "kilos" in missing:
        question.append("How many kilos did you want?")
    if "pickup_time" in missing:
        question.append("When would you like to pick this up")
    if not missing:
        question.append("Order Complete")

    return str(question)


print(
    next_question(
        {"customer": "Ana", "product": "chuletas", "kilos": None, "pickup_time": None}
    )
)
print(
    next_question(
        {"customer": "Ana", "product": "chuletas", "kilos": 2, "pickup_time": "17:00"}
    )
)
