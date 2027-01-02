import json
from datetime import datetime


order = {"customer": "Ana", "product": "chuletas", "kilos": None, "pickup_time": None}
order_file = "order.json"  # NEW: the file name, written only once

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
    value = missing_info(order)
    clean_ans = answer.strip()
    if clean_ans.lower() == "quit":
        break

    if len(clean_ans) == 0:
        answer = print("I missed your answer")
        continue

    if value[0] == "kilos":
        try:
            clean_ans = float(answer)
        except ValueError:
            print("Please Type a number")
            continue
        if clean_ans <= 0:
            print("Oops, that's a bit impossible")
            continue

    if value[0] == "pickup_time":
        try:
            whenpickup = datetime.strptime(clean_ans, "%d/%m/%Y %H:%M")
        except ValueError:
            print("please write dates in DD/MM/AAAA and TIME 23:59")
            continue
        if whenpickup < datetime.now():
            print("Please enter a date in the future")
            continue

    order[missing_info(order)[0]] = clean_ans


if len(missing_info(order)) == 0:
    save_order(order, order_file)  # CHANGED: order1 is now order_file
    print("Order Complete, thanks")

    loaded = load_order(order_file)  # NEW: read the file back
    # print("From the file:", loaded)  # NEW: show what was in it


print("In memory:", order)  # CHANGED: added a label
