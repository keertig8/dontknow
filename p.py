# todos=[]
# while True:
#     user_action=input("Type add, show, edit or exit\n")
#     user_action=user_action.strip()

#     match user_action:
#         case 'add':
#             todo=input("Enter a todo\n")+"\n"
#             with open('f.txt', 'r') as file:
#                 todos=file.readlines()
            

#             todos.append(todo)
            
#             with open('f.txt', 'w') as file:
#                 file.writelines(todos)
              

#         case 'show':
#             for i, item in enumerate(todos):
#                 print(f"{i+1}. {item.strip()}")
            
#         case 'edit':
#             for i, item in enumerate(todos):
#                 print(f"{i+1}. {item.strip()}")
#             number=int(input("Enter the number to be edited"))
#             new_todo = input("Enter new todo: ") + "\n"
#             todos[number-1]= new_todo
#             with open('f.txt', 'w') as file:
#                 file.writelines(todos)
            

#         case 'exit':
#             break

# help(open)
# print(date())


questions=[
    {
        "question_text": "What is the capital of France?",
        "options": ["A. Paris", "B. Rome", "C. Berlin", "D. Madrid"], 
        "answer": "A"
    },

    {
        "question_text": "What is 5 + 3?",
        "options": ["A. 6", "B. 8", "C. 7", "D. 9"],
        "answer": "B"
    },

    { 
        "question_text": "Which language is used for web apps?",
        "options": ["A. Python", "B. Java", "C. HTML", "D. C++"],
        "answer": "C"
    }

]
score=0
for i, q in enumerate (questions):
    print(i+1, q["question_text"])
    for a in q["options"]:
        print(a)
    user_input=input("Enter your answer: ").strip().upper()
    if user_input==q["answer"]:
        score += 1
        print("Hurray! Its correct answer")
    else:
        print("You need to work on it!")
        break

print(f"Total correct answers: {score}")
