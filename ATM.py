fixed_pin = 1234
main_balance = 950000
while True:
    print('insert card')
    print('English:1,Tuluge:2,kannada:3')
    language=int(input('Select your language: '))
    if language==1:
        print('English')
    elif language==2:
        print('Teluge')
    elif language==3:
        print('kannada')
    else:
        print('choosing your vaild option')
    pin=int(input('places your pin number: '))
    if fixed_pin==pin:
        user=int(input('how much amount you want withdraw: '))
        if user<main_balance and user<=10000:
            print(user,'is being processing')
            balance=main_balance-user
            print('the available balance is :',balance)
            break
        else:
            print('insufficient funds/please enter amount less then 10000')
            print('please take your card before leaving')
            print('try again once')
    else:
        print('your wrong pin enterd')
        
                 
