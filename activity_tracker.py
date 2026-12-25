name = input('Whats your name ')
activity = []
for i in range (3):
    minutes = int(input('enter your minutes '))
    activity.append(minutes)

total = sum(activity)
avarage = round( (sum(activity)) /len(activity) )

def checktotal(total):
    if total >= 180:
        return 'healthy'
    else:
        return 'unhealthy'
result = checktotal(total)

print('*****YOUR MINUTES REPORTED*****')
print('Name', name)
print('minutes', activity)
print('total', total)
print('avarage', avarage)
print('result', result)
