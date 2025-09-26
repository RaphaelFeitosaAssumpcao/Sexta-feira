import datetime

hoje = datetime.datetime.now()


if hoje.weekday() == 4:  
    print("Hoje é sexta-feira! 🎉")
else:
    print(f"Hoje não é sexta-feira, é {hoje.strftime('%A')}!")
