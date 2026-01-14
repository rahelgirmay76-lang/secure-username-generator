import secrets # user name that has atleast one upper one digit and one special
import string
user_name=[]
special="#%$@"
alpha=string.ascii_letters+string.digits + "#$%@"
user_name.append(secrets.choice(string.ascii_uppercase))
user_name.append(secrets.choice(string.digits))
user_name.append(secrets.choice(special))
for _ in range(9):
    user_name.append(secrets.choice(alpha))

secrets.SystemRandom().shuffle(user_name)
user_name="".join(user_name)
print(user_name)
