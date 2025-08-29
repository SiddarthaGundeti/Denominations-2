a=int(input())
no_2000s=a//2000
remaining_amount=a%2000
no_500s=remaining_amount//500
remaining_amount=remaining_amount%500
no_200s=remaining_amount//200
remaining_amount=remaining_amount%200
no_50s=remaining_amount//50
remaining_amount=remaining_amount%50
no_20s=remaining_amount//20
remaining_amount=remaining_amount%20
no_5s=remaining_amount//5
remaining_amount=remaining_amount%5
no_2s=remaining_amount//2
remaining_amount=remaining_amount%2
no_1s=remaining_amount//1
remaining_amount=remaining_amount%1

print("2000:"+str(no_2000s)+" 500:"+str(no_500s)+" 200:"+str(no_200s)+" 50:"+str(no_50s)+" 20:"+str(no_20s)+" 5:"+str(no_5s)+" 2:"+str(no_2s)+" 1:"+str(no_1s))
