import json

order = {"customer": "Ana", "product": "chuletas", "kilos": None, "pickup_time": None}

""" Takes the information of which field is missing"""


def missing_info(order):
    need_att = []

    for reqs, details in order.items():
        if details is None:
            need_att.append(reqs)

    return need_att


def next_question(order):
    missing = missing_info(order)
    question = []
    if "customer" in missing:
        question.append("Please tell me your Name")
    elif "product" in missing:
        question.append("Please tell me what you would like to order")
    elif "kilos" in missing:
        question.append("How many kilos did you want?")
    elif "pickup_time" in missing:
        question.append("When would you like to pick this up")
    else:
        question.append("Order Complete")

    return " and ".join(question)


def save_order(order, filename):
    with open(filename, "w") as f:
        json.dump(order, f, indent=4)


def load_order(file):
    with open(file, "r") as r:
        return json.load(r)


while len(missing_info(order)) > 0:
    answer = input(f"Please answer this question: {next_question(order)}: ")
    for answers in answer:
        order[answer] = "answers"

    if answer.strip().lower() == "quit":
        break
