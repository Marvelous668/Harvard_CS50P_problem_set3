def main():
     x, y = get_fraction()
     percentage = convert(x,y)

     if percentage <= 1:
          print("E")
     elif percentage >= 99:
          print("F")
     else:
          print(f"{percentage}%")

def get_fraction():
     while True:
          try:
               fraction = input("Fraction: ")
               x, y = fraction.split("/")
               x = int(x)
               y = int(y)

               if x > y:
                    continue
               else:
                    return(x, y)
          except ValueError:
               continue

def convert(x, y):
     try:
          percentage = round((x/y) * 100)
          return percentage
     except ZeroDivisionError:
          pass

main()





