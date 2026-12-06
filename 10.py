try: 
  a=int(input('enter an number:'))
  b=int(input('enter an number:'))
  answer=input('tell which operation you want addition,multiplication,subtraction,division: ')
  if answer=='addition':
      print(a+b)
  if answer=='multiplication':
      print(a*b)
  if answer=='subtraction':
      print(a-b)
  if answer=='divsion':
      print(a/b) 
      
except ValueError:
 print('kindly add a valid value')   
except TypeError:
 print('kindly add a valid value')    
except ZeroDivisionError:
 print('you cannot divide any no. by 0 ')   
else:
   print('value taken succesfully')  
