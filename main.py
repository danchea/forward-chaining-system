class Rule:
    def __init__(self, conditions, conclusion):
        self.conditions = conditions
        self.conclusion = conclusion


class ExpertSystem:
    def __init__(self):
        self.rules = []
        self.facts = set()
        self.asked_no = set()

    def add_rule(self, rule):
        self.rules.append(rule)

    def add_fact(self, fact):
        self.facts.add(fact)

    def ask_user_for_fact(self, fact):
        if fact in self.facts or fact in self.asked_no:
            return

        response = input(f"{fact}? (yes/no): ").strip().lower()
        if response == 'yes':
            self.add_fact(fact)
        else:
            self.asked_no.add(fact)

    def infer(self):
        new_facts = True
        while new_facts:
            new_facts = False
            for rule in self.rules:
                if all(condition in self.facts for condition in rule.conditions) and rule.conclusion not in self.facts:
                    self.facts.add(rule.conclusion)
                    new_facts = True
                    print(f"Inferred: {rule.conclusion}")
                elif any(condition not in self.facts for condition in rule.conditions):
                    for condition in rule.conditions:
                        if condition not in self.facts:
                            self.ask_user_for_fact(condition)
                            break # Ask one fact at a time

# Example usage
if __name__ == "__main__":
    # Create an expert system
    es = ExpertSystem()
    # Add rules
    body_area = input("does your head, torso or legs hurt").strip().lower()
    if body_area == 'head':
        head_area = input("do you have a headache").strip().lower()
        if head_area == "yes":
            es.add_rule(Rule(["have you drunk less than 2L of water"],"drink some more water today"))
            es.add_rule(Rule(["is the pain in your temple"], "take some painkillers"))
        elif head_area == "no":
            head_damage = input("do you have head damage?").strip().lower()
            if head_damage == "yes":
                es.add_rule(Rule(["do you have any cuts on your face"], "put some bandages on them"))
                es.add_rule(Rule(["do you have any burns on your face"], "apply some cooling gel"))
            else:
                print("cannot diagnose problem")
    elif body_area == 'torso':
        torso_area = input("does your lung or stomach hurt").strip().lower()
        if torso_area == "lung":
            es.add_rule(Rule(["do you smoke"], "stop smoking"))
            es.add_rule(Rule(["have you been exposed to any chemicals recently"], "go to A&E immediately "))
        elif torso_area == "stomach":
            es.add_rule(Rule(["have you eaten anything out of date"], "go to the toilet"))
            es.add_rule(Rule(["do you have bloating issues"], "take some pink liquid"))
    elif body_area == 'leg':
        leg_area = input("does your knee or ankle hurt").strip().lower()
        if leg_area == "knee":
            es.add_rule(Rule(["have you hurt it playing sport recently"], "rest it for 6 weeks"))
            es.add_rule(Rule(["is the area inflamed or bruised"], "put some ice on it"))
        if leg_area == "ankle":
            es.add_rule(Rule(["does it hurt to move the ankle up and down"], "rest it in the air"))
            es.add_rule(Rule(["does it hurt to move left and right"], "you have twisted the ankle. let it rest before putting on any pressure"))
    else:
        print("cannot diagnose problem")























    # es.add_rule(Rule(["does your chest hurt"], ""))
    # es.add_rule(Rule(["does your head hurt"], ""))
    # es.add_rule(Rule(["does your leg hurt"], ""))
    # es.add_rule(Rule(["does your head hurt",], ""))




    for cond in {c for r in es.rules for c in r.conditions}:
        es.ask_user_for_fact(cond)

    # Perform inference
    es.infer()