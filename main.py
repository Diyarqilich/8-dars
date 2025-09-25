#N1

son1=int(input('1 soni kiriting : '))
son2=int(input('2 soni kiriting : '))
if son1>0 :
    print(f'bu musbat son {son1}')
elif son2>0 :
    print(f'bu musbat son {son2}')
else :
    print(f'bu manfiy son {son1 and son2} ')

#N2

yosh=int(input('yoshingizni kiriting : '))
if yosh>=18 :
    print(f'Xush kelibsiz yoshingiz {yosh}')
elif yosh<18 :
    print(f'Yoshingiz to\'ri kelmaydi')

#N3

son3=int(input('1 soni yozing : '))
son4=int(input('2 soni yozing : '))
if son3>0 and son4>0 :
    print('bu musbat son ')
else :
    print('manfiy')

#N5

login=int(input('login kiriting : '))
parol=int(input('parol kiriting : '))
if login<9 :
    print(f'Xush kelibsiz! ')
elif parol<9 :
    print(f'Xush kelibsiz! ')
else :
    print('hato')
