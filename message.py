positivewords = ["good", "great","fantastic","awesome","amazing"]
negativewords = ["bad", "horrible", "terrible","angry","anxious"]

message = input("Enter message: ").lower()

positivewordcount = 0
negativewordcount = 0

for word in message.split():
    if word in positivewords:
        positivewordcount+=1
    elif word in negativewords:
        negativewordcount+=1

if positivewordcount > negativewordcount:
    print("the message is positive")
elif negativewordcount > positivewordcount:
    print("the message is negative")
else:
    print("the message is nuetral")


