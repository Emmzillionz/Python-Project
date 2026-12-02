# class and object oriented programming
# computer is a class
# def config is a method
# you use self.var to call value when needed
# function.config is used to call functions
class Computer:
    def __init__(self,cpu, ram):
        self.cpu = cpu
        self.ram = ram

    def config(self):
        print(self.ram,self.cpu)

comp = Computer('i5',16)
comp2 = Computer('i7',32)

# comp.config()
# comp2.config()




# Constructor, self & Comparing Obj
class Computer():
    def __init__(self):
        self.name = "Emma"
        self.age = 15
   
    def compare(self,other):
        if self.age == other.age:
           return True
        else:
            return False         
        
c1 = Computer()
c1.age = 20
c2 = Computer()
if c1.compare(c2):
     print("They are the same")
# else:
#     print("They are different")

# print(c1.name)
# print(c2.name)




class AIAgent:
    def __init__(self, name, model_name):
        self.name = name
        self.model_name = model_name
        self.memory = []
    def add_message(self, role, content):
        message = {'role': role, "content":content}
        self.memory.append(message)
    def get_conversation(self):
        return len(self.memory)
    
agent1 = AIAgent('Researchers', 'gbt 4.0')
agent2 = AIAgent('coder','claude sonnet 4.8')

agent1.add_message("user","Hello! Can you help me learn Python?")
agent1.add_message("assistant","of course! Let's start with OOP.")

# print(f"Agent name: {agent1.name}")
# print(f"Agent message stored: {agent1.get_conversation()}")
# print(f"Agent memory: {agent1.memory}")


class PromptTemplate:
    def __init__(self, template):
        self.template = template
    def format_prompt(self, audience, article):
        result = self.template
        result = result.replace("{audience}", audience)
        result = result.replace("{article}", article)
        return result
    
tpl = PromptTemplate("Translate the following into {audience}: {article}")
ready_prompt = tpl.format_prompt("Spanish", "Good morning!")
# print(ready_prompt)
# Expected Output: Translate the following into Spanish: Good morning!

class ChatMemory:
    def __init__(self, system_instr):
        self.system_instr = system_instr
        self.history = []
        
    def add_message(self,message):
        cleaned_text = message.strip()
        if cleaned_text == "":
            raise ValueError("user message cannot be empty!")
        self.history.append({'role': 'user', 'content': cleaned_text})
    def add_ai_resp(self, response):
        self.history.append({'role':'model','content':response})
    def get_full_context(self):
        return {
            "system":self.system_instr,
            "message": self.history,
            
        }
    def clear_memeory(self):
        self.history = []
        
# Create a memory session for an AI coding tutor
tutor_session = ChatMemory("You are an expert Python teacher.")

# User asks a question
tutor_session.add_message("What is a class in Python?")

# AI answers
tutor_session.add_ai_resp("A class is a blueprint for creating objects.")

# View the stored conversation
# print(tutor_session.get_full_context())
# tutor_session.clear_memeory()


class TokenBudget:
    def __init__(self, max_tokens):
        self.max_tokens = max_tokens
        self.used_tokens = 0
    def consume(self, tokens):
        if self.used_tokens + tokens > self.max_tokens:
            print("Budget exceed! Request blocked")
            return False
        else:
            self.used_tokens+= tokens
            print(self.used_tokens)
            return True
    def get_remaining_tokens(self):
        return self.max_tokens - self.used_tokens
       # Create a budget instance with a limit of 100 tokens
my_budget = TokenBudget(100)

# 1st Request: Consumes 40 tokens
my_budget.consume(40)
print(f"Remaining: {my_budget.get_remaining_tokens()}")


# 2nd Request: Consumes 50 tokens
my_budget.consume(50)
print(f"Remaining: {my_budget.get_remaining_tokens()}")

my_budget.consume(20)

        














