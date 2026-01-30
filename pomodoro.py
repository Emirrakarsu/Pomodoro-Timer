import time



def countdown(total_seconds) :
    

    minute = total_seconds // 60
    seconds = total_seconds % 60

    while total_seconds >= 0:
        print(f"{minute:02d}:{seconds:02d}", end='\r')
        time.sleep(1)
        total_seconds -= 1
        minute = total_seconds // 60
        seconds = total_seconds % 60

    print("Time is over")
    


def main_menu():
    print("="*10, "\n")
    print("Welcome to pomodoro app!")
    
    while True: 
       work_session()
       break_session()
       ask = input("Do you want to continue Yes/No\n").lower().strip()
       if ask == "no":
           exit()


     

def work_session():
    while True:
        try :
           amount = int(input("Please enter how many minutes would you like to work \n"))
           break
        except ValueError:
           print("Please enter a number!")

    print(f"{amount} minutes is started")
    countdown(amount* 60)
    
    
    
    
def break_session():
    while True:
        try :
            short_break = int(input("How many minutes would you like to break \n"))
            break
        except ValueError:
            print("Please enter a number!")

    print(f"{short_break}minutes break is just started")
    countdown(short_break*60)
    

main_menu()