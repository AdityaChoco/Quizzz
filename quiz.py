import pgzrun, time, random
WIDTH = 870
HEIGHT = 650

marquee_box = Rect(0,0,1500,80)
question_box = Rect(0,0,650,150)
timer_box = Rect(0,0,150,150)
answer_box1 = Rect(0,0,300,150)
answer_box2 = Rect(0,0,300,150)
answer_box3 = Rect(0,0,300,150)
answer_box4 = Rect(0,0,300,150)
skip_box = Rect(0,0,150,330)

score = 0
time_left = 10
question_file_name = "questions.txt"
marquee_message = ""
is_game_over = False

answer_boxes = [answer_box1,answer_box2,answer_box3,answer_box4]
questions = []
question_count = 0
question_index = 0

marquee_box.move_ip(0,0)
question_box.move_ip(20,100)
timer_box.move_ip(700,100)
answer_box1.move_ip(20,270)
answer_box2.move_ip(370,270)
answer_box3.move_ip(20,450)
answer_box4.move_ip(370,450)
skip_box.move_ip(700,270)

def draw():
    screen.clear()
    screen.fill(color="black")
    screen.draw.filled_rect(marquee_box, "black")
    screen.draw.filled_rect(question_box, "blue")
    screen.draw.filled_rect(timer_box, "navy blue")
    screen.draw.filled_rect(skip_box, "pink")

    for answer_box in answer_boxes:
        screen.draw.filled_rect(answer_box, "purple")
    
    marquee_message=f"Welcome to quiz master... Question Number {question_index} out of {question_count} questions"
    
    screen.draw.textbox(marquee_message,marquee_box,color="white")

    screen.draw.textbox(question[0],question_box,color="white")
    for i,box in enumerate(answer_boxes):
        screen.draw.textbox(question[i+1],box,color="white")

    screen.draw.textbox(str(time_left),timer_box,color="white")
    screen.draw.textbox("SKIP",skip_box,color="white",angle=-90)

def update():
    marquee_box.x-=2
    if marquee_box.right<0:
        marquee_box.left=WIDTH

def read_question_file():
    global question_count,questions
    quiz_file=open("questions.txt","r")
    for i in quiz_file:
        questions.append(i)
        question_count+=1

        # print(i)
    quiz_file.close()
    print(questions)

def on_mouse_down(pos):
    global score, question, time_left
    for i,box in enumerate(answer_boxes):
        if box.collidepoint(pos):
            if i+1 is int(question[5]):
                score+=1
                skip_question()
            else:
                skip_question()
    if skip_box.collidepoint(pos):
        skip_question()

def read_question():
    global question_index
    question_index+=1
    r=random.randint(0,len(questions)-1)
    # print(questions.pop(r).split(","))
    return questions.pop(r).split(",")

def skip_question():
    global question,time_left
    if questions:
        question=read_question()
        time_left=10
    else:
        game_over()

def game_over():
    global question,is_game_over, time_left
    message=f"Game Over \n You got {score} questions correct"
    question=[message,' ',' ',' ',' ',5]
    time_left=0
    is_game_over=True


def update_timer():
    global time_left
    #greater then 0 or a non 0 value
    if time_left:
        time_left-=1
    else:
        skip_question()
        


read_question_file()
question=read_question()
clock.schedule_interval(update_timer,1)
pgzrun.go()