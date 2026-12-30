import json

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
    value = missing_info(order)
    if "kilos" in value:
        answer = input("Please tell me how many kilos you need: ")
        try:
            answer = int(answer)
        except ValueError:
            print("Please Type a number")
            continue

    answer = input(f"Please answer this question: {next_question(order)}: ")
    if "kilos" in answer.lower():
        break
    clean_ans = answer.strip()

    if clean_ans.lower() == "quit":
        break

    if len(clean_ans) == 0:
        answer = print("I missed your answer")
        continue

    order[missing_info(order)[0]] = clean_ans


if len(missing_info(order)) == 0:
    save_order(order, order_file)  # CHANGED: order1 is now order_file
    print("Order Complete, thanks")

    loaded = load_order(order_file)  # NEW: read the file back
    # print("From the file:", loaded)  # NEW: show what was in it


print("In memory:", order)  # CHANGED: added a label
