import random

# The quiz data. Keys are states and values are their capitals.
capitals = {'Alabama': 'Montgomery', 'Alaska': 'Juneau', 'Arizona': 'Phoenix',
'Arkansas': 'Little Rock', 'California': 'Sacramento', 'Colorado': 'Denver',
'Connecticut': 'Hartford', 'Delaware': 'Dover', 'Florida': 'Tallahassee',
'Georgia': 'Atlanta', 'Hawaii': 'Honolulu', 'Idaho': 'Boise', 'Illinois':
'Springfield', 'Indiana': 'Indianapolis', 'Iowa': 'Des Moines', 'Kansas':
'Topeka', 'Kentucky': 'Frankfort', 'Louisiana': 'Baton Rouge', 'Maine':
'Augusta', 'Maryland': 'Annapolis', 'Massachusetts': 'Boston', 'Michigan':
'Lansing', 'Minnesota': 'Saint Paul', 'Mississippi': 'Jackson', 'Missouri':
'Jefferson City', 'Montana': 'Helena', 'Nebraska': 'Lincoln', 'Nevada':
'Carson City', 'New Hampshire': 'Concord', 'New Jersey': 'Trenton', 'NewMexico':
 'Santa Fe', 'New York': 'Albany', 'North Carolina': 'Raleigh',
'North Dakota': 'Bismarck', 'Ohio': 'Columbus', 'Oklahoma': 'Oklahoma City',
'Oregon': 'Salem', 'Pennsylvania': 'Harrisburg', 'Rhode Island': 'Providence',
'South Carolina': 'Columbia', 'South Dakota': 'Pierre', 'Tennessee':
'Nashville', 'Texas': 'Austin', 'Utah': 'Salt Lake City', 'Vermont':
'Montpelier', 'Virginia': 'Richmond', 'Washington': 'Olympia', 'West Virginia':
 'Charleston', 'Wisconsin': 'Madison', 'Wyoming': 'Cheyenne'}

for quiznum in range(35):
    ActualQuiz = open(f'Quizzes/Quiz{quiznum + 1}.txt', 'w')
    AnswerToQuiz = open(f'Answers/AnswerToQuiz{quiznum + 1}.txt', 'w')
    ActualQuiz.write('Name:\n\nDate:\n\nPeriod:\n\n')
    ActualQuiz.write(f'Quiz Version #{(quiznum + 1)}\n\n')
    AnswerToQuiz.write(f'Below are the answers to Quiz # {quiznum + 1}\n\n')
    states = list(capitals.keys())
    random.shuffle(states)

    for questNum in range(50):
        CorrectAnswer = capitals[states[questNum]]
        WrongAnswer = random.sample(list(capitals.values()), 3)
        TotalOptions = WrongAnswer + [CorrectAnswer]
        random.shuffle(TotalOptions)
        ActualQuiz.write(f'{(questNum + 1)}. What is the capital of {states[questNum]}?\n')
        for choice in range(4):
            ActualQuiz.write(f'     {'ABCD'[choice]}. {TotalOptions[choice]}\n')
        AnswerToQuiz.write(f'Question #{questNum}\n')
        AnswerToQuiz.write(f'     Answer: {CorrectAnswer}\n')